"""a01 · O arquivo sem etiqueta: descobrir e provar o CRS de um arquivo."""
from .pecas import PJ, GP, P, escolha, escreva, ex, ideia, missao, numero, op

_S1 = '''def epsg_utm(lon, lat):
    zona = int((lon + 180) // 6) + 1
    return (31954 if lat >= 0 else 31960) + zona

print(epsg_utm(-43.2, -22.9))'''
_S2 = '''from pyproj import Geod, Transformer

def suspeitos_epsg(pontos, centro, raio_km, candidatos):
    geod, bons = Geod(ellps="GRS80"), []
    for epsg in candidatos:
        t = Transformer.from_crs(epsg, 4674, always_xy=True)
        perto = True
        for x, y in pontos:
            lon, lat = t.transform(x, y)
            if not (abs(lon) <= 180 and abs(lat) <= 90):
                perto = False
                break
            if geod.inv(lon, lat, centro[0], centro[1])[2] > raio_km * 1000:
                perto = False
                break
        if perto:
            bons.append(epsg)
    return bons

natal = (-35.2, -5.8)
print(suspeitos_epsg([(256381, 9358431), (250000, 9362000)], natal, 100, [4674, 3857, 31983, 31984, 31985]))'''
_S3 = '''import geopandas as gpd

def consertar(camada, certo_epsg):
    return camada.set_crs(certo_epsg, allow_override=True).to_crs(4674)

pontos = gpd.GeoDataFrame({"nome": ["poço"]}, geometry=gpd.points_from_xy([256381], [9358431]), crs=4326)
certo = consertar(pontos, 31985)
print(certo.crs, certo.geometry.iloc[0])
imprimir(certo, tinta="urucum", nome="«Poço|Well»")'''
_S4 = '''import geopandas as gpd
from pyproj import Geod

def arrumar(camada, centro, raio_km, candidatos):
    geod = Geod(ellps="GRS80")

    def serve(epsg):
        g = camada.set_crs(epsg, allow_override=True).to_crs(4674)
        for p in g.geometry:
            if not (abs(p.x) <= 180 and abs(p.y) <= 90):
                return None
            if geod.inv(p.x, p.y, centro[0], centro[1])[2] > raio_km * 1000:
                return None
        return g

    if camada.crs is not None:
        g = serve(camada.crs)
        if g is not None:
            return g
    bons = [g for g in (serve(c) for c in candidatos) if g is not None]
    return bons[0] if len(bons) == 1 else None

natal = (-35.2, -5.8)
pontos = gpd.GeoDataFrame({"nome": ["poço"]}, geometry=gpd.points_from_xy([256381], [9358431]))
certo = arrumar(pontos, natal, 100, [31983, 31984, 31985])
print(certo)
imprimir(certo, tinta="urucum", nome="«Poço|Well»")'''
_CAMADA = '''import geopandas as _g
from pyproj import Transformer as _T
def _faz(epsg, etiqueta, lugares):
    t = _T.from_crs(4674, epsg, always_xy=True)
    xy = [t.transform(*p) for p in lugares]
    return _g.GeoDataFrame({"nome": [f"p{i}" for i in range(len(xy))]}, geometry=_g.points_from_xy([a for a, _ in xy], [b for _, b in xy]), crs=etiqueta)
def _bate(r, lugares):
    return r is not None and r.crs is not None and r.crs.to_epsg() == 4674 and len(r) == len(lugares) and all(abs(p.x - a) < 1e-5 and abs(p.y - b) < 1e-5 for p, (a, b) in zip(r.geometry, lugares))
_NATAL = [(-35.2, -5.8), (-35.4, -5.6), (-35.6, -6.1)]
_ACRE = [(-67.8, -9.97), (-68.4, -10.1)]
_RORAIMA = [(-60.7, 2.82), (-61.1, 3.3)]
'''

