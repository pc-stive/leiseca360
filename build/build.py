import json, sys, re
sys.path.insert(0, '/home/user/build')
from content import EXT, Q, F, J
d = json.load(open('/tmp/w/lgpd_base.json', encoding='utf-8'))
ids = {u['id'] for u in d['units']}
for u in d['units']:
    u['x'] = u['x'].replace('’', '').strip()
for r in d['rems']:
    if r.get('ext'): r['tx'] = EXT.get(r['lb'], '')
bad = [x[0] for x in Q + F + J if x[0] not in ids]
assert not bad, bad
law = dict(id='lgpd', sigla='LGPD', nome='Lei nº 13.709/2018', titulo='Lei Geral de Proteção de Dados Pessoais',
           vigente='Texto vigente em 14/12/2026 (Planalto, compilada)', units=d['units'], rems=d['rems'],
           q=[dict(id='q%d' % i, u=a, s=s, g=g, j=j) for i, (a, s, g, j) in enumerate(Q, 1)],
           f=[dict(id='f%d' % i, u=a, fr=fr, bk=bk) for i, (a, fr, bk) in enumerate(F, 1)],
           jur=[dict(u=a, t=t, x=x) for a, t, x in J])
json.dump(law, open('/home/user/app/laws/lgpd.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
json.dump([dict(id='lgpd', sigla='LGPD', nome='Lei nº 13.709/2018', titulo='Lei Geral de Proteção de Dados Pessoais', file='laws/lgpd.json')],
          open('/home/user/app/laws/index.json', 'w', encoding='utf-8'), ensure_ascii=False)
print(len(Q), 'q', len(F), 'f', len(J), 'j')
