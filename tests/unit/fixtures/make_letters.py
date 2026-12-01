#!/usr/bin/env python3
"""Build made-up .docx letters for the compare-return unit tests.

Run once: python3 make_letters.py  (writes the .docx files next to this script).
Every name and fact is invented.

sent.docx is the version the firm sent: black text plus red bold placeholders.
Each returned_*.docx is one way a client sends it back.
"""
from pathlib import Path

from docx import Document
from docx.shared import RGBColor

HERE = Path(__file__).parent
RED = RGBColor(0xFF, 0x00, 0x00)

P1 = "I have known Ana Lima since 2015, when we worked together in Boston."
P2_BEFORE = "I met her husband, Lucas Prado, at their engagement party in "
P2_PH = "[ADD_MONTH_AND_YEAR]"
P2_AFTER = ", and I saw right away how much they cared for each other."
P3_BEFORE = "One moment that stayed with me: "
P3_PH = "[DESCRIBE_ONE_MOMENT_FROM_THE_WEDDING]"
P4 = "I declare under penalty of perjury that the foregoing is true and correct."

MONTH = "June 2019"
MOMENT = "During the toast, Lucas thanked Ana's grandmother in Portuguese."


def red(paragraph, text):
    run = paragraph.add_run(text)
    run.bold = True
    run.font.color.rgb = RED
    return run


def black(paragraph, text):
    return paragraph.add_run(text)


def letter(p2_fill, p3_fill, p2_after=P2_AFTER, split_runs=False):
    """p2_fill / p3_fill: (text, "red" | "black") or None to keep the placeholder."""
    doc = Document()
    p = doc.add_paragraph()
    if split_runs:  # Word splitting plain text into several runs
        black(p, P1[:20])
        black(p, P1[20:41])
        black(p, P1[41:])
    else:
        black(p, P1)

    p = doc.add_paragraph()
    black(p, P2_BEFORE)
    if p2_fill is None:
        red(p, P2_PH)
    else:
        text, color = p2_fill
        if color == "red" and split_runs:  # one placeholder answer in two runs
            red(p, text[:4])
            red(p, text[4:])
        else:
            (red if color == "red" else black)(p, text)
    black(p, p2_after)

    p = doc.add_paragraph()
    black(p, P3_BEFORE)
    if p3_fill is None:
        red(p, P3_PH)
    else:
        text, color = p3_fill
        (red if color == "red" else black)(p, text)

    doc.add_paragraph(P4)
    return doc


VARIANTS = {
    # what the firm sent
    "sent.docx": letter(None, None),
    # filled in, answers stay red (Word keeps the format), runs split differently
    "returned_ok_red.docx": letter((MONTH, "red"), (MOMENT, "red"), split_runs=True),
    # filled in, client typed the answers in black
    "returned_ok_black.docx": letter((MONTH, "black"), (MOMENT, "black")),
    # filled in, but a comma outside the red fields was changed to a semicolon
    "returned_comma.docx": letter(
        (MONTH, "red"), (MOMENT, "red"),
        p2_after="; and I saw right away how much they cared for each other.",
    ),
    # first field filled, second left exactly as sent
    "returned_one_blank.docx": letter((MONTH, "red"), None),
    # first field filled, second deleted (nothing typed in its place)
    "returned_one_deleted.docx": letter((MONTH, "red"), ("", "red")),
}


if __name__ == "__main__":
    for name, doc in VARIANTS.items():
        doc.save(HERE / name)
        print("wrote", name)
