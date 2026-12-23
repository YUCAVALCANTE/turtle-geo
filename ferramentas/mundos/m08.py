"""Mundo 08 · Routes: redes, caminhos, pesos e restrições nos rios."""
from base import P, banca, codigo, csv, escolha, ideia, licao, numero, op, arq

from .lugares import JANELA_RIO, PORTOS, VIAS

MUNDO = {"numero": "08", "nome": "Routes", "lugar": "rio", "titulo": P("O rio é a estrada", "The river is the road"),
         "abertura": P("Por aqui ninguém pergunta “quantos quilômetros?”. Pergunta “quantas horas, e o rio está cheio?”.", "Nobody here asks “how many kilometres?”. They ask “how many hours, and is the river high?”."),
         "competencia": P("Redes, caminhos, pesos e restrições com NetworkX", "Networks, paths, weights and restrictions with NetworkX")}
RIO = {"janela": JANELA_RIO, "fundo": "papel"}
NX = ("networkx",)
FONTE = P("rios, portos e tempos inventados, rio cheio, CC BY-NC-SA.", "invented rivers, ports and times, high water, CC BY-NC-SA.")
DADOS = arq(caminhos=csv(["de", "para", "km", "minutos"], [(PORTOS[a][0], PORTOS[b][0], k, m) for a, b, k, m, _ in VIAS]))


def _antes(tira=()):
    vs = [(PORTOS[a][0], PORTOS[b][0], k, m) for a, b, k, m, _ in VIAS if a + b not in tira]
    linhas = {f"{PORTOS[a][0]}|{PORTOS[b][0]}": [[PORTOS[a][2], PORTOS[a][1]], *meio, [PORTOS[b][2], PORTOS[b][1]]] for a, b, _, _, meio in VIAS}
    corpo = lambda desenhar, vias, portos, ink, name, stamp, line: f'''import json as _json
{vias} = {vs!r}
{portos} = {({v[0]: (v[1], v[2]) for v in PORTOS.values()})!r}
_linhas = _json.loads({__import__("json").dumps(__import__("json").dumps(linhas, ensure_ascii=False), ensure_ascii=False)})
def {desenhar}(_c, {ink}="{'urucum' if ink == 'tinta' else 'annatto'}", {name}=None):
    """Imprime no mapa os trechos de rio de uma lista de portos ou de pares de portos."""
    from shapely.geometry import LineString as _L
    _p = [(_a[0], _a[1]) for _a in _c] if _c and isinstance(_c[0], tuple) else list(zip(_c, _c[1:]))
    {stamp}([_L(_linhas.get(_a + "|" + _b) or _linhas[_b + "|" + _a]) for _a, _b in _p], {ink}={ink}, {name}={name})
'''
    return P(corpo("desenhar", "vias", "portos", "tinta", "nome", "imprimir", "linha"), corpo("draw", "ways", "ports", "ink", "name", "stamp", "line"))


NOS = [{"id": i, "nome": P(n, n), "lat": la, "lon": lo} for i, (n, la, lo) in PORTOS.items()]
ARCOS = lambda fechada=(): [{"a": a, "b": b, "km": k, "min": m, "meio": [list(p) for p in meio], **({"fechada": True} if a + b in fechada else {})} for a, b, k, m, meio in VIAS]
CAB = '''import networkx as nx

# vias já vem do arquivo caminhos.csv: (de, para, km, minutos) || ways already comes from paths.csv: (origin, target, km, minutes)
rede = nx.Graph()
for de, para, km, minutos in vias:
    rede.add_edge(de, para, km=km, minutos=minutos)
'''
MAIS = {"antes": _antes(), "arquivos": DADOS, "painel": RIO, "fonte": FONTE, "pacotes": ("networkx", "shapely")}

