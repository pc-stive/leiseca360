# Lei 13.853/2019: lei de alteração da LGPD. Cada linha do texto incluído pelo art. 2º vira um trecho
# próprio (marcável e anotável), com id pela numeração da LGPD (ex.: a2-L55J-XV), para as notas sobreviverem a atualizações.
# Uso: python3 parse_alt.py 23.txt 23.json && python3 build_13853.py 23.json <pasta_app/laws>
import json, re, sys
src, outdir = sys.argv[1], sys.argv[2]
units = json.load(open(src, encoding='utf-8'))
ROM = r'[IVXLC]+'
out = []
for u in units:
    if u['id'] != 'a2':
        if 'cit' in u: u['cit'] = [re.sub(r'\s*\.{5,}\s*', ' (…) ', c).strip() for c in u['cit']]
        out.append(u); continue
    cit = u.pop('cit'); out.append(u)
    art = par = inc = None; seen = {}
    for raw in cit:
        line = re.sub(r'\s*\.{5,}\s*', ' (…) ', raw).strip().lstrip('“"‘').strip()
        if line in ('(…)', '(…) ” (NR)', '(…)” (NR)') or re.fullmatch(r'\(…\)\s*[”"]?\s*(\(NR\))?', line): continue
        m = re.match(r'Art\.\s*(\d+(?:-[A-Z])?)', line)
        if m: art = m.group(1).replace('-', ''); par = inc = None; key = 'L' + art; lab = 'art. ' + m.group(1)
        elif re.match(r'Parágrafo único', line): par = 'pu'; inc = None; key = 'L%s-pu' % art; lab = 'art. %s, parágrafo único' % art
        elif (m := re.match(r'§\s*(\d+)', line)): par = 'p' + m.group(1); inc = None; key = 'L%s-%s' % (art, par); lab = 'art. %s, § %sº' % (art, m.group(1))
        elif (m := re.match(r'(' + ROM + r')\s*-', line)):
            inc = m.group(1); key = 'L%s%s-%s' % (art, '-' + par if par else '', inc); lab = 'art. %s%s, %s' % (art, ', ' + par.replace('pu', 'parágrafo único').replace('p', '§ ') + ('º' if par.startswith('p') and par != 'pu' else '') if par else '', inc)
        elif (m := re.match(r'([a-z])\)', line)): key = 'L%s-%s-%s' % (art, inc, m.group(1)); lab = 'art. %s, %s, %s)' % (art, inc, m.group(1))
        else: key = 'L%s-t' % art; lab = 'art. ' + str(art)
        lab = re.sub(r'(\d+)([A-Z])\b', r'\1-\2', lab); lab = re.sub(r'^art\. ([1-9])(?=$|,)', r'art. \1º', lab)
        line = re.sub(r'[”"’]+\s*(\(NR\))?\s*$', lambda m: (' ' + m.group(1)) if m.group(1) else '', line).strip()
        n = seen.get(key, 0); seen[key] = n + 1
        uid = 'a2-' + key + ('_%d' % (n + 1) if n else '')
        out.append(dict(t='txt', id=uid, lb='', ref='Art. 2º · LGPD, ' + lab, x=line))
