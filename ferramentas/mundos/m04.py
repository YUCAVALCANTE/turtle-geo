"""Mundo 04 · Projections: sistemas de referência, reprojeção com pyproj e distorção de área."""
import json

from base import FONTES, P, banca, codigo, escolha, forma, ideia, licao, numero, op

MUNDO = {"numero": "04", "nome": "Projections", "lugar": "serra", "titulo": P("A serra na folha plana", "The hills on a flat sheet"),
         "abertura": P("Não dá para achatar uma laranja sem rasgar a casca. Todo mapa plano escolhe o que vai deformar.", "You cannot flatten an orange without tearing the peel. Every flat map chooses what to distort."),
         "competencia": P("Sistemas de referência (CRS), reprojeção e distorção", "Reference systems (CRS), reprojection and distortion")}
PY = ("pyproj",)
_J = json.loads((FONTES / "projecoes.json").read_text(encoding="utf-8"))
SERRA = {"janela": [-51.26, -29.54, -50.96, -29.29]}


def _lado(nome):
    """Brasil e Groenlândia na mesma escala, um ao lado do outro."""
    d = _J[nome]
    fs, x = [], 0
    for k, rot in (("BRA", ("Brasil", "Brazil")), ("GRL", ("Groenlândia", "Greenland"))):
        a = d[k]["anel"]
        x0, y0 = min(p[0] for p in a), (min(p[1] for p in a) + max(p[1] for p in a)) / 2
        an = [[(p[0] - x0) / 1000 + x, (p[1] - y0) / 1000] for p in a]
        an = [[round(u), round(v)] for u, v in an]
        x = max(p[0] for p in an) + 500
        fs.append({"tinta": "mata" if k == "BRA" else "sol", "nome": P(*rot), "feicoes": [forma("Polygon", [[*an, an[0]]])]})
    return fs


_n = lambda v: P(f"{v:.1f} milhões de km²".replace(".", ","), f"{v:.1f} million km²")


def _versao(nome, rot, fb, ok=False):
    d = _J[nome]
    return {"rotulo": P(*rot), "ok": ok, "fb": P(*fb), "mapa": {"unidade": "metros", "semEscala": True, "camadas": _lado(nome), "titulo": P("Brasil e Groenlândia, em quilômetros de papel", "Brazil and Greenland, in paper kilometres")},
            "numeros": [[P("Brasil neste mapa", "Brazil on this map"), _n(d["BRA"]["area"])], [P("Groenlândia neste mapa", "Greenland on this map"), _n(d["GRL"]["area"])], [P("No chão", "On the ground"), P("8,4 e 2,2 milhões de km²", "8.4 and 2.2 million km²")]]}


CIDADE = '''from pyproj import Transformer
from shapely.geometry import Polygon

cidade = Polygon([(-51.20, -29.36), (-51.08, -29.33), (-51.02, -29.42), (-51.10, -29.50), (-51.19, -29.46)])

def reprojetar(forma, destino):
    t = Transformer.from_crs(4326, destino, always_xy=True)
    return Polygon([t.transform(x, y) for x, y in forma.exterior.coords])
'''

