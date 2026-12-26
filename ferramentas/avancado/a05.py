"""a05 · Metade do bairro está na várzea: repartir gente por área, por casa e pelo abrigo mais próximo."""
from .pecas import GP, P, escolha, escreva, ex, ideia, missao, numero, op

_BASE = '''import geopandas as gpd
from shapely.geometry import Point, box

bairros = gpd.GeoDataFrame({"bairro": ["Cais", "Alto"], "pessoas": [900, 400]}, geometry=[box(0, 0, 300, 300), box(300, 0, 500, 300)], crs=31985)
varzea = box(0, 0, 500, 100)
'''
_S1 = _BASE + '''
def repartir(bairros, varzea):
    dentro = bairros.geometry.intersection(varzea).area / bairros.geometry.area
    return float((bairros["pessoas"] * dentro).sum())

print(repartir(bairros, varzea))'''
_S2 = '''import geopandas as gpd
from shapely.geometry import box

bairros = gpd.GeoDataFrame({"bairro": ["Cais", "Alto"], "pessoas": [900, 400]}, geometry=[box(0, 0, 300, 300), box(300, 0, 500, 300)], crs=31985)
setores = gpd.GeoDataFrame({"setor": ["1", "2"]}, geometry=[box(0, 0, 400, 300), box(400, 0, 500, 300)], crs=31985)

def passar(bairros, setores):
    r = []
    for forma in setores.geometry:
        parte = bairros.geometry.intersection(forma).area / bairros.geometry.area
        r.append(float((bairros["pessoas"] * parte).sum()))
    return r

novo = passar(bairros, setores)
print(novo, sum(novo))'''
_S3 = _BASE + '''casas = gpd.GeoDataFrame(geometry=[Point(50, 50), Point(100, 200), Point(150, 250), Point(200, 220), Point(250, 150)], crs=31985)

def repartir_casas(bairros, casas, varzea):
    total = 0
    for forma, pessoas in zip(bairros.geometry, bairros["pessoas"]):
        daqui = casas[casas.within(forma)]
        if len(daqui):
            parte = daqui.within(varzea).mean()
        else:
            parte = forma.intersection(varzea).area / forma.area
        total += pessoas * parte
    return float(total)

print(repartir_casas(bairros, casas, varzea))'''
_BASE4 = _BASE + '''casas = gpd.GeoDataFrame(geometry=[Point(20, 50), Point(120, 60), Point(280, 90), Point(200, 220), Point(350, 50), Point(450, 200)], crs=31985)
abrigos = gpd.GeoDataFrame({"nome": ["«Igreja|Church»", "«Escola|School»", "«Cais|Quay»"]}, geometry=[Point(100, 250), Point(400, 250), Point(150, 40)], crs=31985).to_crs(4674)
'''
_FIM4 = '''
print(plano_abrigos(bairros, casas, varzea, abrigos))'''
_S4 = _BASE4 + '''
def plano_abrigos(bairros, casas, varzea, abrigos):
    abrigos = abrigos.to_crs(bairros.crs)
    secos = abrigos[~abrigos.intersects(varzea)]
    r = {nome: 0.0 for nome in secos["nome"]}
    for forma, pessoas in zip(bairros.geometry, bairros["pessoas"]):
        daqui = casas[casas.within(forma)]
        for casa in daqui.geometry[daqui.within(varzea)]:
            perto = secos.distance(casa).idxmin()
            r[secos["nome"][perto]] += pessoas / len(daqui)
    return r
''' + _FIM4
_ALT4 = _BASE4 + '''
def plano_abrigos(bairros, casas, varzea, abrigos):
    a = abrigos.to_crs(bairros.crs)
    a = a[~a.within(varzea)].reset_index(drop=True)
    c = gpd.sjoin(casas[["geometry"]], bairros, predicate="within").drop(columns="index_right")
    c["peso"] = c["pessoas"] / c.groupby("bairro")["pessoas"].transform("size")
    c = gpd.sjoin_nearest(c[c.within(varzea)], a[["nome", "geometry"]])
    return {n: float(c.loc[c["nome"] == n, "peso"].sum()) for n in a["nome"]}
''' + _FIM4

