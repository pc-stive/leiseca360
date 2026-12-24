# Fonte única das orientações de questões: alimenta "Agora, às questões" da teoria (build_teoria.py)
# e o anexo para imprimir (build_anexo.py). Conferido no TEC em 22/12/2026: tec_cadernos.tsv (totais) e tec_indice.tsv (assuntos).
# Cada tópico: (título curto, [(caderno, [(início do assunto no Índice, quantidade, nota)])], cuidado).
# Assunto '' = caderno sem separação por assunto; quantidade 0 = só refazer; 'T' = todas as do assunto (ou do caderno).
import csv, re, os
D = os.path.dirname(os.path.abspath(__file__))
CAD, IND = {}, {}
for r in csv.reader(open(D + '/tec_cadernos.tsv', encoding='utf-8'), delimiter='\t'):
    if r[3] != '(mesmo)':
        k, d = r[3].split(' - ', 1); CAD[k] = (d, r[2], int(r[4]))
for c, a, n in csv.reader(open(D + '/tec_indice.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE): IND.setdefault(c, {})[a] = int(n)

Q = {
'LP': {
 '1': ('Interpretação de textos', [('LP 1', [('Interpretação', 10, 'por dia de Português')])], 'Comece depois do tópico 5. Faça 10 em <b>cada dia de Português</b>: rendem mais do que 60 de uma vez.'),
 '2': ('Tipos e gêneros textuais', [('LP 2', [('Tipologia', 20)])], 'Cai pouco: faça as 20 e siga.'),
 '3': ('Ortografia oficial', [('LP 3', [('Acentuação', 10), ('Fatos da Língua', 5), ('Ortografia - Casos', 5)])], 'A banca costuma perguntar se duas palavras são acentuadas pela <b>mesma regra</b>.'),
 '4': ('Coesão textual; tempos e modos verbais', [('LP 4', [('Coerência', 40)]), ('LP 5', [('Conjugação', 10, 'item 4.2')])], 'Está entre os que mais caem: refaça as de <b>conectores</b>.'),
 '5': ('Morfossintaxe do período', [('LP 5', [('Pontuação', 10, 'dia 1'), ('Conjunção', 10, 'dia 1'), ('Orações Coordenadas', 5, 'dia 2'), ('Orações Subordinadas Adverbiais', 5, 'dia 2'), ('Concordância', 10, 'dia 2'), ('Regência Nominal', 5, 'dia 3'), ('Crase', 10, 'dia 3')]), ('LP 5.8', [('Colocação', 5, 'dia 3')])], '<b>Comece o Português por aqui</b>, pela pontuação. É o maior bloco: divida em <b>três dias</b> de 20 questões.'),
 '6': ('Reescrita de frases', [('LP 6', [('Reescrita', 40), ('Significação', 10)])], 'Em cada erro, anote se falhou a <b>gramática</b> ou o <b>sentido</b>.'),
 '7': ('Correspondência oficial', [('LP 7', [('Definição', 10), ('Partes', 5), ('Fechos', 5), ('Vocativos', 5), ('Exposição', 5)])], 'Questões <b>anteriores a 2019</b> usam o Manual antigo, com aviso e memorando: pule.'),
},
'ETICA': {
 '1': ('Decreto nº 1.171/1994', [('ÉTICA 1', [('Decreto', 30)])], 'A banca costuma trocar uma palavra do decreto: olho em “jamais”, “habitualmente” e “censura”.'),
 '2': ('Lei nº 8.112: deveres', [('ÉTICA 2', [('Do Regime', 40)])], 'Decore os incisos do art. 117 <b>por pena</b>: rende ponto rápido.'),
 '3': ('Conflito de interesses; impedimento e suspeição', [('ÉTICA 3', [('Lei', 'T')]), ('ADM 8', [('Dos Impedimentos', 10, 'item 3.2')])], 'Trocas favoritas: <b>impedimento × suspeição</b> e <b>CEP × CGU</b>.'),
},
'REG': {
 '1': ('O papel regulador do Estado', [('REG 1', [('Externalidades', 10), ('Bens Públicos', 10), ('Informações Assimétricas', 10)]), ('REG 3-9', [('Teoria', 6, 'captura: nº 1, 5, 61, 78, 85 e 94')])], '<b>Pule</b> gráficos e cálculo de equilíbrio: o edital pede conceitos básicos.'),
 '2': ('Lei nº 13.848/2019', [('REG 2', [('Lei', 'T')])], 'Depois, releia os arts. 6º a 10 e 17 a 23 e marque o que errou.'),
 '3': ('Governança regulatória', [('REG 3-9', [('Teoria', 13, 'nº 12, 13, 34, 60, 62, 63, 64, 145, 146 e 170 a 173')])], 'Governança e boas práticas regulatórias. Da 145 em diante, as questões são de antes de 2015.'),
 '4': ('Intervenções e estratégias', [('REG 3-9', [('Teoria', 15, 'nº 36 a 39, 57, 58, 208, 215 e 226 a 232')])], 'Instrumentos regulatórios e desregulação. Preço-teto e tarifa: só o conceito, sem cálculo.'),
 '5': ('Agenda e participação social', [('REG 2', [('Lei', 0, 'refaça as que errou')])], 'Nos cadernos quase não há questões só deste tema. Consulta, audiência e agenda estão na Lei nº 13.848. Pegadinha: prazo em dias <b>úteis × corridos</b>.'),
 '6': ('Ferramentas de planejamento', [('REG 3-9', [('Teoria', 4, 'AIR: nº 7, 15, 22 e 67'), ('Decreto', 3, 'AIR: nº 333 a 335')])], 'Separe “<b>não se aplica</b>” de “<b>dispensa</b>”: a troca entre as duas é constante.'),
 '7': ('Monitoramento da Agenda', [], 'Sem questões próprias nos cadernos. Refaça os itens da teoria e siga para o tópico 8.'),
 '8': ('Avaliação de resultado', [('REG 3-9', [('Decreto', 5, 'ARR: nº 336 a 340'), ('Teoria', 1, 'ARR: nº 23')])], 'São poucas: revise os critérios de escolha e refaça o exemplo de diferença em diferenças sem olhar.'),
 '9': ('Regulação responsiva', [('REG 3-9', [('Teoria', 1, 'nº 2; refaça a nº 60')])], 'Combina com a ANPD: treine explicar a pirâmide em cinco linhas (<b>discursiva</b>).'),
 '10': ('Agências: conceito e controle', [('REG 10-11', [('Agências', 25)])], 'Conceito, regime especial, mandato e controle.'),
 '11': ('Entidades reguladoras federais', [('REG 10-11', [('Agências', 25, 'as que ainda não fez')])], 'Poder normativo, estrutura e dirigentes. Junte com <b>Administrativo 11</b> (Lei nº 9.986/2000).'),
 '12': ('Transformação digital e regulação', [], 'Sem caderno. Apoio: PP 2 e GP 6 (governo digital) e PD 2.5 (art. 20 da LGPD). Tema forte de <b>discursiva</b>: um benefício, um risco e uma salvaguarda.'),
 '13': ('LINDB, arts. 20 a 30', [('REG 13', [('Segurança', 'T')])], 'Faça em dois dias. Marque os verbos “<b>poderá</b>” e “<b>deverá</b>”.'),
 '14': ('Lei nº 13.874/2019', [('REG 14', [('Lei', 'T')])], 'Complete com a leitura da lei, arts. 1º a 5º.'),
},
'ADM': {
 '1': ('Conceito e fontes', [('ADM 1 e 5', [('Regime', 20)])], 'Conceito, sentidos, fontes e regime. Os princípios ficam para o tópico 5.'),
 '2': ('Ato administrativo', [('ADM 2', [('Elementos', 8), ('Atributos', 7), ('Desfazimento', 10), ('Convalidação', 5), ('Atos Administrativos', 10)])], 'É dos assuntos mais cobrados da matéria. A decadência (2.3) aparece no caderno ADM 8.'),
 '3': ('Agentes públicos', [('ADM 3', [('Formas de Provimento', 10), ('Vacância', 5), ('Acumulação', 5), ('Estabilidade', 5), ('Do Regime', 10), ('Do Processo', 5)])], 'Escreva os “RE” do provimento de memória antes de começar.'),
 '4': ('Poderes da administração', [('ADM 4', [('Poder de Polícia', 10), ('Poder Hierárquico', 5), ('Poder Disciplinar', 5), ('Poder Regulamentar', 5), ('Abuso', 5)])], 'Antes de responder, pergunte: existe <b>vínculo especial</b> com a Administração?'),
 '5': ('Regime jurídico e princípios', [('ADM 1 e 5', [('Princípios Expressos', 20), ('Princípios Implícitos', 10)])], 'Em blocos de 10. Erro típico: <b>expresso × implícito</b>.'),
 '6': ('Organização administrativa', [('ADM 6', [('Desconcentração', 10), ('Administração Indireta', 25)])], 'Refaça de cabeça a tabela que compara as entidades. Pule o terceiro setor: não está no edital.'),
 '7': ('Controle e improbidade', [('ADM 7', [('Controle da Administração', 5), ('Controle Administrativo', 5), ('Parlamentar Indireto', 5), ('Controle Jurisdicional', 5), ('Das Disposições Gerais', 5), ('Dos Atos', 10), ('Das Penas', 5)])], 'Pule a Lei Anticorrupção. Improbidade: gabarito <b>anterior a out/2021</b> pode estar superado; antes de <b>jul/2026</b>, falta a decisão do STF.'),
 '8': ('Processo administrativo', [('ADM 8', [('Disposições Gerais', 10), ('Trâmite', 10), ('Da Anulação', 10), ('Do Recurso', 10)])], 'Em dois dias. Copie a tabela de prazos de memória antes do segundo bloco.'),
 '9': ('Competência administrativa', [('ADM 9', [('Da Competência', 15)])], 'Delegação e avocação. Assunto curto: junte com o tópico 8.'),
 '10': ('Lei de Acesso à Informação', [('ADM 10', [('Do Procedimento', 15, 'pedido, prazos e recursos'), ('Das Restrições', 15, 'classificação e informação pessoal')]), ('ADM 10.2', [('Decreto nº 7.724', 5), ('Decreto nº 7.845', 5)])], 'Conversa com <b>Proteção de Dados</b>, então vale por dois.'),
 '11': ('Lei nº 9.986/2000', [('ADM 11', [('Lei', 'T')])], 'No mesmo dia da leitura. Compare com o mandato do <b>ouvidor</b>, que é de 3 anos.'),
},
'PD': {
 '1.1': ('Privacidade e proteção de dados', [('PD 1', [('Dos Direitos', 'T'), ('Proteção de Registros', 'T')])], 'Só estas 18, do Marco Civil. As outras 183 do caderno são as mesmas dos tópicos 2.1 e 2.3.'),
 '1.2': ('Proteção de dados como direito fundamental', [], 'Sem questões próprias no caderno. Decore o trio da Constituição: <b>5º, LXXIX; 21, XXVI; 22, XXX</b>.'),
 '2.1': ('LGPD: conceitos e aplicação', [('PD 2.1-2.3', [('Disposições', 40)])], 'A cada erro, volte ao inciso do <b>art. 4º</b>. O assunto mistura conceitos, aplicação e princípios.'),
 '2.2': ('Dados sensíveis e anonimizados', [('PD 2.1-2.3', [('Do Tratamento', 20)])], 'CPF, renda e conta bancária <b>não</b> são dados sensíveis.'),
 '2.3': ('Princípios', [('PD 2.1-2.3', [('Disposições', 20, 'as que ainda não fez')])], 'Diga a palavra-chave de cada princípio antes de responder.'),
 '2.4': ('Hipóteses legais', [('PD 2.4', [('Dos Requisitos', 43), ('Do Término', 'T')])], 'É dos mais cobrados: monte de memória a tabela das bases.'),
 '2.5': ('Direitos dos titulares', [('PD 2.5', [('Dos Direitos', 'T')])], 'Atenção ao par <b>imediato × 15 dias</b> e à palavra <b>unicamente</b>.'),
 '2.6': ('Agentes de tratamento', [('PD 2.6', [('Do Controlador', 'T'), ('Da Responsabilidade e do', 'T')])], 'Marque <b>quem decide</b> no enunciado: é o controlador. As de encarregado ficam para o 2.7.'),
 '2.7': ('Encarregado', [('PD 2.7-2.8', [('Do Encarregado', 'T')])], 'Leia antes também a teoria 2.8: as 10 questões servem aos dois tópicos.'),
 '2.8': ('Resolução nº 18/2024', [('PD 2.7-2.8', [('Do Encarregado', 0, 'refaça as que errou')])], 'Questão <b>anterior a jul/2024</b>: confira se a resolução mudou a resposta.'),
 '2.9': ('Segurança e incidentes', [('PD 2.9', [('', 'T')])], 'Antes de <b>abr/2024</b>, o prazo de comunicação era só orientação da ANPD.'),
 '2.10': ('Transferência internacional', [('PD 2.10', [('', 'T')])], 'O edital pede <b>noções</b>: domine o art. 33 e siga.'),
 '2.11': ('Fiscalização e sanções', [('PD 2.11', [('', 'T')])], 'Compare com as sanções do ECA Digital na teoria 5.2.'),
 '2.12': ('Setor público', [('PD 2.12', [('', 'T')])], 'Desconfie de questões sobre o Decreto nº 10.046: ele foi <b>revogado em dez/2026</b>.'),
 '4.1': ('Competências da ANPD; proteção de mulheres; plataformas', [('PD 4', [('Da Atuação', 'T'), ('Disposições', 'T')])], 'O caderno só traz o Marco Civil. Sobre os decretos de 2026, leia os dois textos no app e refaça os itens da teoria.'),
 '4.2': ('Responsabilidade dos provedores e STF', [('PD 4', [('Responsabilidade', 'T')])], '<b>Olhe o ano:</b> antes de <b>jun/2025</b>, a ordem judicial do art. 19 aparece como regra geral, o que o STF mudou.'),
 '4.3': ('Transparência, denúncia e riscos sistêmicos', [('PD 4', [('Da Neutralidade', 'T'), ('Tópicos Mesclados', 'T')])], 'Não há questões próprias do tema: estas fecham o caderno. As outras 18 você já fez no 1.1.'),
 '5.1': ('ANPD: competências', [('PD 5', [('', 'T')])], 'Até 2025, a ANPD era “Autoridade”: use as antigas só para as <b>competências</b>.'),
 '5.2': ('ANPD: atuação regulatória', [('PD 5', [('', 0, 'refaça as que errou')])], 'É o mesmo caderno do 5.1. Confira o <b>ano</b>: a estrutura da ANPD mudou.'),
 '5.3': ('Regimento interno', [], 'Norma de dez/2026, <b>ainda sem questões</b>. Refaça os itens da teoria e leia os arts. 3º, 7º, 24, 25, 33 e 75.'),
},
'GR': {
 '1': ('Fundamentos da gestão de riscos', [('GR 1, 2 e 4', [('Gestão de Riscos - ABNT', 'T'), ('Modelos', 40, 'nº 1 a 40')])], 'Pule HAZOP, FMEA, APR, árvore de falhas e ISO 31010: o edital não cita.'),
 '2': ('Riscos e direitos fundamentais', [('GR 1, 2 e 4', [('Modelos', 0, 'refaça as nº 10 e 29, de apetite e tolerância')])], 'O caderno trata pouco deste tópico. Complete com os cadernos PD 2.9 e PD 2.1-2.3.'),
 '3': ('Controles e monitoramento', [('GR 3', [('Normas', 30)]), ('GP 4', [('Indicadores', 20)])], 'Pule os decretos e instruções do controle interno federal e estadual.'),
 '4': ('Tratamento e remediação', [('GR 1, 2 e 4', [('Modelos', 20, 'nº 41 a 60; refaça as nº 27, 29, 34 e 39')])], 'Atenção à <b>resposta a risco</b>. Para medidas da ANPD, complete com PD 2.11.'),
},
'MP': {
 '1': ('Metodologia científica', [('MP 1 e 3', [('Fundamentos', 30)])], 'Ache primeiro a variável <b>independente</b> e a <b>dependente</b>. Pule o que for só de Serviço Social.'),
 '2': ('Pesquisa jurídica', [], 'Sem caderno. Monte de memória a matriz LGPD × RGPD e treine com a LINDB (caderno REG 13).'),
 '3': ('Pesquisa empírica', [('MP 1 e 3', [('Metodologia Qualitativa', 30)])], 'Revise duas vezes: estratificada × conglomerados × cotas é a troca favorita.'),
 '4': ('Análise de dados', [('MP 4', [('Coeficiente', 10), ('Conceitos Iniciais', 10)])], 'Só <b>conceito</b>: pule contas longas. Explique em voz alta r, b, R² e p-valor.'),
 '5': ('Avaliação de políticas públicas', [('MP 5 e PP 7', [('Avaliação', 20)]), ('GP 4', [('Indicadores', 10, 'as que ainda não fez')])], 'Classifique cada indicador antes de ver as alternativas.'),
 '6': ('Prospecção e cenários', [('GP 1', [('Planejamento baseado', 15)])], 'Estude junto com Gestão Pública 1.'),
 '7': ('Comunicação e visualização', [], 'Sem caderno. Critique três gráficos de notícias: tipo certo? eixo no zero? taxa ou total?'),
},
'PP': {
 '1': ('Conceitos, ciclo e atores', [('PP 1', [('Conceito de', 10), ('Formação', 10), ('Implementação', 10)])], 'A banca cobra o <b>nome do autor</b> ligado à ideia: anote os que se repetem.'),
 '2': ('Governo digital (Lei nº 14.129)', [('PP 2 e GP 6', [('Lei', 'T'), ('Governo Eletrônico', 19)])], '“<b>Poderá</b>” (laboratórios, base nacional) × “<b>deverá</b>” (gestão de riscos).'),
 '3': ('Governança da internet', [], 'Sem caderno. Refaça os itens e escreva em cinco linhas: <b>multissetorial × multilateral</b> (<b>discursiva</b>).'),
 '4': ('Políticas de dados, infância e IA', [], 'Sem caderno. Apoio: os cadernos de LGPD e de ECA Digital. Treine a <b>discursiva</b> “Como coordenar as políticas de dados, infância e IA?”.'),
 '5': ('Cidadania e inclusão digital', [], 'Sem caderno. Forte para <b>discursiva</b>: guarde um dado, uma lei e uma proposta.'),
 '6': ('Regulação de plataformas (UE, Reino Unido e Austrália)', [], 'Sem caderno. O edital pede <b>noções</b>: domine a tabela dos três regulamentos e a dupla Reino Unido e Austrália.'),
 '7': ('Monitoramento e avaliação', [('MP 5 e PP 7', [('Avaliação', 19, 'as que ainda não fez'), ('Monitoramento', 'T')])], 'Junte com Metodologia 5, que aprofunda a avaliação de impacto.'),
},
'GP': {
 '1': ('Planejamento, governança e gestão', [('GP 1', [('Planejamento Estratégico', 20, 'SWOT e conceitos'), ('Balanced', 15), ('Planejamento baseado', 10)]), ('GP 4', [('Indicadores', 15, 'as que ainda não fez')])], 'São muitas questões: não tente esgotar. OKR aparece pouco.'),
 '2': ('Gestão de projetos', [('GP 2', [('Noções', 10), ('Ciclo', 10), ('EAP', 5), ('Diagrama', 5)])], 'Projeto × processo, grupos de processos, EAP e caminho crítico. Entradas e saídas do PMBOK 6, por último.'),
 '3': ('Gestão de qualidade', [('GP 3', [('Conceitos Gerais', 10), ('Ciclo PDCA', 5), ('BPM, BPMN', 5), ('BPMN (', 5), ('Diagrama de Causa', 5), ('Diagrama de Pareto', 5), ('Excelência', 5)])], 'Mineração de processos e RPA quase não têm questões: leia com calma na teoria.'),
 '4': ('Eficácia, efetividade e compras', [('GP 4', [('Eficiência', 10)]), ('GP 4.1 a 4.4', [('Modalidades', 5), ('Contratação', 5), ('Execução', 5), ('Accountability', 5)])], 'Eficiência, eficácia e efetividade caem quase sempre <b>com exemplo</b>.'),
 '5': ('Inovação na gestão pública', [('GP 5', [('Conceitos', 20)])], 'Separe as que confundem invenção, inovação e digitalização. Bom tema de <b>discursiva</b>.'),
 '6': ('Mentalidade digital', [('PP 2 e GP 6', [('Governo Eletrônico', 59, 'as que ainda não fez')])], 'Linguagem simples, IA e o decreto de dados quase não têm questões: use a teoria e a <b>discursiva</b>.'),
},
'CA': {
 '1': ('Princípios e poderes', [('ADM 1 e 5', [('Princípios Expressos', 10, 'as que ainda não fez'), ('Princípios Implícitos', 10, 'as que ainda não fez')]), ('ADM 4', [('Poder de Polícia', 10, 'as que ainda não fez'), ('Abuso', 10, 'as que ainda não fez')])], 'São os mesmos cadernos de Direito Administrativo: continue de onde parou. Refaça as erradas no fim da semana.'),
 '2': ('Organização administrativa', [('ADM 6', [('Administração Direta', 15), ('Desconcentração', 15, 'as que ainda não fez')])], 'Se errar a pergunta “<b>surgiu outra pessoa?</b>”, volte à primeira tabela.'),
 '3': ('Autarquias especiais', [('REG 2', [('Lei', 0, 'refaça as que errou')])], 'É o mesmo caderno de Regulação 2. A Lei nº 15.352/2026 é para ler no app.'),
 '4': ('Organização do Estado', [('CA 4', [('União', 25), ('Da Organização', 15)])], 'Memorize pelos <b>verbos</b>: ação é art. 21 ou 23; “legislar” é art. 22 ou 24.'),
 '5': ('Administração pública na CF', [('CA 5', [('Disposições', 30), ('Dos Servidores', 20)])], 'Confira o <b>ano</b> nas questões sobre acumulação e regime único.'),
},
}
# ECA Digital: um caderno só para 3.1 a 3.12
ECA = [('PD 3', [('Lei', 'T'), ('Do Tratamento', 'T')])]
ECA_DICA = {
 '3.1': ('Doutrina da proteção integral', 'Tema novo: leia toda a sequência 3.1 a 3.12 antes de começar as questões.'),
 '3.2': ('Princípio do melhor interesse', 'Faça as questões só depois de terminar a sequência.'),
 '3.3': ('Direitos no ambiente digital', 'Faça as questões só depois de terminar a sequência.'),
 '3.4': ('Dados pessoais de crianças e adolescentes', 'Aqui valem as 103 do art. 14 da LGPD, cobrado antes mesmo do ECA Digital.'),
 '3.5': ('Âmbito de aplicação e conceitos', 'Os conceitos do art. 2º são candidatos fortes a “troca de definição”.'),
 '3.6': ('Deveres de prevenção', 'Decore os quatro mecanismos do uso compulsivo.'),
 '3.7': ('Aferição de idade', 'É o tópico mais detalhado do Decreto: grife a tabela “<b>impróprio × proibido</b>”.'),
 '3.8': ('Supervisão parental', 'Separe o dever do <b>fornecedor</b> (17) do poder dos <b>pais</b> (18).'),
 '3.9': ('Jogos, publicidade e redes sociais', 'Pegadinha típica: transformar uma <b>condição</b> em <b>proibição total</b>.'),
 '3.10': ('Violações graves e remoção', 'Compare com a regra geral do Marco Civil na teoria 4.2.'),
 '3.11': ('Transparência', 'Guarde: <b>1 milhão, semestral, português</b>.'),
 '3.12': ('Governança e sanções', 'A tabela ECA Digital × LGPD é a que mais rende: refaça de memória.'),
}
for n, (t, d) in ECA_DICA.items(): Q['PD'][n] = (t, ECA, d)

def nome(c, ini):
    """Nome e total do assunto no Índice do TEC, a partir do começo do nome."""
    if not ini: return '', CAD[c][2]
    a = [x for x in IND[c] if x.startswith(ini)]
    assert len(a) == 1, (c, ini, a)
    return a[0], IND[c][a[0]]
def curto(a):
    a = re.sub(r'( da)? (Lei nº [\d./]+|CF/1988|LINDB)( - LGPD)?(?=\)|$)', lambda m: '' if m[1] else m[0], a)
    a = re.sub(r' \((Anáfora|Porque|Ponto|Distributivas|Inclui|Plan-Do|Gespública|Regressão|Poderes da|Atos Admin|Anulação|Direito Admin).*', '', a)
    a = re.sub(r'(Análise de Impacto Regulatório) \(.*', r'\1', a)
    return a if a.count('(') <= a.count(')') else a + ')'

soma = {}
for d, ts in Q.items():
    for n, (t, cs, dica) in ts.items():
        if cs is ECA and n != '3.1': continue
        for c, its in cs:
            for it in its:
                a, tot = nome(c, it[0]); q = tot if it[1] == 'T' else it[1]
                soma[c, a] = soma.get((c, a), 0) + q
                assert soma[c, a] <= tot, ('pede mais do que há', d, n, c, a, soma[c, a], tot)

def linha(c, it):
    a, tot = nome(c, it[0]); nota = it[2] if len(it) > 2 else ''
    if it[1] == 0: return f'<b>{nota[0].upper() + nota[1:]}</b>'
    q = f'{"todas as " if it[1] == "T" else ""}{tot if it[1] == "T" else it[1]}'
    return f'<b>{q}</b>' + (f' de “{curto(a)}”' if a else ' do caderno') + (f' ({nota})' if nota else '')
# Questões FGV acrescentadas por código em 24/12/2026: ficam no fim do caderno, fora da contagem por assunto e do anexo impresso.
FGV = {('GR', n): ('GR 1, 2 e 4', 21, 'nº 232 a 252') for n in ('1', '4')}
def html(d, n):
    t, cs, dica = Q[d][n]; h = ''
    if cs is ECA: h = '<b>Depois de ler 3.1 a 3.12</b>, em blocos de 20:'
    for c, its in cs:
        x, i, tot = CAD[c]; fgv = FGV.get((d, n)); fgv = fgv if fgv and fgv[0] == c else None
        tot += fgv[1] if fgv else 0
        h += f'</p><p>Caderno <a href="https://www.tecconcursos.com.br/questoes/cadernos/{i}" target="_blank" rel="noopener"><b>{c}</b></a> ({f"{tot:,}".replace(",", ".")} questões):</p><ul>' + ''.join(f'<li>{linha(c, it)[0:3] + linha(c, it)[3:4].upper() + linha(c, it)[4:]}</li>' for it in its) + (f'<li><b>Extra, FGV 2024 a 2026:</b> {fgv[2]}, no fim do caderno. São de múltipla escolha e misturam COSO e ISO 31000: divida entre os tópicos 1 e 4.</li>' if fgv else '') + '</ul><p>'
    if cs: h += '<span class="small">No TEC: aba <b>Índice</b>, depois <b>Expandir</b>, e toque no assunto. Para ir a uma questão pelo número: tecla <b>P</b> ou botão “Ir para…”.</span></p><p>'
    return re.sub(r'^</p><p>', '', h + dica)
