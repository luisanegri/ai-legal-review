# Revisar carta de suporte

Skill do Claude Code que revisa Letters of Support em casos de casamento,
seguindo as regras de `~/private/knowledge/cartas-de-suporte.md`.

## Pastas

- `skill/`: a skill. `SKILL.md` tem o passo a passo; as regras ficam no
  knowledge. Instalada por link: `~/.claude/skills/revisar-carta-de-suporte -> skill/`.
- `skill/evals/`: 3 testes com dados **inventados** e os critérios de cada um.
- `metricas/`: `revisoes.jsonl` (uma linha por revisão real, só tipos de
  problema, sem dados de cliente), `testes.csv` (histórico dos testes) e
  `relatorio.py`.
- `workspace/`: resultados das rodadas de teste. Fica fora do git.
- `metricas/lembrete-testes.sh`: hook do Claude Code. Quando a skill ou as
  regras no knowledge mudam, o Claude roda os testes antes de terminar.

## Ver as estatísticas

```
python3 metricas/relatorio.py
```

## Depois de mudar a skill

Rodar os 3 testes de novo (pedir ao Claude: "roda os testes da skill de
cartas"), e registrar a rodada:

```
python3 metricas/relatorio.py --testes "o que mudou"
```
