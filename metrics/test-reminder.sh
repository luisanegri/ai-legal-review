#!/usr/bin/env bash
# Claude Code PostToolUse hook (Edit|Write).
# When the support-letters skill or its rules change, reminds Claude to run the
# tests before finishing. For any other file, does nothing.
f=$(jq -r '.tool_input.file_path // .tool_response.filePath // ""')
case "$f" in
  */support-letters/skill/SKILL.md|*/knowledge/cartas-de-suporte.md) ;;
  *) exit 0 ;;
esac
cat <<'EOF'
{"systemMessage": "The support-letters skill changed: the tests will run before finishing.",
 "hookSpecificOutput": {"hookEventName": "PostToolUse",
  "additionalContext": "The revisar-carta-de-suporte skill (or its rules in knowledge) just changed. Before ending this task, after the last edit: (1) run every case in ~/private/legal/skills/support-letters/tests with the skill, in a new workspace/iteration-N, following 'Tests' in ~/private/legal/README.md; (2) grade each answer against the case's checks.md (rerun the no-skill baseline only if a case or its checks changed); (3) log it with `python3 ~/private/legal/skills/support-letters/metrics/report.py --log-run <run> <with_skill> <without_skill> \"<what changed>\"`; (4) show the user the comparison with the previous run. Do this once, at the end, even if there were several edits."}}
EOF
