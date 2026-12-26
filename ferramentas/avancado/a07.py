"""a07 · O mapa que engana: números pequenos, a escolha da grade e a taxa que pede ajuda aos vizinhos."""
from mundos.m07 import MUN

from .pecas import GP, P, escolha, escreva, ex, ideia, missao, numero, op

_S1 = '''def taxa_por_grade(lugares, lado):
    casos, gente = {}, {}
    for x, y, c, p in lugares:
        quadro = (int(x // lado), int(y // lado))
        casos[quadro] = casos.get(quadro, 0) + c
        gente[quadro] = gente.get(quadro, 0) + p
    return {q: casos[q] / gente[q] * 1000 for q in casos if gente[q] > 0}

lugares = [(1, 1, 9, 100), (2, 3, 1, 900), (6, 1, 5, 1000), (7, 8, 0, 0)]
for lado in (5, 10):
    print(lado, taxa_por_grade(lugares, lado))'''
_SUA = '''def suavizar(casos, pessoas):
    media = sum(casos) / sum(pessoas)
    taxas = [c / p for c, p in zip(casos, pessoas)]
    total, n = sum(pessoas), len(pessoas)
    variancia = sum(p * (t - media) ** 2 for t, p in zip(taxas, pessoas)) / total - media / (total / n)
    variancia = max(variancia, 0)
    r = []
    for t, p in zip(taxas, pessoas):
        peso = variancia / (variancia + media / p) if media else 0
        r.append(peso * t + (1 - peso) * media)
    return r
'''
_S2 = _SUA + '''
casos = [0, 3, 60, 150, 4]
pessoas = [400, 500, 20000, 90000, 3000]
for c, p, t in zip(casos, pessoas, suavizar(casos, pessoas)):
    print(p, round(c / p * 10000, 1), "->", round(t * 10000, 1))'''
_B3 = '''import geopandas as gpd

municipios = gpd.read_file("municipios.geojson")

''' + _SUA + '''
'''
_FIM = '''
novo = consertar_mapa(municipios)
print(novo[["nome", "taxa", "classe"]])
imprimir(novo, tinta="urucum", nome="«Casos por 10 mil, suavizado|Cases per 10,000, smoothed»", coluna="taxa")'''
_S3 = _B3 + '''def consertar_mapa(camada):
    r = camada.copy()
    bons = r["casos"].notna() & (r["populacao"] > 0)
    r["taxa"] = float("nan")
    r.loc[bons, "taxa"] = [t * 10000 for t in suavizar(list(r["casos"][bons]), list(r["populacao"][bons]))]
    cortes = r["taxa"].quantile([0.25, 0.5, 0.75])
    r["classe"] = [1 + sum(t > c for c in cortes) if b else 0 for t, b in zip(r["taxa"], bons)]
    return r
''' + _FIM

