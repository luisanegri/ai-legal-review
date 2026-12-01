# The client returned the letter filled in

The firm already reviewed this letter once: the black text is approved and
the red fields are what the signer was asked to write. This round checks only
what is new: **what the client wrote in the red fields, and anything the
client changed outside them**. The client edits a Word file, and a changed
date or word in the black text is easy to miss by reading.

A letter that comes back filled in is **never signed** at this stage (the
firm reviews it, then asks for more or sends it to be signed): don't flag a
missing signature.

## 1. Get both files

- **Returned:** usually a .docx in `~/Downloads`, with "(Client return)" in
  the name, or a file in MyCase (step 1 of `SKILL.md`).
- **Sent:** the newest copy for this signer in `Cartas de suporte - Enviadas`
  ("Sent versions" in `SKILL.md`), saved as .docx in the scratchpad. Not the
  Google Doc: the Dra. sometimes edits in Word, so the Doc can be out of date.
  A difference that exists only between the Doc and the sent copy is not the
  client's.

## 2. Compare them

Run the script on the two .docx files:

```
python3 scripts/compare_return.py <sent.docx> <returned.docx>
```

It lists:

- **Changes outside the red fields**, with the text around each one (sent →
  returned). The red runs of the sent copy are the fields; the returned file
  is read as plain text, so it works whether the client typed in red or black.
- **Each red field**, with its status: `filled` (with the answer), `left as
  sent`, `erased`, or `partly filled` (the placeholder is still there next to
  the answer).
- **Tracked changes found**, when the client edited with Track Changes on.
  The script reads the letter as if every change were accepted; say so in
  the summary, since the clean version must have them accepted.

If you can't run commands, or one file is not a .docx (a PDF, a pasted
text), compare by hand: in the sent text the fields are the parts in
brackets. Go sentence by sentence through the black text, and check every
date, name and number character by character, since a client changing
"14" to "15" is exactly what reading misses.

## 3. Review what is new

**Changes outside the fields.** For each one, say what changed and whether it
matters:

- a date, name, place or number that changed: check it against the case
  (Important Dates, I-130/I-130A, photos, other letters, as in step 2 of
  `references/review.md`). If it contradicts them, it is the first problem in
  the review;
- a sentence the client added, cut or rewrote: say so; new text gets the
  same review as a filled field;
- a typo fix or punctuation that doesn't change the meaning: list it in one
  line, no action.

**Filled fields.** Read `references/review.md` step 3 and apply it to the
answers only: month and year for every event, timeline, what was possible,
contradictions with the case, natural English, and rule 8 (save the whole
returned letter as plain English text in the scratchpad, as in step 3, and
run `scripts/repeated_sentences.py` on it against the case's other letters,
since the answers are new sentences). Check that the
answer actually answers what the field asked (the "how" **and** the "when").

**Fields left as sent, erased or partly filled.** Follow "A field the signer
left unanswered" in `references/review.md` step 3: check the interview date
first. With the interview far off, ask the signer again for that field only.
With it a few days away, don't send the letter back: leave the sentence
without the missing detail (or drop the empty field) and tell the user.

**What not to do.** Don't review the approved black text again: no new
suggestions on sentences the client didn't touch. The exception is a real
error the first review missed (a contradiction with the case); then say it
was there before and was not the client's change.

## 4. Show the review and wait

Same format as step 4 of `references/review.md`, with two tables right after
"First of all":

1. **Changes outside the fields**: sent → returned, and what to do (none,
   confirm, fix). Say "none" when the script found none.
2. **Fields**: each field, its status, and OK or the problem.

Then the problems, from most to least serious, and the next step:

- **All right:** the next version is `REVISED v<next number>` (step 7 of
  `references/review.md`), with the returned text plus any small fix the
  firm makes itself. It goes to the Dra.; after her OK it becomes `FINAL` and
  goes out for signature.
- **Something only the signer can fix** (a field left blank with time
  before the interview, a date the client changed that contradicts the case,
  an answer that doesn't answer the question): the `REVISED` version keeps
  those parts as red fields, and a draft email asks for them.

## 5. Draft email (only if the signer has to fix something)

Follow "Email to the client" in the rules, with this round's content:

- thank them for completing the letter;
- list only what still needs them, one line each, quoting the passage: the
  field left blank, the date that doesn't match ("the letter says June 15,
  2025; our records show June 14, 2025: could she confirm?");
- give the exact name of the new version to edit (`REVISED v<n>`);
- **don't sign yet**.

Send nothing: the Dra. approves every email.

## 6. Log

Step 8 of `SKILL.md`, with `"stage": "client-return"`. A change outside the
fields that contradicted the case is a finding with rule `contradiction`; a
field left unanswered is `other`.
