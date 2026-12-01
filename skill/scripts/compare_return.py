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
- Both files are read as if every tracked change were accepted, hyperlink
  text included.
- difflib finds the long stretches of black text that are unchanged
  (anchors). Between two anchors, the SENT text is aligned with RETURNED
  character by character, with each field matching any text for free: what
  the field matches is the client's answer, and every edit to black text is
  a change outside the fields.
- Text typed right next to a field counts as part of the answer.
"""
import json
import sys
from difflib import SequenceMatcher

from docx import Document
from docx.oxml.ns import qn
from docx.text.run import Run

CONTEXT = 30    # characters shown around a change outside the fields
MERGE_GAP = 10  # changes closer than this in SENT are shown as one (never across a field)
ANCHOR = 5      # unchanged black text shorter than this is re-aligned, not trusted

HIDDEN = {qn("w:del"), qn("w:moveFrom")}  # tracked deletions: not in the accepted text
TRACKED = (qn("w:ins"), qn("w:del"), qn("w:moveFrom"), qn("w:moveTo"))


def is_red(run):
    """Any red shade: the skill uses #cc0000, Word's red is #ff0000."""
    color = run.font.color
    if color is None or color.type is None or color.rgb is None:
        return False
    r, g, b = color.rgb[0], color.rgb[1], color.rgb[2]
    return r >= 0xA0 and g <= 0x60 and b <= 0x60


def visible_runs(paragraph):
    """Runs as Word shows them with all tracked changes accepted.

    paragraph.runs skips runs inside w:hyperlink and w:ins, so walk the XML.
    """
    for r in paragraph._p.iter(qn("w:r")):
        parent = r.getparent()
        while parent is not None and parent is not paragraph._p:
            if parent.tag in HIDDEN:
                break
            parent = parent.getparent()
        else:
            yield Run(r, paragraph)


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
        for run in visible_runs(paragraph):
            add("field" if is_red(run) and run.text.strip() else "fixed", run.text)
    return pieces


def plain_text(path):
    paragraphs = Document(path).paragraphs
    return "\n".join("".join(run.text for run in visible_runs(p)) for p in paragraphs)


def has_tracked_changes(path):
    body = Document(path).element.body
    return any(next(body.iter(tag), None) is not None for tag in TRACKED)


def anchors(sent, returned, field_at):
    """Unchanged stretches of black text, at least ANCHOR characters long."""
    out = []
    for tag, i1, i2, j1, j2 in SequenceMatcher(None, sent, returned, autojunk=False).get_opcodes():
        if tag != "equal":
            continue
        start = None
        for i in range(i1, i2 + 1):  # cut the stretch where it runs into a field
            black = i < i2 and field_at[i] is None
            if black and start is None:
                start = i
            elif not black and start is not None:
                if i - start >= ANCHOR:
                    out.append((start, i, j1 + start - i1, j1 + i - i1))
                start = None
    return out


def cuts(text, k):
    """True when position k falls inside a word."""
    return 0 < k < len(text) and text[k - 1].isalnum() and text[k].isalnum()


# Alignment costs. Deleting black text costs more than inserting, so an extra
# character next to a field is read as typed, not as black text replaced; an
# answer that starts or ends inside a word costs extra.
SUB, INS, DEL, MID_WORD = 3, 2, 4, 3


def align(pattern, returned, j0, j1):
    """Edit-distance alignment of pattern with returned[j0:j1].

    pattern: ("c", sent_pos, char) for black text, ("f", field_index) for a
    field, which matches any text at no cost.
    Returns ({field_index: (start, end)}, [edits as (i1, i2, j1, j2)]).
    """
    n, m = len(pattern), j1 - j0
    INF = float("inf")
    cost = [[INF] * (m + 1) for _ in range(n + 1)]
    step = [[None] * (m + 1) for _ in range(n + 1)]
    cost[n][m] = 0

    def edge(i, j):  # extra cost of a field boundary at returned[j0 + j]
        return MID_WORD if i < n and pattern[i][0] == "f" and cuts(returned, j0 + j) else 0

    for i in range(n, -1, -1):  # cost[i][j]: best cost to align pattern[i:] with returned[j:]
        for j in range(m, -1, -1):
            if i == n and j == m:
                continue
            best, how = INF, None
            if i < n and pattern[i][0] == "f":
                if j < m and cost[i][j + 1] < best:
                    best, how = cost[i][j + 1], "take"
                leave = cost[i + 1][j] + edge(i + 1, j) + edge(i, j)
                if leave < best:
                    best, how = leave, "leave"
            else:
                if i < n and j < m:
                    c = 0 if pattern[i][2] == returned[j0 + j] else SUB
                    c += cost[i + 1][j + 1] + edge(i + 1, j + 1)
                    if c < best:
                        best, how = c, "match" if pattern[i][2] == returned[j0 + j] else "sub"
                if i < n and cost[i + 1][j] + DEL + edge(i + 1, j) < best:
                    best, how = cost[i + 1][j] + DEL + edge(i + 1, j), "del"
                if j < m and cost[i][j + 1] + INS < best:
                    best, how = cost[i][j + 1] + INS, "ins"
            cost[i][j], step[i][j] = best, how

    fields, edits = {}, []
    i = j = 0
    while (i, j) != (n, m):
        how = step[i][j]
        if how in ("take", "leave"):
            f = pattern[i][1]
            start, end = fields.get(f, (j0 + j, j0 + j))
            fields[f] = (start, j0 + j + 1 if how == "take" else end)
            i, j = (i, j + 1) if how == "take" else (i + 1, j)
            continue
        pos = pattern[i][1] if i < n else None
        if how == "match":
            i, j = i + 1, j + 1
            continue
        if how == "sub":
            edits.append((pos, pos + 1, j0 + j, j0 + j + 1))
            i, j = i + 1, j + 1
        elif how == "del":
            edits.append((pos, pos + 1, j0 + j, j0 + j))
            i += 1
        else:  # ins: before pattern[i], or at the end of the region
            edits.append((pos, pos, j0 + j, j0 + j + 1))
            j += 1
    return fields, edits


