"""a02 · Quanto a projeção mente: medir a deformação em vez de decorar nomes."""
from .pecas import PJ, P, cam, escolha, escreva, ex, forma, ideia, missao, numero, op

_SHAPE = "pyproj", "shapely"
_S1 = '''from pyproj import Geod, Transformer
from shapely.geometry import Polygon

def fator_area(lon, lat, epsg):
    d = 0.01
    canto = [(lon - d, lat - d), (lon + d, lat - d), (lon + d, lat + d), (lon - d, lat + d)]
    t = Transformer.from_crs(4674, epsg, always_xy=True)
    no_mapa = Polygon([t.transform(x, y) for x, y in canto]).area
    no_chao = abs(Geod(ellps="GRS80").geometry_area_perimeter(Polygon(canto))[0])
    return no_mapa / no_chao

for lat in (0, -10, -20, -30):
    print(lat, round(fator_area(-51, lat, 3857), 3))'''
_S2 = '''from math import dist
from pyproj import Geod, Transformer

def fatores(lon, lat, epsg):
    t = Transformer.from_crs(4674, epsg, always_xy=True)
    aqui = t.transform(lon, lat)
    geod, r = Geod(ellps="GRS80"), []
    for rumo in (0, 90):
        x, y, _ = geod.fwd(lon, lat, rumo, 100)
        r.append(dist(aqui, t.transform(x, y)) / 100)
    return tuple(r)

print(fatores(-51, -30, 3857))
print(fatores(-51, -30, 31982))
print(fatores(-51, -30, 6933))'''
_S3 = '''from pyproj import Geod, Transformer
from shapely.geometry import Polygon
from shapely.ops import transform

def melhor_para_area(poligono, candidatos):
    certa = abs(Geod(ellps="GRS80").geometry_area_perimeter(poligono)[0])
    erros = []
    for epsg in candidatos:
        t = Transformer.from_crs(4674, epsg, always_xy=True).transform
        erros.append((abs(transform(t, poligono).area / certa - 1) * 100, epsg))
    erro, epsg = min(erros)
    return epsg, erro

reserva = Polygon([(-69, -8), (-68, -8), (-68, -9), (-69, -9)])
print(melhor_para_area(reserva, [3857, 31979, 31985, 5880]))'''
_S4 = '''from pyproj import CRS, Geod, Transformer
from shapely.geometry import Polygon
from shapely.ops import transform

def crs_sob_medida(poligono):
    c = poligono.centroid
    return CRS.from_proj4(f"+proj=laea +lat_0={c.y} +lon_0={c.x} +ellps=GRS80 +units=m")

reserva = Polygon([(-69, -8), (-66, -8), (-66, -11), (-69, -11)]).segmentize(0.1)
meu = crs_sob_medida(reserva)
if meu is not None:
    t = Transformer.from_crs(4674, meu, always_xy=True).transform
    certa = abs(Geod(ellps="GRS80").geometry_area_perimeter(reserva)[0])
    print("«erro|error» %:", round((transform(t, reserva).area / certa - 1) * 100, 5))
imprimir(reserva, tinta="mata", nome="«Reserva|Reserve»")'''
_DENSO = '''from pyproj import CRS as _C, Geod as _G, Transformer as _T
from shapely.geometry import Polygon as _P
from shapely.ops import transform as _tr
_g = _G(ellps="GRS80")
def _caixa(x0, y0, x1, y1):
    return _P([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]).segmentize(.05)
def _erro(pol, crs):
    return abs(_tr(_T.from_crs(4674, crs, always_xy=True).transform, pol).area / abs(_g.geometry_area_perimeter(pol)[0]) - 1) * 100
'''

