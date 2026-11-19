#!/usr/bin/env bash
# Claude Code PostToolUse hook (Edit|Write).
# When the support-letters skill or its rules change, reminds Claude to run the
# tests before finishing. For any other file, does nothing.
f=$(jq -r '.tool_input.file_path // .tool_response.filePath // ""')
case "$f" in
  */support-letters/skill/SKILL.md|*/support-letters/skill/references/*) ;;
  *) exit 0 ;;
esac
cat <<'EOF'
{"systemMessage": "The support-letters skill changed: the tests will run before finishing.",
 "hookSpecificOutput": {"hookEventName": "PostToolUse",
  "additionalContext": "The revisar-carta-de-suporte skill (or its rules in references/) just changed. Before ending this task, after the last edit: (1) run `./run-tests support-letters` from ~/private/legal (it records the run in metrics/test-history.csv and fails on a regression); (2) show the user the summary line and any broken checks. Do this once, at the end, even if there were several edits."}}
EOF
