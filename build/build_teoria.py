# Gera teoria.json: a "Teoria do mentor" da aba Edital, por disciplina e tópico do edital.json.
# O texto de cada disciplina fica em build/teoria/<ID>.py, com T (conteúdo) e F (o que falta conferir).
# Uso, na raiz do repositório: python3 build/build_teoria.py
import json,re,glob,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import questoes  # 'Agora, às questões' vem de build/questoes.py
def L(i,u,t): return f'<button type="button" class="te-l" data-elaw="{i}" data-eu="{u}">📖 {t}</button>'
# Decreto da AIR: não é citado no edital do cargo 3; o link vai sempre com o aviso, em parágrafo próprio (não mexe nos blocos já marcados)
def AIR(*us): return p(' '.join(L('d10411',u,'Decreto 10.411, '+t) for u,t in us)+' <span class="te-c">não citado no edital do cargo 3</span>')
def tb(h,rows): return '<div class="te-tb"><table><thead><tr>'+''.join(f'<th>{x}</th>' for x in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def ul(*x): return '<ul>'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
def p(x): return f'<p>{x}</p>'
# Mapas mentais (estilo .mm do index.html). Galho = texto ou (texto, [galhos]). Cada nó é <p>: o marca-texto trabalha por bloco.
def _mm(t,x): return f'<div class="mm"><div class="mm-t">🗺️ {t}</div>{x}</div>'
def _gs(gs,cor=0): return '<ul>'+''.join(f'<li{f" class=mm-{k%4+1}" if cor else ""}><p class="n">{g if isinstance(g,str) else g[0]}</p>{"" if isinstance(g,str) else _gs(g[1])}</li>' for k,g in enumerate(gs))+'</ul>'
def mapa(t,raiz,*gs): return _mm(t,f'<div class="mm-m"><p class="n mm-r">{raiz}</p>{_gs(gs,1)}</div>')
def passos(t,*ps): return _mm(t,'<ol class="mm-s">'+''.join(f'<li class="mm-{k%4+1}"><i>{m}</i><p class="n">{n}</p>'+(f'<div class="mm-m" style="flex:1">{_gs(gs)}</div>' if gs else '')+'</li>' for k,(m,n,gs) in enumerate(ps))+'</ol>')
def escada(t,*ds): return _mm(t,'<div class="mm-e">'+''.join(f'<div class="mm-{k+1}">{p(a)}{p(b)}</div>{p(c)}' for k,(a,b,c) in enumerate(ds))+'</div>')
def fluxo(t,*fs): return _mm(t,''.join(f'<div class="mm-f{" alt" if k else ""}">'+''.join(f'<div class="mm-{c}">{p(a)}{p(b)}</div>' for c,a,b in f)+'</div>' for k,f in enumerate(fs)))
def lados(t,*ls): return _mm(t,'<div class="mm-l">'+''.join(f'<div class="mm-{k+1}"><p class="n">{h}</p><ul>'+''.join(f'<li{" class=eq" if e else ""}>{p(x)}</li>' for e,x in its)+'</ul></div>' for k,(h,its) in enumerate(ls))+'</div>')
def monta(f):
  d=os.path.basename(f)[:-3]
  g={'L':L,'AIR':AIR,'tb':tb,'ul':ul,'p':p,'mapa':mapa,'passos':passos,'escada':escada,'fluxo':fluxo,'lados':lados};exec(open(f).read(),g);T,F=g['T'],g['F'];assert set(T)==set(F),f
  for n,x in F.items():
    pre=x.pop('secoes')
    for a in pre: assert a=='' or sum(s[0].startswith(a) for s in T[n]['secoes'])==1,(f,n,a)  # '' marca todas as seções
    for s in T[n]['secoes']:
      if any(s[0].startswith(a) for a in pre): s.append(1)
    T[n]['falta']=x
  assert set(T)==set(questoes.Q[d]),(d,set(T)^set(questoes.Q[d]))
  for n,t in T.items(): t['questoes']=questoes.html(d,n)
  for t in T.values(): t['min']=max(1,round(len(re.sub('<[^>]+>',' ',json.dumps(t,ensure_ascii=False)).split())/130))
  return T
out={'fontes':'Texto do mentor. A maior parte foi orientada por uma amostra de questões do Cebraspe; quando não foi, o quadro avisa. O quadro “O que falta neste resumo” diz o que foi conferido na fonte e o que não foi. Os itens de treino são inéditos, salvo os que trazem banca e ano: esses foram adaptados para certo ou errado, com texto próprio.'}
top={d['id']:{t['n'] for t in d['topicos']} for d in json.load(open('edital.json'))['disciplinas']}
for f in sorted(glob.glob('build/teoria/*.py')):
  d=os.path.basename(f)[:-3];out[d]=T=monta(f);assert set(T)<=top[d],(d,set(T)-top[d])
  for n,t in T.items():
    s=json.dumps(t,ensure_ascii=False);print(d,n,len(re.sub('<[^>]+>',' ',s).split()),'palavras')
    for i,u in re.findall(r'data-elaw=\\"([\w-]+)\\" data-eu=\\"([^"\\]*)',s):
      if u not in {x['id'] for x in json.load(open(f'laws/{i}.json'))['units']}: print('FALTA',i,u)
json.dump(out,open('teoria.json','w'),ensure_ascii=False,indent=1)
