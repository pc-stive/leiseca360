# O Planalto risca o dispositivo revogado, mas deixa a nota "(Revogado ...)" fora do risco. Ao extrair o texto,
# essa nota sobra e cola no dispositivo anterior, que está em vigor. Este script tira a nota que sobrou.
# Uso, na raiz do repositório, depois de build_planalto.py ou build_all.py: python3 build/limpa_revogado.py
import json, glob, re
NOTA = r'\(?Revogad[oa]s?\b[^()]*\)'
FIM = re.compile(r'(?:[\s*]*(?:(?<=\))\s*\.\s*)?' + NOTA + r')+[\s)*.]*$')
CAB = re.compile(r'.*\s((?:T[ií]tulo|Cap[ií]tulo) (?:[IVXLC]+|Único)) (D[aoe]s? [^()]+)$', re.S)
# exceções: aqui a nota é mesmo do dispositivo
FICA = {('l13874', 'a13')}
for f in sorted(glob.glob('laws/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    if 'units' not in d or d['id'] == 'l13853': continue  # lei de alteração: mostra os revogados de propósito
    out = []; n = 0
    for u in d['units']:
        out.append(u); x = u.get('x') or ''
        if u['t'] in ('cap', 'sec', 'tit') or (d['id'], u['id']) in FICA or re.match(r'^\W*Revogad', x): continue
        novo = None
        m = CAB.match(x)
        if m and re.search(NOTA, x):
            x = x[:m.start(1)].rstrip(); t = re.search(r'\sTítulo [IVXLC]+$', x)
            if t: x = x[:t.start()].rstrip()
            x = re.sub(r'\)\s+Capítulo [IVXLC]+ D.*' + NOTA + r'.*$', ')', x)  # capítulo todo revogado
            novo = dict(t='cap', id='hr-' + u['id'], lb=((t.group().strip() + ' ' if t else '') + m.group(1)).upper(), x=m.group(2))
        y = FIM.sub('', x) if re.search(NOTA, x) else x
        nt = re.sub(r'\s*' + NOTA, '', u.get('n') or '').strip()
        if y != u.get('x', '') or nt != (u.get('n') or ''):
            n += 1; u['x'] = y
            if nt: u['n'] = nt
            else: u.pop('n', None)
        if novo: out.append(novo)
    if n:
        d['units'] = out; json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); print(d['id'], n, 'dispositivos limpos')
