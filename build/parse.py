import re, json, sys
src, rem, out = sys.argv[1:4]
L = open(src, encoding='utf-8').read().split('\n')
ROM = r'[IVXLC]+(?:-[A-Z])?'
re_art = re.compile(r'^Art\.\s*(\d+(?:-[A-Z])?)\s*[º°o]?\.?\s+(.*)$')
re_par = re.compile(r'^§\s*(\d+)\s*[º°]?\.?\s*(?:-[A-Z])?\s+(.*)$')
re_pu = re.compile(r'^Parágrafo único\.?\s*(.*)$')
re_inc = re.compile(r'^(' + ROM + r')\s*[-–]\s*(.*)$')
re_ali = re.compile(r'^([a-z])\)\s*(.*)$')
re_cap = re.compile(r'^CAPÍTULO\s+([IVXLC]+)(.*)$')
re_sec = re.compile(r'^Seção\s+([IVXLC]+)(.*)$')
NOTA = re.compile(r'\s*(\((?:Redação dada|Incluíd[oa]|Vide|Revogad|Renumerad|Vigência)[^)]*\))\s*$')

def roman(s):
    v={'I':1,'V':5,'X':10,'L':50,'C':100};t=0;p=0
    for ch in reversed(s):
        x=v[ch]; t = t-x if x<p else t+x; p=max(p,x)
    return t

class SM:
    def __init__(s): s.art=None; s.par=None; s.inc=None
    def classify(s, line):
        m=re_art.match(line)
        if m:
            s.art=m.group(1).replace('-','').lower(); s.par=None; s.inc=None
            return dict(t='art', id='a'+s.art, lb='Art. '+m.group(1)+('º' if int(re.match(r'\d+',m.group(1)).group())<10 else '.'), x=m.group(2))
        if s.art is None: return None
        m=re_par.match(line)
        if m:
            n=m.group(1); s.par='p'+n; s.inc=None
            return dict(t='par', id='a%s-%s'%(s.art,s.par), lb='§ '+n+('º' if int(n)<10 else '.'), x=m.group(2))
        m=re_pu.match(line)
        if m:
            s.par='pu'; s.inc=None
            return dict(t='par', id='a%s-pu'%s.art, lb='Parágrafo único.', x=m.group(1))
        m=re_inc.match(line)
        if m and m.group(2):
            k=m.group(1); s.inc=k.replace('-','')
            base='a'+s.art+('-'+s.par if s.par else '')
            return dict(t='inc', id=base+'-'+s.inc, lb=k+' -', x=m.group(2))
        m=re_ali.match(line)
        if m and s.inc:
            base='a'+s.art+('-'+s.par if s.par else '')+'-'+s.inc
            return dict(t='ali', id=base+'-'+m.group(1), lb=m.group(1)+')', x=m.group(2))
        return None

units=[]; sm=SM(); cur=None; i=0; pend=None; started=False
while i < len(L):
    raw=L[i]; line=raw.strip(); i+=1
    if not started:
        if line.startswith('CAPÍTULO I'): started=True
        else: continue
    if line.startswith('Brasília'): break
    if not line: continue
    m=re_cap.match(line) or re_sec.match(line)
    if m and (line.startswith('CAPÍTULO') or line.startswith('Seção')):
        # title on next non-empty line(s) in caps
        j=i
        while j<len(L) and not L[j].strip(): j+=1
        title=L[j].strip(); i=j+1
        # title may continue if next line is uppercase and not structural
        while i<len(L) and L[i].strip() and L[i].strip().isupper() and not re_art.match(L[i].strip()) and not L[i].strip().startswith(('CAPÍTULO','Seção')):
            title+=' '+L[i].strip(); i+=1
        kind='cap' if line.startswith('CAPÍTULO') else 'sec'
        n=units and sum(1 for u in units if u['t']==kind) or 0
        nm=NOTA.search(m.group(0)); 
        u=dict(t=kind, id=('c' if kind=='cap' else 's')+str(sum(1 for u in units if u['t']=='cap'))+('' if kind=='cap' else '-'+m.group(1)), lb=('CAPÍTULO ' if kind=='cap' else 'Seção ')+m.group(1), x=title)
        if nm: u['n']=nm.group(1)
        units.append(u); cur=None; continue
    u=sm.classify(line)
    if u:
        units.append(u); cur=u
    elif cur:
        cur['x'] += ('' if cur['x'].endswith('-') and False else ' ') + line
for u in units:
    u['x']=re.sub(r'\s+',' ',u['x']).strip()
    m=NOTA.search(u['x'])
    while m:
        u['n']=(m.group(1)+(' '+u['n'] if 'n' in u else ''))
        u['x']=u['x'][:m.start()].strip(); m=NOTA.search(u['x'])
