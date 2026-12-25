"""Mundo 05 · Layers: GeoPandas, leitura, filtros, dados ausentes, camadas e fonte."""
from base import P, arq, banca, cam, codigo, escolha, forma, geojson, ideia, licao, numero, op, ponto

from .lugares import JANELA, PARTES, REGIAO, SERVICOS

MUNDO = {"numero": "05", "nome": "Layers", "lugar": "feira", "titulo": P("A feira das camadas", "The market of layers"),
         "abertura": P("Cada banca da feira tem uma lista. Empilhadas na ordem certa, elas viram um mapa.", "Every market stall has a list. Stacked in the right order, they become a map."),
         "competencia": P("GeoPandas: leitura, atributos, filtros e dados ausentes", "GeoPandas: reading, attributes, filters and missing data")}
ENS = {"base": "enseada", "janela": JANELA}
GP = ("geopandas",)
TIPO = {"saude": P("saúde", "health"), "escola": P("escola", "school")}
_reg = lambda r: None if r is None else P(*REGIAO[r])
FS = geojson([({"type": "Point", "coordinates": [lo, la]}, {"codigo": c, "nome": P(a, b), "tipo": TIPO[t], "regiao": _reg(r), "por_dia": v}) for c, a, b, t, r, v, la, lo in SERVICOS], "EPSG:4326")
FL = geojson([({"type": "Polygon", "coordinates": [[list(p) for p in [*anel, anel[0]]]]}, {"nome": n, "regiao": _reg(r)}) for n, (r, anel) in PARTES.items()], "EPSG:4326")
FONTE = P("cenário inventado da Enseada do Cordel, versão de dezembro de 2026, CC BY-NC-SA.", "invented scenario of Enseada do Cordel, December 2026 version, CC BY-NC-SA.")
SERV = arq(servicos=FS)
AMBOS = arq(servicos=FS, limites=FL)
pts = lambda t: [ponto(la, lo) for _, _, _, tp, _, _, la, lo in SERVICOS if tp == t]
LE = 'import geopandas as gpd\n\nservicos = gpd.read_file("servicos.geojson")\n'

