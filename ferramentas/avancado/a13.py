"""a13 · Carta do Mar Alto: projeto aberto. A pessoa escolhe a pergunta, escreve a análise, a conferência, a prova de firmeza e o
leia-me. Cada etapa é testada pelo comportamento, em dados que não aparecem, com o código que ela mesma escreveu antes."""
import csv as _csv

from base import FONTES, arq, cod

from .pecas import P, csv, escreva, ex, ideia, missao

PJ = ("pyproj",)
_MUN = arq(municipios=csv(["nome", "uf", "lat", "lon", "capital"], [[m["nome"], m["uf"], m["lat"], m["lon"], m["capital"]] for m in _csv.DictReader(open(FONTES / "municipios-5-estados.csv", encoding="utf-8"))]))
FONTE = P("municipios-brasileiros (dados do IBGE), licença MIT, 5 estados, acesso em 23/12/2026.", "municipios-brasileiros (IBGE data), MIT licence, 5 states, accessed 23 Dec 2026.")
_LER = '''import csv
from pyproj import Geod

# A isoladas, B aglomeradas, C alcançadas, D pares || A isolated, B clustered, C reached, D pairs
PERGUNTA = "A"

def ler_sedes(uf):
    with open("municipios.csv", encoding="utf-8") as f:
        return [{"nome": l["nome"], "lat": float(l["lat"]), "lon": float(l["lon"]), "capital": l["capital"] == "1"}
                for l in csv.DictReader(f) if l["uf"] == uf]
'''
_USA = '''
sedes = ler_sedes("RN")
print(PERGUNTA, len(sedes), analise(sedes, 20))'''
_KM = '''
geod = Geod(ellps="GRS80")
def km(a, b):
    return geod.inv(a["lon"], a["lat"], b["lon"], b["lat"])[2] / 1000

'''
_A = '''def analise(sedes, limite):
    return sorted(a["nome"] for a in sedes if min(km(a, b) for b in sedes if b is not a) > limite)
'''
_B = '''def analise(sedes, limite):
    return sorted(a["nome"] for a in sedes if sum(km(a, b) <= limite for b in sedes if b is not a) >= 5)
'''
_C = '''def analise(sedes, limite):
    vistas = [s for s in sedes if s["capital"]]
    for a in vistas:
        vistas += [b for b in sedes if b not in vistas and km(a, b) <= limite]
    return sorted(s["nome"] for s in vistas)
'''
_D = '''def analise(sedes, limite):
    perto = {a["nome"]: min((km(a, b), b["nome"]) for b in sedes if b is not a) for a in sedes}
    return sorted(n for n, (d, outra) in perto.items() if d <= limite and perto[outra][1] == n)
'''
_TODAS = {"A": _A, "B": _B, "C": _C, "D": _D}
_etapa1 = lambda q: _LER.replace('PERGUNTA = "A"', f'PERGUNTA = "{q}"') + _KM + _TODAS[q] + _USA

