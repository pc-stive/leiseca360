# Liga os tópicos do edital.json às aulas do LDI do Estratégia (Pacote ANPD, cargo 3).
# Link da aula: https://concursos.estrategia.com/ldi/<slug do curso>/?itemId=<item_id da aula>
# Aula ainda não liberada: ?topic=<nº do capítulo> no lugar de itemId; leva ao capítulo assim que ele sair.
# "em" = data de liberação informada no curso.
# SEM_AULA = tópicos sem aula no pacote: o botão abre o curso ou a lista de matérias, onde a aula deve aparecer.
# Uso: python3 build/build_estrategia.py   (atualiza edital.json)
import json, pathlib, re

QF = "-para-anpd-especialista-em-regulacao-de-protecao-de-dados-qualquer-formacao-pos-edital"
CURSOS = {
    "LP": "lingua-portuguesa-para-anpd-pos-edital",
    "ETICA": "etica-publica-e-responsabilidade-profissional-lei-8-112-1990-para-anpd-pos-edital",
    "REG": "regulacao-e-agencias-reguladoras-para-anpd-especialista-em-regulacao-de-protecao-de-dados-pre-edital",
    "ADM": "nocoes-de-direito-administrativo-para-anpd-pos-edital",
    "PD": "nocoes-de-protecao-de-dados-pessoas-e-protecao-de-criancas-e-adolescentes-no-ambiente-digital-para-anpd-pos-edital",
    "MP": "metodologia-de-pesquisa-e-producao-de-conhecimento" + QF,
    "PP": "politicas-publicas-digitais" + QF,
    "GP": "gestao-publica" + QF,
    "CONST": "direito-constitucional" + QF,
    "ADMQF": "direito-administrativo" + QF,
    "DISC": "discursiva" + QF,
}
# botões "curso inteiro" em cada matéria
MATERIA = {
    "LP": [("LP", "Curso no Estratégia")], "ETICA": [("ETICA", "Curso no Estratégia")],
    "REG": [("REG", "Curso no Estratégia (pré-edital)")], "ADM": [("ADM", "Curso no Estratégia")],
    "PD": [("PD", "Curso no Estratégia")], "MP": [("MP", "Curso no Estratégia")],
    "PP": [("PP", "Curso no Estratégia")], "GP": [("GP", "Curso no Estratégia")],
    "CA": [("CONST", "Constitucional no Estratégia"), ("ADMQF", "Administrativo no Estratégia")],
}
LGPD = ("PD", "LGPD", "7fe302b1-f783-44c0-942d-f4f4942d5d12")
PRELIM = ("PD", "ECA Digital: disposições preliminares", "128d139c-b7f0-4dfa-9e46-f383a4850953")
PRODUTOS = ("PD", "ECA Digital: produtos e serviços", "eeaa6a81-3ba2-414b-81d4-5b4e1e78be29")
JOGOS = ("PD", "Jogos eletrônicos", "214d9754-86f4-4068-83c5-a6d45b8c0db2")
AGENCIAS = ("REG", "Agências reguladoras", "62feb700-2875-4cd0-b7d6-9f30ab8a92d1")
TIPOS = ("REG", "Tipos de regulação", "c556d7f7-e2a8-40f4-9b2f-a77ea58bbd8c")
PROC2 = ("ADM", "Lei 9.784: instrução, competência e anulação", "8fa5537f-7ed8-42ac-809c-8f281afc410b")
EXPR = "1ec5c4ab-df94-47cc-8b7e-df4a4029b80d"
IMPL = "975b2dbe-5898-418a-80e9-271de58f89d4"
PODERES = "4dbe6003-c720-4cdb-aaf5-53be951e0a64"
POLICIA = "50b89b7d-dc6b-48e2-b5e0-3424c76b3d1b"
ABUSO = "790b78b3-40af-4cae-af2e-0887b9723431"
DESC = "c301bcb4-f966-4b95-8206-8d5d614cee2b"
ORGAOS = "382979d5-8d27-4a78-a7c6-8c99c497ba7c"
AUTARQ = "5d061a22-0aa7-4778-b37c-b6e07f6305e6"
DISCIPL = "070d9924-c554-454f-8f2b-80cc53e98955"
GOVDIG = ("PP", "Governo Digital", "95cd6839-ec99-4f15-8ec7-dda2317034c3")