LICOES = [
    licao(("Portos e caminhos", "Ports and ways"), 5, [
        ideia(("O mapa vira uma rede", "The map becomes a network"), [
            ("Para achar caminhos, o computador não precisa das curvas do rio. Precisa saber **quem liga com quem**. Cada porto é um **nó**; cada trecho navegável, uma **aresta**.", "To find paths, the computer does not need the river's curves. It needs to know **who connects to whom**. Each port is a **node**; each navigable stretch, an **edge**.")],
            termo=(("Rede (grafo)", "Network (graph)"), ("Conjunto de nós ligados por arestas. Serve para rio, rua, ônibus e cabo.", "A set of nodes joined by edges. It works for rivers, streets, buses and cables."))),
        ideia(("O NetworkX", "NetworkX"), [
            ("Com `add_edge` você liga dois portos e guarda informações no trecho: quilômetros, minutos, o que precisar.", "With `add_edge` you join two ports and store information on the stretch: kilometres, minutes, whatever you need.")], quem="siri",
            trecho=P('rede = nx.Graph()\nrede.add_edge("Vila Tucumã", "Porto Samaúma", km=51)', 'network = nx.Graph()\nnetwork.add_edge("Vila Tucumã", "Porto Samaúma", km=51)')),
    ], [
        codigo(("Monte a rede com os 12 trechos e descubra **com quem** Paraná do Meio se liga.", "Build the network with the 12 stretches and find out **who** Paraná do Meio connects to."),
               '''import networkx as nx

# vias já vem do arquivo caminhos.csv: (de, para, km, minutos) || ways already comes from paths.csv: (origin, target, km, minutes)
rede = nx.___()
for de, para, km, minutos in vias:
    rede.___(de, para, km=km, minutos=minutos)

print("«portos|ports»:", rede.number_of_nodes(), "«trechos|stretches»:", rede.number_of_edges())
print("«vizinhos|neighbours»:", list(rede.neighbors(___)))
desenhar(list(rede.edges), tinta="mar", nome="«Trechos|Stretches»")
imprimir(list(portos.values()), tinta="sol", nome="«Portos|Ports»")''',
               '''import networkx as nx

# vias já vem do arquivo caminhos.csv: (de, para, km, minutos) || ways already comes from paths.csv: (origin, target, km, minutes)
rede = nx.Graph()
for de, para, km, minutos in vias:
    rede.add_edge(de, para, km=km, minutos=minutos)

print("«portos|ports»:", rede.number_of_nodes(), "«trechos|stretches»:", rede.number_of_edges())
print("«vizinhos|neighbours»:", list(rede.neighbors("«Paraná do Meio|Paraná do Meio»")))
desenhar(list(rede.edges), tinta="mar", nome="«Trechos|Stretches»")
imprimir(list(portos.values()), tinta="sol", nome="«Portos|Ports»")''',
               [('rede.number_of_edges() == 12', "A rede deve ter os 12 trechos. Quem liga dois portos é `add_edge`.", "The network should have all 12 stretches. `add_edge` joins two ports."),
                ('not rede.is_directed()', "Por enquanto se vai e se volta por todo trecho: `Graph`.", "For now you can go both ways on every stretch: `Graph`."),
                ('"Vila Tucumã" in _saida and "Lago Verde" in _saida', "Os vizinhos pedidos são os de Paraná do Meio.", "The neighbours asked for are those of Paraná do Meio.")],
               [("O que liga dois nós?", "What joins two nodes?"), ("`Graph` para criar, `add_edge` para ligar, e o nome do porto entre aspas.", "`Graph` to create, `add_edge` to join, and the port's name in quotes."), ("Metrô: `rede.add_edge(\"Sé\", \"Luz\", minutos=4)`.", "Underground: `network.add_edge(\"Sé\", \"Luz\", minutes=4)`.")],
               ("Oito portos, doze trechos. Paraná do Meio tem quatro vizinhos: é um entroncamento.", "Eight ports, twelve stretches. Paraná do Meio has four neighbours: it is a junction."), pecas=["Graph", "add_edge", '"Paraná do Meio"', "DiGraph"], **MAIS),
        numero(("Cinco vilas são ligadas em fila: A, B, C, D, E, só com a vizinha. Quantas **arestas** tem essa rede?", "Five villages are linked in a row: A, B, C, D, E, each only to the next. How many **edges** does this network have?"), 4,
               [("Desenhe cinco pontos e ligue em fila.", "Draw five dots and join them in a row."), ("Entre cada par seguido há um trecho.", "There is one stretch between each pair."), ("Três vilas em fila: 2 arestas.", "Three villages in a row: 2 edges.")],
               ("A–B, B–C, C–D e D–E: quatro.", "A–B, B–C, C–D and D–E: four."), erros=[(5, "Cinco são os nós.", "Five is the number of nodes.")]),
        escolha(("Dois rios passam um por cima do outro no desenho, mas não se encontram: um é canal suspenso. Na rede, eles se ligam?", "Two rivers cross in the drawing but never meet: one is a raised canal. In the network, are they connected?"), [
            op("Não: sem encontro de verdade, não há nó ali", "No: without a real meeting, there is no node there", "Rede é sobre conexão, não sobre desenho.", "A network is about connection, not drawing.", True),
            op("Sim: onde duas linhas se cruzam no mapa sempre há ligação", "Yes: wherever two lines cross on the map there is a link", "É assim que o GPS manda alguém saltar de um viaduto.", "That is how a GPS tells someone to jump off a flyover."),
            op("Só se tiverem o mesmo nome", "Only if they share a name", "Nome não faz ninguém trocar de canal.", "A name does not let anyone change canals.")],
            [("Um barco consegue passar de um para o outro?", "Can a boat get from one to the other?"), ("Se não consegue, não há ligação.", "If it cannot, there is no link."), ("Viaduto e avenida por baixo: cruzam no mapa, não na rede.", "A flyover and the road beneath: they cross on the map, not in the network.")],
            ("Cruzar no papel não é o mesmo que se conectar.", "Crossing on paper is not the same as connecting.")),
    ], ("Rede = **nós** (portos) + **arestas** (trechos), cada aresta com suas informações.", "Network = **nodes** (ports) + **edges** (stretches), each edge with its information.")),

    licao(("O caminho mais curto", "The shortest path"), 6, [
        ideia(("Curto em quê?", "Short in what?"), [
            ("O `shortest_path` acha o melhor caminho. Sem mais nada, ele conta **paradas**. Com `weight=\"km\"`, soma quilômetros. O **peso** é o que você quer gastar menos.", "`shortest_path` finds the best path. On its own it counts **stops**. With `weight=\"km\"` it adds up kilometres. The **weight** is what you want to spend least of.")],
            trecho=P('nx.shortest_path(rede, "A", "F", weight="km")', 'nx.shortest_path(network, "A", "F", weight="km")'),
            termo=(("Peso", "Weight"), ("O custo de passar por uma aresta: quilômetros, minutos, combustível.", "The cost of using an edge: kilometres, minutes, fuel."))),
        ideia(("Dijkstra, em uma frase", "Dijkstra in one sentence"), [
            ("O computador sai da origem e vai sempre pelo porto **mais barato ainda não visitado**, até chegar. Se nenhum peso é negativo, o resultado é garantido.", "The computer leaves the start and always moves on from the **cheapest port not yet visited**, until it arrives. If no weight is negative, the result is guaranteed.")], quem="siri"),
    ], [
        banca(("Leve o barco da **Boca do Igarapé** à **Barra do Boto** gastando o mínimo de **quilômetros**.", "Take the boat from **Boca do Igarapé** to **Barra do Boto** using the fewest **kilometres**."),
              {"tipo": "rota", "mapa": RIO, "nos": NOS, "vias": ARCOS(), "de": "A", "para": "F", "criterio": "km",
               "ok": P("144 km por Tucumã e Samaúma. Repare no relógio: 5 horas e 3 minutos.", "144 km via Tucumã and Samaúma. Look at the clock: 5 hours and 3 minutes."), "dica": P("Some os quilômetros de cada caminho antes de escolher.", "Add up the kilometres of each path before choosing.")},
              [("Quantos caminhos diferentes chegam lá?", "How many different paths get there?"), ("Pelo norte, passando por Vila Tucumã, são 46 + 51 + 47.", "By the north, via Vila Tucumã, it is 46 + 51 + 47."), ("De duas estradas, 30 + 25 e 20 + 40, a primeira é mais curta: 55 contra 60.", "Of two roads, 30 + 25 and 20 + 40, the first is shorter: 55 against 60.")],
              ("O mais curto passa pelo norte.", "The shortest goes by the north.")),
        codigo(("Peça o caminho mais curto em quilômetros, da Boca do Igarapé à Vila Muiraquitã.", "Ask for the shortest path in kilometres, from Boca do Igarapé to Vila Muiraquitã."),
               CAB + '''
caminho = nx.shortest_path(rede, "Boca do Igarapé", ___, weight=___)
total = nx.path_weight(rede, caminho, "km")

print(" > ".join(caminho))
print(total, "km")
desenhar(list(rede.edges), tinta="mar", nome="«Trechos|Stretches»")
desenhar(caminho, tinta="urucum", nome="«Mais curto|Shortest»")''',
               CAB + '''
caminho = nx.shortest_path(rede, "Boca do Igarapé", "Vila Muiraquitã", weight="km")
total = nx.path_weight(rede, caminho, "km")

print(" > ".join(caminho))
print(total, "km")
desenhar(list(rede.edges), tinta="mar", nome="«Trechos|Stretches»")
desenhar(caminho, tinta="urucum", nome="«Mais curto|Shortest»")''',
               [('caminho[-1] == "Vila Muiraquitã"', "O destino é a Vila Muiraquitã.", "The destination is Vila Muiraquitã."),
                ('_usa(_codigo, "weight") and "weight=None" not in _codigo and total == 169 and re.search(r"shortest_path\\([^)]*weight\\s*=\\s*.km.", _codigo)', "O peso pedido é o de quilômetros: `weight=\"km\"`.", "The requested weight is kilometres: `weight=\"km\"`.")],
               [("O que você quer gastar menos?", "What do you want to spend least of?"), ("O destino entre aspas e `weight=\"km\"`.", "The destination in quotes and `weight=\"km\"`."), ("Menos pedágio: `nx.shortest_path(ruas, a, b, weight=\"pedagio\")`.", "Least toll: `nx.shortest_path(roads, a, b, weight=\"toll\")`.")],
               ("169 km por Paraná do Meio e Lago Verde.", "169 km via Paraná do Meio and Lago Verde."), pecas=['"Vila Muiraquitã"', '"km"', '"minutos"'], **MAIS),
        escolha(("Sem o `weight`, o que o `shortest_path` procura?", "Without `weight`, what does `shortest_path` look for?"), [
            op("O caminho com menos trechos", "The path with the fewest stretches", "Cada trecho vale 1, seja de 2 km ou de 200.", "Each stretch counts as 1, whether 2 km or 200.", True),
            op("O caminho com menos quilômetros", "The path with the fewest kilometres", "Ele não adivinha qual informação usar.", "It does not guess which information to use."),
            op("Nada, dá erro", "Nothing, it fails", "Ele roda sem reclamar. Por isso engana.", "It runs without complaint. That is why it misleads.")],
            [("O que sobra para contar se ninguém disse o peso?", "What is left to count if nobody gave a weight?"), ("O número de arestas.", "The number of edges."), ("No metrô: menos estações nem sempre é menos tempo.", "On the underground: fewer stations is not always less time.")],
            ("Sem peso, “curto” quer dizer “com menos paradas”.", "Without a weight, “short” means “fewest stops”.")),
    ], ("`shortest_path(rede, origem, destino, weight=\"km\")`. **O peso é a pergunta.**", "`shortest_path(network, start, end, weight=\"km\")`. **The weight is the question.**")),

    licao(("Curto ou rápido?", "Short or fast?"), 6, [
        ideia(("A corredeira", "The rapids"), [
            ("Entre Samaúma e Barra do Boto há uma corredeira: 47 km que levam mais de duas horas. O caminho mais curto passa bem ali.", "Between Samaúma and Barra do Boto there are rapids: 47 km taking over two hours. The shortest path goes right through them."),
            ("Trocar o peso de `km` para `minutos` pode mudar a rota inteira.", "Changing the weight from `km` to `minutes` can change the whole route.")]),
        ideia(("Simulado não é medido", "Simulated is not measured"), [
            ("Os minutos daqui vêm de uma conta: distância dividida pela velocidade média do barco. Na vida real mudam com a carga, a chuva e o piloto. Diga sempre de onde veio o tempo.", "The minutes here come from a sum: distance divided by the boat's average speed. In real life they change with load, rain and pilot. Always say where the time came from.")], quem="iara",
            termo=(("Tempo simulado", "Simulated time"), ("Tempo calculado com uma velocidade suposta, não cronometrado.", "Time computed from an assumed speed, not timed with a clock."))),
    ], [
        banca(("Mesma viagem, agora com pressa: Boca do Igarapé até Barra do Boto em **menos minutos**.", "Same trip, now in a hurry: Boca do Igarapé to Barra do Boto in the **fewest minutes**."),
              {"tipo": "rota", "mapa": RIO, "nos": NOS, "vias": ARCOS(), "de": "A", "para": "F", "criterio": "min",
               "ok": P("157 km em 247 minutos. São 13 km a mais e 56 minutos a menos.", "157 km in 247 minutes. That is 13 km more and 56 minutes less."), "dica": P("Fuja da corredeira entre Samaúma e Barra do Boto.", "Avoid the rapids between Samaúma and Barra do Boto.")},
              [("Que trecho é lento para o tamanho dele?", "Which stretch is slow for its length?"), ("O caminho do sul, por Lago Verde, evita a corredeira.", "The southern way, via Lago Verde, avoids the rapids."), ("Avenida de 8 km a 60 km/h ganha de rua de 5 km a 20 km/h.", "An 8 km avenue at 60 km/h beats a 5 km street at 20 km/h.")],
              ("O mais rápido passa pelo sul.", "The fastest goes by the south."),
              previsao=(("O mais rápido será o mesmo caminho do mais curto?", "Will the fastest be the same path as the shortest?"), [("Sim, distância e tempo andam juntos", "Yes, distance and time go together"), ("Não, a corredeira muda tudo", "No, the rapids change everything")], 1, ("Um trecho lento basta para virar o resultado.", "One slow stretch is enough to flip the result."))),
        numero(("Um trecho tem **36 km** e o barco anda a **24 km/h**. Quantos **minutos** leva?", "A stretch is **36 km** and the boat does **24 km/h**. How many **minutes** does it take?"), 90,
               [("Quantas horas são 36 ÷ 24?", "How many hours is 36 ÷ 24?"), ("1,5 hora. Passe para minutos.", "1.5 hours. Turn it into minutes."), ("20 km a 40 km/h: 0,5 hora, ou 30 minutos.", "20 km at 40 km/h: 0.5 hour, or 30 minutes.")],
               ("36 ÷ 24 = 1,5 hora = 90 minutos.", "36 ÷ 24 = 1.5 hours = 90 minutes."), unidade=("min", "min"), erros=[(1.5, "Está em horas. A pergunta quer minutos.", "That is in hours. The question wants minutes."), (40, "Você dividiu ao contrário.", "You divided the wrong way round.")]),
        codigo(("Compare as duas rotas até Barra do Boto: a de menos quilômetros e a de menos minutos.", "Compare the two routes to Barra do Boto: fewest kilometres and fewest minutes."),
               CAB + '''
ida = ("Boca do Igarapé", "Barra do Boto")
curto = nx.shortest_path(rede, *ida, weight=___)
rapido = nx.shortest_path(rede, *ida, weight=___)

for nome, caminho in [("«curto|short»", curto), ("«rápido|fast»", rapido)]:
    km = nx.path_weight(rede, caminho, "km")
    minutos = nx.path_weight(rede, caminho, "minutos")
    print(nome, km, "km", minutos, "min", "«por|via»", " > ".join(caminho[1:-1]))

desenhar(curto, tinta="sol", nome="«Mais curto|Shortest»")
desenhar(rapido, tinta="urucum", nome="«Mais rápido|Fastest»")''',
               CAB + '''
ida = ("Boca do Igarapé", "Barra do Boto")
curto = nx.shortest_path(rede, *ida, weight="km")
rapido = nx.shortest_path(rede, *ida, weight="minutos")

for nome, caminho in [("«curto|short»", curto), ("«rápido|fast»", rapido)]:
    km = nx.path_weight(rede, caminho, "km")
    minutos = nx.path_weight(rede, caminho, "minutos")
    print(nome, km, "km", minutos, "min", "«por|via»", " > ".join(caminho[1:-1]))

desenhar(curto, tinta="sol", nome="«Mais curto|Shortest»")
desenhar(rapido, tinta="urucum", nome="«Mais rápido|Fastest»")''',
               [('nx.path_weight(rede, curto, "km") == 144', "O mais curto tem 144 km: o peso dele é `\"km\"`.", "The shortest is 144 km: its weight is `\"km\"`."),
                ('nx.path_weight(rede, rapido, "minutos") == 247', "O mais rápido leva 247 minutos: o peso dele é `\"minutos\"`.", "The fastest takes 247 minutes: its weight is `\"minutes\"`.")],
               [("Qual informação do trecho cada rota quer economizar?", "Which piece of information does each route want to save?"), ("Uma usa `\"km\"`, a outra `\"minutos\"`.", "One uses `\"km\"`, the other `\"minutes\"`."), ("Mais barato e mais confortável: `weight=\"preco\"` e `weight=\"baldeacoes\"`.", "Cheapest and most comfortable: `weight=\"price\"` and `weight=\"changes\"`.")],
               ("Duas respostas certas para duas perguntas diferentes.", "Two right answers to two different questions."), pecas=['"km"', '"minutos"'], **MAIS),
    ], ("O melhor caminho depende do **peso**. E minuto calculado é **simulado**: diga a velocidade que você supôs.", "The best path depends on the **weight**. And computed minutes are **simulated**: state the speed you assumed.")),

    licao(("Quando o rio fecha", "When the river closes"), 6, [
        ideia(("Restrição tira a aresta", "A restriction removes the edge"), [
            ("Na seca, alguns trechos ficam rasos demais. Na rede, trecho fechado é aresta que sai: `remove_edge`. O computador recalcula com o que sobrou.", "In the dry season some stretches get too shallow. In the network, a closed stretch is an edge removed: `remove_edge`. The computer recalculates with what is left.")],
            trecho=P('rede.remove_edge("Paraná do Meio", "Lago Verde")', 'network.remove_edge("Paraná do Meio", "Lago Verde")')),
        ideia(("Subir não é descer", "Upstream is not downstream"), [
            ("Contra a corrente o barco demora mais. Quando ida e volta têm pesos diferentes, use `DiGraph`: nele cada sentido é uma aresta.", "Against the current the boat takes longer. When going and coming have different weights, use `DiGraph`: there, each direction is an edge.")], quem="siri",
            termo=(("Rede direcionada", "Directed network"), ("Rede em que cada aresta tem sentido. Ida e volta podem ter pesos diferentes, ou só existir um lado.", "A network where each edge has a direction. Going and returning may have different weights, or only one may exist."))),
    ], [
        banca(("A seca fechou o trecho **Paraná do Meio – Lago Verde**. Refaça a rota mais **rápida** até Barra do Boto.", "Low water closed the stretch **Paraná do Meio – Lago Verde**. Redo the **fastest** route to Barra do Boto."),
              {"tipo": "rota", "mapa": RIO, "nos": NOS, "vias": ARCOS(("CE",)), "de": "A", "para": "F", "criterio": "min",
               "ok": P("Voltamos ao norte: 303 minutos, corredeira incluída. O barco leva 56 minutos a mais que na cheia.", "Back to the north: 303 minutes, rapids included. The boat takes 56 minutes longer than at high water."), "dica": P("Sem o sul, sobra passar por Porto Samaúma. Compare como chegar até lá.", "Without the south, you must go through Porto Samaúma. Compare the ways to get there.")},
              [("Que portos ainda chegam à Barra do Boto?", "Which ports still reach Barra do Boto?"), ("Tudo passa por Samaúma. Por Tucumã são 174 minutos até lá; por Paraná do Meio, 187.", "Everything goes through Samaúma. Via Tucumã it is 174 minutes to get there; via Paraná do Meio, 187."), ("Ponte caída: a pergunta vira “qual é o melhor desvio?”.", "Bridge down: the question becomes “what is the best detour?”.")],
              ("Uma aresta a menos, uma hora a mais.", "One edge fewer, one hour more.")),
        codigo(("Feche o trecho no código, confira se **ainda existe caminho** e recalcule os minutos.", "Close the stretch in code, check whether **a path still exists** and recompute the minutes."),
               CAB + '''
ida = ("Boca do Igarapé", "Barra do Boto")
antes = nx.shortest_path_length(rede, *ida, weight="minutos")

rede.___("Paraná do Meio", "Lago Verde")
print("«ainda chega?|still reachable?»", nx.___(rede, *ida))

caminho = nx.shortest_path(rede, *ida, weight="minutos")
depois = nx.path_weight(rede, caminho, "minutos")
print("«antes|before»:", antes, "min  «depois|after»:", depois, "min")
desenhar([("Paraná do Meio", "Lago Verde")], tinta="tinta", nome="«Fechado|Closed»")
desenhar(caminho, tinta="urucum", nome="«Nova rota|New route»")''',
               CAB + '''
ida = ("Boca do Igarapé", "Barra do Boto")
antes = nx.shortest_path_length(rede, *ida, weight="minutos")

rede.remove_edge("Paraná do Meio", "Lago Verde")
print("«ainda chega?|still reachable?»", nx.has_path(rede, *ida))

caminho = nx.shortest_path(rede, *ida, weight="minutos")
depois = nx.path_weight(rede, caminho, "minutos")
print("«antes|before»:", antes, "min  «depois|after»:", depois, "min")
desenhar([("Paraná do Meio", "Lago Verde")], tinta="tinta", nome="«Fechado|Closed»")
desenhar(caminho, tinta="urucum", nome="«Nova rota|New route»")''',
               [('rede.number_of_nodes() == 8', "Você tirou um porto inteiro. Só o trecho fechou: `remove_edge`.", "You removed a whole port. Only the stretch closed: `remove_edge`."),
                ('not rede.has_edge("Paraná do Meio", "Lago Verde")', "O trecho ainda está na rede.", "The stretch is still in the network."),
                ('"True" in _saida', "Falta perguntar se existe caminho, com `has_path`.", "You still have to ask whether a path exists, with `has_path`."),
                ('antes == 247 and depois == 303', "Eram 247 minutos e passaram a 303.", "It was 247 minutes and became 303.")],
               [("Fechou o porto ou o trecho?", "Did the port close, or the stretch?"), ("`remove_edge` tira o trecho; `has_path` pergunta se ainda dá para chegar.", "`remove_edge` removes the stretch; `has_path` asks whether you can still get there."), ("Rua em obra: `ruas.remove_edge(\"Praça\", \"Mercado\")`.", "Street works: `streets.remove_edge(\"Square\", \"Market\")`.")],
               ("Ainda dá para chegar, com 56 minutos a mais.", "You can still get there, 56 minutes later."), pecas=["remove_edge", "has_path", "remove_node"], **MAIS),
        numero(("O barco faz **20 km/h** em água parada e a corrente corre a **5 km/h**. Quantas **horas** leva para **subir** 45 km?", "The boat does **20 km/h** in still water and the current runs at **5 km/h**. How many **hours** does it take to go **up** 45 km?"), 3,
               [("Subindo, a corrente ajuda ou atrapalha?", "Going up, does the current help or hinder?"), ("20 − 5 = 15 km/h.", "20 − 5 = 15 km/h."), ("Descendo 50 km: 50 ÷ 25 = 2 horas.", "Going down 50 km: 50 ÷ 25 = 2 hours.")],
               ("45 ÷ 15 = 3 horas. Descendo seriam 1,8.", "45 ÷ 15 = 3 hours. Going down it would be 1.8."), unidade=("h", "h"), erros=[(1.8, "Esse é o tempo da descida, com a corrente a favor.", "That is the downstream time, with the current helping."), (2.25, "Faltou descontar a corrente.", "You forgot to subtract the current.")]),
    ], ("Fechou? `remove_edge`. Pergunte `has_path` antes de prometer. Ida e volta diferentes pedem `DiGraph`.", "Closed? `remove_edge`. Ask `has_path` before promising. Different ways out and back need `DiGraph`.")),
]