_ARCO = '''from math import asin, cos, radians, sin, sqrt

def arco(a, b):
    f, g = radians(a["lat"]), radians(b["lat"])
    h = sin((g - f) / 2) ** 2 + cos(f) * cos(g) * sin(radians(b["lon"] - a["lon"]) / 2) ** 2
    return 2 * 6371 * asin(sqrt(h))
'''
_REGRA = {
    "A": '''    deveria = {a["nome"] for a in sedes if all(arco(a, b) > limite for b in sedes if b is not a)}
''',
    "B": '''    deveria = {a["nome"] for a in sedes if len([b for b in sedes if arco(a, b) <= limite]) > 5}
''',
    "C": '''    deveria = {s["nome"] for s in sedes if s["capital"]}
    for _ in sedes:
        deveria |= {b["nome"] for b in sedes for a in sedes if a["nome"] in deveria and arco(a, b) <= limite}
''',
    "D": '''    deveria = set()
    for a in sedes:
        b = min((s for s in sedes if s is not a), key=lambda s: arco(a, s))
        c = min((s for s in sedes if s is not b), key=lambda s: arco(b, s))
        if c is a and arco(a, b) <= limite:
            deveria.add(a["nome"])
'''}
_CONF = lambda q: _ARCO + '''
def conferir(sedes, resultado, limite):
''' + _REGRA[q] + '''    problemas = [f"«sobra|extra» {n}" for n in resultado if n not in deveria]
    problemas += [f"«falta|missing» {n}" for n in deveria if n not in resultado]
    if len(set(resultado)) < len(resultado):
        problemas.append("«nome repetido|repeated name»")
    return problemas
'''
_USA2 = '''
certo = analise(sedes, 20)
print(conferir(sedes, certo, 20))
print(conferir(sedes, certo[1:], 20))'''
_S3 = '''def firmes(sedes, limite):
    listas = [set(analise(sedes, limite * f)) for f in (0.9, 1, 1.1)]
    sempre = listas[0] & listas[1] & listas[2]
    alguma = listas[0] | listas[1] | listas[2]
    return sorted(sempre), sorted(alguma - sempre)

print(firmes(sedes, 20))'''
_FIM = '''
limite = 20
print(leiame(sedes, limite, "«municipios-brasileiros (IBGE), licença MIT, acesso em 23/12/2026|municipios-brasileiros (IBGE), MIT licence, accessed 23 Dec 2026»"))

nomes = analise(sedes, limite)
imprimir(sedes, tinta="mar", nome="«Sedes municipais|Municipal seats»")
imprimir([s for s in sedes if s["nome"] in nomes], tinta="urucum", nome="«Resultado|Result»")'''
_S4 = '''def leiame(sedes, limite, fonte):
    nomes = analise(sedes, limite)
    sempre, duvida = firmes(sedes, limite)
    frase = {
        "A": f"«Que sedes ficam a mais de|Which seats are more than» {limite} «km da sede mais próxima?|km from the nearest seat?»",
        "B": f"«Que sedes têm 5 ou mais vizinhas a até|Which seats have 5 or more neighbours within» {limite} km?",
        "C": f"«A que sedes se chega da capital em saltos de até|Which seats are reached from the capital in jumps of up to» {limite} km?",
        "D": f"«Que pares de sedes são o vizinho mais próximo um do outro, a até|Which pairs of seats are each other's nearest neighbour, within» {limite} km?",
    }[PERGUNTA]
    return f"""# «Carta do Mar Alto|High Seas chart»

## «Pergunta|Question»
{frase}

## «Dados|Data»
{len(sedes)} «sedes. Fonte:|seats. Source:» {fonte}

## «Método|Method»
«Distância em linha reta sobre o elipsoide GRS80, conferida pela fórmula do arco.|Straight-line distance on the GRS80 ellipsoid, checked with the arc formula.»

## «Resultado|Result»
{len(nomes)} «sedes|seats»: {', '.join(nomes)}

## «Ressalvas|Caveats»
«Com o limite 10% menor ou maior,|With the limit 10% lower or higher,» {len(duvida)} «sedes entram ou saem da lista. O ponto é a sede: a zona rural, os rios e as estradas não aparecem.|seats enter or leave the list. The point is the seat: rural areas, rivers and roads are not shown.»
"""
''' + _FIM

