"""a10 · Subir custa mais que descer: rede com sentido, quem chega ao posto e onde pôr dois."""
from .pecas import NX, P, escolha, escreva, ex, ideia, missao, numero, op

_M = '''def montar_rio(trechos, barco):
    grafo = nx.DiGraph()
    for de, para, km, corrente in trechos:
        grafo.add_edge(de, para, minutos=km / (barco + corrente) * 60)
        if barco > corrente:
            grafo.add_edge(para, de, minutos=km / (barco - corrente) * 60)
    return grafo
'''
_R = '''trechos = [("Nascente", "Forquilha", 18, 9), ("Forquilha", "Ilha", 12, 5), ("Igarapé", "Ilha", 20, 2), ("Ilha", "Vila", 15, 4), ("Vila", "Foz", 30, 3)]
'''
_S1 = '''import networkx as nx

''' + _M + '''
# (de, para, km, corrente em km/h), sempre rio abaixo || (from, to, km, current in km/h), always downstream
''' + _R + '''rio = montar_rio(trechos, 16)
for ida in (("Forquilha", "Vila"), ("Vila", "Forquilha")):
    print(ida, round(nx.shortest_path_length(rio, *ida, weight="minutos")))'''
_S2 = '''import networkx as nx

''' + _M + '''
''' + _R + '''rio = montar_rio(trechos, 16)

def quem_chega(grafo, posto, limite):
    tempos = nx.single_source_dijkstra_path_length(grafo.reverse(), posto, cutoff=limite, weight="minutos")
    return sorted(tempos)

print(quem_chega(rio, "Vila", 90))'''
_S3 = '''import networkx as nx

''' + _M + '''
''' + _R + '''rio = montar_rio(trechos, 16)
pessoas = {"Nascente": 120, "Forquilha": 300, "Igarapé": 80, "Ilha": 60, "Vila": 900, "Foz": 400}

def melhor_lugar(grafo, candidatos, pessoas):
    notas = []
    for c in candidatos:
        tempos = nx.single_source_dijkstra_path_length(grafo.reverse(), c, weight="minutos")
        if all(v in tempos for v in pessoas):
            media = sum(tempos[v] * n for v, n in pessoas.items()) / sum(pessoas.values())
            notas.append((media, c))
    if not notas:
        return None
    media, c = min(notas)
    return c, media

print(melhor_lugar(rio, ["Forquilha", "Ilha", "Vila", "Foz"], pessoas))'''
_B4 = '''from itertools import combinations
import networkx as nx

''' + _M + '''
''' + _R + '''rio = montar_rio(trechos, 16)
pessoas = {"Nascente": 120, "Forquilha": 300, "Igarapé": 80, "Ilha": 60, "Vila": 900, "Foz": 400}
'''
_FIM = '''
print(dois_postos(rio, sorted(pessoas), pessoas, 60))'''
_S4 = _B4 + '''
def dois_postos(grafo, candidatos, pessoas, limite):
    alcance = {c: set(nx.single_source_dijkstra_path_length(grafo.reverse(), c, cutoff=limite, weight="minutos")) for c in candidatos}
    melhor = None
    for a, b in combinations(sorted(candidatos), 2):
        total = sum(n for v, n in pessoas.items() if v in alcance[a] | alcance[b])
        if melhor is None or total > melhor[1]:
            melhor = ((a, b), total)
    return melhor
''' + _FIM

