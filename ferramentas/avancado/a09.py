"""a09 · Adivinhar entre os pluviômetros: IDW, validação que não se engana e o limite do que se pode dizer."""
from .pecas import NP, P, escolha, escreva, ex, ideia, missao, numero, op

_IDW = '''def idw(estacoes, x, y, potencia):
    soma, pesos = 0, 0
    for ex, ey, chuva in estacoes:
        d = ((ex - x) ** 2 + (ey - y) ** 2) ** 0.5
        if d == 0:
            return chuva
        w = 1 / d ** potencia
        soma += w * chuva
        pesos += w
    return soma / pesos
'''
_S1 = _IDW + '''
estacoes = [(0, 0, 10), (3, 0, 40)]
print(idw(estacoes, 1, 0, 2))
print(idw(estacoes, 3, 0, 2))'''
_S2 = _IDW + '''
def erro_deixando_um(estacoes, potencia):
    quadrados = []
    for i, (x, y, chuva) in enumerate(estacoes):
        outras = estacoes[:i] + estacoes[i + 1:]
        quadrados.append((idw(outras, x, y, potencia) - chuva) ** 2)
    return (sum(quadrados) / len(quadrados)) ** 0.5

estacoes = [(0, 0, 10), (4, 0, 18), (8, 0, 30), (4, 5, 22)]
for potencia in (1, 2, 4):
    print(potencia, round(erro_deixando_um(estacoes, potencia), 2))'''
_BL = '''def erro_por_bloco(estacoes, potencia, lado):
    quadrados = []
    bloco = lambda e: (e[0] // lado, e[1] // lado)
    for e in estacoes:
        treino = [o for o in estacoes if bloco(o) != bloco(e)]
        if treino:
            quadrados.append((idw(treino, e[0], e[1], potencia) - e[2]) ** 2)
    return (sum(quadrados) / len(quadrados)) ** 0.5
'''
_S3 = _IDW + '''
''' + _BL + '''
estacoes = [(1, 1, 10), (2, 1, 11), (1, 2, 10), (31, 2, 40), (32, 1, 42), (15, 33, 25), (16, 34, 26)]
print(round(erro_por_bloco(estacoes, 2, 20), 2))'''
_B4 = '''import numpy as np

''' + _IDW + '''
''' + _BL + '''
estacoes = [(12, 15, 38), (18, 22, 41), (25, 12, 35), (55, 60, 92), (62, 52, 85), (48, 66, 97), (70, 18, 55), (82, 25, 60), (15, 72, 66), (22, 80, 71)]
'''
_FIM = '''
potencia, chuva = superficie(estacoes, 100, 5, 30)
print(potencia, np.isnan(chuva).sum())
imprimir(chuva, tinta="mar", nome="«Chuva estimada (mm)|Estimated rain (mm)»")'''
_S4 = _B4 + '''
def superficie(estacoes, tamanho, passo, alcance):
    melhor = min((1, 2, 3), key=lambda p: erro_por_bloco(estacoes, p, tamanho / 2))
    n = tamanho // passo
    r = np.full((n, n), np.nan)
    for linha in range(n):
        for coluna in range(n):
            x = (coluna + 0.5) * passo
            y = tamanho - (linha + 0.5) * passo
            if min((e[0] - x) ** 2 + (e[1] - y) ** 2 for e in estacoes) <= alcance ** 2:
                r[linha, coluna] = idw(estacoes, x, y, melhor)
    return melhor, r
''' + _FIM