# referência e dados escondidos: nenhuma distância fica perto do limite, para que qualquer método honesto de medir passe
_REF = '''import random as _r
def _km(a, b):
    f, g = math.radians(a["lat"]), math.radians(b["lat"])
    return 12742 * math.asin(math.sqrt(math.sin((g - f) / 2) ** 2 + math.cos(f) * math.cos(g) * math.sin(math.radians(b["lon"] - a["lon"]) / 2) ** 2))
def _certo(s, l):
    d = [[_km(a, b) for b in s] for a in s]
    n = range(len(s))
    if PERGUNTA == "A":
        r = [i for i in n if min(d[i][j] for j in n if j != i) > l]
    elif PERGUNTA == "B":
        r = [i for i in n if sum(d[i][j] <= l for j in n if j != i) >= 5]
    elif PERGUNTA == "C":
        r = [i for i in n if s[i]["capital"]]
        for i in r:
            r += [j for j in n if j not in r and d[i][j] <= l]
    else:
        v = [min((j for j in n if j != i), key=lambda j: d[i][j]) for i in n]
        r = [i for i in n if v[v[i]] == i and d[i][v[i]] <= l]
    return sorted(s[i]["nome"] for i in r)
def _cena(k, l, n=16):
    z = _r.Random(k)
    x, y = z.uniform(-62, -42), z.uniform(-28, 0)
    s = []
    while len(s) < n:
        p = {"nome": f"S{len(s):02d}", "lat": y + z.gauss(0, .5), "lon": x + z.gauss(0, .5), "capital": not s}
        d = [_km(p, q) for q in s]
        if all(abs(e / (l * f) - 1) > .012 for e in d for f in (.9, 1, 1.1)) and all(abs(e / _km(q, t) - 1) > .012 for e, q in zip(d, s) for t in s if t is not q) and all(abs(e / g - 1) > .012 for i, e in enumerate(d) for g in d[:i]):
            s.append(p)
    z.shuffle(s)
    return s, l
_L = {"A": 28, "B": 60, "C": 32, "D": 40}.get(PERGUNTA, 30)
_cenas = [c for c in (_cena(k, _L) for k in range(9)) if 1 < len(_certo(*c)) < 15][:5]
'''

