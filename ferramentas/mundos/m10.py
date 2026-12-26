"""Mundo 10 · Expedition: da pergunta ao atlas, com dados públicos brasileiros."""
from pathlib import Path

from base import P, _nome, banca, codigo, escolha, ideia, licao, numero, op

MUNDO = {"numero": "10", "nome": "Expedition", "lugar": "atlas", "titulo": P("A última página do atlas", "The last page of the atlas"),
         "abertura": P("Agora o dado é de verdade, o lugar é de verdade e a pergunta é sua.", "Now the data is real, the place is real and the question is yours."),
         "competencia": P("Projeto final com dados públicos: pergunta, validação, análise e registro", "Final project with public data: question, validation, analysis and record")}
_csv = (Path(__file__).resolve().parent.parent / "fontes" / "municipios-5-estados.csv").read_text(encoding="utf-8")
_cab, _corpo = _csv.split("\n", 1)
DADOS = {"pt": {"municipios.csv": _csv}, "en": {"municipalities.csv": ",".join(_nome(c) for c in _cab.split(",")) + "\n" + _corpo}}
FONTE = P("municípios brasileiros (repositório kelvins/municipios-brasileiros, licença MIT, a partir do IBGE), acesso em 23/12/2026. Recorte: AC, RJ, RN, RR e SE.", "Brazilian municipalities (kelvins/municipios-brasileiros repository, MIT licence, from IBGE), accessed 23 Dec 2026. Subset: AC, RJ, RN, RR and SE.")
GP = ("geopandas",)
BR = {"base": "brasil", "focar": True}
MAIS = {"pacotes": GP, "arquivos": DADOS, "fonte": FONTE, "painel": BR}
LE = '''import geopandas as gpd
import pandas as pd

municipios = pd.read_csv("municipios.csv")
'''