T = {
 "LP": {
  "1": [("LP", "Compreensão e interpretação", "4c38b35a-47b4-40ee-aed6-377ad8a4b68c")],
  "2": [("LP", "Tipo x gênero", "14ce508e-7da4-48c6-a5d8-382e72201f50")],
  "3": [("LP", "Ortografia oficial", "e4fccc70-59c1-479b-89c5-5a676bf165eb")],
  "4": [("LP", "Coesão e coerência", "ae19868e-9faa-4f7e-b359-33cd1779070e"),
        ("LP", "Conjunções", "4ccce6a7-ea13-4465-b781-9f50ee573c9a"),
        ("LP", "Tempos e modos verbais", "b0724e17-0f16-4368-b21d-d3f457ea219a")],
  "5": [("LP", "Classes de palavras", "a5206959-422b-4ddf-b196-9001f03c0eeb"),
        ("LP", "Coordenação e subordinação", "b564be65-030c-448e-8aa2-da67e4c57266"),
        ("LP", "Pontuação", "474ad6c3-0627-4b06-816c-5b7102e7d177"),
        ("LP", "Concordância", "27faf7a9-bdec-449a-8b70-e8f2a11e09f5"),
        ("LP", "Regência", "ddbfc5a8-79db-4436-9469-b377848f742f"),
        ("LP", "Crase", "2fb09baf-ac5d-4fa2-82f1-1a361f5355c1"),
        ("LP", "Colocação pronominal", "977b26c7-a848-4396-8de2-c39debd5c544")],
  "6": [("LP", "Significação das palavras", "3af9bd9b-e786-41ce-9991-981f11cf4fdb"),
        ("LP", "Paralelismo", "516d27b0-2822-43d8-8d6f-08743d0c6ac6")],
  "7": [("LP", "Redação oficial", "8741ee42-91f0-4170-84eb-cf930d6203f7")],
 },
 "ETICA": {
  "2": [("ETICA", "Lei 8.112: regime disciplinar", DISCIPL)],
  "3": [("ETICA", "Lei 9.784: impedimento e suspeição", PROC2[2])],
 },
 "REG": {
  "1": [("REG", "O Estado regulador", "ca2feedd-3c96-4a2e-bcd7-d25a52d7c24e"), TIPOS,
        ("REG", "Desregulação", "88e58c90-39fe-41c3-8f4a-b86effb26abf")],
  "2": [AGENCIAS], "5": [AGENCIAS],
  "4": [TIPOS, ("REG", "Instrumentos de regulação", "b08b5409-e356-4c1a-84d9-2abf0875968d")],
  "10": [AGENCIAS, ("ADM", "Autarquias e agências", AUTARQ)], "11": [AGENCIAS],
 },
 "ADM": {
  "1": [("ADM", "Conceito e introdução", "75d0a975-8c05-44c8-a7dd-1c243b19e8f1"),
        ("ADM", "Princípios expressos", EXPR), ("ADM", "Princípios implícitos", IMPL)],
  "2": [("ADM", "Atributos e elementos", "7b7cf961-9fc0-4c1e-9202-107077ec199d"),
        ("ADM", "Classificação", "d2bc2cf0-4123-438a-b327-aafa8ed060a5"),
        ("ADM", "Espécies", "ff47ce62-9805-4947-ab6a-8dd54e9ba7d9"),
        ("ADM", "Desfazimento e convalidação", "b8be6c3c-1079-4062-831c-abf31b97f7ce")],
  "3": [("ADM", "Lei 8.112: provimento e vacância", "c95b5e27-d759-46ae-b77a-f35e50ef1293"),
        ("ADM", "Direitos e vantagens", "9ed02088-c732-4abb-a844-55dfdd0062e1"),
        ("ADM", "Regime disciplinar", DISCIPL),
        ("ADM", "Processo disciplinar", "126ed3d1-85e1-4233-a405-90fa09e517fd"),
        ("ADM", "Seguridade social", "a1da9136-b262-48ac-a85b-ec33cd47db5d"),
        ("CONST", "Agentes públicos na CF", "d13ce123-badf-437f-aabc-96d4f00179e4")],
  "4": [("ADM", "Poderes administrativos", PODERES), ("ADM", "Poder de polícia", POLICIA),
        ("ADM", "Uso e abuso de poder", ABUSO)],
  "5": [("ADM", "Princípios expressos", EXPR), ("ADM", "Princípios implícitos", IMPL)],
  "6": [("ADM", "Descentralização e desconcentração", DESC),
        ("ADM", "Administração direta e indireta", "c3c5ce5c-82d8-43fd-ac2a-073560c41348"),
        ("ADM", "Autarquias", AUTARQ),
        ("ADM", "Fundações públicas", "00e4ee19-f966-4fc5-97a9-9322fb431055"),
        ("ADM", "Empresas estatais", "51f9b76f-6a02-4ace-8f81-4150de1c8a08")],
  "7": [("ADM", "Conceito e classificação", "88dd25a8-f93c-46ad-a1d5-1c049224b241"),
        ("ADM", "Controle administrativo, legislativo e judicial", "08e8482f-a0bc-45e7-ba5e-7e26509ca25a"),
        ("ADM", "Improbidade: introdução", "babbd34b-18ce-451e-ac2f-3d8c5101fc5b"),
        ("ADM", "Improbidade: atos e sanções", "63171682-78f8-4712-82d9-890c4603d465"),
        ("ADM", "Improbidade: prescrição e processo", "6fe762fd-c464-454c-9ee7-b446d716d7fb")],
  "8": [("ADM", "Lei 9.784: princípios, direitos e deveres", "55e0a230-d8be-42eb-8c6e-e6b5cafd110b"), PROC2],
  "9": [("ADM", "Lei 9.784: competência, delegação e avocação", PROC2[2])],
  "10": [("ADM", "Lei de Acesso à Informação", "69898741-dc0a-4316-9037-70f94cd60280")],
  "11": [("ADM", "Autarquias e agências", AUTARQ)],
 },
 "PD": {
  "1.1": [LGPD], "1.2": [LGPD],
  **{k: [LGPD] for k in ("2", "2.1", "2.2", "2.3", "2.4", "2.5", "2.6", "2.7", "2.9", "2.10", "2.11", "2.12")},
  "3": [("PD", "ECA Digital: noções gerais", "550bc5aa-24bb-4d49-bfb4-3d7036b4747d")],
  "3.1": [PRELIM], "3.2": [PRELIM], "3.3": [PRELIM], "3.4": [LGPD],
  "3.5": [PRELIM, PRODUTOS, JOGOS], "3.6": [PRODUTOS],
  "3.7": [("PD", "Aferição de idade", "04f4bc89-1d38-45cb-8a83-9de82c50dbad")],
  "3.8": [("PD", "Supervisão parental", "3e0f13ab-6a3b-4c09-b6cb-837647819080")],
  "3.9": [JOGOS, ("PD", "Publicidade digital", "61edaf45-3362-4394-ae2d-e3dcba1d2355"),
          ("PD", "Redes sociais", "c2e9bf01-ef62-4e58-8ab2-c30d63f81e8e")],
  "3.10": [("PD", "Violações graves", "0bf7940d-5e13-45f7-b62c-604def9ea739"),
           ("PD", "Reporte de violações", "531278a1-603c-48fc-a5ec-fcba2a077a0d")],
  "3.11": [("PD", "Transparência", "e4320493-baf5-4ec9-8821-be2f9f8b16cf")],
  "3.12": [("PD", "Governança", "396782a1-76e2-44c7-8199-014c16227b18"),
           ("PD", "Sanções", "03f332ef-7142-4d57-a6c3-bbe7ac7f6a77")],
  "4": [("PD", "Marco Civil: noções gerais", "9fbf0304-533d-4397-8558-7a159f435a5c"),
        ("PD", "Direitos dos usuários", "845f15ba-369b-4d02-b025-6041035d1b61")],
  "4.2": [("PD", "Conexão e aplicações de internet", "331dd313-e6c5-458f-82b0-2c43727975e5")],
  "5.1": [LGPD],
 },
 "MP": {
  "1": [("MP", "Aula 00", 1, "2026-12-28"), ("MP", "Aula 01", 2, "2026-12-29")],
  "2": [("MP", "Aula 02", 3, "2027-01-01")],
  "3": [("MP", "Aula 03", 4, "2027-01-04"), ("MP", "Aula 04", 5, "2027-01-07")],
  "4": [("MP", "Aula 05", 6, "2027-01-11")],
  "5": [("MP", "Aula 06", 7, "2027-01-14"), ("MP", "Aula 07", 8, "2027-01-19")],
  "6": [("MP", "Aula 08", 9, "2027-01-27")],
  "7": [("MP", "Aula 09", 10, "2027-01-31")],
 },
 "PP": {
  "1": [("PP", "Conceito de políticas públicas", "50a02ea5-1df4-4fbb-9570-80779c6b4ca6"),
        ("PP", "Tipos", "71b53483-78f1-44e9-9c50-2908f5660bf5"),
        ("PP", "Ciclo", "28eb7388-6814-4162-a904-d1e39477f3da"),
        ("PP", "Atores e controle social", "d542eebd-f079-4792-b817-72ac79456a87")],
  "2": [("PP", "Estágios do governo eletrônico", "0dd75fff-e913-4fbb-89be-30de8a9d9dd9"), GOVDIG],
 },
 "GP": {
  "1": [("GP", "Planejamento", "c9c85c9b-9a54-41f2-a9f6-d29413f7abae"),
        ("GP", "Planejamento estratégico", "a9c28dfc-77b9-46b7-bb63-51c509b1571a"),
        ("GP", "Cenários", "2d8c64bc-f4d4-4a5b-8145-92486c5ffd16"),
        ("GP", "Diagnóstico organizacional", "0fe8a98d-4b71-4edc-8cc1-f23d26018078"),
        ("GP", "Análise de desempenho", "c6b2eadf-304b-45ed-b71d-67634b63e25b"),
        ("GP", "OKR", "d6c277ef-6cb2-459a-a6ab-942a3f3509e0"),
        ("GP", "KPIs", "a197bc8a-b5e3-472e-905e-2c6f069767ac"),
        ("GP", "Governança", "33bce540-e7c3-4ad8-81b1-224267655039")],
  "2": [("GP", "Gestão de projetos", "f708a2da-aeeb-462b-8e98-8db018e788bd"),
        ("GP", "Guia PMBOK", "7d8c9ebb-af2e-463f-8fab-b095b08f37a4")],
  "3": [("GP", "Gestão da qualidade", "6d371aee-bd31-4c1c-b90a-58a43d021342"),
        ("GP", "Gestão de processos", "73117f3a-0546-4391-ad4a-e6dff6c3a191"),
        ("GP", "Mapeamento e modelagem", "499c4f9f-f5ff-4ebc-8d38-6749fa89b645"),
        ("GP", "Automatização (BPMS)", "898ed679-a566-4e8c-a797-995a1d8b6837")],
  "4": [("GP", "Indicadores de desempenho", "46568f6f-0086-4cb2-bff9-b177663f352f"),
        ("GP", "Gestão para resultados", "f23b8713-d03e-405c-b748-6cbbc07065bb"),
        ("ADM", "Controle administrativo, legislativo e judicial", "08e8482f-a0bc-45e7-ba5e-7e26509ca25a")],
  "5": [("GP", "Empreendedorismo governamental", "bb5e1aaa-c3bf-49ed-b992-2ee52c1ed3cc")],
  "6": [GOVDIG],
 },
 "CA": {
  "1": [("ADMQF", "Princípios expressos", EXPR), ("ADMQF", "Princípios implícitos", IMPL),
        ("ADMQF", "Poderes administrativos", PODERES), ("ADMQF", "Poder de polícia", POLICIA),
        ("ADMQF", "Uso e abuso de poder", ABUSO)],
  "2": [("ADMQF", "Descentralização e desconcentração", DESC), ("ADMQF", "Órgãos públicos", ORGAOS)],
  "3": [("ADMQF", "Autarquias e agências", AUTARQ)],
  "4": [("CONST", "O Estado", "2eb7aa49-c03f-43c4-93fa-ec6729834f9c"),
        ("CONST", "Federação brasileira e União", "be363d8a-d935-4267-a7eb-de918c2fb508"),
        ("CONST", "Vedações federativas", "0fa2d091-8ef8-4e13-bf86-7872856dfc25"),
        ("CONST", "Bens da União", "242dd22c-bd4f-4f9c-86b0-ada7bee2f1bc"),
        ("CONST", "Competências da União", "258dcbe7-b21d-4a95-a89c-264761b3e612")],
  "5": [("CONST", "Administração Pública", "00fa1a05-fe62-4068-b127-898e7e9e354f"),
        ("CONST", "Princípios explícitos", "dc7af65f-f252-4b10-a9d6-fb8c33da71ea"),
        ("CONST", "Agentes públicos", "d13ce123-badf-437f-aabc-96d4f00179e4"),
        ("CONST", "Outras disposições", "a4bfa1ee-a5c8-4c94-ac4e-fb3ae86b6e63")],
 },
}