# dedupe ids
seen={}
for u in units:
    if u['id'] in seen: seen[u['id']]+=1; u['id']+='_'+str(seen[u['id']])
    else: seen[u['id']]=1

# ---- remissions
R=open(rem,encoding='utf-8').read().split('\n')
sm=SM(); cur=None; rems=[]; k=0; started=False
while k < len(R):
    line=R[k].strip(); k+=1
    if not started:
        if line.startswith('CAPÍTULO I'): started=True
        continue
    if line.startswith('↪'):
        lab=line[1:].strip(); k2=k
        body=[]
        while k2<len(R) and R[k2].strip() and not R[k2].strip().startswith('↪'):
            body.append(R[k2].strip()); k2+=1
        # label may wrap: continue while label has unbalanced paren
        while lab.count('(')>lab.count(')') and body: lab+=' '+body.pop(0)
        ci=[n for n,b in enumerate(body) if b.startswith('Comentário:')]
        com=' '.join(body[ci[0]:])[len('Comentário:'):].strip() if ci else ''
        lab=re.sub(r'\s*\(texto longo[^)]*\)','',lab)
        lab=re.sub(r':\s*texto transcrito acima','',lab)
        rems.append(dict(f=cur['id'] if cur else None, lb=lab.strip(), cm=re.sub(r'\s+',' ',com)))
        k=k2; continue
    u=sm.classify(line)
    if u: cur=u
ids={u['id'] for u in units}
def resolve(lb, frm):
    if re.search(r'\bLei\b|Constitui|Decreto|Código', lb): return [], True
    m=re.findall(r'\(Art\.\s*(\d+(?:-[A-Z])?)', lb) or re.findall(r'\barts?\.\s*(\d+(?:-[A-Z])?)', lb, re.I)
    arts=[]
    mm=re.search(r'\barts\.\s*([\dº\-A-Z,\se]+)', lb, re.I)
    if mm and '(Art.' not in lb:
        arts=[a.replace('-','').lower() for a in re.findall(r'(\d+(?:-[A-Z])?)', mm.group(1))]
    elif m: arts=[m[-1].replace('-','').lower()]
    elif frm: arts=[frm.split('-')[0][1:]]
    if not arts: return [], False
    a=arts[0]
    pars=[]
    pm=re.search(r'§§?\s*([\dº,\se]+)', lb)
    if pm: pars=['p'+x for x in re.findall(r'\d+', pm.group(1))]
    if 'parágrafo único' in lb.lower(): pars=['pu']
    incs=[]
    im=re.search(r'incisos?\s+((?:'+ROM+r')(?:\s*(?:,|e|ou|a)\s*(?:'+ROM+r'))*)', lb, re.I)
    if im:
        toks=re.findall(ROM, im.group(1))
        if re.search(r'\b'+ROM+r'\s+a\s+'+ROM, im.group(1)) and len(toks)==2:
            toks=[r for r in ['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII','XIII','XIV','XV','XVI','XVII','XVIII','XIX','XX','XXI','XXII','XXIII','XXIV','XXV'] if roman(toks[0])<=roman(r)<=roman(toks[1])]
        incs=[t.replace('-','') for t in toks]
    am=re.search(r'alíneas?\s+((?:[“"]?[a-z][”"]?(?:\s*,\s*|\s+e\s+|\s+ou\s+)?)+)', lb, re.I)
    alis=re.findall(r'[“"]?([a-z])[”"]?', am.group(1)) if am else []
    alis=[x for x in alis if x not in ('e','o','u')] if am else []
    out=[]
    for aa in arts:
        bases=['a'+aa+'-'+p for p in pars] or ['a'+aa]
        for b in bases:
            if incs:
                for ic in incs:
                    t=b+'-'+ic
                    if alis: out += [t+'-'+x for x in alis]
                    else: out.append(t)
            else: out.append(b)
    return [o for o in out if o in ids] or ([ 'a'+arts[0]] if 'a'+arts[0] in ids else []), False
unres=0
for r in rems:
    t,ext=resolve(r['lb'], r['f']); r['to']=t
    if ext: r['ext']=1
    if not t and not ext: unres+=1; print('UNRES', r)
json.dump(dict(units=units, rems=rems), open(out,'w',encoding='utf-8'), ensure_ascii=False)
print(len(units),'units', len(rems),'rems', unres,'unresolved', sum(1 for r in rems if r['cm']),'comments', sum(1 for r in rems if r['f'] is None),'nofrom')
