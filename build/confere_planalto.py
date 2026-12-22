# Compara o texto das leis do app com o texto atual do Planalto e mostra o que diverge. Só lê; não muda nada.
# Uso, na raiz do repositório: python3 build/confere_planalto.py [--data]
#   --data  grava a data da conferência no campo "vigente" das leis em que tudo bateu
# Resoluções da ANPD (r18-2024, r36-2026) não estão no Planalto: conferir em gov.br/anpd ou no DOU.
import sys, json, re, html, subprocess, datetime
from concurrent.futures import ThreadPoolExecutor
B = 'https://www.planalto.gov.br/ccivil_03/'
URL = {'lgpd': '_ato2015-2018/2018/lei/l13709compilado.htm', 'l15211': '_ato2023-2026/2025/lei/l15211.htm',
       'd12880': '_ato2023-2026/2026/decreto/d12880.htm', 'l12965': '_ato2011-2014/2014/lei/l12965.htm',
       'd8771': '_ato2015-2018/2016/decreto/d8771.htm', 'cf88': 'constituicao/constituicao.htm',
       'l13848': '_ato2019-2022/2019/lei/l13848.htm', 'l9986': 'leis/l9986.htm',
       'l15352': '_ato2023-2026/2026/lei/l15352.htm', 'l12527': '_ato2011-2014/2011/lei/l12527.htm',
       'd7724': '_ato2011-2014/2012/decreto/d7724.htm'}
AGENTE = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36'
NOTA = r'\([^()]*(?:Lei|Vide|Decreto|Emenda|Medida|Vig|Regul|Promulg)[^()]*\)'

def norm(s):
    # sem notas, pontuação nem números: sobra só o texto da norma
    s = re.sub(NOTA, '', html.unescape(re.sub(r'<[^>]+>', '', s)))
    s = re.sub(r'(?i)vigência( encerrada)?', '', s)  # links soltos
    return re.sub(r'[\W_ºª\d]', '', s).lower()

def confere(e):
    d = json.load(open(e['file'], encoding='utf-8'))
    url = d.get('fonte') or (B + URL[e['id']] if e['id'] in URL else None)
    if not url: return e, d, None
    b = subprocess.run(['curl', '-sfL', '-m', '90', '-A', AGENTE, url], capture_output=True).stdout
    try: t = b.decode('utf8')
    except UnicodeDecodeError: t = b.decode('cp1252', 'replace')
    t = re.sub(r'(?is)<(strike|s|del)\b[^>]*>.*?</\1>', '', t)
    if len(t) < 5000: return e, d, 'baixa'
    n = norm(t)
    return e, d, [u for u in d['units'] if u['t'] not in ('tit', 'cap', 'sec') and norm(u.get('x') or '') not in n]

hoje = datetime.date.today().strftime('%d/%m/%Y')
with ThreadPoolExecutor(6) as ex:
    for e, d, r in ex.map(confere, json.load(open('laws/index.json', encoding='utf-8'))):
        if r is None: print(e['id'], 'sem fonte no Planalto'); continue
        if r == 'baixa': print(e['id'], 'não consegui baixar'); continue
        print(e['id'], 'ok' if not r else '%d diferença(s)' % len(r))
        for u in r: print('   ', u['id'], (u.get('x') or '')[:140])
        if not r and '--data' in sys.argv:
            resto = re.sub(r'^(Texto (?:vigente|conferido com o Planalto)[^.]*\.?\s*)+', '', re.sub(r'^Texto vigente em [\d/]+ \([^)]*\)', '', d['vigente']))
            d['vigente'] = ('Texto conferido com o Planalto em %s. %s' % (hoje, resto)).strip()
            if d['vigente'].endswith('/' + hoje[-4:] + '.'): d['vigente'] = d['vigente'][:-1]
            json.dump(d, open(e['file'], 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
