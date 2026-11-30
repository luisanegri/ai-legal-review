#!/usr/bin/env python3
"""Compare a support letter the client returned with the version the firm sent.

Usage:
    python3 compare_return.py SENT.docx RETURNED.docx [--json]

Lists (a) every change outside the red fields and (b) what the client wrote
in each red field: filled, left as sent, or erased.

How it works:
- In SENT the red runs are the fields: the skill wrote them, so the color is
  reliable there. In RETURNED it is not (the client may type in black, and
  Word splits runs as it likes), so RETURNED is read as plain text.
- The two texts are compared character by character (difflib). The black
  text around each field anchors it: whatever sits in RETURNED between the
  two anchors is the client's answer.
- A difference that touches black text of SENT is a change outside the
  fields. Text typed right next to a field counts as part of the answer.
"""
import json
import sys
from difflib import SequenceMatcher

from docx import Document

CONTEXT = 30   # characters shown around a change outside the fields
MERGE_GAP = 10  # changes closer than this in SENT are shown as one


def is_red(run):
    """Any red shade: the skill uses #cc0000, Word's red is #ff0000."""
    color = run.font.color
    if color is None or color.type is None or color.rgb is None:
        return False
    r, g, b = color.rgb[0], color.rgb[1], color.rgb[2]
    return r >= 0xA0 and g <= 0x60 and b <= 0x60


def segments(path):
    """SENT as ("fixed" | "field", text) pieces; red runs in a row are one field.

    Paragraphs are joined with "\\n", which counts as fixed text.
    """
    pieces = []

    def add(kind, text):
        if not text:
            return
        if pieces and pieces[-1][0] == kind:
            pieces[-1] = (kind, pieces[-1][1] + text)
        else:
            pieces.append((kind, text))

    for i, paragraph in enumerate(Document(path).paragraphs):
        if i:
            add("fixed", "\n")
        for run in paragraph.runs:
            add("field" if is_red(run) and run.text.strip() else "fixed", run.text)
    return pieces


def plain_text(path):
    return "\n".join(p.text for p in Document(path).paragraphs)


def split_at_fields(ops, fields):
    """Split a difference that covers both a field and black text next to it.

    difflib can merge "[ADD_YEAR]," → "2018;" into one block. The black text at
    each end keeps its length in RETURNED (",", one character → ";"), and the
    middle is the client's answer. A block that holds black text between two
    fields stays whole and is reported as a change outside the fields.
    """
    edges = sorted({p for fs, fe, _ in fields for p in (fs, fe)})
    out = []
    for tag, i1, i2, j1, j2 in ops:
        cuts = [p for p in edges if i1 < p < i2]
        if tag == "equal" or not cuts or len(cuts) > 2:
            out.append((tag, i1, i2, j1, j2))
            continue
        head = cuts[0] - i1 if not any(fs <= i1 < fe for fs, fe, _ in fields) else 0
        tail = i2 - cuts[-1] if not any(fs <= i2 - 1 < fe for fs, fe, _ in fields) else 0
        room = j2 - j1
        h = min(head, room)
        t = min(tail, room - h)
        parts = []
        if head:
            parts.append((i1, cuts[0], j1, j1 + h))
        mid_i1 = cuts[0] if head else i1
        mid_i2 = cuts[-1] if tail else i2
        parts.append((mid_i1, mid_i2, j1 + h, j2 - t))
        if tail:
            parts.append((cuts[-1], i2, j2 - t, j2))
        for a1, a2, b1, b2 in parts:
            if a1 == a2 and b1 == b2:
                continue
            sub = "replace" if a1 < a2 and b1 < b2 else ("delete" if a1 < a2 else "insert")
            out.append((sub, a1, a2, b1, b2))
    return out


def map_start(ops, p):
    """Position in RETURNED where the SENT position p begins (inserts at p included)."""
    for tag, i1, i2, j1, j2 in ops:
        if i1 <= p < i2 or i1 == i2 == p:
            return j1 + (p - i1) if tag == "equal" else j1
    return ops[-1][4] if ops else 0


