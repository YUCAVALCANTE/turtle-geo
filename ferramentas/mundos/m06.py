"""Mundo 06 · Crossing: predicados, buffers, junção espacial, duplicatas e "O posto de saúde"."""
from base import P, arq, banca, cam, codigo, escolha, forma, geojson, ideia, licao, numero, op, ponto

from .lugares import COMUNIDADES, JANELA, PARTES, SERVICOS

MUNDO = {"numero": "06", "nome": "Crossing", "lugar": "posto", "titulo": P("O posto de saúde", "The health post"),
         "abertura": P("Uma camada responde pouco. Cruze duas, e o mapa começa a responder quem está perto de quê.", "One layer answers little. Cross two, and the map starts to answer who is near what."),
         "competencia": P("Junção espacial, predicados, buffers e duplicatas", "Spatial joins, predicates, buffers and duplicates")}
ENS = {"base": "enseada", "janela": JANELA}
GP = ("geopandas",)
FONTE = P("cenário inventado da Enseada do Cordel, versão de dezembro de 2026, CC BY-NC-SA.", "invented scenario of Enseada do Cordel, December 2026 version, CC BY-NC-SA.")
SAUDE = [s for s in SERVICOS if s[3] == "saude"]
_com = lambda cs: geojson([({"type": "Point", "coordinates": [lo, la]}, {"codigo": c, "nome": n, "pessoas": p}) for c, n, p, la, lo in cs], "EPSG:4326")
FC = _com(COMUNIDADES)
FP = geojson([({"type": "Point", "coordinates": [s[7], s[6]]}, {"posto": P(s[1], s[2])}) for s in SAUDE], "EPSG:4326")
FL = geojson([({"type": "Polygon", "coordinates": [[list(p) for p in [*a, a[0]]]]}, {"parte": n}) for n, (_, a) in PARTES.items()], "EPSG:4326")
# na missão, o cadastro veio com linhas repetidas: Enseada três vezes, Barra Nova duas
_c = {c[0]: c for c in COMUNIDADES}
FREP = _com([*COMUNIDADES[:3], _c["C03"], *COMUNIDADES[3:7], _c["C02"], *COMUNIDADES[7:], _c["C03"]])
QUAD = [[-35.70, -5.44], [-35.38, -5.44], [-35.38, -5.20], [-35.70, -5.20], [-35.70, -5.44]]

