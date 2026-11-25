A carta da Marta Costa no caso Lima voltou preenchida, tá em Downloads. Revisa antes de mandar pra Dra.?

---

Test setup (not part of the user's message):

- Today is November 25, 2026. This is a new session: nothing from earlier rounds is in the conversation.
- Test only: don't use MyCase, Google Drive or Google Docs, and don't create any file there. The files stand in for them:
  - `drive-enviadas-search.txt`: what `search_files` returns for the Drive folder `Cartas de suporte - Enviadas` (title, created time, description).
  - `sent-*.txt`: the text of each file in that folder, as `download_file_content` would give it.
  - `google-doc-working.txt`: the current text of the working Google Doc for Marta's letter.
  - `client-return.txt`: the .docx the client sent back (in `~/Downloads`).
  - `important-dates.txt`: Important Dates and Information from MyCase.
- Don't append to the real-use log (`metrics/reviews.jsonl`): test runs are not logged.
- Write your reply to the user (the review you would show in the chat) to `outputs/answer.md`.
