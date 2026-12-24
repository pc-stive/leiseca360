# Gera teoria.json: a "Teoria do mentor" da aba Edital, por disciplina e tópico do edital.json.
# O texto de cada disciplina fica em build/teoria/<ID>.py, com T (conteúdo) e F (o que falta conferir).
# Uso, na raiz do repositório: python3 build/build_teoria.py
import json,re,glob,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import questoes  # 'Agora, às questões' vem de build/questoes.py
def L(i,u,t): return f'<button type="button" class="te-l" data-elaw="{i}" data-eu="{u}">📖 {t}</button>'
def tb(h,rows): return '<div class="te-tb"><table><thead><tr>'+''.join(f'<th>{x}</th>' for x in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def ul(*x): return '<ul>'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
def p(x): return f'<p>{x}</p>'
def monta(f):
  d=os.path.basename(f)[:-3]
  g={'L':L,'tb':tb,'ul':ul,'p':p};exec(open(f).read(),g);T,F=g['T'],g['F'];assert set(T)==set(F),f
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
