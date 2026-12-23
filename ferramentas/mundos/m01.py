"""Mundo 01 · Compass: coordenadas, latitude, longitude e a ordem dos eixos."""
from base import P, banca, cam, codigo, escolha, ideia, licao, numero, op, ponto

from .lugares import CAPITAIS, JANELA, VILAS

MUNDO = {"numero": "01", "nome": "Compass", "lugar": "farol", "titulo": P("O farol e a bússola", "The lighthouse and the compass"),
         "abertura": P("Todo lugar da Terra cabe em dois números. O difícil é não trocar um pelo outro.", "Every place on Earth fits in two numbers. The hard part is not swapping them."),
         "competencia": P("Coordenadas, latitude, longitude e ordem dos eixos", "Coordinates, latitude, longitude and axis order")}

cap = lambda n: ponto(*CAPITAIS[n], n)
vila = lambda n: ponto(*VILAS[n], n)
BR = {"base": "brasil", "janela": [-74.5, -34.5, -33, 6]}
ENS = {"base": "enseada", "janela": JANELA}

LICOES = [
    licao(("Dois números", "Two numbers"), 2, [
        ideia(("Onde fica o farol?", "Where is the lighthouse?"), [
            ("A Terra é dividida por linhas imaginárias. A **latitude** conta quanto um lugar está ao norte ou ao sul do Equador. A **longitude** conta quanto ele está a leste ou a oeste de Greenwich, em Londres.",
             "Earth is divided by imaginary lines. **Latitude** counts how far north or south of the Equator a place is. **Longitude** counts how far east or west of Greenwich, in London, it is."),
            ("Nos dois casos a medida é em **graus**.", "Both are measured in **degrees**.")],
            termo=(("Latitude e longitude", "Latitude and longitude"), ("Latitude sobe e desce (norte e sul). Longitude vai para os lados (leste e oeste).", "Latitude goes up and down (north and south). Longitude goes sideways (east and west)."))),
        ideia(("O sinal de menos tem direção", "The minus sign has a direction"), [
            ("No computador ninguém escreve “sul”. Ao sul do Equador, a latitude é **negativa**. A oeste de Greenwich, a longitude é **negativa**.",
             "Computers do not write “south”. South of the Equator, latitude is **negative**. West of Greenwich, longitude is **negative**."),
            ("Quase todo o Brasil está ao sul e a oeste: menos e menos. Brasília fica perto de `-16, -48`.", "Almost all of Brazil is south and west: minus and minus. Brasília is near `-16, -48`.")], quem="siri"),
    ], [
        banca(("Finque os três pinos no mapa. Use a rosa dos ventos: cada toque anda um grau.", "Place the three pins on the map. Use the compass rose: each tap moves one degree."),
              {"tipo": "pino", "mapa": BR, "inicial": [-10, -55], "passo": 1, "alvos": [
                  {"nome": "Brasília", "lat": -16, "lon": -48, "pedido": P("Brasília, latitude -16 e longitude -48.", "Brasília, latitude -16 and longitude -48.")},
                  {"nome": "Natal", "lat": -6, "lon": -35, "pedido": P("Natal, 6° ao sul e 35° a oeste.", "Natal, 6° south and 35° west.")},
                  {"nome": "Porto Alegre", "lat": -30, "lon": -51, "pedido": P("Porto Alegre, 30° S, 51° O.", "Porto Alegre, 30° S, 51° W.")}]},
              [("Qual dos dois números diz o quanto subir ou descer?", "Which of the two numbers says how far up or down?"),
               ("Sul e oeste viram números negativos: 6° ao sul é -6.", "South and west become negative numbers: 6° south is -6."),
               ("Para fincar 23° S, 43° O: latitude -23 (desça até -23) e longitude -43 (ande para o lado até -43).", "To place 23° S, 43° W: latitude -23 (go down to -23) and longitude -43 (move sideways to -43).")],
              ("Um par de números leva a um lugar só.", "A pair of numbers leads to a single place.")),
        escolha(("Um pescador anota **latitude 0, longitude -50**. Que linha ele está cruzando?", "A fisher writes down **latitude 0, longitude -50**. Which line are they crossing?"), [
            op("O Equador", "The Equator", "Latitude 0 é o próprio Equador, que passa por Macapá.", "Latitude 0 is the Equator itself, which passes through Macapá.", True),
            op("O meridiano de Greenwich", "The Greenwich meridian", "Greenwich é a **longitude** 0. Aqui o zero está na latitude.", "Greenwich is **longitude** 0. Here the zero is in the latitude."),
            op("O Trópico de Capricórnio", "The Tropic of Capricorn", "O trópico fica perto da latitude -23,4, que passa por São Paulo.", "The tropic is near latitude -23.4, which passes through São Paulo.")],
            [("Qual dos dois números é zero?", "Which of the two numbers is zero?"), ("A latitude conta a distância até o Equador.", "Latitude counts how far you are from the Equator."), ("Longitude 0 é Greenwich. E latitude 0? É de onde a latitude começa a contar.", "Longitude 0 is Greenwich. And latitude 0? It is where latitude starts counting.")],
            ("Latitude 0 é o Equador; longitude 0 é Greenwich.", "Latitude 0 is the Equator; longitude 0 is Greenwich.")),
        escolha(("Qual destes pares pode ser uma cidade no **nordeste do Brasil**?", "Which of these pairs could be a town in **northeast Brazil**?"), [
            op("latitude -7, longitude -35", "latitude -7, longitude -35", "Um pouco ao sul do Equador e na ponta leste: é a altura de João Pessoa.", "A little south of the Equator and at the eastern tip: about where João Pessoa is.", True),
            op("latitude 7, longitude 35", "latitude 7, longitude 35", "Sem os sinais de menos você foi parar na Etiópia.", "Without the minus signs you ended up in Ethiopia."),
            op("latitude -35, longitude -7", "latitude -35, longitude -7", "Os números trocaram de lugar: esse ponto fica no meio do Atlântico Sul.", "The numbers swapped places: this point is in the middle of the South Atlantic.")],
            [("O Nordeste está acima ou abaixo do Equador?", "Is the Northeast above or below the Equator?"), ("Sul é negativo, oeste é negativo.", "South is negative, west is negative."), ("Recife fica em -8, -35. Procure o par parecido.", "Recife is at -8, -35. Look for a similar pair.")],
            ("Sinal errado muda de continente; ordem errada muda de oceano.", "A wrong sign changes continents; a wrong order changes oceans.")),
    ], ("**Latitude** sobe e desce, **longitude** vai para os lados. Sul e oeste são negativos.", "**Latitude** goes up and down, **longitude** goes sideways. South and west are negative.")),

    licao(("A ordem dos eixos", "Axis order"), 4, [
        ideia(("Gente fala de um jeito, máquina de outro", "People say it one way, machines another"), [
            ("O GPS do celular e as pessoas dizem **latitude primeiro**: `-5.8, -35.2`.", "Your phone's GPS and people say **latitude first**: `-5.8, -35.2`."),
            ("Muitos programas pensam num gráfico, com **x antes de y**. Como a longitude anda para os lados, ela é o x. Então eles esperam `-35.2, -5.8`.", "Many programs think of a chart, with **x before y**. Since longitude goes sideways, it is the x. So they expect `-35.2, -5.8`.")],
            termo=(("Ordem dos eixos", "Axis order"), ("A convenção que diz qual número vem primeiro. GeoJSON, Shapely e GeoPandas usam (longitude, latitude).", "The convention that says which number comes first. GeoJSON, Shapely and GeoPandas use (longitude, latitude)."))),
        ideia(("O estrago de trocar", "What swapping does"), [
            ("Natal é `-5.8, -35.2`. Trocada, vira latitude -35,2 e longitude -5,8: água, a mais de 4 mil quilômetros dali.", "Natal is `-5.8, -35.2`. Swapped, it becomes latitude -35.2 and longitude -5.8: open water, more than 4,000 kilometres away."),
            ("O programa não reclama. Os dois números são válidos. Quem precisa desconfiar é você.", "The program does not complain. Both numbers are valid. You are the one who has to be suspicious.")], quem="iara",
            mapa={"base": "brasil", "janela": [-60, -40, 0, 5], "titulo": P("O mesmo par, nas duas ordens", "The same pair, in both orders"), "camadas": [
                cam("mata", ("Ordem certa", "Right order"), [ponto(-5.8, -35.2, "Natal")]), cam("urucum", ("Ordem trocada", "Swapped order"), [ponto(-35.2, -5.8, ("Natal?", "Natal?"))])]}),
    ], [
        banca(("Separe cada exemplo pela ordem que ele usa.", "Sort each example by the order it uses."),
              {"tipo": "classificar", "categorias": [{"id": "lat", "texto": P("Latitude primeiro", "Latitude first")}, {"id": "lon", "texto": P("Longitude primeiro", "Longitude first")}], "itens": [
                  {"texto": P("Placa na praia: **5,8° S, 35,2° O**", "Beach sign: **5.8° S, 35.2° W**"), "certa": "lat", "fb": P("Sul e norte são da latitude, e ela veio na frente.", "South and north belong to latitude, and it came first.")},
                  {"texto": P("Shapely: `Point(-35.2, -5.8)`", "Shapely: `Point(-35.2, -5.8)`"), "certa": "lon", "fb": P("`Point(x, y)`: o x é a longitude.", "`Point(x, y)`: x is the longitude.")},
                  {"texto": P("GeoJSON: `\"coordinates\": [-35.2, -5.8]`", "GeoJSON: `\"coordinates\": [-35.2, -5.8]`"), "certa": "lon", "fb": P("A regra do GeoJSON é longitude e depois latitude.", "The GeoJSON rule is longitude, then latitude.")},
                  {"texto": P("Mensagem no celular: **me encontra em -5.8, -35.2**", "Text message: **meet me at -5.8, -35.2**"), "certa": "lat", "fb": P("Natal tem latitude -5,8. Ela apareceu primeiro.", "Natal's latitude is -5.8. It came first.")}]},
              [("Que número diz norte ou sul?", "Which number says north or south?"), ("No Nordeste, a latitude é pequena (perto de -5) e a longitude é grande (perto de -35).", "In the Northeast, latitude is small (around -5) and longitude is large (around -35)."), ("`Point(-43.2, -22.9)` é o Rio: -43,2 é longitude, então a longitude veio primeiro.", "`Point(-43.2, -22.9)` is Rio: -43.2 is longitude, so longitude came first.")],
              ("Placas e pessoas: latitude primeiro. GeoJSON e Shapely: longitude primeiro.", "Signs and people: latitude first. GeoJSON and Shapely: longitude first.")),
        escolha(("Uma planilha tem as colunas **x** e **y**, sem explicação. A primeira linha é `x = -38.5, y = -3.7`. Qual coluna é a latitude?", "A spreadsheet has columns **x** and **y**, with no explanation. The first row is `x = -38.5, y = -3.7`. Which column is latitude?"), [
            op("y", "y", "No gráfico, y sobe e desce, como a latitude. E -3,7, -38,5 é Fortaleza: faz sentido.", "On a chart, y goes up and down, like latitude. And -3.7, -38.5 is Fortaleza: it makes sense.", True),
            op("x", "x", "Se x fosse a latitude, o ponto cairia em -38,5 de latitude, bem ao sul do Uruguai.", "If x were latitude, the point would fall at latitude -38.5, well south of Uruguay."),
            op("Não dá para saber nem testar", "There is no way to know or test", "Dá, sim: pela convenção de gráfico e conferindo onde o ponto cai.", "There is: use the chart convention and check where the point falls.")],
            [("Num gráfico, qual eixo sobe e desce?", "On a chart, which axis goes up and down?"), ("Teste a hipótese: onde cairia o ponto?", "Test the guess: where would the point fall?"), ("x = -46,6 e y = -23,5 é São Paulo: a latitude está em y.", "x = -46.6 and y = -23.5 is São Paulo: latitude is in y.")],
            ("x é longitude, y é latitude. E sempre vale conferir com um lugar conhecido.", "x is longitude, y is latitude. And it always pays to check with a known place.")),
        numero(("A linha do arquivo diz `[-34.9, -8.1]`, em GeoJSON. Qual é a **latitude** desse ponto?", "The file line says `[-34.9, -8.1]`, in GeoJSON. What is the **latitude** of this point?"), -8.1,
               [("Quem vem primeiro no GeoJSON?", "Which comes first in GeoJSON?"), ("GeoJSON é [longitude, latitude].", "GeoJSON is [longitude, latitude]."), ("Em `[-43.2, -22.9]` a latitude é -22,9, o segundo número.", "In `[-43.2, -22.9]` the latitude is -22.9, the second number.")],
               ("É Recife: longitude -34,9 e latitude -8,1.", "It is Recife: longitude -34.9 and latitude -8.1."), tol=.001, unidade=("graus", "degrees"),
               erros=[(-34.9, "Esse é o primeiro número, a **longitude**.", "That is the first number, the **longitude**."), (8.1, "Faltou o sinal: Recife fica ao sul do Equador.", "The sign is missing: Recife is south of the Equator.")]),
    ], ("Gente diz **lat, lon**. GeoJSON e Shapely usam **(lon, lat)**, porque é x e depois y.", "People say **lat, lon**. GeoJSON and Shapely use **(lon, lat)**, because it is x and then y.")),

    licao(("Pontos em Python", "Points in Python"), 6, [
        ideia(("Um ponto com etiqueta", "A labelled point"), [
            ("Para não depender da ordem, dá para **dar nome** aos números. Um dicionário do Python faz isso.", "To avoid depending on order, you can **name** the numbers. A Python dictionary does that."),
            ("`farol[\"lat\"]` devolve a latitude, venha ela onde vier.", "`lighthouse[\"lat\"]` returns the latitude, wherever it is.")],
            trecho=P('farol = {"nome": "Farol", "lat": -5.21, "lon": -35.33}\nprint(farol["lat"])', 'lighthouse = {"name": "Lighthouse", "lat": -5.21, "lon": -35.33}\nprint(lighthouse["lat"])')),
        ideia(("A prensa do jogo", "The game's printing press"), [
            ("Aqui o Python roda de verdade, no seu navegador. A função `imprimir(...)` põe seus dados no mapa, com a tinta que você escolher.", "Python really runs here, in your browser. The function `stamp(...)` puts your data on the map, in the ink you choose."),
            ("Tintas: `\"mar\"`, `\"sol\"`, `\"urucum\"`, `\"mata\"`, `\"areia\"` e `\"tinta\"`.", "Inks: `\"sea\"`, `\"sun\"`, `\"annatto\"`, `\"forest\"`, `\"sand\"` and `\"ink\"`.")], quem="siri"),
    ], [
        codigo(("Imprima o farol no mapa. Ele fica 5,21° ao sul e 35,33° a oeste.", "Stamp the lighthouse on the map. It is 5.21° south and 35.33° west."),
               'farol = {"nome": "«Farol|Lighthouse»", "lat": ___, "lon": ___}\n\nimprimir(farol, tinta="urucum")',
               'farol = {"nome": "«Farol|Lighthouse»", "lat": -5.21, "lon": -35.33}\n\nimprimir(farol, tinta="urucum")',
               [('not (_perto(farol["lat"], -35.33) and _perto(farol["lon"], -5.21))', "O farol foi parar no meio do oceano: a latitude e a longitude estão trocadas.", "The lighthouse ended up mid-ocean: latitude and longitude are swapped."),
                ('farol["lat"] < 0 and farol["lon"] < 0', "Faltou um sinal de menos. Sul e oeste são negativos.", "A minus sign is missing. South and west are negative."),
                ('_perto(farol["lat"], -5.21) and _perto(farol["lon"], -35.33)', "O farol está perto, mas não no lugar. Confira os números do pedido.", "The lighthouse is close, but not in place. Check the numbers in the request."),
                ('len(_camadas) == 1', "Falta imprimir o farol no mapa.", "The lighthouse still has to be stamped on the map.")],
               [("O que é 5,21° ao sul em número negativo?", "What is 5.21° south as a negative number?"), ("Em Python a casa decimal é com ponto: `-5.21`.", "In Python, decimals use a point: `-5.21`."), ("Para Recife seria `\"lat\": -8.1, \"lon\": -34.9`. Faça igual com o farol.", "For Recife it would be `\"lat\": -8.1, \"lon\": -34.9`. Do the same for the lighthouse.")],
               ("O farol está de pé na ponta da enseada.", "The lighthouse stands at the tip of the cove."), pecas=["-5.21", "-35.33", "5.21", "35.33"], painel=ENS),
        codigo(("Agora uma lista de vilas. Percorra a lista e escreva o nome e a latitude de cada uma; depois imprima todas.", "Now a list of villages. Go through the list and print each name and latitude; then stamp them all."),
               '''vilas = [
    {"nome": "Barra Nova", "lat": -5.18, "lon": -35.63},
    {"nome": "Enseada", "lat": -5.29, "lon": -35.48},
    {"nome": "Boqueirão", "lat": -5.46, "lon": -35.34},
]

for vila in ___:
    print(vila["nome"], vila[___])

imprimir(vilas, tinta="mata", nome="«Vilas|Villages»")''',
               '''vilas = [
    {"nome": "Barra Nova", "lat": -5.18, "lon": -35.63},
    {"nome": "Enseada", "lat": -5.29, "lon": -35.48},
    {"nome": "Boqueirão", "lat": -5.46, "lon": -35.34},
]

for vila in vilas:
    print(vila["nome"], vila["lat"])

imprimir(vilas, tinta="mata", nome="«Vilas|Villages»")''',
               [('"-35.63" not in _saida', "Saiu a longitude. O pedido é a **latitude**.", "That is the longitude. The request is the **latitude**."),
                ('all(v in _saida for v in ("-5.18", "-5.29", "-5.46"))', "Faltou escrever a latitude de alguma vila.", "The latitude of some village is missing."),
                ('_camadas and len(_camadas[-1]["feicoes"]) == 3', "O mapa precisa das três vilas.", "The map needs all three villages.")],
               [("Que lista o `for` deve percorrer?", "Which list should the `for` go through?"), ("A chave da latitude no dicionário é `\"lat\"`, com aspas.", "The key for latitude in the dictionary is `\"lat\"`, with quotes."), ("Para faróis: `for f in farois:` e dentro `print(f[\"lat\"])`.", "For lighthouses: `for f in lights:` and inside `print(f[\"lat\"])`.")],
               ("Três vilas impressas de uma vez, cada uma no seu lugar.", "Three villages stamped at once, each in its place."), pecas=["vilas", '"lat"', '"lon"', "vila"], painel=ENS),
        escolha(("Por que `vila[\"lat\"]` é mais seguro que `vila[0]`?", "Why is `village[\"lat\"]` safer than `village[0]`?"), [
            op("Porque o nome diz qual número é, em qualquer ordem", "Because the name says which number it is, in any order", "Isso: com nome, trocar a ordem não troca o sentido.", "Exactly: with a name, changing the order does not change the meaning.", True),
            op("Porque buscar pelo nome roda bem mais rápido que pela posição", "Because looking up by name runs much faster than by position", "A velocidade é parecida. O ganho é de clareza.", "Speed is about the same. The gain is clarity."),
            op("Porque só dicionários vão para o mapa", "Because only dictionaries can go on the map", "Listas e pares também vão. A diferença é que neles você precisa lembrar a ordem.", "Lists and pairs can too. With them, though, you must remember the order.")],
            [("O que acontece se alguém montar a lista na outra ordem?", "What happens if someone builds the list in the other order?"), ("`vila[0]` pega o primeiro, seja ele qual for.", "`village[0]` takes the first one, whatever it is."), ("Com um nome, o código continua certo mesmo com os números em outra posição.", "With a name, the code stays right even if the numbers move.")],
            ("Dar nome às coisas evita metade dos erros de mapa.", "Naming things avoids half of all map errors.")),
    ], ("Guarde coordenadas **com nome**: `{\"lat\": ..., \"lon\": ...}`. Assim a ordem não engana.", "Store coordinates **with names**: `{\"lat\": ..., \"lon\": ...}`. That way order cannot fool you.")),

    licao(("Desconfiar do ponto", "Doubt the point"), 6, [
        ideia(("Todo mapa tem limites", "Every map has limits"), [
            ("A latitude só vai de -90 a 90. A longitude, de -180 a 180. Fora disso, o número está errado com certeza.", "Latitude only goes from -90 to 90. Longitude, from -180 to 180. Beyond that, the number is certainly wrong."),
            ("Dentro disso ainda pode estar errado. Por isso a gente cria uma **caixa**: os limites da região do trabalho.", "Within that it can still be wrong. So we draw a **box**: the limits of the region we are working in.")],
            termo=(("Caixa envolvente", "Bounding box"), ("O retângulo que contém a região: menor e maior longitude, menor e maior latitude. Em inglês, bounding box ou bbox.", "The rectangle that contains the region: smallest and largest longitude and latitude. Also called bbox."))),
        ideia(("Teste antes de confiar", "Test before trusting"), [
            ("O Python aceita a comparação dupla, como na matemática. Se der `False`, o ponto merece uma segunda olhada.", "Python accepts double comparisons, as in maths. If the result is `False`, the point deserves a second look.")], quem="iara",
            trecho=P("# dentro da faixa de latitude da enseada?\n-5.55 < lat < -4.95", "# inside the cove's latitude range?\n-5.55 < lat < -4.95")),
    ], [
        numero(("Quantos destes quatro pares são **impossíveis** em qualquer lugar da Terra? (latitude, longitude): `(-95, 20)`, `(45, 200)`, `(-5, -35)`, `(80, -170)`", "How many of these four pairs are **impossible** anywhere on Earth? (latitude, longitude): `(-95, 20)`, `(45, 200)`, `(-5, -35)`, `(80, -170)`"), 2,
               [("Qual é o maior valor que a latitude pode ter?", "What is the largest value latitude can have?"), ("Latitude de -90 a 90; longitude de -180 a 180.", "Latitude from -90 to 90; longitude from -180 to 180."), ("`(91, 0)` é impossível: passou do polo. Teste os quatro do mesmo jeito.", "`(91, 0)` is impossible: it is past the pole. Test all four the same way.")],
               ("-95 passa do polo Sul, e 200 passa da volta de 180. Os outros dois existem.", "-95 goes past the South Pole, and 200 goes past the 180 mark. The other two exist."),
               erros=[(3, "Olhe de novo `(80, -170)`: 80 é menor que 90, e -170 está dentro de -180. Fica no Ártico.", "Look again at `(80, -170)`: 80 is below 90, and -170 is within -180. It is in the Arctic."), (1, "Tem mais um. Confira também as longitudes.", "There is one more. Check the longitudes too.")]),
        codigo(("Um pescador mandou cinco pontos. Separe os que caem **dentro da caixa** da enseada: latitude entre -5.55 e -4.95, longitude entre -35.95 e -35.05.", "A fisher sent five points. Keep the ones that fall **inside the box** of the cove: latitude between -5.55 and -4.95, longitude between -35.95 and -35.05."),
               '''pontos = [
    {"nome": "A", "lat": -5.10, "lon": -35.20},
    {"nome": "B", "lat": -35.40, "lon": -5.15},
    {"nome": "C", "lat": -5.05, "lon": -35.60},
    {"nome": "D", "lat": 5.12, "lon": -35.45},
    {"nome": "E", "lat": -5.12, "lon": -35.38},
]

certos, suspeitos = [], []
for p in pontos:
    if -5.55 < ___ < -4.95 and -35.95 < ___ < -35.05:
        certos.append(p)
    else:
        suspeitos.append(p)

print("«certos|right»:", len(certos))
imprimir(certos, tinta="mata", nome="«Dentro da caixa|Inside the box»")
imprimir(suspeitos, tinta="urucum", nome="«Suspeitos|Suspects»")''',
               '''pontos = [
    {"nome": "A", "lat": -5.10, "lon": -35.20},
    {"nome": "B", "lat": -35.40, "lon": -5.15},
    {"nome": "C", "lat": -5.05, "lon": -35.60},
    {"nome": "D", "lat": 5.12, "lon": -35.45},
    {"nome": "E", "lat": -5.12, "lon": -35.38},
]

certos, suspeitos = [], []
for p in pontos:
    if -5.55 < p["lat"] < -4.95 and -35.95 < p["lon"] < -35.05:
        certos.append(p)
    else:
        suspeitos.append(p)

print("«certos|right»:", len(certos))
imprimir(certos, tinta="mata", nome="«Dentro da caixa|Inside the box»")
imprimir(suspeitos, tinta="urucum", nome="«Suspeitos|Suspects»")''',
               [('len(certos) > 0', "Nenhum ponto passou. A primeira faixa é a da **latitude** e a segunda é a da longitude.", "No point passed. The first range is **latitude** and the second is longitude."),
                ('sorted(p["nome"] for p in certos) == ["A", "C", "E"]', "Os pontos certos são três. Confira se você testou `lat` e `lon` do ponto `p`.", "Three points are right. Check that you tested `lat` and `lon` of the point `p`."),
                ('len(suspeitos) == 2', "Os suspeitos deveriam ser dois.", "There should be two suspects.")],
               [("Como você pega a latitude do ponto `p`?", "How do you get the latitude of point `p`?"), ("A primeira faixa, de -5.55 a -4.95, é de latitude.", "The first range, from -5.55 to -4.95, is latitude."), ("Para outra lista: `if 0 < v[\"alt\"] < 10 and 0 < v[\"larg\"] < 5:`. Aqui são `p[\"lat\"]` e `p[\"lon\"]`.", "For another list: `if 0 < v[\"h\"] < 10 and 0 < v[\"w\"] < 5:`. Here it is `p[\"lat\"]` and `p[\"lon\"]`.")],
               ("Os dois suspeitos caíram fora da folha: um está trocado, o outro perdeu o sinal de menos.", "The two suspects fell off the sheet: one is swapped, the other lost its minus sign."), pecas=['p["lat"]', 'p["lon"]', "p", "pontos"], painel=ENS),
        escolha(("O ponto D veio como `lat 5.12`. O que provavelmente aconteceu?", "Point D came as `lat 5.12`. What probably happened?"), [
            op("Perdeu o sinal: era 5,12° **sul**", "It lost its sign: it was 5.12° **south**", "Quem anotou escreveu 5,12 e esqueceu que sul é negativo.", "Whoever wrote it down put 5.12 and forgot that south is negative.", True),
            op("Latitude e longitude trocadas", "Latitude and longitude swapped", "Trocado seria `lat -35.45`. Aqui só o sinal está estranho.", "Swapped would be `lat -35.45`. Here only the sign is odd."),
            op("O ponto está certo, é uma ilha ao norte", "The point is right, it is an island to the north", "Pode existir algo lá, mas o pescador saiu da enseada, a mais de mil quilômetros.", "There might be something there, but the fisher left from the cove, over a thousand kilometres away.")],
            [("Compare com os vizinhos: o que muda?", "Compare with its neighbours: what changes?"), ("5,12 e -5,12 ficam em lados opostos do Equador.", "5.12 and -5.12 are on opposite sides of the Equator."), ("Um registro `lat 8.1` em Recife teria o mesmo defeito: faltou o menos.", "A record `lat 8.1` in Recife would have the same flaw: the minus is missing.")],
            ("Cada erro deixa uma pista. Sinal perdido espelha o ponto; ordem trocada joga para longe.", "Each mistake leaves a clue. A lost sign mirrors the point; a swapped order throws it far away.")),
    ], ("Antes de usar um ponto, passe por uma **caixa** com os limites da região.", "Before using a point, check it against a **box** with the region's limits.")),
]