def slide(sent, returned, field_at, c):
    """Place a pure insert or delete where a reader would: no word cut, and
    starting at a space or line break when possible.

    The same edit can sit in several places when letters repeat: " and good"
    after "kind" is also "d and goo" after "kin".
    """
    i1, i2, j1, j2 = c
    if (i1 == i2) == (j1 == j2):
        return c
    insert = i1 == i2
    text, a, b, other, o = (returned, j1, j2, sent, i1) if insert else (sent, i1, i2, returned, j1)

    def black(*sent_positions):
        return all(field_at[p] is None for p in sent_positions)

    def can_shift(a, b, o):  # move [a, b) one character right
        if not (b < len(text) and o < len(other) and text[a] == text[b] == other[o]):
            return False
        return black(o) if insert else black(a, b)

    while a > 0 and o > 0 and can_shift(a - 1, b - 1, o - 1):
        a, b, o = a - 1, b - 1, o - 1
    spots = [(a, b, o)]
    while can_shift(a, b, o):
        a, b, o = a + 1, b + 1, o + 1
        spots.append((a, b, o))
    clean = [s for s in spots if not cuts(text, s[0]) and not cuts(text, s[1])]
    if not clean:
        return c
    a, b, o = next((s for s in clean if text[s[0]].isspace()), clean[0])
    return (o, o, a, b) if insert else (a, b, o, o)


def widen(sent, returned, c):
    """'rch' → 'March': grow both sides to whole words, but only when the edit
    cuts through a word on either side ('kind' → 'kind and good' stays an insert)."""
    i1, i2, j1, j2 = c
    if cuts(sent, i1) or cuts(returned, j1):
        while i1 > 0 and sent[i1 - 1].isalnum():
            i1 -= 1
        while j1 > 0 and returned[j1 - 1].isalnum():
            j1 -= 1
    if cuts(sent, i2) or cuts(returned, j2):
        while i2 < len(sent) and sent[i2].isalnum():
            i2 += 1
        while j2 < len(returned) and returned[j2].isalnum():
            j2 += 1
    return i1, i2, j1, j2


def compare(sent_pieces, returned):
    sent = "".join(text for _, text in sent_pieces)
    fields, field_at = [], []
    for kind, text in sent_pieces:
        if kind == "field":
            field_at += [len(fields)] * len(text)
            fields.append((len(field_at) - len(text), len(field_at), text))
        else:
            field_at += [None] * len(text)

    # Align each stretch between two anchors.
    spans, edits = {}, []
    ends = [(len(sent), len(sent), len(returned), len(returned))]
    bounds = [(0, 0, 0, 0)] + anchors(sent, returned, field_at) + ends
    for (_, a_i2, _, a_j2), (b_i1, _, b_j1, _) in zip(bounds, bounds[1:]):
        pattern, last = [], None
        for p in range(a_i2, b_i1):
            if field_at[p] is None:
                pattern.append(("c", p, sent[p]))
            elif field_at[p] != last:
                pattern.append(("f", field_at[p]))
            last = field_at[p]
        found, region_edits = align(pattern, returned, a_j2, b_j1)
        for f, span in found.items():
            spans[f] = span
        for k, e in enumerate(region_edits):  # an insert at the region end sits before b_i1
            if e[0] is None:
                region_edits[k] = (b_i1, b_i1, e[2], e[3])
        edits += region_edits

    # (b) what the client wrote in each field
    answers = []
    for f, (fs, fe, placeholder) in enumerate(fields):
        start, end = spans.get(f, (0, 0))
        value = returned[start:end].strip()
        placeholder = placeholder.strip()
        if value == placeholder:
            status = "left as sent"
        elif not value:
            status = "erased"
        elif placeholder in value:
            status = "partly filled"
        else:
            status = "filled"
        answers.append({"placeholder": placeholder, "status": status, "value": value})

    # (a) changes outside the fields: join edits that touch or sit close,
    # unless a field lies between them
    outside = []
    for e in edits:
        if outside:
            i1, i2, j1, j2 = outside[-1]
            between = range(i2, e[0])
            if e[0] - i2 < MERGE_GAP and all(field_at[p] is None for p in between):
                outside[-1] = (i1, e[1], j1, e[3])
                continue
        outside.append(e)

    changes = []
    for c in outside:
        i1, i2, j1, j2 = widen(sent, returned, slide(sent, returned, field_at, c))
        a0, a1 = max(0, i1 - CONTEXT), min(len(sent), i2 + CONTEXT)
        b0, b1 = max(0, j1 - CONTEXT), min(len(returned), j2 + CONTEXT)
        changes.append({
            "sent": sent[i1:i2],
            "returned": returned[j1:j2],
            "sent_context": sent[a0:a1],
            "returned_context": returned[b0:b1],
        })
    return {"changes_outside_fields": changes, "fields": answers}


def compare_files(sent_path, returned_path):
    result = compare(segments(sent_path), plain_text(returned_path))
    result["tracked_changes"] = has_tracked_changes(returned_path)
    return result


def report(result):
    lines = []
    if result.get("tracked_changes"):
        lines.append("Tracked changes found: read as if all were accepted.")
        lines.append("")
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
