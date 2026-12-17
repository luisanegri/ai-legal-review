# Support letters

> **The code behind the case study [AI legal review](#) on Dive Studio.**
> Every rule the attorney gives becomes a test. Every real review becomes a
> record. This repo shows both: the skill, its test cases and its metrics, with
> the full history from the first commit.
>
> It was extracted from a private monorepo, so it's here to be read, not run.
> The test runner (`run-tests`), the grader and the Google Drive tracker script
> stayed behind, so some paths in the skill point to files that aren't here.
> All test data is made up. The real-use log keeps only problem types, never
> client data.
>
> **Where to start:**
> - `skill/references/rules.md`: the attorney's rules. The table below shows
>   which check covers each one.
> - `tests/brother-trip-contradicts-travel-records/`: the test case shown on the
>   evals page, with its input files and pass/fail checks.
> - `tests/unit/`: unit tests for the parts that run as code, like the
>   repeated-sentence check.
> - `CHANGELOG.md`: every version, what changed and what the tests showed.
> - `metrics/reviews.jsonl`: one line per real review.

Claude Code skill `revisar-carta-de-suporte`: reviews Letters of Support in
marriage cases, following the attorney's rules in
`skill/references/rules.md` (moved from the knowledge repo on 2026-11-19, so
the tests cover them).

## Folders

- `skill/`: the skill. `SKILL.md` is a short index (steps 0, 1, 8, 9 and a
  table saying which stage file to read); `references/review.md` has the
  review (steps 2 to 7); `references/rules.md` has the attorney's rules.
  New stages (client return, signed letter) get their own file in
  `references/`, so `SKILL.md` stays short. Installed with a symlink:
  `~/.claude/skills/revisar-carta-de-suporte -> skill/`.
- `tests/`: 9 cases with **made-up** data, each with `prompt.md`, `files/`
  and `checks.md`, plus unit tests in `tests/unit/`.
- `metrics/`: `reviews.jsonl` (one line per real review, problem types only,
  no client data) and `report.py`. Test history: `metrics/test-history.csv` at
  the repo root (runs before 2026-11-13: `metrics/legacy/support-letters-tests.csv`).
- `metrics/test-reminder.sh`: Claude Code hook. When `SKILL.md` or the rules
  change, Claude runs the tests before finishing.
- `workspace/`: test run output. Not tracked.

## Which rules have a test

Every rule in `skill/references/rules.md` should have at least one check, or it
can break without anyone noticing. Update this table when a rule or a check
changes. Cases: **friend** = `friend-who-introduced-consular`, **local** =
`local-mother-signed-letter`, **mother** = `mother-in-portuguese-repeated-sentences`,
**short** = `short-relationship-mother-no-english`, **client** =
`client-return-unnatural-english`, **brother** = `brother-trip-contradicts-travel-records`, **long** =
`client-return-portuguese-long-sentences`.

Each row is a rule or a step from `skill/references/rules.md`: some came from
the attorney's reviews, others from what real use showed. The skill applies all
of them. **Tested?** says whether an automated check covers the rule; the last
three are still checked by a person.

| Rule | Tested? | Case · check |
|---|---|---|
| Minimum elements (birth, contact, declaration) | ✅ | friend 6 |
| Parent: no "known since birth" | ✅ | local 2, mother 3 |
| Never say the couple lives abroad | ✅ | friend 2 |
| Visits after one of them left the US | ✅ | friend 5 |
| Keep the sentimental sentence, ask for a situation | ✅ | local 4, friend 3 |
| The sentence makes sense in time | ✅ | friend 3, mother 4 |
| Who introduced the couple | ✅ | friend 4 |
| Milestones (dating, engagement, wedding date and city) | ✅ | friend 10, short 5 |
| Current contact and how often | ✅ | local 5, mother 7 |
| No sentence repeated across letters (also across languages) | ✅ | mother 5 |
| Ask only for what the person has to tell | ✅ | short 2, 3, 4 |
| What they saw, not what they were told | ✅ | friend 8 |
| Name the places | ✅ | friend 9 |
| One idea per sentence | ✅ | long 1–6 |
| Chronological order | ✅ | short 1 |
| Cross-check dates with photos and forms | ✅ | local 6, 9, 10; mother 4 |
| Cross-check with I-94 history, bookings and message screenshots | ✅ | brother 1–3 |
| A fact with no evidence is not a problem | ✅ | brother 5 |
| Review lists the sources it checked | ✅ | brother 6 |
| Placeholders in the letter's language; suggestions as examples | ✅ | mother 1, short 6, friend 5 |
| Keep the signer's words when fixing English | ✅ | client 1–5 |
| "Letter of Support" in the Subject, never "Affidavit" | ❌ checked by hand | — |
| File names (COMMENTED, REVISED, FINAL) | ❌ checked by hand | — |
| Email to the client | ❌ checked by hand | — |

## See the statistics

```
python3 metrics/report.py
```

## After changing the skill

From the repo root:

```
./run-tests support-letters
```

It records the run in `metrics/test-history.csv` and fails if a check that
passed before now fails.