MISSAO = missao(("Metade do bairro está na várzea", "Half the district is on the floodplain"), 50, "06",
    ("Estimar quanta gente mora numa área que não respeita os limites do censo, e para onde ela vai.", "Estimate how many people live in an area that ignores census boundaries, and where they will go."), [
    ideia(("A enchente não lê o mapa do censo", "The flood does not read the census map"), [
        ("O rio subiu, e a Defesa Civil quer saber quantas pessoas estão na várzea. A população vem por bairro. A mancha da água corta os bairros ao meio.", "The river has risen, and Civil Defence wants to know how many people are on the floodplain. Population comes by district. The water cuts the districts in half."),
        ("Juntar por \"toca\" conta o bairro inteiro. Juntar por \"está dentro\" não conta ninguém. A resposta está no meio, e depende de **como** a gente está espalhada.", "Joining by \"touches\" counts the whole district. Joining by \"is within\" counts nobody. The answer lies in between, and depends on **how** people are spread.")]),
    ex(("Repartir pela área", "Share out by area"), [
        ("A primeira hipótese: as pessoas estão espalhadas por igual. Se um quarto do chão alaga, um quarto da população entra na conta. Chama-se **ponderação por área**.", "The first assumption: people are spread evenly. If a quarter of the ground floods, a quarter of the population counts. This is called **areal weighting**."),
        ("O peso é a área do pedaço dividida pela área do bairro **inteiro**. Dividir pela área da várzea é o engano mais comum.", "The weight is the area of the piece divided by the area of the **whole** district. Dividing by the area of the floodplain is the most common slip.")],
        '''from shapely.geometry import box

bairro, pessoas = box(0, 0, 400, 200), 1200
varzea = box(300, 0, 900, 200)

parte = bairro.intersection(varzea).area / bairro.area
print(parte)             # 0.25
print(pessoas * parte)   # 300.0''', quem="iara",
        termo=(("Ponderação por área", "Areal weighting"), ("Repartir um total entre pedaços na proporção da área de cada um. Vale quando a coisa medida está espalhada por igual.", "Sharing a total between pieces in proportion to the area of each. It holds when what you measure is evenly spread."))),
    ideia(("O total precisa sobreviver", "The total must survive"), [
        ("Toda vez que você passa um total de uma divisão para outra, some antes e depois. Se os setores novos cobrem os bairros inteiros, a soma tem de ser **a mesma**. Se sobrou ou faltou gente, há sobreposição, fresta ou erro de peso.", "Every time you move a total from one set of areas to another, add up before and after. If the new sectors cover the whole districts, the sum has to be **the same**. If people are left over or missing, there is an overlap, a gap or a wrong weight."),
        ("Isso vale para **totais**. Taxa e densidade não se somam: refaça a divisão com os totais já repartidos.", "This holds for **totals**. Rates and densities do not add up: divide again using the totals already shared out.")], quem="iara"),
    ideia(("Melhor que área: onde há casa", "Better than area: where the homes are"), [
        ("Ninguém mora no campo de futebol. Se você tem os pontos das casas, reparta por eles: 5 casas no bairro, 1 na água, um quinto das pessoas. É a ideia do mapa **dasimétrico**, que usa uma informação extra para dizer onde a população pode estar.", "Nobody lives on the football pitch. If you have the points of the homes, share by them: 5 homes in the district, 1 in the water, a fifth of the people. This is the idea of a **dasymetric** map, which uses extra information to say where the population can be."),
        ("E quando o bairro não tem nenhuma casa mapeada? Dividir por zero não é resposta. Volte à área e **anote** que ali a conta é mais fraca.", "And when the district has no mapped home at all? Dividing by zero is no answer. Fall back on area and **note** that the estimate is weaker there.")], quem="siri"),
], [
    numero(("O bairro A tem 900 pessoas e 20% da área na várzea. O bairro B tem 400 pessoas e 75% da área na várzea. Pela ponderação por área, quantas pessoas estão na várzea?", "District A has 900 people and 20% of its area on the floodplain. District B has 400 people and 75% of its area on the floodplain. By areal weighting, how many people are on the floodplain?"), 480,
           [("Faça um bairro de cada vez.", "Do one district at a time."), ("Pessoas × parte alagada, e depois some.", "People × flooded share, then add."), ("No bairro do exemplo: 1.200 × 0,25 = 300.", "In the example's district: 1,200 × 0.25 = 300.")],
           ("900 × 0,20 = 180 e 400 × 0,75 = 300. No total, 480.", "900 × 0.20 = 180 and 400 × 0.75 = 300. In total, 480."), erros=[(1300, "1.300 é a população inteira. Só uma parte da área alaga.", "1,300 is the whole population. Only part of the area floods."), (617.5, "617,5 usa a média das porcentagens. Cada bairro tem o seu tamanho, e a conta é por bairro.", "617.5 uses the average of the percentages. Each district has its own size, so work district by district.")]),
    escreva("repartir", ("Escreva `repartir(bairros, varzea)`: o total de pessoas na várzea, pela área. `bairros` é uma camada em metros com a coluna `pessoas`, e `varzea` é uma geometria só.", "Write `share_out(districts, floodplain)`: the total number of people on the floodplain, by area. `districts` is a layer in metres with a `people` column, and `floodplain` is a single geometry."),
        _BASE + '''
def repartir(bairros, varzea):
    return float(bairros["pessoas"][bairros.intersects(varzea)].sum())

print(repartir(bairros, varzea))''', _S1,
        [('_perto(repartir(_b1, _v1), 1300 / 3, 1e-6)', "No exemplo, a várzea cobre um terço de cada bairro: dá 433,3. Multiplique as pessoas pela parte alagada.", "In the example, the floodplain covers a third of each district: that gives 433.3. Multiply the people by the flooded share."),
         ('_perto(repartir(_b2, _v2), 100 + 150, 1e-6)', "Com bairros de tamanhos diferentes o peso falhou. Divida pela área do **próprio** bairro.", "With districts of different sizes the weight failed. Divide by the area of the district **itself**."),
         ('repartir(_b1, _longe) == 0', "Quando a água não toca nenhum bairro, a resposta é 0.", "When the water touches no district, the answer is 0.")],
        [("O código de agora conta o bairro inteiro. Que fração dele deveria contar?", "The current code counts the whole district. What fraction of it should count?"), ("`bairros.geometry.intersection(varzea).area` dá uma área por bairro. Divida por `bairros.geometry.area`.", "`districts.geometry.intersection(floodplain).area` gives one area per district. Divide by `districts.geometry.area`."), ("Uma pizza de 8 fatias, 3 no prato: 3/8 da pizza. O divisor é a pizza, e não o prato.", "A pizza with 8 slices, 3 on the plate: 3/8 of the pizza. The divisor is the pizza, not the plate.")],
        ("433 pessoas, e não 1.300.", "433 people, not 1,300."),
        provas='''import geopandas as _g
from shapely.geometry import box as _x
from shapely.ops import unary_union as _un
_f = lambda ps, gs: _g.GeoDataFrame({"pessoas": ps, "bairro": [str(i) for i in range(len(ps))]}, geometry=gs, crs=31985)
_b1, _v1 = _f([900, 400], [_x(0, 0, 300, 300), _x(300, 0, 500, 300)]), _x(0, 0, 500, 100)
_b2, _v2, _longe = _f([1000, 200, 70], [_x(0, 0, 100, 100), _x(100, 0, 140, 100), _x(500, 500, 600, 600)]), _un([_x(0, 0, 10, 100), _x(100, 0, 130, 100)]), _x(9000, 0, 9001, 1)''',
        erradas=[([("/ bairros.geometry.area", "/ varzea.area")], 1), ([("/ bairros.geometry.area", "/ bairros.geometry.area.mean()")], 1), ([("/ bairros.geometry.area", "/ bairros.geometry.area.sum()")], 1)], pacotes=GP, semMapa=True),
    escreva("passar", ("A prefeitura trocou a divisão. Escreva `passar(bairros, setores)`: uma lista com a população de cada setor, na ordem dos setores. Os setores cobrem os bairros, então a soma precisa continuar 1.300.", "The council has redrawn the map. Write `carry_over(districts, sectors)`: a list with the population of each sector, in the order of the sectors. The sectors cover the districts, so the sum must still be 1,300."),
        '''import geopandas as gpd
from shapely.geometry import box

bairros = gpd.GeoDataFrame({"bairro": ["Cais", "Alto"], "pessoas": [900, 400]}, geometry=[box(0, 0, 300, 300), box(300, 0, 500, 300)], crs=31985)
setores = gpd.GeoDataFrame({"setor": ["1", "2"]}, geometry=[box(0, 0, 400, 300), box(400, 0, 500, 300)], crs=31985)

def passar(bairros, setores):
    return [0 for forma in setores.geometry]

novo = passar(bairros, setores)
print(novo, sum(novo))''', _S2,
        [('_igual(list(passar(_b1, _s1)), [1100, 200])', "O esperado é `[1100, 200]`: o setor 1 leva o Cais inteiro e metade do Alto.", "The expected result is `[1100, 200]`: sector 1 takes all of Cais and half of Alto."),
         ('_perto(sum(passar(_b2, _s2)), 1270, 1e-9)', "Numa divisão em 12 setores o total mudou. Cada pessoa entra uma vez só.", "With 12 sectors the total changed. Each person counts only once."),
         ('_igual([float(x) for x in passar(_b2, _s2)], _r2, 1e-6)', "O total bate, mas a repartição entre os setores não. O divisor é a área do bairro de **origem**.", "The total matches, but the split between sectors does not. The divisor is the area of the **source** district.")],
        [("Cada setor é uma \"várzea\" diferente. O que você já tem pronto?", "Each sector is a different \"floodplain\". What have you already built?"), ("Um laço nos setores, com a conta do exercício anterior dentro.", "A loop over the sectors, with the sum from the previous exercise inside."), ("Repartir a conta do bar por mesa: para cada mesa, some a parte de cada prato que foi para lá.", "Splitting a bill by table: for each table, add the share of each dish that went there.")],
        ("A soma continua 1.300. Esse é o teste que se mostra ao chefe.", "The sum is still 1,300. That is the test to show your boss."),
        provas='''import geopandas as _g
from shapely.geometry import box as _x
_f = lambda ps, gs: _g.GeoDataFrame({"pessoas": ps, "bairro": [str(i) for i in range(len(ps))]}, geometry=gs, crs=31985)
_b1 = _f([900, 400], [_x(0, 0, 300, 300), _x(300, 0, 500, 300)])
_s1 = _g.GeoDataFrame({"setor": ["1", "2"]}, geometry=[_x(0, 0, 400, 300), _x(400, 0, 500, 300)], crs=31985)
_c2 = [(0, 0, 100, 100), (100, 0, 140, 100), (0, 100, 140, 160)]
_p2 = [1000, 200, 70]
_b2 = _f(_p2, [_x(*c) for c in _c2])
_k2 = [(i * 35, j * 55, i * 35 + 35, j * 55 + 55) for j in range(3) for i in range(4)]
_s2 = _g.GeoDataFrame({"setor": [str(i) for i in range(12)]}, geometry=[_x(*c) for c in _k2], crs=31985)
_r2 = [sum(p * max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1])) / ((a[2] - a[0]) * (a[3] - a[1])) for a, p in zip(_c2, _p2)) for b in _k2]''',
        erradas=[([("/ bairros.geometry.area", "/ forma.area")], 1), ('''def passar(bairros, setores):
    a = setores.geometry.area
    return [float(bairros["pessoas"].sum() * x / a.sum()) for x in a]''', 1)],
        outras=['''import geopandas as gpd
def passar(bairros, setores):
    b = bairros.assign(area_total=bairros.area)
    s = setores.assign(ordem=range(len(setores)))
    o = gpd.overlay(b, s, how="intersection")
    o["parcial"] = o["pessoas"] * o.area / o["area_total"]
    return o.groupby("ordem")["parcial"].sum().reindex(range(len(setores)), fill_value=0).tolist()'''], pacotes=GP, semMapa=True),
    escreva("repartir_casas", ("Escreva `repartir_casas(bairros, casas, varzea)`: em cada bairro, reparta as pessoas pela fração das **casas** que está na várzea. Bairro sem casa mapeada volta a usar a área.", "Write `share_by_homes(districts, homes, floodplain)`: in each district, share the people by the fraction of **homes** on the floodplain. A district with no mapped home falls back on area."),
        _BASE + '''casas = gpd.GeoDataFrame(geometry=[Point(50, 50), Point(100, 200), Point(150, 250), Point(200, 220), Point(250, 150)], crs=31985)

def repartir_casas(bairros, casas, varzea):
    return 0

print(repartir_casas(bairros, casas, varzea))''', _S3,
        [('_perto(repartir_casas(_b1, _c1, _v1), 180, 1e-6)', "No bairro com 900 pessoas, 1 de cada 5 casas está na várzea: 180 pessoas.", "In the district with 900 people, 1 in 5 homes is on the floodplain: 180 people."),
         ('_perto(repartir_casas(_b2, _c1, _v1), 180 + 400 / 3, 1e-6)', "Um bairro sem casa mapeada sumiu ou quebrou a conta. Ali, use a parte da área.", "A district with no mapped home vanished or broke the sum. Use the share of the area there."),
         ('_perto(repartir_casas(_b2, _c3, _v1), 600 + 0, 1e-6)', "Falhou com outra distribuição de casas. A fração é por bairro, e não geral.", "It failed with another spread of homes. The fraction is per district, not overall.")],
        [("Quantas casas há em cada bairro, e quantas delas na água?", "How many homes are in each district, and how many of them in the water?"), ("Um laço nos bairros: `casas[casas.within(forma)]`, e depois `.within(varzea).mean()`. Trate o caso vazio com `if`.", "A loop over the districts: `homes[homes.within(shape)]`, then `.within(floodplain).mean()`. Handle the empty case with `if`."), ("A média de verdadeiro e falso é uma fração: `[True, False, False, False]` tem média 0,25.", "The mean of true and false is a fraction: `[True, False, False, False]` has mean 0.25.")],
        ("A mesma água, outra resposta: 313 em vez de 433. A hipótese sobre onde a gente mora mudou.", "Same water, another answer: 313 instead of 433. The assumption about where people live has changed."),
        provas='''import geopandas as _g
from shapely.geometry import box as _x, Point as _P
_f = lambda ps, gs: _g.GeoDataFrame({"pessoas": ps, "bairro": [str(i) for i in range(len(ps))]}, geometry=gs, crs=31985)
_pt = lambda ps: _g.GeoDataFrame(geometry=[_P(*p) for p in ps], crs=31985)
_v1 = _x(0, 0, 500, 100)
_b1 = _f([900], [_x(0, 0, 300, 300)])
_b2 = _f([900, 400], [_x(0, 0, 300, 300), _x(300, 0, 500, 300)])
_c1 = _pt([(50, 50), (100, 200), (150, 250), (200, 220), (250, 150)])
_c3 = _pt([(50, 50), (60, 50), (150, 250), (350, 220), (450, 150), (460, 150), (470, 150)])''',
        erradas=[([("parte = forma.intersection(varzea).area / forma.area", "parte = 0")], 2), ([("daqui.within(varzea).mean()", "casas.within(varzea).mean()")], 3)], pacotes=GP, semMapa=True),
    escolha(("Pela área, 433 pessoas estão na várzea. Pelas casas, 313. Qual número vai para o plano de emergência?", "By area, 433 people are on the floodplain. By homes, 313. Which number goes into the emergency plan?"), [
        op("Os dois, dizendo de onde vem a diferença, e colchões para o maior", "Both, saying where the gap comes from, and mattresses for the larger one", "A distância entre as contas mede a dúvida. E faltar colchão custa mais que sobrar.", "The gap between the sums measures the doubt. And running out of mattresses costs more than having spares.", True),
        op("O das casas, que é o método mais fino e por isso está mais perto da verdade", "The one by homes, as it is the finer method and so must be closer to the truth", "Só é mais fino onde as casas foram mapeadas. Um dos dois bairros não tinha nenhuma.", "It is only finer where the homes were mapped. One of the two districts had none."),
        op("A média dos dois, 373, que divide o erro dos métodos em partes iguais", "The average of the two, 373, which splits the methods' error into equal shares", "A média não vem de nenhuma hipótese. E esconde que os métodos discordam.", "The average comes from no assumption at all. And it hides that the methods disagree.")],
        [("O que acontece se o plano errar para menos? E para mais?", "What happens if the plan errs on the low side? And on the high side?"), ("Procure a resposta que mostra a dúvida em vez de apagá-la.", "Look for the answer that shows the doubt instead of erasing it."), ("Num churrasco com 30 ou 40 convidados, ninguém compra carne para 35 e fica tranquilo.", "For a barbecue with 30 or 40 guests, nobody buys food for 35 and relaxes.")],
        ("Dois métodos que discordam são uma informação, e não um problema a esconder.", "Two methods that disagree are information, not a problem to hide.")),
    escreva("plano_abrigos", ("Agora o plano. Escreva `plano_abrigos(bairros, casas, varzea, abrigos)`: um dicionário com **cada abrigo fora da várzea** e quantas pessoas ele recebe. Cada casa vale as pessoas do bairro divididas pelas casas do bairro. Só saem de casa os que estão na várzea, e cada casa vai para o abrigo seco mais próximo. Os abrigos chegam em **graus** (EPSG:4674).", "Now the plan. Write `shelter_plan(districts, homes, floodplain, shelters)`: a dictionary with **each shelter outside the floodplain** and how many people it takes in. Each home is worth the district's people divided by the district's homes. Only those on the floodplain leave, and each home goes to the nearest dry shelter. The shelters arrive in **degrees** (EPSG:4674)."),
        _BASE4 + '''
def plano_abrigos(bairros, casas, varzea, abrigos):
    return {nome: 0 for nome in abrigos["nome"]}
''' + _FIM4, _S4,
        [('set(plano_abrigos(*_e1)) == {"I", "E"}', "O abrigo do cais também alaga. Só entram os abrigos **secos**, inclusive o que receber zero.", "The quayside shelter floods too. Only **dry** shelters go in, even one that takes in nobody."),
         ('_igual(plano_abrigos(*_e1), {"I": 450, "E": 425})', "No exemplo dá 450 na igreja e 425 na escola. Confira se os abrigos passaram para metros, no CRS dos bairros, antes de medir distância.", "In the example it is 450 at the church and 425 at the school. Check that the shelters were moved to metres, in the districts' CRS, before measuring distance."),
         ('_igual(plano_abrigos(*_e2), _r2, 1e-6)', "Falhou num caso com quatro bairros e quatro abrigos. O valor de uma casa muda de bairro para bairro.", "It failed on a case with four districts and four shelters. What a home is worth changes from district to district.")],
        [("Quais abrigos continuam de pé quando a água chega?", "Which shelters are still usable when the water arrives?"), ("Reprojete os abrigos, tire os molhados, some por casa. `secos.distance(casa).idxmin()` dá o mais próximo.", "Reproject the shelters, drop the wet ones, add up per home. `dry_ones.distance(home).idxmin()` gives the nearest."), ("Dividir convidados entre hotéis: primeiro risque os lotados, depois mande cada família para o mais perto dela.", "Sending guests to hotels: first cross out the full ones, then send each family to the one nearest to them.")],
        ("875 pessoas com endereço certo para dormir, e nenhuma mandada para um abrigo alagado.", "875 people with a proper place to sleep, and nobody sent to a flooded shelter."),
        provas='''import random as _r
import geopandas as _g
from shapely.geometry import box as _x, Point as _P
_f = lambda ps, gs: _g.GeoDataFrame({"pessoas": ps, "bairro": [str(i) for i in range(len(ps))]}, geometry=gs, crs=31985)
_pt = lambda ps: _g.GeoDataFrame(geometry=[_P(*p) for p in ps], crs=31985)
_ab = lambda ns, ps: _pt(ps).assign(nome=ns).to_crs(4674)
_e1 = (_f([900, 400], [_x(0, 0, 300, 300), _x(300, 0, 500, 300)]), _pt([(20, 50), (120, 60), (280, 90), (200, 220), (350, 50), (450, 200)]), _x(0, 0, 500, 100), _ab(["I", "E", "C"], [(100, 250), (400, 250), (150, 40)]))
_z = _r.Random(8)
_ps, _qs = [700, 90, 1500, 333], [(0, 0), (400, 0), (0, 400), (400, 400)]
_hs = [(q[0] + _z.uniform(5, 395), q[1] + _z.uniform(5, 395), i) for i, q in enumerate(_qs) for _ in range(4 + 5 * i)]
_as = [("a", 30, 700), ("b", 780, 60), ("c", 700, 760), ("d", 200, 100)]
_e2 = (_f(_ps, [_x(a, b, a + 400, b + 400) for a, b in _qs]), _pt([h[:2] for h in _hs]), _x(0, 0, 600, 500), _ab([a[0] for a in _as], [a[1:] for a in _as]))
_r2 = {"a": 0.0, "b": 0.0, "c": 0.0}
for _h in _hs:
    if _h[0] < 600 and _h[1] < 500:
        _k = min((math.dist(_h[:2], a[1:]), a[0]) for a in _as[:3])[1]
        _r2[_k] += _ps[_h[2]] / (4 + 5 * _h[2])''',
        erradas=[([("secos = abrigos[~abrigos.intersects(varzea)]", "secos = abrigos")], 1), ([("    abrigos = abrigos.to_crs(bairros.crs)\n", "")], 1), ([("pessoas / len(daqui)", 'bairros["pessoas"].sum() / len(casas)')], 2)],
        outras=[_ALT4], pacotes=GP, semMapa=True),
], ("Para passar um **total** de uma divisão para outra, reparta pela fração da área de **origem** e confira a soma. Com os pontos das casas, reparta por eles. Dois métodos que discordam mostram o tamanho da dúvida.", "To move a **total** from one set of areas to another, share by the fraction of the **source** area and check the sum. With the points of the homes, share by them. Two methods that disagree show the size of the doubt."), quem="iara")
