"""a06 · O índice que poupa conta: caixas, grade e árvore, para não comparar tudo com tudo."""
from .pecas import P, escolha, escreva, ex, ideia, missao, numero, op

SH = ("shapely",)
_S1 = '''def caixas_tocam(a, b):
    return a[0] <= b[2] and b[0] <= a[2] and a[1] <= b[3] and b[1] <= a[3]

print(caixas_tocam((0, 0, 4, 4), (3, 3, 9, 9)))
print(caixas_tocam((0, 0, 4, 4), (6, 0, 9, 9)))'''
_S2 = '''def montar_grade(pontos, lado):
    grade = {}
    for i, (x, y) in enumerate(pontos):
        grade.setdefault((int(x // lado), int(y // lado)), []).append(i)
    return grade

pontos = [(12, 7), (18, 3), (25, 7), (-3, 4)]
print(montar_grade(pontos, 10))'''
_G = '''def montar_grade(pontos, lado):
    grade = {}
    for i, (x, y) in enumerate(pontos):
        grade.setdefault((int(x // lado), int(y // lado)), []).append(i)
    return grade
'''
_S3 = _G + '''
def perto_de(pontos, grade, lado, x, y, raio):
    achados = []
    for cx in range(int((x - raio) // lado), int((x + raio) // lado) + 1):
        for cy in range(int((y - raio) // lado), int((y + raio) // lado) + 1):
            for i in grade.get((cx, cy), []):
                px, py = pontos[i]
                if (px - x) ** 2 + (py - y) ** 2 <= raio ** 2:
                    achados.append(i)
    return sorted(achados)

pontos = [(12, 7), (18, 3), (25, 7), (-3, 4), (90, 90)]
grade = montar_grade(pontos, 10)
print(perto_de(pontos, grade, 10, 15, 5, 11))'''
_B4 = '''from shapely import STRtree
from shapely.geometry import Point, box

bairros = [box(0, 0, 10, 10), box(10, 0, 20, 10), Point(30, 5).buffer(5)]
pontos = [Point(3, 3), Point(10, 5), Point(34, 9), Point(30, 5)]
'''
_S4 = _B4 + '''
def em_qual(pontos, bairros):
    arvore = STRtree(bairros)
    r = []
    for p in pontos:
        candidatos = arvore.query(p)
        certos = [int(i) for i in candidatos if bairros[i].covers(p)]
        r.append(min(certos) if certos else None)
    return r

print(em_qual(pontos, bairros))'''