MISSAO = missao(("Subir custa mais que descer", "Upstream costs more than downstream"), 50, "08",
    ("Montar um rio em que cada sentido tem seu tempo e escolher onde ficam os postos de saúde.", "Build a river where each direction has its own time and choose where the health posts go."), [
    ideia(("O mesmo trecho, dois tempos", "The same stretch, two times"), [
        ("No Mundo 08 a rede era de mão dupla: ir e voltar custava igual. No rio, a corrente soma na descida e desconta na subida. Uma emergência não pergunta \"qual a distância?\", pergunta \"em quantos minutos?\".", "In World 08 the network ran both ways: there and back cost the same. On the river, the current adds going down and takes away going up. An emergency does not ask \"how far?\", it asks \"in how many minutes?\"."),
        ("O barco faz 18 km/h em água parada e a corrente, 4. Descendo são 22 km/h, subindo são 14.", "The boat does 18 km/h in still water and the current runs at 4. Going down it is 22 km/h, going up 14.")]),
    ex(("Grafo com sentido", "A graph with direction"), [
        ("O `DiGraph` do NetworkX guarda uma seta para cada sentido, cada uma com o seu peso. Se a corrente é mais forte que o barco, a seta de subida **não existe**.", "NetworkX's `DiGraph` stores one arrow per direction, each with its own weight. If the current is stronger than the boat, the upstream arrow **does not exist**.")],
        '''import networkx as nx

rio = nx.DiGraph()
rio.add_edge("Ilha", "Foz", minutos=30)
rio.add_edge("Foz", "Ilha", minutos=55)
print(nx.shortest_path_length(rio, "Ilha", "Foz", weight="minutos"))   # 30
print(nx.shortest_path_length(rio, "Foz", "Ilha", weight="minutos"))   # 55''', quem="siri",
        termo=(("Grafo dirigido", "Directed graph"), ("Rede em que cada ligação tem sentido. Ir de A para B pode custar diferente de voltar, ou nem ser possível.", "A network in which each link has a direction. Going from A to B may cost something different from coming back, or not be possible."))),
    ideia(("Do posto ou até o posto?", "From the post or to the post?"), [
        ("A ambulância sai do posto. A paciente vem **até** o posto. São áreas diferentes na mesma rede. Rodar a busca a partir do posto responde a primeira pergunta, e muita gente publica como se fosse a segunda.", "The ambulance leaves the post. The patient comes **to** the post. These are different areas on the same network. Running the search from the post answers the first question, and many people publish it as if it were the second."),
        ("O truque: vire todas as setas com `grafo.reverse()` e busque a partir do posto. Uma busca só, em vez de uma por comunidade.", "The trick: turn all the arrows round with `graph.reverse()` and search from the post. A single search, instead of one per community.")], quem="iara"),
    ideia(("Os dois melhores não são o par melhor", "The two best are not the best pair"), [
        ("Para um posto, teste cada lugar e fique com o de menor nota. Para dois, a vontade é pegar o primeiro e o segundo colocados. Só que os dois costumam atender **a mesma gente**.", "For one post, test each place and keep the best score. For two, it is tempting to take first and second place. But those two often serve **the same people**."),
        ("O que conta é a união das áreas. Com poucos candidatos, teste todos os pares: 10 lugares dão 45 pares. Com centenas, isso explode, e aí se usam métodos aproximados.", "What counts is the union of the areas. With few candidates, test every pair: 10 places give 45 pairs. With hundreds, that explodes, and approximate methods come in.")], quem="iara",
        trecho=P("from itertools import combinations\nlist(combinations(\"ABC\", 2))   # AB, AC, BC", "from itertools import combinations\nlist(combinations(\"ABC\", 2))   # AB, AC, BC")),
], [
    numero(("São **44 km** da vila até o hospital, **rio acima**. O barco faz 18 km/h em água parada e a corrente é de 4 km/h. Quantos **minutos** leva? Arredonde.", "It is **44 km** from the village to the hospital, **upstream**. The boat does 18 km/h in still water and the current is 4 km/h. How many **minutes** does it take? Round it."), 189,
           [("A que velocidade o barco avança contra a corrente?", "How fast does the boat move against the current?"), ("18 − 4 = 14 km/h. Horas = km ÷ velocidade, e depois × 60.", "18 − 4 = 14 km/h. Hours = km ÷ speed, then × 60."), ("Descendo, seriam 44 ÷ 22 × 60 = 120 minutos.", "Downstream it would be 44 ÷ 22 × 60 = 120 minutes.")],
           ("44 ÷ 14 × 60 = 188,6: três horas e nove minutos. A volta leva duas horas.", "44 ÷ 14 × 60 = 188.6: three hours and nine minutes. The return takes two hours."), tol=1, unidade=("minutos", "minutes"), erros=[(120, "120 é a descida. O hospital fica rio acima.", "120 is downstream. The hospital is upstream."), (147, "147 é em água parada. A corrente está contra.", "147 is in still water. The current is against you.", 1), (3, "Isso são as horas. A pergunta pede minutos.", "Those are hours. The question asks for minutes.", .2)]),
    escreva("montar_rio", ("Escreva `montar_rio(trechos, barco)`: um `DiGraph` com `minutos` em cada seta. Cada trecho é `(de, para, km, corrente)`, rio abaixo. A subida só existe se o barco for mais rápido que a corrente.", "Write `build_river(stretches, boat)`: a `DiGraph` with `minutes` on each arrow. Each stretch is `(from, to, km, current)`, downstream. The upstream arrow only exists if the boat is faster than the current."),
        '''import networkx as nx

def montar_rio(trechos, barco):
    grafo = nx.DiGraph()
    for de, para, km, corrente in trechos:
        grafo.add_edge(de, para, minutos=km / barco * 60)
        grafo.add_edge(para, de, minutos=km / barco * 60)
    return grafo

# (de, para, km, corrente em km/h), sempre rio abaixo || (from, to, km, current in km/h), always downstream
''' + _R + '''rio = montar_rio(trechos, 16)
for ida in (("Forquilha", "Vila"), ("Vila", "Forquilha")):
    print(ida, round(nx.shortest_path_length(rio, *ida, weight="minutos")))''', _S1,
        [('_perto(montar_rio([("a", "b", 22, 4)], 18)["a"]["b"]["minutos"], 60, 1e-6) and _perto(montar_rio([("a", "b", 14, 4)], 18)["b"]["a"]["minutos"], 60, 1e-6)', "Descendo, a velocidade é barco + corrente. Subindo, barco − corrente.", "Going down, the speed is boat + current. Going up, boat − current."),
         ('not montar_rio([("a", "b", 10, 9)], 9).has_edge("b", "a") and not montar_rio([("a", "b", 10, 20)], 9).has_edge("b", "a")', "Com corrente igual ou mais forte que o barco, não se sobe. Essa seta não pode existir, nem com tempo negativo.", "With a current equal to or stronger than the boat, you cannot go up. That arrow must not exist, not even with a negative time."),
         ('_igual(_a(montar_rio(_t, 11)), _a(_ref(_t, 11)))', "Falhou num rio com 12 trechos. Confira o nome do atributo, `minutos`, e a conversão de horas.", "It failed on a river with 12 stretches. Check the attribute name, `minutes`, and the conversion from hours.")],
        [("Que conta muda entre a seta de ida e a de volta?", "What changes between the arrow out and the arrow back?"), ("`barco + corrente` numa, `barco - corrente` na outra, e um `if` antes da subida.", "`boat + current` in one, `boat - current` in the other, and an `if` before going up."), ("Escada rolante que desce: a favor, some as velocidades. Contra, desconte. Se você anda mais devagar que ela, não chega em cima.", "A down escalator: with it, add the speeds. Against it, subtract. If you walk slower than it moves, you never reach the top.")],
        ("79 minutos descendo, 140 subindo. A mesma água.", "79 minutes down, 140 up. The same water."),
        provas='''import random as _r, networkx as _nx
_z = _r.Random(3)
_t = [(f"p{i}", f"p{i + 1}", _z.randint(3, 30), _z.choice([1, 3, 6, 11, 15])) for i in range(12)]
def _ref(t, b):
    g = _nx.DiGraph()
    for u, v, k, c in t:
        g.add_edge(u, v, minutos=60 * k / (b + c))
        if b > c:
            g.add_edge(v, u, minutos=60 * k / (b - c))
    return g
_a = lambda g: {(u, v): d.get("minutos", -1) for u, v, d in g.edges(data=True)}''',
        erradas=[([("        if barco > corrente:\n            grafo", "        if barco != corrente:\n            grafo")], 2), ([("(barco + corrente) * 60", "(barco + corrente)")], 1)], pacotes=NX, semMapa=True),
    escreva("quem_chega", ("Escreva `quem_chega(grafo, posto, limite)`: a lista, em ordem alfabética, das comunidades que chegam **ao** posto em até `limite` minutos. O próprio lugar do posto entra.", "Write `who_arrives(graph, post, limit)`: the list, in alphabetical order, of the communities that get **to** the post within `limit` minutes. The post's own place is included."),
        '''import networkx as nx

''' + _M + '''
''' + _R + '''rio = montar_rio(trechos, 16)

def quem_chega(grafo, posto, limite):
    tempos = nx.single_source_dijkstra_path_length(grafo, posto, cutoff=limite, weight="minutos")
    return sorted(tempos)

print(quem_chega(rio, "Vila", 90))''', _S2,
        [('list(quem_chega(_g, "p", 30)) == ["a", "p"]', "Do posto se chega ao `b` em 10 minutos, mas do `b` até o posto são 50. A pergunta é quem chega **ao** posto. Vire as setas.", "From the post you reach `b` in 10 minutes, but from `b` to the post it is 50. The question is who gets **to** the post. Turn the arrows round."),
         ('all(list(quem_chega(_h, p, l)) == _ref(p, l) for p in ("p0", "p5", "p9") for l in (0, 40, 120))', "Falhou numa rede maior. O limite vale para o caminho inteiro, e quem gasta exatamente o limite entra.", "It failed on a larger network. The limit applies to the whole path, and whoever takes exactly the limit is in.")],
        [("De que lado da viagem está o posto?", "Which end of the trip is the post at?"), ("`grafo.reverse()` vira todas as setas. O resto da função pode ficar.", "`graph.reverse()` turns all the arrows round. The rest of the function can stay."), ("Para saber de onde vem o cheiro de pão, siga o vento ao contrário a partir do seu nariz.", "To find where the smell of bread comes from, follow the wind backwards from your nose.")],
        ("Uma palavra no código, e outro mapa de cobertura.", "One word in the code, and a different coverage map."),
        provas='''import random as _r, networkx as _nx
_g = _nx.DiGraph()
for _u, _w, _k in (("p", "b", 10), ("b", "p", 50), ("a", "p", 30), ("p", "a", 80), ("p", "c", 5)):
    _g.add_edge(_u, _w, minutos=_k)
_z = _r.Random(5)
_h = _nx.DiGraph()
_h.add_nodes_from(f"p{i}" for i in range(12))
for _i in range(12):
    for _j in _z.sample(range(12), 3):
        if _i != _j:
            _h.add_edge(f"p{_i}", f"p{_j}", minutos=_z.randint(10, 60))
def _ref(p, l):
    r = []
    for n in _h:
        try:
            if _nx.shortest_path_length(_h, n, p, weight="minutos") <= l:
                r.append(n)
        except _nx.NetworkXNoPath:
            pass
    return sorted(r)''',
        erradas=[([(".reverse()", "")], 1), ('''def quem_chega(grafo, posto, limite):
    return sorted([posto] + [n for n in grafo.predecessors(posto) if grafo[n][posto]["minutos"] <= limite])''', 2)], pacotes=NX, semMapa=True),
    escreva("melhor_lugar", ("Escreva `melhor_lugar(grafo, candidatos, pessoas)`: devolva `(lugar, minutos)`, o candidato com o menor tempo médio **por pessoa** até ele. `pessoas` diz quantas moram em cada comunidade. Candidato a que alguma comunidade não chega está fora. Se não sobrar nenhum, `None`.", "Write `best_place(graph, candidates, people)`: return `(place, minutes)`, the candidate with the lowest average time **per person** to reach it. `people` says how many live in each community. A candidate that some community cannot reach is out. If none is left, `None`."),
        '''import networkx as nx

''' + _M + '''
''' + _R + '''rio = montar_rio(trechos, 16)
pessoas = {"Nascente": 120, "Forquilha": 300, "Igarapé": 80, "Ilha": 60, "Vila": 900, "Foz": 400}

def melhor_lugar(grafo, candidatos, pessoas):
    return None

print(melhor_lugar(rio, ["Forquilha", "Ilha", "Vila", "Foz"], pessoas))''', _S3,
        [('_igual(_t(melhor_lugar(_g, ["a", "b"], {"a": 10, "b": 90})), ("b", 4))', "Dez pessoas a 40 minutos e noventa a zero dão média 4, em `b`. Pese pelo número de pessoas, e use o tempo **até** o candidato.", "Ten people at 40 minutes and ninety at zero give an average of 4, at `b`. Weight by the number of people, and use the time **to** the candidate."),
         ('_igual(_t(melhor_lugar(_g, ["c", "a"], {"a": 10, "b": 90, "c": 1})), ("a", (90 * 20 + 25) / 101)) and melhor_lugar(_g, ["c"], {"a": 1, "c": 5}) is None', "Ninguém consegue chegar ao `c`. Candidato que deixa gente de fora não concorre, e sem candidato a resposta é `None`.", "Nobody can reach `c`. A candidate that leaves people out does not compete, and with no candidate the answer is `None`."),
         ('all(_igual(_t(melhor_lugar(_h, sorted(_h), q)), _ref(q), 1e-6) for q in _ps)', "Falhou numa rede de 10 comunidades.", "It failed on a network of 10 communities.")],
        [("Para um candidato fixo, que conta dá a nota dele?", "For a fixed candidate, which sum gives its score?"), ("Uma busca no grafo virado dá todos os tempos. Some `tempo * pessoas` e divida pelo total de pessoas.", "One search on the reversed graph gives every time. Add `time * people` and divide by the total people."), ("`min([(12.5, \"Ilha\"), (9, \"Vila\")])` devolve `(9, \"Vila\")`: tuplas se comparam pelo primeiro valor.", "`min([(12.5, \"Isle\"), (9, \"Town\")])` returns `(9, \"Town\")`: tuples compare by the first value.")],
        ("A Vila ganha com folga, porque quase metade das pessoas já está lá.", "Vila wins easily, because nearly half the people are already there."),
        provas='''import random as _r, networkx as _nx
_g = _nx.DiGraph()
for _u, _w, _k in (("a", "b", 40), ("b", "a", 20), ("c", "a", 25)):
    _g.add_edge(_u, _w, minutos=_k)
_t = lambda r: r if r is None else (r[0], float(r[1]))
_z = _r.Random(7)
_h = _nx.DiGraph()
for _i in range(10):
    for _j in {(_i + 1) % 10, _z.randrange(10), _z.randrange(10)} - {_i}:
        _h.add_edge(f"p{_i}", f"p{_j}", minutos=_z.randint(5, 90))
_ps = [{f"p{i}": _z.randint(1, 900) for i in range(10)} for _ in range(4)]
def _ref(q):
    d = dict(_nx.all_pairs_dijkstra_path_length(_h, weight="minutos"))
    m = {c: sum(d[v][c] * n for v, n in q.items()) / sum(q.values()) for c in _h}
    c = min(sorted(m), key=m.get)
    return c, m[c]''',
        erradas=[([(".reverse()", "")], 1), ([("sum(tempos[v] * n for v, n in pessoas.items()) / sum(pessoas.values())", "sum(tempos[v] for v in pessoas) / len(pessoas)")], 1), ([("if all(v in tempos for v in pessoas):", "if True:"), ("tempos[v] * n", "tempos.get(v, 0) * n")], 2)], pacotes=NX, semMapa=True),
    escolha(("O posto na Vila dá a menor média, 57 minutos. Só que quem mora na Foz leva 2 horas e 18 minutos. O que levar à reunião?", "A post at Vila gives the lowest average, 57 minutes. But people in Foz take 2 hours and 18 minutes. What do you take to the meeting?"), [
        op("A média e o pior caso de cada opção, para que o acordo seja feito sabendo dos dois", "The average and the worst case of each option, so the agreement is made knowing both", "Eficiência e justiça são critérios diferentes. Quem decide precisa ver a troca.", "Efficiency and fairness are different criteria. Whoever decides needs to see the trade-off.", True),
        op("O resultado do código, que já pesou cada pessoa e por isso é a escolha mais justa", "The result of the code, which already weighted each person and so is the fairest choice", "Pesar por pessoa favorece quem mora onde há mais gente. Isso é uma escolha, e não justiça automática.", "Weighting by person favours those who live where more people are. That is a choice, not automatic fairness."),
        op("Um lugar no meio do rio, que deixa todos com uma distância mais ou menos parecida", "A place halfway along the river, which leaves everyone at a more or less similar distance", "Pode ser, mas sem medir você não sabe quanto a média piora, nem se o pior caso melhora.", "It may be, but without measuring you do not know how much worse the average gets, or whether the worst case improves.")],
        [("Que pergunta a média não responde?", "Which question does the average not answer?"), ("Procure quem ficou longe e não aparece no número.", "Look for who ended up far away and does not show in the number."), ("Uma turma com média 7 pode ter alguém com 1.", "A class with an average of 7 may have someone on 1.")],
        ("O código compara opções. Quem escolhe o critério são pessoas.", "The code compares options. People choose the criterion.")),
    escreva("dois_postos", ("Há verba para **dois** postos. Escreva `dois_postos(grafo, candidatos, pessoas, limite)`: devolva `((a, b), total)`, o par em ordem alfabética que atende mais gente. Atendido é quem chega a **algum** dos dois em até `limite` minutos. No empate, fica o primeiro par em ordem alfabética.", "There is money for **two** posts. Write `two_posts(graph, candidates, people, limit)`: return `((a, b), total)`, the pair in alphabetical order that serves the most people. Served means reaching **either** of the two within `limit` minutes. On a tie, the first pair in alphabetical order wins."),
        _B4 + '''
def dois_postos(grafo, candidatos, pessoas, limite):
    return (candidatos[0], candidatos[1]), 0
''' + _FIM, _S4,
        [('_igual(_t(dois_postos(_g, ["a", "b", "c"], _q, 30)), (("b", "c"), 180))', "Os dois melhores sozinhos, `a` e `b`, atendem a mesma gente. O par `b` e `c` atende 180. Some a **união**, sem contar ninguém duas vezes.", "The two best on their own, `a` and `b`, serve the same people. The pair `b` and `c` serves 180. Add up the **union**, counting nobody twice."),
         ('_igual(_t(dois_postos(_h, sorted(_h), _u1, 60)), _ref(_u1, 60))', "Falhou numa rede de 10 comunidades. Use quem chega **ao** posto, teste todos os pares e, no empate, fique com o primeiro.", "It failed on a network of 10 communities. Use who gets **to** the post, test every pair and, on a tie, keep the first."),
         ('all(_igual(_t(dois_postos(_h, sorted(_h, reverse=True), q, l)), _ref(q, l)) for q in _ps for l in (20, 45, 400))', "Falhou no empate, ou quando os candidatos chegam fora de ordem. Ordene-os antes e troque de par só se o total for **maior**.", "It failed on a tie, or when the candidates arrive out of order. Sort them first and change pair only if the total is **larger**.")],
        [("Quantos pares existem, e o que medir em cada um?", "How many pairs are there, and what do you measure in each?"), ("Guarde o conjunto de quem chega a cada candidato. Para o par, `alcance[a] | alcance[b]`.", "Store the set of who reaches each candidate. For the pair, `reach[a] | reach[b]`."), ("Duas goleiras excelentes não fazem o melhor time de dois. Conte o que a dupla cobre.", "Two excellent goalkeepers do not make the best team of two. Count what the pair covers.")],
        ("Você resolveu um problema de localização com cobertura máxima, testando todos os pares.", "You solved a maximum coverage location problem by testing every pair."),
        provas='''import random as _r, networkx as _nx
from itertools import combinations as _cb
_g = _nx.DiGraph()
for _u, _w, _k in (("x", "a", 10), ("x", "b", 10), ("y", "a", 20), ("z", "b", 20), ("y", "b", 25), ("w", "c", 5), ("a", "w", 5), ("c", "y", 90)):
    _g.add_edge(_u, _w, minutos=_k)
_q = {"x": 80, "y": 30, "z": 10, "w": 60}
_t = lambda r: (tuple(r[0]), int(r[1]))
_z = _r.Random(11)
_h = _nx.DiGraph()
for _i in range(10):
    for _j in {(_i + 1) % 10, _z.randrange(10), _z.randrange(10)} - {_i}:
        _h.add_edge(f"p{_i}", f"p{_j}", minutos=_z.randint(10, 90))
_u1 = {f"p{i}": 100 + 7 * i ** 2 for i in range(10)}
_ps = [{f"p{i}": _z.choice([100, 200, 300]) for i in range(10)} for _ in range(5)]
def _ref(q, l):
    d = dict(_nx.all_pairs_dijkstra_path_length(_h, weight="minutos"))
    m = [((a, b), sum(n for v, n in q.items() if min(d[v][a], d[v][b]) <= l)) for a, b in _cb(sorted(_h), 2)]
    return max(m, key=lambda p: p[1])''',
        erradas=[([("sum(n for v, n in pessoas.items() if v in alcance[a] | alcance[b])", "sum(n for v, n in pessoas.items() if v in alcance[a]) + sum(n for v, n in pessoas.items() if v in alcance[b])")], 1), ([(".reverse()", "")], 1), ([("total > melhor[1]", "total >= melhor[1]")], 2)], pacotes=NX, semMapa=True),
], ("Rede com sentido usa `DiGraph`, e cada seta tem o seu tempo. Para saber quem chega **ao** posto, vire as setas. O melhor par vem da **união** do que cada um atende.", "A network with direction uses `DiGraph`, and each arrow has its own time. To know who gets **to** the post, turn the arrows round. The best pair comes from the **union** of what each one serves."), quem="siri")
