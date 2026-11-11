#!/usr/bin/env bash
# Hook PostToolUse (Edit|Write) do Claude Code.
# Quando a skill de cartas ou as regras dela mudam, lembra o Claude de rodar os
# testes antes de terminar. Para qualquer outro arquivo, não faz nada.
f=$(jq -r '.tool_input.file_path // .tool_response.filePath // ""')
case "$f" in
  */support-letters/skill/SKILL.md|*/knowledge/cartas-de-suporte.md) ;;
  *) exit 0 ;;
esac
cat <<'EOF'
{"systemMessage": "A skill de cartas de suporte mudou: os testes vão rodar antes de terminar.",
 "hookSpecificOutput": {"hookEventName": "PostToolUse",
  "additionalContext": "A skill revisar-carta-de-suporte (ou as regras dela no knowledge) acabou de mudar. Antes de encerrar esta tarefa, depois da última edição: (1) rode os 3 testes de ~/private/legal/skills/support-letters/skill/evals com a skill, num novo workspace/iteration-N, reaproveitando os resultados sem skill da rodada anterior; (2) corrija com os critérios de graders/ e gere o benchmark; (3) registre com `python3 ~/private/legal/skills/support-letters/metricas/relatorio.py --testes \"<o que mudou>\"`; (4) mostre à usuária a comparação com a rodada anterior. Faça isso uma vez só, no fim, mesmo que haja várias edições."}}
EOF
