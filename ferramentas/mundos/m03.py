"""Mundo 03 · Shapes: pontos, linhas e polígonos com o Shapely, medidas e validade."""
from base import P, banca, cam, codigo, escolha, forma, ideia, licao, numero, op

MUNDO = {"numero": "03", "nome": "Shapes", "lugar": "mangue", "titulo": P("O contorno do mangue", "The outline of the mangrove"),
         "abertura": P("Um ninho é um ponto, uma trilha é uma linha, um mangue é uma área. Cada forma responde a uma pergunta.", "A nest is a point, a trail is a line, a mangrove is an area. Each shape answers a question."),
         "competencia": P("Pontos, linhas e polígonos com Shapely; medidas e validade", "Points, lines and polygons with Shapely; measures and validity")}
MET = {"unidade": "metros", "janela": [0, 0, 1200, 820]}
SH = ("shapely",)
RES = [(200, 150), (800, 120), (950, 480), (600, 650), (250, 520)]
POL = lambda ps: [[list(p) for p in [*ps, ps[0]]]]

LICOES = [
    licao(("Três formas bastam", "Three shapes are enough"), 4, [
        ideia(("Ponto, linha, polígono", "Point, line, polygon"), [
            ("Quase todo mapa é feito de três formas. O **ponto** marca um lugar. A **linha** liga lugares. O **polígono** cerca uma área.", "Almost every map is made of three shapes. A **point** marks a place. A **line** joins places. A **polygon** encloses an area."),
            ("A escolha depende da pergunta. Uma cidade é ponto num mapa do Brasil e polígono num mapa do bairro.", "The choice depends on the question. A city is a point on a map of Brazil and a polygon on a neighbourhood map.")],
            termo=(("Geometria", "Geometry"), ("A forma de uma coisa no mapa: ponto, linha ou polígono.", "The shape of a thing on the map: point, line or polygon."))),
        ideia(("O Shapely desenha", "Shapely draws"), [
            ("Shapely é a biblioteca do Python para formas. Ela recebe pares **(x, y)**. Neste mundo os números já estão em **metros**, contados a partir do canto do mangue.", "Shapely is Python's library for shapes. It takes **(x, y)** pairs. In this world the numbers are already in **metres**, counted from the corner of the mangrove.")], quem="siri",
            trecho=P("from shapely.geometry import Point, LineString, Polygon\nninho = Point(300, 200)", "from shapely.geometry import Point, LineString, Polygon\nnest = Point(300, 200)")),
    ], [
        banca(("Que forma responde a cada pergunta?", "Which shape answers each question?"),
              {"tipo": "classificar", "categorias": [{"id": "p", "texto": P("Ponto", "Point")}, {"id": "l", "texto": P("Linha", "Line")}, {"id": "a", "texto": P("Polígono", "Polygon")}], "itens": [
                  {"texto": P("Onde estão os ninhos?", "Where are the nests?"), "certa": "p", "fb": P("Só importa o lugar de cada ninho, não o tamanho dele.", "Only the place of each nest matters, not its size.")},
                  {"texto": P("Quantos metros tem a trilha?", "How many metres long is the trail?"), "certa": "l", "fb": P("Comprimento se mede numa linha.", "Length is measured on a line.")},
                  {"texto": P("Qual é o tamanho da área protegida?", "How big is the protected area?"), "certa": "a", "fb": P("Área só existe dentro de um contorno fechado.", "Area only exists inside a closed outline.")},
                  {"texto": P("Por onde passa o riacho?", "Where does the stream run?"), "certa": "l", "fb": P("O riacho é um caminho: linha. Viraria polígono se a pergunta fosse a largura.", "The stream is a path: a line. It would be a polygon if the question were its width.")}]},
              [("A pergunta quer um lugar, um comprimento ou um tamanho?", "Does the question want a place, a length or a size?"), ("Lugar: ponto. Comprimento: linha. Tamanho: polígono.", "Place: point. Length: line. Size: polygon."), ("“Quanto mede a cerca?” pede uma linha, mesmo que a cerca feche um terreno.", "“How long is the fence?” wants a line, even if the fence closes a plot.")],
              ("A pergunta vem antes, a forma vem depois.", "The question comes first, the shape comes after.")),
        codigo(("Crie as três formas do mangue: um ninho (ponto), a trilha (linha) e a lagoa (polígono).", "Create the three shapes of the mangrove: a nest (point), the trail (line) and the lagoon (polygon)."),
               '''from shapely.geometry import Point, LineString, Polygon

ninho = ___(300, 260)
trilha = ___([(100, 100), (400, 300), (700, 350), (1050, 640)])
lagoa = ___([(620, 460), (860, 480), (800, 660), (640, 620)])

print(ninho.geom_type, trilha.geom_type, lagoa.geom_type)
imprimir(lagoa, tinta="mar", nome="«Lagoa|Lagoon»")
imprimir(trilha, tinta="urucum", nome="«Trilha|Trail»")
imprimir(ninho, tinta="sol", nome="«Ninho|Nest»")''',
               '''from shapely.geometry import Point, LineString, Polygon

ninho = Point(300, 260)
trilha = LineString([(100, 100), (400, 300), (700, 350), (1050, 640)])
lagoa = Polygon([(620, 460), (860, 480), (800, 660), (640, 620)])

print(ninho.geom_type, trilha.geom_type, lagoa.geom_type)
imprimir(lagoa, tinta="mar", nome="«Lagoa|Lagoon»")
imprimir(trilha, tinta="urucum", nome="«Trilha|Trail»")
imprimir(ninho, tinta="sol", nome="«Ninho|Nest»")''',
               [('ninho.geom_type == "Point"', "O ninho é um lugar só: `Point`.", "The nest is a single place: `Point`."),
                ('trilha.geom_type == "LineString"', "A trilha é um caminho aberto: `LineString`. Com `Polygon` ela se fecharia sozinha.", "The trail is an open path: `LineString`. With `Polygon` it would close itself."),
                ('lagoa.geom_type == "Polygon"', "A lagoa tem dentro e fora: `Polygon`.", "The lagoon has an inside and an outside: `Polygon`.")],
               [("Qual das três formas tem começo e fim? Qual se fecha?", "Which shape has a start and an end? Which one closes?"), ("Os nomes estão na linha do `import`.", "The names are on the `import` line."), ("Uma estrada seria `LineString([(0, 0), (50, 80)])`.", "A road would be `LineString([(0, 0), (50, 80)])`.")],
               ("Três formas, três tintas. O mapa já conta uma história.", "Three shapes, three inks. The map already tells a story."), pacotes=SH, pecas=["Point", "LineString", "Polygon"], painel=MET),
        escolha(("O `Polygon` foi criado com quatro cantos. Quantos lados ele tem?", "The `Polygon` was created with four corners. How many sides does it have?"), [
            op("Quatro: o Shapely liga o último canto ao primeiro", "Four: Shapely joins the last corner to the first", "O contorno se fecha sozinho.", "The outline closes itself.", True),
            op("Três: sem repetir o primeiro canto, o contorno fica aberto", "Three: without repeating the first corner, the outline stays open", "Repetir é opcional. O polígono sempre se fecha.", "Repeating is optional. A polygon always closes."),
            op("Nenhum, é só uma lista de pontos", "None, it is just a list of points", "Uma lista não tem dentro. O polígono tem.", "A list has no inside. A polygon does.")],
            [("O que diferencia um polígono de uma linha?", "What makes a polygon different from a line?"), ("O polígono volta ao começo.", "A polygon returns to its start."), ("Com três cantos, `Polygon` dá um triângulo, com três lados.", "With three corners, `Polygon` gives a triangle, with three sides.")],
            ("Todo polígono fecha: o último canto volta ao primeiro.", "Every polygon closes: the last corner returns to the first.")),
    ], ("**Ponto** para lugar, **linha** para caminho, **polígono** para área. A pergunta escolhe a forma.", "**Point** for a place, **line** for a path, **polygon** for an area. The question picks the shape.")),

    licao(("Medir a forma", "Measuring the shape"), 5, [
        ideia(("Comprimento e área", "Length and area"), [
            ("Toda linha tem `length` e todo polígono tem `area`. O resultado vem na **unidade das coordenadas**: se elas estão em metros, o comprimento sai em metros e a área em metros quadrados.", "Every line has `length` and every polygon has `area`. The result comes in the **unit of the coordinates**: if they are in metres, length is in metres and area in square metres."),
            ("Se as coordenadas estivessem em graus, a área sairia em “graus quadrados”, que não existem no chão.", "If the coordinates were in degrees, the area would be in “square degrees”, which do not exist on the ground.")],
            termo=(("Hectare", "Hectare"), ("10.000 metros quadrados, um quadrado de 100 por 100 metros. Pouco mais que um campo de futebol.", "10,000 square metres, a square of 100 by 100 metres. A little more than a football pitch."))),
        ideia(("Perímetro também é length", "Perimeter is length too"), [
            ("Num polígono, `length` é a volta inteira do contorno. Serve para saber quanta cerca comprar, não o tamanho do terreno.", "On a polygon, `length` is the whole way round the outline. It tells you how much fence to buy, not how big the plot is.")], quem="siri"),
    ], [
        codigo(("Meça a trilha em metros e a reserva em **hectares**.", "Measure the trail in metres and the reserve in **hectares**."),
               '''from shapely.geometry import LineString, Polygon

trilha = LineString([(100, 100), (400, 300), (700, 350), (1050, 640)])
reserva = Polygon([(200, 150), (800, 120), (950, 480), (600, 650), (250, 520)])

metros = trilha.___
hectares = reserva.___ / ___

print("«Trilha|Trail»:", round(metros), "m")
print("«Reserva|Reserve»:", round(hectares, 1), "ha")
imprimir(reserva, tinta="mata", nome="«Reserva|Reserve»")
imprimir(trilha, tinta="urucum", nome="«Trilha|Trail»")''',
               '''from shapely.geometry import LineString, Polygon

trilha = LineString([(100, 100), (400, 300), (700, 350), (1050, 640)])
reserva = Polygon([(200, 150), (800, 120), (950, 480), (600, 650), (250, 520)])

metros = trilha.length
hectares = reserva.area / 10000

print("«Trilha|Trail»:", round(metros), "m")
print("«Reserva|Reserve»:", round(hectares, 1), "ha")
imprimir(reserva, tinta="mata", nome="«Reserva|Reserve»")
imprimir(trilha, tinta="urucum", nome="«Trilha|Trail»")''',
               [('metros > 0', "A linha não tem área, por isso deu zero. O comprimento é `length`.", "A line has no area, hence zero. Its length is `length`."),
                ('_perto(metros, trilha.length, .001)', "A primeira medida é o comprimento da trilha.", "The first measure is the length of the trail."),
                ('not _perto(hectares, reserva.length / 10000, .01)', "Você usou a volta do contorno. O tamanho da reserva é `area`.", "You used the outline's perimeter. The size of the reserve is `area`."),
                ('_perto(hectares, reserva.area / 10000, .001)', "Um hectare são 10.000 metros quadrados.", "A hectare is 10,000 square metres.")],
               [("Comprimento e área: como o Shapely chama cada um?", "Length and area: what does Shapely call them?"), ("`length` e `area`, sem parênteses. Depois divida os m² por 10.000.", "`length` and `area`, without brackets. Then divide the m² by 10,000."), ("Um lote: `lote.area / 10000` com 25.000 m² dá 2,5 ha.", "A plot: `plot.area / 10000` with 25,000 m² gives 2.5 ha.")],
               ("A trilha passa de um quilômetro e a reserva tem 29,3 hectares.", "The trail is over a kilometre and the reserve is 29.3 hectares."), pacotes=SH, pecas=["length", "area", "10000", "1000"], painel=MET),
        numero(("Um mangue mede **350.000 metros quadrados**. Quantos **hectares** são?", "A mangrove measures **350,000 square metres**. How many **hectares** is that?"), 35,
               [("Quantos m² cabem num hectare?", "How many m² fit in a hectare?"), ("Divida por 10.000.", "Divide by 10,000."), ("80.000 m² ÷ 10.000 = 8 hectares.", "80,000 m² ÷ 10,000 = 8 hectares.")],
               ("350.000 ÷ 10.000 = 35 hectares.", "350,000 ÷ 10,000 = 35 hectares."), unidade=("ha", "ha"), erros=[(350, "Você dividiu por mil. O hectare tem dez mil metros quadrados.", "You divided by a thousand. A hectare has ten thousand square metres."), (.35, "Isso é em **quilômetros quadrados**. O pedido é em hectares.", "That is in **square kilometres**. The request is in hectares.", .01)]),
        escolha(("Uma área foi calculada com longitude e latitude e deu **0,00231**. O que fazer?", "An area was computed with longitude and latitude and came out **0.00231**. What should you do?"), [
            op("Passar as coordenadas para metros e medir de novo", "Convert the coordinates to metres and measure again", "Graus quadrados não viram m² com uma multiplicação só. O próximo mundo mostra como.", "Square degrees do not turn into m² with one multiplication. The next world shows how.", True),
            op("Escrever 0,00231 km², porque o Shapely mede em quilômetros", "Write 0.00231 km², because Shapely measures in kilometres", "A conta não tinha quilômetros em lugar nenhum.", "There were no kilometres anywhere in the sum."),
            op("Multiplicar por 111", "Multiply by 111", "111 km é o tamanho de um grau em linha, e só da latitude. Área tem dois lados.", "111 km is the size of one degree along a line, and only for latitude. Area has two sides.")],
            [("Em que unidade estavam os números de entrada?", "What unit were the input numbers in?"), ("A medida sai na unidade da coordenada.", "The measure comes out in the coordinate's unit."), ("Se a entrada fosse em pés, a área sairia em pés quadrados.", "If the input were in feet, the area would be in square feet.")],
            ("Medida boa começa com coordenada em metros.", "A good measurement starts with coordinates in metres.")),
    ], ("`length` e `area` saem na **unidade das coordenadas**. 1 hectare = 10.000 m².", "`length` and `area` come out in the **unit of the coordinates**. 1 hectare = 10,000 m².")),

    licao(("O contorno torto", "The twisted outline"), 6, [
        ideia(("Quando a cerca se cruza", "When the fence crosses itself"), [
            ("A ordem dos cantos importa. Se alguém anota o segundo canto depois do terceiro, a linha se cruza e o polígono vira uma gravata-borboleta. Ele é **inválido**.", "The order of the corners matters. If someone writes the second corner after the third, the line crosses itself and the polygon becomes a bow tie. It is **invalid**."),
            ("O pior: a área continua saindo, só que errada. Nenhum aviso aparece.", "The worst part: the area still comes out, just wrong. No warning appears.")],
            termo=(("Geometria válida", "Valid geometry"), ("Um contorno que não se cruza nem se sobrepõe. No Shapely, `is_valid` responde True ou False.", "An outline that does not cross or overlap itself. In Shapely, `is_valid` answers True or False."))),
        ideia(("Conserto automático tem limite", "Automatic repair has limits"), [
            ("`make_valid` transforma um contorno torto em formas válidas. Só que ele não sabe qual era a sua intenção: da gravata, faz dois triângulos.", "`make_valid` turns a twisted outline into valid shapes. But it does not know what you meant: from the bow tie it makes two triangles."),
            ("Quando a ordem dos cantos está errada, o conserto certo é **arrumar a ordem**.", "When the corners are in the wrong order, the right repair is to **fix the order**.")], quem="iara"),
    ], [
        banca(("Alguém anotou os cantos fora de ordem. Reordene até o contorno parar de se cruzar.", "Someone wrote the corners out of order. Reorder them until the outline stops crossing itself."),
              {"tipo": "vertices", "mapa": MET, "pontos": [[200, 150, P("Pedra", "Rock")], [600, 650, P("Ponte", "Bridge")], [800, 120, P("Cajueiro", "Cashew tree")], [950, 480, P("Barco velho", "Old boat")], [250, 520, P("Poço", "Well")]],
               "ok": P("O contorno dá a volta no mangue sem pisar nele mesmo.", "The outline goes round the mangrove without stepping on itself."), "fb": P("Ainda tem um cruzamento. Imagine-se caminhando de canto em canto: em algum trecho você corta caminho pelo meio.", "There is still a crossing. Imagine walking from corner to corner: somewhere you cut through the middle.")},
              [("Se você andasse pela beira, qual canto viria depois da Pedra?", "If you walked along the edge, which corner would come after the Rock?"), ("Dê a volta sempre para o mesmo lado: Pedra, Cajueiro, Barco velho…", "Keep going round the same way: Rock, Cashew tree, Old boat…"), ("Num quadrado com cantos 1, 3, 2, 4, trocar o 3 com o 2 desfaz o cruzamento.", "In a square with corners 1, 3, 2, 4, swapping 3 and 2 undoes the crossing.")],
              ("Contorno se escreve na ordem de quem caminha pela beira.", "Write an outline in the order of someone walking the edge.")),
        codigo(("Teste a validade dos dois contornos e compare as áreas. Qual número você entregaria?", "Test the validity of both outlines and compare the areas. Which number would you hand in?"),
               '''from shapely.geometry import Polygon
from shapely.validation import explain_validity

torto = Polygon([(200, 150), (600, 650), (800, 120), (950, 480), (250, 520)])
certo = Polygon([(200, 150), (800, 120), (950, 480), (600, 650), (250, 520)])

for forma in (torto, certo):
    print(forma.___, round(forma.area), "m²", explain_validity(forma))

entregar = ___
imprimir(entregar, tinta="mata", nome="«Contorno entregue|Outline handed in»")''',
               '''from shapely.geometry import Polygon
from shapely.validation import explain_validity

torto = Polygon([(200, 150), (600, 650), (800, 120), (950, 480), (250, 520)])
certo = Polygon([(200, 150), (800, 120), (950, 480), (600, 650), (250, 520)])

for forma in (torto, certo):
    print(forma.is_valid, round(forma.area), "m²", explain_validity(forma))

entregar = certo
imprimir(entregar, tinta="mata", nome="«Contorno entregue|Outline handed in»")''',
               [('"False" in _saida and "True" in _saida', "Falta perguntar a cada forma se ela é válida, com `is_valid`.", "Each shape still has to be asked whether it is valid, with `is_valid`."),
                ('entregar.is_valid', "Você entregou o contorno que se cruza. A área dele está errada.", "You handed in the outline that crosses itself. Its area is wrong."),
                ('_perto(entregar.area, 293250, .02)', "Entregue o contorno certo inteiro.", "Hand in the whole correct outline.")],
               [("Como o Shapely responde se a forma é válida?", "How does Shapely tell whether a shape is valid?"), ("`is_valid`, sem parênteses. Depois, entregue a forma que respondeu `True`.", "`is_valid`, without brackets. Then hand in the shape that answered `True`."), ("Com um lote: `print(lote.is_valid)`; se der False, `explain_validity(lote)` diz onde cruza.", "With a plot: `print(plot.is_valid)`; if False, `explain_validity(plot)` says where it crosses.")],
               ("O contorno torto perdia mais de dois terços da área, sem reclamar.", "The twisted outline was losing more than two thirds of the area, without complaint."), pacotes=SH, pecas=["is_valid", "area", "certo", "torto"], painel=MET),
        escolha(("A gravata-borboleta passou por `make_valid` e virou dois triângulos válidos. O trabalho acabou?", "The bow tie went through `make_valid` and became two valid triangles. Is the job done?"), [
            op("Não: válido não é correto. Falta conferir a ordem dos cantos", "No: valid is not correct. The corner order still needs checking", "Válido quer dizer que a conta funciona, não que a forma está certa.", "Valid means the sums work, not that the shape is right.", True),
            op("Sim: `is_valid` deu True, então a forma é a mesma do terreno medido", "Yes: `is_valid` gave True, so the shape matches the plot that was surveyed", "O teste vê cruzamento. Ele não sabe como é o terreno.", "The test sees crossings. It does not know what the plot looks like."),
            op("Sim, desde que a área seja maior que zero", "Yes, as long as the area is above zero", "A área do torto também era maior que zero.", "The twisted one's area was above zero too.")],
            [("O que `make_valid` sabe sobre o mangue de verdade?", "What does `make_valid` know about the real mangrove?"), ("Ele só mexe na geometria. A intenção é sua.", "It only changes the geometry. The intention is yours."), ("Um corretor pode deixar a frase sem erro e ainda assim com outro sentido.", "A spell checker can leave a sentence without errors and still with another meaning.")],
            ("Válido é o mínimo. Certo é o que combina com o chão.", "Valid is the minimum. Right is what matches the ground.")),
    ], ("Contorno que se cruza dá **área errada sem avisar**. Teste `is_valid` e arrume a ordem dos cantos.", "An outline that crosses itself gives a **wrong area without warning**. Test `is_valid` and fix the corner order.")),

    licao(("Dentro, fora e na beira", "Inside, outside and on the edge"), 6, [
        ideia(("Perguntar para a forma", "Asking the shape"), [
            ("As formas conversam. `reserva.contains(ninho)` pergunta se a reserva contém o ninho. `trilha.intersects(lagoa)` pergunta se as duas se tocam em algum lugar.", "Shapes talk to each other. `reserve.contains(nest)` asks whether the reserve contains the nest. `trail.intersects(lagoon)` asks whether the two touch anywhere."),
            ("A resposta é `True` ou `False`.", "The answer is `True` or `False`.")],
            termo=(("Predicado espacial", "Spatial predicate"), ("Uma pergunta de sim ou não entre duas formas: contém, cruza, toca.", "A yes or no question between two shapes: contains, crosses, touches."))),
        ideia(("A cerca é de quem?", "Whose is the fence?"), [
            ("Um ponto exatamente **em cima** do limite não está dentro: `contains` responde `False`. Já `intersects` responde `True`, porque encostar conta.", "A point exactly **on** the boundary is not inside: `contains` answers `False`. But `intersects` answers `True`, because touching counts."),
            ("Quem decide se a beira vale é a regra do problema, não o computador.", "Whether the edge counts is decided by the rule of the problem, not by the computer.")], quem="siri"),
    ], [
        codigo(("Quais ninhos estão dentro da reserva? Separe os protegidos dos que ficaram de fora.", "Which nests are inside the reserve? Separate the protected ones from those left out."),
               '''from shapely.geometry import Point, Polygon

reserva = Polygon([(200, 150), (800, 120), (950, 480), (600, 650), (250, 520)])
ninhos = [Point(300, 260), Point(520, 420), Point(900, 200), Point(700, 540), Point(120, 600)]

dentro = [n for n in ninhos if reserva.___(n)]
fora = [n for n in ninhos if not ___]

print("«dentro|inside»:", len(dentro), "«fora|outside»:", len(fora))
imprimir(reserva, tinta="mata", nome="«Reserva|Reserve»")
imprimir(dentro, tinta="sol", nome="«Ninhos protegidos|Protected nests»")
imprimir(fora, tinta="urucum", nome="«Ninhos de fora|Nests outside»")''',
               '''from shapely.geometry import Point, Polygon

reserva = Polygon([(200, 150), (800, 120), (950, 480), (600, 650), (250, 520)])
ninhos = [Point(300, 260), Point(520, 420), Point(900, 200), Point(700, 540), Point(120, 600)]

dentro = [n for n in ninhos if reserva.contains(n)]
fora = [n for n in ninhos if not reserva.contains(n)]

print("«dentro|inside»:", len(dentro), "«fora|outside»:", len(fora))
imprimir(reserva, tinta="mata", nome="«Reserva|Reserve»")
imprimir(dentro, tinta="sol", nome="«Ninhos protegidos|Protected nests»")
imprimir(fora, tinta="urucum", nome="«Ninhos de fora|Nests outside»")''',
               [('len(dentro) > 0', "Ninguém ficou dentro. Quem contém quem? A reserva contém o ninho: `contains`.", "Nobody is inside. Who contains whom? The reserve contains the nest: `contains`."),
                ('len(dentro) + len(fora) == len(ninhos)', "A soma não fecha: todo ninho precisa estar dentro ou fora, uma vez só.", "The sum does not add up: every nest must be inside or outside, once."),
                ('len(dentro) == 3', "Três ninhos ficam dentro da reserva.", "Three nests are inside the reserve.")],
               [("Qual pergunta a reserva faz a cada ninho?", "What question does the reserve ask each nest?"), ("`contains`. E o segundo teste é o mesmo, com `not` na frente.", "`contains`. And the second test is the same, with `not` in front."), ("Para barcos num porto: `[b for b in barcos if porto.contains(b)]`.", "For boats in a harbour: `[b for b in boats if harbour.contains(b)]`.")],
               ("Três protegidos, dois de fora, cinco no total: a conta fecha.", "Three protected, two outside, five in total: the sum adds up."), pacotes=SH, pecas=["contains", "within", "reserva.contains(n)", "n"], painel=MET),
        escolha(("Um ninho foi marcado exatamente em cima da linha do limite. `reserva.contains(ninho)` devolve o quê?", "A nest was marked exactly on the boundary line. What does `reserve.contains(nest)` return?"), [
            op("False: na beira não é dentro", "False: on the edge is not inside", "Para aceitar a beira, use `covers` ou `intersects`, e escreva essa regra no relatório.", "To accept the edge, use `covers` or `intersects`, and write that rule in the report.", True),
            op("True: a linha faz parte da reserva", "True: the line is part of the reserve", "É o que muita gente espera. `contains` exige estar no miolo.", "That is what many expect. `contains` requires being in the interior."),
            op("Dá erro", "It raises an error", "Não dá erro, e por isso engana: a resposta vem quieta.", "It does not, and that is why it misleads: the answer comes quietly.")],
            [("A beira conta como dentro?", "Does the edge count as inside?"), ("`contains` só aceita o miolo.", "`contains` only accepts the interior."), ("Pisar na linha da quadra: em alguns jogos vale, em outros não. A regra precisa ser dita.", "Stepping on the court line: in some games it counts, in others not. The rule must be stated.")],
            ("Limite é decisão. Escreva qual regra você usou.", "The boundary is a decision. Write down which rule you used.")),
        numero(("De 12 ninhos, `contains` deu `True` para 7. Dois outros estão bem em cima do limite. Quantos `intersects` acharia?", "Of 12 nests, `contains` was `True` for 7. Two others are right on the boundary. How many would `intersects` find?"), 9,
               [("`intersects` aceita quem encosta?", "Does `intersects` accept those that touch?"), ("Os de dentro mais os da beira.", "Those inside plus those on the edge."), ("Com 4 dentro e 1 na beira, `intersects` acharia 5.", "With 4 inside and 1 on the edge, `intersects` would find 5.")],
               ("7 de dentro + 2 da beira = 9.", "7 inside + 2 on the edge = 9."), erros=[(7, "Esse é o resultado de `contains`. O `intersects` também aceita a beira.", "That is the `contains` result. `intersects` also accepts the edge."), (12, "Três ninhos nem encostam na reserva.", "Three nests do not even touch the reserve.")]),
    ], ("`contains` quer o **miolo**; `intersects` aceita **encostar**. A regra da beira precisa estar escrita.", "`contains` wants the **interior**; `intersects` accepts **touching**. The edge rule must be written down.")),
]