def map_end(ops, p):
    """Position in RETURNED where the SENT position p ends (inserts at p included)."""
    for tag, i1, i2, j1, j2 in reversed(ops):
        if i1 < p <= i2 or i1 == i2 == p:
            return j1 + (p - i1) if tag == "equal" else j2
    return 0


def compare(sent_pieces, returned):
    sent = "".join(text for _, text in sent_pieces)
    fields, pos = [], 0
    for kind, text in sent_pieces:
        if kind == "field":
            fields.append((pos, pos + len(text), text))
        pos += len(text)

    def in_field(i):  # SENT character i is red
        return any(fs <= i < fe for fs, fe, _ in fields)

    def at_field(i):  # an insert at position i touches a field
        return any(fs <= i <= fe for fs, fe, _ in fields)

    ops = SequenceMatcher(None, sent, returned, autojunk=False).get_opcodes()
    ops = split_at_fields(ops, fields)

    # (b) what the client wrote in each field
    answers = []
    for fs, fe, placeholder in fields:
        value = returned[map_start(ops, fs):map_end(ops, fe)].strip()
        if value == placeholder.strip():
            status = "left as sent"
        elif not value:
            status = "erased"
        elif "[" in value and "]" in value:
            status = "partly filled"
        else:
            status = "filled"
        answers.append({"placeholder": placeholder.strip(), "status": status, "value": value})

    # (a) changes outside the fields
    outside = []
    for tag, i1, i2, j1, j2 in ops:
        if tag == "equal":
            continue
        if i1 == i2:
            touches_black = not at_field(i1)
        else:
            touches_black = any(not in_field(i) for i in range(i1, i2))
        if not touches_black:
            continue
        if outside and i1 - outside[-1]["i2"] < MERGE_GAP:
            outside[-1].update(i2=i2, j2=j2)
        else:
            outside.append({"i1": i1, "i2": i2, "j1": j1, "j2": j2})

    def widen(text, i, j):  # 'rch' → 'March': grow to whole words
        while i > 0 and text[i - 1].isalnum() and (i == j or text[i].isalnum()):
            i -= 1
        while j < len(text) and text[j].isalnum() and (i == j or text[j - 1].isalnum()):
            j += 1
        return i, j

    changes = []
    for c in outside:
        c["i1"], c["i2"] = widen(sent, c["i1"], c["i2"])
        c["j1"], c["j2"] = widen(returned, c["j1"], c["j2"])
        a0, a1 = max(0, c["i1"] - CONTEXT), min(len(sent), c["i2"] + CONTEXT)
        b0, b1 = max(0, c["j1"] - CONTEXT), min(len(returned), c["j2"] + CONTEXT)
        changes.append({
            "sent": sent[c["i1"]:c["i2"]],
            "returned": returned[c["j1"]:c["j2"]],
            "sent_context": sent[a0:a1],
            "returned_context": returned[b0:b1],
        })
    return {"changes_outside_fields": changes, "fields": answers}


def compare_files(sent_path, returned_path):
    return compare(segments(sent_path), plain_text(returned_path))


def report(result):
    lines = []
    changes = result["changes_outside_fields"]
    lines.append(f"Changes outside the red fields: {len(changes) or 'none'}")
    for n, c in enumerate(changes, 1):
        lines.append(f"  {n}. sent:     …{c['sent_context']}…".replace("\n", " ¶ "))
        lines.append(f"     returned: …{c['returned_context']}…".replace("\n", " ¶ "))
        lines.append(f"     ({c['sent']!r} → {c['returned']!r})")
    lines.append("")
    lines.append(f"Red fields: {len(result['fields'])}")
    for n, f in enumerate(result["fields"], 1):
        lines.append(f"  {n}. {f['placeholder']}: {f['status']}")
        if f["status"] in ("filled", "partly filled"):
            lines.append(f"     → {f['value']}")
    return "\n".join(lines)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--json"]
    if len(args) != 2:
        sys.exit(__doc__)
    result = compare_files(*args)
    print(json.dumps(result, ensure_ascii=False, indent=2) if "--json" in sys.argv else report(result))
