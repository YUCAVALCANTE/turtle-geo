"""a08 · Mancha ou acaso: vizinhança, índice de Moran e o embaralho que dá o tamanho da sorte."""
from .pecas import GP, P, escolha, escreva, ex, ideia, missao, numero, op

_S1 = '''import geopandas as gpd
from shapely.geometry import box

def vizinhos(camada):
    formas = list(camada.geometry)
    return {i: [j for j in range(len(formas)) if j != i and formas[i].intersects(formas[j])] for i in range(len(formas))}

bairros = gpd.GeoDataFrame(geometry=[box(0, 0, 1, 1), box(1, 0, 2, 1), box(1, 1, 2, 2), box(5, 5, 6, 6)], crs=31985)
print(vizinhos(bairros))'''
_M = '''def moran(valores, viz):
    n = len(valores)
    media = sum(valores) / n
    z = [v - media for v in valores]
    pesos = sum(len(viz[i]) for i in viz)
    juntos = sum(z[i] * z[j] for i in viz for j in viz[i])
    return n / pesos * juntos / sum(v * v for v in z)
'''
_S2 = _M + '''
fila = {0: [1], 1: [0, 2], 2: [1, 3], 3: [2]}
print(moran([2, 2, 8, 8], fila))
print(moran([2, 8, 2, 8], fila))'''
_S3 = '''import random

''' + _M + '''
def valor_p(valores, viz, vezes, semente):
    sorte = random.Random(semente)
    medido = moran(valores, viz)
    maiores = 0
    copia = list(valores)
    for _ in range(vezes):
        sorte.shuffle(copia)
        if moran(copia, viz) >= medido - 1e-12:
            maiores += 1
    return (maiores + 1) / (vezes + 1)

fila = {i: [j for j in (i - 1, i + 1) if 0 <= j < 20] for i in range(20)}
print(valor_p(list(range(20)), fila, 199, 1))
print(valor_p([5, 8, 8, 4, 2, 1, 7, 2, 8, 9, 3, 4, 5, 8, 7, 6, 5, 2, 6, 3], fila, 199, 1))'''
_B4 = '''import random
import geopandas as gpd
from shapely.geometry import box

''' + _M + '''
def valor_p(valores, viz, vezes, semente):
    sorte = random.Random(semente)
    medido, copia = moran(valores, viz), list(valores)
    maiores = 0
    for _ in range(vezes):
        sorte.shuffle(copia)
        maiores += moran(copia, viz) >= medido - 1e-12
    return (maiores + 1) / (vezes + 1)

lado = 1000
bairros = gpd.GeoDataFrame({"taxa": [c + 2 * l + c * l % 3 for l in range(5) for c in range(6)]},
                           geometry=[box(c * lado, l * lado, (c + 1) * lado, (l + 1) * lado) for l in range(5) for c in range(6)], crs=31985)
bairros.loc[7, "taxa"] = None
'''
_FIM = '''
print(veredito(bairros, "taxa"))
imprimir(bairros.set_geometry(bairros.translate(250000, 9350000)), tinta="urucum", coluna="taxa", nome="«Taxa por bairro|Rate by district»")'''
_S4 = _B4 + '''
def veredito(camada, coluna):
    c = camada[camada[coluna].notna()].reset_index(drop=True)
    valores, formas = c[coluna].tolist(), list(c.geometry)
    viz = {i: [j for j in range(len(formas)) if j != i and formas[i].intersects(formas[j])] for i in range(len(formas))}
    if len(valores) < 10 or len(set(valores)) == 1 or not any(viz.values()):
        return "«sem resposta|no answer»"
    return "«mancha|patch»" if valor_p(valores, viz, 199, 1) <= 0.05 else "«acaso|chance»"
''' + _FIM