LICOES = [
    licao(("Uma pergunta que cabe no mapa", "A question that fits on a map"), 5, [
        ideia(("Do assunto à pergunta", "From topic to question"), [
            ("“Quero falar de transporte” é assunto. “Quais municípios do estado ficam a mais de 200 km da capital, em linha reta?” é **pergunta**: tem lugar, medida e critério.", "“I want to talk about transport” is a topic. “Which municipalities in the state are more than 200 km from the capital, in a straight line?” is a **question**: it has a place, a measure and a criterion.")],
            termo=(("Pergunta espacial", "Spatial question"), ("Pergunta com lugar, medida e critério, que um mapa ajuda a responder.", "A question with a place, a measure and a criterion, which a map helps to answer."))),
        ideia(("O dado manda na pergunta", "The data limits the question"), [
            ("Antes de se apaixonar por uma pergunta, veja se existe dado aberto para ela. Sem dado sobre ônibus, não prometa tempo de viagem.", "Before falling for a question, check that open data exists for it. With no bus data, do not promise travel time.")], quem="iara"),
    ], [
        banca(("Dá para responder com um mapa e dados públicos?", "Can it be answered with a map and public data?"),
              {"tipo": "classificar", "categorias": [{"id": "s", "texto": P("Pronta para medir", "Ready to measure")}, {"id": "n", "texto": P("Ainda vaga", "Still vague")}], "itens": [
                  {"texto": P("Quantos municípios de Sergipe têm a sede a mais de 100 km da sede de Aracaju?", "How many municipalities in Sergipe have their seat more than 100 km from Aracaju's?"), "certa": "s", "fb": P("Tem lugar, medida e limite.", "It has a place, a measure and a limit.")},
                  {"texto": P("O interior é abandonado?", "Is the countryside abandoned?"), "certa": "n", "fb": P("Abandonado em quê? Falta a medida.", "Abandoned in what sense? The measure is missing.")},
                  {"texto": P("Que parte da reserva deixou de ser classificada como mata entre 2024 e 2025?", "What share of the reserve stopped being classed as forest between 2024 and 2025?"), "certa": "s", "fb": P("Lugar, medida e datas.", "Place, measure and dates.")},
                  {"texto": P("Onde é bom morar?", "Where is it good to live?"), "certa": "n", "fb": P("Bom para quem, medido como?", "Good for whom, measured how?")}]},
              [("A pergunta diz o que medir?", "Does the question say what to measure?"), ("Procure lugar, medida e critério.", "Look for place, measure and criterion."), ("“A escola é longe?” é vaga. “Quantos alunos moram a mais de 2 km?” dá para medir.", "“Is the school far?” is vague. “How many pupils live more than 2 km away?” can be measured.")],
              ("Lugar, medida e critério: com os três dá para começar.", "Place, measure and criterion: with all three you can start.")),
        banca(("Ponha as etapas da expedição em ordem.", "Put the steps of the expedition in order."),
              {"tipo": "ordenar", "embaralho": [3, 0, 5, 1, 4, 2], "cartoes": [
                  {"texto": P("Escrever a pergunta", "Write the question"), "fb": P("Sem pergunta não dá para saber que dado procurar.", "Without a question you cannot know which data to look for.")},
                  {"texto": P("Achar o dado e anotar fonte e licença", "Find the data and note source and licence"), "fb": P("A fonte se anota na hora em que se baixa.", "Note the source the moment you download.")},
                  {"texto": P("Validar linhas, vazios e CRS", "Validate rows, blanks and CRS"), "fb": P("Validar vem antes de calcular.", "Validation comes before calculation.")},
                  {"texto": P("Projetar e calcular", "Project and calculate"), "fb": P("Só se calcula depois de validar.", "Only calculate after validating.")},
                  {"texto": P("Desenhar o mapa com legenda", "Draw the map with a legend"), "fb": P("O mapa mostra o resultado do cálculo.", "The map shows the result of the calculation.")},
                  {"texto": P("Escrever o que o mapa não diz", "Write what the map does not say"), "fb": P("As ressalvas fecham o trabalho, com o mapa na mão.", "Caveats close the work, map in hand.")}]},
              [("Dá para validar um dado que você ainda não baixou?", "Can you validate data you have not downloaded?"), ("Pergunta, dado, validação, cálculo, mapa, ressalva.", "Question, data, validation, calculation, map, caveat."), ("Receita: escolher o prato, comprar, conferir a validade, cozinhar, servir.", "A recipe: choose the dish, shop, check dates, cook, serve.")],
              ("A pergunta vem antes de tudo e a ressalva fecha.", "The question comes first and the caveat closes.")),
        escolha(("Sua pergunta é “quem mora longe do hospital?”. Você só tem o ponto da **sede** de cada município. O que fazer?", "Your question is “who lives far from a hospital?”. You only have the point of each municipality's **seat**. What should you do?"), [
            op("Reescrever: “quais sedes ficam longe?”, e avisar que a zona rural não aparece", "Rewrite it: “which seats are far?”, and say that rural areas do not show", "A pergunta passou a caber no dado.", "The question now fits the data.", True),
            op("Manter a pergunta e usar a sede como se todo mundo do município morasse nela", "Keep the question and use the seat as if everybody in the municipality lived there", "Quem mora na zona rural sumiria da resposta.", "People in rural areas would vanish from the answer."),
            op("Inventar pontos de casas", "Make up house points", "Aí o mapa responde sobre pessoas que não existem.", "Then the map answers about people who do not exist.")],
            [("O ponto representa quem?", "Who does the point represent?"), ("A sede, e só ela.", "The seat, and only that."), ("Com a temperatura de uma estação no aeroporto, fale do aeroporto, não de cada bairro.", "With one station's temperature at the airport, speak of the airport, not of every district.")],
            ("Ajuste a pergunta ao dado, nunca o dado à pergunta.", "Fit the question to the data, never the data to the question.")),
    ], ("Pergunta boa tem **lugar, medida e critério**, e cabe no dado que existe.", "A good question has a **place, a measure and a criterion**, and fits the data that exists.")),

    licao(("Dado de verdade", "Real data"), 6, [
        ideia(("Todo arquivo tem dono e regra", "Every file has an owner and rules"), [
            ("Dado público não é dado sem dono. A **licença** diz o que você pode fazer: usar, mudar, publicar. Quase sempre pede que se cite a fonte.", "Public data is not ownerless data. The **licence** says what you may do: use, change, publish. It almost always asks you to credit the source.")],
            termo=(("Licença aberta", "Open licence"), ("Permissão escrita para usar e redistribuir, em geral citando a fonte. Exemplos: CC BY, ODbL, MIT.", "Written permission to use and share, usually crediting the source. Examples: CC BY, ODbL, MIT."))),
        ideia(("Este arquivo", "This file"), [
            ("São 371 municípios reais, de cinco estados: Acre, Rio de Janeiro, Rio Grande do Norte, Roraima e Sergipe. O ponto é a **sede** do município, em graus.", "It holds 371 real municipalities from five states: Acre, Rio de Janeiro, Rio Grande do Norte, Roraima and Sergipe. The point is the municipality's **seat**, in degrees.")], quem="siri",
            trecho=P('tabela["uf"].value_counts()', 'table["uf"].value_counts()')),
    ], [
        codigo(("Transforme a tabela em pontos no mapa e conte os municípios de cada estado.", "Turn the table into map points and count each state's municipalities."),
               LE + '''print(municipios["uf"].value_counts().to_string())

pontos = gpd.GeoDataFrame(
    municipios,
    geometry=gpd.points_from_xy(municipios[___], municipios[___]),
    crs=___,
)
print("«total|total»:", len(pontos))
imprimir(pontos, tinta="urucum", nome="«Sedes municipais|Municipal seats»")''',
               LE + '''print(municipios["uf"].value_counts().to_string())

pontos = gpd.GeoDataFrame(
    municipios,
    geometry=gpd.points_from_xy(municipios["lon"], municipios["lat"]),
    crs=4326,
)
print("«total|total»:", len(pontos))
imprimir(pontos, tinta="urucum", nome="«Sedes municipais|Municipal seats»")''',
               [('pontos.total_bounds[0] < -60', "O Brasil foi parar em outro lugar. `points_from_xy` quer x primeiro, a **longitude**.", "Brazil ended up somewhere else. `points_from_xy` wants x first, the **longitude**."),
                ('pontos.crs is not None and pontos.crs.to_epsg() in (4326, 4674)', "Latitude e longitude em graus: `4326`.", "Latitude and longitude in degrees: `4326`."),
                ('len(pontos) == 371', "O arquivo tem 371 municípios.", "The file has 371 municipalities.")],
               [("x é qual das duas?", "Which of the two is x?"), ("`\"lon\"`, depois `\"lat\"`, e o CRS dos graus.", "`\"lon\"`, then `\"lat\"`, and the CRS for degrees."), ("Árvores: `gpd.points_from_xy(arvores[\"lon\"], arvores[\"lat\"])`.", "Trees: `gpd.points_from_xy(trees[\"lon\"], trees[\"lat\"])`.")],
               ("371 sedes reais, em cinco estados.", "371 real seats, in five states."), pecas=['"lon"', '"lat"', "4326", "31985"], **MAIS),
        numero(("O Rio Grande do Norte tem **167** municípios dos 371 do arquivo. Quantos **por cento**, sem casas decimais?", "Rio Grande do Norte has **167** of the file's 371 municipalities. What **percentage**, with no decimals?"), 45,
               [("Parte dividida pelo todo.", "Part divided by whole."), ("167 ÷ 371 = 0,4501.", "167 ÷ 371 = 0.4501."), ("22 de 371 no Acre: 5,9%, ou 6%.", "22 of 371 in Acre: 5.9%, or 6%.")],
               ("45%. Contar por estado sem dizer o recorte daria a ideia errada.", "45%. Counting by state without mentioning the subset would mislead."), tol=.6, unidade=("%", "%")),
        escolha(("Você achou um arquivo ótimo num blog, sem licença nem autoria. O que fazer?", "You found a great file on a blog, with no licence or author. What should you do?"), [
            op("Procurar a fonte original, ou outra com licença clara", "Look for the original source, or another with a clear licence", "Muitas vezes o blog copiou de um órgão público, que publica com data e regra.", "The blog often copied from a public body, which publishes with a date and rules.", True),
            op("Usar e escrever “fonte: internet”, porque o que está público é livre", "Use it and write “source: internet”, because whatever is public is free", "Sem licença, o uso não está autorizado, e ninguém consegue conferir.", "Without a licence the use is not authorised, and nobody can check it."),
            op("Usar sem dizer nada", "Use it without saying anything", "O problema continua, só fica escondido.", "The problem is still there, just hidden.")],
            [("Quem autorizou você a publicar?", "Who authorised you to publish?"), ("Sem licença escrita, ninguém.", "Without a written licence, nobody."), ("Foto sem autor num livro: a editora vai atrás de quem fez.", "A photo with no author in a book: the publisher tracks down whoever took it.")],
            ("Sem licença, não entra no atlas.", "No licence, no place in the atlas.")),
    ], ("Anote **fonte, licença, data de acesso e recorte** na hora de baixar.", "Note **source, licence, access date and subset** the moment you download.")),

    licao(("O teste antes da pressa", "The test before the rush"), 6, [
        ideia(("Desconfie com código", "Doubt with code"), [
            ("O `assert` para o programa quando uma frase é falsa. Escreva nele o que **precisa** ser verdade: nenhum código repetido, nenhuma coordenada vazia, todos os pontos dentro do Brasil.", "`assert` stops the program when a statement is false. Write in it what **must** be true: no repeated code, no blank coordinate, every point inside Brazil.")],
            trecho=P('assert tabela["codigo"].is_unique, "tem código repetido"', 'assert table["code"].is_unique, "there is a repeated code"')),
        ideia(("Uma segunda conta", "A second sum"), [
            ("Para validar uma distância, meça de **outro jeito**. O `Geod` do pyproj calcula sobre a Terra curva, sem projeção. Se os dois resultados batem em 1%, o CRS serve.", "To validate a distance, measure it **another way**. pyproj's `Geod` works on the curved Earth, with no projection. If both results agree within 1%, the CRS will do.")], quem="iara",
            termo=(("Validação independente", "Independent validation"), ("Conferir um resultado por um caminho diferente do que o produziu.", "Checking a result by a route different from the one that produced it."))),
    ], [
        codigo(("Escreva as três conferências. Se uma for falsa, o programa para.", "Write the three checks. If one is false, the program stops."),
               LE + '''
testes = {
    "«códigos únicos|unique codes»": municipios["codigo"].___,
    "«sem coordenada vazia|no blank coordinates»": municipios[["lat", "lon"]].notna().all().all(),
    "«dentro do Brasil|inside Brazil»": municipios["lat"].between(-34, 6).all() and municipios["lon"].between(___, -34).all(),
    "«uma capital por estado|one capital per state»": (municipios.groupby("uf")["capital"].sum() == ___).all(),
}
for nome, passou in testes.items():
    print("ok " if passou else "«FALHOU|FAILED»", nome)
assert all(testes.values())

pontos = gpd.GeoDataFrame(municipios, geometry=gpd.points_from_xy(municipios["lon"], municipios["lat"]), crs=4326)
imprimir(pontos, tinta="mata", nome="«Sedes conferidas|Checked seats»")''',
               LE + '''
testes = {
    "«códigos únicos|unique codes»": municipios["codigo"].is_unique,
    "«sem coordenada vazia|no blank coordinates»": municipios[["lat", "lon"]].notna().all().all(),
    "«dentro do Brasil|inside Brazil»": municipios["lat"].between(-34, 6).all() and municipios["lon"].between(-74, -34).all(),
    "«uma capital por estado|one capital per state»": (municipios.groupby("uf")["capital"].sum() == 1).all(),
}
for nome, passou in testes.items():
    print("ok " if passou else "«FALHOU|FAILED»", nome)
assert all(testes.values())

pontos = gpd.GeoDataFrame(municipios, geometry=gpd.points_from_xy(municipios["lon"], municipios["lat"]), crs=4326)
imprimir(pontos, tinta="mata", nome="«Sedes conferidas|Checked seats»")''',
               [('len(testes) == 4 and all(isinstance(bool(_v), bool) and not callable(_v) for _v in testes.values())', "Alguma conferência virou função em vez de resposta. `is_unique` não leva parênteses.", "Some check became a function instead of an answer. `is_unique` takes no brackets."),
                ('_saida.count("ok ") == 4', "As quatro conferências precisam passar.", "All four checks must pass."),
                ('re.search(r"between\\(\\s*-7[0-9](\\.\\d+)?\\s*,\\s*-34", _codigo)', "O ponto mais a oeste do Brasil fica perto de **-74**. Um limite folgado demais deixa erro passar.", "Brazil's westernmost point is near **-74**. A limit too loose lets errors through.")],
               [("Até que longitude vai o Brasil, a oeste?", "How far west does Brazil go?"), ("`is_unique`, `-74` e `1` capital.", "`is_unique`, `-74` and `1` capital."), ("Idades: `pessoas[\"idade\"].between(0, 120).all()`.", "Ages: `people[\"age\"].between(0, 120).all()`.")],
               ("Quatro conferências verdes. O limite de -34 vale para o continente: numa lista nacional, com Fernando de Noronha (perto de -32,4), use -32.", "Four checks passed. The -34 limit holds for the mainland: in a national list, with Fernando de Noronha (near -32.4), use -32."), pecas=["is_unique", "-74", "1", "-34"], **MAIS),
        numero(("O `Geod` deu **250,0 km**; no seu mapa projetado deu **272,5 km**. Quantos **por cento** a mais?", "`Geod` gave **250.0 km**; your projected map gave **272.5 km**. How many **per cent** more?"), 9,
               [("Quanto passou, dividido pelo valor de referência.", "How much over, divided by the reference value."), ("22,5 ÷ 250.", "22.5 ÷ 250."), ("De 200 para 203: 3 ÷ 200 = 1,5%.", "From 200 to 203: 3 ÷ 200 = 1.5%.")],
               ("9%: o CRS não serve para medir ali. No Rio de Janeiro, a Web Mercator erra cerca de 8%.", "9%: the CRS is no good for measuring there. In Rio de Janeiro, Web Mercator is off by about 8%."), tol=.05, unidade=("%", "%")),
        escolha(("Todos os testes passaram. O resultado está certo?", "All tests passed. Is the result right?"), [
            op("Está livre dos erros que você testou; outros podem existir", "It is free of the errors you tested for; others may exist", "Por isso os testes vão escritos no atlas: quem lê vê o que foi conferido.", "That is why the tests go in the atlas: readers see what was checked.", True),
            op("Sim, com certeza: os testes existem para provar que está tudo certo", "Yes, for certain: tests exist to prove that everything is right", "Teste só vê o que você perguntou.", "A test only sees what you asked."),
            op("Não dá para saber nada", "Nothing can be known", "Dá: aqueles erros não estão lá.", "It can: those errors are not there.")],
            [("O teste sabe de um erro em que ninguém pensou?", "Does the test know of an error nobody thought of?"), ("Ele responde só ao que foi perguntado.", "It answers only what was asked."), ("Freio revisado não diz nada sobre o pneu.", "Checked brakes say nothing about the tyres.")],
            ("Teste reduz a dúvida e mostra o que foi conferido.", "Tests reduce doubt and show what was checked.")),
    ], ("Escreva `assert` para o que **precisa** ser verdade e confira a medida por **outro caminho**.", "Write `assert` for what **must** be true and check the measure **another way**.")),

    licao(("O bilhete para quem vem depois", "A note for whoever comes next"), 5, [
        ideia(("O README", "The README"), [
            ("Junto do mapa vai um **README**: a pergunta, os dados, o método, os testes, o resultado e as ressalvas. Quem ler deve conseguir refazer tudo sem falar com você.", "A **README** goes with the map: the question, the data, the method, the tests, the result and the caveats. A reader should be able to redo it all without talking to you.")],
            termo=(("Análise replicável", "Replicable analysis"), ("Análise que outra pessoa refaz, com o mesmo dado e o mesmo código, e chega ao mesmo resultado.", "An analysis someone else can redo, with the same data and code, reaching the same result."))),
        ideia(("Ressalva não é desculpa", "A caveat is not an excuse"), [
            ("Dizer “medi em linha reta, da sede” não enfraquece o trabalho. Mostra exatamente até onde ele vai.", "Saying “I measured in a straight line, from the seat” does not weaken the work. It shows exactly how far it goes.")], quem="siri"),
    ], [
        banca(("Em que parte do README entra cada frase?", "Which part of the README does each sentence belong to?"),
              {"tipo": "classificar", "categorias": [{"id": "d", "texto": P("Dados", "Data")}, {"id": "m", "texto": P("Método", "Method")}, {"id": "r", "texto": P("Ressalvas", "Caveats")}], "itens": [
                  {"texto": P("Baixado em 23/12/2026, licença MIT", "Downloaded 23 Dec 2026, MIT licence"), "certa": "d", "fb": P("É a certidão do arquivo.", "It is the file's birth certificate.")},
                  {"texto": P("Projetado para o UTM da capital do estado", "Projected to the UTM of the state capital"), "certa": "m", "fb": P("É um passo do que você fez.", "It is a step in what you did.")},
                  {"texto": P("A distância não considera estradas nem rios", "Distance ignores roads and rivers"), "certa": "r", "fb": P("Diz o que o resultado não cobre.", "It says what the result does not cover.")},
                  {"texto": P("O ponto é a sede; a zona rural não aparece", "The point is the seat; rural areas do not show"), "certa": "r", "fb": P("É um limite do que se pode concluir.", "It is a limit on what can be concluded.")}]},
              [("A frase fala do arquivo, do que você fez ou do que não dá para dizer?", "Is the sentence about the file, what you did, or what cannot be said?"), ("Arquivo: dados. Passos: método. Limites: ressalvas.", "File: data. Steps: method. Limits: caveats."), ("“Farinha comprada na feira”: dados. “Assar por 40 min”: método. “Contém glúten”: ressalva.", "“Flour from the market”: data. “Bake for 40 min”: method. “Contains gluten”: caveat.")],
              ("Dados, método e ressalvas: três perguntas de quem vem depois.", "Data, method and caveats: three questions from whoever comes next.")),
        codigo(("Faça o programa escrever a **ficha** do atlas, com os números saindo do cálculo e não da sua mão.", "Make the program write the atlas **card**, with numbers coming from the calculation and not from your hand."),
               LE + '''
sergipe = municipios[municipios["uf"] == ___]
pontos = gpd.GeoDataFrame(sergipe, geometry=gpd.points_from_xy(sergipe["lon"], sergipe["lat"]), crs=4326).to_crs(31984)
ponto_capital = pontos[pontos["capital"] == 1].geometry.iloc[0]
km = pontos.distance(ponto_capital) / 1000

limite_km = 100
longe = pontos[km ___ limite_km]

ficha = f"""«PERGUNTA|QUESTION»: «sedes a mais de|seats more than» {limite_km} km «de|from» Aracaju
«RESULTADO|RESULT»: {len(___)} «de|of» {len(pontos)}
«MÉTODO|METHOD»: «linha reta|straight line», EPSG:31984
«RESSALVA|CAVEAT»: «só a sede; sem estradas|seat only; no roads»"""
print(ficha)
imprimir(pontos, tinta="mar", nome="«Sedes|Seats»")
imprimir(longe, tinta="urucum", nome="«Mais de 100 km|Over 100 km»")''',
               LE + '''
sergipe = municipios[municipios["uf"] == "SE"]
pontos = gpd.GeoDataFrame(sergipe, geometry=gpd.points_from_xy(sergipe["lon"], sergipe["lat"]), crs=4326).to_crs(31984)
ponto_capital = pontos[pontos["capital"] == 1].geometry.iloc[0]
km = pontos.distance(ponto_capital) / 1000

limite_km = 100
longe = pontos[km > limite_km]

ficha = f"""«PERGUNTA|QUESTION»: «sedes a mais de|seats more than» {limite_km} km «de|from» Aracaju
«RESULTADO|RESULT»: {len(longe)} «de|of» {len(pontos)}
«MÉTODO|METHOD»: «linha reta|straight line», EPSG:31984
«RESSALVA|CAVEAT»: «só a sede; sem estradas|seat only; no roads»"""
print(ficha)
imprimir(pontos, tinta="mar", nome="«Sedes|Seats»")
imprimir(longe, tinta="urucum", nome="«Mais de 100 km|Over 100 km»")''',
               [('len(pontos) == 75', "Sergipe tem a sigla `\"SE\"` e 75 municípios.", "Sergipe's code is `\"SE\"`, with 75 municipalities."),
                ('len(longe) == 7', "São as sedes a **mais** de 100 km: sete.", "Seats **more** than 100 km away: seven."),
                ('"7" in ficha.split("\\n")[1] and "75" in ficha.split("\\n")[1]', "O resultado da ficha deve usar `len(longe)`.", "The card's result should use `len(far)`.")],
               [("De qual tabela sai o número do resultado?", "Which table does the result number come from?"), ("`\"SE\"`, `>` e `longe`.", "`\"SE\"`, `>` and `far`."), ("`f\"{len(barcos)} barcos no porto\"` se atualiza sozinho.", "`f\"{len(boats)} boats in port\"` updates itself.")],
               ("Mude o limite e a ficha muda junto. Nada digitado à mão.", "Change the limit and the card changes too. Nothing typed by hand."), pecas=['"SE"', ">", "<", "longe", "pontos"], **MAIS),
        escolha(("Qual texto fecha bem o atlas?", "Which text closes the atlas well?"), [
            op("“Vale para sedes municipais, em linha reta. Não mede tempo, estrada nem acesso a serviço. O próximo passo é usar a rede de estradas.”", "“This holds for municipal seats, in a straight line. It does not measure time, roads or access to services. The next step is to use the road network.”", "Diz até onde vai e o que faltaria fazer.", "It says how far it goes and what is still to be done.", True),
            op("“Pode conter erros.”", "“May contain errors.”", "Todo trabalho pode. Quais, e de que tamanho?", "Any work may. Which ones, and how large?"),
            op("“Resultado definitivo e completo: todas as sedes do estado foram medidas e conferidas, e não há mais nada a acrescentar.”", "“Final and complete result: every seat in the state was measured and checked, and there is nothing left to add.”", "Nenhum mapa é.", "No map ever is.")],
            [("A frase ajuda alguém a usar bem o mapa?", "Does the sentence help someone use the map well?"), ("Procure limites concretos.", "Look for concrete limits."), ("“Trilha medida na seca; na chuva o trecho 3 alaga.”", "“Trail measured in the dry season; stretch 3 floods when it rains.”")],
            ("Ressalva boa é específica e aponta o próximo passo.", "A good caveat is specific and points to the next step.")),
    ], ("README: **pergunta, dados, método, testes, resultado, ressalvas**. Número sai do código, não da mão.", "README: **question, data, method, tests, result, caveats**. Numbers come from the code, not from your hand.")),
]