DESAFIO = licao(("Coletas trocadas", "Swapped samples"), 8, [
    ideia(("O pedido da Dona Iara", "Dona Iara's request"), [
        ("A comunidade da enseada mede a água em seis pontos. Duas pessoas anotaram, cada uma numa ordem, e o mapa saiu com pontos no meio do Atlântico.", "The cove community tests the water at six points. Two people took notes, each in a different order, and the map came out with points in the middle of the Atlantic."),
        ("Conserte só o que está trocado, sem apagar nada e dizendo o que fez. Um ponto corrigido em segredo é um erro esperando a vez.", "Fix only what is swapped, delete nothing and say what you did. A point fixed in secret is a mistake waiting its turn.")], quem="iara"),
], [
    codigo(("Todos os pontos deveriam ter latitude perto de -5 e longitude perto de -35. Escreva o teste que descobre os trocados e a linha que destroca.", "Every point should have latitude near -5 and longitude near -35. Write the test that finds the swapped ones and the line that swaps them back."),
           '''coletas = [
    {"nome": "C1", "lat": -5.04, "lon": -35.72},
    {"nome": "C2", "lat": -35.55, "lon": -5.18},
    {"nome": "C3", "lat": -5.20, "lon": -35.44},
    {"nome": "C4", "lat": -5.13, "lon": -35.30},
    {"nome": "C5", "lat": -35.19, "lon": -5.25},
    {"nome": "C6", "lat": -5.38, "lon": -35.12},
]

total = 0
for c in coletas:
    if ___:  # como saber que este ponto está trocado? || how do you know this point is swapped?
        c["lat"], c["lon"] = ___
        total = total + 1

print("«pontos corrigidos|points fixed»:", total)
imprimir(coletas, tinta="mar", nome="«Coletas|Samples»")''',
           '''coletas = [
    {"nome": "C1", "lat": -5.04, "lon": -35.72},
    {"nome": "C2", "lat": -35.55, "lon": -5.18},
    {"nome": "C3", "lat": -5.20, "lon": -35.44},
    {"nome": "C4", "lat": -5.13, "lon": -35.30},
    {"nome": "C5", "lat": -35.19, "lon": -5.25},
    {"nome": "C6", "lat": -5.38, "lon": -35.12},
]

total = 0
for c in coletas:
    if c["lat"] < -30:  # latitude -35 não existe nesta enseada || latitude -35 does not exist in this cove
        c["lat"], c["lon"] = c["lon"], c["lat"]
        total = total + 1

print("«pontos corrigidos|points fixed»:", total)
imprimir(coletas, tinta="mar", nome="«Coletas|Samples»")''',
           [('len(coletas) == 6', "Não apague nenhuma coleta: são seis.", "Do not delete any sample: there are six."),
            ('total != 6', "Você destrocou todos, inclusive os que estavam certos. O teste precisa separar uns dos outros.", "You swapped them all, including the right ones. The test must tell them apart."),
            ('total > 0', "Nenhum ponto foi corrigido. Olhe a latitude de C2: em que ela difere das outras?", "No point was fixed. Look at the latitude of C2: how does it differ from the others?"),
            ('all(-6 < c["lat"] < -5 for c in coletas)', "Ainda tem coleta com latitude estranha.", "Some sample still has an odd latitude."),
            ('all(-36 < c["lon"] < -35 for c in coletas)', "As longitudes ainda não estão perto de -35. Na troca, os dois lados precisam vir em ordem inversa.", "The longitudes are not near -35 yet. In the swap, the two sides must come in reverse order."),
            ('total == 2', "O número de pontos corrigidos deveria ser 2.", "The number of fixed points should be 2.")],
           [("O que a latitude de um ponto trocado tem de diferente?", "What is different about the latitude of a swapped point?"), ("Nos trocados, `c[\"lat\"]` é menor que -30. E em Python dá para trocar dois valores numa linha só: `a, b = b, a`.", "In swapped ones, `c[\"lat\"]` is below -30. And Python can swap two values in one line: `a, b = b, a`."), ("Com altura e largura seria: `if v[\"alt\"] > 100:` e `v[\"alt\"], v[\"larg\"] = v[\"larg\"], v[\"alt\"]`.", "With height and width it would be: `if v[\"h\"] > 100:` and `v[\"h\"], v[\"w\"] = v[\"w\"], v[\"h\"]`.")],
           ("As seis coletas estão na água da enseada, e o relatório diz quantas foram corrigidas.", "All six samples are in the cove's water, and the report says how many were fixed."), pecas=['c["lat"] < -30', 'c["lon"], c["lat"]', 'c["lat"], c["lon"]', 'c["lon"] < -30'], painel=ENS),
    escolha(("No relatório, qual frase explica melhor o que foi feito?", "In the report, which sentence best explains what was done?"), [
        op("“C2 e C5 tinham latitude perto de -35, fora da enseada: eixos trocados, invertemos.”", "“C2 and C5 had latitudes near -35, outside the cove: swapped axes, so we reversed them.”", "Diz o quê, por quê e quais. Outra pessoa consegue conferir.", "It says what, why and which. Someone else can check it.", True),
        op("“Os dados foram limpos e revisados com cuidado, e agora todos os pontos estão corretos no mapa.”", "“The data was carefully cleaned and reviewed, and now every point is correct on the map.”", "Limpos como? Ninguém consegue conferir nem desfazer.", "Cleaned how? Nobody can check or undo it."),
        op("“Removemos os pontos com problema.”", "“We removed the problem points.”", "Nenhum ponto foi removido, e remover perderia duas coletas boas.", "No point was removed, and removing them would lose two good samples.")],
        [("Alguém conseguiria repetir o que você fez só lendo a frase?", "Could someone repeat what you did just by reading the sentence?"), ("Um bom registro diz o que mudou, em quais pontos e com que justificativa.", "A good record says what changed, in which points and why."), ("Exemplo: “O ponto 7 estava sem o sinal de sul; trocamos 8,1 por -8,1”.", "Example: “Point 7 was missing its south sign; we changed 8.1 to -8.1”.")],
        ("Corrigir e contar o que corrigiu fazem parte do mesmo trabalho.", "Fixing and telling what you fixed are part of the same job.")),
    numero(("Teste rápido: `Point(-48.5, -1.5)` no Shapely é Belém. Qual é a **longitude**?", "Quick check: `Point(-48.5, -1.5)` in Shapely is Belém. What is the **longitude**?"), -48.5,
           [("O Shapely segue a ordem do gráfico ou a das pessoas?", "Does Shapely follow chart order or people's order?"), ("`Point(x, y)`, e x é a longitude.", "`Point(x, y)`, and x is the longitude."), ("Em `Point(-60, -3.1)`, Manaus, a longitude é -60.", "In `Point(-60, -3.1)`, Manaus, the longitude is -60.")],
           ("x primeiro: longitude -48,5.", "x first: longitude -48.5."), tol=.001, unidade=("graus", "degrees"), erros=[(-1.5, "Essa é a latitude: Belém fica quase no Equador.", "That is the latitude: Belém is almost on the Equator.")]),
], ("Ponto trocado tem cura: ache pelo valor impossível, destroque e **registre o que fez**.", "Swapped points can be cured: spot the impossible value, swap back and **record what you did**."), quem="iara")
DESAFIO["entrega"] = P("As seis coletas estão no lugar, e a comunidade já pode comparar a água de um mês para o outro.", "All six samples are in place, and the community can now compare the water from one month to the next.")
