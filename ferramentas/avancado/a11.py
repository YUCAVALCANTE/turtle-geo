"""a11 · O pixel ganha endereço: transformação afim, NDVI com nuvem, média por zona e mapa conferido em campo."""
from .pecas import NP, P, escolha, escreva, ex, ideia, missao, numero, op

_S1 = '''def pixel_de(origem, lado, forma, x, y):
    coluna = int((x - origem[0]) // lado)
    linha = int((origem[1] - y) // lado)
    if 0 <= linha < forma[0] and 0 <= coluna < forma[1]:
        return linha, coluna
    return None

# canto noroeste, lado do pixel, (linhas, colunas) || north-west corner, pixel side, (rows, columns)
print(pixel_de((250000, 9430000), 10, (100, 80), 250035, 9429972))
print(pixel_de((250000, 9430000), 10, (100, 80), 249999, 9429972))'''
_BANDAS = '''import numpy as np

vermelho = np.array([[800, 700, 2600], [600, 0, 900], [2400, 500, 650]], dtype="uint16")
infravermelho = np.array([[3200, 3500, 2500], [3000, 0, 300], [2800, 3300, 3400]], dtype="uint16")
nuvem = np.array([[0, 0, 1], [0, 0, 0], [0, 0, 0]], dtype=bool)
'''
_S2 = _BANDAS + '''
def ndvi(vermelho, infravermelho, nuvem):
    v = vermelho.astype(float)
    i = infravermelho.astype(float)
    soma = i + v
    r = np.full(v.shape, np.nan)
    bom = (soma > 0) & ~nuvem
    r[bom] = (i[bom] - v[bom]) / soma[bom]
    return r

print(ndvi(vermelho, infravermelho, nuvem).round(2))'''
_S3 = '''import numpy as np

indice = np.array([[0.6, 0.7, np.nan], [0.5, 0.1, 0.2], [np.nan, 0.3, np.nan]])
zonas = np.array([[1, 1, 1], [2, 2, 0], [3, 2, 3]])

def media_por_zona(indice, zonas):
    r = {}
    for z in np.unique(zonas):
        if z == 0:
            continue
        valores = indice[zonas == z]
        valores = valores[~np.isnan(valores)]
        r[int(z)] = float(valores.mean()) if len(valores) else None
    return r

print(media_por_zona(indice, zonas))'''
_S4 = '''def conferir_mapa(mapa, campo):
    certos = sum(m == c for m, c in zip(mapa, campo))
    no_mapa = sum(mapa)
    no_campo = sum(campo)
    ambos = sum(m and c for m, c in zip(mapa, campo))
    return {
        "«geral|overall»": certos / len(campo),
        "«usuário|user»": ambos / no_mapa if no_mapa else None,
        "«produtor|producer»": ambos / no_campo if no_campo else None,
    }

mapa = [1, 1, 1, 0, 0, 0, 0, 0, 0, 0]
campo = [1, 1, 0, 1, 0, 0, 0, 0, 0, 0]
print(conferir_mapa(mapa, campo))'''
_B5 = '''import numpy as np

pontos = [(250015, 9429985, 1), (250045, 9429985, 1), (250075, 9429955, 0), (250025, 9429935, 0), (250055, 9429925, 1), (250085, 9429915, 0), (250035, 9429965, 1), (250065, 9429945, 0)]
sorte = np.random.default_rng(4)
indice = np.clip(np.linspace(0.75, 0.05, 10)[None, :] + sorte.normal(0, 0.08, (10, 10)), -1, 1)
indice[1, 7] = np.nan
origem, lado = (250000, 9430000), 10
'''
_FIM5 = '''
print(calibrar(indice, origem, lado, pontos[:5], pontos[5:]))
imprimir(indice, tinta="mata", nome="NDVI")'''
_S5 = _B5 + '''
def calibrar(indice, origem, lado, treino, teste):
    def ler(pontos):
        r = []
        for x, y, verdade in pontos:
            linha, coluna = int((origem[1] - y) // lado), int((x - origem[0]) // lado)
            if 0 <= linha < indice.shape[0] and 0 <= coluna < indice.shape[1] and not np.isnan(indice[linha, coluna]):
                r.append((indice[linha, coluna], verdade))
        return r

    def acerto(corte, lidos):
        return sum((v >= corte) == (verdade == 1) for v, verdade in lidos) / len(lidos)

    cortes = [round(0.05 * k, 2) for k in range(1, 20)]
    lidos = ler(treino)
    melhor = max(cortes, key=lambda c: acerto(c, lidos))
    return melhor, float(acerto(melhor, ler(teste)))
''' + _FIM5

