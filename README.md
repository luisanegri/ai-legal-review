# Support letters

Claude Code skill `revisar-carta-de-suporte`: reviews Letters of Support in
marriage cases, following the rules in
`~/private/knowledge/cartas-de-suporte.md` (Portuguese, separate repo).

## Folders

- `skill/`: the skill. `SKILL.md` has the steps; the rules live in the
  knowledge. Installed with a symlink:
  `~/.claude/skills/revisar-carta-de-suporte -> skill/`.
- `tests/`: 4 cases with **made-up** data, in the shared format
  (`prompt.md`, `files/`, `checks.md`; see the repo README).
- `metrics/`: `reviews.jsonl` (one line per real review, problem types only,
  no client data), `tests.csv` (test run history) and `report.py`.
- `metrics/test-reminder.sh`: Claude Code hook. When the skill or its rules in
  the knowledge change, Claude runs the tests before finishing.
- `workspace/`: test run output. Not tracked.

## See the statistics

```
python3 metrics/report.py
```

## After changing the skill

Run the 4 tests again (ask Claude: "run the support-letters tests") and log
the run:

```
python3 metrics/report.py --log-run iteration-N <with_skill> <without_skill> "what changed"
```
