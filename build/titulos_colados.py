# O extrator às vezes cola o título seguinte ("Capítulo II Da Vacância") no fim do dispositivo anterior.
# Este script separa: o dispositivo fica só com o texto dele e o título vira cabeçalho próprio.
# Uso, na raiz do repositório, depois de limpa_revogado.py: python3 build/titulos_colados.py
import json, re
LEIS = ['l8112']
# outras sobras do extrator, conferidas com o Planalto: (lei, dispositivo) -> troca
SOBRAS = {
    ('l13848', 'a3-p2-I-c'): (r'estudos dimensionamento(.*servidores;) de$', r'estudos de dimensionamento\1'),
    ('l14133', 'a190'): (r'(\s*Vigência encerrada)+$', ''),
    ('l14133', 'a193-I'): (r'(\s*Vigência encerrada)+$', ''),
    ('lindb', 'a30-pu'): (r'\s*\(Incluído pela Lei nº 13\.655, de 2018\) Rio de Janeiro.*$', ''),
}
PARTE = r'(?:T[ií]tulo|Cap[ií]tulo) (?:[IVXLC]+|Único)'
FIM = re.compile(r'(?<=[.;)\d])\s+((?:' + PARTE + r'(?: (?:D[aeo]s? |Disposiç)[^().;]*?)?(?:\s+(?=' + PARTE + r')|$))+)$')
for lei in LEIS:
    f = 'laws/%s.json' % lei; d = json.load(open(f, encoding='utf-8')); out = []; n = 0
    for u in d['units']:
        out.append(u); x = u.get('x') or ''
        if u['t'] in ('tit', 'cap', 'sec'):
            u['x'] = re.sub(r'^\(Incluído[^)]*\)\s*', '', re.sub(r'^Subseção [IVXLC]+ ', '', x)); continue
        m = FIM.search(x)
        if m:
            n += 1; u['x'] = x[:m.start()].rstrip()
            for k, (lb, nome) in enumerate(re.findall(r'(' + PARTE + r')\s*(.*?)(?=\s*' + PARTE + r'|$)', m.group(1))):
                out.append(dict(t='cap', id='hc-%s%s' % (u['id'], '-%d' % k if k else ''), lb=lb.upper(), x=nome))
        else: u['x'] = re.sub(r'\s*§$', '', x)
    d['units'] = out
    json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); print(lei, n, 'títulos separados')
for (lei, uid), (de, para) in SOBRAS.items():
    f = 'laws/%s.json' % lei; d = json.load(open(f, encoding='utf-8'))
    u = next(u for u in d['units'] if u['id'] == uid); y = re.sub(de, para, u['x'])
    if y != u['x']:
        u['x'] = y; json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); print(lei, uid, 'limpo')