_PROJ = LE + '''
# 1. sua escolha: AC, RJ, RN, RR ou SE, e um limite em km || 1. your choice: AC, RJ, RN, RR or SE, and a limit in km
sigla = ___
limite_km = ___
epsg = ___  # UTM da região || local UTM

# 2. pontos em graus, depois em metros || 2. points in degrees, then in metres
estado = municipios[municipios["uf"] == sigla]
pontos = gpd.GeoDataFrame(estado, geometry=gpd.points_from_xy(estado["lon"], estado["lat"]), crs=4326).to_crs(epsg)

# 3. distância até a capital, em km || 3. distance to the capital, in km
ponto_capital = pontos[pontos["capital"] == 1].geometry.iloc[0]
pontos["km"] = pontos.distance(ponto_capital) / ___
longe = pontos[pontos["km"] > limite_km]

print(len(longe), "«de|of»", len(pontos), "«sedes a mais de|seats more than»", limite_km, "km")
print("«mais distante|farthest»:", pontos.loc[pontos["km"].idxmax(), "nome"], round(pontos["km"].max()), "km")

# 4. o mapa do atlas || 4. the atlas map
imprimir(pontos, tinta="mar", nome="«Sedes municipais|Municipal seats»")
imprimir(longe, tinta="urucum", nome=f"«Mais de|Over» {limite_km} km «da capital|from the capital»")
imprimir(pontos[pontos["capital"] == 1], tinta="tinta", nome="Capital")'''