MISSAO = missao(("O arquivo sem etiqueta", "The file with no label"), 45, "04",
    ("Descobrir o CRS de um arquivo que veio sem ele, ou com o errado, e provar a resposta.", "Work out the CRS of a file that came without one, or with the wrong one, and prove the answer."), [
    ideia(("Três caixas no porto", "Three crates at the port"), [
        ("Chegaram três arquivos com poços de água da mesma região. O primeiro veio sem CRS. O segundo diz `EPSG:4326`, mas guarda números como `256381, 9358431`. O terceiro está certo. Quem mandou já não trabalha lá.", "Three files arrived with water wells from the same region. The first came with no CRS. The second says `EPSG:4326`, but holds numbers like `256381, 9358431`. The third is right. Whoever sent them no longer works there."),
        ("No Mundo 04 você viu a diferença entre **etiquetar** (`set_crs`, que não mexe nos números) e **converter** (`to_crs`, que refaz a conta). Aqui a etiqueta certa é justamente o que falta, e você vai descobri-la com evidência.", "In World 04 you saw the difference between **labelling** (`set_crs`, which leaves the numbers alone) and **converting** (`to_crs`, which redoes the sum). Here the right label is exactly what is missing, and you will find it with evidence.")]),
    ideia(("Os números têm sotaque", "Numbers have an accent"), [
        ("O mesmo lugar, Natal, em cinco sistemas. O tamanho dos números já elimina quase todos os suspeitos.", "The same place, Natal, in five systems. The size of the numbers already rules out most suspects."),
        ("Em UTM o `x` fica entre uns 166 mil e 834 mil, e o `y` do hemisfério sul conta a partir de 10 milhões, no Equador, para baixo. Só que **toda zona usa a mesma faixa de números**: `256381` existe na zona 25, na 24, na 23. O número diz “sou UTM”. Ele não diz qual.", "In UTM, `x` runs from about 166 thousand to 834 thousand, and `y` in the southern hemisphere counts down from 10 million at the Equator. But **every zone uses the same range of numbers**: `256381` exists in zone 25, in 24, in 23. The number says “I am UTM”. It does not say which one.")], quem="siri",
        tabela={"legenda": P("Natal em cinco sistemas", "Natal in five systems"), "colunas": ["EPSG", "x", "y"], "linhas": [["4674", "-35.2", "-5.8"], ["31985", "256381", "9358431"], ["3857", "-3918446", "-646758"], ["5880", "7081782", "9324129"], ["ESRI:102033", "2723603", "2795364"]]}),
    ex(("A prova é o lugar", "The place is the proof"), [
        ("Para cada suspeito, finja que ele é o certo, converta para graus e pergunte: caiu onde devia? Você precisa de **um lugar conhecido**: a região do projeto, uma ponte, a sede do município.", "For each suspect, pretend it is the right one, convert to degrees and ask: did it land where it should? You need **one known place**: the project region, a bridge, the town seat."),
        ("No exemplo, só o 31985 cai perto de Natal. Os outros dois jogam o poço 660 km e 1.300 km para o oeste.", "In the example, only 31985 lands near Natal. The other two throw the well 660 km and 1,300 km to the west.")],
        '''from pyproj import Geod, Transformer

geod = Geod(ellps="GRS80")
for epsg in (31983, 31984, 31985):
    t = Transformer.from_crs(epsg, 4674, always_xy=True)
    lon, lat = t.transform(256381, 9358431)
    metros = geod.inv(lon, lat, -35.2, -5.8)[2]
    print(epsg, round(lon, 1), round(metros / 1000), "km")
# 31983 -47.2 1328 km
# 31984 -41.2 664 km
# 31985 -35.2 0 km''', quem="iara"),
    ideia(("Por que `4674` e não `4326`", "Why `4674` and not `4326`"), [
        ("O Brasil adota o **SIRGAS 2000**. Em graus, ele é o `4674`. A diferença para o WGS 84 (`4326`) é pequena demais para quase todo uso, e o pyproj trata os dois como iguais. Já o **SAD 69** (`4618`), comum em mapas antigos, fica a dezenas de metros: em Natal, uns 56 m.", "Brazil uses **SIRGAS 2000**. In degrees, that is `4674`. Its difference from WGS 84 (`4326`) is too small to matter in nearly every use, and pyproj treats the two as equal. **SAD 69** (`4618`), common in old maps, is tens of metres away: in Natal, about 56 m."),
        ("Cinquenta metros não aparecem num mapa do estado. Aparecem quando o poço cai no terreno do vizinho.", "Fifty metres do not show on a map of the state. They do when the well lands on the neighbour's plot.")], quem="iara",
        termo=(("Datum", "Datum"), ("O modelo da Terra e o ponto de partida que dão sentido a uma latitude. Trocar de datum muda o lugar, mesmo com os mesmos graus.", "The model of the Earth and the starting point that give a latitude its meaning. Changing datum changes the place, even with the same degrees."))),
], [
    numero(("Um poço fica na longitude **-51,2** e na latitude **-30**. A zona é `int((lon + 180) // 6) + 1`. Os códigos SIRGAS 2000 / UTM do sul são **31960 + zona**. Qual é o EPSG?", "A well sits at longitude **-51.2** and latitude **-30**. The zone is `int((lon + 180) // 6) + 1`. The southern SIRGAS 2000 / UTM codes are **31960 + zone**. What is the EPSG code?"), 31982,
           [("Quanto dá -51,2 + 180, dividido por 6?", "What is -51.2 + 180, divided by 6?"), ("128,8 ÷ 6 = 21,47. Corte as casas e some 1.", "128.8 ÷ 6 = 21.47. Drop the decimals and add 1."), ("Rio de Janeiro: -43,2 + 180 = 136,8; ÷ 6 = 22,8; zona 23; EPSG 31983.", "Rio de Janeiro: -43.2 + 180 = 136.8; ÷ 6 = 22.8; zone 23; EPSG 31983.")],
           ("Zona 22: `31982`.", "Zone 22: `31982`."), erros=[(31981, "Faltou somar 1: a primeira zona é a 1.", "You missed the plus 1: the first zone is number 1.")]),
    escreva("epsg_utm", ("Escreva `epsg_utm(lon, lat)`, que devolve o EPSG do SIRGAS 2000 / UTM do lugar. No sul é 31960 + zona. **No norte, 31954 + zona**: parte do Brasil fica acima do Equador.", "Write `utm_epsg(lon, lat)`, which returns the SIRGAS 2000 / UTM code for a place. In the south it is 31960 + zone. **In the north, 31954 + zone**: part of Brazil lies above the Equator."),
        '''def epsg_utm(lon, lat):
    # 1. a zona sai da longitude || 1. the zone comes from the longitude
    # 2. o hemisfério sai da latitude || 2. the hemisphere comes from the latitude
    pass

print(epsg_utm(-43.2, -22.9))''', _S1,
        [('_confere(epsg_utm, [(-43.2, -22.9), (-35.2, -5.8), (-67.8, -9.97)], _ref)', "No sul, some a zona a 31960. A zona é `int((lon + 180) // 6) + 1`.", "In the south, add the zone to 31960. The zone is `int((lon + 180) // 6) + 1`."),
         ('_confere(epsg_utm, [(-60.7, 2.82), (-51.07, 0.03), (-61.0, 4.5)], _ref)', "Boa Vista e Macapá ficam ao norte do Equador: lá é 31954 + zona.", "Boa Vista and Macapá are north of the Equator: there it is 31954 + zone."),
         ('_confere(epsg_utm, [(-48.0, -15), (-54.0, -10), (-47.99, -15)], _ref)', "Na divisa de zonas, a longitude -48 já é da zona 23.", "On the edge between zones, longitude -48 already belongs to zone 23.")],
        [("Que dado decide o hemisfério?", "Which value decides the hemisphere?"), ("Calcule `zona` e escolha entre 31954 e 31960 com `if lat >= 0`.", "Compute `zone` and pick between 31954 and 31960 with `if lat >= 0`."), ("WGS 84 usa 32600 + zona no norte e 32700 + zona no sul: `(32600 if lat >= 0 else 32700) + zona`.", "WGS 84 uses 32600 + zone in the north and 32700 + zone in the south: `(32600 if lat >= 0 else 32700) + zone`.")],
        ("Uma função de duas linhas para o país inteiro. A conta vale da zona 17 à 25 no sul e da 11 à 22 no norte. Fora daí o código segue outra série: a ilha da Trindade, na zona 26 Sul, é `5396`.", "A two-line function for the whole country. The sum holds from zone 17 to 25 in the south and 11 to 22 in the north. Beyond that the code follows another series: Trindade island, in zone 26 South, is `5396`."),
        provas='''def _ref(lon, lat):
    return (31954 if lat >= 0 else 31960) + int((lon + 180) // 6) + 1''',
        erradas=[([("// 6) + 1", "// 6)")], 1), ([("(31954 if lat >= 0 else 31960)", "31960")], 2), ("def epsg_utm(lon, lat):\n    return 31983", 1)],
        outras=['''import math
def epsg_utm(lon, lat):
    z = math.floor(lon / 6) + 31
    if lat < 0:
        return 31960 + z
    return 31954 + z'''], semMapa=True),
    escreva("suspeitos_epsg", ("Escreva `suspeitos_epsg(pontos, centro, raio_km, candidatos)`. `pontos` são pares `(x, y)`; `centro` é `(lon, lat)`. Devolva a **lista dos EPSG** em que **todos** os pontos caem a até `raio_km` do centro, na ordem dos candidatos.", "Write `suspect_codes(points, centre, radius_km, candidates)`. `points` are `(x, y)` pairs; `centre` is `(lon, lat)`. Return the **list of EPSG codes** in which **every** point lands within `radius_km` of the centre, in the order of the candidates."),
        '''from pyproj import Geod, Transformer

def suspeitos_epsg(pontos, centro, raio_km, candidatos):
    # para cada candidato: converta para 4674 e meça com o Geod || for each candidate: convert to 4674 and measure with Geod
    return []

natal = (-35.2, -5.8)
print(suspeitos_epsg([(256381, 9358431), (250000, 9362000)], natal, 100, [4674, 3857, 31983, 31984, 31985]))''', _S2,
        [('isinstance(suspeitos_epsg([(256381, 9358431)], (-35.2, -5.8), 100, [31985]), list)', "Devolva uma lista, mesmo com um candidato só.", "Return a list, even with a single candidate."),
         ('_confere(suspeitos_epsg, _casos[:3], _ref)', "Converta cada par do candidato para `4674` com `always_xy=True` e compare a distância do `Geod` com `raio_km * 1000`.", "Convert each pair from the candidate to `4674` with `always_xy=True` and compare the `Geod` distance with `radius_km * 1000`."),
         ('_confere(suspeitos_epsg, _casos[3:5], _ref)', "**Todos** os pontos precisam cair perto. Aqui o primeiro cai e outro não.", "**Every** point has to land nearby. Here the first one does and another does not."),
         ('_confere(suspeitos_epsg, _casos[5:], _ref)', "Com raio grande, mais de um candidato pode servir. Devolva todos.", "With a large radius more than one candidate may fit. Return them all.")],
        [("O que faz um candidato ser descartado?", "What rules a candidate out?"), ("Um `Transformer.from_crs(epsg, 4674, always_xy=True)` por candidato e `geod.inv(lon, lat, *centro)[2]`, que vem em metros. Conversão impossível devolve `inf`: descarte antes de medir.", "One `Transformer.from_crs(epsg, 4674, always_xy=True)` per candidate and `geod.inv(lon, lat, *centre)[2]`, which comes in metres. An impossible conversion returns `inf`: discard it before measuring."), ("`all(distancia(p) < limite for p in pontos)` só é verdade se nenhum ponto escapa.", "`all(distance(p) < limit for p in points)` is only true if no point escapes.")],
        ("Você trocou o palpite por um teste que elimina suspeitos.", "You swapped a guess for a test that rules out suspects."),
        provas='''import math as _m
from pyproj import Geod as _G, Transformer as _T
def _ref(pontos, centro, raio_km, candidatos):
    def _ok(e):
        t = _T.from_crs(e, 4674, always_xy=True)
        for x, y in pontos:
            lo, la = t.transform(x, y)
            if not (abs(lo) <= 180 and abs(la) <= 90) or _G(ellps="GRS80").inv(lo, la, *centro)[2] > raio_km * 1000:
                return False
        return True
    return [e for e in candidatos if _ok(e)]
_t = _T.from_crs(4674, 31979, always_xy=True)
_casos = [([(256381, 9358431), (250000, 9362000)], (-35.2, -5.8), 100, [4674, 3857, 31983, 31984, 31985]),
          ([_t.transform(-67.8, -9.97)], (-67.8, -10), 80, [31978, 31979, 31980, 5880]),
          ([(-43.2, -22.9)], (-43.2, -22.9), 50, [31983, 3857, 4674]),
          ([(256381, 9358431), (756381, 9358431)], (-35.2, -5.8), 100, [31984, 31985]),
          ([(256381, 9358431), (256381, 8358431)], (-35.2, -5.8), 300, [31985]),
          ([(256381, 9358431)], (-38.2, -5.8), 400, [31983, 31984, 31985])]''',
        erradas=[([("raio_km * 1000", "raio_km")], 2), ([("for x, y in pontos", "for x, y in pontos[:1]")], 3), ([(", always_xy=True", "")], 2), ([("return bons", "return bons[:1]")], 4)],
        pacotes=PJ, semMapa=True),
    escreva("consertar", ("O segundo arquivo diz 4326, mas os números são de UTM 25 Sul. Escreva `consertar(camada, certo_epsg)`: devolva a camada em **`4674`**, no lugar certo, com todas as linhas e colunas. Tem que funcionar também quando a etiqueta falta.", "The second file says 4326, but its numbers are UTM 25 South. Write `repair(layer, right_epsg)`: return the layer in **`4674`**, in the right place, with every row and column. It must also work when the label is missing."),
        '''import geopandas as gpd

def consertar(camada, certo_epsg):
    return camada

pontos = gpd.GeoDataFrame({"nome": ["poço"]}, geometry=gpd.points_from_xy([256381], [9358431]), crs=4326)
certo = consertar(pontos, 31985)
print(certo.crs, certo.geometry.iloc[0])
imprimir(certo, tinta="urucum", nome="«Poço|Well»")''', _S3,
        [('_r1 is not None and _r1.crs is not None and _r1.crs.to_epsg() == 4674', "O resultado tem que sair em `4674`.", "The result must come out in `4674`."),
         ('_bate(_r1, _NATAL)', "O ponto não caiu em Natal. Primeiro troque a **etiqueta** (`set_crs` com `allow_override=True`), depois **converta**.", "The point did not land in Natal. First change the **label** (`set_crs` with `allow_override=True`), then **convert**."),
         ('_bate(consertar(_faz(31979, None, _ACRE), 31979), _ACRE)', "Sem etiqueta nenhuma, a função também precisa funcionar.", "With no label at all, the function must work too."),
         ('"nome" in _r1.columns and _c1.crs.to_epsg() == 4326', "Devolva uma camada nova e não estrague a que recebeu.", "Return a new layer and do not spoil the one you were given.")],
        [("Os números estão errados, ou só a etiqueta?", "Are the numbers wrong, or only the label?"), ("Encadeie dois passos: `set_crs(..., allow_override=True)` e `to_crs(4674)`.", "Chain two steps: `set_crs(..., allow_override=True)` and `to_crs(4674)`."), ("Um pote de sal com rótulo de açúcar: troque o rótulo primeiro, só depois use na receita.", "A salt jar labelled sugar: change the label first, and only then use it in the recipe.")],
        ("Etiqueta primeiro, conversão depois. Na ordem contrária, o erro vira número com cara de certo.", "Label first, conversion second. The other way round, the mistake turns into numbers that look right."),
        provas=_CAMADA + '''_c1 = _faz(31985, 4326, _NATAL)
_r1 = consertar(_c1, 31985)''',
        erradas=[([(".set_crs(certo_epsg, allow_override=True).to_crs(4674)", ".set_crs(4674, allow_override=True)")], 2), ([(", allow_override=True).to_crs(4674)", ", allow_override=True)")], 1)],
        pacotes=GP),
    escreva("arrumar", ("Agora sem ajuda. Escreva `arrumar(camada, centro, raio_km, candidatos)`. Se a etiqueta atual já põe todos os pontos perto do centro, use-a. Senão, teste os candidatos. Devolva a camada em `4674` quando sobrar **exatamente um**, e **`None`** quando nenhum ou mais de um servir: na dúvida, a função não chuta.", "Now without help. Write `tidy_up(layer, centre, radius_km, candidates)`. If the current label already puts every point near the centre, use it. Otherwise, test the candidates. Return the layer in `4674` when **exactly one** is left, and **`None`** when none or more than one fits: when in doubt, the function does not guess."),
        '''import geopandas as gpd
from pyproj import Geod

def arrumar(camada, centro, raio_km, candidatos):
    return None

natal = (-35.2, -5.8)
pontos = gpd.GeoDataFrame({"nome": ["poço"]}, geometry=gpd.points_from_xy([256381], [9358431]))
certo = arrumar(pontos, natal, 100, [31983, 31984, 31985])
print(certo)
if certo is not None:
    imprimir(certo, tinta="urucum", nome="«Poço|Well»")''', _S4,
        [('_bate(arrumar(_faz(31985, None, _NATAL), _N, 100, _UTM), _NATAL)', "Camada sem CRS: teste cada candidato e devolva a que caiu perto do centro, em `4674`.", "Layer with no CRS: test each candidate and return the one that landed near the centre, in `4674`."),
         ('_bate(arrumar(_faz(31985, 4326, _NATAL), _N, 100, _UTM), _NATAL)', "Etiqueta errada: os pontos não caem no lugar com ela, então os candidatos entram em cena.", "Wrong label: the points do not land in place with it, so the candidates come into play."),
         ('_bate(arrumar(_faz(5880, 5880, _NATAL), _N, 100, _UTM), _NATAL)', "A etiqueta já estava certa, e ela nem está na lista de candidatos. Teste-a antes.", "The label was already right, and it is not even on the candidate list. Test it first."),
         ('_bate(arrumar(_faz(31974, None, _RORAIMA), (-60.7, 2.8), 120, [31980, 31974, 31985]), _RORAIMA)', "Falhou em Roraima, ao norte do Equador.", "It failed in Roraima, north of the Equator."),
         ('arrumar(_faz(31985, None, _NATAL), _N, 1000, _UTM) is None', "Com 1.000 km de raio, dois candidatos servem. Escolher um deles é chute: devolva `None`.", "With a 1,000 km radius, two candidates fit. Picking one is a guess: return `None`."),
         ('arrumar(_faz(31979, None, _ACRE), _N, 100, _UTM) is None', "Nenhum candidato serve aqui: devolva `None`.", "No candidate fits here: return `None`.")],
        [("Quais são os três finais possíveis para um arquivo?", "What are the three possible endings for a file?"), ("Faça uma função interna `serve(epsg)` que devolve a camada convertida ou `None`. Use-a para a etiqueta atual e para cada candidato.", "Make an inner function `fits(epsg)` that returns the converted layer or `None`. Use it for the current label and for each candidate."), ("Reconhecer uma mala na esteira: se só uma combina com a descrição, é ela; se duas combinam, abra a etiqueta em vez de sortear.", "Finding a suitcase on the belt: if only one matches the description, that is it; if two do, check the tag instead of tossing a coin.")],
        ("Sua função sabe dizer “não sei”. É o que separa uma ferramenta séria de um palpite automático.", "Your function can say “I don't know”. That is what separates a serious tool from an automatic guess."),
        provas=_CAMADA + '''_N = (-35.2, -5.8)
_UTM = [31983, 31984, 31985]''',
        erradas=[([("len(bons) == 1", "bons")], 5), ([("    if camada.crs is not None:\n        g = serve(camada.crs)\n        if g is not None:\n            return g\n", "")], 3), ([("raio_km * 1000", "raio_km")], 1)],
        pacotes=GP),
    escolha(("Você achou um único candidato que cai na região. O que escreve no relatório?", "You found a single candidate that lands in the region. What do you write in the report?"), [
        op("“CRS não informado; inferido como 31985 porque os 3 poços caem a menos de 60 km de Natal. A confirmar com a fonte.”", "“CRS not provided; inferred as 31985 because the 3 wells land within 60 km of Natal. To be confirmed with the source.”", "Diz que é inferência, qual foi o teste e o que falta.", "It says this is an inference, which test was used and what is missing.", True),
        op("“CRS do arquivo: 31985, conferido por programa com todos os pontos na região esperada e nenhuma divergência encontrada.”", "“File CRS: 31985, checked by program with every point in the expected region and no mismatch found.”", "O arquivo não dizia isso. Um SAD 69 na mesma zona também cairia na região, uns 56 m ao lado.", "The file did not say so. SAD 69 in the same zone would also land in the region, some 56 m away."),
        op("“O CRS estava errado e foi corrigido para o padrão brasileiro, conforme a prática usual em dados oficiais do país.”", "“The CRS was wrong and was corrected to the Brazilian standard, following usual practice for the country's official data.”", "Padrão não é evidência. Diga qual código e como chegou nele.", "A standard is not evidence. State which code and how you got to it.")],
        [("O seu teste separa SIRGAS 2000 de SAD 69?", "Does your test tell SIRGAS 2000 from SAD 69?"), ("Procure a frase que conta o que não foi provado.", "Look for the sentence that says what was not proved."), ("“Autoria atribuída, pela assinatura” é mais honesto que “autor: Fulano”.", "“Attributed, based on the signature” is more honest than “author: So-and-so”.")],
        ("Inferência se declara, com o teste e o limite dele.", "An inference gets declared, with its test and its limits.")),
], ("Sem CRS, **teste cada suspeito contra um lugar conhecido**. Etiqueta errada se troca com `set_crs`; só depois vem `to_crs`. Se dois servem, a resposta é “não sei”.", "With no CRS, **test each suspect against a known place**. A wrong label is replaced with `set_crs`; only then comes `to_crs`. If two fit, the answer is “I don't know”."), quem="siri")
