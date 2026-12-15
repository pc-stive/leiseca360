# LeiSeca360

App pessoal de leitura da lei seca para estudo do concurso da ANPD. Começa pela LGPD (Lei nº 13.709/2018).

- Leitura com marca-texto, anotações (✎ Anotar), remissões comentadas e jurisprudência abaixo de cada dispositivo
- Questões certo ou errado no estilo Cebraspe e flashcards com revisão espaçada
- Busca na lei ou em todas as leis do app
- Progresso salvo no próprio aparelho, com exportar/importar em Marcações

Site estático: `index.html` + `laws/index.json` (catálogo) + `laws/<id>.json` (uma lei por arquivo). Os scripts em `build/` geram o JSON da lei a partir do texto compilado do Planalto.