DESAFIO = licao(("A trilha na área protegida", "The trail in the protected area"), 10, [
    ideia(("Placas de aviso", "Warning signs"), [
        ("A comunidade vai pôr uma placa a cada 100 metros de trilha **dentro** da área protegida. Quantos metros são? O arquivo que chegou tem o contorno torto.", "The community will put a sign every 100 metres of trail **inside** the protected area. How many metres is that? The file that came in has a twisted outline."),
        ("`a.intersection(b)` devolve o pedaço que as duas formas têm em comum.", "`a.intersection(b)` returns the piece that both shapes share.")], quem="iara"),
], [
    codigo(("Escreva os cantos da reserva na ordem certa, confira a validade e recorte a trilha.", "Write the reserve's corners in the right order, check validity and cut the trail."),
           '''from shapely.geometry import LineString, Polygon

trilha = LineString([(100, 100), (400, 300), (700, 350), (1050, 640)])
pedra, ponte, cajueiro = (200, 150), (600, 650), (800, 120)
barco, poco = (950, 480), (250, 520)

# chegou assim, torto: pedra, ponte, cajueiro, barco, poco || it came like this, twisted: rock, bridge, cashew, boat, well
reserva = Polygon([pedra, ___, ___, ___, poco])
print("«válida|valid»:", reserva.is_valid)

trecho = trilha.___(reserva)
print("«trilha dentro da reserva|trail inside the reserve»:", round(trecho.length), "m")

imprimir(reserva, tinta="mata", nome="«Área protegida|Protected area»")
imprimir(trilha, tinta="mar", nome="«Trilha inteira|Whole trail»")
imprimir(trecho, tinta="urucum", nome="«Trecho protegido|Protected stretch»")''',
           '''from shapely.geometry import LineString, Polygon

trilha = LineString([(100, 100), (400, 300), (700, 350), (1050, 640)])
pedra, ponte, cajueiro = (200, 150), (600, 650), (800, 120)
barco, poco = (950, 480), (250, 520)

# chegou assim, torto: pedra, ponte, cajueiro, barco, poco || it came like this, twisted: rock, bridge, cashew, boat, well
reserva = Polygon([pedra, cajueiro, barco, ponte, poco])
print("«válida|valid»:", reserva.is_valid)

trecho = trilha.intersection(reserva)
print("«trilha dentro da reserva|trail inside the reserve»:", round(trecho.length), "m")

imprimir(reserva, tinta="mata", nome="«Área protegida|Protected area»")
imprimir(trilha, tinta="mar", nome="«Trilha inteira|Whole trail»")
imprimir(trecho, tinta="urucum", nome="«Trecho protegido|Protected stretch»")''',
           [('reserva.is_valid', "O contorno ainda se cruza. Caminhe pela beira: pedra, cajueiro, barco…", "The outline still crosses itself. Walk the edge: rock, cashew, boat…"),
            ('_perto(reserva.area, 293250, .01)', "O contorno é válido, mas não é a reserva inteira. Use os cinco cantos.", "The outline is valid, but not the whole reserve. Use all five corners."),
            ('hasattr(trecho, "geom_type") and trecho.geom_type == "LineString"', "O trecho precisa ser um pedaço da linha: `intersection`. O `intersects` só responde sim ou não.", "The stretch must be a piece of line: `intersection`. `intersects` only answers yes or no."),
            ('trecho.length < trilha.length and _perto(trecho.length, trilha.intersection(reserva).length, .001)', "O trecho é só a parte da trilha dentro da reserva.", "The stretch is only the part of the trail inside the reserve.")],
           [("Por onde você andaria saindo da Pedra, sem cortar pelo meio?", "Which way would you walk from the rock, without cutting through?"), ("Pedra, cajueiro, barco, ponte, poço. E o recorte é `intersection`.", "rock, cashew, boat, bridge, well. And the cut is `intersection`."), ("Um rio dentro de um município: `rio.intersection(municipio).length`.", "A river inside a municipality: `river.intersection(municipality).length`.")],
           ("O pedaço vermelho é a trilha que precisa das placas.", "The red piece is the trail that needs the signs."), pacotes=SH, pecas=["cajueiro", "barco", "ponte", "intersection", "intersects"], painel=MET),
    numero(("O trecho deu uns **790 metros**. Com uma placa no começo e outra a cada 100 metros, quantas placas inteiras cabem?", "The stretch is about **790 metres**. With one sign at the start and another every 100 metres, how many signs are needed?"), 8,
           [("Quantos intervalos de 100 m cabem em 790?", "How many 100 m gaps fit in 790?"), ("Cabem 7 intervalos. E a placa do começo?", "7 gaps fit. What about the sign at the start?"), ("Em 250 metros: 0, 100 e 200. São 3 placas.", "In 250 metres: 0, 100 and 200. That is 3 signs.")],
           ("7 intervalos mais a placa do começo: 8.", "7 gaps plus the first sign: 8."), erros=[(7, "Faltou contar a placa do começo da trilha.", "You missed the sign at the start of the trail."), (7.9, "Placa não se corta. Conte as que cabem inteiras, com a do começo.", "You cannot cut a sign. Count whole ones, including the first.", .05)]),
    escolha(("Como registrar o conserto do contorno?", "How should the outline repair be recorded?"), [
        op("“O contorno se cruzava. Reordenamos os cantos pela beira; a área passou a 29,3 ha.”", "“The outline crossed itself. We reordered the corners along the edge; the area is now 29.3 ha.”", "Diz o defeito, o conserto e o efeito no número.", "It states the flaw, the repair and the effect on the number.", True),
        op("“Usamos make_valid e funcionou: o programa não mostra mais nenhum erro de geometria no contorno.”", "“We used make_valid and it worked: the program no longer shows any geometry error in the outline.”", "Você não usou, e ele teria mudado a forma da reserva.", "You did not, and it would have changed the reserve's shape."),
        op("Não precisa: agora está certo", "No need: it is right now", "Quem abrir o arquivo antigo vai achar outra área e não vai saber por quê.", "Whoever opens the old file will find another area and will not know why.")],
        [("Quem pegar o arquivo antigo vai entender a diferença?", "Will someone with the old file understand the difference?"), ("Bom registro: defeito, conserto, efeito.", "A good record: flaw, repair, effect."), ("“A linha 12 tinha vírgula no lugar do ponto; corrigimos e o total subiu 3%.”", "“Row 12 had a comma instead of a point; we fixed it and the total rose 3%.”")],
        ("Dado consertado viaja com a história do conserto.", "Repaired data travels with the story of its repair.")),
], ("Conserte o contorno, confira `is_valid` e recorte com `intersection`. **Registre o conserto.**", "Repair the outline, check `is_valid` and cut with `intersection`. **Record the repair.**"), quem="iara")
DESAFIO["entrega"] = P("A reserva tem um contorno que fecha, e a comunidade sabe quantas placas pintar.", "The reserve has an outline that closes, and the community knows how many signs to paint.")
