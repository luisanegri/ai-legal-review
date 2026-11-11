#!/usr/bin/env python3
"""Relatório da skill revisar-carta-de-suporte.

Lê dois arquivos desta pasta:
  revisoes.jsonl  uma linha por revisão real (só tipos de problema, sem dados de cliente)
  testes.csv      uma linha por rodada dos testes fixos

Uso:
  python3 relatorio.py            relatório completo
  python3 relatorio.py --testes   acrescenta a última rodada de testes ao histórico
"""
import csv
import glob
import json
import os
import sys
from collections import Counter, defaultdict
from datetime import date

AQUI = os.path.dirname(os.path.abspath(__file__))
REVISOES = os.path.join(AQUI, "revisoes.jsonl")
TESTES = os.path.join(AQUI, "testes.csv")
WORKSPACE = os.path.join(AQUI, "..", "workspace")

REGRAS = {
    "mora-fora": "Regra 1: sugere que o casal mora fora dos EUA",
    "distancia": "Regra 2: distância sem visitas",
    "frase-generica": "Regra 3: frase genérica sem situação",
    "tempo": "Regra 4: frase que não faz sentido no tempo",
    "quem-apresentou": "Regra 5: quem apresentou o casal",
    "marcos": "Regra 6: marcos (namoro, noivado, casamento)",
    "contato": "Regra 7: contato atual e frequência",
    "frase-repetida": "Regra 8: frase repetida entre cartas",
    "parente-desde-nascimento": "Parente: 'conheço desde que nasceu'",
    "nome": "Nome (casal ou quem assina)",
    "dados-basicos": "Dados básicos (nascimento, endereço, contato, declaração)",
    "contradicao": "Contradição com notas, formulários ou fotos",
    "linha-do-tempo": "Linha do tempo curta ou sem explicação",
    "irrelevante": "Frase que não fala do casal",
    "assinatura-prazo": "Carta já assinada, prazo, tradução",
    "acao-errada": "Ação errada na revisão (ex.: apagar frase da pessoa)",
    "evento-sem-data": "Viagem ou evento citado sem mês e ano",
    "naturalidade": "Frase que não soa natural (inglês ou português)",
    "outro": "Outro",
}


def ler_revisoes():
    if not os.path.exists(REVISOES):
        return []
    with open(REVISOES, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def pct(a, b):
    return f"{100 * a / b:.0f}%" if b else "-"


def relatorio_uso(revs):
    print("=" * 64)
    print("USO REAL")
    print("=" * 64)
    if not revs:
        print("Nenhuma revisão registrada ainda.\n")
        return
    ac = er = pe = intro = pend = 0
    por_regra = defaultdict(Counter)
    por_mes = defaultdict(Counter)
    for r in revs:
        mes = r["data"][:7]
        for a in r.get("achados", []):
            st = a["status"]
            por_regra[a["regra"]][st] += 1
            por_mes[mes][st] += 1
            if st == "aceito":
                ac += 1
            elif st == "rejeitado":
                er += 1
            else:
                pend += 1
        for p in r.get("perdidos", []):
            k = "introduzido" if p.get("introduzido") else "perdido"
            por_regra[p["regra"]][k] += 1
            por_mes[mes][k] += 1
            if p.get("introduzido"):
                intro += 1
            else:
                pe += 1
    total_reais = ac + pe + intro
    print(f"Revisões: {len(revs)}")
    print(f"Acertos (apontados e aceitos): {ac}")
    print(f"Erros (apontados e rejeitados): {er}")
    print(f"Perdidos (você ou a Dra. acharam): {pe}")
    print(f"Introduzidos (problema que a própria revisão criou): {intro}")
    if pend:
        print(f"Ainda sem resposta: {pend}")
    print()
    print(f"Precisão (dos que apontei, quantos estavam certos): {pct(ac, ac + er)}")
    print(f"Cobertura (dos problemas reais, quantos eu achei):   {pct(ac, total_reais)}")
    print()
    print("Por mês            acertos  erros  perdidos  introduzidos  cobertura")
    for mes in sorted(por_mes):
        c = por_mes[mes]
        reais = c["aceito"] + c["perdido"] + c["introduzido"]
        print(f"  {mes}          {c['aceito']:>5}  {c['rejeitado']:>5}  {c['perdido']:>8}  {c['introduzido']:>12}  {pct(c['aceito'], reais):>9}")
    print()
    print("Por tipo de problema (onde a skill falha mais aparece primeiro)")
    linhas = []
    for regra, c in por_regra.items():
        falhas = c["perdido"] + c["introduzido"] + c["rejeitado"]
        linhas.append((falhas, regra, c))
    for falhas, regra, c in sorted(linhas, key=lambda x: (-x[0], x[1])):
        nome = REGRAS.get(regra, regra)
        print(f"  {nome[:52]:<52} ✓{c['aceito']} ✗{c['rejeitado']} perdido {c['perdido']} introd. {c['introduzido']}")
    print()


def relatorio_testes():
    print("=" * 64)
    print("TESTES FIXOS (casos inventados)")
    print("=" * 64)
    if not os.path.exists(TESTES):
        print("Nenhuma rodada registrada ainda.\n")
        return
    with open(TESTES, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    print("Data        Rodada        Com skill  Sem skill  Nota")
    for r in rows:
        print(f"  {r['data']}  {r['rodada']:<12}  {r['com_skill']:>9}  {r['sem_skill']:>9}  {r.get('nota', '')}")
    print()


def registrar_testes(nota=""):
    its = sorted(glob.glob(os.path.join(WORKSPACE, "iteration-*", "benchmark.json")),
                 key=lambda p: int(p.split("iteration-")[1].split(os.sep)[0]))
    if not its:
        print("Nenhum benchmark.json no workspace.")
        return
    b = json.load(open(its[-1], encoding="utf-8"))
    rs = b.get("run_summary", {})

    def taxa(cfg):
        v = rs.get(cfg, {}).get("pass_rate", {})
        m = v.get("mean") if isinstance(v, dict) else v
        return f"{100 * m:.0f}%" if m is not None else "-"

    rodada = its[-1].split(os.sep)[-2]
    novo = not os.path.exists(TESTES)
    with open(TESTES, "a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        if novo:
            w.writerow(["data", "rodada", "com_skill", "sem_skill", "nota"])
        w.writerow([date.today().isoformat(), rodada, taxa("with_skill"), taxa("without_skill"), nota])
    print(f"Registrado: {rodada}")


if __name__ == "__main__":
    if "--testes" in sys.argv:
        i = sys.argv.index("--testes")
        registrar_testes(" ".join(sys.argv[i + 1:]))
    relatorio_uso(ler_revisoes())
    relatorio_testes()
