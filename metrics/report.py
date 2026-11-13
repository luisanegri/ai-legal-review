#!/usr/bin/env python3
"""Report for the revisar-carta-de-suporte skill.

Reads two files in this folder:
  reviews.jsonl  one line per real review (problem types only, no client data)
  tests.csv      one line per run of the fixed test cases

Usage:
  python3 report.py
      full report
  python3 report.py --log-run <run> <with_skill> <without_skill> <note...>
      appends a test run to the history, e.g.
      python3 report.py --log-run iteration-9 100% 72% "English translation"
"""
import csv
import json
import os
import sys
from collections import Counter, defaultdict
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
REVIEWS = os.path.join(HERE, "reviews.jsonl")
TESTS = os.path.join(HERE, "tests.csv")

RULES = {
    "lives-abroad": "Rule 1: suggests the couple lives outside the US",
    "distance": "Rule 2: distance without visits",
    "generic-sentence": "Rule 3: generic sentence with no situation",
    "timing": "Rule 4: sentence that doesn't make sense in time",
    "who-introduced": "Rule 5: who introduced the couple",
    "milestones": "Rule 6: milestones (dating, engagement, wedding)",
    "contact": "Rule 7: current contact and frequency",
    "repeated-sentence": "Rule 8: sentence repeated across letters",
    "relative-since-birth": "Relative: 'I've known them since birth'",
    "name": "Name (couple or signer)",
    "basic-details": "Basic details (birth, address, contact, declaration)",
    "contradiction": "Contradiction with notes, forms or photos",
    "timeline": "Short or unexplained timeline",
    "irrelevant": "Sentence not about the couple",
    "signed-deadline": "Letter already signed, deadline, translation",
    "wrong-action": "Wrong action in the review (e.g. deleting the signer's sentence)",
    "undated-event": "Trip or event mentioned without month and year",
    "naturalness": "Sentence that doesn't sound natural (English or Portuguese)",
    "other": "Other",
}


def read_reviews():
    if not os.path.exists(REVIEWS):
        return []
    with open(REVIEWS, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def pct(a, b):
    return f"{100 * a / b:.0f}%" if b else "-"


def usage_report(revs):
    print("=" * 64)
    print("REAL USE")
    print("=" * 64)
    if not revs:
        print("No reviews logged yet.\n")
        return
    acc = rej = missed = intro = pend = 0
    by_rule = defaultdict(Counter)
    by_month = defaultdict(Counter)
    for r in revs:
        month = r["date"][:7]
        for a in r.get("findings", []):
            st = a["status"]
            by_rule[a["rule"]][st] += 1
            by_month[month][st] += 1
            if st == "accepted":
                acc += 1
            elif st == "rejected":
                rej += 1
            else:
                pend += 1
        for p in r.get("missed", []):
            k = "introduced" if p.get("introduced") else "missed"
            by_rule[p["rule"]][k] += 1
            by_month[month][k] += 1
            if p.get("introduced"):
                intro += 1
            else:
                missed += 1
    real = acc + missed + intro
    print(f"Reviews: {len(revs)}")
    print(f"Hits (flagged and accepted): {acc}")
    print(f"Errors (flagged and rejected): {rej}")
    print(f"Missed (you or the attorney found them): {missed}")
    print(f"Introduced (problems the review itself created): {intro}")
    if pend:
        print(f"Still pending: {pend}")
    print()
    print(f"Precision (of what I flagged, how much was right): {pct(acc, acc + rej)}")
    print(f"Coverage (of the real problems, how many I found): {pct(acc, real)}")
    print()
    print("By month              hits  errors  missed  introduced  coverage")
    for month in sorted(by_month):
        c = by_month[month]
        r = c["accepted"] + c["missed"] + c["introduced"]
        print(f"  {month}          {c['accepted']:>5}  {c['rejected']:>6}  {c['missed']:>6}  {c['introduced']:>10}  {pct(c['accepted'], r):>8}")
    print()
    print("By problem type (where the skill fails most comes first)")
    rows = []
    for rule, c in by_rule.items():
        fails = c["missed"] + c["introduced"] + c["rejected"]
        rows.append((fails, rule, c))
    for fails, rule, c in sorted(rows, key=lambda x: (-x[0], x[1])):
        name = RULES.get(rule, rule)
        print(f"  {name[:52]:<52} ✓{c['accepted']} ✗{c['rejected']} missed {c['missed']} introd. {c['introduced']}")
    print()


def tests_report():
    print("=" * 64)
    print("FIXED TESTS (made-up cases)")
    print("=" * 64)
    if not os.path.exists(TESTS):
        print("No runs logged yet.\n")
        return
    with open(TESTS, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    print("Date        Run           With skill  Without  Note")
    for r in rows:
        print(f"  {r['date']}  {r['run']:<12}  {r['with_skill']:>10}  {r['without_skill']:>7}  {r.get('note', '')}")
    print()


def log_run(run, with_skill, without_skill, note=""):
    new = not os.path.exists(TESTS)
    with open(TESTS, "a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["date", "run", "with_skill", "without_skill", "note"])
        w.writerow([date.today().isoformat(), run, with_skill, without_skill, note])
    print(f"Logged: {run}")


if __name__ == "__main__":
    if "--log-run" in sys.argv:
        i = sys.argv.index("--log-run")
        a = sys.argv[i + 1:]
        if len(a) < 3:
            sys.exit("usage: report.py --log-run <run> <with_skill> <without_skill> <note...>")
        log_run(a[0], a[1], a[2], " ".join(a[3:]))
    usage_report(read_reviews())
    tests_report()
