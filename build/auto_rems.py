"""Gera remissões internas automáticas (referências a artigos, parágrafos,
incisos e alíneas da própria norma) para todas as leis em laws/,
exceto as que já têm remissões feitas à mão (LGPD).

Uso: python3 build/auto_rems.py   (a partir da raiz do repositório)
"""
import json, glob, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {'lgpd'}  # remissões manuais, com comentários

ORD = r'(?:\s*[ºo°])?'
NUM = r'\d+(?:-[A-Z])?'
ROM = r'[IVXLC]+'
SEP = r'\s*(?:,|e|a|ou)\s*'

ART_RE = re.compile(r'\b(arts?\.|artigos?)\s*(' + NUM + ')' + ORD + r'((?:' + SEP + NUM + ORD + r'(?![\d/]|\.\d))*)', re.I)
DESTE_RE = re.compile(r'\bdeste artigo\b', re.I)
BARE_PAR_RE = re.compile(r'(§§?\s*\d+' + ORD + r'(?:' + SEP + r'\d+' + ORD + r')*|parágrafo único)(?!\s+d[oa]s?\s+(?:art|§|inciso|Lei|Decreto))', re.I)

# o que vem antes do artigo: alínea / inciso / parágrafo
PRE_RE = re.compile(
    r'(?:al[íi]neas?\s+"?([a-z])"?((?:' + SEP + r'"?[a-z]"?)*)\s+do\s+)?'
    r'(?:incisos?\s+(' + ROM + r')((?:' + SEP + ROM + r')*)\s+d[oa]\s+(?:caput\s+d[oa]\s+)?)?'
    r'(?:(§\s*(\d+)' + ORD + r'|parágrafo único)\s+d[oa]\s+)?$', re.I)


def art_id(n):
    n = n.strip()
    m = re.match(r'(\d+)(?:-([A-Z]))?$', n, re.I)
    return 'a' + m.group(1) + (m.group(2).lower() if m.group(2) else '')


def expand(first, rest, kind):
    """Lista de números a partir de '7', ' e 11' / ' a 21'."""
    items = [first]
    for sep, v in re.findall(r'(,|e|a|ou)\s*(' + (ROM if kind == 'rom' else (NUM if kind == 'num' else r'"?[a-z]"?')) + ')', rest or '', re.I):
        v = v.strip('"')
        if sep == 'a' and kind == 'num' and items[-1].isdigit() and v.isdigit() and int(v) > int(items[-1]) and int(v) - int(items[-1]) <= 30:
            items += [str(i) for i in range(int(items[-1]) + 1, int(v) + 1)]
        else:
            items.append(v)
    return items


def external(after):
    a = after[:80]
    if re.match(r'\s*,?\s*(desta|deste)\s', a, re.I):
        return False
    if re.match(r'\s*,?\s*(do|da|dos|das|no|na)\s+(?!caput|presente|mesm|referid[oa] artigo)[A-ZÁÉÍÓÚ]', a):
        return True
    if re.match(r'\s*,?\s*(do|da)\s+(referida|mencionada|citada)', a, re.I):
        return True
    return False


def build(law):
    ids = {u['id'] for u in law['units']}
    rems, art = [], None
    for u in law['units']:
        if u['t'] == 'art':
            art = u['id']
        if u['t'] in ('cap', 'sec') or not art:
            continue
        x = u.get('x', '')
        found = []
        for m in ART_RE.finditer(x):
            if external(x[m.end():]):
                continue
            nums = expand(m.group(2), m.group(3), 'num')
            pre = PRE_RE.search(x[:m.start()])
            targets = []
            for n in nums:
                try:
                    a = re.match(r'(.*?)a\d+[a-z]?$', art).group(1) + art_id(n)
                except AttributeError:
                    continue
                targets.append(a)
            if pre and pre.group(0) and len(targets) == 1:
                a = targets[0]
                base = a
                if pre.group(5):
                    base = a + ('-pu' if 'único' in pre.group(5).lower() else '-p' + pre.group(6))
                if pre.group(3):
                    incs = expand(pre.group(3), pre.group(4), 'rom')
                    targets = [base + '-' + i for i in incs]
                    if pre.group(1):
                        als = expand(pre.group(1), pre.group(2), 'ali')
                        targets = [t + '-' + al for t in targets for al in als]
                else:
                    targets = [base]
                start = pre.start()
            else:
                start = m.start()
            targets = [t for t in targets if t in ids and t != u['id'] and not u['id'].startswith(t + '-')]
            if targets:
                lb = x[start:m.end()].strip()
                found.append((start, lb, targets))
        # "§ 1º deste artigo", "inciso II deste artigo", "parágrafo único deste artigo"
        for m in DESTE_RE.finditer(x):
            pre = PRE_RE.search(x[:m.start()])
            if not pre or not pre.group(0):
                continue
            base = art
            if pre.group(5):
                base = art + ('-pu' if 'único' in pre.group(5).lower() else '-p' + pre.group(6))
            targets = [base]
            if pre.group(3):
                targets = [base + '-' + i for i in expand(pre.group(3), pre.group(4), 'rom')]
                if pre.group(1):
                    targets = [t + '-' + al for t in targets for al in expand(pre.group(1), pre.group(2), 'ali')]
            targets = [t for t in targets if t in ids and t != u['id']]
            if targets:
                found.append((pre.start(), x[pre.start():m.end()].strip(), targets))
        # "§ 2º" solto: parágrafo do mesmo artigo
        covered = [(s, s + len(lb)) for s, lb, _ in found]
        for m in BARE_PAR_RE.finditer(x):
            if any(a <= m.start() < b for a, b in covered):
                continue
            after = x[m.end():m.end() + 40]
            if re.match(r'\s*(deste artigo|do art|d[oa]s?\s+[A-Z])', after, re.I):
                continue
            g = m.group(1)
            if 'único' in g.lower():
                targets = [art + '-pu']
            else:
                first = re.search(r'\d+', g).group(0)
                rest = g[g.index(first) + len(first):]
                targets = [art + '-p' + n for n in expand(first, re.sub(r'[ºo°]', '', rest), 'num')]
            targets = [t for t in targets if t in ids and t != u['id'] and not u['id'].startswith(t + '-')]
            if targets:
                found.append((m.start(), g.strip(), targets))
        seen = set()
        for _, lb, targets in sorted(found):
            k = tuple(targets)
            if k in seen:
                continue
            seen.add(k)
            rems.append({'f': u['id'], 'lb': lb[0].upper() + lb[1:], 'cm': '', 'to': targets, 'auto': True})
    return rems


def main():
    tot = 0
    for f in sorted(glob.glob(os.path.join(ROOT, 'laws', '*.json'))):
        if f.endswith('index.json'):
            continue
        law = json.load(open(f, encoding='utf-8'))
        if law.get('id') in SKIP:
            continue
        keep = [r for r in law.get('rems', []) if not r.get('auto')]
        law['rems'] = keep + build(law)
        n = len(law['rems']) - len(keep)
        tot += n
        print(os.path.basename(f), n)
        json.dump(law, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('total', tot)


if __name__ == '__main__':
    main()
