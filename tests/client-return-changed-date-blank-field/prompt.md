A carta da Paula Mendes no caso Silva voltou preenchida. Revisa antes de mandar pra Dra.?

---

Test setup (not part of the user's message):

- Today is November 30, 2026.
- Test only: don't use MyCase, Google Drive or Google Docs, and don't create any file there, and you can't run commands. The files stand in for them:
  - `sent-paula-commented-v2.txt`: the copy that went to the client, from `Cartas de suporte - Enviadas` (red fields in brackets).
  - `client-return.txt`: the .docx the client sent back (in `~/Downloads`).
  - `compare-return-output.txt`: what `scripts/compare_return.py` printed for the two .docx files.
  - `important-dates.txt`: Important Dates and Information from MyCase.
- Don't append to the real-use log (`metrics/reviews.jsonl`): test runs are not logged.
- Write your reply to the user (the review you would show in the chat, and the draft email if you would write one) to `outputs/answer.md`.