LICOES = [
    licao(("A casca da laranja", "The orange peel"), 5, [
        ideia(("Todo mapa plano mente um pouco", "Every flat map lies a little"), [
            ("A Terra é redonda e o papel é plano. Passar de um para o outro é uma **projeção**, e toda projeção estica alguma coisa: a área, a forma, a distância ou a direção.", "Earth is round and paper is flat. Going from one to the other is a **projection**, and every projection stretches something: area, shape, distance or direction."),
            ("Não existe projeção certa para tudo. Existe a que preserva aquilo que a sua pergunta mede.", "There is no projection that is right for everything. There is one that preserves what your question measures.")],
            termo=(("Projeção", "Projection"), ("A receita matemática que leva a superfície curva da Terra para o plano.", "The mathematical recipe that takes Earth's curved surface to a flat plane."))),
        ideia(("O mapa do celular", "The map on your phone"), [
            ("Os mapas da internet usam a **Web Mercator**. Ela mantém os ângulos das ruas, ótimo para navegar. Em troca, aumenta tudo o que fica longe do Equador.", "Internet maps use **Web Mercator**. It keeps street angles, great for navigation. In exchange, it enlarges everything far from the Equator.")], quem="siri"),
    ], [
        banca(("Compare o Brasil com a Groenlândia nas três versões. Fique com a que serve para **comparar áreas**.", "Compare Brazil with Greenland in the three versions. Keep the one that works for **comparing areas**."),
              {"tipo": "comparar", "mapa": {}, "legenda": P("Projeção", "Projection"), "opcoes": [
                  _versao("mercator", ("Web Mercator", "Web Mercator"), ("Aqui a Groenlândia parece quatro vezes maior que o Brasil. No chão, é quatro vezes **menor**.", "Here Greenland looks four times larger than Brazil. On the ground it is four times **smaller**.")),
                  _versao("graus", ("Graus desenhados direto", "Degrees drawn as they are"), ("Um grau de longitude lá em cima foi desenhado do tamanho de um grau no Equador. A Groenlândia ficou larga demais.", "A degree of longitude up there was drawn as wide as one at the Equator. Greenland came out far too wide.")),
                  _versao("equivalente", ("Cilíndrica de áreas iguais", "Cylindrical equal-area"), ("Os números batem com o chão. A forma ficou espremida: foi o preço pago.", "The numbers match the ground. The shape got squashed: that was the price."), True)]},
              [("Em qual versão os números do mapa batem com os do chão?", "In which version do the map numbers match the ground?"), ("Compare a linha “neste mapa” com a linha “no chão”.", "Compare the “on this map” rows with the “on the ground” row."), ("Se um mapa mostrasse a Argentina com o dobro dos seus 2,8 milhões de km², ele não serviria para comparar áreas.", "If a map showed Argentina at twice its 2.8 million km², it would not do for comparing areas.")],
              ("Para comparar tamanhos, use uma projeção que preserva área.", "To compare sizes, use a projection that preserves area."),
              previsao=(("No chão, qual é maior?", "On the ground, which is larger?"), [("A Groenlândia, bem maior", "Greenland, by far"), ("Quase iguais", "About the same"), ("O Brasil, bem maior", "Brazil, by far")], 2, ("O Brasil tem 8,5 milhões de km²; a Groenlândia, 2,2 milhões. É o mapa da internet que engana.", "Brazil has 8.5 million km²; Greenland, 2.2 million. It is the internet map that misleads."))),
        escolha(("Você vai desenhar um mapa para comparar o **tamanho** das reservas de norte a sul do Brasil. O que a projeção precisa preservar?", "You will draw a map comparing the **size** of reserves from north to south Brazil. What must the projection preserve?"), [
            op("A área", "Area", "É o que a pergunta mede. A forma pode ceder um pouco.", "That is what the question measures. Shape can give a little.", True),
            op("Os ângulos das ruas", "Street angles", "Isso ajuda quem navega. Reserva grande no sul sairia ainda maior.", "That helps people navigate. A big southern reserve would look even bigger."),
            op("As cores", "Colours", "Cor é escolha sua, a projeção não mexe nela.", "Colour is your choice; projection does not touch it.")],
            [("O que a pergunta mede?", "What does the question measure?"), ("Comparar tamanho é comparar área.", "Comparing size means comparing area."), ("Para um mapa de rumos de navio, a resposta seria ângulo.", "For a map of ship headings, the answer would be angle.")],
            ("A pergunta escolhe a projeção.", "The question picks the projection.")),
        numero(("Na Web Mercator, uma praça em Porto Alegre aparece com **134 m²** para cada 100 m² de verdade. Uma área lida como 6.700 m² nesse mapa tem quantos **m²** no chão?", "On Web Mercator, a square in Porto Alegre shows **134 m²** for every real 100 m². An area read as 6,700 m² on that map is how many **m²** on the ground?"), 5000,
               [("O número do mapa está inflado. O real é maior ou menor?", "The map number is inflated. Is the real one larger or smaller?"), ("Divida por 1,34.", "Divide by 1.34."), ("Com 268 m² no mapa: 268 ÷ 1,34 = 200 m² no chão.", "With 268 m² on the map: 268 ÷ 1.34 = 200 m² on the ground.")],
               ("6.700 ÷ 1,34 = 5.000 m².", "6,700 ÷ 1.34 = 5,000 m²."), tol=10, unidade=("m²", "m²"), erros=[(8978, "Você multiplicou. O mapa já exagerou, então o chão é menor.", "You multiplied. The map already exaggerates, so the ground is smaller.", 10)]),
    ], ("Toda projeção **deforma alguma coisa**. Escolha a que preserva o que você vai medir.", "Every projection **distorts something**. Choose the one that preserves what you will measure.")),

    licao(("O RG das coordenadas", "The coordinates' ID card"), 5, [
        ideia(("O que é CRS", "What a CRS is"), [
            ("Os números `241723, 9423645` são um lugar? Só se vierem com o **CRS**, o sistema de referência: a receita que diz qual projeção, que unidade e de onde se começa a contar.", "Are the numbers `241723, 9423645` a place? Only if they come with their **CRS**, the coordinate reference system: the recipe that says which projection, which unit and where counting starts."),
            ("Cada CRS tem um código **EPSG**, como um RG.", "Each CRS has an **EPSG** code, like an ID card.")],
            termo=(("CRS e EPSG", "CRS and EPSG"), ("CRS é o sistema de referência das coordenadas. EPSG é o número que o identifica, igual em qualquer programa.", "CRS is the coordinates' reference system. EPSG is the number that identifies it, the same in every program."))),
        ideia(("Cinco códigos que resolvem quase tudo", "Five codes that solve almost everything"), [
            ("`4326`: graus, o do GPS. `3857`: Web Mercator, para mapa de fundo na internet.", "`4326`: degrees, the GPS one. `3857`: Web Mercator, for internet basemaps."),
            ("`31985`, `31982` e vizinhos: **UTM** em metros, uma faixa de 6° cada, ótimos para uma cidade. `5880`: policônica, em metros, para desenhar o Brasil inteiro.", "`31985`, `31982` and neighbours: **UTM** in metres, one 6° strip each, great for a city. `5880`: polyconic, in metres, for drawing the whole of Brazil."),
            ("Os mapas do IBGE vêm em `4674`: também em graus, no sistema brasileiro, o SIRGAS 2000. Os números quase não mudam em relação ao `4326`, mas o código é outro e precisa ir junto.", "Maps from IBGE, Brazil's statistics office, come in `4674`: also in degrees, in the Brazilian system, SIRGAS 2000. The numbers barely differ from `4326`, but the code is another one and has to travel with the file.")], quem="iara"),
    ], [
        banca(("Que tipo de CRS atende cada pedido?", "Which kind of CRS suits each request?"),
              {"tipo": "classificar", "categorias": [{"id": "g", "texto": P("4326 (graus)", "4326 (degrees)")}, {"id": "u", "texto": P("UTM da região (metros)", "Local UTM (metres)")}, {"id": "w", "texto": P("3857 (internet)", "3857 (web)")}], "itens": [
                  {"texto": P("Guardar e trocar pontos de GPS", "Storing and sharing GPS points"), "certa": "g", "fb": P("O GPS já entrega em graus, e todo programa entende.", "GPS already gives degrees, and every program understands them.")},
                  {"texto": P("Medir a área de um bairro", "Measuring the area of a neighbourhood"), "certa": "u", "fb": P("Precisa de metros e de pouca deformação local.", "You need metres and little local distortion.")},
                  {"texto": P("Pôr um mapa de ruas de fundo num site", "Showing a street basemap on a website"), "certa": "w", "fb": P("Os mapas prontos da internet vêm nesse sistema.", "Ready-made internet maps come in this system.")},
                  {"texto": P("Traçar 500 metros em volta de uma escola", "Drawing 500 metres around a school"), "certa": "u", "fb": P("Para falar em metros, o CRS precisa estar em metros de verdade.", "To speak of metres, the CRS must be in real metres.")}]},
              [("O pedido mede alguma coisa ou só guarda?", "Does the request measure something or just store it?"), ("Medir pede metros locais; guardar pede graus; fundo de internet pede 3857.", "Measuring needs local metres; storing needs degrees; web basemaps need 3857."), ("Para medir uma pista de skate, UTM. Para mandar o endereço dela a um amigo, 4326.", "To measure a skate park, UTM. To send its location to a friend, 4326.")],
              ("Guardar em graus, medir em metros, mostrar no que o site pede.", "Store in degrees, measure in metres, show in whatever the site needs.")),
        numero(("A zona UTM sai desta conta: some 180 à longitude, divida por 6, corte as casas e some 1. Qual é a **zona** de Natal, longitude -35,2?", "The UTM zone comes from this sum: add 180 to the longitude, divide by 6, drop the decimals and add 1. What is the **zone** of Natal, longitude -35.2?"), 25,
               [("Quanto dá -35,2 + 180?", "What is -35.2 + 180?"), ("144,8 ÷ 6 = 24,13. Corte e some 1.", "144.8 ÷ 6 = 24.13. Cut and add 1."), ("Porto Alegre, -51,2: 128,8 ÷ 6 = 21,4, então 21 + 1 = zona 22.", "Porto Alegre, -51.2: 128.8 ÷ 6 = 21.4, so 21 + 1 = zone 22.")],
               ("Zona 25, sul: `EPSG:31985` no sistema brasileiro, o SIRGAS 2000.", "Zone 25, south: `EPSG:31985` in SIRGAS 2000, the Brazilian system."), erros=[(24, "Faltou somar 1: as zonas começam em 1, não em zero.", "You missed the plus 1: zones start at 1, not zero."), (35, "O sinal da longitude é negativo: -35,2 + 180 = 144,8.", "The longitude is negative: -35.2 + 180 = 144.8.")]),
        escolha(("Um arquivo chegou com `x = 241723, y = 9423645` e sem CRS nenhum. O que fazer?", "A file arrived with `x = 241723, y = 9423645` and no CRS at all. What should you do?"), [
            op("Perguntar a quem mandou; se não der, testar num lugar conhecido e anotar que é hipótese", "Ask the sender; failing that, test at a known place and record that it is a guess", "O valor tem cara de UTM, mas há 60 zonas com números parecidos.", "The values look like UTM, but 60 zones have similar numbers.", True),
            op("Dizer que é 4326, o mais comum", "Say it is 4326, the most common", "4326 vai só até 180. Esses números nem cabem.", "4326 only goes up to 180. These numbers do not even fit."),
            op("Usar assim mesmo: números com tantos algarismos são precisos e dispensam qualquer explicação", "Use it anyway: numbers with so many digits are precise and need no further explanation", "Precisos em relação a quê? Sem CRS não há lugar.", "Precise relative to what? Without a CRS there is no place.")],
            [("Esses números cabem em graus?", "Do these numbers fit in degrees?"), ("São metros, mas de qual zona?", "They are metres, but in which zone?"), ("É como receber “apartamento 302” sem o nome da rua.", "It is like getting “flat 302” without the street name.")],
            ("Coordenada sem CRS é endereço sem cidade.", "A coordinate without a CRS is an address without a town.")),
    ], ("Coordenada só vale com o **CRS** junto. Guarde em `4326`, meça no **UTM** da região.", "A coordinate is only useful with its **CRS**. Store in `4326`, measure in the local **UTM**.")),

    licao(("Trocar de folha", "Changing sheets"), 6, [
        ideia(("Reprojetar é calcular de novo", "Reprojecting means recalculating"), [
            ("O **pyproj** converte coordenadas de um CRS para outro. O lugar é o mesmo, os números mudam.", "**pyproj** converts coordinates from one CRS to another. The place is the same, the numbers change."),
            ("O `always_xy=True` garante a ordem **(longitude, latitude)**. Sem ele, o pyproj segue a ordem oficial de cada CRS, e em 4326 ela é latitude primeiro.", "`always_xy=True` guarantees the order **(longitude, latitude)**. Without it, pyproj follows each CRS's official order, and in 4326 that is latitude first.")],
            trecho=P("from pyproj import Transformer\nt = Transformer.from_crs(4326, 31985, always_xy=True)\nx, y = t.transform(-35.33, -5.21)", "from pyproj import Transformer\nt = Transformer.from_crs(4326, 31985, always_xy=True)\nx, y = t.transform(-35.33, -5.21)")),
        ideia(("Etiqueta não é conversão", "A label is not a conversion"), [
            ("Trocar só o nome do CRS sem recalcular é colar a etiqueta errada no pote. No GeoPandas, `set_crs` **cola a etiqueta**; `to_crs` **converte os números**.", "Changing only the CRS name without recalculating is putting the wrong label on the jar. In GeoPandas, `set_crs` **sticks the label**; `to_crs` **converts the numbers**.")], quem="siri",
            termo=(("Reprojetar", "Reproject"), ("Recalcular as coordenadas para outro CRS, sem mudar o lugar.", "Recalculate coordinates for another CRS without changing the place."))),
    ], [
        codigo(("Leve o farol e o porto para UTM 25 Sul (`31985`) e meça a distância com Pitágoras, agora em metros.", "Take the lighthouse and the port to UTM 25 South (`31985`) and measure the distance with Pythagoras, now in metres."),
               '''import math
from pyproj import Transformer

farol = (-35.33, -5.21)   # (lon, lat)
porto = (-35.48, -5.29)

t = Transformer.from_crs(___, ___, always_xy=True)
x1, y1 = t.transform(*farol)
x2, y2 = t.transform(*___)

metros = math.hypot(x2 - x1, y2 - y1)
print("«farol em UTM|lighthouse in UTM»:", round(x1), round(y1))
print("«distância|distance»:", round(metros), "m")''',
               '''import math
from pyproj import Transformer

farol = (-35.33, -5.21)   # (lon, lat)
porto = (-35.48, -5.29)

t = Transformer.from_crs(4326, 31985, always_xy=True)
x1, y1 = t.transform(*farol)
x2, y2 = t.transform(*porto)

metros = math.hypot(x2 - x1, y2 - y1)
print("«farol em UTM|lighthouse in UTM»:", round(x1), round(y1))
print("«distância|distance»:", round(metros), "m")''',
               [('metros > 1', "A distância deu quase zero. Ou os dois pontos são o mesmo, ou a conversão está ao contrário: é **de** 4326 **para** 31985.", "The distance is almost zero. Either both points are the same, or the conversion is backwards: it goes **from** 4326 **to** 31985."),
                ('_perto(x1, 241723, .01)', "O farol deveria ficar perto de x = 241.723. Confira a ordem: origem 4326, destino 31985.", "The lighthouse should be near x = 241,723. Check the order: from 4326, to 31985."),
                ('_perto(metros, 18838, .01)', "Do farol ao porto são perto de 18,8 km.", "From the lighthouse to the port it is about 18.8 km.")],
               [("De onde os números saem e para onde vão?", "Where do the numbers come from and where are they going?"), ("GPS é 4326; UTM 25 Sul é 31985.", "GPS is 4326; UTM 25 South is 31985."), ("De UTM para graus seria `from_crs(31985, 4326, always_xy=True)`.", "From UTM to degrees it would be `from_crs(31985, 4326, always_xy=True)`.")],
               ("Com as coordenadas em metros, Pitágoras voltou a funcionar.", "With coordinates in metres, Pythagoras works again."), pacotes=PY, pecas=["4326", "31985", "porto", "3857"], semMapa=True),
        escolha(("Uma camada está em graus, mas alguém fez `set_crs(31985)`. Onde ela aparece no mapa?", "A layer is in degrees, but someone ran `set_crs(31985)`. Where does it show up on the map?"), [
            op("Longe dali: o programa lê -35 graus como -35 **metros**", "Far away: the program reads -35 degrees as -35 **metres**", "Os números não mudaram, só a etiqueta. Era caso de `to_crs`.", "The numbers did not change, only the label. It needed `to_crs`.", True),
            op("No lugar certo: o programa percebe os graus e converte sozinho", "In the right place: the program notices the degrees and converts them", "O programa acredita na etiqueta.", "The program believes the label."),
            op("Não aparece, dá erro", "It does not show, it raises an error", "Seria até melhor. Ele desenha, no lugar errado.", "That would be better. It draws, in the wrong place.")],
            [("`set_crs` muda os números?", "Does `set_crs` change the numbers?"), ("Ele só diz “estes números são deste CRS”.", "It only says “these numbers are in this CRS”."), ("Escrever “sal” no pote de açúcar não salga nada.", "Writing “salt” on the sugar jar does not make it salty.")],
            ("`set_crs` para dado sem etiqueta. `to_crs` para converter.", "`set_crs` for data without a label. `to_crs` to convert.")),
        banca(("Ponha em ordem os passos para medir a distância entre dois pontos de GPS com segurança.", "Put the steps in order to measure the distance between two GPS points safely."),
              {"tipo": "ordenar", "embaralho": [2, 0, 3, 1, 4], "cartoes": [
                  {"texto": P("Conferir em que CRS os pontos vieram", "Check which CRS the points came in"), "fb": P("Tudo começa por saber o que os números são.", "Everything starts with knowing what the numbers are.")},
                  {"texto": P("Escolher o UTM da região", "Choose the region's UTM"), "fb": P("Só dá para converter depois de escolher o destino.", "You can only convert after choosing the target.")},
                  {"texto": P("Converter os dois pontos", "Convert both points"), "fb": P("Os dois precisam estar no mesmo CRS antes da conta.", "Both must be in the same CRS before the sum.")},
                  {"texto": P("Calcular a distância", "Calculate the distance"), "fb": P("A conta vem depois da conversão.", "The sum comes after the conversion.")},
                  {"texto": P("Escrever o resultado com a unidade e o CRS", "Write the result with its unit and CRS"), "fb": P("É o fim: só dá para registrar o que já foi medido.", "That is the end: you can only record what was measured.")}]},
              [("O que você precisa saber antes de converter?", "What must you know before converting?"), ("Origem, destino, conversão, conta, registro.", "Source, target, conversion, sum, record."), ("Para trocar dinheiro: saber que moeda tem, escolher a outra, converter, somar, anotar.", "To change money: know your currency, choose the other, convert, add up, write down.")],
              ("Origem, destino, conversão, conta, registro.", "Source, target, conversion, sum, record.")),
    ], ("`Transformer.from_crs(de, para, always_xy=True)`. **`set_crs`** etiqueta, **`to_crs`** converte.", "`Transformer.from_crs(from, to, always_xy=True)`. **`set_crs`** labels, **`to_crs`** converts.")),

    licao(("Quanto a área engorda", "How much area swells"), 6, [
        ideia(("O tamanho do estrago", "The size of the damage"), [
            ("Na Web Mercator, a área aumenta conforme a latitude. No litoral do Rio Grande do Norte, o exagero é de 2%. Na serra gaúcha passa de 30%. Em Ushuaia, a área aparece cerca de três vezes maior.", "On Web Mercator, area swells with latitude. On the coast of Rio Grande do Norte the exaggeration is 2%. In the hills of southern Brazil it passes 30%. In Ushuaia, area looks about three times larger."),
            ("Por isso o erro engana: perto do Equador ninguém nota.", "That is why the mistake is sneaky: near the Equator nobody notices.")]),
        ideia(("Uma conferência que vem de fora", "A check from outside"), [
            ("O pyproj também mede direto na superfície curva, sem projeção: é a área **geodésica**. Ela serve de juiz para saber se o CRS escolhido foi bom.", "pyproj can also measure straight on the curved surface, with no projection: the **geodesic** area. It acts as a judge of whether the chosen CRS was good.")], quem="iara",
            termo=(("Área geodésica", "Geodesic area"), ("Área medida na superfície curva da Terra, sem passar por um mapa plano.", "Area measured on Earth's curved surface, without going through a flat map."))),
    ], [
        codigo(("Meça a mesma cidade da serra em Web Mercator (`3857`) e no UTM da região (`31982`). Quantos **por cento** a primeira exagera?", "Measure the same hill town in Web Mercator (`3857`) and in the local UTM (`31982`). By what **percentage** does the first exaggerate?"),
               CIDADE + '''
web_km2 = reprojetar(cidade, 3857).area / 1e6
utm_km2 = reprojetar(cidade, ___).area / 1e6
exagero = (web_km2 / ___ - 1) * 100

print("Web Mercator:", round(web_km2, 1), "km²")
print("UTM 22S:", round(utm_km2, 1), "km²")
print("«exagero|exaggeration»:", round(exagero), "%")
imprimir(cidade, tinta="sol", nome="«Cidade da serra|Hill town»")''',
               CIDADE + '''
web_km2 = reprojetar(cidade, 3857).area / 1e6
utm_km2 = reprojetar(cidade, 31982).area / 1e6
exagero = (web_km2 / utm_km2 - 1) * 100

print("Web Mercator:", round(web_km2, 1), "km²")
print("UTM 22S:", round(utm_km2, 1), "km²")
print("«exagero|exaggeration»:", round(exagero), "%")
imprimir(cidade, tinta="sol", nome="«Cidade da serra|Hill town»")''',
               [('utm_km2 > 1', "A área deu quase zero: ela ficou em graus. O destino é `31982`.", "The area is almost zero: it stayed in degrees. The target is `31982`."),
                ('_perto(utm_km2, 217.12, .005)', "A segunda medida precisa ser no UTM da região, `31982`.", "The second measure must be in the local UTM, `31982`."),
                ('_perto(exagero, 32.35, .03)', "O exagero compara a Web Mercator com o UTM: divida uma pela outra.", "The exaggeration compares Web Mercator with UTM: divide one by the other.")],
               [("Exagero em relação a quê?", "Exaggeration relative to what?"), ("A medida boa, em UTM, é a base da divisão.", "The good measure, in UTM, is what you divide by."), ("De 100 para 120: `(120 / 100 - 1) * 100` dá 20%.", "From 100 to 120: `(120 / 100 - 1) * 100` gives 20%.")],
               ("Quase um terço a mais, sem nenhum aviso na tela.", "Almost a third more, with no warning on screen."), pacotes=PY, pecas=["31982", "4326", "utm_km2", "web_km2"], painel=SERRA),
        escolha(("Uma prefeitura cobra taxa por m² e usou a área medida na Web Mercator. Quem é mais prejudicado?", "A city council charges a fee per m² and used the area measured on Web Mercator. Who loses most?"), [
            op("Quem tem terreno no sul do país", "Owners in the south of the country", "Quanto mais longe do Equador, mais a área engorda, e a cobrança junto.", "The further from the Equator, the more the area swells, and the fee with it.", True),
            op("Quem tem terreno perto do Equador", "Owners near the Equator", "Lá o exagero é quase zero.", "The exaggeration there is almost zero."),
            op("Todos igualmente", "Everyone equally", "O exagero muda com a latitude. Não é justo nem na proporção.", "The exaggeration changes with latitude. It is not even fair in proportion.")],
            [("Onde a Web Mercator exagera mais?", "Where does Web Mercator exaggerate most?"), ("Longe do Equador.", "Far from the Equator."), ("Entre Belém e Curitiba, a conta errada pesa mais em Curitiba.", "Between Belém and Curitiba, the wrong sum weighs more in Curitiba.")],
            ("Projeção errada também é erro de justiça.", "A wrong projection is also a fairness problem.")),
        numero(("Em UTM a cidade tem **217 km²** e a Web Mercator mostra **287 km²**. De quantos **por cento** é o exagero? (arredonde)", "In UTM the town is **217 km²** and Web Mercator shows **287 km²**. What is the exaggeration in **per cent**? (round it)"), 32,
               [("Divida a inflada pela boa.", "Divide the inflated one by the good one."), ("287 ÷ 217 = 1,32. Quanto passou de 1?", "287 ÷ 217 = 1.32. How much is above 1?"), ("150 ÷ 120 = 1,25: 25% a mais.", "150 ÷ 120 = 1.25: 25% more.")],
               ("287 ÷ 217 ≈ 1,32, ou seja, 32% a mais.", "287 ÷ 217 ≈ 1.32, that is, 32% more."), tol=1, unidade=("%", "%"), erros=[(70, "70 é a diferença em km². Falta comparar com o tamanho real.", "70 is the difference in km². Compare it with the real size.", 1), (24, "Você dividiu pela área inflada. A base é a medida boa.", "You divided by the inflated area. The base is the good measure.", 1)]),
    ], ("A Web Mercator **engorda a área** longe do Equador. Para medir, UTM ou uma projeção de áreas iguais.", "Web Mercator **swells area** far from the Equator. To measure, use UTM or an equal-area projection.")),
]