MISSAO = missao(("Quanto a projeção mente", "How much the projection lies"), 50, "04",
    ("Medir a deformação de qualquer projeção em qualquer lugar e construir uma sob medida.", "Measure the distortion of any projection anywhere and build a tailored one."), [
    ideia(("A fazenda que cresceu no papel", "The farm that grew on paper"), [
        ("Duas propriedades de mesmo tamanho no chão, uma em Belém e outra em Porto Alegre, vão pagar uma taxa por hectare. O sistema mede na Web Mercator. A do sul sai um terço maior.", "Two properties of the same size on the ground, one in Belém and one in Porto Alegre, will pay a fee per hectare. The system measures in Web Mercator. The southern one comes out a third larger."),
        ("No Mundo 04 você comparou projeções prontas. Agora vai **medir a mentira**: num ponto qualquer, quanto o mapa estica para o norte, quanto estica para o leste e quanto isso muda a área.", "In World 04 you compared ready-made projections. Now you will **measure the lie**: at any point, how much the map stretches northwards, how much eastwards, and how much that changes the area.")]),
    ex(("O experimento do quadradinho", "The little square experiment"), [
        ("Desenhe um quadrado minúsculo no lugar. Meça a área dele no mapa, com o CRS sob suspeita, e na superfície curva, com o `Geod`. A divisão é o **fator de área**. Se der 1, não há mentira ali. Se der 1,34, cada hectare vira 1,34.", "Draw a tiny square at the place. Measure its area on the map, with the CRS under suspicion, and on the curved surface, with `Geod`. The ratio is the **area factor**. If it is 1, there is no lie there. If it is 1.34, each hectare turns into 1.34."),
        ("O quadrado tem que ser pequeno porque a deformação **muda de lugar para lugar**. Um fator vale para um ponto, e não para a projeção inteira.", "The square has to be small because distortion **changes from place to place**. A factor holds for one point, not for the whole projection.")],
        '''from pyproj import Geod, Transformer
from shapely.geometry import Polygon

d = 0.01
canto = [(-51 - d, -30 - d), (-51 + d, -30 - d), (-51 + d, -30 + d), (-51 - d, -30 + d)]
t = Transformer.from_crs(4674, 3857, always_xy=True)
no_mapa = Polygon([t.transform(x, y) for x, y in canto]).area
no_chao = abs(Geod(ellps="GRS80").geometry_area_perimeter(Polygon(canto))[0])
print(round(no_mapa / no_chao, 3))   # 1.338''', quem="iara",
        termo=(("Fator de escala", "Scale factor"), ("Quanto um comprimento no mapa cresce em relação ao mesmo comprimento no chão, num ponto e numa direção.", "How much a length on the map grows relative to the same length on the ground, at one point and in one direction."))),
    ideia(("Duas escalas, três famílias", "Two scales, three families"), [
        ("Chame de **h** a escala para o norte e de **k** a escala para o leste. Nas projeções desta missão, a de área é o produto das duas.", "Call **h** the scale northwards and **k** the scale eastwards. In the projections of this mission, the area scale is the product of the two."),
        ("**Conforme** (UTM, Web Mercator): h = k. A forma pequena se mantém e a área cresce ao quadrado. A Web Mercator é quase: usa a conta da esfera, e h passa de k em até 0,7%. **Equivalente** (Albers, cilíndrica de áreas iguais): h × k = 1. A área se mantém e a forma achata. **Nem uma nem outra** (policônica): mente um pouco em tudo.", "**Conformal** (UTM, Web Mercator): h = k. Small shapes hold and area grows with the square. Web Mercator is nearly so: it uses the formula for a sphere, and h exceeds k by up to 0.7%. **Equal-area** (Albers, cylindrical equal-area): h × k = 1. Area holds and shapes get squashed. **Neither** (polyconic): lies a little about everything."),
        ("Nenhuma projeção é conforme e equivalente ao mesmo tempo: a superfície curva não abre sem esticar.", "No projection is conformal and equal-area at once: a curved surface will not unfold without stretching.")], quem="iara",
        tabela={"legenda": P("Em 60° oeste, 15° sul (oeste de Mato Grosso)", "At 60° west, 15° south (western Mato Grosso)"), "colunas": ["EPSG", "h", "k", P("área", "area")], "linhas": [["3857", 1.042, 1.035, 1.078], ["31981", 1.001, 1.001, 1.002], ["6933", 1.115, 0.897, 1.0], ["5880", 1.005, 1.0, 1.005]]}),
    ideia(("O Brasil tem uma Albers", "Brazil has an Albers"), [
        ("Para comparar áreas no país inteiro, a UTM não serve: ela só mente pouco perto da própria faixa. Use uma equivalente. O registro EPSG tem a `10857`, **SIRGAS 2000 / Brazil Albers**, com paralelos em 2° S e 22° S, registrada com base nas notas da malha municipal de 2024 do IBGE. Como é recente, instalações antigas não a conhecem, e a deste jogo é uma delas.", "To compare areas across the country, UTM will not do: it only lies little near its own strip. Use an equal-area one. The EPSG registry has `10857`, **SIRGAS 2000 / Brazil Albers**, with parallels at 2° S and 22° S, registered from the notes to IBGE's 2024 municipal boundaries. Being recent, older installations do not know it, and the one in this game is among them."),
        ("Quando falta código, dá para **escrever a projeção**. Uma azimutal equivalente (`laea`) centrada na sua região tem área certa e quase não deforma no meio.", "When there is no code, you can **write the projection**. An azimuthal equal-area (`laea`) centred on your region has the right area and hardly distorts near the middle.")], quem="siri",
        trecho=P('CRS.from_proj4("+proj=laea +lat_0=-10 +lon_0=-67 +ellps=GRS80 +units=m")', 'CRS.from_proj4("+proj=laea +lat_0=-10 +lon_0=-67 +ellps=GRS80 +units=m")')),
], [
    numero(("Na Web Mercator, a escala cresce para todo lado por volta de `1 / cos(latitude)`. A 60° de latitude, `cos` vale 0,5. Um terreno de **12 ha** ali aparece com quantos **hectares**?", "In Web Mercator, the scale grows in every direction by about `1 / cos(latitude)`. At 60° latitude, `cos` is 0.5. A **12 ha** plot there shows up as how many **hectares**?"), 48,
           [("Quanto cresce cada lado?", "How much does each side grow?"), ("Cada lado dobra. E a área?", "Each side doubles. What about the area?"), ("A 45°, `cos` é 0,707: lado 1,41 vezes maior, área 2 vezes maior.", "At 45°, `cos` is 0.707: side 1.41 times longer, area 2 times larger.")],
           ("Dois lados dobram: 12 × 4 = 48 ha.", "Both sides double: 12 × 4 = 48 ha."), tol=.5, unidade=("ha", "ha"), erros=[(24, "24 é o crescimento de um lado só. A área cresce nas duas direções.", "24 is the growth of one side only. Area grows both ways.", .5)]),
    escreva("fator_area", ("Escreva `fator_area(lon, lat, epsg)`: a área no mapa dividida pela área no chão, num quadradinho em volta do ponto.", "Write `area_factor(lon, lat, epsg)`: the area on the map divided by the area on the ground, in a little square around the point."),
        '''from pyproj import Geod, Transformer
from shapely.geometry import Polygon

def fator_area(lon, lat, epsg):
    # quadradinho em graus -> área no mapa (Transformer) -> área no chão (Geod) || little square in degrees -> area on the map (Transformer) -> area on the ground (Geod)
    return 0

for lat in (0, -10, -20, -30):
    print(lat, round(fator_area(-51, lat, 3857), 3))''', _S1,
        [('_confere(fator_area, [(-51, -30, 3857), (-51, -10, 3857), (-48, -1, 3857)], _ref, .003)', "Compare com o exemplo resolvido: área projetada em cima, área do `Geod` embaixo, com `abs`, porque ela sai negativa num dos sentidos de giro. O `get_factors` do pyproj não serve de juiz na 3857: ele supõe uma esfera.", "Compare with the worked example: projected area on top, `Geod` area below, with `abs`, because it comes out negative for one winding direction. pyproj's `get_factors` is no judge for 3857: it assumes a sphere."),
         ('_confere(fator_area, [(-51, -30, 31982), (-35, -8, 31985)], _ref, .0005)', "Na UTM o fator é quase 1. O seu se afastou: o quadradinho está grande demais?", "In UTM the factor is nearly 1. Yours strayed: is the little square too big?"),
         ('_confere(fator_area, [(-60, -20, 6933), (-40, 3, 6933), (-70, -5, 5880)], _ref, .001)', "Tem que valer para qualquer `epsg`, também para os que não são conformes.", "It has to work for any `epsg`, including those that are not conformal.")],
        [("Quais são as duas áreas do mesmo quadradinho?", "What are the two areas of the same little square?"), ("`Polygon([...]).area` nos cantos transformados e `geometry_area_perimeter(...)[0]` nos cantos em graus.", "`Polygon([...]).area` on the transformed corners and `geometry_area_perimeter(...)[0]` on the corners in degrees."), ("Uma foto em que uma moeda de 2 cm aparece com 3 cm tem fator de área (3 ÷ 2)² = 2,25.", "A photo in which a 2 cm coin shows as 3 cm has an area factor of (3 ÷ 2)² = 2.25.")],
        ("De 1,01 no Equador a 1,34 em Porto Alegre: a mesma lei, com cobranças diferentes.", "From 1.01 at the Equator to 1.34 in Porto Alegre: the same law, with different bills."),
        provas='''from pyproj import Geod as _G, Transformer as _T
from shapely.geometry import Polygon as _P
def _ref(lon, lat, epsg):
    d = .002
    c = [(lon - d, lat - d), (lon + d, lat - d), (lon + d, lat + d), (lon - d, lat + d)]
    t = _T.from_crs(4674, epsg, always_xy=True)
    return _P([t.transform(*p) for p in c]).area / abs(_G(ellps="GRS80").geometry_area_perimeter(_P(c))[0])''',
        erradas=[([("no_mapa / no_chao", "no_chao / no_mapa")], 1), ([("abs(Geod", "(Geod"), ("(lon + d, lat - d), (lon + d, lat + d), (lon - d, lat + d)", "(lon - d, lat + d), (lon + d, lat + d), (lon + d, lat - d)")], 1), ('''from math import cos, radians
def fator_area(lon, lat, epsg):
    return 1 / cos(radians(lat)) ** 2''', 1)],
        pacotes=PJ, semMapa=True),
    escreva("fatores", ("Separe as direções. Escreva `fatores(lon, lat, epsg)`, que devolve `(h, k)`: a escala para o **norte** e a escala para o **leste**. `geod.fwd(lon, lat, rumo, 100)` anda 100 m no chão: rumo 0 é norte, 90 é leste.", "Split the directions. Write `factors(lon, lat, epsg)`, which returns `(h, k)`: the scale to the **north** and the scale to the **east**. `geod.fwd(lon, lat, heading, 100)` walks 100 m on the ground: heading 0 is north, 90 is east."),
        '''from math import dist
from pyproj import Geod, Transformer

def fatores(lon, lat, epsg):
    return 0, 0

print(fatores(-51, -30, 3857))
print(fatores(-51, -30, 31982))
print(fatores(-51, -30, 6933))''', _S2,
        [('_confere(fatores, [(-51, -30, 31982), (-51, -29, 31982)], _ref, .0005)', "Ande 100 m com `fwd`, projete os dois pontos e divida a distância no mapa por 100.", "Walk 100 m with `fwd`, project both points and divide the distance on the map by 100."),
         ('_confere(fatores, [(-51, -50, 6933), (-60, 10, 6933)], _ref, .001)', "Aqui norte e leste são diferentes. Confira a ordem: primeiro norte (rumo 0), depois leste (rumo 90).", "Here north and east differ. Check the order: north first (heading 0), then east (heading 90)."),
         ('_confere(fatores, [(-70, -5, 5880), (-36, -20, 5880), (-51, -30, 3857)], _ref, .001)', "A linha norte-sul pode sair inclinada no mapa. Use a distância entre os pontos, e não só a diferença de `x` ou de `y`.", "The north-south line may come out slanted on the map. Use the distance between the points, not just the difference in `x` or `y`.")],
        [("Quanto mede, no mapa, um passo de 100 m para o norte?", "How long, on the map, is a 100 m step to the north?"), ("`x, y, _ = geod.fwd(lon, lat, 0, 100)`; projete `(lon, lat)` e `(x, y)`; `dist(a, b) / 100`.", "`x, y, _ = geod.fwd(lon, lat, 0, 100)`; project `(lon, lat)` and `(x, y)`; `dist(a, b) / 100`."), ("Se 100 m viram 116 no mapa, a escala é 1,16.", "If 100 m become 116 on the map, the scale is 1.16.")],
        ("Na 6933, em 50° sul, um lado estica e o outro encolhe na mesma medida: a área se salva e a forma paga.", "In 6933, at 50° south, one side stretches and the other shrinks by the same amount: area is saved and shape pays."),
        provas='''from math import dist as _d
from pyproj import Geod as _G, Transformer as _T
def _ref(lon, lat, epsg):
    t, g = _T.from_crs(4674, epsg, always_xy=True), _G(ellps="GRS80")
    return tuple(_d(t.transform(lon, lat), t.transform(*g.fwd(lon, lat, r, 50)[:2])) / 50 for r in (0, 90))''',
        erradas=[([("(0, 90)", "(90, 0)")], 2), ([("dist(aqui, t.transform(x, y))", "max(abs(p - q) for p, q in zip(aqui, t.transform(x, y)))")], 3), ([("/ 100)", ")")], 1)],
        pacotes=PJ, semMapa=True),
    escreva("melhor_para_area", ("Escreva `melhor_para_area(poligono, candidatos)`. O polígono vem em graus (`4674`). Devolva `(epsg, erro)`: o candidato com menor erro de área contra o `Geod` e esse erro em **por cento**.", "Write `best_for_area(polygon, candidates)`. The polygon comes in degrees (`4674`). Return `(epsg, error)`: the candidate with the smallest area error against `Geod`, and that error in **per cent**."),
        '''from pyproj import Geod, Transformer
from shapely.geometry import Polygon
from shapely.ops import transform

def melhor_para_area(poligono, candidatos):
    # transform(t, poligono) aplica um Transformer a todos os vértices || transform(t, polygon) applies a Transformer to every vertex
    return None, None

reserva = Polygon([(-69, -8), (-68, -8), (-68, -9), (-69, -9)])
print(melhor_para_area(reserva, [3857, 31979, 31985, 5880]))''', _S3,
        [('_confere(lambda p, c: melhor_para_area(p, c)[0], _casos[:2], lambda p, c: _ref(p, c)[0])', "Este não é o de menor erro. Compare `abs(area / certa - 1)` de cada candidato: errar para menos também é errar.", "This is not the one with the smallest error. Compare `abs(area / right - 1)` for each candidate: erring low is still an error."),
         ('_confere(melhor_para_area, _casos, _ref, .02)', "O EPSG está certo, mas o erro não bate. Ele sai em por cento, sempre positivo.", "The EPSG code is right, but the error does not match. It goes in per cent, always positive.")],
        [("Quem é o juiz da área certa?", "Who is the judge of the right area?"), ("Guarde pares `(erro, epsg)` numa lista e use `min`.", "Store `(error, epsg)` pairs in a list and use `min`."), ("`min([(3.1, \"a\"), (0.2, \"b\")])` devolve `(0.2, \"b\")`.", "`min([(3.1, \"a\"), (0.2, \"b\")])` returns `(0.2, \"b\")`.")],
        ("No Acre, a UTM da zona 19 erra centésimos de por cento. A da zona 25 passa de 49%.", "In Acre, UTM zone 19 is off by hundredths of a per cent. Zone 25 is over 49% off."),
        provas=_DENSO + '''def _ref(p, c):
    return min((_erro(p, e), e) for e in c)[::-1]
_casos = [(_caixa(-69, -9, -68, -8), [3857, 31979, 31985, 5880]), (_caixa(-36, -8, -35, -7), [31982, 5880, 31985]), (_caixa(-60, -25, -45, -5), [31982, 5880, 6933, 3857]), (_caixa(-52, -31, -51, -30), [3857, 5880])]''',
        erradas=[([("min(erros)", "max(erros)")], 1), ([(" * 100", "")], 2), ([("abs(transform(t, poligono).area / certa - 1)", "(transform(t, poligono).area / certa - 1)")], 2)],
        pacotes=PJ, semMapa=True),
    escreva("crs_sob_medida", ("Construa. Escreva `crs_sob_medida(poligono)`: devolva um CRS em metros que erre **menos de 0,05%** na área daquele polígono, onde quer que ele esteja, e que quase não deforme o meio dele. Nenhuma lista de códigos: a projeção é sua.", "Build. Write `tailored_crs(polygon)`: return a CRS in metres that is **less than 0.05%** off on that polygon's area, wherever it is, and hardly distorts its middle. No list of codes: the projection is yours."),
        '''from pyproj import CRS, Geod, Transformer
from shapely.geometry import Polygon
from shapely.ops import transform

def crs_sob_medida(poligono):
    return None

reserva = Polygon([(-69, -8), (-66, -8), (-66, -11), (-69, -11)]).segmentize(0.1)
meu = crs_sob_medida(reserva)
if meu is not None:
    t = Transformer.from_crs(4674, meu, always_xy=True).transform
    certa = abs(Geod(ellps="GRS80").geometry_area_perimeter(reserva)[0])
    print("«erro|error» %:", round((transform(t, reserva).area / certa - 1) * 100, 5))
imprimir(reserva, tinta="mata", nome="«Reserva|Reserve»")''', _S4,
        [('crs_sob_medida(_caixa(-69, -11, -66, -8)) is not None and _C(crs_sob_medida(_caixa(-69, -11, -66, -8))).is_projected', "Devolva um CRS projetado. `CRS.from_proj4(\"+proj=laea ...\")` monta um a partir do texto.", "Return a projected CRS. `CRS.from_proj4(\"+proj=laea ...\")` builds one from text."),
         ('_C(crs_sob_medida(_caixa(-69, -11, -66, -8))).axis_info[0].unit_name in ("metre", "meter")', "As unidades têm que ser metros: `+units=m`.", "Units must be metres: `+units=m`."),
         ('all(_erro(p, crs_sob_medida(p)) < .05 for p in _casos)', "A área passou de 0,05% em algum lugar. Projeção conforme, como a UTM, não resolve num polígono largo: use uma equivalente.", "Area went over 0.05% off somewhere. A conformal projection such as UTM will not do for a wide polygon: use an equal-area one."),
         ('all(_forma(p, crs_sob_medida(p)) < .01 for p in _casos)', "A área está certa, mas o meio do polígono saiu achatado. Centre a projeção **no polígono recebido**.", "The area is right, but the middle of the polygon came out squashed. Centre the projection **on the polygon you receive**.")],
        [("Que família de projeção protege a área?", "Which family of projections protects area?"), ("`+proj=laea +lat_0=… +lon_0=…` com o centro do polígono: `poligono.centroid.x` e `.y`.", "`+proj=laea +lat_0=… +lon_0=…` with the polygon's centre: `polygon.centroid.x` and `.y`."), ("Um alfaiate mede quem vai vestir. Terno pronto serve a quem tem aquele tamanho.", "A tailor measures whoever will wear it. An off-the-peg suit fits those who have that size.")],
        ("Sua projeção vale para o Acre, para o Rio Grande do Sul e para a Noruega. É assim que se mede área onde nenhum código serve bem.", "Your projection works for Acre, for Rio Grande do Sul and for Norway. That is how area is measured where no code fits well."),
        provas=_DENSO + '''from math import dist as _d
def _forma(p, crs):
    t, c = _T.from_crs(4674, crs, always_xy=True), p.centroid
    h, k = (_d(t.transform(c.x, c.y), t.transform(*_g.fwd(c.x, c.y, r, 100)[:2])) / 100 for r in (0, 90))
    return max(abs(h - 1), abs(k - 1))
_casos = [_caixa(-69, -11, -66, -8), _caixa(-57, -33, -50, -28), _caixa(8, 60, 14, 64), _caixa(-60, -20, -45, -5)]''',
        erradas=[([('CRS.from_proj4(f"+proj=laea +lat_0={c.y} +lon_0={c.x} +ellps=GRS80 +units=m")', "CRS(5880)")], 3), ([('CRS.from_proj4(f"+proj=laea +lat_0={c.y} +lon_0={c.x} +ellps=GRS80 +units=m")', "CRS(6933)")], 4), ([("+lat_0={c.y} +lon_0={c.x}", "+lat_0=-10 +lon_0=-67")], 4), ([("+units=m", "+units=km")], 2)],
        outras=['''def crs_sob_medida(poligono):
    x0, y0, x1, y1 = poligono.bounds
    f = (y1 - y0) / 6
    return f"+proj=aea +lat_1={y0 + f} +lat_2={y1 - f} +lat_0={(y0 + y1) / 2} +lon_0={(x0 + x1) / 2} +ellps=GRS80 +units=m +type=crs"'''],
        pacotes=PJ),
    escolha(("Um painel vai mostrar a área desmatada por município do Brasil inteiro, num mapa de fundo da internet. O que você defende?", "A dashboard will show deforested area for every municipality in Brazil, on an internet basemap. What do you argue for?"), [
        op("Calcular a área numa projeção equivalente e só desenhar em 3857", "Compute area in an equal-area projection and only draw in 3857", "Medir num sistema e mostrar em outro é o normal. O número vai pronto para o mapa.", "Measuring in one system and showing in another is normal. The number reaches the map ready-made.", True),
        op("Calcular na UTM da zona de cada município e somar os totais por estado", "Compute in each municipality's UTM zone and add up the totals by state", "Funciona para um município pequeno. Os grandes do Norte atravessam zonas, e a regra complica sem ganho.", "It works for a small municipality. The large ones in the North cross zones, and the rule gets complicated for no gain."),
        op("Calcular em 3857 e dividir tudo por um fator médio de correção para o país", "Compute in 3857 and divide everything by one average correction factor for the country", "O fator vai de 1,01 no Equador a mais de 1,40 no extremo sul. Um só não serve.", "The factor runs from 1.01 at the Equator to over 1.40 in the far south. A single one will not do.")],
        [("Medir e mostrar precisam usar o mesmo CRS?", "Do measuring and showing need the same CRS?"), ("Separe o CRS da conta do CRS da tela.", "Separate the CRS of the sum from the CRS of the screen."), ("Pesa-se em gramas e anuncia-se em quilos, sem perder nada.", "You weigh in grams and advertise in kilos, losing nothing.")],
        ("Meça na equivalente, mostre na que o site pede.", "Measure in the equal-area one, show in the one the site needs.")),
], ("Deformação se **mede num ponto**: h para o norte, k para o leste, h × k na área. Para comparar área em região grande, use projeção **equivalente**; se faltar código, escreva uma `laea` centrada no lugar.", "Distortion is **measured at a point**: h northwards, k eastwards, h × k for area. To compare areas over a large region, use an **equal-area** projection; if there is no code, write a `laea` centred on the place."), quem="iara")
