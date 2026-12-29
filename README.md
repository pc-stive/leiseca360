# LeiSeca360

App pessoal de leitura da lei seca para estudo do concurso da ANPD. Começa pela LGPD (Lei nº 13.709/2018).

- Leitura com marca-texto, anotações (✎ Anotar), remissões comentadas e jurisprudência abaixo de cada dispositivo
- Questões certo ou errado no estilo Cebraspe e flashcards com revisão espaçada
- Busca na lei ou em todas as leis do app
- Progresso salvo no próprio aparelho, com exportar/importar em Marcações

Site estático: `index.html` + `laws/index.json` (catálogo) + `laws/<id>.json` (uma lei por arquivo). Os scripts em `build/` geram o JSON da lei a partir do texto compilado do Planalto.

## Normas incluídas

As 23 normas da pasta LEGISLAÇÃO VIGENTE (CF/88 em trechos, LGPD, leis da ANPD (inclusive a Lei 13.853/2019, montada com `build/build_13853.py` a partir de `build/fonte-23-l13853.txt`), agências reguladoras, ECA Digital, Marco Civil, LAI, Lei 13.460 e resoluções da ANPD). A lista e os nomes ficam em `build/normas.json`.

`build/planalto.json` lista as normas baixadas direto do Planalto (`build/build_planalto.py`). O Decreto nº 10.411/2020 (AIR e ARR) não é citado no edital do cargo 3: entrou como apoio, só com os artigos necessários (`arts`) e com `aviso` no alto da lei.

## Como atualizar depois do edital

1. Baixe o PDF atualizado (ou novo) da norma e coloque na pasta LEGISLAÇÃO VIGENTE, com o nome começando pelo número (ex.: `23 - Resolucao CD-ANPD 30-2025 - ....pdf`).
2. Para uma norma nova, acrescente uma linha em `build/normas.json` (id, sigla, nome, apelido, `"parser": "gen"`).
3. Rode `python3 build/build_all.py "<pasta dos PDFs>" laws`, depois `python3 build/caput_vetado.py` e `python3 build/auto_rems.py`, e publique.

Os dispositivos são identificados pela numeração (art. 5º, inciso II = `a5-II`), então anotações, grifos, marcações ✱ e progresso continuam ligados ao mesmo artigo depois da atualização. Questões e flashcards já escritos são mantidos quando o dispositivo continua existindo. A LGPD usa `build/build.py` (por causa das remissões e da jurisprudência) e as leis curtas de alteração usam `build/build_alt.py`.

## Aulas do Estratégia na aba Edital

`build/build_estrategia.py` guarda o mapa tópico → aula do LDI (campo `est` do `edital.json`). Para aula nova ou versão pós-edital, atualize o mapa e rode `python3 build/build_estrategia.py`.

## Medição semanal do TEC

O botão 📊 da aba Edital abre a última medição e as recomendações da semana. O desempenho é dado pessoal e fica só na conta do usuário (docs `med:<data>`, `medx:<data>` e `medn:<data>:<meta>`), nunca neste repositório. Para incluir uma medição, monte o JSON fora do repositório, rode `python3 build/medicao_link.py <arquivo>` e abra o link gerado no site, já conectado.

## Tempo de estudo

O botão ▶ do cabeçalho inicia e pausa o cronômetro com a última matéria (ou com a da lei, do bloco ou do caderno do TEC que está aberto); o ⏱ abre o painel da semana, com as horas por matéria e por tipo, a meta (horas dos blocos do plano no `edital.json`), a correção de sessões e o lançamento manual. Quando a sessão chega ao tempo estimado da matéria (duração do bloco dela no plano, ou o valor definido no ⏱), um aviso aparece no meio da página, com som e, no computador, notificação do navegador. As horas ficam só na conta do usuário (docs `tm:run`, `tm:cfg` e `h:<início>`), nunca neste repositório.

## Provas inteiras no TEC

O botão 📝 Provas, ao lado de ✎ Links na aba Edital, lista provas inteiras do Cebraspe só com a parte da matéria (hoje, Português). A lista fica no campo `provas` da disciplina no `edital.json`: `c` é o id do cargo no TEC, `ano` o ano e `n` o número de questões que o TEC mostra para o filtro. `tec` é o id do caderno da prova no TEC (pasta 1. ANPD), que abre direto nas questões; sem ele, o link cai no filtro do TEC. Abrir uma prova inicia o cronômetro como questões da matéria. Acertos, erros e assuntos a rever ficam só na conta do usuário (docs `pv:<id>`), nunca neste repositório.
