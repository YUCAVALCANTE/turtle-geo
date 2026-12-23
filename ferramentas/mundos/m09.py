"""Mundo 09 · Satellite: pixels, resolução, bandas, índice de vegetação e o que a imagem não diz."""
from base import P, arq, banca, codigo, escolha, ideia, licao, numero, op

from .lugares import SAT_ANTES, SAT_DEPOIS

MUNDO = {"numero": "09", "nome": "Satellite", "lugar": "floresta", "titulo": P("A mata vista de cima", "The forest from above"),
         "abertura": P("A setecentos quilômetros de altura, uma árvore não existe. O que existe é um quadradinho de cor.", "From seven hundred kilometres up, there is no tree. There is a small square of colour."),
         "competencia": P("Raster, resolução, bandas, vegetação e água", "Raster, resolution, bands, vegetation and water")}
NP = ("numpy",)
FONTE = P("imagem inventada, 24 × 18 pixels de 10 m, CC BY-NC-SA. Não é uma cena real.", "invented image, 24 × 18 pixels of 10 m, CC BY-NC-SA. Not a real scene.")
_txt = lambda g: "\n".join(",".join("nan" if v is None else str(v) for v in lin) for lin in g) + "\n"
_arqs = lambda **k: arq(**{n: ("csv", _txt(g), _txt(g)) for n, g in k.items()})
BANDAS = _arqs(vermelho=SAT_ANTES[0], infravermelho=SAT_ANTES[1])
DUAS = _arqs(vermelho_antes=SAT_ANTES[0], infravermelho_antes=SAT_ANTES[1], vermelho_depois=SAT_DEPOIS[0], infravermelho_depois=SAT_DEPOIS[1])
IND = [[round((n - v) / (n + v), 2) for v, n in zip(a, b)] for a, b in zip(SAT_ANTES[0], SAT_ANTES[1])]
MED = lambda g, k: [[round(sum(g[i * k + a][j * k + b] for a in range(k) for b in range(k)) / k / k, 2) for j in range(24 // k)] for i in range(18 // k)]
_grade = lambda g, nome: {"camadas": [{"tinta": "mata", "nome": P(*nome), "coluna": None, "feicoes": [], "grade": g}]}
RECORTE = [lin[12:24] for lin in IND[3:13]]
LE = '''import numpy as np

vermelho = np.loadtxt("vermelho.csv", delimiter=",")
infravermelho = np.loadtxt("infravermelho.csv", delimiter=",")
'''
MAIS = {"pacotes": NP, "arquivos": BANDAS, "fonte": FONTE, "painel": {}}

LICOES = [
    licao(("Um mapa feito de quadradinhos", "A map made of little squares"), 5, [
        ideia(("Vetor e raster", "Vector and raster"), [
            ("Até aqui o mapa era feito de pontos, linhas e áreas. Imagem de satélite é outra coisa: uma **grade de números**, como uma planilha. Cada célula é um **pixel**, e guarda quanta luz voltou daquele pedaço de chão.", "So far the map was made of points, lines and areas. A satellite image is different: a **grid of numbers**, like a spreadsheet. Each cell is a **pixel**, holding how much light came back from that patch of ground.")],
            termo=(("Raster", "Raster"), ("Dado em grade, com um valor por pixel. Imagem de satélite e mapa de relevo são rasters.", "Gridded data, with one value per pixel. Satellite images and terrain maps are rasters."))),
        ideia(("O NumPy lê a grade", "NumPy reads the grid"), [
            ("No NumPy, `imagem.shape` diz **linhas e colunas**, nessa ordem. `imagem[0, 0]` é o canto de cima, à esquerda.", "In NumPy, `image.shape` gives **rows and columns**, in that order. `image[0, 0]` is the top left corner.")], quem="siri",
            trecho=P("imagem.shape   # (18, 24): 18 linhas, 24 colunas", "image.shape   # (18, 24): 18 rows, 24 columns")),
    ], [
        numero(("Cada pixel cobre **10 m por 10 m**. Quantos **m²** cobrem 25 pixels?", "Each pixel covers **10 m by 10 m**. How many **m²** do 25 pixels cover?"), 2500,
               [("Qual a área de um pixel?", "What is the area of one pixel?"), ("10 × 10 = 100 m² cada.", "10 × 10 = 100 m² each."), ("Pixels de 30 m: 900 m² cada. Dois deles, 1.800 m².", "30 m pixels: 900 m² each. Two of them, 1,800 m².")],
               ("25 × 100 = 2.500 m², um quarto de hectare.", "25 × 100 = 2,500 m², a quarter of a hectare."), unidade=("m²", "m²"), erros=[(250, "10 m é o lado do pixel. A área é 10 × 10.", "10 m is the pixel's side. The area is 10 × 10.")]),
        codigo(("Abra a banda do infravermelho e descubra que **área** a imagem cobre.", "Open the infrared band and find out what **area** the image covers."),
               '''import numpy as np

imagem = np.loadtxt("infravermelho.csv", delimiter=",")
linhas, colunas = imagem.___
lado = 10  # metros || metres

area = linhas * colunas * ___
print(linhas, "×", colunas, "pixels")
print("«área|area»:", area / 10000, "ha")
imprimir(imagem, nome="«Infravermelho, %|Infrared, %»")''',
               '''import numpy as np

imagem = np.loadtxt("infravermelho.csv", delimiter=",")
linhas, colunas = imagem.shape
lado = 10  # metros || metres

area = linhas * colunas * lado ** 2
print(linhas, "×", colunas, "pixels")
print("«área|area»:", area / 10000, "ha")
imprimir(imagem, nome="«Infravermelho, %|Infrared, %»")''',
               [('(linhas, colunas) == (18, 24)', "`shape` diz o formato da grade: 18 linhas e 24 colunas.", "`shape` gives the grid's form: 18 rows and 24 columns."),
                ('area != 4320', "Você usou o lado do pixel. Área é lado vezes lado.", "You used the pixel's side. Area is side times side."),
                ('area == 43200', "Cada pixel tem 100 m²; a imagem inteira, 43.200 m².", "Each pixel is 100 m²; the whole image, 43,200 m².")],
               [("Qual atributo diz linhas e colunas?", "Which attribute gives rows and columns?"), ("`shape`, e a área do pixel é `lado ** 2`.", "`shape`, and the pixel's area is `side ** 2`."), ("Azulejos de 0,2 m: `linhas * colunas * 0.2 ** 2`.", "0.2 m tiles: `rows * columns * 0.2 ** 2`.")],
               ("18 × 24 pixels, 4,32 hectares.", "18 × 24 pixels, 4.32 hectares."), pecas=["shape", "lado ** 2", "lado", "size"], **MAIS),
        banca(("Vetor ou raster?", "Vector or raster?"),
              {"tipo": "classificar", "categorias": [{"id": "v", "texto": P("Vetor (formas)", "Vector (shapes)")}, {"id": "r", "texto": P("Raster (grade)", "Raster (grid)")}], "itens": [
                  {"texto": P("Limite de um município", "A municipality's boundary"), "certa": "v", "fb": P("É um contorno com cantos: um polígono.", "It is an outline with corners: a polygon.")},
                  {"texto": P("Temperatura do mar em cada quadrado de 1 km", "Sea temperature in every 1 km square"), "certa": "r", "fb": P("Um valor por célula, na grade inteira.", "One value per cell, over the whole grid.")},
                  {"texto": P("Foto de satélite da floresta", "Satellite photo of the forest"), "certa": "r", "fb": P("Toda imagem é uma grade de pixels.", "Every image is a grid of pixels.")},
                  {"texto": P("Pontos de ônibus com nome e linha", "Bus stops with name and line"), "certa": "v", "fb": P("Pontos com atributos.", "Points with attributes.")}]},
              [("Há um valor em todo lugar, ou só onde existe a coisa?", "Is there a value everywhere, or only where the thing is?"), ("Em todo lugar: raster. Só nas coisas: vetor.", "Everywhere: raster. Only at things: vector."), ("Altitude do terreno é raster; o cume com nome é um ponto.", "Ground height is a raster; the named summit is a point.")],
              ("Coisas com borda viram vetor. O que muda em todo lugar vira raster.", "Things with edges become vectors. What varies everywhere becomes a raster.")),
    ], ("Raster é **grade de números**. Área = pixels × lado².", "A raster is a **grid of numbers**. Area = pixels × side².")),

    licao(("O tamanho do quadradinho", "The size of the square"), 5, [
        ideia(("Resolução espacial", "Spatial resolution"), [
            ("**Resolução** é o tamanho do chão dentro de um pixel. Com 10 metros dá para ver um campo de futebol. Uma pessoa, um barco ou uma casa pequena somem na mistura.", "**Resolution** is how much ground fits in one pixel. At 10 metres you can see a football pitch. A person, a boat or a small house vanish in the mix.")],
            termo=(("Resolução espacial", "Spatial resolution"), ("Tamanho no chão de um pixel. Quanto menor, mais detalhe.", "The size of a pixel on the ground. The smaller, the more detail."))),
        ideia(("O pixel misturado", "The mixed pixel"), [
            ("Pixel de borda pega um pouco de rio e um pouco de mata, e guarda a **média**. Esse número não é de rio nem de mata.", "A pixel on the edge catches some river and some forest, and stores the **average**. That number is neither river nor forest."),
            ("Ampliar a imagem não cria detalhe: só deixa o quadradinho maior.", "Zooming in does not create detail: it only makes the square bigger.")], quem="iara"),
    ], [
        banca(("Qual imagem ainda deixa ver o **roçado pequeno**, no canto de baixo à esquerda, separado do resto?", "Which image still shows the **small clearing**, bottom left, separate from the rest?"),
              {"tipo": "comparar", "mapa": {}, "inicial": 2, "legenda": P("Tamanho do pixel", "Pixel size"), "opcoes": [
                  {"rotulo": P("10 metros", "10 metres"), "mapa": _grade(IND, ("Índice de vegetação", "Vegetation index")), "numeros": [[P("Pixels", "Pixels"), P("432", "432")], [P("Roçado", "Clearing"), P("24 pixels", "24 pixels")]], "ok": True, "fb": P("O roçado aparece com borda nítida, e o rio também.", "The clearing shows a sharp edge, and so does the river.")},
                  {"rotulo": P("30 metros", "30 metres"), "mapa": _grade(MED(IND, 3), ("Índice de vegetação", "Vegetation index")), "numeros": [[P("Pixels", "Pixels"), P("48", "48")], [P("Roçado", "Clearing"), P("uns 3 pixels", "about 3 pixels")]], "ok": False, "fb": P("Dá para desconfiar do roçado, mas a borda se misturou com a mata.", "You may suspect a clearing, but its edge has blended with the forest.")},
                  {"rotulo": P("60 metros", "60 metres"), "mapa": _grade(MED(IND, 6), ("Índice de vegetação", "Vegetation index")), "numeros": [[P("Pixels", "Pixels"), P("12", "12")], [P("Roçado", "Clearing"), P("menos de 1 pixel", "under 1 pixel")]], "ok": False, "fb": P("O roçado virou média. Ninguém diria que ele existe.", "The clearing became an average. Nobody would guess it exists.")}]},
              [("O roçado tem uns 60 por 40 metros. Quantos pixels ele ocupa em cada versão?", "The clearing is about 60 by 40 metres. How many pixels does it take in each version?"), ("Para ver uma coisa, ela precisa de vários pixels.", "To see something, it needs several pixels."), ("Um carro de 4 m some num pixel de 10 m e aparece num de 0,5 m.", "A 4 m car vanishes in a 10 m pixel and shows up in a 0.5 m one.")],
              ("O que você quer ver precisa ocupar vários pixels.", "What you want to see must fill several pixels.")),
        codigo(("Junte blocos de **3 × 3** pixels pela média e veja a imagem de 10 m virar uma de 30 m.", "Merge blocks of **3 × 3** pixels by their mean and watch the 10 m image become a 30 m one."),
               '''import numpy as np

imagem = np.loadtxt("infravermelho.csv", delimiter=",")
bloco = ___
linhas, colunas = imagem.shape

# corta em blocos e tira a média de cada um || cuts into blocks and takes the mean of each
cortada = imagem.reshape(linhas // bloco, bloco, colunas // bloco, bloco)
grosso = cortada.___(axis=(1, 3))

print("«antes|before»:", imagem.size, "pixels  «depois|after»:", grosso.size)
print("«faixa antes|range before»:", imagem.min(), "–", imagem.max())
print("«faixa depois|range after»:", round(grosso.min(), 1), "–", round(grosso.max(), 1))
imprimir(grosso, nome="«Infravermelho a 30 m|Infrared at 30 m»")''',
               '''import numpy as np

imagem = np.loadtxt("infravermelho.csv", delimiter=",")
bloco = 3
linhas, colunas = imagem.shape

# corta em blocos e tira a média de cada um || cuts into blocks and takes the mean of each
cortada = imagem.reshape(linhas // bloco, bloco, colunas // bloco, bloco)
grosso = cortada.mean(axis=(1, 3))

print("«antes|before»:", imagem.size, "pixels  «depois|after»:", grosso.size)
print("«faixa antes|range before»:", imagem.min(), "–", imagem.max())
print("«faixa depois|range after»:", round(grosso.min(), 1), "–", round(grosso.max(), 1))
imprimir(grosso, nome="«Infravermelho a 30 m|Infrared at 30 m»")''',
               [('grosso.shape == (6, 8)', "Com blocos de 3 a imagem fica com 6 × 8 pixels.", "With blocks of 3 the image becomes 6 × 8 pixels."),
                ('_perto(grosso.mean(), imagem.mean(), .001)', "Cada bloco guarda a **média** dos nove pixels: `mean`.", "Each block stores the **mean** of its nine pixels: `mean`.")],
               [("Quantos pixels de 10 m cabem no lado de um de 30?", "How many 10 m pixels fit along the side of a 30 m one?"), ("3, e a conta é `mean`.", "3, and the operation is `mean`."), ("De 10 para 20 m: blocos de 2.", "From 10 to 20 m: blocks of 2.")],
               ("De 432 para 48 pixels. Os extremos sumiram: a média alisa tudo.", "From 432 to 48 pixels. The extremes are gone: averaging smooths everything."), pecas=["3", "30", "mean", "max"], **MAIS),
        escolha(("Uma imagem com pixel de 10 m não mostra nenhuma casa na beira do rio. Pode-se dizer que ninguém mora ali?", "An image with 10 m pixels shows no houses by the river. Can you say nobody lives there?"), [
            op("Não: casa pequena de madeira cabe dentro de um pixel e se mistura", "No: a small wooden house fits inside a pixel and blends in", "O satélite não viu. Isso é diferente de não existir.", "The satellite did not see it. That is not the same as it not being there.", True),
            op("Sim, o satélite veria", "Yes, the satellite would see it", "Uma casa de 6 × 6 m ocupa um terço do pixel. O resto é mata.", "A 6 × 6 m house takes a third of the pixel. The rest is forest."),
            op("Sim, se a imagem for recente: uma casa sempre aparece como um ponto claro", "Yes, if the image is recent: a house always shows up as a bright dot", "Imagem nova com pixel grande continua sem ver casa.", "A new image with big pixels still misses houses.")],
            [("Que tamanho tem a casa, e que tamanho tem o pixel?", "How big is the house, and how big is the pixel?"), ("O pixel guarda a média do que está dentro.", "The pixel stores the average of what is inside."), ("De um avião alto você não vê gente na praia, e a praia está cheia.", "From a high plane you see nobody on the beach, and the beach is full.")],
            ("Não ver não é prova de não existir.", "Not seeing it is not proof that it is not there.")),
    ], ("**Resolução** = chão dentro de um pixel. Menor que alguns pixels, a coisa some na média.", "**Resolution** = ground inside one pixel. Anything smaller than a few pixels vanishes in the average.")),

    licao(("A luz que ninguém vê", "The light nobody sees"), 6, [
        ideia(("Bandas", "Bands"), [
            ("O satélite fotografa em várias **bandas**, uma para cada faixa de luz. Folha viva absorve a luz vermelha para crescer e devolve muito **infravermelho**, que o nosso olho não enxerga.", "The satellite photographs in several **bands**, one for each range of light. Living leaves absorb red light to grow and send back plenty of **infrared**, which our eyes cannot see.")],
            termo=(("Banda", "Band"), ("Imagem de uma faixa de luz só: azul, verde, vermelho, infravermelho.", "An image of a single range of light: blue, green, red, infrared."))),
        ideia(("O índice de vegetação", "The vegetation index"), [
            ("O **NDVI** compara as duas bandas. Vai de -1 a 1: água fica abaixo de zero, solo exposto perto de 0,1 e mata fechada passa de 0,6.", "**NDVI** compares the two bands. It runs from -1 to 1: water falls below zero, bare soil sits near 0.1 and dense forest goes above 0.6.")], quem="iara",
            trecho=P("ndvi = (infravermelho - vermelho) / (infravermelho + vermelho)", "ndvi = (nir - red) / (nir + red)")),
    ], [
        numero(("Um pixel devolve **40%** do infravermelho e **10%** do vermelho. Qual é o NDVI?", "A pixel returns **40%** of infrared and **10%** of red. What is its NDVI?"), .6,
               [("Diferença em cima, soma embaixo.", "Difference on top, sum below."), ("30 ÷ 50.", "30 ÷ 50."), ("Com 30 e 20: 10 ÷ 50 = 0,2.", "With 30 and 20: 10 ÷ 50 = 0.2.")],
               ("(40 − 10) ÷ (40 + 10) = 0,6: vegetação densa.", "(40 − 10) ÷ (40 + 10) = 0.6: dense vegetation."), tol=.005, erros=[(-.6, "A ordem é infravermelho menos vermelho.", "The order is infrared minus red."), (4, "Você dividiu uma banda pela outra. O índice usa diferença sobre soma.", "You divided one band by the other. The index uses difference over sum.")]),
        codigo(("Calcule o índice para a imagem inteira de uma vez.", "Compute the index for the whole image at once."),
               LE + '''
ndvi = (infravermelho ___ vermelho) / (infravermelho ___ vermelho)

print("«menor|smallest»:", ndvi.min().round(2), "«maior|largest»:", ndvi.max().round(2))
print("«rio|river»:", ndvi[5, 1].round(2), "«mata|forest»:", ndvi[0, 0].round(2), "«roçado|clearing»:", ndvi[12, 5].round(2))
imprimir(ndvi, nome="NDVI")''',
               LE + '''
ndvi = (infravermelho - vermelho) / (infravermelho + vermelho)

print("«menor|smallest»:", ndvi.min().round(2), "«maior|largest»:", ndvi.max().round(2))
print("«rio|river»:", ndvi[5, 1].round(2), "«mata|forest»:", ndvi[0, 0].round(2), "«roçado|clearing»:", ndvi[12, 5].round(2))
imprimir(ndvi, nome="NDVI")''',
               [('ndvi.max() <= 1 and ndvi.min() >= -1', "O índice fica entre -1 e 1. Confira: diferença em cima, soma embaixo.", "The index stays between -1 and 1. Check: difference on top, sum below."),
                ('ndvi[0, 0] > .6 and ndvi[5, 1] < 0', "Mata deve ficar alta e rio, negativo. O infravermelho vem primeiro.", "Forest should be high and river negative. Infrared comes first.")],
               [("Que contas aparecem em cima e embaixo?", "Which operations are on top and below?"), ("Menos em cima, mais embaixo.", "Minus on top, plus below."), ("Índice de água: `(verde - infravermelho) / (verde + infravermelho)`.", "Water index: `(green - nir) / (green + nir)`.")],
               ("O rio, o roçado e a mata se separaram em um número só.", "River, clearing and forest now separate with a single number."), pecas=["-", "+", "*"], **MAIS),
        banca(("O que cada valor de NDVI **sugere**?", "What does each NDVI value **suggest**?"),
              {"tipo": "classificar", "categorias": [{"id": "a", "texto": P("Água", "Water")}, {"id": "s", "texto": P("Solo exposto", "Bare soil")}, {"id": "m", "texto": P("Mata fechada", "Dense forest")}], "itens": [
                  {"texto": P("-0,45", "-0.45"), "certa": "a", "fb": P("Negativo: devolve menos infravermelho que vermelho.", "Negative: it returns less infrared than red.")},
                  {"texto": P("0,81", "0.81"), "certa": "m", "fb": P("Muito infravermelho, pouco vermelho: folha viva.", "Lots of infrared, little red: living leaves.")},
                  {"texto": P("0,11", "0.11"), "certa": "s", "fb": P("Quase o mesmo nas duas bandas: terra.", "Almost the same in both bands: soil.")},
                  {"texto": P("0,77", "0.77"), "certa": "m", "fb": P("Acima de 0,6 a folhagem é densa.", "Above 0.6 the foliage is dense.")}]},
              [("O valor é negativo, perto de zero ou alto?", "Is the value negative, near zero or high?"), ("Água abaixo de zero, solo perto de 0,1, mata acima de 0,6.", "Water below zero, soil near 0.1, forest above 0.6."), ("Um pasto ralo costuma ficar entre 0,2 e 0,5.", "Thin pasture usually sits between 0.2 and 0.5.")],
              ("O índice sugere a cobertura. Quem confirma é a visita a campo.", "The index suggests the cover. A field visit confirms it.")),
    ], ("**NDVI = (infravermelho − vermelho) ÷ (infravermelho + vermelho).** Água < 0, solo ≈ 0,1, mata > 0,6.", "**NDVI = (infrared − red) ÷ (infrared + red).** Water < 0, soil ≈ 0.1, forest > 0.6.")),

    licao(("Onde passar a faca", "Where to cut"), 5, [
        ideia(("O corte transforma número em nome", "The cut turns number into name"), [
            ("Para dizer “isto é mata”, alguém escolhe um **corte**: acima dele é mata, abaixo não é. O pixel não sabe o que é. Quem deu o nome foi você.", "To say “this is forest”, someone picks a **cut**: above it is forest, below it is not. The pixel does not know what it is. You gave it the name.")],
            termo=(("Corte (limiar)", "Threshold"), ("Valor que separa duas classes. Mudar o corte muda a área encontrada.", "The value separating two classes. Changing it changes the area found."))),
        ideia(("Mostre quanto o corte pesa", "Show how much the cut matters"), [
            ("Teste dois ou três cortes vizinhos. Se a área quase não muda, sua conclusão é firme. Se muda muito, avise.", "Try two or three nearby cuts. If the area barely changes, your conclusion is solid. If it changes a lot, say so.")], quem="siri"),
    ], [
        banca(("Ache um corte que marque a **mata** e deixe de fora o capim da beira, que fica perto de 0,45, e o rio.", "Find a cut that marks the **forest** and leaves out the riverside grass, near 0.45, and the river."),
              {"tipo": "corte", "grade": RECORTE, "min": -.8, "max": .9, "passo": .05, "inicial": 0, "certo": [.55, .75], "rotulo": P("Corte do NDVI", "NDVI cut"), "classe": P("mata", "forest"),
               "descricao": P("Recorte de 12 por 10 pixels com o rio no meio, capim nas margens e mata em volta", "A 12 by 10 pixel crop with the river in the middle, grass on its banks and forest around"),
               "ok": P("Só a mata ficou marcada. De 0,55 a 0,75 o resultado é o mesmo: corte firme.", "Only the forest is marked. From 0.55 to 0.75 the result is the same: a solid cut."),
               "pouco": P("O capim da margem ainda está entrando como mata. Suba o corte.", "The riverside grass still counts as forest. Raise the cut."), "muito": P("Agora tem mata de verdade ficando de fora. Baixe um pouco.", "Now real forest is being left out. Lower it a little.")},
              [("O capim tem que ficar abaixo ou acima do corte?", "Must the grass be below or above the cut?"), ("Capim em 0,45 e mata em 0,8: passe a faca no meio.", "Grass at 0.45 and forest at 0.8: cut in between."), ("Para separar notas 4 e 8, qualquer corte entre 5 e 7 serve.", "To separate marks 4 and 8, any cut between 5 and 7 will do.")],
              ("Corte bom fica no vazio entre os dois grupos.", "A good cut sits in the gap between the two groups.")),
        codigo(("Conte a área de **água** e de **mata** e veja quanto a mata muda se o corte for 0,5 ou 0,7.", "Count the area of **water** and **forest** and see how much the forest changes with a cut of 0.5 or 0.7."),
               LE + '''ndvi = (infravermelho - vermelho) / (infravermelho + vermelho)
pixel_ha = 10 * 10 / 10000

agua = (ndvi < ___).sum() * pixel_ha
print("«água|water»:", round(agua, 2), "ha")
for corte in [0.5, 0.6, 0.7]:
    mata = (ndvi ___ corte).sum() * pixel_ha
    print("«corte|cut»", corte, "«mata|forest»", round(mata, 2), "ha")

imprimir((ndvi >= 0.6).astype(int), nome="«1 = classificado como mata|1 = classed as forest»")''',
               LE + '''ndvi = (infravermelho - vermelho) / (infravermelho + vermelho)
pixel_ha = 10 * 10 / 10000

agua = (ndvi < 0).sum() * pixel_ha
print("«água|water»:", round(agua, 2), "ha")
for corte in [0.5, 0.6, 0.7]:
    mata = (ndvi >= corte).sum() * pixel_ha
    print("«corte|cut»", corte, "«mata|forest»", round(mata, 2), "ha")

imprimir((ndvi >= 0.6).astype(int), nome="«1 = classificado como mata|1 = classed as forest»")''',
               [('_perto(agua, .57, .01)', "Água é o que fica abaixo de **zero**: 0,57 ha.", "Water is what falls below **zero**: 0.57 ha."),
                ('_perto(mata, 2.56, .01)', "Mata é o que fica **acima** do corte: 2,56 ha.", "Forest is what is **above** the cut: 2.56 ha.")],
               [("Água tem NDVI de que sinal?", "What sign is water's NDVI?"), ("`< 0` para água e `>=` para mata.", "`< 0` for water and `>=` for forest."), ("Solo: `((ndvi > 0) & (ndvi < 0.2)).sum()`.", "Soil: `((ndvi > 0) & (ndvi < 0.2)).sum()`.")],
               ("2,56 hectares com 0,6 e quase o mesmo nos cortes vizinhos.", "2.56 hectares at 0.6 and almost the same at nearby cuts."), pecas=["0", ">=", "<", "0.6"], **MAIS),
        escolha(("Com corte 0,4 a mata dá 340 ha; com 0,5, dá 210. O que escrever?", "With a cut of 0.4 the forest is 340 ha; with 0.5, it is 210. What should you write?"), [
            op("“Entre 210 e 340 ha, conforme o corte”, e explicar por quê", "“Between 210 and 340 ha, depending on the cut”, and explain why", "Quem lê sabe o tamanho da dúvida.", "Readers know how large the doubt is.", True),
            op("340 ha, que impressiona mais e ajuda a associação a ser ouvida", "340 ha, it is more impressive and helps the association to be heard", "Impressiona até alguém refazer a conta.", "Impressive until someone redoes the sum."),
            op("275 ha, a média", "275 ha, the average", "A média esconde a dúvida em vez de contar.", "The average hides the doubt instead of telling it.")],
            [("O resultado é firme ou depende de quem corta?", "Is the result solid, or does it depend on who cuts?"), ("Uma diferença de 130 ha merece aparecer.", "A 130 ha difference deserves to be shown."), ("“De 40 a 50 convidados” é melhor que “45,3 convidados”.", "“40 to 50 guests” is better than “45.3 guests”.")],
            ("Quando o corte pesa, publique a faixa.", "When the cut matters, publish the range.")),
    ], ("Classe nasce de um **corte** que você escolheu. Teste os vizinhos e diga o quanto muda.", "A class is born from a **cut** you chose. Test nearby ones and say how much it changes.")),
]

DESAFIO = licao(("O que mudou na mata?", "What changed in the forest?"), 12, [
    ideia(("Duas imagens, um ano", "Two images, one year"), [
        ("A associação da vila tem duas imagens do mesmo lugar, com um ano entre elas. Alguém já calculou: “perdemos 33 pixels de mata”. Só que na segunda imagem passava uma **nuvem**.", "The village association has two images of the same place, a year apart. Someone already worked it out: “we lost 33 pixels of forest”. But a **cloud** was passing in the second image."),
        ("Debaixo da nuvem o satélite não leu nada. Conte a perda **só onde as duas imagens enxergam**.", "Under the cloud the satellite read nothing. Count the loss **only where both images can see**.")], quem="iara",
        termo=(("Observado e inferido", "Observed and inferred"), ("Observado: o que o sensor mediu. Inferido: o que você concluiu a partir disso.", "Observed: what the sensor measured. Inferred: what you concluded from it."))),
], [
    codigo(("Calcule a mata perdida, em hectares, sem contar o que está debaixo da nuvem.", "Compute the forest lost, in hectares, without counting what lies under the cloud."),
           '''import numpy as np

def indice(quando):
    vermelho = np.loadtxt(f"vermelho_{quando}.csv", delimiter=",")
    infravermelho = np.loadtxt(f"infravermelho_{quando}.csv", delimiter=",")
    return (infravermelho - vermelho) / (infravermelho + vermelho)

antes, depois = indice("antes"), indice("depois")
corte = 0.6

nuvem = np.___(depois)
mata_antes = antes >= corte
mata_depois = depois >= corte
perda = mata_antes & ~mata_depois & ___

print("«conta apressada|hasty count»:", mata_antes.sum() - mata_depois.sum(), "pixels")
print("«debaixo da nuvem|under the cloud»:", nuvem.sum(), "pixels")
print("«perda observada|observed loss»:", perda.sum(), "pixels =", round(perda.sum() * ___ / 10000, 2), "ha")
imprimir(np.where(nuvem, np.nan, perda.astype(float)), tinta="«urucum|annatto»", nome="«1 = deixou de ser classificado como mata|1 = no longer classed as forest»")''',
           '''import numpy as np

def indice(quando):
    vermelho = np.loadtxt(f"vermelho_{quando}.csv", delimiter=",")
    infravermelho = np.loadtxt(f"infravermelho_{quando}.csv", delimiter=",")
    return (infravermelho - vermelho) / (infravermelho + vermelho)

antes, depois = indice("antes"), indice("depois")
corte = 0.6

nuvem = np.isnan(depois)
mata_antes = antes >= corte
mata_depois = depois >= corte
perda = mata_antes & ~mata_depois & ~nuvem

print("«conta apressada|hasty count»:", mata_antes.sum() - mata_depois.sum(), "pixels")
print("«debaixo da nuvem|under the cloud»:", nuvem.sum(), "pixels")
print("«perda observada|observed loss»:", perda.sum(), "pixels =", round(perda.sum() * 100 / 10000, 2), "ha")
imprimir(np.where(nuvem, np.nan, perda.astype(float)), tinta="«urucum|annatto»", nome="«1 = deixou de ser classificado como mata|1 = no longer classed as forest»")''',
           [('nuvem.sum() == 8', "A nuvem deixou 8 pixels sem leitura. Quem pergunta isso é `isnan`.", "The cloud left 8 pixels without a reading. `isnan` asks that."),
            ('perda.sum() != 8', "Você ficou só com a nuvem. O `~` quer dizer “não”: `~nuvem`.", "You kept only the cloud. `~` means “not”: `~cloud`."),
            ('perda.sum() == 25', "A perda observada tem 25 pixels.", "The observed loss is 25 pixels."),
            ('"0.25 ha" in _saida', "Um pixel de 10 m tem 100 m².", "A 10 m pixel is 100 m².")],
           [("O que o arquivo guarda onde havia nuvem?", "What does the file store where there was cloud?"), ("`isnan` acha os vazios, `~nuvem` deixa de fora, e o pixel tem `100` m².", "`isnan` finds the blanks, `~cloud` leaves them out, and a pixel is `100` m²."), ("Dias com leitura: `~np.isnan(chuva)`.", "Days with a reading: `~np.isnan(rain)`.")],
           ("25 pixels, 0,25 hectare. Os outros 8 eram nuvem.", "25 pixels, 0.25 hectare. The other 8 were cloud."), pacotes=NP, arquivos=DUAS, fonte=FONTE, painel={}, pecas=["isnan", "~nuvem", "nuvem", "100", "10"]),
    banca(("**Observado** na imagem ou **inferido** por quem olhou?", "**Observed** in the image or **inferred** by the viewer?"),
          {"tipo": "classificar", "categorias": [{"id": "o", "texto": P("Observado", "Observed")}, {"id": "i", "texto": P("Inferido", "Inferred")}], "itens": [
              {"texto": P("Em 25 pixels o NDVI caiu de cerca de 0,8 para cerca de 0,1", "In 25 pixels NDVI fell from about 0.8 to about 0.1"), "certa": "o", "fb": P("É o valor medido nas duas datas.", "It is the value measured on both dates.")},
              {"texto": P("A mata foi derrubada para plantar", "The forest was cleared for planting"), "certa": "i", "fb": P("A imagem mostra que mudou. Quem fez e para quê, não.", "The image shows it changed. Who did it and what for, it does not.")},
              {"texto": P("Oito pixels não tiveram leitura na segunda data", "Eight pixels had no reading on the second date"), "certa": "o", "fb": P("Está no arquivo: valores vazios.", "It is in the file: empty values.")},
              {"texto": P("Debaixo da nuvem a mata continua igual", "Under the cloud the forest is unchanged"), "certa": "i", "fb": P("Pode ser. Ninguém viu.", "Maybe. Nobody saw it.")}]},
          [("O sensor mediu isso, ou alguém concluiu?", "Did the sensor measure it, or did someone conclude it?"), ("Causa, intenção e o que está debaixo da nuvem são conclusões.", "Cause, intention and what is under the cloud are conclusions."), ("“O chão está molhado” se vê; “choveu” se deduz.", "“The ground is wet” is seen; “it rained” is deduced.")],
          ("Medir é uma coisa, explicar é outra. O relatório separa as duas.", "Measuring is one thing, explaining is another. The report separates them.")),
    escolha(("Qual frase entra no relatório da associação?", "Which sentence goes in the association's report?"), [
        op("“Entre as duas datas, 0,25 ha deixou de ser classificado como mata (NDVI ≥ 0,6, pixel de 10 m). Oito pixels sob nuvem ficaram sem avaliação. Recomenda-se visita ao local.”", "“Between the two dates, 0.25 ha stopped being classed as forest (NDVI ≥ 0.6, 10 m pixels). Eight pixels under cloud were not assessed. A site visit is recommended.”", "Área, corte, resolução, o que faltou e o próximo passo.", "Area, cut, resolution, what is missing and the next step.", True),
        op("“O satélite provou que o vizinho desmatou 0,25 ha entre as duas datas, e a associação já pode cobrar a multa com base nesta imagem.”", "“The satellite proved the neighbour cleared 0.25 ha between the two dates, and the association can demand a fine based on this image.”", "O satélite não identifica pessoas nem intenções.", "The satellite identifies neither people nor intentions."),
        op("“Perdemos 33 pixels de mata.”", "“We lost 33 pixels of forest.”", "Oito deles eram nuvem.", "Eight of them were cloud.")],
        [("A frase diz o corte e a resolução?", "Does the sentence state the cut and the resolution?"), ("E diz o que ficou sem avaliação?", "And does it say what was not assessed?"), ("“Das 30 fotos, 4 saíram escuras e não foram contadas.”", "“Of 30 photos, 4 came out dark and were not counted.”")],
        ("Relatório bom diz também o que não deu para ver.", "A good report also says what could not be seen.")),
], ("Compare só onde as duas datas enxergam. Escreva **observado** de um lado e **inferido** do outro.", "Compare only where both dates can see. Write **observed** on one side and **inferred** on the other."), quem="iara")
DESAFIO["entrega"] = P("A associação sabe o quanto mudou, o que a nuvem escondeu e onde ir conferir a pé.", "The association knows how much changed, what the cloud hid and where to go and check on foot.")
