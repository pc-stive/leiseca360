# Decisões do STF que mudam a leitura de leis em vigor. O Planalto só escreve "Vide ADI", sem dizer o resultado.
# Textos com palavras próprias, a partir de informativos e notícias; conferir o acórdão antes da prova.
# Os scripts de geração zeram "jur": rodar este depois deles, na raiz do repositório: python3 build/jurisprudencia.py
# A jurisprudência da LGPD fica em build/content.py.
import json
S = 'STF, ADIs 7.156 e 7.236 (Plenário, 1º/7/2026)'
M = 'STF, ADIs 7.042 e 7.043 (Plenário, ago./2022)'
N = 'STF, Temas 987 e 533 (Plenário, jun./2025, ajustados em 17/6/2026)'
J = {
 'l8429': [
  ('a1-p2', 'STF, Tema 1.199 (ARE 843.989, ago./2022)', 'Todos os tipos de improbidade exigem dolo. O fim da modalidade culposa não atinge condenações já transitadas em julgado, mas vale para os processos em curso. Os novos prazos de prescrição não retroagem.'),
  ('a1-p8', S, 'Interpretação conforme. A divergência só afasta a improbidade se houver apoio em jurisprudência do STF ou dos Tribunais Superiores ou, na falta dela, em decisão colegiada de segundo grau transitada em julgado. Não protege quem agiu com dolo, fraude ou erro grosseiro.'),
  ('a3-p1', S, 'Inconstitucional a expressão “e benefícios diretos”. Para o sócio, cotista, diretor ou colaborador responder, basta a participação dolosa.'),
  ('a11', S, 'Constitucional. A lista de condutas do art. 11 é taxativa, por opção válida do legislador.'),
  ('a12-III', S, 'Constitucional a retirada da suspensão dos direitos políticos no caso do art. 11 (ofensa a princípios sem enriquecimento ilícito nem dano ao erário).'),
  ('a12-p1', S, 'A regra se inverteu: a perda da função alcança também os outros vínculos do agente. O juiz só deixa de estendê-la em caráter excepcional, com fundamentação. Caíram as expressões “apenas”, “na hipótese do inciso I do caput deste artigo, e” e “em caráter excepcional”.'),
  ('a12-p4', S, 'A proibição de contratar não fica limitada, em regra, ao ente lesado. O STF derrubou o caráter excepcional da extensão aos demais entes.'),
  ('a12-p10', S, 'Inconstitucional. O tempo entre a decisão colegiada e o trânsito em julgado não é descontado. A suspensão dos direitos políticos corre por inteiro depois da condenação definitiva.'),
  ('a16-p3', S, 'O bloqueio de bens pode, em caráter excepcional e com decisão fundamentada, ser concedido sem prova do perigo de dano (tutela de evidência). Efeitos daqui para a frente.'),
  ('a16-p4', S, 'Caiu a proibição absoluta de presumir a urgência. A presunção é possível em situações excepcionais, com decisão fundamentada.'),
  ('a16-p10', S, 'O bloqueio pode alcançar também a multa civil e o enriquecimento ilícito identificado, e não só o ressarcimento do dano.'),
  ('a17', M, 'A ação pode ser proposta pelo Ministério Público e também pela pessoa jurídica lesada (legitimidade concorrente). O texto cita só o Ministério Público.'),
  ('a17-p10C', S, 'Inconstitucional. O juiz não fica preso ao enquadramento legal feito na petição inicial: o réu se defende dos fatos.'),
  ('a17-p10D', S, 'Inconstitucional a exigência de indicar apenas um tipo de improbidade para cada ato.'),
  ('a17-p10F-I', S, 'Inconstitucional. A sentença não é nula só por condenar em tipo diverso do indicado na petição inicial.'),
  ('a17-p19-II', S, 'Constitucional. Não se inverte o ônus da prova contra o réu, mas o juiz pode determinar provas, como a entrega de documentos.'),
  ('a17-p20', M, 'A defesa do agente pela assessoria jurídica não é obrigatória. Pode ser autorizada por lei própria do ente.'),
  ('a17b', M, 'O acordo de não persecução civil pode ser celebrado pelo Ministério Público e também pela pessoa jurídica lesada.'),
  ('a17b-p3', S, 'Inconstitucional. Não é obrigatório ouvir o Tribunal de Contas para apurar o valor do dano no acordo.'),
  ('a17c-p2', S, 'Inconstitucional a expressão “e dos benefícios diretos”. A solidariedade continua vedada nas sanções, mas é possível no ressarcimento ao erário.'),
  ('a17d', S, 'Interpretação conforme. A ação de improbidade tem caráter repressivo e não substitui a ação civil pública.'),
  ('a17d-pu', S, 'Inconstitucional a expressão “agentes públicos, inclusive políticos”, que levava a responsabilidade deles só para a ação civil pública.'),
  ('a21-p4', S, 'A absolvição criminal não barra mais automaticamente a ação. Só barra quando reconhece que o fato não existiu, que o réu não foi o autor ou que havia excludente de ilicitude.'),
  ('a23-p4', S, 'Constitucionais os marcos de interrupção da prescrição.'),
  ('a23-p5', S, 'Inconstitucional a expressão “pela metade do prazo previsto no caput deste artigo”. Depois da interrupção, o prazo recomeça por inteiro (8 anos), com teto total de 20 anos.'),
  ('a23c', S, 'Interpretação conforme. O desvio de recursos de partidos e fundações pode atrair, ao mesmo tempo, a Lei nº 9.096/1995 e a Lei de Improbidade.'),
 ],
 'l12965': [
  ('a19', N, 'Inconstitucional em parte: exigir sempre ordem judicial protege pouco os direitos fundamentais. Até nova lei, o provedor também pode responder se for notificado de crime ou ato ilícito e não remover o conteúdo (lógica do art. 21). Nos crimes contra a honra, a responsabilidade continua a depender de ordem judicial. Em anúncios pagos e redes artificiais, há presunção relativa de culpa. Para uma lista fechada de conteúdos graves, há dever de cuidado, e a culpa exige falha sistêmica. Não há responsabilidade objetiva.'),
  ('a21', N, 'A regra de responder após a notificação deixou de valer só para cenas íntimas: alcança, em geral, crimes e atos ilícitos de terceiros. A dúvida razoável sobre a ilicitude pode afastar a responsabilidade.'),
 ],
 'l8112': [
  ('a127-IV', 'STF, ADPF 418 (Plenário, abr./2020)', 'Constitucional a cassação de aposentadoria como pena disciplinar, mesmo com o caráter contributivo da previdência. Vale também para o art. 134.'),
  ('a137-pu', 'STF, ADI 2.975 (Plenário, dez./2020)', 'Inconstitucional. A proibição de voltar ao serviço público federal sem prazo definido é pena perpétua, vedada pela Constituição (art. 5º, XLVII, b). O STF comunicou o Congresso para, se quiser, fixar um prazo. O impedimento de 5 anos do caput continua valendo.'),
 ],
 'l14133': [
  ('a75-VIII', 'STF, ADI 6.890 (Plenário, set./2024)', 'Constitucional a vedação de recontratar a empresa, com interpretação: ela vale para a recontratação baseada na mesma emergência ou calamidade que passe do prazo máximo de 1 ano. A empresa pode disputar a licitação e ser contratada por outro fundamento, inclusive uma nova emergência.'),
 ],
}
for lei, js in J.items():
    f = 'laws/%s.json' % lei; d = json.load(open(f, encoding='utf-8'))
    ruins = {j[0] for j in js} - {u['id'] for u in d['units']}
    assert not ruins, (lei, ruins)
    d['jur'] = [dict(u=u, t=t, x=x) for u, t, x in js]
    json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); print(lei, len(js))
