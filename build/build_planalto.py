# Baixa normas do Planalto (texto compilado), tira o texto tachado (revogado) e gera laws/<id>.json.
# Uso: python3 -I build_planalto.py <pasta_app/laws> [id ...]
# As normas estão em planalto.json. O Planalto só responde com User-Agent de navegador.
# Campos opcionais: "arts" (só esses artigos entram) e "aviso" (quadro no alto da lei; na janela da teoria aparece só a 1ª frase).
# Mantém questões e flashcards já escritos (como build_all.py). Atualiza laws/index.json.
import json, os, re, subprocess, sys, urllib.request
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from h2t import html_to_lines
outdir = sys.argv[1]; only = set(sys.argv[2:])
cfg = json.load(open(os.path.join(here, 'planalto.json'), encoding='utf-8'))
tmp = os.path.join(here, '_tmp'); os.makedirs(tmp, exist_ok=True)
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'
VIG = 'Texto vigente extraído em %s. Dispositivos revogados e vetados e redações antigas foram retirados; as notas de alteração foram mantidas em cinza'
HDR_DROP = re.compile(r'^(Presidência da República|Casa Civil|Subchefia para Assuntos Jurídicos|Secretaria Especial para Assuntos Jurídicos|Secretaria-Geral|\(?Regulamento\)?\s*\(?Vigência\)?|Mensagem de veto|Vigência|\(?Regulamento\)?|Regulamentação|Produção de efeito|Conversão da Medida Provisória.*|\(?Vide .*|Texto compilado|\(?Promulgação.*|Exposição de motivos|Partes mantidas pelo Congresso Nacional|Mensagem de veto.*)$', re.I)
ROM = r'[IVXLC]+'

def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    return urllib.request.urlopen(req, timeout=120).read()

def first_body(L):
    for i, l in enumerate(L):
        if re.match(r'^(Art\.\s*\d|(CAPÍTULO|TÍTULO|LIVRO|PARTE)\b)', l): return i
    return len(L)

def clean(L, c):
    b = first_body(L)
    head = [re.sub(r'^Vigência\s+', '', l) for l in L[:b] if not HDR_DROP.match(l)]
    body = L[b:]
    out = []
    for l in body:
        # linha só com "Vigência" (link) ou, nas normas parciais, só com a nota do dispositivo riscado: colaria no texto anterior
        if re.match(r'^\(?Vigência\)?$', l) or (c.get('arts') and re.match(r'^\(?Revogad[oa]\b[^()]*\)(\s*Vigência)?$', l)): continue
        # assinatura sem vírgula ou no Rio de Janeiro: normaliza para o parser pular
        if re.match(r'^(Brasília|Rio de Janeiro)\b[ ,]+\d', l) or re.match(r'^Brasília,', l): l = 'Brasília, ' + l.split(' ', 1)[-1]
        l = re.sub(r'(\s+(Regulamento|Vigência|Produção de efeitos?|\(Regulamento\)))+$', '', l)
        l = re.sub(r'^§\s*(\d+)\s*[º°o]\s*-\s*([A-Z])\b', r'§ \1-\2', l)
        out.append(l)
    L = head + out
    if c.get('cut'):
        for i, l in enumerate(L):
            if re.match(c['cut'], l): L = L[:i]; break
    return L

def cf_extract(L, ranges):
    # trechos da CF: artigos dos intervalos pedidos, com os cabeçalhos que vêm logo antes deles
    keep = []; take = False; pend = []
    def upper(l):
        a = [c for c in l if c.isalpha()]; return len(a) >= 3 and all(c.isupper() for c in a)
    for l in L:
        if l.startswith('ATO DAS DISPOSIÇÕES CONSTITUCIONAIS TRANSITÓRIAS'): break
        m = re.match(r'^Art\.\s*(\d+)', l)
        if m:
            n = int(m.group(1)); take = any(a <= n <= b for a, b in ranges)
            if take: keep += pend
            pend = []
        elif re.match(r'^(TÍTULO|CAPÍTULO|Seção|SEÇÃO)\b', l) or (pend and (upper(l) or re.match(r'^D[aoe]s? ', l))):
            pend.append(l); take = False; continue
        if take: keep.append(l)
    return keep

