# Support letters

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
- `tests/`: 7 cases with **made-up** data, in the shared format
  (`prompt.md`, `files/`, `checks.md`; see the repo README).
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
`client-return-unnatural-english`, **brother** = `brother-trip-contradicts-travel-records`.

| Rule | Tested? | Case · check |
|---|---|---|
| Minimum elements (birth, contact, declaration) | ✅ | friend 6 |
| Parent: no "known since birth" | ✅ | local 2, mother 3 |
| 1. Never say the couple lives abroad | ✅ | friend 2 |
| 2. Visits after one of them left the US | ✅ | friend 5 |
| 3. Keep the sentimental sentence, ask for a situation | ✅ | local 4, friend 3 |
| 4. The sentence makes sense in time | ✅ | friend 3, mother 4 |
| 5. Who introduced the couple | ✅ | friend 4 |
| 6. Milestones (dating, engagement, wedding date and city) | ✅ | friend 10, short 5 |
| 7. Current contact and how often | ✅ | local 5, mother 7 |
| 8. No sentence repeated across letters (also across languages) | ✅ | mother 5 |
| 9. Ask only for what the person has to tell | ✅ | short 2, 3, 4 |
| 10. What they saw, not what they were told | ✅ | friend 8 |
| 11. Name the places | ✅ | friend 9 |
| Chronological order | ✅ | short 1 |
| Cross-check dates with photos and forms | ✅ | local 6, 9, 10; mother 4 |
| Cross-check with I-94 history, bookings and message screenshots | ✅ | brother 1–3 |
| A fact with no evidence is not a problem | ✅ | brother 5 |
| Review lists the sources it checked | ✅ | brother 6 |
| Placeholders in the letter's language; suggestions as examples | ✅ | mother 1, short 6, friend 5 |
| Keep the signer's words when fixing English | ✅ | client 1–5 |
| "Letter of Support" in the Subject, never "Affidavit" | ❌ later | — |
| File names (COMMENTED, REVISED, FINAL) | ❌ later | — |
| Email to the client | ❌ later | — |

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