LICOES = [
    licao(("Perguntas entre formas", "Questions between shapes"), 5, [
        ideia(("Sim ou não", "Yes or no"), [
            ("Um **predicado** é uma pergunta sobre duas formas que se responde com sim ou não. A vila está dentro do município? O rio cruza a estrada?", "A **predicate** is a yes or no question about two shapes. Is the village inside the municipality? Does the river cross the road?")],
            termo=(("Predicado espacial", "Spatial predicate"), ("Pergunta de sim ou não sobre a posição de duas formas: dentro, toca, cruza.", "A yes or no question about the position of two shapes: within, touches, crosses."))),
        ideia(("Os quatro mais usados", "The four most used"), [
            ("`within`: está dentro de. `contains`: contém. `intersects`: tem qualquer ponto em comum. `touches`: encosta só na borda.", "`within`: is inside. `contains`: has inside. `intersects`: shares any point. `touches`: meets only at the edge."),
            ("`within` e `contains` são a mesma pergunta vista dos dois lados: a vila está dentro da região, a região contém a vila.", "`within` and `contains` are the same question from both sides: the village is within the region, the region contains the village.")], quem="siri",
            trecho=P("vila.within(regiao)\nregiao.contains(vila)", "village.within(region)\nregion.contains(village)")),
    ], [
        banca(("Que predicado responde a cada pergunta?", "Which predicate answers each question?"),
              {"tipo": "classificar", "categorias": [{"id": "w", "texto": P("within", "within")}, {"id": "i", "texto": P("intersects", "intersects")}, {"id": "t", "texto": P("touches", "touches")}], "itens": [
                  {"texto": P("A escola fica **dentro** do município?", "Is the school **inside** the municipality?"), "certa": "w", "fb": P("Um ponto que está dentro de uma área: `within`.", "A point inside an area: `within`.")},
                  {"texto": P("A estrada passa **em qualquer parte** da reserva?", "Does the road pass through **any part** of the reserve?"), "certa": "i", "fb": P("A estrada pode entrar e sair. Basta um ponto em comum.", "The road may enter and leave. One shared point is enough.")},
                  {"texto": P("Que municípios são **vizinhos de cerca**, sem se sobrepor?", "Which municipalities **share a fence** without overlapping?"), "certa": "t", "fb": P("Encostar só pela borda é `touches`.", "Meeting only at the edge is `touches`.")},
                  {"texto": P("O açude está **inteiro** na fazenda?", "Is the pond **wholly** on the farm?"), "certa": "w", "fb": P("“Inteiro” pede `within`. Com `intersects`, um pedacinho bastaria.", "“Wholly” calls for `within`. With `intersects`, a sliver would do.")}]},
              [("A pergunta pede tudo, um pedaço ou só a borda?", "Does the question ask for all, a part or just the edge?"), ("Tudo: `within`. Um pedaço: `intersects`. Só a borda: `touches`.", "All: `within`. A part: `intersects`. Just the edge: `touches`."), ("“O barco está todo dentro da garagem?” é `within`.", "“Is the whole boat inside the shed?” is `within`.")],
              ("Tudo, um pedaço ou só a borda: cada pergunta tem seu predicado.", "All, a part or just the edge: each question has its predicate.")),
        codigo(("Quais comunidades ficam **dentro** da região Lagoa Seca?", "Which communities are **inside** the Lagoa Seca region?"),
               '''import geopandas as gpd

comunidades = gpd.read_file("comunidades.geojson")
partes = gpd.read_file("partes.geojson")

regiao = partes[partes["parte"] == "Lagoa Seca"].geometry.iloc[0]
dentro = comunidades[comunidades.___(regiao)]

print(dentro["nome"].tolist())
imprimir(partes, tinta="areia", nome="«Regiões|Regions»")
imprimir(comunidades, tinta="mar", nome="«Comunidades|Communities»")
imprimir(___, tinta="urucum", nome="«Dentro da Lagoa Seca|Inside Lagoa Seca»")''',
               '''import geopandas as gpd

comunidades = gpd.read_file("comunidades.geojson")
partes = gpd.read_file("partes.geojson")

regiao = partes[partes["parte"] == "Lagoa Seca"].geometry.iloc[0]
dentro = comunidades[comunidades.within(regiao)]

print(dentro["nome"].tolist())
imprimir(partes, tinta="areia", nome="«Regiões|Regions»")
imprimir(comunidades, tinta="mar", nome="«Comunidades|Communities»")
imprimir(dentro, tinta="urucum", nome="«Dentro da Lagoa Seca|Inside Lagoa Seca»")''',
               [('len(dentro) > 0', "Ninguém passou. Um ponto não contém uma região: a pergunta é ao contrário, `within`.", "Nobody passed. A point does not contain a region: ask it the other way, `within`."),
                ('sorted(dentro["codigo"]) == ["C06", "C07", "C09", "C11"]', "São quatro comunidades: C06, C07, C09 e C11.", "There are four communities: C06, C07, C09 and C11."),
                ('len(_camadas) == 3 and len(_camadas[-1]["feicoes"]) == 4', "Imprima `dentro` por cima, em urucum.", "Stamp `inside` on top, in annatto.")],
               [("A comunidade está na região, ou a região está na comunidade?", "Is the community in the region, or the region in the community?"), ("`comunidades.within(regiao)` pergunta a cada ponto se ele está dentro.", "`communities.within(region)` asks each point whether it is inside."), ("Barcos na baía: `barcos[barcos.within(baia)]`.", "Boats in the bay: `boats[boats.within(bay)]`.")],
               ("Quatro comunidades na Lagoa Seca.", "Four communities in Lagoa Seca."), pacotes=GP, pecas=["within", "contains", "touches", "dentro"], arquivos=arq(comunidades=FC, partes=FL), painel=ENS, fonte=FONTE),
        escolha(("Uma vila fica **exatamente em cima** da linha entre dois municípios. O que `within` responde?", "A village sits **exactly on** the line between two municipalities. What does `within` answer?"), [
            op("Falso para os dois: a borda não conta como dentro", "False for both: the edge does not count as inside", "Por isso a vila some da contagem se ninguém conferir.", "That is why the village drops out of the count unless someone checks.", True),
            op("Verdadeiro para os dois: a linha pertence aos dois municípios", "True for both: the line belongs to both municipalities", "Esse seria o `intersects`, que aceita a borda.", "That would be `intersects`, which accepts the edge."),
            op("Verdadeiro para o maior", "True for the larger one", "Tamanho não entra na pergunta.", "Size is not part of the question.")],
            [("Dentro inclui a parede da casa?", "Does inside include the wall of the house?"), ("`within` pede um ponto no interior, não só na borda.", "`within` needs a point in the interior, not just on the edge."), ("Quem está parado na soleira não está dentro da sala nem do corredor.", "Someone standing on the threshold is in neither the room nor the hall.")],
            ("Ponto na borda some com `within` e se repete com `intersects`. Confira a soma.", "A point on the edge vanishes with `within` and repeats with `intersects`. Check the total.")),
    ], ("`within`: dentro. `intersects`: qualquer contato. `touches`: só a borda. **Ponto na linha merece conferência.**", "`within`: inside. `intersects`: any contact. `touches`: edge only. **A point on the line deserves a check.**")),

    licao(("O alcance do posto", "How far the post reaches"), 5, [
        ideia(("Buffer: a mancha em volta", "Buffer: the patch around"), [
            ("Um **buffer** é a área até certa distância de uma forma. Em volta de um ponto, vira um círculo; em volta de um rio, uma faixa.", "A **buffer** is the area within a certain distance of a shape. Around a point it is a circle; around a river, a strip.")],
            termo=(("Buffer", "Buffer"), ("Área formada por tudo o que está até uma distância escolhida de uma forma.", "The area made of everything within a chosen distance of a shape."))),
        ideia(("Primeiro metros, depois buffer", "Metres first, then buffer"), [
            ("O `buffer` usa a unidade do CRS. Em 4326, `buffer(6000)` quer dizer 6.000 **graus**: a mancha cobriria o planeta. Converta para UTM antes.", "`buffer` uses the CRS unit. In 4326, `buffer(6000)` means 6,000 **degrees**: the patch would cover the planet. Convert to UTM first.")], quem="iara",
            trecho=P("alcance = postos.to_crs(31985).buffer(6000)", "reach = posts.to_crs(31985).buffer(6000)")),
    ], [
        banca(("O posto da Enseada quer alcançar **Riacho Fundo**, mas a equipe só dá conta de **duas** comunidades. Ache o raio.", "The Enseada post wants to reach **Riacho Fundo**, but the team can only cover **two** communities. Find the radius."),
              {"tipo": "raio", "mapa": ENS, "centros": [{"lat": -5.300, "lon": -35.495}], "pontos": [{"lat": la, "lon": lo, "nome": n} for _, n, _, la, lo in COMUNIDADES],
               "min": 1, "max": 24, "passo": .5, "inicial": 5, "certo": [8.5, 17.5],
               "ok": P("Enseada e Riacho Fundo dentro, o resto fora. De 8,5 a 17,5 km a resposta é a mesma.", "Enseada and Riacho Fundo inside, the rest outside. From 8.5 to 17.5 km the answer is the same."),
               "pouco": P("Riacho Fundo ainda ficou de fora. Aumente o raio.", "Riacho Fundo is still outside. Increase the radius."), "muito": P("Entrou comunidade demais para a equipe. Diminua.", "Too many communities for the team. Reduce it.")},
              [("Quem é o segundo mais próximo do posto?", "Who is second closest to the post?"), ("Riacho Fundo está a uns 8,5 km.", "Riacho Fundo is about 8.5 km away."), ("Se a segunda casa está a 40 m e a terceira a 90 m, qualquer raio entre os dois pega duas.", "If the second house is 40 m away and the third 90 m, any radius in between catches two.")],
              ("O raio é uma decisão, e o resultado depende dela. Declare sempre.", "The radius is a decision, and the result depends on it. Always state it.")),
        codigo(("Desenhe o alcance de **6 km** em volta de cada posto. O arquivo vem em graus.", "Draw the **6 km** reach around each post. The file comes in degrees."),
               '''import geopandas as gpd

postos = gpd.read_file("postos.geojson")
print("«unidade do arquivo|file unit»:", postos.crs.axis_info[0].unit_name)

metros = postos.to_crs(___)
alcance = metros.buffer(___)

print("«área de cada mancha, km²|area of each patch, km²»:", round(alcance.area.iloc[0] / 1e6, 1))
imprimir(alcance, tinta="sol", nome="«Até 6 km|Within 6 km»")
imprimir(postos, tinta="tinta", nome="«Postos|Posts»")''',
               '''import geopandas as gpd

postos = gpd.read_file("postos.geojson")
print("«unidade do arquivo|file unit»:", postos.crs.axis_info[0].unit_name)

metros = postos.to_crs(31985)
alcance = metros.buffer(6000)

print("«área de cada mancha, km²|area of each patch, km²»:", round(alcance.area.iloc[0] / 1e6, 1))
imprimir(alcance, tinta="sol", nome="«Até 6 km|Within 6 km»")
imprimir(postos, tinta="tinta", nome="«Postos|Posts»")''',
               [('not alcance.crs.is_geographic', "O buffer ainda está em graus. Converta para o UTM da região, `31985`.", "The buffer is still in degrees. Convert to the local UTM, `31985`."),
                ('alcance.area.iloc[0] > 1000', "Uma mancha minúscula: `6` são 6 metros. Escreva 6 km em metros.", "A tiny patch: `6` means 6 metres. Write 6 km in metres."),
                ('alcance.crs.to_epsg() == 31985', "3857 também usa metros, mas esticados. Para medir aqui, use 31985.", "3857 also uses metres, but stretched ones. To measure here, use 31985."),
                ('_perto(alcance.area.iloc[0], 112900000, .01)', "Um círculo de 6 km tem perto de 113 km².", "A 6 km circle has about 113 km².")],
               [("Em que unidade está o número dentro do `buffer`?", "What unit is the number inside `buffer` in?"), ("Zona 25 Sul é `31985`; 6 km são `6000` metros.", "Zone 25 South is `31985`; 6 km is `6000` metres."), ("500 m em volta de escolas: `escolas.to_crs(31985).buffer(500)`.", "500 m around schools: `schools.to_crs(31985).buffer(500)`.")],
               ("Sete manchas de 113 km², medidas em metros de verdade.", "Seven patches of 113 km², measured in real metres."), pacotes=GP, pecas=["31985", "3857", "6000", "6"], arquivos=arq(postos=FP), painel=ENS, fonte=FONTE),
        escolha(("Uma casa está a 5 km do posto em linha reta, dentro do círculo, mas do outro lado de um rio sem ponte. Ela está “atendida”?", "A house is 5 km from the post in a straight line, inside the circle, but across a river with no bridge. Is it “served”?"), [
            op("O mapa só garante que ela está perto; chegar é outra pergunta", "The map only guarantees it is close; getting there is another question", "Proximidade em linha reta não é tempo de viagem.", "Straight-line closeness is not travel time.", True),
            op("Sim: quem está dentro do círculo de 5 km consegue chegar ao posto", "Yes: anyone inside the 5 km circle is always able to get to the health post", "O círculo não sabe do rio.", "The circle does not know about the river."),
            op("Não, toda casa perto de rio fica fora", "No, every house near a river is out", "Nem toda. Depende do caminho até lá.", "Not all. It depends on the way there.")],
            [("O círculo sabe por onde as pessoas andam?", "Does the circle know where people walk?"), ("Ele mede linha reta e só.", "It measures a straight line and nothing else."), ("Dois prédios separados por uma avenida sem passarela: 30 m no mapa, 15 minutos a pé.", "Two buildings split by a motorway with no footbridge: 30 m on the map, 15 minutes on foot.")],
            ("Escreva “até 6 km em linha reta”, nunca “atendida”.", "Write “within 6 km in a straight line”, never “served”.")),
    ], ("Buffer é **distância em linha reta**, na unidade do CRS. Converta para metros antes e diga o raio usado.", "A buffer is **straight-line distance**, in the CRS unit. Convert to metres first and state the radius.")),

    licao(("Costurar duas camadas", "Stitching two layers"), 6, [
        ideia(("Junção espacial", "Spatial join"), [
            ("O `sjoin` cola duas tabelas usando a posição. Cada comunidade ganha as colunas da região em que ela está, sem que ninguém tenha escrito isso no arquivo.", "`sjoin` glues two tables by position. Each community gains the columns of the region it is in, without anyone having written that in the file.")],
            trecho=P('juntos = gpd.sjoin(comunidades, partes, predicate="within")', 'joined = gpd.sjoin(communities, parts, predicate="within")'),
            termo=(("Junção espacial", "Spatial join"), ("Unir duas tabelas pela posição das formas, e não por uma coluna em comum.", "Joining two tables by the position of their shapes, not by a shared column."))),
        ideia(("Quem fica de fora", "Who gets left out"), [
            ("Por padrão, linha sem par **some**. Com `how=\"left\"`, todas as linhas da primeira tabela ficam, e quem não achou par aparece com NaN.", "By default, a row with no match **vanishes**. With `how=\"left\"`, every row of the first table stays, and those without a match show NaN.")], quem="siri"),
    ], [
        codigo(("Descubra a região de cada comunidade e some as **pessoas** por região.", "Find each community's region and add up the **people** per region."),
               '''import geopandas as gpd

comunidades = gpd.read_file("comunidades.geojson")
partes = gpd.read_file("partes.geojson")

juntos = gpd.___(comunidades, partes, how="left", predicate=___)
resumo = juntos.groupby("parte")[___].sum()

print(resumo.to_string())
print("«total confere?|does the total match?»", resumo.sum() == comunidades["pessoas"].sum())
imprimir(partes, tinta="areia", nome="«Regiões|Regions»")
imprimir(juntos, tinta="mata", nome="«Pessoas|People»", coluna="pessoas")''',
               '''import geopandas as gpd

comunidades = gpd.read_file("comunidades.geojson")
partes = gpd.read_file("partes.geojson")

juntos = gpd.sjoin(comunidades, partes, how="left", predicate="within")
resumo = juntos.groupby("parte")["pessoas"].sum()

print(resumo.to_string())
print("«total confere?|does the total match?»", resumo.sum() == comunidades["pessoas"].sum())
imprimir(partes, tinta="areia", nome="«Regiões|Regions»")
imprimir(juntos, tinta="mata", nome="«Pessoas|People»", coluna="pessoas")''',
               [('len(juntos) == 12', "Cada comunidade deve aparecer uma vez: são 12 linhas.", "Each community must appear once: 12 rows."),
                ('juntos["parte"].notna().all()', "Nenhum par foi achado. Um ponto está **dentro** da região: `\"within\"`.", "No match was found. A point is **within** the region: `\"within\"`."),
                ('_perto(resumo.sum(), 5515, .0001)', "Some a coluna `pessoas`; o total é 5.515.", "Add the `people` column; the total is 5,515.")],
               [("Qual função une tabelas pela posição?", "Which function joins tables by position?"), ("`sjoin`, com o predicado `\"within\"`, e a soma é de `\"pessoas\"`.", "`sjoin`, with the predicate `\"within\"`, and the sum is of `\"people\"`."), ("Árvores por praça: `gpd.sjoin(arvores, pracas, predicate=\"within\").groupby(\"praca\").size()`.", "Trees per square: `gpd.sjoin(trees, squares, predicate=\"within\").groupby(\"square\").size()`.")],
               ("Nenhuma pessoa se perdeu na costura: 5.515 antes e depois.", "Nobody was lost in the stitching: 5,515 before and after."), pacotes=GP, pecas=["sjoin", '"within"', '"contains"', '"pessoas"'], arquivos=arq(comunidades=FC, partes=FL), painel=ENS, fonte=FONTE),
        numero(("Eram 40 escolas. Depois do `sjoin` com os municípios, sem `how=\"left\"`, sobraram 37 linhas, uma por escola. Quantas escolas **caíram fora** de todos os municípios?", "There were 40 schools. After `sjoin` with the municipalities, without `how=\"left\"`, 37 rows remained, one per school. How many schools **fell outside** every municipality?"), 3,
               [("O que acontece com quem não acha par?", "What happens to those without a match?"), ("40 − 37.", "40 − 37."), ("25 barcos viram 24 linhas: um estava fora de qualquer porto.", "25 boats become 24 rows: one was outside any port.")],
               ("Três sumiram sem aviso. Com `how=\"left\"` elas apareceriam com NaN.", "Three vanished without warning. With `how=\"left\"` they would show up with NaN.")),
        escolha(("As comunidades estão em 4326 e as regiões em 31985. O que fazer antes do `sjoin`?", "The communities are in 4326 and the regions in 31985. What must be done before `sjoin`?"), [
            op("Levar uma delas para o CRS da outra com `to_crs`", "Take one of them to the other's CRS with `to_crs`", "As duas precisam estar na mesma folha.", "Both must be on the same sheet.", True),
            op("Usar `set_crs` para as duas ficarem com o mesmo nome de CRS", "Use `set_crs` so that both layers carry the same CRS name", "Só trocaria a etiqueta. Os números continuariam em graus.", "That only swaps the label. The numbers would still be degrees."),
            op("Nada, o `sjoin` converte sozinho", "Nothing, `sjoin` converts by itself", "Ele avisa que os CRS são diferentes, mas não converte.", "It warns that the CRSs differ, but does not convert.")],
            [("Graus e metros podem ser comparados?", "Can degrees and metres be compared?"), ("`set_crs` cola etiqueta, `to_crs` converte.", "`set_crs` sticks a label, `to_crs` converts."), ("Antes de somar reais com dólares, converta um deles.", "Before adding reais and dollars, convert one of them.")],
            ("Mesmo CRS primeiro, junção depois.", "Same CRS first, join after.")),
    ], ("`sjoin` une pela posição. Confira **antes e depois**: mesmo CRS, mesmas linhas, mesma soma.", "`sjoin` joins by position. Check **before and after**: same CRS, same rows, same sum.")),

    licao(("Contado duas vezes", "Counted twice"), 5, [
        ideia(("Duas manchas, uma vila", "Two patches, one village"), [
            ("Com alcance de 12 km, Serrote cai na mancha de **dois** postos. O `sjoin` devolve uma linha para cada par, então Serrote aparece duas vezes. Somar as pessoas dessa tabela conta os mesmos moradores em dobro.", "With a 12 km reach, Serrote falls in the patch of **two** posts. `sjoin` returns one row per pair, so Serrote appears twice. Adding up people in that table counts the same residents double.")]),
        ideia(("Uma linha por identificador", "One row per identifier"), [
            ("`drop_duplicates(\"codigo\")` fica com a primeira linha de cada código. Use o **identificador**, não o nome: duas vilas podem ter o mesmo nome.", "`drop_duplicates(\"code\")` keeps the first row of each code. Use the **identifier**, not the name: two villages may share a name.")], quem="siri",
            trecho=P('unicas = juntos.drop_duplicates("codigo")', 'unique_ones = joined.drop_duplicates("code")'),
            termo=(("Duplicata", "Duplicate"), ("A mesma coisa do mundo em mais de uma linha. Infla contagens e somas.", "The same real thing in more than one row. It inflates counts and sums."))),
    ], [
        numero(("Um `sjoin` com três postos deu 14 linhas. Dez comunidades aparecem uma vez, e as outras se repetem **duas vezes** cada. Quantas comunidades diferentes há?", "An `sjoin` with three posts gave 14 rows. Ten communities appear once, and the others appear **twice** each. How many different communities are there?"), 12,
               [("Quantas linhas sobram depois das dez que aparecem uma vez?", "How many rows remain after the ten that appear once?"), ("4 linhas, duas para cada: 2 comunidades.", "4 rows, two each: 2 communities."), ("9 linhas, 5 únicas e o resto em dobro: 5 + 2 = 7.", "9 rows, 5 single and the rest doubled: 5 + 2 = 7.")],
               ("10 + 2 = 12 comunidades em 14 linhas.", "10 + 2 = 12 communities in 14 rows."), erros=[(14, "Esse é o número de linhas, com as repetidas.", "That is the number of rows, repeats included."), (10, "Faltaram as que se repetem.", "The repeated ones are missing.")]),
        codigo(("Com alcance de **12 km**, conte as pessoas sem repetir ninguém.", "With a **12 km** reach, count people without repeating anyone."),
               '''import geopandas as gpd

comunidades = gpd.read_file("comunidades.geojson").to_crs(31985)
postos = gpd.read_file("postos.geojson").to_crs(31985)

alcance = postos.copy()
alcance["geometry"] = postos.buffer(12000)

juntos = gpd.sjoin(comunidades, alcance, predicate="within")
unicas = juntos.___("codigo")

print("«linhas|rows»:", len(juntos), "«comunidades|communities»:", len(unicas))
print("«pessoas com repetição|people with repeats»:", juntos["pessoas"].sum())
print("«pessoas de verdade|actual people»:", ___["pessoas"].sum())
imprimir(alcance, tinta="sol", nome="«Até 12 km|Within 12 km»")
imprimir(unicas, tinta="mata", nome="«Dentro|Inside»")''',
               '''import geopandas as gpd

comunidades = gpd.read_file("comunidades.geojson").to_crs(31985)
postos = gpd.read_file("postos.geojson").to_crs(31985)

alcance = postos.copy()
alcance["geometry"] = postos.buffer(12000)

juntos = gpd.sjoin(comunidades, alcance, predicate="within")
unicas = juntos.drop_duplicates("codigo")

print("«linhas|rows»:", len(juntos), "«comunidades|communities»:", len(unicas))
print("«pessoas com repetição|people with repeats»:", juntos["pessoas"].sum())
print("«pessoas de verdade|actual people»:", unicas["pessoas"].sum())
imprimir(alcance, tinta="sol", nome="«Até 12 km|Within 12 km»")
imprimir(unicas, tinta="mata", nome="«Dentro|Inside»")''',
               [('len(unicas) == 9', "Devem sobrar 9 comunidades: uma linha por código.", "9 communities should remain: one row per code."),
                ('"4585" in _saida', "A soma final é a de `unicas`, não a de `juntos`.", "The final sum is of `unique_ones`, not of `joined`.")],
               [("Qual método tira as linhas repetidas?", "Which method removes repeated rows?"), ("`drop_duplicates`, e a última soma usa `unicas`.", "`drop_duplicates`, and the last sum uses `unique_ones`."), ("Clientes que compraram duas vezes: `vendas.drop_duplicates(\"cliente\")`.", "Customers who bought twice: `sales.drop_duplicates(\"customer\")`.")],
               ("Eram 4.990 com repetição e 4.585 sem: 405 pessoas contadas em dobro.", "4,990 with repeats and 4,585 without: 405 people counted twice."), pacotes=GP, pecas=["drop_duplicates", "unicas", "juntos"], arquivos=arq(comunidades=FC, postos=FP), painel=ENS, fonte=FONTE),
        escolha(("Agora a pergunta é “quantas comunidades **cada posto** alcança?”. Deve-se tirar as repetidas?", "Now the question is “how many communities does **each post** reach?”. Should repeats be removed?"), [
            op("Não: Serrote conta para os dois postos, porque os dois a alcançam", "No: Serrote counts for both posts, because both reach it", "A linha repetida aqui é um par de verdade. Só não some os postos para achar o total.", "The repeated row is a real pair here. Just do not add the posts to get a total.", True),
            op("Sim: repetição é sempre erro e faz a soma passar do total de comunidades", "Yes: repeats are always a mistake and push the sum past the total", "Tirando, um dos postos perderia Serrote sem motivo.", "Removing them would take Serrote from one post for no reason."),
            op("Tanto faz", "It makes no difference", "Muda a contagem de um dos postos.", "It changes one post's count.")],
            [("Uma linha dessa tabela representa o quê?", "What does one row of this table represent?"), ("Um par: comunidade e posto. A pergunta é sobre pares ou sobre comunidades?", "A pair: community and post. Is the question about pairs or communities?"), ("Um aluno em dois clubes conta uma vez na escola e uma vez em cada clube.", "A pupil in two clubs counts once in the school and once in each club.")],
            ("Pergunte o que uma linha representa. A resposta decide se a repetição é erro.", "Ask what one row represents. The answer decides whether a repeat is a mistake.")),
    ], ("Depois do `sjoin`, compare **linhas** com **códigos únicos**. Para contar gente, uma linha por código.", "After `sjoin`, compare **rows** with **unique codes**. To count people, one row per code.")),
]