MISSAO = missao(("Mancha ou acaso?", "Patch or chance?"), 55, "07",
    ("Medir se valores parecidos moram perto e comparar o resultado com a pura sorte.", "Measure whether similar values live close together and compare the result with pure luck."), [
    ideia(("O olho acha figura em tudo", "The eye finds shapes in everything"), [
        ("Jogue feijões num tabuleiro e vai aparecer um \"grupo\". O olho foi feito para achar padrão, até onde não há nenhum. Por isso \"dá para ver uma mancha no mapa\" não é prova.", "Throw beans on a board and a \"group\" will appear. The eye was made to find patterns, even where there are none. So \"you can see a patch on the map\" is not proof."),
        ("A pergunta certa tem duas partes: os vizinhos se parecem **quanto**? E se eu embaralhar os valores entre os bairros, com que frequência aparece uma semelhança dessas?", "The right question has two parts: **how much** do neighbours resemble each other? And if I shuffle the values between districts, how often does a resemblance like that turn up?")]),
    ideia(("Primeiro, quem é vizinho", "First, who is a neighbour"), [
        ("Há mais de uma resposta: quem divide um lado, quem divide um lado **ou um canto**, quem está a menos de tantos quilômetros. A escolha muda o resultado, então vai escrita no relatório.", "There is more than one answer: whoever shares a side, whoever shares a side **or a corner**, whoever is within so many kilometres. The choice changes the result, so it goes in the report."),
        ("Aqui vale lado ou canto, e toda ligação pesa 1. Ninguém é vizinho de si mesmo. Uma ilha pode não ter nenhum. O PySAL costuma dividir o peso pelo número de vizinhos de cada um, então o índice dele sai um pouco diferente do seu.", "Here a side or a corner counts, and every link weighs 1. Nobody is their own neighbour. An island may have none. By default PySAL divides each weight by the number of neighbours, so its index comes out slightly different from yours.")], quem="siri"),
    ex(("O índice de Moran", "Moran's index"), [
        ("Tire a média de todos os valores. Dois vizinhos acima da média, ou dois abaixo, dão produto **positivo**. Um acima e outro abaixo dão negativo. Some os produtos de todos os pares e divida pela variação geral.", "Take the average off every value. Two neighbours above the average, or two below, give a **positive** product. One above and one below gives a negative. Add the products of all pairs and divide by the overall variation."),
        ("`I = (n / total de ligações) × soma dos produtos / soma dos quadrados`. Cada par conta nos dois sentidos. Perto de 1: parecidos juntos. Perto de 0: sem padrão. Bem negativo: tabuleiro de xadrez. O acaso puro dá, em média, −1/(n − 1), um pouco abaixo de zero.", "`I = (n / total links) × sum of products / sum of squares`. Each pair counts both ways. Near 1: similar together. Near 0: no pattern. Clearly negative: a chessboard. Pure chance gives, on average, −1/(n − 1), a little below zero.")],
        '''# 2 2 8 8 || 2 2 8 8
z = [-3, -3, 3, 3]
juntos = 2 * (9 - 9 + 9)
print(4 / 6 * juntos / 36)   # 0.3333333333333333''', quem="iara",
        termo=(("Autocorrelação espacial", "Spatial autocorrelation"), ("O quanto lugares próximos têm valores parecidos. O índice de Moran é a medida mais usada.", "How far nearby places have similar values. Moran's index, written Moran's I, is the most widely used measure."))),
    ideia(("Embaralhar para medir a sorte", "Shuffle to measure luck"), [
        ("0,33 é muito? Pergunte aos dados. Misture os mesmos valores entre os bairros 199 vezes e calcule o índice em cada mistura. Se quase nenhuma mistura chega ao valor medido, sorte não explica.", "Is 0.33 a lot? Ask the data. Shuffle the same values between districts 199 times and work out the index for each shuffle. If hardly any shuffle reaches the measured value, luck does not explain it."),
        ("`p = (misturas iguais ou maiores + 1) / (misturas + 1)`. O mais 1 conta o próprio mapa: com 199 misturas, o menor valor possível é 0,005. Zero nunca.", "`p = (shuffles equal or larger + 1) / (shuffles + 1)`. The plus 1 counts the map itself: with 199 shuffles, the lowest possible value is 0.005. Never zero.")], quem="iara"),
], [
    numero(("Quatro bairros em fila, cada um vizinho do seguinte, com os valores **2, 8, 2, 8**. Qual é o índice de Moran?", "Four districts in a row, each a neighbour of the next, with the values **2, 8, 2, 8**. What is Moran's index?"), -1,
           [("Qual é a média, e quanto cada bairro fica acima ou abaixo dela?", "What is the average, and how far is each district above or below it?"), ("Os desvios são −3, 3, −3, 3. Os três pares dão produto −9, e cada um conta duas vezes.", "The deviations are −3, 3, −3, 3. The three pairs give a product of −9, and each counts twice."), ("No cartão, com 2, 2, 8, 8: produtos 9, −9 e 9, dobrados dão 18. Ligações: 6. Quadrados: 36. 4/6 × 18/36 = 0,33.", "On the card, with 2, 2, 8, 8: products 9, −9 and 9, doubled give 18. Links: 6. Squares: 36. 4/6 × 18/36 = 0.33.")],
           ("4/6 × (−54)/36 = −1. Todo vizinho é o oposto: xadrez perfeito.", "4/6 × (−54)/36 = −1. Every neighbour is the opposite: a perfect chessboard."), tol=.01, erros=[(1, "O tamanho está certo e o sinal não. Um acima da média vezes um abaixo dá negativo.", "The size is right and the sign is not. One above the average times one below gives a negative.", .01), (-.5, "Você contou cada par uma vez nos produtos e duas nas ligações. Use o mesmo jeito nos dois.", "You counted each pair once in the products and twice in the links. Do the same in both.", .01), (-2, "Você contou cada par duas vezes nos produtos e uma vez só nas ligações.", "You counted each pair twice in the products and only once in the links.", .01)]),
    escreva("vizinhos", ("Escreva `vizinhos(camada)`: um dicionário em que cada posição (0, 1, 2…) leva à lista, em ordem, das posições vizinhas por lado **ou canto**. Quem não tem vizinho fica com a lista vazia.", "Write `neighbours(layer)`: a dictionary where each position (0, 1, 2…) leads to the sorted list of positions that are neighbours by a side **or corner**. A place with no neighbour gets an empty list."),
        '''import geopandas as gpd
from shapely.geometry import box

def vizinhos(camada):
    return {}

bairros = gpd.GeoDataFrame(geometry=[box(0, 0, 1, 1), box(1, 0, 2, 1), box(1, 1, 2, 2), box(5, 5, 6, 6)], crs=31985)
print(vizinhos(bairros))''', _S1,
        [('_igual(_v(_c1), {0: [1, 2], 1: [0, 2], 2: [0, 1], 3: []})', "No exemplo, 0, 1 e 2 são vizinhos entre si (0 e 2 pelo canto), e o 3 tem a lista vazia. Ninguém é vizinho de si.", "In the example, 0, 1 and 2 are all neighbours (0 and 2 by the corner), and 3 has an empty list. Nobody is their own neighbour."),
         ('_igual(_v(_c2), _r2)', "Falhou numa malha de 20 bairros com o índice da tabela fora de ordem. Use a posição, e não o rótulo do índice.", "It failed on a mesh of 20 districts whose table index is out of order. Use the position, not the index label.")],
        [("Que relação do Mundo 06 inclui lado e canto?", "Which relation from World 06 includes sides and corners?"), ("`intersects` com cada uma das outras, pulando `i == j`. Passe as geometrias para uma lista primeiro.", "`intersects` with each of the others, skipping `i == j`. Turn the geometries into a list first."), ("Na mesa redonda, os vizinhos da cadeira 0 são a 1 e a última. A cadeira 0 não entra na lista dela.", "At a round table, the neighbours of chair 0 are 1 and the last one. Chair 0 is not on its own list.")],
        ("Vizinhança pronta, e a ilha não some.", "Neighbourhood ready, and the island does not vanish."),
        provas='''import geopandas as _g
from shapely.geometry import box as _x
_v = lambda c: {int(k): [int(i) for i in v] for k, v in vizinhos(c).items()}
_c1 = _g.GeoDataFrame(geometry=[_x(0, 0, 1, 1), _x(1, 0, 2, 1), _x(1, 1, 2, 2), _x(5, 5, 6, 6)], crs=31985)
_q = [(c, l) for l in range(4) for c in range(5)]
_c2 = _g.GeoDataFrame(geometry=[_x(c, l, c + 1, l + 1) for c, l in _q], index=[(7 * i) % 20 + 100 for i in range(20)], crs=31985)
_r2 = {i: [j for j, b in enumerate(_q) if j != i and max(abs(a[0] - b[0]), abs(a[1] - b[1])) <= 1] for i, a in enumerate(_q)}''',
        erradas=[([("j != i and ", "")], 1), ('''def vizinhos(camada):
    return {i: [j for j, h in camada.geometry.items() if j != i and g.intersects(h)] for i, g in camada.geometry.items()}''', 2), ([("formas[i].intersects(formas[j])", "formas[i].intersection(formas[j]).length > 0")], 1)], pacotes=GP, semMapa=True),
    escreva("moran", ("Escreva `moran(valores, viz)`. `valores` é uma lista e `viz` é o dicionário de vizinhos do exercício anterior.", "Write `moran(values, near)`. `values` is a list and `near` is the neighbour dictionary from the previous exercise."),
        '''def moran(valores, viz):
    return 0

fila = {0: [1], 1: [0, 2], 2: [1, 3], 3: [2]}
print(moran([2, 2, 8, 8], fila))
print(moran([2, 8, 2, 8], fila))''', _S2,
        [('_confere(moran, [([2, 2, 8, 8], _f), ([2, 8, 2, 8], _f)], _ref)', "Nos exemplos, os valores são 0,333 e −1. Tire a média antes de multiplicar.", "In the examples, the values are 0.333 and −1. Take the average off before multiplying."),
         ('_confere(moran, [([1, 5, 2, 9, 4, 4], _e), ([10, 20, 5, 7, 7, 1], _e)], _ref)', "Falhou quando os bairros têm números diferentes de vizinhos. Divida pelo total de **ligações**, e multiplique por `n`.", "It failed when districts have different numbers of neighbours. Divide by the total number of **links**, and multiply by `n`."),
         ('_confere(moran, [([1, 5, 2, 9, 4, 30], _h)], _ref)', "Falhou quando um bairro não tem vizinho. Ele conta em `n` e na soma dos quadrados, mas não traz ligação.", "It failed when a district has no neighbour. It counts in `n` and in the sum of squares, but brings no links.")],
        [("Quais são as quatro peças da fórmula?", "What are the four pieces of the formula?"), ("`n`, os desvios `z`, a soma de `z[i] * z[j]` para cada `j` em `viz[i]`, e a soma dos quadrados.", "`n`, the deviations `z`, the sum of `z[i] * z[j]` for each `j` in `near[i]`, and the sum of squares."), ("Dois laços num `sum` só: `sum(a * b for a in (1, 2) for b in (3, 4))` dá 21.", "Two loops in one `sum`: `sum(a * b for a in (1, 2) for b in (3, 4))` gives 21.")],
        ("O índice está pronto. Falta saber quando ele é grande.", "The index is ready. What is left is knowing when it is large."),
        provas='''_f = {0: [1], 1: [0, 2], 2: [1, 3], 3: [2]}
_e = {0: [1, 2, 3], 1: [0], 2: [0, 3], 3: [0, 2, 4], 4: [3, 5], 5: [4]}
_h = {0: [1, 2], 1: [0], 2: [0, 3], 3: [2, 4], 4: [3], 5: []}
def _ref(v, w):
    n, m = len(v), sum(v) / len(v)
    return n / sum(map(len, w.values())) * sum((v[i] - m) * (v[j] - m) for i in w for j in w[i]) / sum((x - m) ** 2 for x in v)''',
        erradas=[([("z = [v - media for v in valores]", "z = valores")], 1), ([("n / pesos * juntos", "juntos / 2 * 4 / 3")], 2), ([("n = len(valores)\n    media = sum(valores) / n", "n = sum(1 for i in viz if viz[i])\n    media = sum(valores) / len(valores)")], 3)], semMapa=True),
    escreva("valor_p", ("Escreva `valor_p(valores, viz, vezes, semente)`: embaralhe os valores `vezes` vezes com `random.Random(semente)` e devolva `(iguais ou maiores + 1) / (vezes + 1)`. A lista recebida não pode sair embaralhada.", "Write `p_value(values, near, times, seed)`: shuffle the values `times` times with `random.Random(seed)` and return `(equal or larger + 1) / (times + 1)`. The list you receive must not come out shuffled."),
        '''import random

''' + _M + '''
def valor_p(valores, viz, vezes, semente):
    return 1

fila = {i: [j for j in (i - 1, i + 1) if 0 <= j < 20] for i in range(20)}
print(valor_p(list(range(20)), fila, 199, 1))
print(valor_p([5, 8, 8, 4, 2, 1, 7, 2, 8, 9, 3, 4, 5, 8, 7, 6, 5, 2, 6, 3], fila, 199, 1))''', _S3,
        [('_perto(valor_p(list(range(20)), _f, 99, 3), .01, 1e-6)', "Numa fila de 0 a 19 em ordem, nenhuma mistura chega lá: com 99 vezes, a resposta é 1/100. O mais 1 vai em cima e embaixo.", "In a row from 0 to 19 in order, no shuffle gets there: with 99 times, the answer is 1/100. The plus 1 goes above and below."),
         ('valor_p([1, 9] * 10, _f, 99, 3) > .9 and .1 < valor_p(_m, _f, 299, 5) < .9', "No xadrez, quase toda mistura é maior, e o valor fica perto de 1. Conte as misturas com índice **maior ou igual** ao medido.", "On the chessboard, nearly every shuffle is larger, and the value is near 1. Count the shuffles with an index **greater than or equal to** the measured one."),
         ('_guarda()', "A função embaralhou a lista de quem chamou. Trabalhe numa cópia.", "The function shuffled the caller's list. Work on a copy."),
         ('len({valor_p(_m, _f, 99, 8) for _ in range(3)}) == 1', "A mesma semente precisa dar sempre o mesmo número. Crie `random.Random(semente)` dentro da função.", "The same seed must always give the same number. Create `random.Random(seed)` inside the function.")],
        [("O que se compara em cada volta do laço?", "What do you compare on each turn of the loop?"), ("Guarde o índice medido, copie a lista, `sorte.shuffle(copia)` e conte quando `moran(copia, viz) >= medido`.", "Keep the measured index, copy the list, `luck.shuffle(copied)` and count when `moran(copied, near) >= measured`."), ("Tirei 9 caras em 10. É moeda viciada? Lance uma moeda honesta 10 vezes, repita 199 vezes e veja quantas chegam a 9.", "I got 9 heads in 10. Is the coin loaded? Toss an honest coin 10 times, repeat 199 times and see how many reach 9.")],
        ("Você montou um teste de hipótese sem tabela nenhuma, só com embaralho.", "You built a hypothesis test with no table at all, just shuffling."),
        provas='''_f = {i: [j for j in (i - 1, i + 1) if 0 <= j < 20] for i in range(20)}
_m = [5, 8, 8, 4, 2, 1, 7, 2, 8, 9, 3, 4, 5, 8, 7, 6, 5, 2, 6, 3]
def _guarda():
    a = [4, 1, 7, 7, 2, 9, 3, 8, 5, 6, 1, 2, 3, 4, 5, 6, 7, 8, 9, 1]
    b = list(a)
    valor_p(a, _f, 20, 1)
    return a == b''',
        erradas=[([("(maiores + 1) / (vezes + 1)", "maiores / vezes")], 1), ([("copia = list(valores)", "copia = valores")], 3), ([("random.Random(semente)", "random.Random()")], 4), ([(">= medido - 1e-12", "<= medido")], 1)], semMapa=True),
    escolha(("Você testou 40 doenças no mesmo mapa, cada uma com o corte de 0,05. Duas deram p menor que 0,05. O que escrever?", "You tested 40 diseases on the same map, each with the 0.05 cut-off. Two gave p below 0.05. What do you write?"), [
        op("Que duas em 40 é o que a sorte daria, e que elas pedem dado novo", "That two in 40 is what luck would give, and that they call for new data", "5% de 40 são 2. O resultado aponta onde olhar, e não prova mancha.", "5% of 40 is 2. The result shows where to look, and does not prove a patch.", True),
        op("Que as duas têm mancha comprovada, com 95% de certeza em cada uma", "That those two have a proven patch, with 95% certainty for each one", "O 0,05 é a chance de alarme falso em **cada** teste. Em 40 testes, dois alarmes são o normal.", "0.05 is the chance of a false alarm in **each** test. In 40 tests, two alarms are normal."),
        op("Que as outras 38 estão espalhadas por acaso, sem padrão no espaço", "That the other 38 are spread by chance, with no pattern in space", "Não achar mancha não prova que ela não existe. Podem faltar casos ou vizinhos.", "Not finding a patch does not prove there is none. There may be too few cases or neighbours.")],
        [("Quantos alarmes falsos você espera em 40 tentativas com 5%?", "How many false alarms do you expect in 40 tries at 5%?"), ("40 × 0,05.", "40 × 0.05."), ("Quem compra 40 rifas e ganha duas vezes não descobriu um método.", "Whoever buys 40 raffle tickets and wins twice has not discovered a method.")],
        ("Quem procura em 40 lugares precisa dizer que procurou em 40.", "If you looked in 40 places, say that you looked in 40.")),
    escreva("veredito", ("Junte tudo. Escreva `veredito(camada, coluna)`: `\"mancha\"` se o valor p, com 199 misturas, for até 0,05. Senão, `\"acaso\"`. Bairro sem dado sai da conta **e da vizinhança**. Com menos de 10 bairros com dado, com todos os valores iguais ou sem nenhum par de vizinhos, responda `\"sem resposta\"`.", "Put it all together. Write `verdict(layer, column)`: `\"patch\"` if the p-value, with 199 shuffles, is at most 0.05. Otherwise, `\"chance\"`. A district with no data leaves the sum **and the neighbourhood**. With fewer than 10 districts with data, with all values equal or with no pair of neighbours, answer `\"no answer\"`."),
        _B4 + '''
def veredito(camada, coluna):
    return "«acaso|chance»"
''' + _FIM, _S4,
        [('veredito(_malha(_grad), "taxa") == "«mancha|patch»" and veredito(_malha(_xad), "taxa") == "«acaso|chance»"', "Num mapa que cresce de oeste a leste, a resposta é mancha. Num xadrez, acaso.", "On a map that rises from west to east, the answer is patch. On a chessboard, chance."),
         ('veredito(_malha(_furo), "taxa") == "«mancha|patch»"', "Falhou quando faltam dados em alguns bairros. Tire as linhas vazias e **renumere** (`reset_index(drop=True)`) antes de achar os vizinhos.", "It failed when some districts have no data. Drop the blank rows and **renumber** (`reset_index(drop=True)`) before finding the neighbours."),
         ('veredito(_malha(_pouco), "taxa") == "«sem resposta|no answer»" and veredito(_malha([4] * 30), "taxa") == "«sem resposta|no answer»" and veredito(_soltos, "taxa") == "«sem resposta|no answer»"', "Com 6 bairros com dado, com todos iguais ou com doze ilhas que não se tocam, não há o que testar: responda sem resposta.", "With 6 districts with data, with all equal or with twelve islands that do not touch, there is nothing to test: answer no answer."),
         ('veredito(_malha(_grad, "obitos"), "obitos") == "«mancha|patch»"', "A coluna vem no segundo parâmetro. O nome `taxa` está fixo no seu código.", "The column comes in the second parameter. The name `rate` is fixed in your code.")],
        [("Que linhas ficam de fora, e o que acontece com a numeração delas?", "Which rows are left out, and what happens to their numbering?"), ("Filtrar, renumerar, montar os vizinhos, testar os casos sem resposta e só então chamar `valor_p`.", "Filter, renumber, build the neighbours, test the no-answer cases and only then call `p_value`."), ("Se dois alunos faltam, refaça a roda antes de perguntar quem está ao lado de quem.", "If two pupils are absent, form the circle again before asking who is next to whom.")],
        ("Três respostas possíveis, e uma delas é \"não sei\". Isso é honestidade em código.", "Three possible answers, and one of them is \"I do not know\". That is honesty in code."),
        provas='''import geopandas as _g
from shapely.geometry import box as _x
_malha = lambda v, k="taxa": _g.GeoDataFrame({k: v}, geometry=[_x(c, l, c + 1, l + 1) for l in range(5) for c in range(6)], crs=31985)
_grad = [c * 3 + l for l in range(5) for c in range(6)]
_xad = [1 + 9 * ((c + l) % 2) + c * .01 for l in range(5) for c in range(6)]
_furo = [None if i in (0, 3, 14, 22, 27) else v for i, v in enumerate(_grad)]
_soltos = _g.GeoDataFrame({"taxa": list(range(12))}, geometry=[_x(3 * i, 0, 3 * i + 1, 1) for i in range(12)], crs=31985)
_pouco = [v if i < 6 else None for i, v in enumerate(_grad)]''',
        erradas=[([(".reset_index(drop=True)", "")] + [("formas = c[coluna].tolist(), list(c.geometry)", "formas = c[coluna].tolist(), list(camada.geometry)")], "IndexError"), ([("    if len(valores) < 10 or len(set(valores)) == 1 or not any(viz.values()):\n        return \"«sem resposta|no answer»\"\n", "")], 3), ([("camada[camada[coluna].notna()]", 'camada[camada["taxa"].notna()]'), ("c[coluna].tolist()", 'c["taxa"].tolist()')], 4)], pacotes=GP),
], ("Mancha se **mede**: índice de Moran com a vizinhança declarada. O tamanho da sorte vem de **embaralhar** os valores. O valor p nunca é zero, e \"sem resposta\" também é resultado.", "A patch is **measured**: Moran's index with a declared neighbourhood. The size of luck comes from **shuffling** the values. The p-value is never zero, and \"no answer\" is a result too."), quem="iara")