Q = [
 ('a1', 'A Lei nº 13.853/2019 alterou a ementa da Lei nº 13.709/2018, que passou a ser denominada Lei Geral de Proteção de Dados Pessoais (LGPD).', 'C', 'Certo. É o art. 1º da Lei nº 13.853/2019.'),
 ('a2-L55B', 'Na redação dada pela Lei nº 13.853/2019, a LGPD assegurou à ANPD autonomia técnica e decisória.', 'C', 'Certo. Art. 55-B, incluído pela Lei nº 13.853/2019 (depois revogado pela Lei nº 14.460/2022, que tratou da autonomia no art. 55-A).'),
 ('a2-L55D', 'Pela Lei nº 13.853/2019, o Conselho Diretor da ANPD é composto de 5 diretores, incluído o Diretor-Presidente, com mandato de 4 anos.', 'C', 'Certo. Art. 55-D, caput e § 3º, da LGPD.'),
 ('a2-L55D-p1', 'Os membros do Conselho Diretor da ANPD são nomeados pelo Presidente da República independentemente de aprovação do Senado Federal.', 'E', 'Errado. A nomeação ocorre após aprovação pelo Senado Federal (art. 55-D, § 1º, da LGPD).'),
 ('a2-L55E', 'Os membros do Conselho Diretor da ANPD podem perder o cargo por renúncia, condenação judicial transitada em julgado ou pena de demissão decorrente de processo administrativo disciplinar.', 'C', 'Certo. Art. 55-E da LGPD: são as únicas hipóteses.'),
 ('a2-L55K', 'A aplicação das sanções previstas na LGPD compete exclusivamente à ANPD.', 'C', 'Certo. Art. 55-K da LGPD.'),
 ('a2-L55J-XX', 'Compete à ANPD deliberar, na esfera administrativa, em caráter terminativo, sobre a interpretação da LGPD, suas competências e os casos omissos.', 'C', 'Certo. Art. 55-J, XX, da LGPD.'),
 ('a2-L58A', 'O Conselho Nacional de Proteção de Dados Pessoais e da Privacidade é composto de 23 representantes, titulares e suplentes.', 'C', 'Certo. Art. 58-A da LGPD, na redação da Lei nº 13.853/2019.'),
 ('a2-L58A-p4', 'A participação no Conselho Nacional de Proteção de Dados Pessoais e da Privacidade é remunerada por jeton.', 'E', 'Errado. É prestação de serviço público relevante, não remunerada (art. 58-A, § 4º).'),
 ('a2-L11-p5', 'É vedado às operadoras de planos privados de assistência à saúde o tratamento de dados de saúde para a prática de seleção de riscos na contratação de qualquer modalidade.', 'C', 'Certo. Art. 11, § 5º, da LGPD, incluído pela Lei nº 13.853/2019.'),
 ('a2-L52-p6-I', 'As sanções de suspensão do banco de dados, suspensão da atividade de tratamento e proibição das atividades só podem ser aplicadas depois de imposta ao menos uma das sanções dos incisos II a VI do art. 52 no mesmo caso concreto.', 'C', 'Certo. Art. 52, § 6º, I, da LGPD (parte vetada e depois promulgada).'),
 ('a3', 'A Lei nº 13.853/2019 revogou os §§ 1º e 2º do art. 7º da LGPD.', 'C', 'Certo. Art. 3º.'),
]
F = [
 ('a2-L55D', 'Conselho Diretor da ANPD (Lei nº 13.853/2019)', '5 diretores (incluído o Diretor-Presidente), nomeados pelo Presidente da República após aprovação do Senado; mandato de 4 anos; primeiros mandatos de 2, 3, 4, 5 e 6 anos.'),
 ('a2-L55E', 'Hipóteses de perda do cargo de membro do Conselho Diretor', 'Renúncia, condenação judicial transitada em julgado ou pena de demissão em processo administrativo disciplinar (art. 55-E).'),
 ('a2-L58A', 'Composição do CNPD', '23 representantes: 5 Executivo federal; 1 Senado; 1 Câmara; 1 CNJ; 1 CNMP; 1 CGI.br; 3 sociedade civil; 3 ICTs; 3 confederações sindicais; 2 setor empresarial; 2 setor laboral.'),
 ('a2-L55L', 'Receitas da ANPD (art. 55-L)', 'Dotações orçamentárias e créditos; doações e legados; venda ou aluguel de bens; aplicações financeiras; acordos e convênios; venda de publicações, material técnico, dados e informações.'),
]
ids = {u['id'] for u in out}
bad = [x[0] for x in Q + F if x[0] not in ids]; assert not bad, bad
law = dict(id='l13853', sigla='Lei 13.853', nome='Lei nº 13.853/2019', titulo='Alterações na LGPD e criação da ANPD',
  ementa='Altera a Lei nº 13.709/2018 para dispor sobre a proteção de dados pessoais e para criar a Autoridade Nacional de Proteção de Dados; e dá outras providências. Conversão da Medida Provisória nº 869/2018.',
  vigente='Texto da lei de alteração, com as partes vetadas e depois promulgadas, conforme o Planalto em 18/12/2026. A redação atual de cada artigo da LGPD está na própria LGPD',
  units=out, rems=[], jur=[],
  q=[dict(id='q%d' % i, u=a, s=s, g=g, j=j) for i, (a, s, g, j) in enumerate(Q, 1)],
  f=[dict(id='f%d' % i, u=a, fr=fr, bk=bk) for i, (a, fr, bk) in enumerate(F, 1)])
json.dump(law, open(outdir + '/l13853.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(out), 'units')