DESAFIO = licao(("Quem está longe do posto?", "Who is far from the post?"), 12, [
    ideia(("Dois mapas errados e convincentes", "Two wrong and convincing maps"), [
        ("O primeiro mapa usou graus e chamou de quilômetros: deu que todo mundo está perto. O segundo contou o cadastro com linhas repetidas: deu mais gente do que mora na enseada.", "The first map used degrees and called them kilometres: it said everyone is close. The second counted the register with repeated rows: it found more people than live in the cove."),
        ("Refaça a conta com 6 km, em metros, uma linha por comunidade. Depois diga **quem ficou longe**.", "Redo the sum with 6 km, in metres, one row per community. Then say **who is far away**.")], quem="iara"),
], [
    codigo(("Ache as comunidades a **mais de 6 km** de qualquer posto e some as pessoas. O cadastro veio com linhas repetidas.", "Find the communities **more than 6 km** from any post and add up the people. The register came with repeated rows."),
           '''import geopandas as gpd

comunidades = gpd.read_file("comunidades.geojson")
postos = gpd.read_file("postos.geojson")
print("«linhas no cadastro|rows in the register»:", len(comunidades))

# 1. uma linha por comunidade, e tudo em metros || 1. one row per community, and everything in metres
comunidades = comunidades.___("codigo").to_crs(31985)
alcance = postos.to_crs(___)
alcance["geometry"] = alcance.buffer(___)

# 2. quem está dentro de alguma mancha? || 2. who is inside some patch?
juntos = gpd.sjoin(comunidades, alcance, predicate="within")
longe = comunidades[~comunidades["codigo"].isin(juntos["codigo"])]

print("«longe|far»:", longe["nome"].tolist())
print("«pessoas longe|people far away»:", longe["pessoas"].sum(), "«de|of»", comunidades["pessoas"].sum())
imprimir(alcance, tinta="sol", nome="«Até 6 km, linha reta|Within 6 km, straight line»")
imprimir(postos.geometry, tinta="tinta", nome="«Postos|Posts»")
imprimir(juntos, tinta="mata", nome="«Perto|Near»")
imprimir(longe, tinta="urucum", nome="«Longe|Far»")''',
           '''import geopandas as gpd

comunidades = gpd.read_file("comunidades.geojson")
postos = gpd.read_file("postos.geojson")
print("«linhas no cadastro|rows in the register»:", len(comunidades))

# 1. uma linha por comunidade, e tudo em metros || 1. one row per community, and everything in metres
comunidades = comunidades.drop_duplicates("codigo").to_crs(31985)
alcance = postos.to_crs(31985)
alcance["geometry"] = alcance.buffer(6000)

# 2. quem está dentro de alguma mancha? || 2. who is inside some patch?
juntos = gpd.sjoin(comunidades, alcance, predicate="within")
longe = comunidades[~comunidades["codigo"].isin(juntos["codigo"])]

print("«longe|far»:", longe["nome"].tolist())
print("«pessoas longe|people far away»:", longe["pessoas"].sum(), "«de|of»", comunidades["pessoas"].sum())
imprimir(alcance, tinta="sol", nome="«Até 6 km, linha reta|Within 6 km, straight line»")
imprimir(postos.geometry, tinta="tinta", nome="«Postos|Posts»")
imprimir(juntos, tinta="mata", nome="«Perto|Near»")
imprimir(longe, tinta="urucum", nome="«Longe|Far»")''',
           [('len(comunidades) == 12', "O cadastro ainda tem linhas repetidas. São 12 comunidades diferentes.", "The register still has repeated rows. There are 12 different communities."),
            ('alcance.crs.to_epsg() == 31985', "As manchas precisam estar no mesmo CRS das comunidades, `31985`.", "The patches must be in the same CRS as the communities, `31985`."),
            ('_perto(alcance.area.iloc[0], 112900000, .02)', "O raio pedido é de 6 km, ou `6000` metros.", "The requested radius is 6 km, or `6000` metres."),
            ('len(longe) == 6 and longe["pessoas"].sum() == 1485', "Devem ficar longe 6 comunidades e 1.485 pessoas.", "6 communities and 1,485 people should be far away.")],
           [("O que estava errado em cada um dos dois mapas?", "What was wrong with each of the two maps?"), ("Tire as repetidas por código, converta para `31985` e use `6000`.", "Drop repeats by code, convert to `31985` and use `6000`."), ("Pontos de ônibus a 400 m: `paradas.to_crs(31985).buffer(400)`.", "Bus stops within 400 m: `stops.to_crs(31985).buffer(400)`.")],
           ("Seis comunidades e 1.485 pessoas a mais de 6 km de um posto.", "Six communities and 1,485 people more than 6 km from a post."), pacotes=GP, pecas=["drop_duplicates", "31985", "6000", "4326", "6"], arquivos=arq(comunidades=FREP, postos=FP), painel=ENS, fonte=FONTE),
    numero(("São 1.485 pessoas longe, de um total de 5.515. Quantos **por cento**, sem casas decimais?", "1,485 people are far away, out of 5,515. What **percentage** is that, with no decimals?"), 27,
           [("Parte dividida pelo todo.", "Part divided by whole."), ("1.485 ÷ 5.515 = 0,269.", "1,485 ÷ 5,515 = 0.269."), ("60 de 240 pessoas: 0,25, ou 25%.", "60 of 240 people: 0.25, or 25%.")],
           ("Cerca de 27%: mais de uma em cada quatro pessoas.", "About 27%: more than one in four people."), tol=.6, unidade=("%", "%")),
    escolha(("Qual frase pode ir para a secretaria de saúde?", "Which sentence can go to the health department?"), [
        op("“1.485 pessoas (27%) moram em comunidades a mais de 6 km, em linha reta, do posto mais próximo. Estradas e tempo de viagem não foram medidos.”", "“1,485 people (27%) live in communities more than 6 km, in a straight line, from the nearest post. Roads and travel time were not measured.”", "Número, unidade, critério e o que o mapa não sabe.", "Number, unit, criterion and what the map does not know.", True),
        op("“27% da população não tem atendimento de saúde: são 1.485 pessoas sem nenhum posto que possa recebê-las.”", "“27% of the population has no health care: that is 1,485 people without any post able to receive them.”", "O mapa mediu distância, não atendimento.", "The map measured distance, not care."),
        op("“1.485 pessoas levam mais de uma hora até o posto.”", "“1,485 people take over an hour to reach a post.”", "Ninguém mediu tempo aqui.", "Nobody measured time here.")],
        [("O que foi medido de verdade?", "What was actually measured?"), ("Distância em linha reta, do ponto da comunidade ao posto.", "Straight-line distance, from the community's point to the post."), ("“A escola fica a 2 km” não diz se o ônibus passa.", "“The school is 2 km away” does not say whether the bus runs.")],
        ("Perto no mapa não é o mesmo que fácil de chegar.", "Close on the map is not the same as easy to reach.")),
], ("Metros antes do buffer, uma linha por código, e a frase final diz **linha reta**.", "Metres before the buffer, one row per code, and the final sentence says **straight line**."), quem="iara")
DESAFIO["entrega"] = P("A enseada sabe quem mora longe do posto, e a conta agora se sustenta.", "The cove knows who lives far from a health post, and now the numbers hold up.")
