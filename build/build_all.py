# Gera laws/<id>.json e laws/index.json a partir dos PDFs da pasta LEGISLAÇÃO VIGENTE.
# Uso: python3 build_all.py <pasta_dos_pdfs> <pasta_app/laws>
# Para incluir ou atualizar uma norma: coloque o PDF na pasta, ajuste normas.json e rode de novo.
# Os ids dos dispositivos seguem a numeração (a5-II, a18-p3...), então anotações e marcações continuam valendo.
import json, os, subprocess, sys, glob
here = os.path.dirname(os.path.abspath(__file__))
pdfdir, outdir = sys.argv[1], sys.argv[2]
cfg = json.load(open(os.path.join(here, 'normas.json'), encoding='utf-8'))
tmp = os.path.join(here, '_tmp'); os.makedirs(tmp, exist_ok=True)
cat = []
for c in cfg:
    if c.get('fora'): continue  # fora do edital ANPD 2026 (cargo 3): o JSON fica no repositório, só sai do catálogo
    entry = dict(id=c['id'], sigla=c['sigla'], nome=c['nome'], apelido=c['apelido'], file='laws/%s.json' % c['id'])
    if c['parser'] != 'gen':
        cat.append(entry); continue  # LGPD e leis de alteração têm scripts próprios (build.py, build_alt.py)
    pdf = glob.glob(os.path.join(pdfdir, c['n'] + ' - *.pdf'))[0]
    txt = os.path.join(tmp, c['n'] + '.txt'); js = os.path.join(tmp, c['n'] + '.json')
    subprocess.run(['pdftotext', pdf, txt], check=True)
    subprocess.run([sys.executable, '-I', os.path.join(here, 'parse_gen.py'), txt, js], check=True)
    d = json.load(open(js, encoding='utf-8'))
    old = os.path.join(outdir, c['id'] + '.json')
    q, f = [], []
    if os.path.exists(old):  # mantém questões e flashcards já escritos
        o = json.load(open(old, encoding='utf-8')); ids = {u['id'] for u in d['units']}
        q = [x for x in o.get('q', []) if x['u'] in ids]; f = [x for x in o.get('f', []) if x['u'] in ids]
    law = dict(id=c['id'], sigla=c['sigla'], nome=c['nome'], titulo=c['apelido'], ementa=d['meta']['ementa'],
               vigente=d['meta']['vig'].rstrip('.'), units=d['units'], rems=[], q=q, f=f, jur=[])
    json.dump(law, open(old, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    cat.append(entry)
# junta as normas geradas por build_planalto.py (planalto.json) e as do DOU, que já estão no catálogo
old = json.load(open(os.path.join(outdir, 'index.json'), encoding='utf-8')) if os.path.exists(os.path.join(outdir, 'index.json')) else []
mine = {e['id'] for e in cat}; fora = {c['id'] for c in cfg if c.get('fora')}
cat += [e for e in old if e['id'] not in mine and e['id'] not in fora]
json.dump(cat, open(os.path.join(outdir, 'index.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print(len(cat), 'normas no catálogo')