PACOTE = "43fd688a-c614-41c8-a407-b7c7cc610af9"  # página com todas as matérias do pacote ANPD
SEM_AULA = {
    "ETICA": ("ETICA", "Sem aula ainda: ver o curso", ["1"]),
    "REG": ("PACOTE", "Sem aula ainda: ver se o pós-edital saiu", ["3", "6", "7", "8", "9", "12", "13", "14"]),
    "PD": ("PD", "Sem aula ainda: ver o curso", ["2.8", "4.1", "4.3", "5.2", "5.3"]),
    "GR": ("PACOTE", "Sem aula ainda: ver se a matéria saiu", ["1", "2", "3", "4"]),
    "PP": ("PP", "Sem aula ainda: ver o curso", ["3", "4", "5", "6", "7"]),
}
for d, (c, lb, ns) in SEM_AULA.items():
    for n in ns:
        assert n not in T.setdefault(d, {}), (d, n)
        T[d][n] = [(c, lb)]

p = pathlib.Path(__file__).resolve().parent.parent / "edital.json"
ed = json.loads(p.read_text(encoding="utf-8"))
ed["estrategia"] = {**CURSOS, "PACOTE": PACOTE}
usados = set()
for d in ed["disciplinas"]:
    d.pop("est", None)
    if d["id"] in MATERIA:
        d["est"] = [{"c": c, "lb": lb} for c, lb in MATERIA[d["id"]]]
    for t in d["topicos"]:
        t.pop("est", None)
        links = T.get(d["id"], {}).get(t["n"])
        if not links:
            continue
        usados.add((d["id"], t["n"]))
        t["est"] = []
        for l in links:
            assert l[0] in ed["estrategia"] and (len(l) == 2 or isinstance(l[2], int) or re.fullmatch(r"[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}", l[2])), l
            x = {"c": l[0], "lb": l[1]}
            if len(l) == 2: x["falta"] = 1
            elif isinstance(l[2], int): x["cap"] = l[2]
            else: x["i"] = l[2]
            if len(l) > 3: x["em"] = l[3]
            t["est"].append(x)
falta = {(a, b) for a in T for b in T[a]} - usados
assert not falta, falta
p.write_text(json.dumps(ed, ensure_ascii=False, indent=0), encoding="utf-8")
print(len(usados), "tópicos ligados; sem aula:", [d["id"] + " " + t["n"] for d in ed["disciplinas"] for t in d["topicos"] if "est" not in t])
