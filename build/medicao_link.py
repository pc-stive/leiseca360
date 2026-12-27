"""Gera o link que grava a medição semanal do TEC na conta do usuário.

Uso: python3 build/medicao_link.py medicao-2027-01-03.json [outra.json ...]

O repositório é público: não coloque aqui o JSON com o desempenho. O link leva os dados
depois do #, que o navegador não envia ao servidor. Aberto no site, o app salva na conta.

Formato (n = resolvidas, a = acertos, tp = "<disciplina>|<tópico>" do edital.json ou ""):
{"d": "2027-01-03", "per": "28/12 a 03/01", "ate": "2027-01-10", "n": 40, "a": 30, "obs": "...",
 "pior":   [{"x": "Assunto", "tp": "GP|1", "n": 10, "a": 5, "f": "O que fazer"}],
 "manter": [], "sem": [], "parado": "...",
 "metas":  [{"x": "20 questões de ...", "tp": "LP|1"}]}
"""
import base64
import datetime
import json
import os
import sys

SITE = 'https://pc-stive.github.io/leiseca360/'
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EDITAL = next((p for p in (os.path.join(RAIZ, 'edital.json'), os.path.join(RAIZ, 'app', 'edital.json')) if os.path.exists(p)), 'edital.json')
CAMPOS = {'d', 'per', 'ate', 'n', 'a', 'obs', 'pior', 'manter', 'sem', 'parado', 'metas'}


def confere(m, topicos):
    if set(m) - CAMPOS:
        sys.exit(f'campo desconhecido: {sorted(set(m) - CAMPOS)}')
    for c in ('d', 'ate'):
        datetime.date.fromisoformat(m[c])
    itens = [i for c in ('pior', 'manter', 'sem') for i in m.get(c, [])]
    for i in [m] + itens:
        if not 0 <= i['a'] <= i['n']:
            sys.exit(f'acertos e resolvidas não batem: {i.get("x", "total")}')
    for i in itens + m.get('metas', []):
        if i.get('tp') and i['tp'] not in topicos:
            sys.exit(f'tópico fora do edital: {i["tp"]} ({i["x"]})')


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    with open(EDITAL, encoding='utf-8') as f:
        topicos = {f'{d["id"]}|{t["n"]}' for d in json.load(f)['disciplinas'] for t in d['topicos']}
    ms = []
    for p in sys.argv[1:]:
        with open(p, encoding='utf-8') as f:
            ms.append(json.load(f))
        confere(ms[-1], topicos)
    raw = json.dumps(ms, ensure_ascii=False, separators=(',', ':')).encode()
    print(SITE + '#med=' + base64.urlsafe_b64encode(raw).decode().rstrip('='))