MISSAO = missao(("O mapa que engana", "The map that misleads"), 50, "07",
    ("Desconfiar da cor mais forte: lugar pequeno, grade escolhida a dedo e taxa que precisa de apoio.", "Doubt the strongest colour: small places, a hand-picked grid and rates that need support."), [
    ideia(("Os dois extremos são pequenos", "Both extremes are small"), [
        ("No Mundo 07 você trocou contagem por taxa, e fez bem. Agora olhe o mapa de taxas de uma doença rara: os municípios mais escuros são minúsculos. Os mais claros **também**.", "In World 07 you swapped counts for rates, and rightly so. Now look at a rate map of a rare disease: the darkest municipalities are tiny. The palest ones are tiny **too**."),
        ("Não há mistério no ar do lugar. Em 500 habitantes, um caso a mais leva a taxa de 0 a 20 por 10 mil. Em 500 mil, um caso a mais não mexe em nada. É o problema dos **números pequenos**.", "There is no mystery in the local air. Among 500 people, one more case takes the rate from 0 to 20 per 10,000. Among 500,000, one more case changes nothing. This is the **small numbers** problem.")]),
    ex(("Um caso, dois tamanhos", "One case, two sizes"), [
        ("Antes de pintar, pergunte: se houvesse **um caso a mais ou a menos**, a cor mudaria? Se sim, a cor está mostrando sorte.", "Before painting, ask: with **one case more or fewer**, would the colour change? If so, the colour is showing luck.")],
        '''for pessoas in (500, 5000, 500000):
    print(pessoas, [round(c / pessoas * 10000, 2) for c in (0, 1, 2)])
# 500 [0.0, 20.0, 40.0]
# 5000 [0.0, 2.0, 4.0]
# 500000 [0.0, 0.02, 0.04]''', quem="siri"),
    ideia(("Quem desenha a grade desenha o resultado", "Whoever draws the grid draws the result"), [
        ("Os mesmos casos, somados em quadros de 5 km ou de 10 km, dão mapas diferentes. Mude o ponto de partida da grade e muda de novo. Nenhum dado foi alterado: só a fronteira.", "The same cases, summed in 5 km or 10 km squares, give different maps. Shift the grid's starting point and it changes again. No data was altered: only the boundary."),
        ("Esse efeito tem nome, **problema da unidade de área modificável**, ou MAUP. Não tem cura. Tem remédio: repetir a conta em mais de uma grade e só confiar no que sobrevive.", "This effect has a name, the **modifiable areal unit problem**, or MAUP. There is no cure. There is a remedy: repeat the sum on more than one grid and trust only what survives.")], quem="iara",
        termo=(("MAUP", "MAUP"), ("O resultado de uma soma por áreas depende de como as áreas foram desenhadas: do tamanho e da posição das fronteiras.", "The result of adding up by areas depends on how the areas were drawn: on their size and on where the boundaries fall."))),
    ideia(("Pedir apoio ao conjunto", "Leaning on the whole"), [
        ("A **suavização bayesiana empírica** mistura a taxa do lugar com a taxa geral. O peso da taxa própria cresce com a população: lugar grande fala por si, lugar pequeno é puxado para a média.", "**Empirical Bayes smoothing** blends the place's rate with the overall rate. The weight of its own rate grows with population: a large place speaks for itself, a small one is pulled towards the average."),
        ("`peso = V / (V + m / pessoas)`, em que `m` é a taxa geral e `V` é a variação entre os lugares que o acaso **não** explica: `V = soma(pessoas * (taxa - m)²) / total - m / (total / n)`. Se der negativo, use 0.", "`weight = V / (V + m / people)`, where `m` is the overall rate and `V` is the variation between places that chance does **not** explain: `V = sum(people * (rate - m)²) / total - m / (total / n)`. If it comes out negative, use 0."),
        ("Exemplo: `m` = 0,002 e `V` = 0,000001. Com 500 pessoas, m/500 = 0,000004 e o peso é 1/5. Com 50.000, o peso é 0,96.", "Example: `m` = 0.002 and `V` = 0.000001. With 500 people, m/500 = 0.000004 and the weight is 1/5. With 50,000, the weight is 0.96.")], quem="iara"),
], [
    numero(("Num povoado de **800** habitantes houve 2 casos. Se houvesse **um caso a mais**, de quanto subiria a taxa **por 10 mil habitantes**?", "In a hamlet of **800** people there were 2 cases. With **one more case**, how much would the rate **per 10,000 people** rise?"), 12.5,
           [("Quanto vale um caso sozinho naquele povoado?", "What is a single case worth in that hamlet?"), ("1 ÷ 800 × 10.000.", "1 ÷ 800 × 10,000."), ("Em 5.000 habitantes, um caso vale 1 ÷ 5.000 × 10.000 = 2 por 10 mil.", "Among 5,000 people, one case is worth 1 ÷ 5,000 × 10,000 = 2 per 10,000.")],
           ("Um caso vale 12,5 por 10 mil: a taxa pula de 25 para 37,5. Uma pessoa muda a cor do mapa.", "One case is worth 12.5 per 10,000: the rate jumps from 25 to 37.5. One person changes the map's colour."), erros=[(37.5, "37,5 é a taxa nova. A pergunta é quanto ela subiu.", "37.5 is the new rate. The question is how much it rose."), (25, "25 é a taxa de agora, com 2 casos.", "25 is the current rate, with 2 cases.")]),
    escreva("taxa_por_grade", ("Escreva `taxa_por_grade(lugares, lado)`. Cada lugar é `(x, y, casos, pessoas)`. Devolva, para cada quadro `(coluna, linha)`, a taxa **por mil**. Some casos e pessoas **antes** de dividir, e deixe de fora o quadro sem ninguém.", "Write `rate_by_grid(places, side)`. Each place is `(x, y, cases, people)`. Return, for each square `(column, row)`, the rate **per thousand**. Add up cases and people **before** dividing, and leave out squares with nobody."),
        '''def taxa_por_grade(lugares, lado):
    return {}

lugares = [(1, 1, 9, 100), (2, 3, 1, 900), (6, 1, 5, 1000), (7, 8, 0, 0)]
for lado in (5, 10):
    print(lado, taxa_por_grade(lugares, lado))''', _S1,
        [('_igual(taxa_por_grade([(1, 1, 9, 100), (2, 3, 1, 900), (6, 1, 5, 1000)], 5), {(0, 0): 10, (1, 0): 5})', "No quadro `(0, 0)` são 10 casos em 1.000 pessoas: 10 por mil. A média das duas taxas daria 45,6 e contaria o lugar pequeno como se fosse grande.", "In square `(0, 0)` there are 10 cases among 1,000 people: 10 per thousand. The average of the two rates would give 45.6 and count the small place as if it were large."),
         ('_igual(taxa_por_grade([(1, 1, 2, 100), (7, 8, 0, 0)], 5), {(0, 0): 20})', "Um quadro sem ninguém não tem taxa. Deixe-o de fora em vez de dividir por zero.", "A square with nobody has no rate. Leave it out instead of dividing by zero."),
         ('all(_igual(taxa_por_grade(_l, s), _ref(_l, s)) for s in (3, 10, 25))', "Falhou com 200 lugares sorteados. Confira a coordenada negativa, que pede `//`, e o fator 1.000.", "It failed with 200 random places. Check negative coordinates, which call for `//`, and the factor of 1,000.")],
        [("O que você precisa acumular em cada quadro?", "What do you need to accumulate in each square?"), ("Dois dicionários, um de casos e um de pessoas, com `d.get(quadro, 0) + valor`.", "Two dictionaries, one for cases and one for people, with `d.get(square, 0) + value`."), ("A média da turma de duas salas, 7 (10 alunos) e 9 (30 alunos), é 8,5 e não 8: soma-se tudo antes.", "The average of two classes, 7 (10 pupils) and 9 (30 pupils), is 8.5, not 8: you add everything first.")],
        ("Rode de novo e compare 5 com 10: os mesmos dados, e o ponto quente mudou.", "Run it again and compare 5 with 10: same data, and the hot spot changed."),
        provas='''import random as _r
_z = _r.Random(5)
_l = [(_z.uniform(-40, 40), _z.uniform(-40, 40), _z.randint(0, 9), _z.choice([0, 50, 400, 9000])) for _ in range(200)]
_l = [(x, y, c if p else 0, p) for x, y, c, p in _l]
def _ref(l, s):
    a = {}
    for x, y, c, p in l:
        v = a.setdefault((math.floor(x / s), math.floor(y / s)), [0, 0])
        v[0] += c
        v[1] += p
    return {k: c / p * 1000 for k, (c, p) in a.items() if p}''',
        erradas=[('''def taxa_por_grade(lugares, lado):
    d = {}
    for x, y, c, p in lugares:
        if p:
            d.setdefault((int(x // lado), int(y // lado)), []).append(c / p * 1000)
    return {q: sum(v) / len(v) for q, v in d.items()}''', 1), ([(" if gente[q] > 0", "")], "ZeroDivisionError"), ([("int(x // lado), int(y // lado)", "int(x / lado), int(y / lado)")], 3)], semMapa=True),
    escreva("suavizar", ("Escreva `suavizar(casos, pessoas)`: a lista das taxas suavizadas (por habitante, sem multiplicar), com a fórmula do último cartão. Todo lugar tem pelo menos um habitante.", "Write `smooth(cases, people)`: the list of smoothed rates (per person, no multiplying), using the formula from the last card. Every place has at least one person."),
        '''def suavizar(casos, pessoas):
    return [c / p for c, p in zip(casos, pessoas)]

casos = [0, 3, 60, 150, 4]
pessoas = [400, 500, 20000, 90000, 3000]
for c, p, t in zip(casos, pessoas, suavizar(casos, pessoas)):
    print(p, round(c / p * 10000, 1), "->", round(t * 10000, 1))''', _S2,
        [('_confere(suavizar, [([0, 3, 60, 150, 4], [400, 500, 20000, 90000, 3000]), ([5, 90, 2], [1000, 2000, 5000])], _ref, 1e-6)', "Os números não batem com a fórmula. `m` é o total de casos sobre o total de pessoas, e não a média das taxas.", "The numbers do not match the formula. `m` is total cases over total people, not the average of the rates."),
         ('_confere(suavizar, [([2, 2, 2], [1000, 1000, 1000]), ([1, 10, 21], [100, 1000, 2000])], _ref, 1e-6)', "Quando o acaso explica toda a variação, `V` dá negativo. Use 0, e todos ficam com a taxa geral.", "When chance explains all the variation, `V` comes out negative. Use 0, and every place gets the overall rate."),
         ('_confere(suavizar, [([0, 0], [10, 900])], _ref, 1e-6)', "Sem nenhum caso, `m` e `V` são 0 e a divisão quebra. A resposta é 0 para todos.", "With no cases at all, `m` and `V` are 0 and the division breaks. The answer is 0 for everyone.")],
        [("Que três números valem para o conjunto todo, e quais mudam de lugar para lugar?", "Which three numbers hold for the whole set, and which change from place to place?"), ("Calcule `m`, a lista de taxas e `V` primeiro. Depois um laço com o peso e `peso * taxa + (1 - peso) * m`.", "Work out `m`, the list of rates and `V` first. Then a loop with the weight and `weight * rate + (1 - weight) * m`."), ("Nota de um filme novo: com 2 votos, o site mostra algo perto da média geral. Com 20 mil, mostra a nota do próprio filme.", "Rating a new film: with 2 votes, the site shows something near the overall average. With 20 thousand, it shows the film's own rating.")],
        ("O povoado de 500 desceu de 60 para perto da média. O de 90 mil quase não se mexeu.", "The hamlet of 500 came down from 60 to near the average. The place with 90 thousand barely moved."),
        provas='''def _ref(c, p):
    m, tt = sum(c) / sum(p), sum(p)
    v = max(0, sum(b * (a / b - m) ** 2 for a, b in zip(c, p)) / tt - m / (tt / len(p)))
    r = []
    for a, b in zip(c, p):
        w = v / (v + m / b) if m else 0
        r.append(w * a / b + (1 - w) * m)
    return r''',
        erradas=[([("media = sum(casos) / sum(pessoas)\n    taxas = [c / p for c, p in zip(casos, pessoas)]", "taxas = [c / p for c, p in zip(casos, pessoas)]\n    media = sum(taxas) / len(taxas)")], 1), ([("    variancia = max(variancia, 0)\n", "")], 2), ([(" if media else 0", "")], 3)], semMapa=True),
    escolha(("Um relatório traz um único mapa em grade de 7,5 km, com um ponto quente ao lado de uma fábrica. Qual pedido testa melhor essa conclusão?", "A report shows a single map on a 7.5 km grid, with a hot spot beside a factory. Which request best tests that conclusion?"), [
        op("Refazer com outros lados e outros pontos de partida, e ver se o foco fica", "Redo it with other sizes and starting points, and see whether the spot stays", "Se o foco só existe com 7,5 km, quem o fez foi a grade.", "If the spot only exists at 7.5 km, the grid made it.", True),
        op("Refazer com quadros bem menores, porque mais detalhe mostra a verdade", "Redo it with much smaller squares, because more detail shows the truth", "Quadro menor tem menos gente, e a sorte pesa mais. É outra grade, e não a certa.", "Smaller squares hold fewer people, so luck weighs more. It is another grid, not the right one."),
        op("Perguntar por que 7,5 km e aceitar se a razão técnica for boa", "Ask why 7.5 km and accept it if the technical reason is sound", "Uma boa razão não mostra se o resultado depende da escolha. Só refazer mostra.", "A good reason does not show whether the result depends on the choice. Only redoing it does.")],
        [("O que mudaria se o foco fosse obra da grade?", "What would change if the spot were the grid's doing?"), ("Procure o pedido que varia a escolha que foi feita.", "Look for the request that varies the choice that was made."), ("Para saber se a foto mente, tire outra de outro ângulo.", "To know whether a photo misleads, take another from a different angle.")],
        ("Conclusão boa sobrevive a uma troca de grade.", "A sound conclusion survives a change of grid.")),
    escreva("consertar_mapa", ("Conserte o mapa da serra. Escreva `consertar_mapa(camada)`: uma cópia, com as mesmas linhas, e duas colunas novas. `taxa` é a taxa suavizada **por 10 mil** (`suavizar` já está no código), vazia onde falta caso ou não há população. `classe` é 0 para sem dado e, para os outros, 1 mais a quantidade de quartis (25%, 50%, 75%) **abaixo** da taxa.", "Repair the hills map. Write `repair_map(layer)`: a copy, with the same rows and two new columns. `rate` is the smoothed rate **per 10,000** (`smooth` is already in the code), blank where cases are missing or there is no population. `class` is 0 for no data and, for the rest, 1 plus the number of quartiles (25%, 50%, 75%) **below** the rate."),
        _B3 + '''def consertar_mapa(camada):
    r = camada.copy()
    r["taxa"] = r["casos"] / r["populacao"]
    r["classe"] = 1
    return r
''' + _FIM, _S3,
        [('len(_r1) == len(_m) and list(_r1["nome"]) == list(_m["nome"]) and {"taxa", "classe"} <= set(_r1.columns)', "Mantenha todas as linhas, inclusive a do município sem dado, e crie as colunas `taxa` e `classe`.", "Keep every row, including the municipality with no data, and create the `rate` and `class` columns."),
         ('all((t != t) == (k == 0) for t, k in zip(_r1["taxa"], _q1[1])) and all((t != t) == (k == 0) for t, k in zip(_r2["taxa"], _q2[1]))', "Lugar sem caso informado, ou sem população, fica com `taxa` vazia (`NaN`). Os demais precisam de número.", "A place with no reported cases, or no population, gets a blank `rate` (`NaN`). The others need a number."),
         ('_igual([float(t) for t in _r1["taxa"]], _q1[0], 1e-5) and _igual([float(t) for t in _r2["taxa"]], _q2[0], 1e-5)', "As taxas não batem. Chame `suavizar` só com os lugares que têm dado, e multiplique por 10.000 no fim.", "The rates do not match. Call `smooth` only with places that have data, and multiply by 10,000 at the end."),
         ('[int(k) for k in _r1["classe"]] == _q1[1] and [int(k) for k in _r2["classe"]] == _q2[1]', "As classes não batem. Os quartis saem só das taxas válidas, e sem dado é classe 0.", "The classes do not match. The quartiles come only from the valid rates, and no data is class 0.")],
        [("Quem entra na conta e quem só aparece no mapa?", "Who goes into the sum and who only appears on the map?"), ("Um filtro `bons`, `r.loc[bons, \"taxa\"] = ...`, e `quantile([0.25, 0.5, 0.75])`, que ignora os vazios.", "A filter `good_ones`, `r.loc[good_ones, \"rate\"] = ...`, and `quantile([0.25, 0.5, 0.75])`, which ignores blanks."), ("Ao dividir a turma em quatro grupos de altura, meça só quem veio. Quem faltou não é baixo.", "To split a class into four height groups, measure only those present. Whoever is absent is not short.")],
        ("Três Umbus continua no topo mesmo depois de puxado para a média. A cor dele não vem só do tamanho: vale ir lá investigar.", "Três Umbus is still at the top even after being pulled towards the average. Its colour does not come from size alone: it is worth going there to look."),
        provas='''import geopandas as _g
from shapely.geometry import box as _x
_m = _g.read_file("municipios.geojson")
_m2 = _g.GeoDataFrame({"nome": list("abcdefgh"), "casos": [0, 3, None, 60, 150, 4, 0, 9], "populacao": [400, 500, 900, 20000, 90000, 3000, 0, 700]}, geometry=[_x(i, 0, i + 1, 1) for i in range(8)], crs=4326)
def _ref(d):
    c, p = [float(v) for v in d["casos"]], [float(v) for v in d["populacao"]]
    ok = [a == a and b > 0 for a, b in zip(c, p)]
    a, b = [v for v, o in zip(c, ok) if o], [v for v, o in zip(p, ok) if o]
    m, tt = sum(a) / sum(b), sum(b)
    v = max(0, sum(y * (x / y - m) ** 2 for x, y in zip(a, b)) / tt - m / (tt / len(b)))
    t = [10000 * (m + v / (v + m / y) * (x / y - m)) if o else float("nan") for x, y, o in zip(c, p, ok)]
    s = sorted(x for x in t if x == x)
    q = [s[int(h)] + (h - int(h)) * (s[min(int(h) + 1, len(s) - 1)] - s[int(h)]) for h in ((len(s) - 1) * f for f in (.25, .5, .75))]
    return t, [1 + sum(x > k + 1e-9 for k in q) if o else 0 for x, o in zip(t, ok)]
_q1, _q2 = _ref(_m), _ref(_m2)
_r1, _r2 = consertar_mapa(_m.copy()), consertar_mapa(_m2.copy())''',
        erradas=[([("    r = camada.copy()", '    r = camada[camada["casos"].notna()].copy()')], 1), ([('r["casos"].notna() & (r["populacao"] > 0)', 'r["populacao"] > 0')], 2), ([("suavizar(list(r[\"casos\"][bons]), list(r[\"populacao\"][bons]))", "r[\"casos\"][bons] / r[\"populacao\"][bons]")], 3), ([(" if b else 0 for", " for")], 4)],
        pacotes=GP, arquivos=MUN),
], ("Lugar pequeno muda de cor por **um caso**. A suavização puxa quem tem pouca gente para a média. Mude a grade e veja o que **sobrevive**. Quadro sem dado não entra nos cortes.", "A small place changes colour with **one case**. Smoothing pulls places with few people towards the average. Change the grid and see what **survives**. Squares with no data stay out of the breaks."), quem="siri")