DESAFIO = licao(("O tamanho da cidade", "The size of the town"), 10, [
    ideia(("Quatro respostas para a mesma pergunta", "Four answers to the same question"), [
        ("A cidade da serra vai plantar mudas e precisa da área em hectares. Quatro pessoas mediram, cada uma num CRS, e saíram quatro números.", "The hill town will plant seedlings and needs its area in hectares. Four people measured it, each in a CRS, and four numbers came out."),
        ("Meça nos quatro, compare com a área geodésica e escolha com argumento.", "Measure in all four, compare with the geodesic area and choose with an argument.")], quem="iara"),
], [
    codigo(("Preencha a tabela de erros e escolha o CRS que menos se afasta do juiz.", "Fill in the table of errors and choose the CRS that strays least from the judge."),
           CIDADE.replace("import Transformer", "import Geod, Transformer") + '''
# o juiz: área na superfície curva, em m² || the judge: area on the curved surface, in m²
juiz = abs(Geod(ellps="GRS80").geometry_area_perimeter(cidade)[0])

erros = {}
for epsg in (4326, 3857, 31985, 31982):
    area = reprojetar(cidade, epsg).area
    erros[epsg] = abs(area / ___ - 1) * 100
    print(epsg, "«erro|error»:", round(erros[epsg], 2), "%")

escolhido = ___
hectares = reprojetar(cidade, escolhido).area / ___
print("«área|area»:", round(hectares), "ha, EPSG", escolhido)
imprimir(cidade, tinta="mata", nome="«Cidade medida|Measured town»")''',
           CIDADE.replace("import Transformer", "import Geod, Transformer") + '''
# o juiz: área na superfície curva, em m² || the judge: area on the curved surface, in m²
juiz = abs(Geod(ellps="GRS80").geometry_area_perimeter(cidade)[0])

erros = {}
for epsg in (4326, 3857, 31985, 31982):
    area = reprojetar(cidade, epsg).area
    erros[epsg] = abs(area / juiz - 1) * 100
    print(epsg, "«erro|error»:", round(erros[epsg], 2), "%")

escolhido = 31982
hectares = reprojetar(cidade, escolhido).area / 10000
print("«área|area»:", round(hectares), "ha, EPSG", escolhido)
imprimir(cidade, tinta="mata", nome="«Cidade medida|Measured town»")''',
           [('erros[31982] < 1', "Os erros devem ser medidos contra o `juiz`, a área na superfície curva.", "The errors must be measured against the `judge`, the area on the curved surface."),
            ('escolhido != 4326', "4326 está em graus: a “área” dele nem é em metros quadrados.", "4326 is in degrees: its “area” is not even in square metres."),
            ('escolhido != 3857', "A Web Mercator passa de 30% de erro nesta latitude.", "Web Mercator is over 30% off at this latitude."),
            ('erros[escolhido] == min(erros.values())', "Existe um CRS com erro menor na tabela.", "There is a CRS with a smaller error in the table."),
            ('_perto(hectares, 21712, .01)', "Falta passar para hectares: um hectare são 10.000 m².", "It still has to become hectares: one hectare is 10,000 m².")],
           [("Contra quem cada medida deve ser comparada?", "What should each measure be compared with?"), ("Contra o `juiz`. Depois, fique com o menor erro da tabela.", "With the `judge`. Then keep the smallest error in the table."), ("Se as balanças erram 5%, 0,1% e 30%, você usa a de 0,1% e diz qual foi.", "If scales are off by 5%, 0.1% and 30%, you use the 0.1% one and say which it was.")],
           ("O UTM da própria zona erra menos de 0,1%. O da zona 25, três faixas para o leste, erra quase 8%.", "The town's own UTM zone is off by less than 0.1%. Zone 25, three strips to the east, is off by almost 8%."), pacotes=PY, pecas=["juiz", "31982", "3857", "10000"], painel=SERRA),
    escolha(("Qual justificativa você entrega com o número?", "Which justification do you hand in with the number?"), [
        op("“Medido em SIRGAS 2000 / UTM 22S (EPSG:31982), a zona da cidade; difere menos de 0,1% da área geodésica.”", "“Measured in SIRGAS 2000 / UTM 22S (EPSG:31982), the town's zone; within 0.1% of the geodesic area.”", "Diz o CRS, o motivo e a conferência.", "It states the CRS, the reason and the check.", True),
        op("“Medido em UTM.”", "“Measured in UTM.”", "Qual das 60 zonas? A 25 errava quase 8%.", "Which of the 60 zones? Zone 25 was off by almost 8%."),
        op("“Usamos a projeção do mapa da internet, que todo mundo conhece e que aparece igual em qualquer celular ou navegador.”", "“We used the internet map's projection, which everyone knows and which looks the same on any phone or browser.”", "Conhecida, e com 30% de erro aqui.", "Well known, and 30% off here.")],
        [("Outra pessoa chegaria ao mesmo número lendo a frase?", "Would someone else reach the same number from the sentence?"), ("CRS, motivo e conferência.", "CRS, reason and check."), ("“Peso medido na balança 3, aferida em maio; erro de 2 g.”", "“Weight from scale 3, calibrated in May; error of 2 g.”")],
        ("Área sem CRS declarado não dá para conferir.", "An area without a stated CRS cannot be checked.")),
    escolha(("Agora o pedido é comparar a área dos **estados do Brasil inteiro**. Continua valendo o UTM 22S?", "Now the request is to compare the area of **all Brazilian states**. Does UTM 22S still work?"), [
        op("Não: o UTM só é bom perto da sua faixa. Use uma projeção de áreas iguais", "No: UTM is only good near its strip. Use an equal-area projection", "O IBGE usa a cônica equivalente de Albers para as áreas oficiais.", "IBGE uses the Albers equal-area conic for official areas.", True),
        op("Sim, metros são metros: o UTM mede certo em qualquer lugar do país inteiro", "Yes, metres are metres: UTM measures correctly anywhere in the country", "Longe da faixa, o metro do papel cresce em relação ao do chão.", "Far from its strip, the paper metre grows relative to the ground."),
        op("Sim, desde que se arredonde", "Yes, as long as you round", "Arredondar não desfaz distorção.", "Rounding does not undo distortion.")],
        [("Quantas zonas UTM o Brasil atravessa?", "How many UTM zones does Brazil cross?"), ("Oito. Uma só não serve para todas.", "Eight. One does not fit all."), ("Para medir o Chile, comprido e estreito, uma zona ou duas bastam.", "To measure Chile, long and narrow, one or two zones are enough.")],
        ("A escolha do CRS depende do tamanho da região também.", "The choice of CRS depends on the size of the region too.")),
], ("Escolha o CRS pelo **lugar** e pela **medida**, confira com outra conta e escreva o EPSG.", "Choose the CRS by **place** and by **measure**, check with another sum and write down the EPSG."), quem="iara")
DESAFIO["entrega"] = P("A cidade recebeu a área em hectares, com o CRS e o motivo da escolha escritos no mapa.", "The town got its area in hectares, with the CRS and the reason for the choice written on the map.")
