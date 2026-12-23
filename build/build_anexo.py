# Gera o anexo para imprimir (caderno, assunto e quantidade por tópico) a partir de questoes.py.
# Uso: python3 build/build_anexo.py saida.html ; o PDF sai com: node build/pdf_anexo.js saida.html saida.pdf
import json, sys
from questoes import Q, CAD, ECA, linha, soma
M = [('LP', 'Língua Portuguesa', 1), ('ETICA', 'Ética Pública e Responsabilidade Profissional', 1), ('REG', 'Noções de Regulação e Agências Reguladoras', 1),
     ('ADM', 'Noções de Direito Administrativo', 1), ('PD', 'Proteção de Dados, Crianças e Adolescentes e Plataformas Digitais', 1),
     ('GR', 'Gestão de Riscos, Governança e Conformidade', 2), ('MP', 'Metodologia de Pesquisa e Produção de Conhecimento', 2), ('PP', 'Políticas Públicas Digitais', 2),
     ('GP', 'Gestão Pública', 2), ('CA', 'Direito Constitucional e Administrativo', 2)]
# Blocos “só questões” do plano de estudo (edital.json): a teoria só entra abaixo de 80%.
SOQ = {(d, n) for b in json.load(open('edital.json', encoding='utf-8'))['plano']['blocos'] if b.get('soq') for d, ns in b['itens'] for n in ns}
f = lambda n: f'{n:,}'.replace(',', '.')
def cel(cs):
    if not cs: return '<td class=c>—</td><td class=no>Sem questões próprias no TEC</td>', 's'
    return '<td class=c colspan=2>' + ''.join(f'<div class=k><div class=n><b>{c}</b><i>{f(CAD[c][2])}</i></div><div class=l>' + ''.join(f'<div>{linha(c, it).replace("todas as", "Todas as")}</div>' for it in its) + '</div></div>' for c, its in cs) + '</td>', ''
def lin(n, t, cs, dica, soq=False):
    c, k = cel(cs)
    return f'<tr class="{k}"><td><b class=r>{n}</b> {t}{"<i class=q>só questões</i>" if soq else ""}</td>{c}<td>{dica}</td><td class=f><span></span></td></tr>'
h = ''; ant = 0
for d, t, p in M:
    if p != ant: h += f'<h2 class=p{p}>{["", "17.2.2 Conhecimentos básicos (P1)", "17.2.3 Conhecimentos específicos – Cargo 3 (P2)"][p]}</h2>'; ant = p
    h += f'<table class={d}><colgroup><col style="width:20%"><col style="width:10%"><col style="width:37%"><col style="width:29%"><col style="width:4%"></colgroup><thead><tr class=m><th colspan=5>{t.upper()}</th></tr><tr class=h><th>Edital</th><th>Caderno</th><th>Quantas e de qual assunto do Índice</th><th>Cuidados</th><th>Feito</th></tr></thead><tbody>'
    ks = sorted(Q[d], key=lambda x: [int(y) for y in x.split('.')])
    for n in ks:
        ti, cs, dica = Q[d][n]
        if cs is ECA:
            if n == '3.1': h += lin('3.1 a 3.12', 'ECA Digital (Lei nº 15.211/2025 e Decreto nº 12.880/2026)', cs, '<b>Só depois de ler 3.1 a 3.12</b>, em blocos de 20. Olho em: definições do art. 2º; “impróprio × proibido”; dever do fornecedor (17) × poder dos pais (18); “1 milhão, semestral, português”.')
            continue
        h += lin(n, ti, cs, dica, (d, n) in SOQ)
    h += '</tbody></table>'
css = '''*{box-sizing:border-box}body{font:9.2px/1.25 "Liberation Sans",Arial,sans-serif;color:#1a1a1a;margin:0}h1{font-size:17px;color:#7a1f2b;margin:0 0 3px}.sub{color:#555;margin:0 0 7px}
.box{border:1px solid #cdbfb8;background:#faf6f3;padding:6px 9px;margin-bottom:8px}.box p{margin:0 0 2px}.q{display:block;font-style:normal;font-weight:bold;font-size:8.2px;color:#7a1f2b}.box .d{margin-top:4px;color:#444}h2{background:#7a1f2b;color:#fff;font-size:12px;padding:4px 7px;margin:8px 0 5px;break-after:avoid}.p2,.GP{break-before:page}
table{width:100%;border-collapse:collapse;table-layout:fixed;margin-bottom:6px}.m th{color:#7a1f2b;text-align:left;font-size:11px;padding:3px 0}.h th{font-size:8.4px;color:#444;text-align:left;border-bottom:1.3px solid #7a1f2b;padding:1px 5px 2px}.h th:last-child{text-align:center;padding:1px 0 2px}
td{border-bottom:.7px solid #c4c4c4;padding:2.2px 5px;vertical-align:top}tr{break-inside:avoid}.r{color:#7a1f2b}.k{display:flex}.k+.k{margin-top:2px}.n{width:21.3%;flex:none;padding-right:4px}.n i{display:block;font-style:normal;color:#666;font-size:8.2px}.l{flex:1}.no{color:#666;font-style:italic}.s td{background:#f3f3f3}.f{text-align:center;padding:3px 0}.f span{display:inline-block;width:11px;height:11px;border:1px solid #444}'''
top = '''<h1>Anexo – Questões no TEC por tópico do edital</h1><p class=sub>Para usar ao lado do “Conteúdo programático – Cargo 3: Qualquer Formação”. Mesma ordem e mesma numeração. Conferido no TEC em 22/12/2026.</p>
<div class=box><p>O <b>edital verticalizado</b> continua no comando. Este anexo é só o guia para achar as questões no Índice do TEC.</p><p><b>1. Edital:</b> veja qual é o tópico do dia, na ordem do plano de estudo (abaixo).</p><p><b>2. Teoria do mentor:</b> leia o resumo desse tópico. Nos tópicos marcados <b class=r>só questões</b>, pule este passo e volte à teoria só se acertar menos de 80% (menos de 16 em 20).</p><p><b>3. Anexo:</b> procure o mesmo tópico aqui e veja o caderno, o assunto do Índice e quantas questões fazer.</p><p><b>4. TEC:</b> abra o caderno (todos ficam na pasta <b>1. ANPD</b>), toque em <b>Índice</b>, depois em <b>Expandir</b>, e no assunto: ele abre na primeira questão. Resolva as questões e anote os erros.</p><p><b>5. Volte ao edital:</b> marque o tópico como concluído e passe ao próximo.</p><p class=d><b>Ordem do plano:</b> Português 5, 1, 2, 4, 6, 3, 7. Administrativo, o que falta: 7, 3, 8, 9, 10, 11; parte geral, só questões: 1, 2, 4, 5, 6. Direito Constitucional e Administrativo 4, 5, 3; depois Ética 1 a 3; depois 1 e 2. Nas outras matérias, siga a numeração.</p><p class=d>O número abaixo do nome do caderno é o total de questões. “nº” é a posição da questão no caderno: tecla <b>P</b> ou botão “Ir para…”. Não mude a ordem das questões (as mais recentes vêm primeiro). Banca Cebraspe, exceto o PD 3 (todas as bancas). Linha cinza: tópico sem questões próprias.</p></div>'''
open(sys.argv[1], 'w', encoding='utf-8').write(f'<!doctype html><html lang=pt-BR><meta charset=utf-8><title>Anexo – Questões no TEC por tópico do edital</title><style>{css}</style><body>{top}{h}</body></html>')
print('questões pedidas:', sum(soma.values()))