LICOES = [
    licao(("Uma tabela com forma", "A table with shapes"), 5, [
        ideia(("O GeoDataFrame", "The GeoDataFrame"), [
            ("O **GeoPandas** lê um arquivo de mapa e devolve uma tabela. Cada linha é uma coisa do mundo: um posto, uma escola. As colunas são os **atributos**.", "**GeoPandas** reads a map file and returns a table. Each row is something in the world: a health post, a school. The columns are its **attributes**."),
            ("Uma coluna é especial, a `geometry`: nela mora a forma.", "One column is special, `geometry`: that is where the shape lives."),
            ("No jogo os arquivos são **GeoJSON**. Lá fora você vai encontrar também o **GeoPackage** (`.gpkg`, um arquivo só) e o **Shapefile** (`.shp`, que só abre direito junto com o `.shx`, o `.dbf` e o `.prj`). O mesmo `read_file` lê os três.", "In the game the files are **GeoJSON**. Out there you will also meet the **GeoPackage** (`.gpkg`, a single file) and the **Shapefile** (`.shp`, which only opens properly alongside its `.shx`, `.dbf` and `.prj`). The same `read_file` reads all three.")],
            termo=(("Atributo", "Attribute"), ("Uma informação sobre a coisa que não é a forma dela: nome, tipo, capacidade.", "A piece of information about the thing that is not its shape: name, kind, capacity."))),
        ideia(("As três primeiras perguntas", "The first three questions"), [
            ("Antes de qualquer análise, pergunte ao arquivo: **quantas linhas** você tem (`len`), **quais colunas** (`columns`) e **qual o CRS** (`crs`).", "Before any analysis, ask the file: **how many rows** (`len`), **which columns** (`columns`) and **which CRS** (`crs`).")], quem="siri",
            trecho=P('import geopandas as gpd\nservicos = gpd.read_file("servicos.geojson")\nprint(len(servicos), servicos.crs)', 'import geopandas as gpd\nservices = gpd.read_file("services.geojson")\nprint(len(services), services.crs)')),
    ], [
        codigo(("Abra o arquivo de serviços e responda às três perguntas.", "Open the services file and answer the three questions."),
               '''import geopandas as gpd

servicos = gpd.___("servicos.geojson")

print("«linhas|rows»:", ___(servicos))
print("«colunas|columns»:", list(servicos.columns))
print("CRS:", servicos.___)
imprimir(servicos, tinta="mar", nome="«Serviços|Services»")''',
               '''import geopandas as gpd

servicos = gpd.read_file("servicos.geojson")

print("«linhas|rows»:", len(servicos))
print("«colunas|columns»:", list(servicos.columns))
print("CRS:", servicos.crs)
imprimir(servicos, tinta="mar", nome="«Serviços|Services»")''',
               [('"12" in _saida', "Falta contar as linhas, com `len`.", "The rows still have to be counted, with `len`."),
                ('"4326" in _saida', "Falta mostrar o CRS, com `servicos.crs`.", "The CRS still has to be shown, with `services.crs`."),
                ('_camadas and len(_camadas[-1]["feicoes"]) == 12', "Os doze serviços precisam ir para o mapa.", "All twelve services must go on the map.")],
               [("Qual função do GeoPandas lê arquivo?", "Which GeoPandas function reads files?"), ("`read_file` para ler, `len` para contar, `crs` para o sistema.", "`read_file` to read, `len` to count, `crs` for the system."), ("Com rios: `rios = gpd.read_file(\"rios.geojson\")` e `print(len(rios), rios.crs)`.", "With rivers: `rivers = gpd.read_file(\"rivers.geojson\")` and `print(len(rivers), rivers.crs)`.")],
               ("Doze serviços, em graus, com cinco atributos cada.", "Twelve services, in degrees, with five attributes each."), pacotes=GP, pecas=["read_file", "len", "crs", "columns"], arquivos=SERV, painel=ENS, fonte=FONTE),
        escolha(("`len(servicos)` deu 12. O que isso garante?", "`len(services)` gave 12. What does that guarantee?"), [
            op("Que o arquivo tem 12 linhas", "That the file has 12 rows", "Se são 12 serviços diferentes, se estão completos e no lugar, é outra conferência.", "Whether they are 12 different services, complete and in place, is another check.", True),
            op("Que existem 12 serviços na enseada", "That there are 12 services in the cove", "Pode faltar serviço no arquivo, ou haver um repetido.", "Services may be missing from the file, or repeated."),
            op("Que os 12 estão no lugar certo", "That all 12 are in the right place", "Contar linhas não olha a posição.", "Counting rows does not look at position.")],
            [("O que `len` olha de verdade?", "What does `len` actually look at?"), ("Ele conta linhas da tabela.", "It counts table rows."), ("Uma lista de chamada com 30 nomes não garante 30 alunos na sala.", "A register with 30 names does not guarantee 30 pupils in the room.")],
            ("Linha de arquivo não é a mesma coisa que coisa no mundo.", "A row in a file is not the same as a thing in the world.")),
        banca(("O que cada coluna guarda?", "What does each column hold?"),
              {"tipo": "classificar", "categorias": [{"id": "a", "texto": P("Atributo", "Attribute")}, {"id": "g", "texto": P("Forma", "Shape")}, {"id": "i", "texto": P("Identificador", "Identifier")}], "itens": [
                  {"texto": P("`tipo`: saúde ou escola", "`kind`: health or school"), "certa": "a", "fb": P("Descreve o serviço, sem dizer onde fica.", "It describes the service without saying where it is.")},
                  {"texto": P("`geometry`: POINT (-35.495 -5.3)", "`geometry`: POINT (-35.495 -5.3)"), "certa": "g", "fb": P("É a posição, em (longitude, latitude).", "It is the position, as (longitude, latitude).")},
                  {"texto": P("`codigo`: S01, S02, S03…", "`code`: S01, S02, S03…"), "certa": "i", "fb": P("Serve para reconhecer a mesma coisa em outra tabela.", "It is used to recognise the same thing in another table.")},
                  {"texto": P("`por_dia`: 40 atendimentos", "`per_day`: 40 visits"), "certa": "a", "fb": P("É uma medida sobre o serviço.", "It is a measure about the service.")}]},
              [("A coluna descreve, posiciona ou identifica?", "Does the column describe, place or identify?"), ("Só uma guarda forma; só uma não se repete nunca.", "Only one holds shapes; only one never repeats."), ("Num cadastro de barcos: cor é atributo, matrícula é identificador.", "In a boat register: colour is an attribute, registration number is an identifier.")],
              ("Descrever, posicionar e identificar: três papéis de coluna.", "Describe, place and identify: three roles a column can play.")),
    ], ("GeoDataFrame é tabela com coluna `geometry`. Pergunte sempre: **quantas linhas, que colunas, que CRS**.", "A GeoDataFrame is a table with a `geometry` column. Always ask: **how many rows, which columns, which CRS**.")),

    licao(("Só o que interessa", "Only what matters"), 5, [
        ideia(("Filtrar é perguntar linha por linha", "Filtering asks row by row"), [
            ("`servicos[\"tipo\"] == \"saúde\"` pergunta a cada linha e devolve uma coluna de `True` e `False`. Colocada entre colchetes, ela deixa passar só as verdadeiras.", "`services[\"kind\"] == \"health\"` asks every row and returns a column of `True` and `False`. Placed inside brackets, it lets only the true ones through.")],
            trecho=P('saude = servicos[servicos["tipo"] == "saúde"]', 'health = services[services["kind"] == "health"]')),
        ideia(("Duas condições ao mesmo tempo", "Two conditions at once"), [
            ("Use `&` para “e”, `|` para “ou”, e **parênteses** em volta de cada pergunta. O `and` do Python não funciona aqui, porque são muitas respostas de uma vez.", "Use `&` for “and”, `|` for “or”, and **brackets** around each question. Python's `and` does not work here, because there are many answers at once.")], quem="siri",
            termo=(("Filtro por atributo", "Attribute filter"), ("Escolher linhas pelo valor de uma coluna, sem olhar a posição no mapa.", "Choosing rows by a column's value, without looking at map position."))),
    ], [
        codigo(("Separe os postos de **saúde** que ficam no **litoral**.", "Pick out the **health** posts on the **coast**."),
               LE + '''
filtro = (servicos["tipo"] == ___) & (servicos[___] == "«litoral|coast»")
postos = servicos[___]

print(postos[["codigo", "nome"]])
imprimir(servicos, tinta="mar", nome="«Todos|All»")
imprimir(postos, tinta="urucum", nome="«Saúde no litoral|Health on the coast»")''',
               LE + '''
filtro = (servicos["tipo"] == "«saúde|health»") & (servicos["regiao"] == "«litoral|coast»")
postos = servicos[filtro]

print(postos[["codigo", "nome"]])
imprimir(servicos, tinta="mar", nome="«Todos|All»")
imprimir(postos, tinta="urucum", nome="«Saúde no litoral|Health on the coast»")''',
               [('len(postos) > 0', "Nenhum posto passou. Confira a escrita: `\"saúde\"`, com acento, igual ao arquivo.", "No post passed. Check the spelling: `\"health\"`, exactly as in the file."),
                ('len(postos) < 12', "Passou tudo. Falta pôr o filtro entre os colchetes.", "Everything passed. The filter must go between the brackets."),
                ('sorted(postos["codigo"]) == ["S01", "S03", "S07", "S11"]', "São quatro postos: S01, S03, S07 e S11.", "There are four posts: S01, S03, S07 and S11.")],
               [("Qual coluna diz litoral ou sertão?", "Which column says coast or backlands?"), ("A coluna é `\"regiao\"`; o que vai nos colchetes finais é `filtro`.", "The column is `\"region\"`; what goes in the last brackets is `filter_`."), ("Escolas do sertão: `(s[\"tipo\"] == \"escola\") & (s[\"regiao\"] == \"sertão\")`.", "Backland schools: `(s[\"kind\"] == \"school\") & (s[\"region\"] == \"backlands\")`.")],
               ("Quatro postos de saúde no litoral, com os outros ainda visíveis ao fundo.", "Four health posts on the coast, with the others still visible behind."), pacotes=GP, pecas=['"«saúde|health»"', '"regiao"', "filtro", '"tipo"'], arquivos=SERV, painel=ENS, fonte=FONTE),
        escolha(("O filtro usou `\"Saude\"`, sem acento, e o resultado veio vazio, **sem erro**. O que fazer?", "The filter used `\"Health\"`, with a capital, and the result came back empty, **with no error**. What should you do?"), [
            op("Ver que valores a coluna tem, com `servicos[\"tipo\"].unique()`", "See which values the column has, with `services[\"kind\"].unique()`", "Assim você compara com o que está escrito, não com o que imagina.", "That way you compare with what is written, not with what you imagine.", True),
            op("Concluir que não existe posto de saúde em nenhuma das vilas da enseada", "Conclude that there are no health posts in any village of the cove", "Vazio pode ser resposta ou engano de escrita. Confira antes.", "Empty can be an answer or a spelling slip. Check first."),
            op("Trocar o arquivo", "Change the file", "O arquivo está bom. O texto do filtro é que não bate.", "The file is fine. It is the filter text that does not match.")],
            [("O computador acha que “Saude” e “saúde” são iguais?", "Does the computer think “Health” and “health” are the same?"), ("Texto se compara letra por letra.", "Text is compared letter by letter."), ("Procurar “sao paulo” numa lista com “São Paulo” também volta vazio.", "Searching “sao paulo” in a list with “São Paulo” also comes back empty.")],
            ("Resultado vazio merece desconfiança. Olhe os valores que existem.", "An empty result deserves suspicion. Look at the values that exist.")),
        numero(("São 12 serviços: 7 de saúde e 5 escolas. Do total, 7 ficam no litoral. Quantos passam no filtro **saúde OU litoral**, sabendo que 4 são as duas coisas?", "There are 12 services: 7 health and 5 schools. Of the total, 7 are on the coast. How many pass the filter **health OR coast**, given that 4 are both?"), 10,
               [("Quem é as duas coisas pode ser contado duas vezes?", "Can those that are both be counted twice?"), ("7 + 7 − 4.", "7 + 7 − 4."), ("5 azuis, 6 redondos, 2 azuis e redondos: 5 + 6 − 2 = 9.", "5 blue, 6 round, 2 blue and round: 5 + 6 − 2 = 9.")],
               ("7 + 7 − 4 = 10. No “ou”, quem atende às duas entra uma vez só.", "7 + 7 − 4 = 10. With “or”, those meeting both count once."), erros=[(14, "Você contou duas vezes os quatro que são saúde **e** litoral.", "You counted twice the four that are health **and** coast."), (4, "Esse é o resultado do “e”. No “ou” basta atender a uma.", "That is the “and” result. With “or”, meeting one is enough.")]),
    ], ("Filtro: `tabela[(condição) & (condição)]`. Resultado vazio? Olhe `coluna.unique()`.", "Filter: `table[(condition) & (condition)]`. Empty result? Look at `column.unique()`.")),

    licao(("O que não foi anotado", "What was not written down"), 5, [
        ideia(("Vazio não é zero", "Empty is not zero"), [
            ("Três serviços não informaram quantas pessoas atendem por dia. No GeoPandas isso aparece como **NaN**: “não é um número”. Quer dizer “não sei”, e não “zero”.", "Three services did not say how many people they see per day. In GeoPandas that shows as **NaN**: “not a number”. It means “unknown”, not “zero”."),
            ("Se você preencher com zero, vai dizer que o posto está vazio. A comunidade vai estranhar.", "If you fill it with zero, you are saying the post is empty. The community will be surprised.")],
            termo=(("Dado ausente", "Missing data"), ("Valor que não foi informado. Aparece como NaN ou None e precisa ser contado e declarado.", "A value that was not given. It shows as NaN or None and must be counted and declared."))),
        ideia(("Contar os vazios", "Counting the blanks"), [
            ("`isna()` pergunta a cada linha se falta o valor, e `notna()`, se ele existe. Somar os `True` conta quantos são.", "`isna()` asks each row whether the value is missing, and `notna()` whether it exists. Adding the `True`s counts them.")], quem="siri",
            trecho=P('servicos["por_dia"].isna().sum()', 'services["per_day"].isna().sum()')),
    ], [
        codigo(("Conte os serviços sem informação e calcule a média de atendimentos **só dos que informaram**.", "Count the services with no information and compute the mean number of visits **only for those that reported**."),
               LE + '''
faltando = servicos["por_dia"].___().sum()
com_dado = servicos[servicos["por_dia"].___()]
media = com_dado["por_dia"].mean()

print("«sem informação|no information»:", faltando, "«de|of»", len(servicos))
print("«média dos que informaram|mean of those that reported»:", round(media, 1))
imprimir(com_dado, tinta="mata", nome="«Informou|Reported»")
imprimir(servicos[servicos["por_dia"].isna()], tinta="urucum", nome="«Sem dado|No data»")''',
               LE + '''
faltando = servicos["por_dia"].isna().sum()
com_dado = servicos[servicos["por_dia"].notna()]
media = com_dado["por_dia"].mean()

print("«sem informação|no information»:", faltando, "«de|of»", len(servicos))
print("«média dos que informaram|mean of those that reported»:", round(media, 1))
imprimir(com_dado, tinta="mata", nome="«Informou|Reported»")
imprimir(servicos[servicos["por_dia"].isna()], tinta="urucum", nome="«Sem dado|No data»")''',
               [('faltando != 9', "Você contou os que informaram. Quem falta é `isna`.", "You counted those that reported. The missing ones are `isna`."),
                ('faltando == 3', "Três serviços estão sem o dado.", "Three services have no data."),
                ('len(com_dado) == 9', "`com_dado` deve ter os nove que informaram: `notna`.", "`with_data` should have the nine that reported: `notna`."),
                ('_perto(media, 61.6667, .01)', "A média dos nove é perto de 61,7.", "The mean of the nine is about 61.7.")],
               [("Uma pergunta acha os vazios, a outra acha os preenchidos. Qual é qual?", "One question finds blanks, the other finds filled ones. Which is which?"), ("`isna` = está faltando; `notna` = não está faltando.", "`isna` = is missing; `notna` = is not missing."), ("Fichas sem telefone: `fichas[\"tel\"].isna().sum()`.", "Records without a phone: `records[\"phone\"].isna().sum()`.")],
               ("Três sem dado, declarados. A média vale para os outros nove.", "Three without data, declared. The mean holds for the other nine."), pacotes=GP, pecas=["isna", "notna", "mean", "sum"], arquivos=SERV, painel=ENS, fonte=FONTE),
        numero(("Quatro postos atendem 40, 30, 35 e 25 por dia. Um quinto **não informou**. Qual é a média dos que informaram?", "Four posts see 40, 30, 35 and 25 a day. A fifth **did not report**. What is the mean of those that reported?"), 32.5,
               [("Por quantos postos dividir?", "How many posts do you divide by?"), ("Só pelos quatro que têm número.", "Only by the four with a number."), ("Notas 8, 6 e uma falta: a média das provas feitas é 7, não 4,7.", "Marks 8, 6 and one absence: the mean of the tests taken is 7, not 4.7.")],
               ("130 ÷ 4 = 32,5.", "130 ÷ 4 = 32.5."), tol=.05, erros=[(26, "Você dividiu por cinco, como se o quinto atendesse zero.", "You divided by five, as if the fifth saw nobody.")]),
        escolha(("No mapa, como mostrar os três serviços sem informação?", "On the map, how should the three services without information be shown?"), [
            op("Com um símbolo próprio e “sem dado” na legenda", "With their own symbol and “no data” in the legend", "Quem lê sabe que o serviço existe e que o número falta.", "Readers know the service exists and that the number is missing.", True),
            op("Tirando os três do mapa", "Leaving the three off the map", "Aí parece que não existe serviço naquele lugar.", "Then it looks as if there is no service there."),
            op("Com a cor do valor mais baixo, já que ninguém informou nada", "With the colour of the lowest value, since nobody reported anything", "Isso afirma que eles atendem pouco. Ninguém disse isso.", "That claims they see few people. Nobody said so.")],
            [("Sumir com o ponto é honesto?", "Is it honest to make the point vanish?"), ("Ausência também é informação.", "Absence is information too."), ("No quadro de horários do ônibus, “sem previsão” é melhor que linha em branco.", "On a bus timetable, “no estimate” is better than a blank line.")],
            ("Dado ausente aparece no mapa com nome próprio.", "Missing data appears on the map under its own name.")),
    ], ("**NaN é “não sei”, não é zero.** Conte com `isna()`, deixe fora da média e mostre como “sem dado”.", "**NaN means “unknown”, not zero.** Count with `isna()`, leave it out of the mean and show it as “no data”.")),

    licao(("A ordem das tintas", "The order of the inks"), 5, [
        ideia(("Quem fica por cima", "What goes on top"), [
            ("Um mapa é uma pilha de camadas. A que você imprime por último cobre as outras. Áreas grandes vão embaixo, linhas no meio e pontos em cima.", "A map is a stack of layers. The one you print last covers the others. Large areas go underneath, lines in the middle and points on top.")]),
        ideia(("A certidão do dado", "The data's birth certificate"), [
            ("Todo arquivo precisa de quatro informações: **quem fez, quando, com que licença e o que ele não cobre**. Em inglês, isso se chama *provenance*.", "Every file needs four pieces of information: **who made it, when, under which licence and what it does not cover**. This is called *provenance*."),
            ("Sem isso, ninguém consegue repetir nem contestar o seu mapa.", "Without it nobody can repeat or challenge your map.")], quem="iara",
            termo=(("Proveniência", "Provenance"), ("A história do dado: fonte, data, licença e limites. Vai no rodapé do mapa.", "The data's story: source, date, licence and limits. It goes at the foot of the map."))),
    ], [
        banca(("Os pontos sumiram embaixo das áreas. Ponha as camadas na ordem em que tudo aparece.", "The points have vanished under the areas. Put the layers in an order where everything shows."),
              {"tipo": "camadas", "mapa": ENS, "embaralho": [2, 1, 0], "certa": [0, 1, 2], "camadas": [
                  cam("urucum", ("Postos de saúde", "Health posts"), pts("saude")),
                  cam("tinta", ("Estrada", "Road"), [forma("LineString", [[-35.90, -5.12], [-35.66, -5.21], [-35.49, -5.31], [-35.33, -5.24]])]),
                  cam("areia", ("Limites", "Boundaries"), [forma("Polygon", [[list(p) for p in [*a, a[0]]]]) for _, a in PARTES.values()])],
               "ok": P("Pontos em cima, linha no meio, áreas embaixo. Nada some.", "Points on top, line in the middle, areas below. Nothing vanishes."),
               "fb": P("Ainda tem camada escondida. Quem é grande cobre quem é pequeno: as áreas ficam por último na lista.", "Something is still hidden. Big covers small: areas go last on the list.")},
              [("Qual camada esconde as outras quando fica em cima?", "Which layer hides the others when on top?"), ("A de áreas. Ela vai para baixo de todas.", "The areas. They go beneath everything."), ("Na mesa: toalha embaixo, prato no meio, talher em cima.", "On a table: cloth below, plate in the middle, cutlery on top.")],
              ("Áreas embaixo, linhas no meio, pontos em cima.", "Areas below, lines in the middle, points on top.")),
        codigo(("Leia os dois arquivos e imprima na ordem certa: limites primeiro, serviços depois.", "Read both files and print in the right order: boundaries first, services after."),
               '''import geopandas as gpd

limites = gpd.read_file("limites.geojson")
servicos = gpd.read_file("servicos.geojson")

print("«mesmo CRS?|same CRS?»", limites.crs ___ servicos.crs)
imprimir(___, tinta="areia", nome="«Limites|Boundaries»")
imprimir(___, tinta="urucum", nome="«Serviços|Services»")''',
               '''import geopandas as gpd

limites = gpd.read_file("limites.geojson")
servicos = gpd.read_file("servicos.geojson")

print("«mesmo CRS?|same CRS?»", limites.crs == servicos.crs)
imprimir(limites, tinta="areia", nome="«Limites|Boundaries»")
imprimir(servicos, tinta="urucum", nome="«Serviços|Services»")''',
               [('"True" in _saida', "A comparação entre os dois CRS usa `==` e deve responder True.", "Comparing the two CRSs uses `==` and should answer True."),
                ('len(_camadas) == 2', "São duas camadas.", "There are two layers."),
                ('_camadas[0]["feicoes"][0]["g"]["type"] == "Polygon"', "Os limites cobriram os serviços. Imprima os limites primeiro.", "The boundaries covered the services. Print the boundaries first."),
                ('_camadas[1]["feicoes"][0]["g"]["type"] == "Point"', "Por cima vão os serviços.", "The services go on top.")],
               [("Qual das duas camadas é feita de áreas?", "Which of the two layers is made of areas?"), ("Limites embaixo, então eles são impressos antes. Para comparar, `==`.", "Boundaries below, so they are printed first. To compare, `==`."), ("`imprimir(mar)` e depois `imprimir(barcos)`.", "`stamp(sea)` and then `stamp(boats)`.")],
               ("Os CRS batem e os pontos aparecem por cima.", "The CRSs match and the points show on top."), pacotes=GP, pecas=["limites", "servicos", "==", "="], arquivos=AMBOS, painel=ENS, fonte=FONTE),
        escolha(("Qual rodapé deixa outra pessoa conferir o mapa?", "Which footer lets someone else check the map?"), [
            op("“Serviços: cadastro municipal, dez/2026, CC BY. Sem dado de atendimento em 3 de 12.”", "“Services: municipal register, Dec 2026, CC BY. No visit data for 3 of 12.”", "Fonte, data, licença e limite. Está tudo ali.", "Source, date, licence and limit. It is all there.", True),
            op("“Fonte: internet.”", "“Source: the internet.”", "É como dizer “li num livro”.", "Like saying “I read it in a book”."),
            op("“Elaboração própria, com dados oficiais, atualizados e conferidos pela nossa equipe técnica.”", "“Our own work, with official, up-to-date data checked by our whole technical team.”", "O mapa é seu, mas o dado veio de algum lugar.", "The map is yours, but the data came from somewhere.")],
            [("Você conseguiria achar o mesmo arquivo lendo o rodapé?", "Could you find the same file from the footer?"), ("Quem, quando, licença, limite.", "Who, when, licence, limit."), ("“Chuva: estação 82598, INMET, jan/2026, 2 dias sem leitura.”", "“Rain: station 82598, INMET, Jan 2026, 2 days without readings.”")],
            ("Fonte boa é a que leva outra pessoa ao mesmo arquivo.", "A good source leads someone else to the same file.")),
    ], ("Áreas embaixo, pontos em cima. E no rodapé: **fonte, data, licença e o que falta**.", "Areas below, points on top. And in the footer: **source, date, licence and what is missing**.")),
]

