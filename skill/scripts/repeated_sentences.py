#!/usr/bin/env python3
"""List sentences of one support letter that repeat sentences of the case's other letters.

Usage:
    python3 repeated_sentences.py LETTER.txt OTHER.txt [OTHER.txt ...]

All files are plain text in English (translate a Portuguese letter literally
first). Two sentences count as repeated when they share a run of
MIN_RUN words in a row, or when their word sequences are at least
MIN_RATIO alike. The model still reads the pairs: a shared run can be only the
couple's names, and two sentences can share a structure without sharing words.
"""
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path

MIN_RUN = 5        # words in a row shared by the two sentences
MIN_RATIO = 0.6    # difflib ratio over the word lists
MIN_WORDS = 5      # shorter sentences ("Dear Officer,", "Sincerely,") are skipped

# Sentences every letter must have: repeating them is expected.
BOILERPLATE = ("penalty of perjury", "to whom it may concern", "subject:")


def split_sentences(text):
    """Sentences of a letter. Lines without a full stop (address, signature) are their own sentence."""
    text = re.sub(r"\[[^\]]*\]", " ", text)  # placeholders are not the writer's words
    sentences = []
    for line in text.splitlines():
        for part in re.split(r"(?<=[.!?])\s+", line):
            part = part.strip()
            if part:
                sentences.append(part)
    return sentences


def words(sentence):
    return re.findall(r"[a-z0-9']+", sentence.lower().replace("’", "'"))


def countable(sentence):
    low = sentence.lower()
    return len(words(sentence)) >= MIN_WORDS and not any(b in low for b in BOILERPLATE)


def longest_run(a, b):
    """Longest run of words in a row that both word lists share."""
    m = SequenceMatcher(None, a, b, autojunk=False).find_longest_match(0, len(a), 0, len(b))
    return a[m.a:m.a + m.size]


def compare(a, b):
    """Why sentences a and b count as repeated, or None."""
    wa, wb = words(a), words(b)
    run = longest_run(wa, wb)
    if len(run) >= MIN_RUN:
        return f'{len(run)} words in a row: "{" ".join(run)}"'
    ratio = SequenceMatcher(None, wa, wb, autojunk=False).ratio()
    if ratio >= MIN_RATIO:
        return f"similar word sequence ({ratio:.2f})"
    return None


def find_pairs(letter_text, others):
    """others: {name: text}. Returns [(sentence, other_name, other_sentence, reason)]."""
    pairs = []
    for s in filter(countable, split_sentences(letter_text)):
        for name, text in others.items():
            for o in filter(countable, split_sentences(text)):
                reason = compare(s, o)
                if reason:
                    pairs.append((s, name, o, reason))
    return pairs


def cell(text):
    return text.replace("|", "\\|")


def main(argv):
    if len(argv) < 3:
        print((__doc__ or "").strip(), file=sys.stderr)  # __doc__ is None under python -OO
        return 2
    letter = Path(argv[1])
    others = {Path(p).name: Path(p).read_text(encoding="utf-8") for p in argv[2:]}
    pairs = find_pairs(letter.read_text(encoding="utf-8"), others)
    if not pairs:
        print(f"No repeated sentences between {letter.name} and {', '.join(others)}.")
        print("Still read the opening, last-meeting, contact and closing sentences: "
              "same structure with other words is not caught here.")
        return 0
    print(f"{len(pairs)} possible repeat(s) in {letter.name}:\n")
    print(f"| {letter.name} | Other letter | Its sentence | Why |")
    print("|---|---|---|---|")
    for s, name, o, reason in pairs:
        print(f"| {cell(s)} | {name} | {cell(o)} | {cell(reason)} |")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