DESAFIO = licao(("As vacinas chegam geladas?", "Will the vaccines arrive cold?"), 12, [
    ideia(("Cinco horas de gelo", "Five hours of ice"), [
        ("A caixa térmica segura o frio por **5 horas**. As vacinas saem da Boca do Igarapé para a Barra do Boto. O piloto sempre fez o caminho mais curto.", "The cool box keeps cold for **5 hours**. The vaccines leave Boca do Igarapé for Barra do Boto. The pilot has always taken the shortest way."),
        ("Escolha a rota, diga por qual critério e o que acontece se o trecho do sul fechar.", "Choose the route, say by which criterion and what happens if the southern stretch closes.")], quem="iara"),
], [
    codigo(("Compare as duas rotas com o limite de **300 minutos** e escolha a que cumpre. Depois teste com o trecho do sul fechado.", "Compare both routes with the **300 minute** limit and choose the one that meets it. Then test with the southern stretch closed."),
           CAB + '''
ida = ("Boca do Igarapé", "Barra do Boto")
limite = ___ * 60

curto = nx.shortest_path(rede, *ida, weight="km")
rapido = nx.shortest_path(rede, *ida, weight="minutos")
for caminho in (curto, rapido):
    minutos = nx.path_weight(rede, caminho, "minutos")
    print(" > ".join(caminho), "|", minutos, "min |", "«chega gelada|arrives cold»" if minutos <= limite else "«passa do limite|over the limit»")

escolhido = ___

# e se o sul fechar? || what if the south closes?
seca = rede.copy()
seca.___("Paraná do Meio", "Lago Verde")
melhor_min = nx.shortest_path_length(seca, *ida, weight="minutos")
print("«na seca|low water»:", melhor_min, "min", melhor_min <= limite)

desenhar(curto, tinta="sol", nome="«Mais curto|Shortest»")
desenhar(escolhido, tinta="urucum", nome="«Escolhido|Chosen»")''',
           CAB + '''
ida = ("Boca do Igarapé", "Barra do Boto")
limite = 5 * 60

curto = nx.shortest_path(rede, *ida, weight="km")
rapido = nx.shortest_path(rede, *ida, weight="minutos")
for caminho in (curto, rapido):
    minutos = nx.path_weight(rede, caminho, "minutos")
    print(" > ".join(caminho), "|", minutos, "min |", "«chega gelada|arrives cold»" if minutos <= limite else "«passa do limite|over the limit»")

escolhido = rapido

# e se o sul fechar? || what if the south closes?
seca = rede.copy()
seca.remove_edge("Paraná do Meio", "Lago Verde")
melhor_min = nx.shortest_path_length(seca, *ida, weight="minutos")
print("«na seca|low water»:", melhor_min, "min", melhor_min <= limite)

desenhar(curto, tinta="sol", nome="«Mais curto|Shortest»")
desenhar(escolhido, tinta="urucum", nome="«Escolhido|Chosen»")''',
           [('limite == 300', "O gelo dura 5 horas, e os trechos estão em minutos.", "The ice lasts 5 hours, and the stretches are in minutes."),
            ('nx.path_weight(rede, escolhido, "minutos") <= limite', "O caminho escolhido passa das 5 horas. A vacina chega quente.", "The chosen path takes over 5 hours. The vaccine arrives warm."),
            ('rede.number_of_edges() == 12 and seca.number_of_edges() == 11', "Feche o trecho só na cópia `seca`, sem mexer na rede da cheia.", "Close the stretch only in the `dry` copy, leaving the high-water network alone."),
            ('melhor_min == 303', "Na seca o melhor tempo é de 303 minutos.", "At low water the best time is 303 minutes.")],
           [("O limite é de tempo. Qual das duas rotas olha para o tempo?", "The limit is about time. Which of the two routes looks at time?"), ("`5 * 60`, `rapido`, e `remove_edge` na cópia.", "`5 * 60`, `fastest`, and `remove_edge` on the copy."), ("Ônibus com limite de 40 minutos: compare `minutos <= 40` para cada linha.", "A bus with a 40 minute limit: compare `minutes <= 40` for each line.")],
           ("Pela cheia chega gelada, com 53 minutos de folga. Na seca passa 3 minutos do limite.", "At high water it arrives cold, with 53 minutes to spare. At low water it goes 3 minutes over."), pecas=["5", "rapido", "curto", "remove_edge"], **MAIS),
    escolha(("Na seca, a rota leva 303 minutos e o gelo dura 300. Qual plano é responsável?", "At low water the route takes 303 minutes and the ice lasts 300. Which plan is responsible?"), [
        op("Trocar o gelo em Porto Samaúma, a 174 minutos da saída", "Change the ice at Porto Samaúma, 174 minutes from the start", "Dois trechos dentro do limite, com folga.", "Two legs within the limit, with room to spare.", True),
        op("Ir assim mesmo: 3 minutos é pouco e o gelo costuma durar mais", "Go anyway: 3 minutes is very little and ice usually lasts a bit longer", "O tempo é simulado. Uma chuva come mais que 3 minutos.", "The time is simulated. A shower eats more than 3 minutes."),
        op("Escrever 299 no relatório", "Write 299 in the report", "A vacina não lê relatório.", "Vaccines do not read reports.")],
        [("O tempo simulado acerta no minuto?", "Is the simulated time accurate to the minute?"), ("Procure o plano que ainda funciona se atrasar um pouco.", "Look for the plan that still works with a small delay."), ("Voo com conexão de 5 minutos: no papel dá certo.", "A flight with a 5 minute connection: on paper it works.")],
        ("Plano bom tem folga para o que o modelo não sabe.", "A good plan leaves room for what the model does not know.")),
    escolha(("Como explicar ao piloto a troca de rota?", "How should the change of route be explained to the pilot?"), [
        op("“O caminho do sul tem 13 km a mais e uns 56 minutos a menos, pela velocidade média do barco com o rio cheio.”", "“The southern way is 13 km longer and about 56 minutes quicker, at the boat's average speed with the river high.”", "Diz o que se ganha, o que se perde e em que condição.", "It says what is gained, what is lost and under which condition.", True),
        op("“O computador comparou todas as rotas possíveis e escolheu a do sul; pode confiar e seguir.”", "“The computer compared every possible route and chose the southern one; just trust it and go.”", "O computador seguiu o peso que você escolheu.", "The computer followed the weight you chose."),
        op("“O sul é sempre melhor.”", "“The south is always better.”", "Na seca ele fecha.", "At low water it closes.")],
        [("O piloto conhece o rio. O que ele precisa saber da sua conta?", "The pilot knows the river. What do they need to know about your sum?"), ("Critério, ganho, custo e condição.", "Criterion, gain, cost and condition."), ("“Pelo anel viário são 6 km a mais e 10 minutos a menos fora do horário de pico.”", "“By the ring road it is 6 km more and 10 minutes less outside rush hour.”")],
        ("Defenda a rota pelo critério, com a condição junto.", "Defend the route by its criterion, with the condition attached.")),
], ("A rota defendida tem **critério, custo e condição**. Se o rio mudar, a resposta muda.", "A defended route has a **criterion, a cost and a condition**. If the river changes, so does the answer."), quem="iara")
DESAFIO["entrega"] = P("As vacinas chegam geladas pela rota do sul, e há um plano para a seca.", "The vaccines arrive cold by the southern route, and there is a plan for the dry season.")