MISSAO = missao(("Adivinhar entre os pluviômetros", "Guessing between rain gauges"), 60, "09",
    ("Estimar a chuva onde ninguém mediu, medir o próprio erro sem trapaça e calar onde não dá para saber.", "Estimate rain where nobody measured it, measure your own error without cheating and stay silent where you cannot know."), [
    ideia(("Dez baldes, um vale inteiro", "Ten buckets, a whole valley"), [
        ("O vale tem dez pluviômetros. A Defesa Civil quer a chuva em **todo** o vale, inclusive na encosta em que ninguém pôs um. Estimar entre pontos medidos se chama **interpolar**.", "The valley has ten rain gauges. Civil Defence wants the rainfall across the **whole** valley, including the hillside where nobody put one. Estimating between measured points is called **interpolating**."),
        ("O mapa colorido sai sempre, com dado bom ou ruim. O difícil é saber **quanto** ele erra e onde deveria ficar em branco.", "The coloured map always comes out, with good data or bad. The hard part is knowing **how far off** it is and where it should stay blank.")]),
    ex(("Perto pesa mais", "Near weighs more"), [
        ("O método do **inverso da distância** (IDW) faz uma média em que cada estação pesa `1 / d²`. A que está a 1 km pesa 4 vezes mais que a que está a 2 km.", "The **inverse distance** method (IDW) takes an average in which each station weighs `1 / d²`. The one 1 km away weighs 4 times as much as the one 2 km away."),
        ("O expoente é uma escolha. Com 1, as distantes ainda opinam bastante. Com 4, quase só a mais próxima decide.", "The exponent is a choice. With 1, the distant ones still have a good say. With 4, almost only the nearest decides.")],
        '''# 20 mm a 1 km, 50 mm a 2 km || 20 mm at 1 km, 50 mm at 2 km
pesos = [1 / 1 ** 2, 1 / 2 ** 2]
soma = 20 * pesos[0] + 50 * pesos[1]
print(soma / sum(pesos))   # 26.0''', quem="iara",
        termo=(("IDW", "IDW"), ("Interpolação pelo inverso da distância: média das estações, em que cada uma pesa menos quanto mais longe está.", "Inverse distance weighting: an average of the stations in which each weighs less the further away it is."))),
    ideia(("Prova sem cola", "An exam with no cheat sheet"), [
        ("Se você perguntar ao IDW quanto choveu **na** estação, ele acerta sempre: a resposta estava na entrada. Para medir o erro, esconda uma estação, estime com as outras e compare. Repita com todas.", "If you ask IDW how much it rained **at** a station, it is always right: the answer was in the input. To measure the error, hide one station, estimate with the others and compare. Repeat with all of them."),
        ("O resumo é a raiz da média dos erros ao quadrado, a RMSE. Ela sai em milímetros, na unidade da chuva.", "The summary is the root of the mean of the squared errors, the RMSE. It comes out in millimetres, the unit of the rain.")], quem="siri"),
    ideia(("A cola que mora ao lado", "The cheat sheet next door"), [
        ("Três baldes no mesmo quintal medem quase igual. Esconder um deles não testa nada: os outros dois entregam a resposta. O erro sai baixo, e no outro lado do vale o mapa falha.", "Three buckets in the same yard measure almost the same. Hiding one tests nothing: the other two give the answer away. The error comes out low, and across the valley the map fails."),
        ("Quando os pontos vêm em grupos, esconda o **grupo inteiro**: corte o mapa em blocos e tire um bloco por vez. O erro costuma subir, e fica honesto. O nome disso é **validação cruzada por blocos** (Roberts e colegas, 2017), e vale também para modelos de aprendizado de máquina com dado espacial.", "When points come in clusters, hide the **whole cluster**: cut the map into blocks and remove one block at a time. The error usually goes up, and becomes honest. This is called **block cross-validation** (Roberts and colleagues, 2017), and it also holds for machine learning models with spatial data.")], quem="iara"),
], [
    numero(("Uma estação a **1 km** mediu **10 mm**. Outra, a **2 km**, mediu **40 mm**. Quanto o IDW com expoente 2 estima no meu quintal?", "One station **1 km** away measured **10 mm**. Another, **2 km** away, measured **40 mm**. How much does IDW with exponent 2 estimate for my yard?"), 16,
           [("Qual é o peso de cada estação?", "What is each station's weight?"), ("Pesos 1 e 1/4. Some peso × chuva e divida pela soma dos pesos.", "Weights 1 and 1/4. Add weight × rain and divide by the sum of the weights."), ("No cartão: (20 × 1 + 50 × 0,25) ÷ 1,25 = 26.", "On the card: (20 × 1 + 50 × 0.25) ÷ 1.25 = 26.")],
           ("(10 + 10) ÷ 1,25 = 16 mm. A estação de perto puxa para o lado dela.", "(10 + 10) ÷ 1.25 = 16 mm. The near station pulls the answer its way."), tol=.01, unidade=("mm", "mm"), erros=[(25, "25 é a média simples. A mais próxima pesa 4 vezes mais.", "25 is the plain average. The nearest weighs 4 times as much."), (20, "20 usa peso 1/d, ou esqueceu de dividir pela soma dos pesos, 1,25.", "20 uses a weight of 1/d, or forgets to divide by the sum of the weights, 1.25.")]),
    escreva("idw", ("Escreva `idw(estacoes, x, y, potencia)`. Cada estação é `(x, y, chuva)`. Bem em cima de uma estação, devolva o valor medido nela.", "Write `idw(stations, x, y, power)`. Each station is `(x, y, rain)`. Right on top of a station, return the value measured there."),
        '''def idw(estacoes, x, y, potencia):
    return 0

estacoes = [(0, 0, 10), (3, 0, 40)]
print(idw(estacoes, 1, 0, 2))
print(idw(estacoes, 3, 0, 2))''', _S1,
        [('_confere(idw, [([(0, 0, 10), (3, 0, 40)], 1, 0, 2), ([(0, 0, 5), (0, 8, 25), (6, 0, 12)], 3, 4, 2)], _ref)', "No exemplo, o esperado é 16. Peso `1 / d ** potencia`, e no fim divida pela soma dos pesos.", "In the example, the expected value is 16. Weight `1 / d ** power`, and divide by the sum of the weights at the end."),
         ('_confere(idw, [(_e, 5, 5, 1), (_e, 40, 2, 3), (_e, -3, 9, 0.5)], _ref)', "Falhou com outro expoente. Use o parâmetro `potencia`.", "It failed with another exponent. Use the `power` parameter."),
         ('_confere(idw, [([(0, 0, 10), (3, 0, 40)], 3, 0, 2), ([(2, 2, 0), (3, 0, 40)], 2, 2, 1)], _ref)', "Em cima da estação a distância é zero, e não dá para dividir. Devolva o valor dela, mesmo que seja 0 mm.", "On top of the station the distance is zero, and you cannot divide. Return its value, even if it is 0 mm.")],
        [("Que duas somas a conta precisa guardar?", "Which two sums does the calculation need to keep?"), ("Um laço que acumula `w * chuva` e `w`. Trate `d == 0` antes de dividir.", "A loop that accumulates `w * rain` and `w`. Handle `d == 0` before dividing."), ("Média de notas com pesos 3 e 1, para 8 e 4: (24 + 4) ÷ 4 = 7.", "Average of marks with weights 3 and 1, for 8 and 4: (24 + 4) ÷ 4 = 7.")],
        ("Um interpolador inteiro em dez linhas.", "A whole interpolator in ten lines."),
        provas='''import random as _r
_z = _r.Random(1)
_e = [(_z.uniform(0, 40), _z.uniform(0, 40), _z.uniform(0, 90)) for _ in range(9)]
def _ref(es, x, y, p):
    d = [math.dist((a, b), (x, y)) for a, b, _ in es]
    if 0 in d:
        return es[d.index(0)][2]
    return sum(c / k ** p for k, (_, _, c) in zip(d, es)) / sum(k ** -p for k in d)''',
        erradas=[([("** potencia", "** 2")], 2), ([("            return chuva\n", "            continue\n")], 3), ([("return soma / pesos", "return soma")], 1)], semMapa=True),
    escreva("erro_deixando_um", ("Escreva `erro_deixando_um(estacoes, potencia)`: esconda uma estação por vez, estime com as outras e devolva a raiz da média dos erros ao quadrado, em mm.", "Write `leave_one_error(stations, power)`: hide one station at a time, estimate with the others and return the root of the mean of the squared errors, in mm."),
        _IDW + '''
def erro_deixando_um(estacoes, potencia):
    quadrados = [(idw(estacoes, x, y, potencia) - chuva) ** 2 for x, y, chuva in estacoes]
    return (sum(quadrados) / len(quadrados)) ** 0.5

estacoes = [(0, 0, 10), (4, 0, 18), (8, 0, 30), (4, 5, 22)]
for potencia in (1, 2, 4):
    print(potencia, round(erro_deixando_um(estacoes, potencia), 2))''', _S2,
        [('erro_deixando_um([(0, 0, 10), (4, 0, 18), (8, 0, 30)], 2) > 1', "Erro zero é sinal de cola: a estação testada ainda está na lista. Tire-a antes de estimar.", "Zero error means cheating: the tested station is still in the list. Remove it before estimating."),
         ('_confere(erro_deixando_um, [([(0, 0, 10), (4, 0, 18), (8, 0, 30), (4, 5, 22)], 2), (_e, 1), (_e, 3)], _ref, 1e-6)', "O valor não bate. Eleve cada erro ao quadrado, tire a média e **depois** a raiz.", "The value does not match. Square each error, take the mean and **then** the root."),
         ('_confere(erro_deixando_um, [([(0, 0, 10), (0, 0, 10), (5, 5, 30)], 2)], _ref, 1e-6)', "Duas estações com os mesmos números são duas estações. Tire só uma, pela posição na lista.", "Two stations with the same numbers are two stations. Remove only one, by its position in the list.")],
        [("Por que o código de agora dá sempre zero?", "Why does the current code always give zero?"), ("`estacoes[:i] + estacoes[i + 1:]` é a lista sem a de posição `i`.", "`stations[:i] + stations[i + 1:]` is the list without position `i`."), ("Para testar se um amigo sabe a receita, esconda o caderno. Com ele aberto, todo mundo acerta.", "To test whether a friend knows the recipe, hide the notebook. With it open, everyone gets it right.")],
        ("Agora o número mede o método, e não a memória dele.", "Now the number measures the method, not its memory."),
        provas='''import random as _r
_z = _r.Random(2)
_e = [(_z.uniform(0, 40), _z.uniform(0, 40), _z.uniform(0, 90)) for _ in range(11)]
def _i(es, x, y, p):
    d = [math.dist((a, b), (x, y)) for a, b, _ in es]
    if 0 in d:
        return es[d.index(0)][2]
    return sum(c / k ** p for k, (_, _, c) in zip(d, es)) / sum(k ** -p for k in d)
def _ref(es, p):
    return math.sqrt(sum((_i(es[:i] + es[i + 1:], e[0], e[1], p) - e[2]) ** 2 for i, e in enumerate(es)) / len(es))''',
        erradas=[([("outras = estacoes[:i] + estacoes[i + 1:]", "outras = [e for e in estacoes if e != (x, y, chuva)]")], 3), ([("(idw(outras, x, y, potencia) - chuva) ** 2", "abs(idw(outras, x, y, potencia) - chuva)"), (" ** 0.5\n\nestacoes", "\n\nestacoes")], 2)], semMapa=True),
    escreva("erro_por_bloco", ("Escreva `erro_por_bloco(estacoes, potencia, lado)`: a mesma medida, mas ao testar uma estação esconda **todas as do bloco dela**. Bloco é o quadrado `(x // lado, y // lado)`. Se não sobrar nenhuma para treinar, pule.", "Write `block_error(stations, power, side)`: the same measure, but when testing a station hide **all those in its block**. A block is the square `(x // side, y // side)`. If none are left to train with, skip it."),
        _IDW + '''
def erro_por_bloco(estacoes, potencia, lado):
    return 0

estacoes = [(1, 1, 10), (2, 1, 11), (1, 2, 10), (31, 2, 40), (32, 1, 42), (15, 33, 25), (16, 34, 26)]
print(round(erro_por_bloco(estacoes, 2, 20), 2))''', _S3,
        [('_confere(erro_por_bloco, [(_t, 2, 20)], _ref, 1e-6)', "No exemplo o esperado é 21,01. Deixar só uma de fora daria 1,27: os vizinhos do mesmo quintal entregam a resposta.", "In the example the expected value is 21.01. Leaving out just one would give 1.27: the neighbours in the same yard give the answer away."),
         ('_confere(erro_por_bloco, [(_e, 1, 15), (_e, 3, 9)], _ref, 1e-6)', "Falhou com outro lado ou outro expoente. O bloco usa as duas coordenadas.", "It failed with another side or exponent. The block uses both coordinates."),
         ('_confere(erro_por_bloco, [([(1, 1, 5), (2, 2, 9), (30, 1, 7), (31, 1, 7)], 2, 20), ([(1, 1, 5), (30, 1, 7)], 2, 20)], _ref, 1e-6)', "Falhou num caso com só dois blocos. A média é sobre as estações testadas.", "It failed on a case with only two blocks. The mean is over the stations tested.")],
        [("O que muda na lista de treino em relação ao exercício anterior?", "What changes in the training list compared with the previous exercise?"), ("Uma função pequena que dá o bloco, e uma lista com as estações de bloco **diferente**.", "A small function that gives the block, and a list with the stations of a **different** block."), ("Para saber se a turma aprendeu, não basta trocar a ordem da prova: precisa de outra prova.", "To know whether the class has learned, changing the order of the test is not enough: you need another test.")],
        ("O erro saltou de 1,3 para 21 mm. O método é o mesmo. A prova é que ficou séria.", "The error jumped from 1.3 to 21 mm. The method is the same. The exam got serious."),
        provas='''import random as _r
_z = _r.Random(3)
_t = [(1, 1, 10), (2, 1, 11), (1, 2, 10), (31, 2, 40), (32, 1, 42), (15, 33, 25), (16, 34, 26)]
_e = [(_z.uniform(0, 40), _z.uniform(0, 40), _z.uniform(0, 90)) for _ in range(14)]
def _i(es, x, y, p):
    d = [math.dist((a, b), (x, y)) for a, b, _ in es]
    if 0 in d:
        return es[d.index(0)][2]
    return sum(c / k ** p for k, (_, _, c) in zip(d, es)) / sum(k ** -p for k in d)
def _ref(es, p, l):
    k = lambda e: (math.floor(e[0] / l), math.floor(e[1] / l))
    q = [(_i([o for o in es if k(o) != k(e)], e[0], e[1], p) - e[2]) ** 2 for e in es]
    return math.sqrt(sum(q) / len(q))''',
        erradas=[([("bloco(o) != bloco(e)", "o != e")], 1), ([("(e[0] // lado, e[1] // lado)", "e[0] // lado")], 1)], semMapa=True),
    escolha(("Deixando uma de fora, o erro foi 3 mm. Por bloco, 19 mm. As estações estão em três grupos, e o mapa vai cobrir o vale inteiro. Que erro vai na legenda?", "Leaving one out, the error was 3 mm. By block, 19 mm. The stations are in three clusters, and the map will cover the whole valley. Which error goes in the caption?"), [
        op("19 mm, porque o mapa será usado longe dos grupos, como na prova por bloco", "19 mm, because the map will be used far from the clusters, as in the block test", "A prova tem de imitar o uso. Entre os grupos não há balde ao lado.", "The exam has to mimic the use. Between clusters there is no bucket next door.", True),
        op("3 mm, porque usa quase todas as estações e por isso é a estimativa mais precisa", "3 mm, because it uses nearly every station and so is the most precise estimate", "Usa quase todas, inclusive as que entregam a resposta. Vale só dentro do grupo.", "It uses nearly all, including those that give the answer away. It holds only inside a cluster."),
        op("11 mm, a média dos dois, já que a verdade deve ficar em algum lugar entre eles", "11 mm, the average of the two, since the truth must lie somewhere between them", "Os dois respondem perguntas diferentes. A média não responde nenhuma.", "The two answer different questions. The average answers neither.")],
        [("Onde o mapa vai ser lido: ao lado das estações ou longe delas?", "Where will the map be read: beside the stations or far from them?"), ("Escolha a prova que se parece com esse uso.", "Choose the exam that resembles that use."), ("Quem treinou só na piscina não anuncia o tempo dela para uma travessia no mar.", "Someone who has only trained in a pool does not quote pool times for a sea crossing.")],
        ("O erro que se publica é o da situação em que o mapa será usado.", "The error you publish is the one for the situation in which the map will be used.")),
    escreva("superficie", ("Faça o mapa. Escreva `superficie(estacoes, tamanho, passo, alcance)` e devolva `(potencia, grade)`. A potência é 1, 2 ou 3, a de menor `erro_por_bloco` com blocos de lado `tamanho / 2`. A grade é um array do NumPy com o valor no **centro** de cada quadro de lado `passo`. O mapa vai de 0 a `tamanho`, e a **linha 0 fica no norte** (y maior). Quadro sem estação a até `alcance` fica com `nan`.", "Make the map. Write `surface(stations, size, step, reach)` and return `(power, grid)`. The power is 1, 2 or 3, whichever has the lowest `block_error` with blocks of side `size / 2`. The grid is a NumPy array with the value at the **centre** of each square of side `step`. The map runs from 0 to `size`, and **row 0 is in the north** (largest y). A square with no station within `reach` gets `nan`."),
        _B4 + '''
def superficie(estacoes, tamanho, passo, alcance):
    n = tamanho // passo
    return 2, np.zeros((n, n))
''' + _FIM, _S4,
        [('getattr(_a[1], "shape", None) == (20, 20) and [int(superficie(*c)[0]) for c in _cs] == [_p(*c[:2]) for c in _cs]', "A potência não é a de menor erro por bloco, ou a grade não tem `tamanho / passo` linhas e colunas.", "The power is not the one with the lowest block error, or the grid does not have `size / step` rows and columns."),
         ('all((_n.isnan(superficie(*c)[1]) == _n.isnan(_ref(*c))).all() for c in _cs)', "Os quadros em branco não estão no lugar. Meça a partir do centro, `(coluna + 0.5) * passo`, e lembre que a linha 0 é o norte.", "The blank squares are not in the right place. Measure from the centre, `(column + 0.5) * step`, and remember that row 0 is the north."),
         ('all(_n.allclose(superficie(*c)[1], _ref(*c), equal_nan=True) for c in _cs)', "O contorno está certo, mas os valores não. Estime no centro do quadro, com a potência escolhida.", "The outline is right, but the values are not. Estimate at the centre of the square, with the chosen power.")],
        [("Que lugar do vale é a linha 0, coluna 0 da grade?", "Which place in the valley is row 0, column 0 of the grid?"), ("`x = (coluna + 0.5) * passo` e `y = tamanho - (linha + 0.5) * passo`. Comece com `np.full((n, n), np.nan)` e preencha só o que está ao alcance.", "`x = (column + 0.5) * step` and `y = size - (row + 0.5) * step`. Start with `np.full((n, n), np.nan)` and fill only what is within reach."), ("`min((1, 2, 3), key=f)` devolve o número em que `f` dá o menor valor. Com `f = lambda p: abs(p - 2.2)`, devolve 2.", "`min((1, 2, 3), key=f)` returns the number where `f` gives the lowest value. With `f = lambda p: abs(p - 2.2)`, it returns 2.")],
        ("O branco do mapa também é resultado: ali você não sabe, e disse isso.", "The blank on the map is a result too: there you do not know, and you said so."),
        provas='''import random as _r, numpy as _n
_es = [(12, 15, 38), (18, 22, 41), (25, 12, 35), (55, 60, 92), (62, 52, 85), (48, 66, 97), (70, 18, 55), (82, 25, 60), (15, 72, 66), (22, 80, 71)]
_z = _r.Random(9)
_cs = [(_es, 100, 5, 30)] + [([(_z.uniform(0, 60), _z.uniform(0, 60), _z.uniform(0, 9) ** k) for _ in range(12)], 60, 6, 11) for k in (1, 2, 3)]
def _i(es, x, y, p):
    d = [math.dist((a, b), (x, y)) for a, b, _ in es]
    if 0 in d:
        return es[d.index(0)][2]
    return sum(c / k ** p for k, (_, _, c) in zip(d, es)) / sum(k ** -p for k in d)
def _p(es, t):
    k = lambda e: (math.floor(e[0] * 2 / t), math.floor(e[1] * 2 / t))
    return min((1, 2, 3), key=lambda p: sum((_i([o for o in es if k(o) != k(e)], e[0], e[1], p) - e[2]) ** 2 for e in es))
def _ref(es, t, s, a):
    p, m = _p(es, t), t // s
    c = [[((j + .5) * s, t - (i + .5) * s) for j in range(m)] for i in range(m)]
    return _n.array([[_i(es, *q, p) if min(math.dist(q, e[:2]) for e in es) <= a else float("nan") for q in l] for l in c])
_a = superficie(*_cs[0])''',
        erradas=[([("tamanho - (linha + 0.5) * passo", "(linha + 0.5) * passo")], 2), ([("idw(estacoes, x, y, melhor)", "idw(estacoes, x, y, 2)")], 3), ([("min((1, 2, 3), key=lambda p: erro_por_bloco(estacoes, p, tamanho / 2))", "2")], 1)], pacotes=NP),
], ("IDW é média com peso `1 / d^p`. Meça o erro **escondendo** estações. Se elas vêm em grupos, esconda o bloco inteiro. Longe de toda estação, deixe **em branco**.", "IDW is an average with weights `1 / d^p`. Measure the error by **hiding** stations. If they come in clusters, hide the whole block. Far from every station, leave it **blank**."), quem="siri")