def anexo_codigo(L):
    # Anexo do Decreto 1.171/1994: itens romanos e alíneas fora de artigos
    units = []; i = [k for k, l in enumerate(L) if l == 'ANEXO'][0]; hn = 100; inc = None
    units.append(dict(t='cap', id='h%d' % hn, lb='ANEXO', x=L[i + 1]))
    for l in L[i + 2:]:
        m = re.match(r'^(CAPÍTULO|Seção)\s+(' + ROM + r'|ÚNICO|ÚNICA)$', l)
        if m: hn += 1; units.append(dict(t='cap' if m.group(1) == 'CAPÍTULO' else 'sec', id='h%d' % hn, lb=('CAPÍTULO ' if m.group(1) == 'CAPÍTULO' else 'Seção ') + m.group(2), x='')); continue
        if units[-1]['t'] in ('cap', 'sec') and not units[-1]['x'] and not re.match(ROM + r'\s*-', l): units[-1]['x'] = l; continue
        m = re.match(r'^(' + ROM + r')\s*-\s*(.*)$', l)
        if m: inc = m.group(1); units.append(dict(t='inc', id='x1-' + inc, lb=inc + ' -', x=m.group(2))); continue
        m = re.match(r'^([a-z])\)\s*(.*)$', l)
        if m and inc: units.append(dict(t='ali', id='x1-%s-%s' % (inc, m.group(1)), lb=m.group(1) + ')', x=m.group(2))); continue
        if re.match(r'^Este texto não substitui', l): continue
        if units[-1]['t'] in ('inc', 'ali'): units[-1]['x'] += ' ' + l
        else: units.append(dict(t='txt', id='x1-t%d' % len(units), lb='', ref='Anexo', x=l))
    return units

import datetime
hoje = datetime.date.today().strftime('%d/%m/%Y')
idx_path = os.path.join(outdir, 'index.json')
cat = json.load(open(idx_path, encoding='utf-8'))
for c in cfg:
    if only and c['id'] not in only: continue
    html = fetch(c['url'])
    L = html_to_lines(html)
    if c.get('cf'):
        body = cf_extract(L, c['cf'])
        L = ['CONSTITUIÇÃO DA REPÚBLICA FEDERATIVA DO BRASIL DE 1988'] + body
    L = clean(L, c)
    code = None
    if c['id'] == 'd1171':
        code = anexo_codigo(L); L = L[:[k for k, l in enumerate(L) if l == 'ANEXO'][0]]
    txt = os.path.join(tmp, c['id'] + '.txt'); js = os.path.join(tmp, c['id'] + '.json')
    open(txt, 'w', encoding='utf-8').write('\n'.join([c['nome'], VIG % hoje, ''] + L) + '\n')
    subprocess.run([sys.executable, '-I', os.path.join(here, 'parse_gen.py'), txt, js], check=True)
    d = json.load(open(js, encoding='utf-8'))
    REV = re.compile(r'^\(?(Revogad[oa]s?|VETADO|Vetado|Revogado\(a\))\)?\.?$')
    todos = d['units'] + (code or []); vivos = [u['id'] for u in todos if not REV.match(u['x'].strip())]
    # dispositivo revogado ou vetado sai, a não ser que tenha parágrafo ou inciso em vigor (ex.: caput vetado)
    units = [u for u in todos if not REV.match(u['x'].strip()) or any(i.startswith(u['id'] + '-') for i in vivos)]
    # o Planalto às vezes não risca a redação antiga: se o dispositivo se repete, vale o que traz "Redação dada"
    for u in [u for u in units if re.search(r'_\d+$', u['id']) and 'Redação dada' in u.get('n', '')]:
        base = u['id'].rsplit('_', 1)[0]; units = [v for v in units if v['id'] != base]; u['id'] = base
    if c.get('arts'):
        units = [u for u in units if u['id'].split('-')[0] in {'a' + a for a in c['arts']}]
        assert {u['id'] for u in units if u['t'] == 'art'} == {'a' + a for a in c['arts']}, c['id']
    old = os.path.join(outdir, c['id'] + '.json'); q, f = [], []
    if os.path.exists(old):
        o = json.load(open(old, encoding='utf-8')); ids = {u['id'] for u in units}
        q = [x for x in o.get('q', []) if x['u'] in ids]; f = [x for x in o.get('f', []) if x['u'] in ids]
    law = dict(id=c['id'], sigla=c['sigla'], nome=c['nome'], titulo=c.get('titulo') or c['apelido'], ementa=c.get('ementa') or re.sub(r'^Produção de efeitos?\s+', '', re.sub(r'\s*\((Redação dada|Vide|Incluíd)[^)]*\)', '', d['meta']['ementa'])).strip(),
               vigente=VIG % hoje, units=units, rems=[], q=q, f=f, jur=[], fonte=c['url'])
    if c.get('aviso'): law['aviso'] = c['aviso']
    json.dump(law, open(old, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    entry = dict(id=c['id'], sigla=c['sigla'], nome=c['nome'], apelido=c['apelido'], file='laws/%s.json' % c['id'])
    cat = [e for e in cat if e['id'] != c['id']] + [entry]
    print(c['id'], len(units), 'dispositivos')
json.dump(cat, open(idx_path, 'w', encoding='utf-8'), ensure_ascii=False)
print(len(cat), 'normas no catálogo')
print('Agora rode: python3 build/limpa_revogado.py')
