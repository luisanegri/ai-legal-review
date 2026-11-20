# Changelog: support-letters

Each version is tagged in git (`support-letters-vN`). The live version is whatever is on `main`: Claude Code loads the skill through a symlink.
To roll back: `git revert` the change on `main`, or check out the previous tag's `skills/support-letters/skill/`.

Test history: `metrics/test-history.csv` (repo root); before 2026-11-13, `metrics/legacy/support-letters-tests.csv`.

## v3 (2026-11-20) · on branch `support-letters-short-sentences`

- **What:** rule 12, "one idea per sentence": split long sentences joined by commas or "e", make the subject explicit; a line in "Check before sending" and a bullet in SKILL.md "Natural English". New case `client-return-portuguese-long-sentences`.
- **Why:** before signing a Portuguese letter, the Dra. split 4 run-on sentences that the review had let through (found by comparing the signed letter with the Drive FINAL; logged as a missed `naturalness`).
- **Tests:** 49/49 checks in 6 cases (`workspace/run-20261120-184646`), without the skill 30/49, 7.2 min, $2.98. New case: 8/8 with the skill, 3/8 without (fails checks 1–5).

## v2 (2026-11-19) · merged in PR #4

- **What:** the attorney's rules moved from `knowledge/cartas-de-suporte.md` (Portuguese, separate repo) into `skill/references/rules.md`, translated to English. `tests/context.txt` removed; the test-reminder hook watches `skill/references/`.
- **Why:** a rule change now goes through the gate like any other skill change; the skill no longer depends on a file outside the repo (Roadmap, Level 2, step zero).
- **Tests:** 32/32 checks in 4 cases (`workspace/run-20261119-180753`). Baseline without the skill: 19/32.
- **New checks (same day):** rules 6, 9, 10, 11 and chronological order (friend 8–10, new case `short-relationship-mother-no-english`); coverage table in the README. 40/41 (`workspace/run-20261119-212305`), without the skill 27/41, $2.50 at list price. The one failure, short 2: the skill asks about the engagement in a two-month relationship (rule 6 vs rule 9).
- **Rule 6 clarified (same day):** rule 9 comes first when the couple's relationship is short; "short" is about the couple, not about when the writer met them. A first wording broke local-mother check 3 (the gate caught it, 2 of 3 runs); the clarified one passes local-mother and short 17/17 (`--case`, $0.87). Full run happens at push.

## v1 (2026-11-13)

- **What:** skill text translated to English; answers in the user's language. Tests moved to the shared format, with checks for the answer's language.
- **Why:** one language and one test format for all the firm's skills (Roadmap, Level 0).
- **Tests:** 32/32 checks in 4 cases (`workspace/iteration-9`). Baseline without the skill: 72%.

## Before versioning (2026-11-10 to 2026-11-11)

- First version: review against the attorney's rules, cross-check with the case records, COMMENTED version and client email.
- Ask only for what the person has to tell; a new COMMENTED version on every change.
- File names by phase (COMMENTED, REVISED, FINAL), one file per letter, client returns.
- Natural English; every event has a date, checked against the photos and the letter date.
- Photo captions required in every review.
- **Tests:** 95% → 100% across iterations 1–8; baseline 79% → 72% as cases got harder.
