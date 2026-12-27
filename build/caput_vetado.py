# Artigo com o caput vetado, mas com parágrafos em vigor (LAI, arts. 19 e 35): os PDFs e o leitor deixam de fora a linha
# "Art. N (VETADO)", e os parágrafos ficam presos ao artigo anterior. Este script recoloca o artigo e corrige os ids.
# Uso, na raiz do repositório, depois de build_all.py e antes de auto_rems.py: python3 build/caput_vetado.py
# Pode ser rodado de novo sem efeito. Ao incluir um caso aqui, inclua os ids antigos em IDANT, no index.html,
# para as marcações já feitas continuarem aparecendo.
import json
NOTA = 'Só %s. %s em vigor.'
# lei: [(artigo anterior, artigo vetado, parágrafos que são dele, parágrafos também vetados, nota)]
CASOS = {'l12527': [
    ('18', '19', ['2'], ['1'], NOTA % ('o caput e o § 1º foram vetados', 'O § 2º está')),
    ('34', '35', ['1', '2', '3', '4', '5'], [], NOTA % ('o caput foi vetado', 'Os §§ 1º a 5º estão')),
]}
for lei, casos in CASOS.items():
    arq = 'laws/%s.json' % lei
    d = json.load(open(arq, encoding='utf-8')); n = 0
    for ant, art, pars, vet, nota in casos:
        if any(u['id'] == 'a' + art for u in d['units']): continue
        troca = {}
        for u in d['units']:
            p = u['id'].split('-')
            if p[0] == 'a' + ant and len(p) > 1 and p[1] in {'p' + x for x in pars}:
                troca[u['id']] = '-'.join(['a' + art] + p[1:])
        i = next(k for k, u in enumerate(d['units']) if u['id'] in troca)
        for u in d['units']: u['id'] = troca.get(u['id'], u['id'])
        for r in d['rems']:
            r['f'] = troca.get(r['f'], r['f']); r['to'] = [troca.get(t, t) for t in r['to']]
        for x in d['q'] + d['f'] + d['jur']: x['u'] = troca.get(x['u'], x['u'])
        novo = [dict(t='art', id='a' + art, lb='Art. %s.' % art, x='(VETADO).', av=nota)]
        novo += [dict(t='par', id='a%s-p%s' % (art, v), lb='§ %sº' % v, x='(VETADO).') for v in vet]
        d['units'][i:i] = novo; n += 1
    if n:
        json.dump(d, open(arq, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); print(lei, n, 'artigos recolocados')
