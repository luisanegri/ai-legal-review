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

Client files stay only in the scratchpad. No client data in a repository, the
rules or memory.

## 2. Gather what will be cross-checked

Before giving an opinion, read the sources that say what is true in the case.
The rules have the full table; in practice, in MyCase:

| Source | What for |
|---|---|
| **Important Dates and Information** (interview folder) | The couple's dates, address, when they moved in together, points already raised |
| **Case notes** (`list_case_notes`) | Events (parties, trips), documents requested (for example, message screenshots) |
| **Form I-130** (Forms Submitted) | Both full names, wedding date and city, address history, **petitioner's parents** |
| **Form I-130A** | **Beneficiary's parents** (the mother appears under her maiden name) |
| **The case's other letters** | The same fact told the same way; repeated sentences |
| **Photographic Evidence** (captions, even the draft) | Date, place and **who appears** in each photo |

An empty field in Important Dates is information: if the date they met or
started dating is blank, say so and ask the couple.

**The photos are required, in every review.** The officer sees the photos
together with the letters, and any fact that doesn't match must be found
first. The file is large (images), but only the captions matter:
`textutil -convert txt -stdout <file.docx> | grep -E "^Photo"`. For each fact
in the letter (event, trip, date, place, who was there), find the matching
caption and check:

- **who appears**: "I looked after the dogs while they went to Disneyland"
  against a photo "with her mom at Disneyland" is a contradiction;
- **date and place**: same month and city;
- **caption year**: a caption with an impossible year (a 2025 party dated
  2026) is a caption error, to fix before it goes to USCIS.

A fact with no photo is not a problem (not everything gets recorded). In the
review, report what matches, what contradicts and the captions with errors.

The forms are usually multi-page PDFs: read only the pages with names, the
marriage and the parents (I-130 pages 1 to 6; I-130A pages 1 and 2).

**Three more sources, only when the letter needs them.** The rules' table
also lists these. They are scattered or large, so open each one only when the
letter has a fact it can check:

| The letter mentions… | Read | Where in MyCase |
|---|---|---|
| A meeting, trip or event that depends on someone being in the US (a first meeting, a holiday together, a visit) | **Immigration history**: I-94 travel history, USCIS notices | Folder **USCIS Notices**; search the documents for "I-94" |
| A trip with a date or a route | **Tickets and bookings** | Search for "booking", "ticket", "itinerary", "boarding" or the destination |
| A message, call or video ("he texted me when…") | **Message screenshots** | Search for "messages", "WhatsApp", "screenshots"; the notes say if they were requested |

The immigration history sets the outer limits: nothing in the US can happen
before the beneficiary's first entry or while they were outside the country.
Not finding one of these files is not a problem: say so in "Sources checked"
(step 4).

## 3. Review

Follow the rules' checklist ("Check before sending" and the numbered
rules). Mistakes that have already happened in this review and deserve
attention:

- **Timeline.** Add up the dates: if the writer met the spouse two months
  before the wedding, the letter needs to explain it (how long they had been
  dating, why they only met then).
- **What was possible.** The writer says she stayed at her son's home in
  November, but the couple only moved in together in December: no placeholder
  may suggest they lived together. A sentence like "before the wedding I met
  his family" can't stay if the family only arrived later.
- **Signer's name.** Compare with the I-130 or I-130A (middle name, maiden
  name). Maiden name vs married name is not a contradiction; a missing middle
  name is something to confirm with the ID.
- **Letter already signed and interview date.** If the letter came signed,
  any change needs a new signature; say how many days are left until the
  interview. A letter the client returns with the red fields filled in is
  **never** signed at that stage (the firm reviews it first, then asks for
  more or sends it to be signed): don't flag a missing signature there.
- **Letter in another language.** It needs a certified translation. The
  review is in the original language, with placeholders in that language.
- **How much to ask for (rule 9 in the rules).** Before writing
  placeholders, size up the relationship: if the couple married a few months
  after meeting, the part before the wedding gets **a single placeholder**,
  about the little the writer lived through (a dinner, a meeting). Don't ask
  for what the firm already knows (notes, interview, what the attorney said)
  and don't ask for contact that doesn't exist (someone who doesn't speak one
  spouse's language only talks with both if someone translates, and that is
  occasional, not frequent). When showing the review, say how many
  placeholders the letter will have: if it goes over about 8, ask whether
  some can be merged.
- **A field the signer left unanswered.** On a returned letter, if the
  signer skipped part of a placeholder (gave the "how" but not the "when"),
  check the interview date before asking again. With the interview a few
  days away, don't send the letter back for it: leave the fact without the
  missing detail and tell the user.

