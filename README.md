# Support letters

Claude Code skill `revisar-carta-de-suporte`: reviews Letters of Support in
marriage cases, following the attorney's rules in
`skill/references/rules.md` (moved from the knowledge repo on 2026-11-19, so
the tests cover them).

## Folders

- `skill/`: the skill. `SKILL.md` has the steps; `references/rules.md` has
  the attorney's rules. Installed with a symlink:
  `~/.claude/skills/revisar-carta-de-suporte -> skill/`.
- `tests/`: 4 cases with **made-up** data, in the shared format
  (`prompt.md`, `files/`, `checks.md`; see the repo README).
- `metrics/`: `reviews.jsonl` (one line per real review, problem types only,
  no client data) and `report.py`. Test history: `metrics/test-history.csv` at
  the repo root (runs before 2026-11-13: `metrics/legacy/support-letters-tests.csv`).
- `metrics/test-reminder.sh`: Claude Code hook. When `SKILL.md` or the rules
  change, Claude runs the tests before finishing.
- `workspace/`: test run output. Not tracked.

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