MISSAO = missao(("Carta do Mar Alto", "High Seas chart"), 90, "10",
    ("Projeto aberto: a sua pergunta, a sua análise, a sua conferência e um leia-me que não mente.", "An open project: your question, your analysis, your checks and a readme that does not lie."), [
    ideia(("Quatro perguntas, uma é sua", "Four questions, one is yours"), [
        ("Agora ninguém dá o caminho. Você tem as sedes de 371 municípios reais e escolhe **uma** pergunta. `limite` é uma distância em km, em linha reta.", "Now nobody lays out the path. You have the seats of 371 real municipalities and choose **one** question. `limit` is a straight-line distance in km."),
        ("**A. Isoladas**: que sedes têm a vizinha mais próxima a **mais** de `limite`? **B. Aglomeradas**: que sedes têm **5 ou mais** outras a até `limite`?", "**A. Isolated**: which seats have their nearest neighbour **more** than `limit` away? **B. Clustered**: which seats have **5 or more** others within `limit`?"),
        ("**C. Alcançadas**: a que sedes se chega partindo da capital, em saltos de até `limite` de sede em sede? A capital conta. **D. Pares**: que sedes têm uma vizinha mais próxima, a até `limite`, para a qual **elas também** são a mais próxima?", "**C. Reached**: which seats can you get to from the capital, in jumps of up to `limit` from seat to seat? The capital counts. **D. Pairs**: which seats have a nearest neighbour, within `limit`, for which **they too** are the nearest?")], quem="iara"),
    ideia(("Como a prensa confere", "How the press checks"), [
        ("Cada etapa usa **o código que você escreveu** na anterior. O jogo roda as suas funções em mapas que você não vê e olha só o resultado: meça a distância do jeito que preferir, desde que respeite a Terra.", "Each step uses **the code you wrote** in the one before. The game runs your functions on maps you cannot see and looks only at the result: measure distance however you like, as long as it respects the Earth."),
        ("Os pesos: análise 30, conferência 25, firmeza 20, leia-me 25. Resolver sem abrir a resposta vale o critério inteiro, não importa quantas vezes você tente. Com 75 a carta sai da prensa.", "The weights: analysis 30, checks 25, steadiness 20, readme 25. Solving without opening the answer earns the whole criterion, however many tries it takes. At 75 the chart leaves the press.")]),
    ex(("Conferir por outro caminho", "Check by another route"), [
        ("Uma conferência que chama a mesma função concorda com ela até quando ela erra. Vale refazer com **outra** fórmula, como a do arco sobre uma esfera, ou testar a definição nome por nome. As duas medidas diferem em pouco mais de meio por cento, no máximo, e isso é normal.", "A check that calls the same function agrees with it even when it is wrong. Redo it with **another** formula, such as the arc on a sphere, or test the definition name by name. The two measures differ by a little over half a per cent at most, and that is normal.")],
        _ARCO + '''
natal, recife = {"lat": -5.795, "lon": -35.209}, {"lat": -8.054, "lon": -34.881}
print(round(arco(natal, recife)))   # 254''', quem="siri"),
], [
    escreva("analise", ("**Análise.** Escolha a pergunta em `PERGUNTA` e escreva `analise(sedes, limite)`: a lista dos **nomes** que respondem a ela, em ordem alfabética. Cada sede é um dicionário com `nome`, `lat`, `lon` e `capital`. Troque o estado e o limite no fim, à vontade.", "**Analysis.** Choose the question in `QUESTION` and write `analyse(seats, limit)`: the list of **names** that answer it, in alphabetical order. Each seat is a dictionary with `name`, `lat`, `lon` and `capital`. Change the state and the limit at the end as you like."),
        _LER + '''
def analise(sedes, limite):
    return []
''' + _USA, _etapa1("A"),
        [('PERGUNTA in ("A", "B", "C", "D")', "Escolha uma das quatro letras: `PERGUNTA = \"B\"`, por exemplo.", "Choose one of the four letters: `QUESTION = \"B\"`, for example."),
         ('_igual(list(analise(*_cenas[0])), _certo(*_cenas[0]))', "Num mapa escondido de 16 sedes, a lista não bateu com a pergunta escolhida. Releia a definição dela no cartão: mais de ou até, a própria sede fora da conta, nomes em ordem.", "On a hidden map of 16 seats, the list did not match the question you chose. Reread its definition on the card: more than or within, the seat itself left out, names in order."),
         ('all(_igual(list(analise(*c)), _certo(*c)) for c in _cenas)', "Acertou um mapa e falhou em outro, de outra região. Se você projetou, confira a zona. Se contou graus, eles mudam de tamanho com a latitude.", "It got one map right and failed on another, from a different region. If you projected, check the zone. If you counted degrees, they change size with latitude.")],
        [("Escreva a pergunta como você explicaria a uma pessoa na praia. Que medida ela pede para cada sede?", "Write the question as you would explain it to someone on the beach. What measure does it ask for each seat?"), ("Comece por uma função `km(a, b)` entre duas sedes. O `Geod` já está importado.", "Start with a function `km(a, b)` between two seats. `Geod` is already imported."), ("Com uma sede só: `min(km(a, b) for b in sedes if b is not a)` dá a distância até a vizinha mais próxima de `a`.", "For a single seat: `min(km(a, b) for b in seats if b is not a)` gives the distance to `a`'s nearest neighbour.")],
        ("A sua pergunta tem resposta. Falta duvidar dela.", "Your question has an answer. Now doubt it."),
        provas=_REF, erradas=[([("is not a) > limite", "is not a) >= limite * 1.3")], 2), ([("geod.inv(a[\"lon\"], a[\"lat\"], b[\"lon\"], b[\"lat\"])[2] / 1000", "((a[\"lon\"] - b[\"lon\"]) ** 2 + (a[\"lat\"] - b[\"lat\"]) ** 2) ** 0.5 * 100")], 3)],
        outras=[_etapa1("B"), _etapa1("C"), _etapa1("D")], pacotes=PJ, arquivos=_MUN, semMapa=True, criterio="analise"),
    escreva("conferir", ("**Conferência.** Escreva `conferir(sedes, resultado, limite)`: a lista de problemas do `resultado`, ou `[]` se ele estiver certo. O jogo vai entregar listas sabotadas e também **trocar a sua `analise` por uma quebrada**: a conferência não pode depender dela.", "**Checks.** Write `check(seats, result, limit)`: the list of problems in `result`, or `[]` if it is right. The game will hand over sabotaged lists and also **swap your `analyse` for a broken one**: the check must not depend on it."),
        '''def conferir(sedes, resultado, limite):
    problemas = []
    return problemas

''' + _USA2.lstrip("\n"), _CONF("A") + _USA2,
        [('all(len(conferir(s, _certo(s, l), l)) == 0 for s, l in _cenas)', "A conferência recusou um resultado certo. Se você mede por outra fórmula, veja se a definição da pergunta é a mesma.", "The check refused a right result. If you measure with another formula, see whether the definition of the question is the same."),
         ('all(conferir(s, _certo(s, l) + ["Atlântida"], l) for s, l in _cenas) and all(conferir(s, sorted(_certo(s, l) * 2), l) for s, l in _cenas)', "Passou uma lista com um nome que não existe nos dados, ou com nomes repetidos.", "A list got through with a name that is not in the data, or with repeated names."),
         ('all(conferir(s, _certo(s, l)[1:], l) for s, l in _cenas)', "Passou uma lista em que **faltava** uma sede. Não basta olhar quem está nela: procure também quem ficou de fora.", "A list got through with a seat **missing**. Looking at who is on it is not enough: look for who was left out too."),
         ('all(conferir(s, sorted(_certo(s, l) + [next(a["nome"] for a in s if a["nome"] not in _certo(s, l))]), l) for s, l in _cenas)', "Passou uma lista com uma sede que não responde à pergunta.", "A list got through with a seat that does not answer the question."),
         ('_sabota()', "Com a `analise` quebrada, a conferência aprovou o resultado quebrado: ela chama a própria função que devia conferir.", "With `analyse` broken, the check approved the broken result: it calls the very function it was meant to check.")],
        [("De que quatro jeitos uma lista de nomes pode estar errada?", "In what four ways can a list of names be wrong?"), ("Descubra quem **deveria** estar na lista por outro caminho e compare os dois conjuntos nos dois sentidos.", "Find who **should** be on the list by another route and compare the two sets both ways."), ("Conferir o troco: não refaça a conta de cabeça igual. Some o troco com o preço e veja se dá a nota que você entregou.", "Checking your change: do not redo the same sum. Add the change to the price and see whether it gives the note you handed over.")],
        ("A conferência pegou todas as sabotagens, até a da sua própria análise.", "The check caught every act of sabotage, even that of your own analysis."),
        provas=_REF + '''def _sabota():
    global analise
    guarda, analise = analise, lambda sedes, limite: []
    try:
        return all(conferir(s, [], l) for s, l in _cenas)
    finally:
        analise = guarda
''',
        erradas=[('''def conferir(sedes, resultado, limite):
    return [] if sorted(resultado) == analise(sedes, limite) else ["«diferente|different»"]
''', 5), ([('    problemas += [f"«falta|missing» {n}" for n in deveria if n not in resultado]\n', "")], 3), ([('    if len(set(resultado)) < len(resultado):\n        problemas.append("«nome repetido|repeated name»")\n', "")], 2)],
        outras=[_CONF(q) for q in "BCD"], pacotes=PJ, arquivos=_MUN, semMapa=True, criterio="conferencia", junta=["a13.1"]),
    escreva("firmes", ("**Firmeza.** Por que 20 km, e não 18 ou 22? Escreva `firmes(sedes, limite)`: devolva duas listas em ordem, `(firmes, duvidosas)`. Firmes aparecem no resultado com o limite 10% menor, igual **e** 10% maior. Duvidosas aparecem em algum dos três, mas não em todos.", "**Steadiness.** Why 20 km, and not 18 or 22? Write `steady(seats, limit)`: return two sorted lists, `(steady, doubtful)`. Steady ones appear in the result with the limit 10% lower, equal **and** 10% higher. Doubtful ones appear in one of the three, but not in all."),
        '''def firmes(sedes, limite):
    return [], []

print(firmes(sedes, 20))''', _S3,
        [('all(_igual(_f(c)[0], _r3(c)[0]) for c in _cenas)', "As firmes não batem. São as que resistem aos três limites: 0,9, 1 e 1,1 vezes.", "The steady ones do not match. They are those that hold at all three limits: 0.9, 1 and 1.1 times."),
         ('all(_igual(_f(c)[1], _r3(c)[1]) for c in _cenas)', "As duvidosas não batem. Aparecem em pelo menos um dos três resultados e faltam em outro.", "The doubtful ones do not match. They appear in at least one of the three results and are missing from another.")],
        [("Quantas vezes você precisa chamar a sua `analise`?", "How many times do you need to call your `analyse`?"), ("Três conjuntos: a interseção `&` dá um grupo, e a união `|` menos ela dá o outro.", "Three sets: the intersection `&` gives one group, and the union `|` minus it gives the other."), ("`{1, 2, 3} & {2, 3, 4}` é `{2, 3}`, e a união menos isso é `{1, 4}`.", "`{1, 2, 3} & {2, 3, 4}` is `{2, 3}`, and the union minus that is `{1, 4}`.")],
        ("Agora você sabe que parte da resposta depende de uma escolha sua.", "Now you know which part of the answer depends on a choice of yours."),
        provas=_REF + '''_f = lambda c: [list(x) for x in firmes(*c)]
def _r3(c):
    t = [set(_certo(c[0], c[1] * f)) for f in (.9, 1, 1.1)]
    a = t[0] & t[1] & t[2]
    return sorted(a), sorted((t[0] | t[1] | t[2]) - a)
''',
        erradas=[([("(0.9, 1, 1.1)", "(1, 1, 1)")], 1), ([("sorted(alguma - sempre)", "sorted(alguma)")], 2)], pacotes=PJ, arquivos=_MUN, semMapa=True, criterio="firmeza", junta=["a13.1", "a13.2"]),
    escreva("leiame", ("**Leia-me.** Escreva `leiame(sedes, limite, fonte)`: um texto com as seções `## Pergunta`, `## Dados`, `## Método`, `## Resultado` e `## Ressalvas`. Diga o limite, quantas sedes havia, a fonte, quantas e quais responderam, e quantas são duvidosas. Os números saem **das suas funções**: o jogo muda os dados e lê de novo.", "**Readme.** Write `readme(seats, limit, source)`: a text with the sections `## Question`, `## Data`, `## Method`, `## Result` and `## Caveats`. State the limit, how many seats there were, the source, how many and which ones answered, and how many are doubtful. The numbers come **from your functions**: the game changes the data and reads again."),
        '''def leiame(sedes, limite, fonte):
    return "# «Carta do Mar Alto|High Seas chart»"
''' + _FIM, _S4,
        [('all(f"## {t}" in _t[0] for t in _sec)', "Falta alguma das cinco seções. Escreva os títulos como no enunciado, com `## ` na frente.", "One of the five sections is missing. Write the headings as in the task, with `## ` in front."),
         ('all(len(_parte(t, s)) >= 25 for t in _t for s in _sec if s != _sec[3])', "Há seção vazia ou curta demais. Quem lê daqui a um ano precisa entender sem você.", "A section is empty or too short. Someone reading in a year must understand without you."),
         ('all(f in _parte(t, _sec[1]) and str(len(c[0])) in _nu(_parte(t, _sec[1])) for t, c, f in zip(_t, _cenas, _fo))', "Em Dados, diga a fonte recebida em `fonte` e quantas sedes havia. O texto tem de acompanhar os dados.", "Under Data, state the source given in `source` and how many seats there were. The text must follow the data."),
         ('all(str(c[1]) in _nu(_parte(t, _sec[0])) for t, c in zip(_t, _cenas))', "A Pergunta precisa dizer o limite usado, em km.", "The Question must state the limit used, in km."),
         ('all(str(len(_certo(*c))) in _nu(_parte(t, _sec[3])) and all(n in _parte(t, _sec[3]) for n in _certo(*c)) for t, c in zip(_t, _cenas))', "Em Resultado, diga quantas sedes responderam e o nome delas, vindos da `analise`.", "Under Result, state how many seats answered and their names, from `analyse`."),
         ('all(str(_du(c)) in _nu(_parte(t, _sec[4])) for t, c in zip(_t, _cenas))', "Em Ressalvas, diga quantas sedes são duvidosas, vindas da `firmes`, e o que a carta não mostra.", "Under Caveats, state how many seats are doubtful, from `steady`, and what the chart does not show."),
         ('len(_camadas) >= 2', "Falta imprimir a carta: todas as sedes e, por cima, as do resultado.", "The chart still has to be stamped: all the seats and, on top, those in the result.")],
        [("O que alguém precisaria saber para refazer a sua conta sem falar com você?", "What would someone need to know to redo your sum without talking to you?"), ("Um texto com `f\"\"\"...\"\"\"` e as funções das etapas anteriores dentro das chaves.", "A text with `f\"\"\"...\"\"\"` and the functions from the earlier steps inside the braces."), ("`f\"{len(lista)} casas: {', '.join(lista)}\"` acompanha a lista. `\"3 casas\"` mente no dia seguinte.", "`f\"{len(the_list)} homes: {', '.join(the_list)}\"` follows the list. `\"3 homes\"` lies the next day.")],
        ("A carta saiu da prensa: pergunta sua, conta sua, dúvida sua por escrito.", "The chart is off the press: your question, your sums, your doubts in writing."),
        provas=_REF + '''_sec = ["«Pergunta|Question»", "«Dados|Data»", "«Método|Method»", "«Resultado|Result»", "«Ressalvas|Caveats»"]
def _parte(t, s):
    return (t.split(f"## {s}", 1) + [""])[1].split("\\n## ")[0].strip()
_nu = lambda t: [n.rstrip(".") for n in re.findall(r"\\d+(?:\\.\\d+)?", t)]
_du = lambda c: len(set.union(*(set(_certo(c[0], c[1] * f)) for f in (.9, 1, 1.1))) - set.intersection(*(set(_certo(c[0], c[1] * f)) for f in (.9, 1, 1.1))))
_cenas = [(s[:14 + i], l) for i, (s, l) in enumerate(_cenas[:3])] if PERGUNTA != "C" else _cenas[:3]
_fo = [f"Arquivo {k}" for k in "XYZ"]
_t = [str(leiame(*c, f)) for c, f in zip(_cenas, _fo)]
''',
        erradas=[([("{len(sedes)} «sedes. Fonte:|seats. Source:»", "167 «sedes. Fonte:|seats. Source:»")], 3), ([("{len(duvida)} «sedes entram", "«algumas|some» «sedes entram")], 6), ([("{len(nomes)} «sedes|seats»: {', '.join(nomes)}", "{len(nomes)} «sedes responderam à pergunta|seats answered the question»")], 5)],
        pacotes=PJ, arquivos=_MUN, criterio="leiame", exporta=True, junta=["a13.1", "a13.2", "a13.3"], fonte=FONTE),
], ("Uma carta honesta tem **pergunta**, **fonte**, **método**, uma conferência que **não depende** da análise e a parte da resposta que muda quando você muda uma escolha.", "An honest chart has a **question**, a **source**, a **method**, a check that **does not depend** on the analysis and the part of the answer that changes when you change a choice."), quem="turtle",
    projeto=True, entrega=P("A Carta do Mar Alto leva o seu nome no método.", "The High Seas chart carries your name in its method."),
    rubrica=[{"id": "analise", "peso": 30, "nome": P("Análise", "Analysis")}, {"id": "conferencia", "peso": 25, "nome": P("Conferência", "Checks")}, {"id": "firmeza", "peso": 20, "nome": P("Firmeza", "Steadiness")}, {"id": "leiame", "peso": 25, "nome": P("Leia-me e carta", "Readme and chart")}])

# as alternativas B, C e D da etapa 2 só fazem sentido depois da análise com a mesma pergunta
for _q, _o in zip("BCD", MISSAO["exercicios"][1]["_outras"]):
    _o["antes"] = cod(_etapa1(_q))
MISSAO["exercicios"][2]["_outras"] = [{**cod(_S3), "antes": cod(_etapa1(_q) + "\n\n" + _CONF(_q))} for _q in "BCD"]
MISSAO["exercicios"][3]["_outras"] = [{**cod(_S4), "antes": cod(_etapa1(_q) + "\n\n" + _CONF(_q) + "\n\n" + _S3)} for _q in "BCD"]