MISSAO = missao(("O pixel ganha endereço", "The pixel gets an address"), 60, "09",
    ("Ligar cada pixel a um lugar do chão, medir vegetação sem cair na nuvem e conferir o mapa em campo.", "Tie each pixel to a place on the ground, measure vegetation without falling into the cloud and check the map in the field."), [
    ideia(("Uma foto que sabe onde está", "A photo that knows where it is"), [
        ("No Mundo 09 a imagem era uma tabela de números. Falta o que a torna um **mapa**: saber que chão cada número cobre. Bastam o canto noroeste, o lado do pixel e o CRS.", "In World 09 the image was a table of numbers. What is missing is what makes it a **map**: knowing which ground each number covers. All it takes is the north-west corner, the pixel side and the CRS."),
        ("Repare no sentido: a coluna cresce para o leste, como o x. A **linha cresce para o sul**, ao contrário do y. Metade dos mapas de cabeça para baixo nasce aí.", "Note the direction: the column grows eastwards, like x. The **row grows southwards**, the opposite of y. Half of all upside-down maps start here.")]),
    ex(("O centro, e não o canto", "The centre, not the corner"), [
        ("O endereço do pixel é o do **canto**. Para comparar com um ponto de GPS ou medir distância, use o centro: some meio pixel. Num pixel de 30 m, esquecer isso desloca tudo 21 m na diagonal.", "The pixel's address is that of its **corner**. To compare with a GPS point or measure distance, use the centre: add half a pixel. With a 30 m pixel, forgetting this shifts everything 21 m along the diagonal.")],
        '''oeste, norte, lado = 250000, 9430000, 10
linha, coluna = 0, 2
x = oeste + (coluna + 0.5) * lado
y = norte - (linha + 0.5) * lado
print(x, y)   # 250025.0 9429995.0''', quem="iara",
        termo=(("Transformação afim", "Affine transform"), ("Os números que levam de linha e coluna a coordenadas: a origem e o passo em cada direção. Num arquivo GeoTIFF ela vem junto da imagem.", "The numbers that lead from row and column to coordinates: the origin and the step in each direction. In a GeoTIFF file it travels with the image."))),
    ideia(("Dois jeitos silenciosos de errar o NDVI", "Two quiet ways to get NDVI wrong"), [
        ("`NDVI = (infravermelho - vermelho) / (infravermelho + vermelho)`. As bandas chegam como `uint16`, inteiros **sem sinal**. Neles, 300 − 900 não dá −600: dá 64.936. A água vira floresta. Converta para decimal antes. No Sentinel-2, o vermelho é a banda B4 e o infravermelho é a B8, as duas com pixel de 10 m.", "`NDVI = (infrared - red) / (infrared + red)`. Bands arrive as `uint16`, **unsigned** integers. In them, 300 − 900 is not −600: it is 64,936. Water becomes forest. Convert to decimals first. In Sentinel-2, red is band B4 and infrared is B8, both with 10 m pixels."),
        ("E a nuvem tem número também. Marque nuvem e borda sem dado como `nan` antes de qualquer média.", "And clouds have numbers too. Mark clouds and no-data edges as `nan` before any average.")], quem="siri",
        trecho=P("import numpy as np\na = np.array([300], dtype=\"uint16\")\nb = np.array([900], dtype=\"uint16\")\nprint(a - b)   # [64936]", "import numpy as np\na = np.array([300], dtype=\"uint16\")\nb = np.array([900], dtype=\"uint16\")\nprint(a - b)   # [64936]")),
    ideia(("O mapa acertou quanto?", "How right was the map?"), [
        ("Vá a alguns pontos e anote o que há lá. Se 90% da área não é mangue, um mapa que diga \"não é mangue\" em tudo acerta 90%, e não serve para nada. Por isso há três números.", "Go to some points and write down what is there. If 90% of the area is not mangrove, a map saying \"not mangrove\" everywhere is 90% right, and useless. That is why there are three numbers."),
        ("**Geral**: acertos sobre o total. **Do usuário**: do que o mapa pintou de mangue, quanto é mangue. **Do produtor**: do mangue que existe, quanto o mapa pegou. Nos relatórios esses números aparecem como **exatidão** (ou acurácia) global, do usuário e do produtor.", "**Overall**: right answers over the total. **User's**: of what the map painted as mangrove, how much is mangrove. **Producer's**: of the mangrove that exists, how much the map caught. Reports call them overall, user's and producer's **accuracy**."),
        ("E a regra da prova sem cola vale aqui: o ponto que serviu para escolher o corte não serve para dar a nota.", "And the no-cheating rule holds here: the point used to choose the cut-off cannot be used to give the mark.")], quem="iara"),
], [
    numero(("A imagem começa em y = **9.430.000**, no norte, e o pixel tem **10 m**. Qual é o y do **centro** de um pixel da linha **3**? A primeira linha é a 0.", "The image starts at y = **9,430,000**, in the north, and the pixel is **10 m**. What is the y of the **centre** of a pixel in row **3**? The first row is 0."), 9429965,
           [("Descendo a imagem, o y sobe ou desce?", "Going down the image, does y go up or down?"), ("9.430.000 − (3 + 0,5) × 10.", "9,430,000 − (3 + 0.5) × 10."), ("Na linha 0 do exemplo: 9.430.000 − 0,5 × 10 = 9.429.995.", "In row 0 of the example: 9,430,000 − 0.5 × 10 = 9,429,995.")],
           ("São três linhas e meia para o sul: 35 m a menos.", "That is three and a half rows south: 35 m less."), erros=[(9429970, "Esse é o canto de cima do pixel. O centro fica meio pixel abaixo.", "That is the top corner of the pixel. The centre is half a pixel below."), (9430035, "A linha cresce para o sul, e o y diminui.", "The row grows southwards, and y decreases."), (9430030, "A linha cresce para o sul, e o y diminui. Falta também o meio pixel.", "The row grows southwards, and y decreases. The half pixel is missing too.")]),
    escreva("pixel_de", ("O caminho de volta. Escreva `pixel_de(origem, lado, forma, x, y)`: devolva `(linha, coluna)` do pixel que contém o ponto, ou `None` se ele cair fora da imagem. `origem` é o canto noroeste `(x, y)` e `forma` é `(linhas, colunas)`.", "The way back. Write `pixel_of(origin, side, shape, x, y)`: return the `(row, column)` of the pixel that holds the point, or `None` if it falls outside the image. `origin` is the north-west corner `(x, y)` and `shape` is `(rows, columns)`."),
        '''def pixel_de(origem, lado, forma, x, y):
    return 0, 0

# canto noroeste, lado do pixel, (linhas, colunas) || north-west corner, pixel side, (rows, columns)
print(pixel_de((250000, 9430000), 10, (100, 80), 250035, 9429972))
print(pixel_de((250000, 9430000), 10, (100, 80), 249999, 9429972))''', _S1,
        [('_confere(pixel_de, [((250000, 9430000), 10, (100, 80), 250035, 9429972), ((0, 90), 30, (3, 3), 75, 5), ((0, 90), 30, (3, 3), 10, 80)], _ref)', "O primeiro ponto está na linha 2, coluna 3. A linha vem do y, contada do norte para o sul, e sai primeiro.", "The first point is in row 2, column 3. The row comes from y, counted from north to south, and comes first."),
         ('_confere(pixel_de, [((0, 90), 30, (3, 3), -5, 50), ((0, 90), 30, (3, 3), 50, 95)], _ref)', "Um ponto logo a oeste ou ao norte da imagem caiu dentro. `int(-0.2)` dá 0: use `//`, e recuse número negativo.", "A point just west or north of the image fell inside. `int(-0.2)` gives 0: use `//`, and refuse negative numbers."),
         ('_confere(pixel_de, [((0, 90), 30, (3, 4), 119, 50), ((0, 90), 30, (3, 4), 121, 50), ((0, 90), 30, (3, 4), 50, -1), ((0, 90), 30, (3, 4), 120, 50)], _ref)', "Falhou na borda leste ou sul. Compare a linha com o número de linhas e a coluna com o de colunas.", "It failed on the east or south edge. Compare the row with the number of rows and the column with the number of columns.")],
        [("Quantos metros o ponto está ao sul do topo? E a leste do canto?", "How many metres south of the top is the point? And east of the corner?"), ("`linha = (origem[1] - y) // lado` e `coluna = (x - origem[0]) // lado`. Depois confira os limites.", "`row = (origin[1] - y) // side` and `column = (x - origin[0]) // side`. Then check the limits."), ("Prédio de 10 andares contado de cima: a 25 m do topo, com 3 m por andar, você está no 8, porque 25 // 3 = 8.", "A 10-storey building counted from the top: 25 m from the top, at 3 m per storey, you are on 8, because 25 // 3 = 8.")],
        ("Agora o GPS e a imagem se entendem.", "Now the GPS and the image understand each other."),
        provas='''def _ref(o, s, f, x, y):
    c, l = math.floor((x - o[0]) / s), math.floor((o[1] - y) / s)
    return (l, c) if 0 <= l < f[0] and 0 <= c < f[1] else None''',
        erradas=[([("int((x - origem[0]) // lado)", "int((x - origem[0]) / lado)"), ("int((origem[1] - y) // lado)", "int((origem[1] - y) / lado)")], 2), ([("return linha, coluna", "return coluna, linha")], 1), ([("linha < forma[0] and 0 <= coluna < forma[1]", "linha < forma[1] and 0 <= coluna < forma[0]")], 3)], semMapa=True),
    escreva("ndvi", ("Escreva `ndvi(vermelho, infravermelho, nuvem)`. As bandas chegam como `uint16`. Onde há nuvem, ou onde a soma das bandas é zero, o resultado é `nan`.", "Write `ndvi(red, nir, cloud)`. The bands arrive as `uint16`. Where there is cloud, or where the bands add up to zero, the result is `nan`."),
        _BANDAS + '''
def ndvi(vermelho, infravermelho, nuvem):
    return (infravermelho - vermelho) / (infravermelho + vermelho)

print(ndvi(vermelho, infravermelho, nuvem).round(2))''', _S2,
        [('_n.nanmax(ndvi(*_c1)) <= 1 and _perto(float(ndvi(*_c1)[1, 2]), -0.5, 1e-6)', "O pixel de água dá 900 no vermelho e 300 no infravermelho: o NDVI é −0,5. Converta as bandas com `.astype(float)` antes da conta.", "The water pixel gives 900 in red and 300 in infrared: the NDVI is −0.5. Convert the bands with `.astype(float)` before the sum."),
         ('_n.isnan(ndvi(*_c1)[0, 2]) and _n.isfinite(ndvi(*_c1)[0, 0])', "A nuvem ainda tem valor. Troque por `np.nan` onde `nuvem` é verdadeiro.", "The cloud still has a value. Replace it with `np.nan` where `cloud` is true."),
         ('all(_n.allclose(ndvi(*c), _ref(*c), equal_nan=True) for c in _cs)', "Falhou numa cena sorteada. Bandas somadas podem passar de 65.535, e soma zero vira `nan`.", "It failed on a random scene. Summed bands can go past 65,535, and a zero sum becomes `nan`."),
         ('_c1[0].dtype == "uint16" and int(_c1[0][0, 0]) == 800', "A função mudou a banda original. Trabalhe em cópias.", "The function changed the original band. Work on copies.")],
        [("Que pixel da saída tem um NDVI impossível?", "Which pixel in the output has an impossible NDVI?"), ("Converta, crie `np.full(forma, np.nan)` e preencha só onde a soma é maior que zero e não há nuvem.", "Convert, create `np.full(shape, np.nan)` and fill only where the sum is above zero and there is no cloud."), ("`r[bom] = a[bom] / b[bom]` faz a conta só onde a máscara `bom` é verdadeira.", "`r[good] = a[good] / b[good]` does the sum only where the mask `good` is true.")],
        ("Água com −0,5, mata perto de 0,7 e a nuvem calada. Num Sentinel-2 processado desde 25/1/2022, tire antes os 1.000 que os metadados mandam descontar de cada banda.", "Water at −0.5, forest near 0.7 and the cloud silent. With Sentinel-2 processed since 25 January 2022, first take off the 1,000 that the metadata says to remove from each band."),
        provas='''import numpy as _n
_c1 = (_n.array([[800, 700, 2600], [600, 0, 900]], dtype="uint16"), _n.array([[3200, 3500, 2500], [3000, 0, 300]], dtype="uint16"), _n.array([[0, 0, 1], [0, 0, 0]], dtype=bool))
_g = _n.random.default_rng(1)
_cs = [_c1] + [(_g.choice([0, 90, 5000, 41000], (6, 7)).astype("uint16"), _g.choice([0, 70, 9000, 60000], (6, 7)).astype("uint16"), _g.random((6, 7)) < .2) for _ in range(4)]
def _ref(v, i, m):
    v, i = v.astype(float), i.astype(float)
    with _n.errstate(all="ignore"):
        return _n.where(m | (v + i == 0), _n.nan, (i - v) / (i + v))''',
        erradas=[([(" & ~nuvem", "")], 2), ([("v = vermelho.astype(float)", "v = vermelho"), ("i = infravermelho.astype(float)", "i = infravermelho")], 1)],
        outras=['''import numpy as np
def ndvi(vermelho, infravermelho, nuvem):
    v, i = vermelho.astype("float64"), infravermelho.astype("float64")
    with np.errstate(divide="ignore", invalid="ignore"):
        r = (i - v) / (i + v)
    return np.where(nuvem, np.nan, r)'''], pacotes=NP, semMapa=True),
    escreva("media_por_zona", ("Escreva `media_por_zona(indice, zonas)`: um dicionário com a média do índice em cada zona. `zonas` tem o número da zona de cada pixel, e 0 é fora de todas. Ignore os `nan`. Zona sem nenhum pixel bom vale `None`.", "Write `mean_by_zone(index, zones)`: a dictionary with the mean index of each zone. `zones` holds each pixel's zone number, and 0 is outside them all. Ignore `nan`. A zone with no good pixel is `None`."),
        '''import numpy as np

indice = np.array([[0.6, 0.7, np.nan], [0.5, 0.1, 0.2], [np.nan, 0.3, np.nan]])
zonas = np.array([[1, 1, 1], [2, 2, 0], [3, 2, 3]])

def media_por_zona(indice, zonas):
    return {1: indice.mean()}

print(media_por_zona(indice, zonas))''', _S3,
        [('_igual(_d(media_por_zona(_i1, _z1)), {1: 0.65, 2: 0.3, 3: None}, 1e-6)', "O esperado é `{1: 0.65, 2: 0.3, 3: None}`. A zona 0 fica de fora, o `nan` não entra na média, e a zona 3 só tem nuvem.", "The expected result is `{1: 0.65, 2: 0.3, 3: None}`. Zone 0 is left out, `nan` does not enter the mean, and zone 3 is all cloud."),
         ('_igual(_d(media_por_zona(_i2, _z2)), _r2, 1e-6)', "Falhou com zonas de números 4, 7 e 12. Descubra os números com `np.unique(zonas)`.", "It failed with zones numbered 4, 7 and 12. Find the numbers with `np.unique(zones)`.")],
        [("Como separar só os pixels da zona 2?", "How do you pick out only the pixels of zone 2?"), ("`indice[zonas == z]` dá os valores da zona. Tire os `nan` com `~np.isnan(...)` e veja se sobrou algum.", "`index[zones == z]` gives the zone's values. Remove `nan` with `~np.isnan(...)` and see whether any are left."), ("`notas[turma == \"B\"].mean()` dá a média de uma turma só.", "`marks[group == \"B\"].mean()` gives the average of one group.")],
        ("Isso se chama estatística zonal. É o que liga imagem e bairro.", "This is called zonal statistics. It is what ties image and district."),
        provas='''import numpy as _n
_i1 = _n.array([[0.6, 0.7, _n.nan], [0.5, 0.1, 0.2], [_n.nan, 0.3, _n.nan]])
_z1 = _n.array([[1, 1, 1], [2, 2, 0], [3, 2, 3]])
_g = _n.random.default_rng(6)
_i2, _z2 = _g.random((8, 9)), _g.choice([0, 4, 7, 12], (8, 9))
_i2[_g.random((8, 9)) < .3] = _n.nan
_r2 = {k: float(_n.nanmean(_i2[_z2 == k])) for k in (4, 7, 12)}
_d = lambda d: {int(k): None if v is None else float(v) for k, v in d.items()}''',
        erradas=[([("        valores = valores[~np.isnan(valores)]\n", "")], 1), ([("        if z == 0:\n            continue\n", "")], 1), ([("np.unique(zonas)", "range(4)")], 2)], pacotes=NP, semMapa=True),
    escreva("conferir_mapa", ("Escreva `conferir_mapa(mapa, campo)`. São duas listas de 0 e 1 (1 é mangue), uma do mapa e outra do que se viu em campo. Devolva `\"geral\"`, `\"usuário\"` e `\"produtor\"`, de 0 a 1. Se a conta dividir por zero, use `None`.", "Write `check_map(base_map, field)`. They are two lists of 0 and 1 (1 is mangrove), one from the map and one from what was seen in the field. Return `\"overall\"`, `\"user\"` and `\"producer\"`, from 0 to 1. If a division would be by zero, use `None`."),
        '''def conferir_mapa(mapa, campo):
    return {"«geral|overall»": 0, "«usuário|user»": 0, "«produtor|producer»": 0}

mapa = [1, 1, 1, 0, 0, 0, 0, 0, 0, 0]
campo = [1, 1, 0, 1, 0, 0, 0, 0, 0, 0]
print(conferir_mapa(mapa, campo))''', _S4,
        [('_confere(conferir_mapa, [([1, 1, 1, 0, 0, 0, 0, 0, 0, 0], [1, 1, 0, 1, 0, 0, 0, 0, 0, 0])], _ref)', "No exemplo são 0,8 no geral e 2/3 nos outros dois.", "In the example it is 0.8 overall and 2/3 for the other two."),
         ('_confere(conferir_mapa, [([1, 1, 1, 1, 0], [1, 0, 0, 0, 0]), ([1, 0, 0, 0], [1, 1, 1, 1])], _ref)', "Usuário e produtor estão trocados. Usuário divide pelo que o **mapa** pintou. Produtor, pelo que existe no **campo**.", "User's and producer's are swapped. User's divides by what the **map** painted. Producer's, by what exists in the **field**."),
         ('_confere(conferir_mapa, [([0, 0, 0], [0, 1, 0]), ([1, 0], [0, 0])], _ref)', "Um mapa sem nenhum mangue não tem acerto do usuário: devolva `None` em vez de quebrar.", "A map with no mangrove has no user's accuracy: return `None` instead of breaking.")],
        [("Em quantos pontos mapa e campo dizem 1 ao mesmo tempo?", "At how many points do map and field both say 1?"), ("Conte `ambos`. Divida por `sum(mapa)` num caso e por `sum(campo)` no outro.", "Count `both`. Divide by `sum(base_map)` in one case and by `sum(field)` in the other."), ("Um detector de spam pegou 8, e 6 eram spam: usuário 6/8. Havia 12 na caixa: produtor 6/12.", "A spam filter caught 8, and 6 were spam: user's 6/8. There were 12 in the inbox: producer's 6/12.")],
        ("80% no geral parecia ótimo. Mas um terço do mangue ficou fora do mapa.", "80% overall looked great. But a third of the mangrove is missing from the map."),
        provas='''def _ref(m, c):
    a = sum(x * y for x, y in zip(m, c))
    return {"«geral|overall»": sum(x == y for x, y in zip(m, c)) / len(m), "«usuário|user»": a / sum(m) if sum(m) else None, "«produtor|producer»": a / sum(c) if sum(c) else None}''',
        erradas=[([("ambos / no_mapa if no_mapa", "ambos / no_campo if no_campo"), ("produtor|producer»\": ambos / no_campo if no_campo", "produtor|producer»\": ambos / no_mapa if no_mapa")], 2), ([(" if no_mapa else None", "")], 3)], semMapa=True),
    escreva("calibrar", ("Junte tudo. Escreva `calibrar(indice, origem, lado, treino, teste)`. Cada ponto é `(x, y, verdade)`, em metros, com 1 para mangue. Teste os cortes 0,05, 0,10 … 0,95: é mangue se o índice for **maior ou igual** ao corte. Escolha o de maior acerto geral no `treino` (no empate, o menor) e devolva `(corte, acerto no teste)`. Ponto fora da imagem ou em pixel `nan` não conta.", "Put it all together. Write `calibrate(index, origin, side, training, test)`. Each point is `(x, y, truth)`, in metres, with 1 for mangrove. Try the cut-offs 0.05, 0.10 … 0.95: it is mangrove if the index is **greater than or equal to** the cut-off. Choose the one with the highest overall accuracy on `training` (on a tie, the lowest) and return `(cut-off, accuracy on test)`. A point outside the image or on a `nan` pixel does not count."),
        _B5 + '''
def calibrar(indice, origem, lado, treino, teste):
    return 0.5, 1.0
''' + _FIM5, _S5,
        [('_perto(calibrar(*_c1)[0], .3, 1e-6)', "Num treino em que o mangue tem 0,31 ou mais e o resto 0,26 ou menos, o corte é 0,30.", "With training where mangrove is 0.31 or more and the rest 0.26 or less, the cut-off is 0.30."),
         ('_perto(calibrar(*_c1)[1], .5, 1e-6)', "O corte está certo, e a nota não. Ela sai dos pontos de `teste`, que não participaram da escolha.", "The cut-off is right, and the mark is not. It comes from the `test` points, which took no part in the choice."),
         ('all(_igual(tuple(map(float, calibrar(*c))), _ref(*c), 1e-6) for c in _cs)', "Falhou numa cena sorteada. Confira os pontos fora da imagem, os pixels `nan` e o empate, em que vale o menor corte.", "It failed on a random scene. Check points outside the image, `nan` pixels and the tie, where the lowest cut-off wins.")],
        [("Quantas vezes você vai precisar ler o índice nos pontos?", "How many times will you need to read the index at the points?"), ("Duas funções pequenas: uma lê `(valor, verdade)` dos pontos bons, outra dá o acerto para um corte.", "Two small functions: one reads `(value, truth)` from the good points, another gives the accuracy for a cut-off."), ("Um professor escolhe a nota de corte com a turma do ano passado e a aplica na turma deste ano.", "A teacher sets the pass mark using last year's class and applies it to this year's.")],
        ("Imagem, GPS, máscara, corte e prova separada: você montou uma classificação inteira.", "Image, GPS, mask, cut-off and a separate test: you built a whole classification."),
        provas='''import numpy as _n
_i1 = _n.array([[.31, .26, .6], [.1, .28, .9]])
_c1 = (_i1, (0, 20), 10, [(5, 15, 1), (15, 15, 0), (25, 15, 1), (5, 5, 0), (99, 5, 0)], [(15, 5, 1), (25, 5, 1)])
_g = _n.random.default_rng(12)
def _cena():
    i = _g.random((9, 7))
    i[_g.random((9, 7)) < .15] = _n.nan
    p = [(float(x), float(y), int(v)) for x, y, v in zip(_g.uniform(960, 1240, 40), _g.uniform(1980, 2300, 40), _g.random(40) < .5)]
    return i, (1000, 2270), 30, p[:20], p[20:]
_cs = [_cena() for _ in range(6)]
def _ref(i, o, s, a, b):
    def f(ps):
        r = []
        for x, y, v in ps:
            l, c = math.floor((o[1] - y) / s), math.floor((x - o[0]) / s)
            if 0 <= l < i.shape[0] and 0 <= c < i.shape[1] and i[l, c] == i[l, c]:
                r.append((i[l, c], v))
        return r
    q = lambda k, ps: sum((u >= k) == (v == 1) for u, v in ps) / len(ps)
    a, b = f(a), f(b)
    k = max([round(.05 * j, 2) for j in range(1, 20)], key=lambda k: q(k, a))
    return k, q(k, b)''',
        erradas=[([("ler(teste)", "lidos")], 2), ([(" and not np.isnan(indice[linha, coluna])", "")], 3), ([("range(1, 20)", "range(19, 0, -1)")], 3)], pacotes=NP),
], ("O pixel tem endereço: origem, lado e CRS. A **linha cresce para o sul**, e o centro fica a meio pixel. Converta `uint16` antes de subtrair e apague a nuvem. Escolha o corte num conjunto de pontos e dê a nota em **outro**.", "A pixel has an address: origin, side and CRS. The **row grows southwards**, and the centre is half a pixel in. Convert `uint16` before subtracting and blank out clouds. Choose the cut-off on one set of points and mark it on **another**."), quem="iara")
