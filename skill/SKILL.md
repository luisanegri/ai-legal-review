---
name: revisar-carta-de-suporte
description: Reviews Letters of Support (support letters from relatives and friends) in marriage cases (I-130, AOS, interview) following the attorney's rules, cross-checks dates and names with the MyCase notes and forms and with the case's other letters, and prepares the COMMENTED version in Google Drive with red placeholders and the draft email to the client. Use whenever someone asks to read, review, check or improve a Letter of Support, carta de suporte, carta de apoio or affidavit from a friend or relative of a couple, even without saying "skill" or "knowledge". Examples: "revisa a carta da mãe da Ana no caso Silva", "leia a Letter of Support from Marta Costa no MyCase", "vamos para a próxima carta", "essa carta está boa para mandar?", "can you check this support letter?".
---

# Review a support letter

A support letter is a letter from a relative or friend saying the marriage is
real. The USCIS officer reads it together with photos, forms and the other
letters, so a wrong date or a generic sentence weakens the whole package. The
review has two sides: making the letter concrete (situations the writer lived
through) and making sure nothing in it contradicts the rest of the case.

The user is an assistant who is new to immigration. Explain terms in plain
words, one thing at a time, and show where each fact came from so she can
check it. The attorney (the Dra.) reads in a hurry: anything for her is short,
with the action first.

**Language.** Talk to the user in the language she writes in (Portuguese or
English). The letter keeps the writer's language: placeholders and suggested
wording go in the language of the letter. The client email follows the
language the firm uses with that client.

## 0. Read the rules

Read `references/rules.md` in full before anything else. It holds the
attorney's rules (concrete sentences, never suggest the couple lives outside
the US, milestones, current contact, no sentence shared between letters, file
names, placeholders). This file says **how** to do the review; the rules say
**what** is right. If the two seem to disagree, the rules win, and tell the
user about the difference.

## 1. Find the letter and the case

- **In MyCase:** `list_cases` with `search_starts_with` (the client's name or
  family name), then `list_case_documents`. The same client may have older
  cases: pick the open one that is about the marriage or the interview, and
  confirm if in doubt.
- **Document text:** the firm's plan has no text extraction, so
  `get_document_text` fails. Use `download_document`, fetch the URL with `curl`
  into a new folder in the scratchpad (the URL expires in 5 minutes, fetch it
  right away) and read the PDF with Read. A .docx comes out with
  `textutil -convert txt -stdout`.
- If the user pastes the letter or gives a file, use that and skip MyCase for
  the letter, but still gather the context in step 2 if the case is in MyCase.
- **A letter that came back** (the client returned it, or it came back
  signed): first find the version that went out, in "Sent versions" below.
  Compare with that copy, not with the Google Doc, and don't ask the user
  which file went out when the folder has it.

Client files stay only in the scratchpad. No client data in a repository, the
rules or memory.

## Steps 2 to 7: read the file for this stage

The rest of the review is in its own file, so only the part that applies is
loaded. Read it in full now, then come back here for steps 8 and 9.

| Situation | Read |
|---|---|
| Reviewing a letter, the first time or a later version (steps 2 to 7) | `references/review.md` |
| The client returned the letter with the red fields filled in | `references/client-return.md` (it points to the parts of `review.md` it uses) |

## Sent versions

Each round is a new session, so the record of what went out lives in Drive,
not in the conversation. One folder, created by the skill (the Drive
connector only sees files it created): **`Cartas de suporte - Enviadas`**.
Find it with `search_files` (`title = 'Cartas de suporte - Enviadas'` and
the folder mimeType); create it with `create_file` only if the search comes
back empty.

**Export after every version.** Right after creating or renaming the Doc
(steps 5 and 7), export it: `download_file_content` with `exportMimeType`
`application/vnd.openxmlformats-officedocument.wordprocessingml.document`,
decode the base64 into `~/Downloads/<exact version name>.docx`. That file is
the one for WhatsApp and the MyCase upload, so nobody downloads and renames by
hand. Tell the user where it is.

**Record when it goes out.** When the user says it was sent ("enviei",
"mandei", "a Dra. mandou"):

1. Take the file that actually went out: the export above, or the file the
   user gives (the Dra. sometimes edits in Word and sends hers). If unsure
   which one, ask once.
2. Upload it to the folder with `create_file`: `parentId` = the folder,
   `contentMimeType` = the .docx type, `disableConversionToGoogleType: true`,
   `base64Content` = `sha256:<shasum -a 256 of the file>:<its absolute path>`.
   Title: `<exact version name> - sent <YYYY-MM-DD>`.
3. `update_file` on the copy: `description` = to whom and how (`Sent to
   <client> by email` / `portal` / `WhatsApp`; `Working Doc: <Doc file
   ID>`), and `readOnly: true`, so the copy never changes.
4. Confirm in one line: name, date, recipient.

**Find it again.** For "a carta da X voltou": `search_files` inside the
folder (`parentId`) with `title contains '<signer's name>'` (or the family
name), `orderBy: createdTime desc`. The newest is the version to compare
with; read it with `download_file_content` (no export type: a .docx comes
as-is, save it and run `textutil`). The description gives the working Doc's
ID. Ask only if nothing matches, or if two signers match the name.

## 8. Log the result

Every real review becomes one line in
`~/private/legal/skills/support-letters/metrics/reviews.jsonl`, to
measure over time where the skill gets it right and where it fails. Only
problem types and numbers go in: **no name, date of birth, address or passage
from the letter**. Test runs with made-up data are not logged.

- **When showing the review (step 4)**, append the line with each problem
  flagged as `"status": "pending"`. Format (one JSON line):

  ```json
  {"id": "2026-11-10-a", "date": "2026-11-10", "signer": "petitioner-mother", "language": "en", "lives_nearby": true, "skill_version": "<short hash of the skill repo's last commit>", "findings": [{"rule": "contact", "status": "pending"}], "missed": []}
  ```

  `signer` describes the relationship, never the name: `petitioner-mother`,
  `beneficiary-mother`, `friend`, `petitioner-brother`... `rule` uses the keys
  in `metrics/report.py` (`RULES`): `lives-abroad`, `distance`,
  `generic-sentence`, `timing`, `who-introduced`, `milestones`, `contact`,
  `repeated-sentence`, `relative-since-birth`, `name`, `basic-details`,
  `contradiction`, `timeline`, `irrelevant`, `signed-deadline`,
  `wrong-action`, `undated-event`, `naturalness`, `other`. For a returned
  letter, add `"stage": "client-return"`.

- **During the conversation**, update the same line:
  - the user followed the suggestion → `accepted`; disagreed → `rejected`;
  - the user or the attorney pointed out something the review missed → add it
    to `missed` with `"introduced": false`;
  - the problem was created by the review itself (a sentence you wrote,
    something you deleted that you shouldn't have) → `"introduced": true`.

  Don't ask item by item: infer it from what she did. At the end, if any
  finding is still `pending`, ask once, with buttons, whether the attorney
  asked for any change afterwards.

- To see the statistics:
  `python3 ~/private/legal/skills/support-letters/metrics/report.py`.

## 9. Wrap up

If the review taught something that applies to other letters, offer to add it
to `references/rules.md` (in English, with made-up examples, never case data).
A new rule is a skill change: add a test case or check for it, run
`./run-tests support-letters` from `~/private/legal`, and commit on a
branch.
