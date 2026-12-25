"""a03 · A cerca que se cruza: geometria inválida, sobreposição e união sem contar duas vezes."""
from .pecas import GP, P, escolha, escreva, ex, ideia, missao, numero, op

SH = ("shapely",)
_S1 = '''from shapely import make_valid
from shapely.geometry import Polygon
from shapely.ops import unary_union

def consertar(g):
    v = make_valid(g)
    partes = v.geoms if hasattr(v, "geoms") else [v]
    return unary_union([p for p in partes if p.geom_type in ("Polygon", "MultiPolygon")])

laco = Polygon([(0, 0), (10, 10), (10, 0), (0, 10)])
print(laco.is_valid, consertar(laco).area)'''
_S2 = '''import geopandas as gpd
from shapely import is_valid_reason
from shapely.geometry import Polygon

def defeitos(camada):
    r = []
    for codigo, g in zip(camada["codigo"], camada.geometry):
        if g is None or g.is_empty:
            r.append((codigo, "«sem geometria|no geometry»"))
        elif not g.is_valid:
            r.append((codigo, is_valid_reason(g).split("[")[0]))
    return r

lotes = gpd.GeoDataFrame({"codigo": ["A", "B", "C"]}, geometry=[Polygon([(0, 0), (9, 0), (9, 9)]), Polygon([(0, 0), (9, 9), (9, 0), (0, 9)]), None], crs=31985)
print(defeitos(lotes))'''
_S3 = '''import geopandas as gpd
from shapely.geometry import box

def sobrepostos(camada, minimo):
    pares = []
    codigos, formas = list(camada["codigo"]), list(camada.geometry)
    for i in range(len(formas)):
        for j in range(i + 1, len(formas)):
            if formas[i].intersection(formas[j]).area > minimo:
                pares.append(tuple(sorted((codigos[i], codigos[j]))))
    return sorted(pares)

lotes = gpd.GeoDataFrame({"codigo": ["C", "A", "B"]}, geometry=[box(0, 0, 10, 10), box(9, 0, 20, 10), box(20, 0, 30, 10)], crs=31985)
print(sobrepostos(lotes, 1))'''
_DADOS = '''import geopandas as gpd
from shapely.geometry import Polygon, box

x, y = 240000, 9400000
lotes = gpd.GeoDataFrame(
    {"codigo": ["A1", "A2", "B1", "B2"], "aldeia": ["norte", "norte", "sul", "sul"]},
    geometry=[box(x, y + 4000, x + 5000, y + 9000), box(x + 4000, y + 4000, x + 9000, y + 9000), box(x, y, x + 5000, y + 4000),
              Polygon([(x + 5000, y), (x + 9000, y + 4000), (x + 9000, y), (x + 5000, y + 4000)])], crs=31985)
'''
_CORPO4 = '''def limpar(camada, coluna):
    c = camada[camada.geometry.notna()].copy()
    c["geometry"] = [polir(g) for g in c.geometry]
    c = c.dissolve(by=coluna, as_index=False)
    c["geometry"] = [polir(g) for g in c.geometry]
    c["area_ha"] = c.geometry.area / 10000
    return c[[coluna, "area_ha", "geometry"]]
'''
_S4 = _DADOS + '''
from shapely import make_valid
from shapely.ops import unary_union

def polir(g):
    v = make_valid(g)
    partes = v.geoms if hasattr(v, "geoms") else [v]
    return unary_union([p for p in partes if p.geom_type in ("Polygon", "MultiPolygon")])

''' + _CORPO4 + '''
aldeias = limpar(lotes, "aldeia")
print(aldeias[["aldeia", "area_ha"]])
imprimir(aldeias, tinta="mata", nome="«Aldeias|Villages»")'''

