import json, re, sys
def load(f):
    us = json.load(open(f, encoding='utf-8'))
    for u in us:
        if 'cit' in u: u['cit'] = [re.sub(r'\s*\.{5,}\s*', ' (…) ', c).strip() for c in u['cit']]
    return us
LAWS = [
 dict(id='l15352', sigla='Lei 15.352', nome='Lei nº 15.352/2026', titulo='ANPD como agência reguladora e carreira de Regulação e Fiscalização de Proteção de Dados',
  ementa='Transforma cargos; altera a LGPD para dispor sobre a Agência Nacional de Proteção de Dados (ANPD) e a Lei nº 10.871/2004 para criar a Carreira de Regulação e Fiscalização de Proteção de Dados; fixa o início da vigência do ECA Digital; e dá outras providências.',
  src='03.json',
  Q=[('a1','Com a Lei nº 15.352/2026, a ANPD passou a ser a Agência Nacional de Proteção de Dados, autarquia de natureza especial vinculada ao Ministério da Justiça e Segurança Pública.','C','Certo. É a nova redação do art. 55-A da LGPD, dada pelo art. 1º da lei.'),
     ('a1','Após a Lei nº 15.352/2026, a ANPD continua vinculada à Presidência da República.','E','Errado. O art. 55-A da LGPD passou a vincular a ANPD ao Ministério da Justiça e Segurança Pública.'),
     ('a1','A Lei nº 15.352/2026 incluiu a Procuradoria e a Auditoria na estrutura da ANPD.','C','Certo. Incisos V-A (Procuradoria) e V-B (Auditoria) do art. 55-C da LGPD.'),
     ('a2','A carreira de Regulação e Fiscalização de Proteção de Dados é composta de cargos de nível médio de Técnico em Regulação de Proteção de Dados.','E','Errado. A carreira é composta de cargos de nível superior de Especialista em Regulação de Proteção de Dados (art. 1º, XXI, da Lei nº 10.871/2004).'),
     ('a2','Para o cargo de Especialista em Regulação de Proteção de Dados, o curso de formação específica integra obrigatoriamente o concurso e tem caráter apenas classificatório.','E','Errado. O curso de formação tem efeito eliminatório e classificatório (art. 14, § 6º, da Lei nº 10.871/2004).'),
     ('a2','No exercício de atribuições decorrentes do poder de polícia, o Especialista em Regulação de Proteção de Dados pode promover a interdição de estabelecimentos e a apreensão de bens.','C','Certo. É a prerrogativa do parágrafo único do art. 3º da Lei nº 10.871/2004, que passou a abranger o inciso XXI.'),
     ('a8','A Lei nº 15.352/2026 incluiu a ANPD no rol de agências reguladoras da Lei nº 13.848/2019.','C','Certo. O art. 8º acrescentou o inciso XII ao art. 2º da Lei Geral das Agências.'),
     ('a9','Foram transformados 797 cargos efetivos vagos em 200 cargos de Especialista em Regulação de Proteção de Dados e 18 cargos em comissão e funções de confiança.','C','Certo. É o texto do art. 9º, incisos I e II.'),
     ('a9-pu','A transformação de cargos prevista na lei pode produzir efeitos retroativos, desde que haja compensação financeira.','E','Errado. A transformação é feita sem aumento de despesa e é vedada a produção de efeitos retroativos.'),
     ('a12','Os mandatos dos membros do Conselho Diretor da ANPD em curso quando a lei entrou em vigor foram extintos, exigindo novas nomeações imediatas.','E','Errado. Os mandatos em curso foram mantidos até o término original.'),
     ('a15-pu','A ANPD sucede a antiga Autoridade Nacional de Proteção de Dados nas lides em curso, afastada a legitimidade passiva da União.','C','Certo. Parágrafo único do art. 15.'),
     ('a16','A ANPD deve divulgar, em até 30 dias contados da publicação do ato que definir sua nova estrutura regimental, o planejamento de adequação de sua regulamentação à lei.','C','Certo. Art. 16, que remete ao ato do art. 14.'),
     ('a19','A Lei nº 15.352/2026 fixou o início da vigência do ECA Digital (Lei nº 15.211/2025) em 17 de março de 2026.','C','Certo. O art. 19 acrescentou o art. 41-A ao ECA Digital.')],
  F=[('a1','Natureza jurídica e vinculação da ANPD após a Lei nº 15.352/2026','Agência Nacional de Proteção de Dados: autarquia de natureza especial vinculada ao MJSP, com autonomia funcional, técnica, decisória, administrativa e financeira, patrimônio próprio, sede e foro no DF (art. 55-A da LGPD).'),
     ('a1','Unidades incluídas no art. 55-C da LGPD pela Lei nº 15.352/2026','V-A Procuradoria; V-B Auditoria; VI unidades administrativas e unidades especializadas.'),
     ('a2','Carreira criada pela Lei nº 15.352/2026','Regulação e Fiscalização de Proteção de Dados: cargos de nível superior de Especialista em Regulação de Proteção de Dados (Lei nº 10.871/2004, art. 1º, XXI).'),
     ('a9','Cargos de Especialista criados por transformação','200 cargos efetivos de Especialista em Regulação de Proteção de Dados, mais 18 cargos em comissão e funções de confiança, a partir de 797 cargos efetivos vagos, sem aumento de despesa.'),
     ('a15-pu','Quem responde pelas lides da antiga Autoridade?','A ANPD, como sucessora das obrigações, direitos, receitas e lides; afastada a legitimidade passiva da União.')]),
 dict(id='l14460', sigla='Lei 14.460', nome='Lei nº 14.460/2022', titulo='ANPD transformada em autarquia de natureza especial',
  ementa='Transforma a Autoridade Nacional de Proteção de Dados (ANPD) em autarquia de natureza especial e transforma cargos comissionados; altera as Leis nºs 13.709/2018 (LGPD) e 13.844/2019; e revoga dispositivos da Lei nº 13.853/2019.',
  src='04.json',
  Q=[('a1','A Lei nº 14.460/2022 transformou a ANPD em autarquia de natureza especial, mantidas sua estrutura organizacional e suas competências.','C','Certo. É o texto do art. 1º.'),
     ('a2','O cargo de Diretor-Presidente da ANPD (CCE-18) foi criado com aumento de despesa, por ser cargo novo na estrutura.','E','Errado. Foi criado sem aumento de despesa, pela transformação de 1 CCE-17 e 1 CCE-2 da ANPD.'),
     ('a3','A transformação dos cargos comissionados prevista na lei produziu efeitos a partir da sua publicação.','E','Errado. Só produziu efeito com a entrada em vigor do decreto que alterou a estrutura regimental da ANPD.'),
     ('a4','A estrutura regimental da ANPD como órgão da Presidência da República continuou vigente até a entrada em vigor da estrutura regimental da ANPD como autarquia.','C','Certo. Art. 4º.'),
     ('a5','O período de transição do apoio administrativo da Secretaria-Geral da Presidência à ANPD é definido por ato conjunto do Ministro-Chefe da Secretaria-Geral e do Diretor-Presidente da ANPD.','C','Certo. Art. 5º.'),
     ('a6','A lei prevê a alocação na ANPD de servidores ingressantes da carreira de Especialista em Políticas Públicas e Gestão Governamental.','C','Certo. Art. 6º.'),
     ('a7','Constituem o patrimônio da ANPD os bens e direitos transferidos pelos órgãos da Presidência da República e os que ela venha a adquirir ou incorporar.','C','Certo. Art. 55-M da LGPD, incluído pelo art. 7º.'),
     ('a7','Na redação dada pela Lei nº 14.460/2022, o art. 55-A da LGPD dotava a ANPD de autonomia técnica e decisória.','C','Certo. Depois, a Lei nº 15.352/2026 ampliou para autonomia funcional, técnica, decisória, administrativa e financeira.'),
     ('a9-I','A Lei nº 14.460/2022 revogou o art. 55-B da LGPD.','C','Certo. O art. 9º, I, revogou os §§ 1º a 3º do art. 55-A, o art. 55-B e o inciso V do caput do art. 55-C.')],
  F=[('a1','O que a Lei nº 14.460/2022 fez com a ANPD?','Transformou-a em autarquia de natureza especial, mantidas a estrutura organizacional e as competências.'),
     ('a2','Como foi criado o cargo de Diretor-Presidente (CCE-18)?','Sem aumento de despesa, transformando 1 CCE-17 e 1 CCE-2 da ANPD; com efeito só a partir do decreto da nova estrutura regimental (art. 3º).'),
     ('a7','Patrimônio da ANPD (art. 55-M da LGPD)','Bens e direitos transferidos pelos órgãos da Presidência da República e os que a ANPD venha a adquirir ou incorporar.'),
     ('a9-I','O que a Lei nº 14.460/2022 revogou na LGPD?','Os §§ 1º, 2º e 3º do art. 55-A, o art. 55-B e o inciso V do caput do art. 55-C.')]),
]
outdir = sys.argv[1]
cat = json.load(open(outdir + '/index.json', encoding='utf-8'))
cat = [c for c in cat if c['id'] == 'lgpd']
AP = {'lgpd': 'Lei Geral de Proteção de Dados', 'l15352': 'ANPD agência reguladora e carreira', 'l14460': 'ANPD autarquia especial'}
for c in cat: c['apelido'] = AP[c['id']]
for L in LAWS:
    units = load(L['src']); ids = {u['id'] for u in units}
    bad = [x[0] for x in L['Q'] + L['F'] if x[0] not in ids]; assert not bad, bad
    law = dict(id=L['id'], sigla=L['sigla'], nome=L['nome'], titulo=L['titulo'], ementa=L['ementa'],
               vigente='Texto vigente em 14/12/2026 (Planalto, compilada)', units=units, rems=[],
               q=[dict(id='q%d' % i, u=a, s=s, g=g, j=j) for i, (a, s, g, j) in enumerate(L['Q'], 1)],
               f=[dict(id='f%d' % i, u=a, fr=fr, bk=bk) for i, (a, fr, bk) in enumerate(L['F'], 1)], jur=[])
    json.dump(law, open('%s/%s.json' % (outdir, L['id']), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    cat.append(dict(id=L['id'], sigla=L['sigla'], nome=L['nome'], titulo=L['titulo'], file='laws/%s.json' % L['id'], apelido=AP[L['id']]))
json.dump(cat, open(outdir + '/index.json', 'w', encoding='utf-8'), ensure_ascii=False)
print([c['id'] for c in cat])
