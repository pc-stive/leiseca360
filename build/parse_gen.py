# Leitor genérico de normas (lei, decreto, resolução com anexos, trechos da CF).
# Entrada: texto do PDF (pdftotext). Saída: JSON com meta (ementa, nota de vigência) e unidades.
import re, json, sys
src, out = sys.argv[1], sys.argv[2]
L = [l.rstrip() for l in open(src, encoding='utf-8').read().split('\n')]
ROM = r'[IVXLC]+(?:-[A-Z])?'
re_art = re.compile(r'^Art\.\s*(\d+)\s*(?:[º°o](?=[\s.\-–]|$))?\s*(-[A-Z](?=[.\s]|$))?\.*\s*[-–]?\s*(.*)$')
re_par = re.compile(r'^§\s*(\d+(?:-[A-Z])?)\s*[º°o]?\.?\s*[-–]?\s*(.*)$')
re_pu = re.compile(r'^Parágrafo único\.?\s*[-–]?\s*(.*)$')
re_inc = re.compile(r'^(' + ROM + r')\s*[-–]\s*(.*)$')
re_ali = re.compile(r'^([a-z])\)\s*(.*)$')
re_head = re.compile(r'^(LIVRO|PARTE|TÍTULO|CAPÍTULO|Seção|SEÇÃO|Subseção|SUBSEÇÃO)\s+(' + ROM + r'|ÚNICA|ÚNICO|Única|Único)\b\s*[-–.]?\s*(.*)$')
re_anexo = re.compile(r'^ANEXO(?:\s+(' + ROM + r'|ÚNICO))?\b\s*(.*)$')
re_apx = re.compile(r'^APÊNDICE\s+(' + ROM + r'|ÚNICO)\b\s*(.*)$')
re_cla = re.compile(r'^CLÁUSULA\s+(\d+)\.\s*(.*)$')
re_item = re.compile(r'^(\d+\.\d+(?:\.\d+)?)\.\s+(.*)$')
NOTA = re.compile(r'\s*(\((?:Redação dada|Incluíd[oa]|Vide|Revogad|Renumerad|Vigência|Regulamento|Produção de efeito|Promulgação|Retificad)[^)]*\))\s*$')
SKIP = re.compile(r'^(Diretor-Presidente|DIRETOR-PRESIDENTE|Presidente da Mesa.*|Este texto não substitui.*|Observação:.*)$')
OPEN = ('“', '"', '‘')
DOTS = re.compile(r'^[“"‘\'\s]*\.{8,}[”"’\'\s]*(\(NR\))?[”"’\'\s.]*$')

def is_upper(s):
    letters = [c for c in s if c.isalpha()]
    return len(letters) >= 3 and all(c.isupper() for c in letters)

# meta
meta = {'vig': '', 'ementa': ''}
vig = []
for l in L[1:10]:
    if not vig and not l.strip().startswith('Texto'): continue
    if not l.strip(): break
    vig.append(l.strip())
meta['vig'] = re.sub(r'\s+', ' ', ' '.join(vig))
start = None
for i, l in enumerate(L):
    s = l.strip()
    if re_art.match(s) or re_head.match(s):
        start = i; break
# ementa: linhas depois do título (LEI Nº / DECRETO Nº / RESOLUÇÃO) até o preâmbulo
for i, l in enumerate(L[:start]):
    if re.match(r'^(LEI|DECRETO|RESOLUÇÃO|Resolução|CONSTITUIÇÃO)\b', l.strip()):
        em = []
        for k in L[i + 1:start]:
            s = k.strip()
            if not s: 
                if em: break
                continue
            if re.match(r'^(O PRESIDENTE|A PRESIDENTA|O VICE|Faço saber|O CONSELHO|Observação|RESOLUÇÃO|Conversão|Medida|Provisória|nº \d|Mensagem|Vigência|1988$|Dispositivos sobre)', s): break
            if s.startswith('Publicado no DOU'): continue
            if re.match(r'^(LEI|DECRETO)\b', s): continue
            em.append(s)
        meta['ementa'] = re.sub(r'\s+', ' ', ' '.join(em)).replace('cláusulaspadrão', 'cláusulas-padrão')
        break