MISSAO = missao(("A cerca que se cruza", "The fence that crosses itself"), 50, "03",
    ("Achar, explicar e consertar geometria inválida, e unir lotes sem contar área duas vezes.", "Find, explain and repair invalid geometry, and merge plots without counting area twice."), [
    ideia(("O cadastro que somava demais", "The register that added up too much"), [
        ("Uma associação de pescadores juntou os lotes de duas aldeias, desenhados por cinco pessoas. A soma das áreas passou do tamanho da ilha. E uma das áreas deu **zero**.", "A fishing association gathered the plots of two villages, drawn by five people. The areas added up to more than the island. And one of the areas came out as **zero**."),
        ("No Mundo 03 você arrumou os cantos de um polígono com a mão. Com quatrocentos lotes, o conserto precisa ser código, e código que conserta também precisa **contar o que fez**.", "In World 03 you fixed a polygon's corners by hand. With four hundred plots, the repair has to be code, and code that repairs also has to **say what it did**.")]),
    ex(("O laço de área zero", "The zero-area bow tie"), [
        ("Se os cantos entram fora de ordem, a cerca se cruza e vira um laço. A fórmula da área soma um lado com sinal de mais e o outro com sinal de menos. Os dois se anulam.", "If the corners go in out of order, the fence crosses itself and becomes a bow tie. The area formula adds one side with a plus sign and the other with a minus. They cancel out."),
        ("`is_valid_reason` diz o motivo e o lugar do defeito. É a primeira coisa a pedir, antes de consertar.", "`is_valid_reason` gives the reason and the place of the defect. It is the first thing to ask for, before repairing.")],
        '''from shapely import is_valid_reason, make_valid
from shapely.geometry import Polygon

laco = Polygon([(0, 0), (8, 8), (8, 0), (0, 8)])
print(laco.area)                # 0.0
print(is_valid_reason(laco))    # Self-intersection[4 4]
print(make_valid(laco).area)    # 32.0
print(laco.buffer(0).area)      # 16.0''', quem="siri",
        termo=(("Geometria válida", "Valid geometry"), ("Forma cuja borda não se cruza e cujos buracos ficam dentro dela. As contas de área e de cruzamento só são confiáveis em formas válidas.", "A shape whose edge does not cross itself and whose holes lie inside it. Area and overlay sums are only reliable on valid shapes."))),
    ideia(("`make_valid` ou `buffer(0)`?", "`make_valid` or `buffer(0)`?"), [
        ("`buffer(0)` é um truque antigo que ainda aparece em muito código. No laço, ele **joga metade fora** sem avisar: 16 em vez de 32. `make_valid` guarda tudo, mas pode devolver uma mistura de polígonos com linhas soltas. Fique só com os polígonos.", "`buffer(0)` is an old trick that still turns up in plenty of code. On the bow tie, it **throws half away** without a word: 16 instead of 32. `make_valid` keeps everything, but may return a mix of polygons and loose lines. Keep only the polygons."),
        ("E nenhum dos dois adivinha a intenção. Se a pessoa queria um quadrado e trocou dois cantos, a área certa é 64, e só ela sabe. Por isso todo conserto entra num **relatório** para alguém conferir.", "And neither of them guesses the intent. If the person meant a square and swapped two corners, the right area is 64, and only they know. That is why every repair goes into a **report** for someone to check.")], quem="iara"),
    ideia(("Unir antes de somar", "Merge before adding"), [
        ("Lotes vizinhos desenhados por mãos diferentes se **sobrepõem** em alguns lugares e deixam **frestas** em outros. Somar as áreas conta a sobreposição duas vezes. Unir primeiro (`unary_union`, ou `dissolve` no GeoPandas) e medir depois conta cada pedaço de chão uma vez só.", "Neighbouring plots drawn by different hands **overlap** in some places and leave **slivers** in others. Adding the areas counts the overlap twice. Merging first (`unary_union`, or `dissolve` in GeoPandas) and measuring afterwards counts each patch of ground once."),
        ("Um teste rápido de saúde: `soma das áreas - área da união` é o total de chão contado em dobro. Vizinhos que só encostam têm interseção de área zero, e isso é normal.", "A quick health check: `sum of areas - area of the union` is the total ground counted twice. Neighbours that merely touch have an intersection of zero area, and that is normal.")], quem="iara",
        trecho=P('dobrado = camada.area.sum() - camada.union_all().area', 'doubled = layer.area.sum() - layer.union_all().area')),
], [
    numero(("O laço `(0, 0), (10, 10), (10, 0), (0, 10)` se cruza em `(5, 5)`. Que área `make_valid` recupera?", "The bow tie `(0, 0), (10, 10), (10, 0), (0, 10)` crosses itself at `(5, 5)`. What area does `make_valid` recover?"), 50,
           [("Que formas sobram dos dois lados do cruzamento?", "What shapes are left on each side of the crossing?"), ("Dois triângulos, cada um com base 10 e altura 5.", "Two triangles, each with base 10 and height 5."), ("No laço de lado 8: dois triângulos de 8 × 4 ÷ 2 = 16, no total 32.", "In the bow tie of side 8: two triangles of 8 × 4 ÷ 2 = 16, 32 in total.")],
           ("2 × (10 × 5 ÷ 2) = 50. É metade do quadrado que a pessoa talvez quisesse desenhar.", "2 × (10 × 5 ÷ 2) = 50. It is half of the square the person perhaps meant to draw."), erros=[(100, "100 é o quadrado inteiro. O laço cobre só dois triângulos dele.", "100 is the whole square. The bow tie covers only two triangles of it."), (25, "25 é um triângulo só. É o que o `buffer(0)` deixaria.", "25 is a single triangle. That is what `buffer(0)` would leave.")]),
    escreva("consertar", ("Escreva `consertar(g)`: devolva uma geometria **válida**, só de polígonos, sem perder nenhum pedaço. Forma que já é válida volta igual.", "Write `repair(g)`: return a **valid** geometry, polygons only, without losing any piece. A shape that is already valid comes back the same."),
        '''from shapely import make_valid
from shapely.geometry import Polygon
from shapely.ops import unary_union

def consertar(g):
    return g

laco = Polygon([(0, 0), (10, 10), (10, 0), (0, 10)])
print(laco.is_valid, consertar(laco).area)''', _S1,
        [('all(consertar(g).is_valid for g in _casos)', "Ainda sai forma inválida. `make_valid` conserta.", "An invalid shape still comes out. `make_valid` repairs it."),
         ('all(_perto(consertar(g).area, a, 1e-6) for g, a in zip(_casos, _areas))', "Sumiu ou sobrou área. O `buffer(0)` joga pedaço fora; o `make_valid` não.", "Area went missing or was added. `buffer(0)` throws pieces away; `make_valid` does not."),
         ('all(consertar(g).geom_type in ("Polygon", "MultiPolygon") for g in _casos)', "Veio linha ou ponto junto. Separe as partes com `.geoms` e una só os polígonos.", "A line or point came along. Split the parts with `.geoms` and merge only the polygons.")],
        [("O que `make_valid` pode devolver além de polígono?", "What can `make_valid` return besides a polygon?"), ("Percorra `v.geoms` quando ele existir, filtre por `geom_type` e use `unary_union`.", "Loop over `v.geoms` when it exists, filter by `geom_type` and use `unary_union`."), ("Peneirar areia: passa tudo pela peneira, guarda o que interessa, descarta os fiapos.", "Sifting sand: everything goes through the sieve, you keep what matters and drop the lint.")],
        ("Nada se perdeu, e o que era fiapo de linha ficou de fora.", "Nothing was lost, and the stray bits of line were left out."),
        provas='''from shapely.geometry import Polygon as _P, box as _b
_casos = [_P([(0, 0), (10, 10), (10, 0), (0, 10)]), _P([(0, 0), (4, 0), (4, 4), (4, 9), (4, 4), (0, 4)]), _b(0, 0, 3, 2),
          _P([(0, 0), (6, 0), (6, 6), (0, 6)], [[(1, 1), (5, 1), (5, 5), (1, 5)], [(2, 2), (3, 2), (3, 3), (2, 3)]]), _P([(0, 0), (4, 4), (8, 0), (8, 4), (4, 0), (0, 4)])]
_areas = [50, 16, 6, 21, 16]''',
        erradas=[([("v = make_valid(g)", "v = g.buffer(0)")], 2), ([("return unary_union([p for p in partes if p.geom_type in (\"Polygon\", \"MultiPolygon\")])", "return v")], 3)],
        pacotes=SH, semMapa=True),
    escreva("defeitos", ("Escreva `defeitos(camada)`: uma lista de `(codigo, motivo)` só para as formas com problema, na ordem da camada. O motivo é o texto de `is_valid_reason` **antes do colchete**. Geometria ausente ou vazia recebe `\"sem geometria\"`.", "Write `defects(layer)`: a list of `(code, reason)` only for the shapes with a problem, in the layer's order. The reason is the text of `is_valid_reason` **before the bracket**. A missing or empty geometry gets `\"no geometry\"`."),
        '''import geopandas as gpd
from shapely import is_valid_reason
from shapely.geometry import Polygon

def defeitos(camada):
    return []

lotes = gpd.GeoDataFrame({"codigo": ["A", "B", "C"]}, geometry=[Polygon([(0, 0), (9, 0), (9, 9)]), Polygon([(0, 0), (9, 9), (9, 0), (0, 9)]), None], crs=31985)
print(defeitos(lotes))''', _S2,
        [('_igual(defeitos(_c1), [("B", "Self-intersection")])', "Neste teste só o lote B tem defeito, e o motivo é `Self-intersection`, sem as coordenadas.", "In this test only plot B is faulty, and the reason is `Self-intersection`, without the coordinates."),
         ('_igual(defeitos(_c2), [("Z", "«sem geometria|no geometry»"), ("X", "Hole lies outside shell"), ("W", "«sem geometria|no geometry»")])', "Trate a geometria `None` e a vazia (`is_empty`) antes de perguntar se é válida.", "Handle a `None` geometry and an empty one (`is_empty`) before asking whether it is valid."),
         ('defeitos(_c3) == []', "Camada sem defeito devolve lista vazia.", "A layer with no defects returns an empty list.")],
        [("Que perguntas fazer a cada forma, e em que ordem?", "Which questions should you ask each shape, and in what order?"), ("`g is None or g.is_empty`, depois `g.is_valid`. O texto: `is_valid_reason(g).split(\"[\")[0]`.", "`g is None or g.is_empty`, then `g.is_valid`. The text: `is_valid_reason(g).split(\"[\")[0]`."), ("`\"Porta[3 7]\".split(\"[\")[0]` devolve `\"Porta\"`.", "`\"Door[3 7]\".split(\"[\")[0]` returns `\"Door\"`.")],
        ("Com essa lista, quem desenhou o lote sabe qual abrir e o que procurar.", "With that list, whoever drew the plot knows which one to open and what to look for."),
        provas='''import geopandas as _g
from shapely.geometry import Polygon as _P, box as _b
_f = lambda ks, gs: _g.GeoDataFrame({"codigo": ks}, geometry=gs, crs=31985)
_laco = _P([(0, 0), (9, 9), (9, 0), (0, 9)])
_c1 = _f(["A", "B", "D"], [_b(0, 0, 1, 1), _laco, _b(3, 3, 4, 4)])
_c2 = _f(["Z", "Y", "X", "W"], [None, _b(0, 0, 1, 1), _P([(0, 0), (4, 0), (4, 4), (0, 4)], [[(6, 6), (7, 6), (7, 7)]]), _P()])
_c3 = _f(["Q"], [_b(0, 0, 1, 1)])''',
        erradas=[([('.split("[")[0]', "")], 1), ([(" or g.is_empty", "")], 2)], pacotes=GP, semMapa=True),
    escreva("sobrepostos", ("Escreva `sobrepostos(camada, minimo)`: os pares de códigos cuja interseção tem **mais** de `minimo` m². Cada par sai uma vez, em ordem alfabética, e a lista também. Vizinhos que só encostam não contam.", "Write `overlapping(layer, minimum)`: the pairs of codes whose intersection is **more** than `minimum` m². Each pair appears once, in alphabetical order, and so does the list. Neighbours that merely touch do not count."),
        '''import geopandas as gpd
from shapely.geometry import box

def sobrepostos(camada, minimo):
    return []

lotes = gpd.GeoDataFrame({"codigo": ["C", "A", "B"]}, geometry=[box(0, 0, 10, 10), box(9, 0, 20, 10), box(20, 0, 30, 10)], crs=31985)
print(sobrepostos(lotes, 1))''', _S3,
        [('_igual(sobrepostos(_c1, 1), [("A", "C")])', "O resultado do exemplo é `[(\"A\", \"C\")]`: A e B só encostam, e um lote não se compara com ele mesmo.", "The example's result is `[(\"A\", \"C\")]`: A and B merely touch, and a plot is not compared with itself."),
         ('_igual(sobrepostos(_c2, 5), _r2) and _igual(sobrepostos(_c2, 0), _r0)', "Num cadastro sorteado de 25 lotes, a lista não bateu. Confira o `minimo`, a ordem e se cada par aparece uma vez só.", "On a random register of 25 plots, the list did not match. Check the `minimum`, the order and that each pair appears only once.")],
        [("`intersects` diz sim para quem só encosta. Que medida separa os casos?", "`intersects` says yes to shapes that merely touch. Which measure separates the cases?"), ("Dois laços, `i` e `j > i`, e `a.intersection(b).area > minimo`. `tuple(sorted(...))` ordena o par.", "Two loops, `i` and `j > i`, and `a.intersection(b).area > minimum`. `tuple(sorted(...))` orders the pair."), ("Numa roda de 4 pessoas há 6 apertos de mão, e não 16: cada par conta uma vez.", "In a group of 4 people there are 6 handshakes, not 16: each pair counts once.")],
        ("Agora dá para bater na porta dos dois vizinhos certos.", "Now you can knock on the right two neighbours' doors."),
        provas='''import random as _r
import geopandas as _g
from shapely.geometry import box as _b
_z = _r.Random(4)
_c1 = _g.GeoDataFrame({"codigo": ["C", "A", "B"]}, geometry=[_b(0, 0, 10, 10), _b(9, 0, 20, 10), _b(20, 0, 30, 10)], crs=31985)
_q = [(_z.uniform(0, 90), _z.uniform(0, 90), _z.uniform(8, 25), _z.uniform(8, 25)) for _ in range(25)]
_k = [f"L{i:02d}" for i in range(25)]
_z.shuffle(_k)
_c2 = _g.GeoDataFrame({"codigo": _k}, geometry=[_b(x, y, x + a, y + b) for x, y, a, b in _q], crs=31985)
_par = lambda m: sorted(tuple(sorted((_k[i], _k[j]))) for i in range(25) for j in range(i) if max(0, min(_q[i][0] + _q[i][2], _q[j][0] + _q[j][2]) - max(_q[i][0], _q[j][0])) * max(0, min(_q[i][1] + _q[i][3], _q[j][1] + _q[j][3]) - max(_q[i][1], _q[j][1])) > m)
_r2, _r0 = _par(5), _par(0)''',
        erradas=[([("formas[i].intersection(formas[j]).area > minimo", "formas[i].intersects(formas[j])")], 1), ([("range(i + 1, len(formas))", "range(len(formas))")], 1), ([("tuple(sorted((codigos[i], codigos[j])))", "(codigos[i], codigos[j])")], 1)],
        outras=['''import geopandas as gpd
def sobrepostos(camada, minimo):
    c = camada.reset_index(drop=True)
    o = gpd.overlay(c, c, keep_geom_type=True)
    o = o[(o["codigo_1"] < o["codigo_2"]) & (o.area > minimo)]
    return sorted(zip(o["codigo_1"], o["codigo_2"]))'''],
        pacotes=GP, semMapa=True),
    escreva("limpar", ("O serviço completo. Escreva `limpar(camada, coluna)`: **uma linha por valor** de `coluna`, com geometria válida só de polígonos e a coluna `area_ha`, em hectares, sem contar chão duas vezes. Lote sem geometria fica de fora. A camada vem em metros.", "The full job. Write `clean_up(layer, column)`: **one row per value** of `column`, with valid polygon-only geometry and an `area_ha` column, in hectares, counting no ground twice. Plots with no geometry are left out. The layer comes in metres."),
        _DADOS + '''
def limpar(camada, coluna):
    return camada

aldeias = limpar(lotes, "aldeia")
print(aldeias)
imprimir(aldeias, tinta="mata", nome="«Aldeias|Villages»")''', _S4,
        [('len(_r1) == 2 and sorted(_r1["aldeia"]) == ["norte", "sul"] and "area_ha" in _r1.columns', "Uma linha por aldeia, com as colunas `aldeia`, `area_ha` e a geometria. `dissolve(by=coluna, as_index=False)` faz a união por grupo.", "One row per village, with the columns `village_name`, `area_ha` and the geometry. `dissolve(by=column, as_index=False)` merges by group."),
         ('_r1.geometry.is_valid.all() and set(_r1.geom_type) <= {"Polygon", "MultiPolygon"}', "Ainda há forma inválida ou linha solta no resultado.", "There is still an invalid shape or a loose line in the result."),
         ('_igual(_areas(_r1, "aldeia"), {"norte": 4500.0, "sul": 2800.0}, .0001)', "As áreas não batem. Conserte antes de unir e meça **depois** da união: no norte, dois lotes dividem uma faixa de 500 ha. Um hectare são 10.000 m².", "The areas do not match. Repair before merging and measure **after** the merge: in the north, two plots share a 500 ha strip. One hectare is 10,000 m²."),
         ('_igual(_areas(limpar(_c2, "dono"), "dono"), _a2, .0001)', "Falhou em outro cadastro, com outra coluna de grupo, um lote sem geometria e lotes repetidos.", "It failed on another register, with another grouping column, a plot with no geometry and repeated plots."),
         ('"geometry" in _c1.columns and len(_c1) == 4 and not _c1.geometry.is_valid.all()', "A função mudou a camada original. Trabalhe numa cópia.", "The function changed the original layer. Work on a copy.")],
        [("Em que ordem ficam: medir, unir, consertar, descartar?", "What is the order of: measure, merge, repair, discard?"), ("Descartar ausentes, consertar cada forma, `dissolve`, medir. A sua `consertar` do exercício 2 serve aqui.", "Discard missing ones, repair each shape, `dissolve`, measure. Your `repair` from exercise 2 works here."), ("Contar convidados de duas famílias: primeiro uma lista única por família, depois o total. Somar as listas soltas conta o primo duas vezes.", "Counting guests from two families: first one list per family, then the total. Adding loose lists counts the cousin twice.")],
        ("O cadastro fecha: 7.300 ha, e não os 7.800 da soma apressada.", "The register adds up: 7,300 ha, not the 7,800 of the hasty sum."),
        provas='''import geopandas as _g
from shapely.geometry import Polygon as _P, box as _b
_x, _y = 240000, 9400000
_c1 = _g.GeoDataFrame({"codigo": ["A1", "A2", "B1", "B2"], "aldeia": ["norte", "norte", "sul", "sul"]}, geometry=[_b(_x, _y + 4000, _x + 5000, _y + 9000), _b(_x + 4000, _y + 4000, _x + 9000, _y + 9000), _b(_x, _y, _x + 5000, _y + 4000), _P([(_x + 5000, _y), (_x + 9000, _y + 4000), (_x + 9000, _y), (_x + 5000, _y + 4000)])], crs=31985)
_r1 = limpar(_c1, "aldeia")
_areas = lambda c, k: {a: float(b) for a, b in zip(c[k], c["area_ha"])}
_c2 = _g.GeoDataFrame({"dono": ["u", "v", "u", "u", "w"]}, geometry=[_b(0, 0, 300, 300), None, _b(0, 0, 300, 300), _b(300, 0, 400, 300), _P([(0, 0), (200, 0), (200, 200), (200, 500), (200, 200), (0, 200)])], crs=31985)
_a2 = {"u": 12.0, "w": 4.0}''',
        erradas=[([(_CORPO4, '''def limpar(camada, coluna):
    c = camada[camada.geometry.notna()].copy()
    c["geometry"] = [polir(g) for g in c.geometry]
    c["area_ha"] = c.geometry.area / 10000
    return c.dissolve(by=coluna, as_index=False, aggfunc={"area_ha": "sum"})
''')], 3), ([("v = make_valid(g)", "v = g.buffer(0)")], 3), ([("c.geometry.area / 10000", "c.geometry.area / 1000000")], 3), ([("camada[camada.geometry.notna()].copy()", "camada.copy()")], 4)],
        pacotes=GP),
    escolha(("O programa consertou 37 de 412 lotes. O que vai junto com o arquivo novo?", "The program repaired 37 of 412 plots. What goes along with the new file?"), [
        op("A lista dos 37, com o motivo, a área antes e a área depois", "The list of the 37, with the reason, the area before and the area after", "Quem desenhou confere só esses, e sabe onde o conserto pode ter mudado o sentido.", "Whoever drew them checks only those, and knows where the repair may have changed the meaning.", True),
        op("Uma nota de que todas as geometrias foram validadas e estão corretas", "A note that all geometries have been validated and are correct", "Válida não é correta. Um quadrado desenhado como laço sai válido, com metade da área.", "Valid is not correct. A square drawn as a bow tie comes out valid, with half the area."),
        op("O código usado, já que quem precisar pode rodar tudo de novo e comparar", "The code used, since anyone who needs it can run everything again and compare", "O código ajuda, mas o pescador não vai rodá-lo. Entregue também a lista.", "The code helps, but the fisherman will not run it. Hand over the list too.")],
        [("Quem consegue dizer se o conserto respeitou a intenção?", "Who can say whether the repair respected the intent?"), ("Procure o que essa pessoa precisa ver.", "Look for what that person needs to see."), ("O revisor devolve o texto com as mudanças marcadas, e não só a versão final.", "An editor returns the text with changes marked, not just the final version.")],
        ("Conserto automático pede lista do que mudou.", "Automatic repair calls for a list of what changed.")),
], ("Primeiro **diagnostique** (`is_valid_reason`), depois conserte com `make_valid` e guarde só os polígonos. **Una antes de medir**: a soma das partes conta a sobreposição duas vezes.", "First **diagnose** (`is_valid_reason`), then repair with `make_valid` and keep only the polygons. **Merge before measuring**: the sum of the parts counts overlaps twice."), quem="siri")