def _preenche(*vs):
    t = _PROJ
    for v in vs:
        t = t.replace("___", v, 1)
    return t


DESAFIO = licao(("Atlas de uma expedição", "Atlas of an expedition"), 20, [
    ideia(("A página é sua", "The page is yours"), [
        ("Escolha um dos cinco estados e responda: **quais sedes municipais ficam longe da capital?** Você decide o que é “longe” e qual CRS usar. Mais de uma resposta é aceita, desde que as contas se sustentem.", "Choose one of the five states and answer: **which municipal seats are far from the capital?** You decide what “far” means and which CRS to use. More than one answer is accepted, as long as the numbers hold up."),
        ("São quatro partes, com peso: **pergunta e fonte** 20, **validação** 25, **procedimento** 30, **mapa e leitura** 25. Com 75 o atlas sai da prensa, e você pode refazer quando quiser.", "There are four parts, with weights: **question and source** 20, **validation** 25, **procedure** 30, **map and reading** 25. At 75 the atlas leaves the press, and you can redo it whenever you like.")], quem="iara"),
], [
    escolha(("**Pergunta e fonte.** Qual registro abre bem o seu atlas?", "**Question and source.** Which record opens your atlas well?"), [
        op("“Quais sedes ficam a mais de X km da sede da capital, em linha reta? Dados: municipios-brasileiros, MIT, do IBGE, acesso em 23/12/2026, uma UF.”", "“Which seats are more than X km from the capital's seat, in a straight line? Data: municipios-brasileiros, MIT, from IBGE, accessed 23 Dec 2026, one state.”", "Lugar, medida, critério, fonte, licença, data e recorte.", "Place, measure, criterion, source, licence, date and subset.", True),
        op("“Quem está isolado no estado? Dados oficiais do IBGE, os mais confiáveis do país, baixados da internet este ano.”", "“Who is isolated in the state? Official IBGE data, the most reliable in the country, downloaded this year.”", "“Isolado” não tem medida, e a fonte está sem data nem licença.", "“Isolated” has no measure, and the source lacks a date and licence."),
        op("“Mapa das distâncias. Dados públicos.”", "“Distance map. Public data.”", "Não é pergunta, e ninguém acha o arquivo com isso.", "It is not a question, and nobody could find the file from that.")],
        [("Dá para medir? Dá para achar o mesmo arquivo?", "Can it be measured? Can the same file be found?"), ("Procure o critério em km e a licença.", "Look for the criterion in km and the licence."), ("“Quantas escolas a mais de 2 km do posto? Censo Escolar 2025, CC BY.”", "“How many schools over 2 km from the post? School Census 2025, CC BY.”")],
        ("A pergunta e a fonte já dizem como conferir.", "The question and the source already say how to check."), criterio="fonte"),
    banca(("**Validação.** Qual CRS usar para medir no estado do **Rio de Janeiro**? O `Geod` diz que a sede mais distante fica a 268 km.", "**Validation.** Which CRS should be used to measure in **Rio de Janeiro** state? `Geod` says the farthest seat is 268 km away."),
          {"tipo": "classificar", "categorias": [{"id": "s", "texto": P("Serve", "Suitable")}, {"id": "n", "texto": P("Não serve", "Not suitable")}], "itens": [
              {"texto": P("`31983` (UTM 23 Sul): 268 km", "`31983` (UTM 23 South): 268 km"), "certa": "s", "fb": P("Bate com o `Geod`.", "It matches `Geod`.")},
              {"texto": P("`3857` (Web Mercator): 290 km", "`3857` (Web Mercator): 290 km"), "certa": "n", "fb": P("Cerca de 8% a mais: cinco municípios entrariam na lista de “mais de 100 km” por engano.", "About 8% more: five municipalities would enter the “over 100 km” list by mistake.")},
              {"texto": P("`4326` (graus): 2,5", "`4326` (degrees): 2.5"), "certa": "n", "fb": P("Grau não é quilômetro.", "Degrees are not kilometres.")}]},
          [("Qual número bate com a segunda conta?", "Which number matches the second sum?"), ("Compare cada um com 268.", "Compare each with 268."), ("Balança 1: 10,1 kg; balança 2: 11,4 kg; peso padrão: 10 kg. Fique com a primeira.", "Scale 1: 10.1 kg; scale 2: 11.4 kg; standard weight: 10 kg. Keep the first.")],
          ("O CRS se prova com número, não com costume.", "A CRS is proved with numbers, not habit."), criterio="validacao"),
    codigo(("**Procedimento.** Monte a sua página. UTM de cada estado: AC `31979`, RJ `31983`, RN `31985`, RR `31974`, SE `31984`.", "**Procedure.** Build your page. UTM for each state: AC `31979`, RJ `31983`, RN `31985`, RR `31974`, SE `31984`."),
           _PROJ, _preenche('"RN"', "200", "31985", "1000"),
           [('sigla in ("AC", "RJ", "RN", "RR", "SE") and len(pontos) == len(municipios[municipios["uf"] == sigla]) > 0', "Escolha uma das cinco siglas do arquivo, entre aspas.", "Choose one of the file's five state codes, in quotes."),
            ('not pontos.crs.is_geographic', "O CRS ainda está em graus. Use o UTM do seu estado.", "The CRS is still in degrees. Use your state's UTM."),
            ('pontos["km"].max() < 1000 and pontos["km"].max() > 1', "Os números não parecem quilômetros. O UTM devolve metros: divida por 1000.", "These numbers do not look like kilometres. UTM gives metres: divide by 1000."),
            ('(lambda _g, _c: max(abs(_k / (_g.inv(_a, _b, float(_c["lon"]), float(_c["lat"]))[2] / 1000) - 1) for _k, _a, _b in zip(pontos["km"], estado["lon"], estado["lat"]) if _k > 1) < .007)(__import__("pyproj").Geod(ellps="GRS80"), estado[estado["capital"] == 1].iloc[0])', "Medi de novo com o `Geod`, sobre a Terra curva, e deu diferente. Esse CRS não é o da região: confira a lista.", "I measured again with `Geod`, on the curved Earth, and got something different. This CRS is not the local one: check the list."),
            ('0 < len(longe) < len(pontos) and len(longe) == int((pontos["km"] > limite_km).sum())', "Com esse limite ficou todo mundo ou ninguém. Escolha um que separe os municípios.", "With this limit it is everyone or no one. Choose one that separates the municipalities."),
            ('len(_camadas) >= 2 and len(_camadas[1]["feicoes"]) == len(longe)', "O mapa precisa mostrar as sedes distantes por cima.", "The map must show the distant seats on top.")],
           [("Qual estado você quer imprimir?", "Which state do you want to print?"), ("Sigla entre aspas, limite entre 50 e 300, o UTM da lista, e metros viram km dividindo por `1000`.", "Code in quotes, a limit between 50 and 300, the UTM from the list, and metres become km dividing by `1000`."), ("Para Sergipe: `\"SE\"`, `100`, `31984`, `1000`.", "For Sergipe: `\"SE\"`, `100`, `31984`, `1000`.")],
           ("Medi pelo outro caminho e bateu. É a sua página.", "I measured the other way and it matches. This page is yours."), criterio="procedimento", exporta=True, pecas=['"RN"', '"RJ"', '"AC"', '"RR"', '"SE"', "200", "100", "1000"], **MAIS),
    escolha(("**Mapa e leitura.** Qual legenda vai embaixo do seu mapa?", "**Map and reading.** Which caption goes under your map?"), [
        op("“Em vermelho, sedes acima do limite em linha reta até a capital. O ponto é a sede: a zona rural, as estradas e o tempo de viagem não aparecem.”", "“In red, seats beyond the straight-line limit to the capital. The point is the seat: rural areas, roads and travel time are not shown.”", "Diz o que a cor quer dizer e o que o mapa não vê.", "It says what the colour means and what the map does not see.", True),
        op("“Em vermelho, os municípios sem acesso à capital: quem mora neles está isolado e não consegue chegar a um hospital.”", "“In red, municipalities with no access to the capital: people there are isolated and cannot reach a hospital.”", "Longe não é sem acesso. O mapa só mediu distância.", "Far is not without access. The map only measured distance."),
        op("“Em vermelho, os municípios mais pobres.”", "“In red, the poorest municipalities.”", "Não há nenhum dado de renda aqui.", "There is no income data here.")],
        [("O que a cor vermelha mede no seu mapa?", "What does red measure on your map?"), ("Distância da sede, em linha reta.", "Distance from the seat, in a straight line."), ("“Em azul, praças com mais de 1 ha; não diz se estão cuidadas.”", "“In blue, squares over 1 ha; it does not say whether they are well kept.”")],
        ("Legenda honesta: o que a cor é, e o que ela não é.", "An honest caption: what the colour is, and what it is not."), criterio="leitura"),
], ("O atlas é seu: **pergunta, dado, teste, mapa e ressalva**. Mude o estado e ele vira outra página.", "The atlas is yours: **question, data, test, map and caveat**. Change the state and it becomes another page."), quem="iara")
DESAFIO["projeto"] = True
DESAFIO["entrega"] = P("A última página saiu da prensa com a sua assinatura no método.", "The last page left the press with your signature on the method.")