MISSAO = missao(("O índice que poupa conta", "The index that saves work"), 50, "06",
    ("Construir uma grade de busca e usar a árvore do Shapely para cortar milhões de comparações.", "Build a search grid and use Shapely's tree to cut out millions of comparisons."), [
    ideia(("Dois milhões de perguntas", "Two million questions"), [
        ("Vinte mil casas, cem setores: para saber em qual setor cada casa cai, o jeito direto pergunta tudo a todos. São 2 milhões de testes de \"está dentro?\", e cada um percorre a borda inteira do polígono.", "Twenty thousand homes, a hundred sectors: to know which sector each home falls in, the direct way asks everyone about everything. That is 2 million \"is it inside?\" tests, and each one walks the polygon's whole edge."),
        ("Quase todas as respostas são não, e dá para ver de longe. O `sjoin` do Mundo 06 já evita isso por dentro. Aqui você constrói o mecanismo.", "Nearly all the answers are no, and you can tell from afar. The `sjoin` from World 06 already avoids this inside. Here you build the mechanism.")]),
    ideia(("Primeiro a caixa, depois a forma", "First the box, then the shape"), [
        ("Todo polígono cabe numa caixa: menor x, menor y, maior x, maior y. Comparar duas caixas são quatro contas, não importa se a forma tem 4 ou 40 mil cantos.", "Every polygon fits in a box: smallest x, smallest y, largest x, largest y. Comparing two boxes takes four sums, whether the shape has 4 corners or 40 thousand."),
        ("Se as caixas não se tocam, as formas também não se tocam. O contrário **não** vale: caixas podem se tocar com as formas longe uma da outra. Por isso o trabalho tem duas etapas: a caixa descarta, a forma decide.", "If the boxes do not touch, neither do the shapes. The reverse does **not** hold: boxes can touch while the shapes are far apart. So the job has two stages: the box rules out, the shape decides.")], quem="iara",
        termo=(("Caixa envolvente", "Bounding box"), ("O menor retângulo de lados retos, alinhado aos eixos, em que a forma cabe. No Shapely, `forma.bounds`.", "The smallest straight rectangle, aligned to the axes, that holds the shape. In Shapely, `shape.bounds`."))),
    ex(("A grade: um armário de gavetas", "The grid: a chest of drawers"), [
        ("Corte o plano em quadrados e guarde cada ponto na gaveta do quadrado dele. Para achar o que está perto, abra só as gavetas que o raio alcança.", "Cut the plane into squares and store each point in its square's drawer. To find what is near, open only the drawers the radius reaches."),
        ("A gaveta é a divisão inteira **para baixo**, `//`. Cuidado com `int(x / lado)`: em coordenadas negativas ele arredonda para o zero e mistura duas gavetas.", "The drawer is the division rounded **down**, `//`. Beware of `int(x / side)`: with negative coordinates it rounds towards zero and mixes two drawers.")],
        '''lado = 100
print(250 // lado, 40 // lado)   # 2 0
print(-30 // lado)               # -1
print(int(-30 / lado))           # 0
print({(2, 0): [7], (-1, 0): [3]})''', quem="siri"),
    ideia(("A árvore já vem pronta", "The tree comes ready made"), [
        ("A grade sofre quando tudo se amontoa numa gaveta. A `STRtree` do Shapely agrupa caixas vizinhas em caixas maiores, e estas em outras maiores. A busca desce só pelos ramos que tocam a pergunta.", "A grid suffers when everything piles up in one drawer. Shapely's `STRtree` groups neighbouring boxes into larger boxes, and those into larger ones still. The search goes down only the branches that touch the question."),
        ("`arvore.query(forma)` devolve **candidatos** pela caixa, como números de posição. Falta a segunda etapa: testar a forma de verdade.", "`tree.query(shape)` returns **candidates** by box, as position numbers. The second stage is still missing: testing the real shape.")], quem="iara",
        trecho=P('arvore = STRtree(bairros)\narvore.query(ponto)   # array([4, 7])', 'tree = STRtree(districts)\ntree.query(point)   # array([4, 7])')),
], [
    numero(("São 6.000 pontos e 400 polígonos. Sem índice, cada ponto é testado contra todos. Com o índice, cada ponto é testado, em média, contra 4 candidatos. Quantas vezes menos testes?", "There are 6,000 points and 400 polygons. With no index, each point is tested against all of them. With the index, each point is tested, on average, against 4 candidates. How many times fewer tests?"), 100,
           [("Conte os testes nos dois casos.", "Count the tests in both cases."), ("6.000 × 400 contra 6.000 × 4.", "6,000 × 400 against 6,000 × 4."), ("Se fossem 10 pontos e 30 polígonos, com 3 candidatos: 300 testes contra 30, dez vezes menos.", "With 10 points and 30 polygons, and 3 candidates: 300 tests against 30, ten times fewer.")],
           ("2.400.000 ÷ 24.000 = 100. O número de pontos nem entra na razão: o ganho vem de descartar polígonos.", "2,400,000 ÷ 24,000 = 100. The number of points does not even enter the ratio: the gain comes from ruling out polygons."), erros=[(24000, "24.000 é quantos testes sobram. A pergunta é quantas vezes menos.", "24,000 is how many tests remain. The question is how many times fewer."), (2400000, "2.400.000 são os testes sem índice. Divida pelos que sobram com ele.", "2,400,000 is the tests with no index. Divide by those that remain with it.")]),
    escreva("caixas_tocam", ("Escreva `caixas_tocam(a, b)`. Cada caixa é `(xmin, ymin, xmax, ymax)`. Devolva `True` se elas dividem algum ponto. Encostar vale.", "Write `boxes_touch(a, b)`. Each box is `(xmin, ymin, xmax, ymax)`. Return `True` if they share any point. Touching counts."),
        '''def caixas_tocam(a, b):
    return a[0] <= b[0] <= a[2] and a[1] <= b[1] <= a[3]

print(caixas_tocam((0, 0, 4, 4), (3, 3, 9, 9)))
print(caixas_tocam((0, 0, 4, 4), (6, 0, 9, 9)))''', _S1,
        [('_confere(caixas_tocam, [((0, 0, 4, 4), (3, 3, 9, 9)), ((3, 3, 9, 9), (0, 0, 4, 4)), ((0, 0, 4, 4), (6, 0, 9, 9))], _ref)', "Troque a ordem das caixas e o resultado muda. A resposta não pode depender de quem vem primeiro.", "Swap the order of the boxes and the result changes. The answer must not depend on which comes first."),
         ('_confere(caixas_tocam, [((0, 4, 10, 6), (4, 0, 6, 10)), ((0, 0, 9, 9), (3, 3, 4, 4)), ((3, 3, 4, 4), (0, 0, 9, 9))], _ref)', "Há cruzamento em que nenhum canto de uma caixa cai dentro da outra: pense numa cruz.", "There are crossings where no corner of one box falls inside the other: think of a plus sign."),
         ('_confere(caixas_tocam, _casos, _ref)', "Quase. Encostar pela borda ou pelo canto também conta: use `<=`.", "Nearly. Touching at the edge or corner counts too: use `<=`.")],
        [("É mais fácil dizer quando elas **não** se tocam. Quais são os quatro casos?", "It is easier to say when they do **not** touch. What are the four cases?"), ("Em cada eixo: o começo de uma vem antes do fim da outra, nos dois sentidos.", "On each axis: one starts before the other ends, both ways round."), ("Duas reuniões se chocam se a primeira começa antes de a segunda acabar **e** a segunda começa antes de a primeira acabar.", "Two meetings clash if the first starts before the second ends **and** the second starts before the first ends.")],
        ("Quatro comparações, para qualquer forma.", "Four comparisons, for any shape."),
        provas='''import random as _r
def _ref(a, b):
    return not (a[2] < b[0] or b[2] < a[0] or a[3] < b[1] or b[3] < a[1])
_z = _r.Random(6)
def _cx():
    x, y = _z.randint(0, 8), _z.randint(0, 8)
    return (x, y, x + _z.randint(1, 5), y + _z.randint(1, 5))
_casos = [(_cx(), _cx()) for _ in range(300)] + [((0, 0, 2, 2), (2, 2, 3, 3))]''',
        erradas=[("def caixas_tocam(a, b):\n    d = lambda p, q: any(q[0] <= x <= q[2] and q[1] <= y <= q[3] for x in (p[0], p[2]) for y in (p[1], p[3]))\n    return d(a, b) or d(b, a)", 2), ([("<=", "<")], 3)],
        outras=["from shapely.geometry import box\ndef caixas_tocam(a, b):\n    return box(*a).intersects(box(*b))"], pacotes=SH, semMapa=True),
    escreva("montar_grade", ("Escreva `montar_grade(pontos, lado)`: um dicionário em que a chave é a gaveta `(coluna, linha)` e o valor é a lista dos **números** dos pontos que caem nela. Os pontos podem ter coordenada negativa.", "Write `build_grid(points, side)`: a dictionary where the key is the drawer `(column, row)` and the value is the list of the **numbers** of the points that fall in it. Points may have negative coordinates."),
        '''def montar_grade(pontos, lado):
    return {}

pontos = [(12, 7), (18, 3), (25, 7), (-3, 4)]
print(montar_grade(pontos, 10))''', _S2,
        [('_igual(_g(montar_grade([(12, 7), (18, 3), (25, 7)], 10)), {(1, 0): [0, 1], (2, 0): [2]})', "No exemplo, os pontos 0 e 1 caem na gaveta `(1, 0)` e o ponto 2 na `(2, 0)`.", "In the example, points 0 and 1 fall in drawer `(1, 0)` and point 2 in `(2, 0)`."),
         ('_igual(_g(montar_grade(_ps, 10)), _ref(_ps, 10))', "Falhou com coordenada negativa: −3 pertence à gaveta −1, e não à 0. Use `//`.", "It failed with a negative coordinate: −3 belongs to drawer −1, not 0. Use `//`."),
         ('_igual(_g(montar_grade(_ps, 2.5)), _ref(_ps, 2.5))', "Falhou com outro `lado`.", "It failed with another `side`.")],
        [("Dado um ponto, que conta diz a coluna dele?", "Given a point, which sum tells its column?"), ("`enumerate(pontos)` dá número e ponto. `grade.setdefault(chave, []).append(i)` cria a gaveta se faltar.", "`enumerate(points)` gives number and point. `grid.setdefault(key, []).append(i)` creates the drawer if missing."), ("Guardar palavras pela primeira letra: `d.setdefault(\"m\", []).append(\"mar\")`, e o dicionário vira `{\"m\": [\"mar\"]}`.", "Storing words by first letter: `d.setdefault(\"s\", []).append(\"sea\")`, and the dictionary becomes `{\"s\": [\"sea\"]}`.")],
        ("Armário montado, numa passada só pelos pontos.", "Drawers filled, in a single pass over the points."),
        provas='''import random as _r
_z = _r.Random(3)
_ps = [(_z.uniform(-40, 40), _z.uniform(-40, 40)) for _ in range(80)] + [(-10, 10), (0, 0)]
_g = lambda d: {(int(k[0]), int(k[1])): sorted(v) for k, v in d.items() if v}
def _ref(ps, l):
    r = {}
    for i, (x, y) in enumerate(ps):
        r.setdefault((math.floor(x / l), math.floor(y / l)), []).append(i)
    return r''',
        erradas=[([("(int(x // lado), int(y // lado))", "(int(x / lado), int(y / lado))")], 2), ([(".append(i)", ".append((x, y))")], 1)], semMapa=True),
    escreva("perto_de", ("Use a grade. Escreva `perto_de(pontos, grade, lado, x, y, raio)`: os números dos pontos a até `raio` de `(x, y)`, em ordem. Abra **só as gavetas que o raio alcança**: o teste conta quantos pontos você olhou. O raio pode ser maior que o lado.", "Use the grid. Write `near_to(points, grid, side, x, y, radius)`: the numbers of the points within `radius` of `(x, y)`, sorted. Open **only the drawers the radius reaches**: the test counts how many points you looked at. The radius may be larger than the side."),
        _G + '''
def perto_de(pontos, grade, lado, x, y, raio):
    achados = []
    for i, (px, py) in enumerate(pontos):
        if (px - x) ** 2 + (py - y) ** 2 <= raio ** 2:
            achados.append(i)
    return achados

pontos = [(12, 7), (18, 3), (25, 7), (-3, 4), (90, 90)]
grade = montar_grade(pontos, 10)
print(perto_de(pontos, grade, 10, 15, 5, 11))''', _S3,
        [('all(sorted(_busca(*c)) == _bruta(*c) for c in _casos[:20])', "Faltou ou sobrou ponto numa busca de raio menor que o lado. A distância ainda precisa ser testada, e o ponto da gaveta vizinha pode estar perto.", "A point was missing or extra in a search with a radius smaller than the side. The distance still has to be tested, and a point in the next drawer may be near."),
         ('all(sorted(_busca(*c)) == _bruta(*c) for c in _casos)', "Faltou ponto quando o raio é maior que o lado. Calcule quantas gavetas ele alcança, em vez de abrir sempre 9.", "A point was missing when the radius is larger than the side. Work out how many drawers it reaches, instead of always opening 9."),
         ('all(_busca(*c) == _bruta(*c) for c in _casos)', "Os pontos estão certos, mas fora de ordem. Devolva a lista em ordem.", "The points are right, but out of order. Return the list sorted."),
         ('_olhados() < 200', "Está certo, mas você olhou pontos demais. Percorra as gavetas da grade, e não a lista inteira.", "It is right, but you looked at too many points. Go through the grid's drawers, not the whole list.")],
        [("Que colunas da grade o intervalo de `x - raio` a `x + raio` toca?", "Which grid columns does the interval from `x - radius` to `x + radius` touch?"), ("`range(int((x - raio) // lado), int((x + raio) // lado) + 1)`, e o mesmo em y. `grade.get(gaveta, [])` evita erro na gaveta vazia.", "`range(int((x - radius) // side), int((x + radius) // side) + 1)`, and the same in y. `grid.get(drawer, [])` avoids an error on an empty drawer."), ("Lojas entre os números 180 e 420, com quarteirões de 100: quarteirões 1, 2, 3 e 4. Só esses quatro.", "Shops between numbers 180 and 420, with blocks of 100: blocks 1, 2, 3 and 4. Only those four.")],
        ("Dos 3.000 pontos, você olhou menos de 200 por busca. Isso é um índice espacial.", "Out of 3,000 points, you looked at fewer than 200 per search. That is a spatial index."),
        provas='''import random as _r
class _Conta(list):
    n = 0
    def __getitem__(self, i):
        _Conta.n += 1
        return super().__getitem__(i)
    def __iter__(self):
        for v in super().__iter__():
            _Conta.n += 1
            yield v
_z = _r.Random(12)
_cru = [(_z.uniform(-500, 500), _z.uniform(-500, 500)) for _ in range(3000)]
_gr = {}
for _i, (_x, _y) in enumerate(_cru):
    _gr.setdefault((math.floor(_x / 50), math.floor(_y / 50)), []).append(_i)
_ps = _Conta(_cru)
_busca = lambda x, y, raio: perto_de(_ps, _gr, 50, x, y, raio)
_bruta = lambda x, y, raio: [i for i, p in enumerate(_cru) if (p[0] - x) ** 2 + (p[1] - y) ** 2 <= raio ** 2]
_casos = [(_z.uniform(-450, 450), _z.uniform(-450, 450), 30) for _ in range(20)] + [(_z.uniform(-450, 450), _z.uniform(-450, 450), 140) for _ in range(10)]
def _olhados():
    _Conta.n = 0
    for c in _casos[:20]:
        _busca(*c)
    return _Conta.n / 20''',
        erradas=[([("range(int((x - raio) // lado), int((x + raio) // lado) + 1)", "range(int(x // lado) - 1, int(x // lado) + 2)"), ("range(int((y - raio) // lado), int((y + raio) // lado) + 1)", "range(int(y // lado) - 1, int(y // lado) + 2)")], 2),
                 ([("                if (px - x) ** 2 + (py - y) ** 2 <= raio ** 2:\n                    achados", "                if True:\n                    achados")], 1), ([("return sorted(achados)", "return achados")], 3)], semMapa=True),
    escolha(("Um município tem 80 mil pontos e um único polígono de restinga, com 60 mil cantos, que ocupa a costa inteira. O índice quase não ajudou. O que resolve?", "A municipality has 80 thousand points and a single coastal woodland polygon, with 60 thousand corners, that spans the whole coast. The index barely helped. What fixes it?"), [
        op("Cortar o polígono em pedaços menores e indexar os pedaços", "Cut the polygon into smaller pieces and index the pieces", "Cada pedaço tem caixa pequena e poucos cantos. O índice volta a descartar.", "Each piece has a small box and few corners. The index can rule things out again.", True),
        op("Usar uma árvore mais funda, com menos caixas em cada ramo", "Use a deeper tree, with fewer boxes on each branch", "Há uma forma só. Com uma caixa que cobre tudo, não há o que descartar.", "There is only one shape. With a box that covers everything, there is nothing to rule out."),
        op("Indexar os pontos em vez do polígono, que assim é visitado uma vez", "Index the points instead of the polygon, so it is visited just once", "Quase todos os pontos caem na caixa dele, e cada um ainda percorre 60 mil cantos.", "Nearly every point falls in its box, and each one still walks 60 thousand corners.")],
        [("De onde vem o ganho do índice: de descartar o quê?", "Where does the index's gain come from: ruling out what?"), ("Compare o tamanho da caixa com o tamanho da costa.", "Compare the size of the box with the size of the coast."), ("Uma lista telefônica com um sobrenome só não fica mais rápida com índice por sobrenome.", "A phone book with a single surname gets no faster with an index by surname.")],
        ("Índice bom precisa de caixas pequenas. No PostGIS, o nome desse corte é `ST_Subdivide`.", "A good index needs small boxes. In PostGIS, this cut is called `ST_Subdivide`.")),
    escreva("em_qual", ("Escreva `em_qual(pontos, bairros)` com `STRtree`: para cada ponto, o número do bairro em que ele cai, ou `None`. Ponto na divisa conta, e se couber em mais de um, vale o **menor** número.", "Write `in_which(points, districts)` with `STRtree`: for each point, the number of the district it falls in, or `None`. A point on the border counts, and if it fits in more than one, the **lowest** number wins."),
        _B4 + '''
def em_qual(pontos, bairros):
    return [None for p in pontos]

print(em_qual(pontos, bairros))''', _S4,
        [('_igual(_l(em_qual(_p1, _b1)), [0, None, 2])', "O segundo ponto cai no canto da caixa do círculo, mas fora do círculo. `query` só dá candidatos: teste a forma.", "The second point falls in the corner of the circle's box, but outside the circle. `query` only gives candidates: test the shape."),
         ('_igual(_l(em_qual(_p2, _b1)), [0, 0])', "Ponto na divisa ficou sem bairro ou foi para o maior número. `covers` aceita a borda, e `min` escolhe o menor.", "A point on the border got no district or went to the highest number. `covers` accepts the edge, and `min` picks the lowest."),
         ('_igual(_l(em_qual(_p3, _b3)), _r3)', "Falhou num conjunto sorteado de 400 pontos e 60 formas que se sobrepõem.", "It failed on a random set of 400 points and 60 overlapping shapes."),
         ('_usa(_codigo, "STRtree", "sindex", "sjoin")', "O resultado está certo. Falta usar o índice: monte uma `STRtree(bairros)` e pergunte a ela.", "The result is right. What is missing is the index: build an `STRtree(districts)` and ask it.")],
        [("Quais são as duas etapas da busca?", "What are the two stages of the search?"), ("`arvore.query(p)` traz posições pela caixa. Filtre com `bairros[i].covers(p)`.", "`tree.query(p)` brings positions by box. Filter with `districts[i].covers(p)`."), ("Achar a casa de um amigo: primeiro as ruas do bairro certo, depois a porta com o número dele.", "Finding a friend's home: first the streets in the right district, then the door with their number.")],
        ("A caixa descarta, a forma decide. É o que o `sjoin` faz por dentro.", "The box rules out, the shape decides. That is what `sjoin` does inside."),
        provas='''import random as _r
from shapely.geometry import Point as _P, box as _x
_b1 = [_x(0, 0, 10, 10), _x(10, 0, 20, 10), _P(30, 5).buffer(5)]
_p1, _p2 = [_P(3, 3), _P(34.5, 9.5), _P(30, 5)], [_P(10, 5), _P(0, 0)]
_z = _r.Random(2)
_b3 = [_P(_z.uniform(0, 100), _z.uniform(0, 100)).buffer(_z.uniform(4, 14), 4) for _ in range(60)]
_p3 = [_P(_z.uniform(0, 110), _z.uniform(0, 110)) for _ in range(400)]
_r3 = [next((i for i, b in enumerate(_b3) if b.covers(p)), None) for p in _p3]
_l = lambda r: [None if v is None or v != v else int(v) for v in r]''',
        erradas=[([("if bairros[i].covers(p)]", "]")], 1), ([(".covers(p)", ".contains(p)")], 2), ([("min(certos)", "certos[0]")], 3), ("def em_qual(pontos, bairros):\n    return [next((i for i, b in enumerate(bairros) if b.covers(p)), None) for p in pontos]", 4)],
        outras=['''from shapely import STRtree
def em_qual(pontos, bairros):
    r = [None] * len(pontos)
    for i, j in zip(*STRtree(bairros).query(pontos, predicate="intersects")):
        r[i] = int(j) if r[i] is None else min(r[i], int(j))
    return r'''], pacotes=SH, semMapa=True),
], ("Índice espacial em duas etapas: a **caixa descarta**, a **forma decide**. `query` devolve candidatos, e não respostas. Forma gigante derrota o índice: corte em pedaços.", "A spatial index in two stages: the **box rules out**, the **shape decides**. `query` returns candidates, not answers. A giant shape defeats the index: cut it into pieces."), quem="siri")
