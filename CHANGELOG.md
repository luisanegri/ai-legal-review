# Changelog: support-letters

Each version is tagged in git (`support-letters-vN`). The live version is whatever is on `main`: Claude Code loads the skill through a symlink.
To roll back: `git revert` the change on `main`, or check out the previous tag's `skills/support-letters/skill/`.

Test history: `metrics/test-history.csv` (repo root); before 2026-11-13, `metrics/legacy/support-letters-tests.csv`.

## v9 (2026-12-01) · branch support-letters-case-setup

- **What:** new "Case setup" section in SKILL.md, run before the first review of a case: Drive folder `Case - <client>` for the letters' Docs, a Letters Tracker in the firm's Controle folder (one subfolder per case; the connector can create there but not see hand-made files, so when it finds no tracker it asks once: has spreadsheet / has folder / create all; tabs copied from the template "AOS Marriage Letters Tracker Template" through the Sheets connector, Settings first; script bound with `automations/letters-tracker/bind.sh`), one tracker row per letter already in MyCase (status `🔍 With us: review`, C written by the skill because `onEdit` only runs on a person's edit), and a Google Doc with the letter exactly as received. review.md step 5 now edits that Doc (`update_doc`) and renames it COMMENTED, instead of creating a new Doc with the changes.
- **Why:** Quest Log task "Cartas de Suporte: primeira etapa criar Controle de Cartas". Version history of the Doc keeps the original and the commented letter; each case gets its tracker without anyone copying it by hand.
- **Limits:** the Drive connector can't see or copy the template (only files it created), so tabs are copied one by one and the script is added with clasp (needs a shell and `clasp login` as lnegri@). Test runs have no connectors or shell, so the tests check that the review didn't change, not the setup calls; setup was tested by hand on test sheets (tabs, formulas, bind, date stamp and capitalization on a manual edit).
- **Tests:** 75/75 checks in 9 cases (`workspace/run-20261201-180055`, tracker in Controle), without the skill 50/75, 4.1 min, $4.58. Same as v8. First version (tracker in the Case folder): 75/75, `run-20261201-174834`.
- **Real use (2026-12-03, I-751, friend's letter):** "create all" built the Case folder, the Controle subfolder and the tracker (tabs in order, formulas working, one row per letter, dates as dates); the Doc kept the original and became COMMENTED in its history. 13.8 min. Two gaps for a next version: `bind.sh` failed once on an expired clasp login (`invalid_rapt`; worked after `clasp login`), so the skill should check the login first and give the command; a letter already reviewed before (COMMENTED in MyCase) still got `🔍 With us: review`, so the status should follow what MyCase already holds.

## v8 (2026-11-30) · merged in PR #16

- **What (step 1):** `skill/scripts/compare_return.py SENT.docx RETURNED.docx [--json]` compares the letter the client returned with the version sent. It lists (a) changes outside the red fields, with context, and (b) each red field as filled / left as sent / erased / partly filled, with the answer. Red runs in SENT (any red shade; the skill uses #cc0000) are the fields; RETURNED is read as plain text, because the client may type in black and Word re-splits runs. Character diff (difflib); the black text around each field anchors the answer; a diff block that mixes a field and its neighbouring black text is split at the field edge, so a comma changed right after a field is still reported.
- **Why:** Quest Log task "Support letters: checar o retorno do cliente e a carta assinada", step 1. Not wired into SKILL.md yet (step 2, `references/client-return.md`).
- **Limit:** paragraphs only (no tables, headers or footnotes). Text typed right next to a field counts as part of the answer. A change Word makes on its own (straight → curly quotes) shows as a change outside the fields.
- **Tests (step 1):** unit 24/24 (15 new, made-up letters built by `tests/unit/fixtures/make_letters.py`). A change is shown as whole words (`March → May`, not `rch → y`).
- **What (step 2):** new `references/client-return.md`, read when the client returns the letter filled in (new row in SKILL.md's table; review.md step 7 points to it). Get the sent copy and the return, run `compare_return.py` (by hand if no shell or not a .docx), review only what is new: changes outside the fields against the case, the answers with review.md step 3, fields left blank with the interview date. Two tables (changes outside, fields), next version `REVISED v<n>`, draft email only for what the signer must fix. New case `client-return-changed-date-blank-field` (move-in date changed outside a field, answer without month/year, field left blank, interview 72 days away); the test hands over the script's real output as a file, since test runs have no shell.
- **Tests (step 2):** new case 10/10, without the skill 8/10 (misses the version name and "don't sign yet" in the email), `workspace/run-20261130-200931`, $0.62. Full run: 74/75 in 9 cases (`workspace/run-20261130-210544`), without the skill 50/75, 5.5 min, $5.39. The one miss: `client-return-portuguese-long-sentences` check 5 (a split sentence changed the signer's words) failed 1 of 3 runs, so the gate passed; watch it, since that case now goes through client-return.md.
- **Review fixes (/code-review, 6 important + 2 nits):** the answer is no longer found by splitting diff blocks at field edges. Unchanged black text of 5+ characters anchors the two texts; between anchors, an edit-distance alignment treats each field as free wildcard text (costs: substitution 3, insertion 2, deletion 4, answer edge inside a word +3). Fixes: deleted punctuation after a field cut the answer; close fields with edited text between them reported "erased"; black edits next to a field were folded into the answer or merged across it. Tracked changes are read as accepted (and flagged in the report); hyperlink text is read on both sides. Pure inserts/deletes sit at word boundaries (`' very' → ''`, not `' very' → 'a'`). "Partly filled" only when the placeholder is still in the answer. client-return.md: save the letter as text before `repeated_sentences.py`.
- **Tests (review fixes):** unit 38/38 (14 new; 11 failed before the fix). Full run 75/75 in 9 cases (`workspace/run-20261130-214110`), without the skill 50/75, 3.7 min, $4.26. Speed: ~0.2 s for a letter; worst case (whole letter rewritten, no anchors) ~5 s. The skill cases still get the script's saved output, so only the unit tests guard the script.

## v7 (2026-11-25) · merged in PR #15

- **What:** new "Sent versions" section in SKILL.md. After every version (steps 5 and 7) the skill exports the Doc as `.docx` with the exact version name to `~/Downloads`. When the user says it went out, it uploads the file that actually went out (the export, or the Dra.'s Word file) to the Drive folder `Cartas de suporte - Enviadas`, titled `<version> - sent <date>`, with the recipient and the working Doc's ID in the description, locked read-only. In a new session, step 1 finds the newest sent copy for that signer and compares the return with it. It asks only when nothing matches. review.md steps 5 and 7 point to it. New case `client-return-finds-sent-version`.
- **Why:** Quest Log task "Support letters: checar o retorno do cliente e a carta assinada", step 0b. Each round is a new session, and the version that went out was lost (task 84). The folder is created by the skill because the Drive connector only sees files it created.
- **Limit:** the test hands over the folder search as a file, so it checks the choice (newest copy, right signer, Doc out of date), not the Drive calls. Without the skill the model also picks the right copy (checks 1–3 pass). It fails on the version name and on asking for a signature. The export, upload and lock need a real round.
- **Tests:** reference on main 65/65 (`workspace/run-20261125-214019`, $3.74). Branch: 65/65 checks in 8 cases (`workspace/run-20261125-203014`), without the skill 42/65, 3.0 min, $3.80. The first run (`run-20261125-202648`, 64/65) failed new check 5. The check was wrong: rule 7 asks when the writer last saw the couple, and the skill asked exactly that. Check fixed.

## v6 (2026-11-25) · merged in PR #14

- **What:** SKILL.md split, text unchanged. SKILL.md (390 → 103 lines) keeps steps 0, 1, 8 and 9 plus a table saying which stage file to read; steps 2 to 7 moved word for word to `references/review.md` (checked with `diff` against main).
- **Why:** Quest Log task "Support letters: checar o retorno do cliente e a carta assinada", step 0a. The next stages (client return, signed letter) would push SKILL.md past ~500 lines, and SKILL.md loads in full on every run. Each stage now gets its own file, read only when it applies.
- **Tests:** 57/57 checks in 7 cases (`workspace/run-20261125-195613`), without the skill 36/57, 2.9 min, $3.22. Same as v5 (56/57, friend 10 unstable). The run keeps only outputs, so whether the model opened `review.md` is inferred from the results, not logged.

## v5 (2026-11-25) · merged in PR #12

- **What:** SKILL.md step 2 names the three sources from the rules' table it did not mention (I-94 travel history and USCIS notices, tickets and bookings, message screenshots), each opened only when the letter has a fact it can check, with where to look in MyCase. The review ends with a "Sources checked" line (read / not found / not needed). rules.md's table now also lists Important Dates and the I-130/I-130A. New case `brother-trip-contradicts-travel-records`.
- **Why:** Quest Log task "Improve the Support Letter skill", part 2 (which evidence does the skill really check?). Audit: the rules list 8 sources, step 2 named 6, and the 3 missing ones had no test.
- **Finding:** the old skill (v4) already passes the new case 8/8 (`workspace/run-20261125-141254` and `-141439`): step 0 reads the rules in full, and their table covers the 3 sources. The change makes the MyCase search explicit, which the local test can't measure (no MyCase in test runs). Without the skill: 6/8 (writes the evidence dates as final text; misses the placeholder language).

## v4 (2026-11-24) · merged in PR #11

- **What:** `skill/scripts/repeated_sentences.py` compares every sentence of the letter with every sentence of the case's other letters (5+ words in a row, or difflib ratio ≥ 0.6; perjury declaration and lines under 5 words skipped). Rule 8 in SKILL.md runs it first; the model filters the pairs and still checks shared structure by hand. Run again after creating the COMMENTED (step 5) and after every change (step 7). Unit tests in `tests/unit/` (9, free).
- **Why:** rule 8 is where the skill fails most in real use (2 missed, 2 created by the review itself, `metrics/report.py`). Comparing all pairs is mechanical, so code does it exactly; judgment stays with the model. First item of Quest Log task "Improve the Support Letter skill" (part 1, scripted steps).
- **Limit:** test runs have no shell, so the gate tests the SKILL.md text with the hand fallback, not the script. The script is covered by the unit tests only. On the Helena test letter (translated) it finds 2 of the 3 expected repeats; the third shares only structure.
- **Tests:** 49/49 checks in 6 cases (`workspace/run-20261124-210958`), without the skill 30/49, 2.5 min, $2.48. Unit tests 9/9.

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
