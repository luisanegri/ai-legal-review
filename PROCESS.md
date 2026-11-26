# Support letters: the whole process

Draft, 2026-11-15. A one-page map of the process from start to finish, to pick
**the next step to improve**. Not a plan: the plan stays in `ROADMAP.md`.
Blanks marked `?` are for the user to fill in.

The skill covers step 3 (review) and part of step 4 (later versions). Rules:
`skill/references/rules.md`.

## 1. The process

```mermaid
flowchart TD
    A["1 · Ask the client for letters<br/>who writes, what to include"] --> B["2 · Letters arrive<br/>portal or email, logged in tracker"]
    B --> C["3 · Review<br/>(skill) → COMMENTED in Drive + email draft"]
    C --> D{"Attorney OK<br/>with the review?"}
    D -- changes --> C
    D -- yes --> E["4 · Client fills in red fields<br/>returns .docx"]
    E --> F["Review the return<br/>(skill) → REVISED vN"]
    F --> G{"Attorney approves?"}
    G -- changes --> F
    G -- "back to client" --> E
    G -- yes --> H["5 · FINAL → PDF<br/>signature request email"]
    H --> I["6 · Signed letter arrives"]
    I --> J["7 · Into the case file<br/>and exhibit list"]

    classDef skill fill:#dbeafe,stroke:#2563eb
    classDef pain fill:#fee2e2,stroke:#dc2626
    class C,F skill
    class D,G pain
```

Blue: the skill does it today. Red: where the review loop gets messy (section 2).

| Step | Who | Time per letter | What goes wrong |
|---|---|---|---|
| 1 · Ask for letters | ? | ? | ? |
| 2 · Receive and log | ? | ? | ? |
| 3 · Review (skill) | User + Claude | ? (see `metrics/report.py`) | Coverage 67%: misses repeated sentences, contradictions |
| Attorney review | Dra. | ? | File goes back and forth (section 2) |
| 4 · Client return | Client, then user + Claude | ? | Merging the returned .docx into the Google Doc |
| 5 · FINAL and signature | ? | ? | ? |
| 6–7 · Signed letter into the file | ? | ? | ? |

## 2. The review loop today: one version, three places

Every new version (COMMENTED, COMMENTED v2, REVISED v3…) makes this trip:

```mermaid
flowchart LR
    S["Skill"] -->|creates / updates| G["Google Doc<br/>(working copy)"]
    G -->|"download .docx<br/>(by hand)"| L["File on the Mac"]
    L -->|"WhatsApp<br/>(by hand)"| DRA["Dra. reviews"]
    L -->|"upload<br/>(by hand)"| MC["MyCase<br/>(official versions, her rule)"]
    DRA -->|"changes?"| ME["User"]
    CL["Client .docx return"] --> ME
    ME -->|"merge back<br/>(by hand / skill step 7)"| G

    classDef hand fill:#fee2e2,stroke:#dc2626
    class L,ME hand
```

**The real problem:** two places hold "the" version (Google Doc and MyCase),
and every change has to be copied between them by hand. A third copy goes to
WhatsApp. Nothing checks that the three match.

Questions to answer before fixing it:

- When the Dra. asks for changes, how does she send them? Edits in the file, a
  WhatsApp message, an audio? `?`
- In MyCase, does each version go up as a **new version of the same document**
  or as a new document? (MyCase keeps version history per document.) `?`
- Does the Dra. want the .docx, a PDF, or would a link work if it opened easily
  on her phone? `?`
- How many round trips does one letter take, on average? `?`

## 3. Possible fix: Google Doc is the working copy, MyCase gets each version

One place to edit, one place for the record, and Claude does the copying it
can do:

```mermaid
flowchart LR
    S["Skill"] -->|"creates / updates"| G["Google Doc<br/>(only place to edit)"]
    S -->|"exports .docx with the exact<br/>version name to ~/Downloads"| L["File ready"]
    L -->|"WhatsApp"| DRA["Dra."]
    L -->|"upload as new version<br/>of the same document"| MC["MyCase<br/>(record)"]
    DRA -->|"changes"| S
    CL["Client return"] -->|"skill step 7"| S

    classDef new fill:#dcfce7,stroke:#16a34a
    class L new
```

- **Claude exports the file** right after each version: correct name, in
  `~/Downloads`, ready for WhatsApp and MyCase. Removes the download and rename
  by hand.
- **Changes always go through the skill** into the Google Doc, never into a
  downloaded copy. Then there is nothing to merge back.
- **MyCase upload stays by hand**: the MyCase connector here can read and
  download documents but has no upload tool. Check again if the connector
  changes.
- **Checks:** the skill confirms the exported file and the Google Doc have the
  same text and version name.

Saves: the download, the rename and the merge. Doesn't save: the WhatsApp send
and the MyCase upload (one click each).

## 4. Next step

Pick one, then add it as a single line under Level 2 in `ROADMAP.md`:

- [ ] Fill in the blanks above (times, who does what), from the next 2–3 letters.
- [x] Section 3: the export step in the skill (step 5 and 7), with a test. Done in v7 ("Sent versions" in SKILL.md).