units = []; pre = ''; art = par = inc = None; cur = None; inq = False; hn = 0; lasthead = None; cla = None; apx = None; tn = 0
i = start
def add(u):
    global cur
    units.append(u); cur = u
while i < len(L):
    line = L[i].strip(); i += 1
    if not line: continue
    if line.startswith('Brasília,') or line.startswith('Congresso Nacional, em'):
        # pula assinaturas até um ANEXO
        while i < len(L) and not re_anexo.match(L[i].strip()): i += 1
        continue
    if SKIP.match(line): continue
    # citações (texto que a norma inclui em outra lei)
    if inq or (cur and line.startswith(OPEN) and (cur['x'].rstrip().endswith(':') or 'passa a vigorar' in cur['x'])):
        if not inq: inq = True; cur.setdefault('cit', []).append('')
        cit = cur['cit']; seg = '(…)' if DOTS.match(line) else line
        if DOTS.match(line) or re.match(r'^[“"‘]*(Art\.|§|Parágrafo único|' + ROM + r'\s*[-–]|[a-z]\)|CAPÍTULO|Seção)', line) or not cit[-1]:
            if cit[-1]: cit.append(seg)
            else: cit[-1] = seg
        else: cit[-1] += ' ' + seg
        s = line
        if '(NR)' in s or s.endswith(('”', '"', '”.', '."')): inq = False
        continue
    if DOTS.match(line) or line in ('(NR)', '”', '”.'): continue
    if re.match(r'^' + ROM + r'$', line): continue
    m = re_apx.match(line)
    if m:
        title = m.group(2).strip()
        while i < len(L) and is_upper(L[i].strip()): title += ' ' + L[i].strip(); i += 1
        hn += 1; apx = 'Apêndice ' + m.group(1); pre = 'y%d' % hn
        add(dict(t='cap', id='h%d' % hn, lb='APÊNDICE ' + m.group(1), x=title)); continue
    if apx:
        if cur['t'] == 'cap' or re.search(r'[.:;]$', cur['x'].rstrip()) or not cur['x']:
            tn += 1; add(dict(t='txt', id=pre + 't%d' % tn, lb='', ref=apx, x=line))
        else: cur['x'] += ' ' + line
        continue
    m = re_anexo.match(line)
    if m and (not m.group(2) or is_upper(m.group(2)) or m.group(2).startswith('(')):
        n = m.group(1) or ''; pre = 'x' + (str(len([u for u in units if u['t'] == 'cap' and u['lb'].startswith('ANEXO')]) + 1)) + '-'
        title = NOTA.sub('', m.group(2)).strip()
        while i < len(L) and is_upper(L[i].strip()) and not re_head.match(L[i].strip()) and not re_art.match(L[i].strip()):
            title += (' ' if title else '') + L[i].strip(); i += 1
        hn += 1; add(dict(t='cap', id='h%d' % hn, lb=('ANEXO ' + n).strip(), x=title))
        art = par = inc = None; cla = None; continue
    m = re_head.match(line)
    if m:
        kind = m.group(1).capitalize(); num = m.group(2); rest = NOTA.sub('', m.group(3)).strip()
        lb = (kind.upper() if kind in ('Livro', 'Parte', 'Título', 'Capítulo') else kind) + ' ' + num
        if lasthead == lb and rest:
            # cabeçalho repetido com texto colado (tabelas do PDF)
            rem = rest
            if cur: cur['x'] += ' ' + rem
            continue
        if not rest:
            while i < len(L) and not L[i].strip(): i += 1
            if i < len(L): rest = L[i].strip(); i += 1
        while kind in ('Livro', 'Parte', 'Título', 'Capítulo') and i < len(L) and is_upper(L[i].strip()) and not re_head.match(L[i].strip()) and not re_art.match(L[i].strip()) and not re_anexo.match(L[i].strip()):
            rest += ' ' + L[i].strip(); i += 1
        hn += 1; lasthead = lb
        add(dict(t='cap' if kind in ('Livro', 'Parte', 'Título', 'Capítulo') else 'sec', id='h%d' % hn, lb=lb, x=rest.strip(' -–')))
        continue
    m = re_cla.match(line)
    if m:
        n = m.group(1)
        if cla == n:
            rest = m.group(2)
            t = units[[u['id'] for u in units].index(pre + 'c' + n)]['x']
            if rest.startswith(t): rest = rest[len(t):].strip()
            if rest: cur['x'] += ' ' + rest
            continue
        cla = n; art = 'c' + n; par = inc = None
        add(dict(t='art', id=pre + 'c' + n, lb='Cláusula ' + n + '.', x=m.group(2))); continue
    m = re_item.match(line)
    if m and cla:
        par = 'i' + m.group(1).replace('.', '_'); inc = None
        add(dict(t='par', id=pre + art + '-' + par, lb=m.group(1) + '.', x=m.group(2))); continue
    m = re_art.match(line)
    if m:
        num = m.group(1); suf = m.group(2) or ''; art = (num + suf).replace('-', '').lower(); par = inc = None; cla = None
        n = int(num)
        add(dict(t='art', id=pre + 'a' + art, lb='Art. ' + num + ('º' if n < 10 else '') + suf + ('' if (n < 10 and not suf) else '.'), x=m.group(3))); continue
    if art is None and not cla:
        if cur: cur['x'] += ' ' + line
        continue
    open_sent = cur and cur['t'] not in ('cap', 'sec') and not re.search(r'([.:;!?)"”]|\b(e|ou))$', cur['x'].rstrip())
    m = re_par.match(line)
    if m and (open_sent or m.group(2).startswith(',')):
        cur['x'] += ' ' + line; continue
    if m:
        p = m.group(1).replace('-', ''); par = 'p' + p; inc = None; n = int(re.match(r'\d+', p).group())
        add(dict(t='par', id=pre + 'a%s-%s' % (art, par), lb='§ ' + m.group(1) + ('º' if n < 10 else '.'), x=m.group(2))); continue
    m = re_pu.match(line)
    if m:
        par = 'pu'; inc = None
        add(dict(t='par', id=pre + 'a%s-pu' % art, lb='Parágrafo único.', x=m.group(1))); continue
    m = re_inc.match(line)
    if m and m.group(2):
        inc = m.group(1).replace('-', '')
        base = (pre + 'a' + art) if not cla else pre + art
        add(dict(t='inc', id=base + ('-' + par if par else '') + '-' + inc, lb=m.group(1) + ' -', x=m.group(2))); continue
    m = re_ali.match(line)
    if m:
        base = (pre + 'a' + art) if not cla else pre + art
        add(dict(t='ali', id=base + ('-' + par if par else '') + ('-' + inc if inc else '') + '-' + m.group(1), lb=m.group(1) + ')', x=m.group(2))); continue
    if is_upper(line) and len(line) < 80 and not cur['x'].rstrip().endswith((',', ';')) and cur['t'] != 'cap':
        continue  # assinatura ou rubrica solta
    cur['x'] += ' ' + line

while units and units[-1]['t'] in ('cap', 'sec'): units.pop()  # cabeçalho sem conteúdo no fim
def clean(s): return re.sub(r'\s+', ' ', s).strip()
for u in units:
    u['x'] = clean(u['x'])
    if 'cit' in u: u['cit'] = [re.sub(r'\s*\.{5,}\s*', ' (…) ', clean(c)).strip() for c in u['cit'] if clean(c)]
    m = NOTA.search(u['x'])
    while m:
        u['n'] = m.group(1) + (' ' + u['n'] if 'n' in u else ''); u['x'] = u['x'][:m.start()].strip(); m = NOTA.search(u['x'])
seen = {}
for u in units:
    if u['id'] in seen: seen[u['id']] += 1; u['id'] += '_' + str(seen[u['id']])
    else: seen[u['id']] = 1
json.dump(dict(meta=meta, units=units), open(out, 'w', encoding='utf-8'), ensure_ascii=False)
print(src, len(units), 'units', sum(1 for u in units if u['t'] == 'art'), 'arts', sum(1 for v in seen.values() if v > 1), 'dup ids', max(len(u['x']) for u in units), 'maxlen')