### Every event with a date

Every trip, party, visit or meeting the letter mentions needs **month and
year** (and place), not only those from the time apart. Without a date, the
officer can't tie the fact to the photos and bookings, and "when was this?"
is the first question anyone asks when reading it (it happened with a trip to
Sedona mentioned without a date).

For each undated event:

1. Look for the date in the other evidence: Photographic Evidence captions
   (read only the captions: `textutil -convert txt` and `grep` for the place),
   notes, bookings, the other letters.
2. Check that the date **fits the letter's date**: a letter dated August
   can't tell of a trip the photos show in October. If it doesn't fit, flag it
   as a contradiction.
3. Suggest the date as a short placeholder, with what you found as an example
   ("[CONFIRM_MONTH_AND_YEAR — e.g., in October 2026]"). If the user confirms
   it is that one, it can become plain text.

### Natural English (attorney, 11/11/2026)

The officer reads the letter in English, and a sentence that doesn't sound
natural draws as much attention as a wrong date. Read sentence by sentence,
asking "would an American write it this way?". Look especially for:

- a word repeated in the same sentence ("João asked… for our blessing **for
  João** to marry Ana");
- a literal or odd expression ("travelling **for a lot of** November",
  "looked **at us in our eyes**", "**admired** our foods", "exchang**ing** of
  vows");
- a wrong tense ("to see if they **are**" in a past account; "**Since** their
  marriage, they **come** over" needs "have come");
- constructions a native speaker avoids ("as good **of** a match", "**if**"
  instead of "whether", "piggy back");
- long sentences carrying two ideas, or with no clear subject (rule 12):
  split them, mostly in Portuguese letters that will be translated.

Change as little as possible to sound natural, keeping the writer's words and
tone. Show each change in a "as it is → suggestion" table and say **who wrote
the passage** (the signer or the review): the user needs to know when the
mistake was ours. This applies to letters in Portuguese too (a sentence a
Brazilian wouldn't say), keeping in mind they will still be translated.

Always do this read, and with more care when the client returns the letter
filled in: the new text is all theirs and nobody has read it yet.

### Sentences repeated across letters (rule 8)

This is the mistake that slips through most, because nobody checks sentence
by sentence. Do the comparison systematically, against every other letter in
the case (the originals and the COMMENTED versions):

1. **Run the script first.** Save each letter as plain text in English in
   the scratchpad (a letter in another language: translate each sentence
   literally, the way a translator would). Only letters from **other
   signers** go in: an earlier version of the same letter repeats everything.
   Then run:

   ```
   python3 scripts/repeated_sentences.py <this-letter.txt> <other-letter.txt> [...]
   ```

   It lists each pair that shares 5+ words in a row or a very similar word
   sequence, skipping the perjury declaration and short lines. Read every
   pair: drop the ones that share only the couple's names or a date, keep the
   rest. The script does not see a shared **structure** with other words, so
   step 2 is still needed. If you can't run commands, do step 2 by hand for
   all three things, same words included.
2. Compare each sentence with each sentence of the other letters, for what
   the script can't catch. Look for three things:
   - **same words** ("witnessed the love and support");
   - **same structure**, even with other words. The "function" sentences are
     the most dangerous, because every letter has one: the introduction ("I
     am X's mother and Y's mother-in-law, and I am writing to support their
     marriage"), the last meeting ("I last saw them in person on…"), contact
     ("we keep in touch…"), the closing ("I believe they…");
   - **sentences the review added** to more than one letter. Reviewers tend
     to use the same mold in all of them.
3. List each pair found with the two sentences side by side, the translation
   and a suggestion. Preferably change the letter that hasn't gone to the
   client yet, going back to the person's original wording whenever possible.

## 4. Show the review and wait

Show the review in the chat and wait for the user before creating any file.
The review is the place to discuss; the file goes to the client.

Format:

1. **First of all**: what changes the plan (letter already signed, interview
   deadline, language).
2. **What is right**: a short list.
3. **Problems**, from most to least serious, each with its rule number and
   the letter's passage in quotes.
4. **Suggested placeholders**, in the writer's language.
5. **Her decisions**, if any (for example, including the maiden name).
6. **Sources checked**: one line with the sources read, and those not found
   or not needed (for example: "Notes, Important Dates, I-130, photos, I-94;
   no booking in MyCase; messages not needed"). This is how she knows what
   the review did not look at.

When suggesting changes, remember:

- **The sentimental sentence stays.** "Witnessed firsthand the love and
  commitment" doesn't go: it stays, and the placeholder asking for the
  situation comes right after. Deleting it takes away the person's voice and
  the letter starts to look written by the firm. Only what isn't about the
  couple or doesn't make sense in time goes.
- **A close relative doesn't say "I've known them since they were born".**
  The relationship appears once and the letter goes straight to when they met
  the spouse.
- **Current contact also applies to someone who sees the couple every week**:
  a Sunday dinner is a meeting, not contact. The letter needs to say how they
  talk between meetings and how often.
- **Facts from the notes or photos go in as examples** inside the
  placeholder, never as a finished answer.

## 5. Create the COMMENTED version in Drive

After the user says yes:

- Create a Google Doc with Drive `create_file`, `contentMimeType: "text/html"`.
  Name: `<Family name>, <Given name> - Letter of Support from <signer>
  COMMENTED`. If a COMMENTED from the same signer already exists, the next
  round is `COMMENTED v2`, then `v3`.
- Times New Roman 12. The person's text in black, with the review's changes.
  Each placeholder in `<span style="color:#cc0000"><b>[...]</b></span>`, in
  the writer's language, with a hint of what to write ("— e.g., …" or "— por
  exemplo, …").
- Date: today's, in normal text.
- The HTML conversion loses the space between paragraphs. Right after, read
  the doc with Docs `read_doc` and apply `updateParagraphStyle` with
  `spaceBelow` of 12 pt on the whole document and 0 on the address lines
  (except the last), with `writeControl.requiredRevisionId` from the read.
- Check with Drive `read_file_content` (`includeComments: true`).
- Save that text in the scratchpad and run `scripts/repeated_sentences.py`
  against the case's other letters (step 3, rule 8): the placeholders and
  wording you just added can repeat another letter.

Docs must be connected with the **same account as Drive**, the one that owns
the file. If the Docs tools ask for authentication, ask the user to run `/mcp`
and sign in to "claude.ai Google Docs".

Don't rename or move files the user has already organized: she often renames
and moves the letter later. Always use the file ID.

## 6. Draft email

Create a second Google Doc with the draft, following "Email to the client" in
the rules: formal (Mr./Ms. + family name), names the exact COMMENTED file
name, asks them to complete the red fields in their own words, confirm the
legal name, send it back through the portal or by email, and **not sign
yet**. If the letter is important (the person who introduced the couple,
someone who sees the couple often), say so. If the letter is in another
language, say it will need a certified translation. Deadline and signature
stay as red placeholders.

Send nothing: the attorney reviews first, and she decides whether the letters
go together or separately.

## 7. Later changes

**Every change request on the review creates a new version** (from the
attorney, the user or the client). The user prefers **one file per letter**:
make the changes in the same Google Doc with Docs `update_doc`, and rename it
with Drive `update_file` to the next version. Google Docs version history
keeps the earlier ones, and the link doesn't change. The name follows the
phase (table "File names" in the rules):

- letter still with fields to complete: `COMMENTED`, `COMMENTED v2`…;
- letter the client returned filled in (usually arrives as a .docx in
  `~/Downloads`, with "(Client return)" in the name): read it with
  `textutil`, review as in step 3, and, after the user says yes, replace the
  body of the same Doc with the returned text plus the changes and rename it
  to `REVISED v<next number>`;

  **Compare the return with the version that actually went to the client**,
  not with the Google Doc. The attorney sometimes edits the COMMENTED in Word
  and sends that file, so the Google Doc can be out of date. Ask the user
  which file went out if it isn't clear. Comments on the Google Doc are
  internal and never reach the client: a comment the attorney did not turn
  into a red field in the version she sent means she decided to keep that
  sentence. Don't say the signer "didn't answer" it, and don't raise it
  again. When updating the Doc, edit around the passages that kept a comment
  instead of replacing them, so the comment stays attached to its text;
- version approved by the attorney: `FINAL`.

Changes the user asks for **before** anyone else has seen the review (my
mistakes in the same conversation) don't change the number. If in doubt, ask.

- `replaceAllText` keeps the style at the start of the replaced passage:
  black text stays black, a red placeholder stays red. Use it to replace
  within one style; it doesn't need `requiredRevisionId`.
- To put a red placeholder in the middle of black text: read the doc
  (`read_doc`), compute the UTF-16 positions (the dash "—" counts as 1), use
  `insertText` and then `updateTextStyle` (red and bold on the placeholder,
  empty style on the rest), all in one batch with `requiredRevisionId` from
  the read.
- The user edits the file too. Read it again before each batch with
  positions.
- After any change, re-read with Drive, save the new text in the scratchpad
  and run `scripts/repeated_sentences.py` again against the case's other
  letters (step 3, rule 8): sentences **you** added to two letters are the
  most common cause of repetition.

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