DESAFIO = licao(("A conta que fecha", "The sum that adds up"), 10, [
    ideia(("Doze serviços, nenhum perdido", "Twelve services, none lost"), [
        ("A prefeitura quer os postos de saúde de cada região. No último relatório, a soma das regiões dava seis, e a lista tinha sete. Ninguém achou o que sumiu.", "The council wants the health posts in each region. In the last report the regions added up to six, and the list had seven. Nobody found the one that vanished."),
        ("**Reconciliar** é conferir que as partes somam o todo. Quando não somam, a diferença tem nome.", "**Reconciling** means checking that the parts add up to the whole. When they do not, the difference has a name.")], quem="iara",
        termo=(("Reconciliar a contagem", "Reconcile the count"), ("Conferir que as partes somam o total, explicando toda diferença.", "Check that the parts add up to the total, explaining every difference."))),
], [
    codigo(("Conte os postos do litoral, do sertão e os **sem região**. As três partes precisam somar o total.", "Count the posts on the coast, in the backlands and those with **no region**. The three parts must add up to the total."),
           '''import geopandas as gpd

limites = gpd.read_file("limites.geojson")
servicos = gpd.read_file("servicos.geojson")
postos = servicos[servicos["tipo"] == ___]

litoral = postos[postos["regiao"] == "«litoral|coast»"]
sertao = postos[postos["regiao"] == "«sertão|backlands»"]
sem_regiao = postos[postos["regiao"].___()]

soma = len(litoral) + len(sertao) + ___
print("«litoral|coast»", len(litoral), "«sertão|backlands»", len(sertao), "«sem região|no region»", len(sem_regiao))
print("«a conta fecha?|does it add up?»", soma == len(postos))

imprimir(limites, tinta="areia", nome="«Limites|Boundaries»")
imprimir(litoral, tinta="mar", nome="«Litoral|Coast»")
imprimir(sertao, tinta="mata", nome="«Sertão|Backlands»")
imprimir(sem_regiao, tinta="urucum", nome="«Sem região|No region»")''',
           '''import geopandas as gpd

limites = gpd.read_file("limites.geojson")
servicos = gpd.read_file("servicos.geojson")
postos = servicos[servicos["tipo"] == "«saúde|health»"]

litoral = postos[postos["regiao"] == "«litoral|coast»"]
sertao = postos[postos["regiao"] == "«sertão|backlands»"]
sem_regiao = postos[postos["regiao"].isna()]

soma = len(litoral) + len(sertao) + len(sem_regiao)
print("«litoral|coast»", len(litoral), "«sertão|backlands»", len(sertao), "«sem região|no region»", len(sem_regiao))
print("«a conta fecha?|does it add up?»", soma == len(postos))

imprimir(limites, tinta="areia", nome="«Limites|Boundaries»")
imprimir(litoral, tinta="mar", nome="«Litoral|Coast»")
imprimir(sertao, tinta="mata", nome="«Sertão|Backlands»")
imprimir(sem_regiao, tinta="urucum", nome="«Sem região|No region»")''',
           [('len(postos) == 7', "O pedido é sobre postos de **saúde**: são sete no arquivo.", "The request is about **health** posts: there are seven in the file."),
            ('len(sem_regiao) == 1', "Existe um posto sem região anotada. Use `isna` para achá-lo.", "One post has no region noted. Use `isna` to find it."),
            ('soma == len(postos)', "A soma ainda não fecha. Inclua `len(sem_regiao)`.", "The sum does not add up yet. Include `len(no_region)`.")],
           [("Quem não está no litoral nem no sertão está onde?", "Those neither on the coast nor in the backlands are where?"), ("A região dele está vazia: `isna()`. E ele entra na soma.", "Its region is blank: `isna()`. And it goes into the sum."), ("30 fichas: 18 sim, 10 não, 2 em branco. 18 + 10 + 2 = 30.", "30 forms: 18 yes, 10 no, 2 blank. 18 + 10 + 2 = 30.")],
           ("4 + 2 + 1 = 7. O posto da estrada apareceu.", "4 + 2 + 1 = 7. The roadside post turned up."), pacotes=GP, pecas=['"«saúde|health»"', "isna", "len(sem_regiao)", "notna"], arquivos=AMBOS, painel=ENS, fonte=FONTE),
    escolha(("O posto da estrada está sem região. No mapa, ele cai dentro de Pedra Funda, no litoral. O que fazer?", "The roadside post has no region. On the map it falls inside Pedra Funda, on the coast. What should you do?"), [
        op("Propor “litoral” pela posição, marcar como inferido e avisar quem cuida do cadastro", "Propose “coast” from its position, mark it as inferred and tell whoever keeps the register", "Você usa a evidência do mapa sem fingir que o dado veio assim.", "You use the map's evidence without pretending the data came that way.", True),
        op("Preencher “litoral” e seguir em frente sem avisar, porque a posição já diz tudo", "Fill in “coast” and move on without a word, because the position says it all", "Pode até estar certo. Mas ninguém vai saber que foi você quem decidiu.", "It may even be right. But nobody will know it was your decision."),
        op("Apagar o posto para a conta fechar em seis", "Delete the post so the sum closes at six", "Foi assim que ele sumiu no último relatório.", "That is how it vanished from the last report.")],
        [("O mapa dá uma pista. Ela é o mesmo que o cadastro?", "The map gives a clue. Is that the same as the register?"), ("Informado e inferido são coisas diferentes, e o relatório precisa dizer qual é qual.", "Reported and inferred are different things, and the report must say which is which."), ("“Idade estimada pela foto” é diferente de “idade no documento”.", "“Age estimated from the photo” is different from “age on the document”.")],
        ("O que veio no dado e o que você deduziu ficam em colunas separadas.", "What came in the data and what you deduced go in separate columns.")),
    numero(("Outro arquivo tem 48 escolas: 21 no litoral, 19 no sertão, 5 sem região. Quantas ainda estão **sem explicação**?", "Another file has 48 schools: 21 on the coast, 19 in the backlands, 5 with no region. How many are still **unexplained**?"), 3,
           [("Quanto somam as três partes?", "What do the three parts add up to?"), ("21 + 19 + 5 = 45.", "21 + 19 + 5 = 45."), ("De 20 barcos, 11 no porto e 8 no mar: falta 1 para explicar.", "Of 20 boats, 11 in port and 8 at sea: 1 left to explain.")],
           ("48 − 45 = 3. Pode ser uma região escrita de outro jeito, como “Litoral”.", "48 − 45 = 3. It may be a region spelled differently, such as “Coast”."), erros=[(8, "As 5 sem região já têm explicação: faltou o dado.", "The 5 with no region are explained: the data is missing.")]),
], ("Filtrou? **As partes precisam somar o todo.** O que sobrar ganha nome, não some.", "Filtered? **The parts must add up to the whole.** Whatever is left gets a name, it does not vanish."), quem="iara")
DESAFIO["entrega"] = P("Os sete postos de saúde estão no mapa, inclusive o que ninguém achava, e a fonte vai no rodapé.", "All seven health posts are on the map, including the one nobody could find, and the source is in the footer.")
