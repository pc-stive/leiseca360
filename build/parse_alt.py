# Parser para leis curtas que alteram outras leis (texto entre aspas vira citação do artigo).
import re, json, sys
src, out = sys.argv[1], sys.argv[2]
L = [l.rstrip() for l in open(src, encoding='utf-8').read().split('\n')]
ROM = r'[IVXLC]+(?:-[A-Z])?'
re_art = re.compile(r'^Art\.\s*(\d+(?:-[A-Z])?)\s*[º°o]?\.?\s*(.*)$')
re_par = re.compile(r'^§\s*(\d+)\s*[º°]?\.?\s+(.*)$')
re_pu = re.compile(r'^Parágrafo único\.?\s*(.*)$')
re_inc = re.compile(r'^(' + ROM + r')\s*[-–]\s*(.*)$')
re_ali = re.compile(r'^([a-z])\)\s*(.*)$')
OPEN = ('“', '"', '‘', "'")
STRUCT = re.compile(r'^(?:[“"‘\']+)?(?:Art\.|§|Parágrafo único|' + ROM + r'\s*[-–]|[a-z]\)|CAPÍTULO|Seção|\(…\))')
DOTS = re.compile(r'^[“"‘\'\s]*\.{8,}[”"’\'\s]*(\(NR\))?[”"’\'\s.]*$')
units = []; art = par = inc = None; cur = None; inq = False; started = False
def closes(l):
    s = l.strip()
    return '(NR)' in s or s.endswith(('”', '"', '”.', '."', "’”", "'\""))
for raw in L:
    line = raw.strip()
    if not line: continue
    if not started:
        if re_art.match(line): started = True
        else: continue
    if line.startswith(('Brasília', 'Congresso Nacional, em')): break
    if not inq and line.startswith(OPEN):
        inq = True; cur['cit'] = cur.get('cit', [])
        cur['cit'].append('')
    if inq:
        if DOTS.match(line): seg = '(…)'
        else: seg = line
        cit = cur['cit']
        if DOTS.match(line) or STRUCT.match(line) or not cit[-1]:
            if cit[-1]: cit.append(seg)
            else: cit[-1] = seg
        else:
            cit[-1] += ' ' + seg
        if closes(line): inq = False
        continue
    if line in ('(NR)', '”.', '”', '"'): continue
    if DOTS.match(line): continue
    m = re_art.match(line)
    if m:
        art = m.group(1).replace('-', '').lower(); par = inc = None
        n = int(re.match(r'\d+', m.group(1)).group())
        cur = dict(t='art', id='a' + art, lb='Art. ' + m.group(1) + ('º' if n < 10 else '.'), x=m.group(2)); units.append(cur); continue
    m = re_par.match(line)
    if m:
        par = 'p' + m.group(1); inc = None; n = int(m.group(1))
        cur = dict(t='par', id='a%s-%s' % (art, par), lb='§ ' + m.group(1) + ('º' if n < 10 else '.'), x=m.group(2)); units.append(cur); continue
    m = re_pu.match(line)
    if m:
        par = 'pu'; inc = None
        cur = dict(t='par', id='a%s-pu' % art, lb='Parágrafo único.', x=m.group(1)); units.append(cur); continue
    m = re_inc.match(line)
    if m and m.group(2):
        inc = m.group(1).replace('-', '')
        cur = dict(t='inc', id='a' + art + ('-' + par if par else '') + '-' + inc, lb=m.group(1) + ' -', x=m.group(2)); units.append(cur); continue
    m = re_ali.match(line)
    if m and inc:
        cur = dict(t='ali', id='a' + art + ('-' + par if par else '') + '-' + inc + '-' + m.group(1), lb=m.group(1) + ')', x=m.group(2)); units.append(cur); continue
    cur['x'] += ' ' + line
def clean(s):
    s = re.sub(r'\s+', ' ', s).strip()
    return s.replace('DiretorPresidente', 'Diretor-Presidente')
for u in units:
    u['x'] = clean(u['x'])
    if 'cit' in u: u['cit'] = [clean(c) for c in u['cit'] if clean(c)]
    m = re.search(r'\s*(\((?:Produção de efeito|Redação dada|Incluíd[oa]|Vide|Vigência)[^)]*\))\s*$', u['x'])
    if m: u['n'] = m.group(1); u['x'] = u['x'][:m.start()].strip()
ids = [u['id'] for u in units]; assert len(ids) == len(set(ids)), [i for i in ids if ids.count(i) > 1]
json.dump(units, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(units), 'units', sum(len(u.get('cit', [])) for u in units), 'cit lines')
