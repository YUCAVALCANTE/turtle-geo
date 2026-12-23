"""Mundo 02 · Distance: distância na Terra curva, unidades e o tremor do GPS."""
from base import P, banca, cam, codigo, escolha, forma, ideia, km, licao, numero, op, ponto

from .lugares import CAPITAIS, JANELA, VILAS

MUNDO = {"numero": "02", "nome": "Distance", "lugar": "jangada", "titulo": P("A jangada e o quilômetro", "The raft and the kilometre"),
         "abertura": P("Grau não é distância. Para saber o quanto falta, é preciso lembrar que a Terra é redonda.", "A degree is not a distance. To know how far is left, remember that Earth is round."),
         "competencia": P("Distância na Terra curva, GPS e unidades", "Distance on a curved Earth, GPS and units")}
ENS = {"base": "enseada", "janela": JANELA}
C = CAPITAIS
HAV = '''import math

def distancia_km(a, b):
    lat1, lon1 = math.radians(a[0]), math.radians(a[1])
    lat2, lon2 = math.radians(b[0]), math.radians(b[1])
    x = (math.sin((lat2 - lat1) / 2) ** 2
         + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2)
    return 2 * 6371 * math.asin(math.sqrt(x))
'''

LICOES = [
    licao(("Um grau encolhe", "A degree shrinks"), 4, [
        ideia(("Quanto vale um grau?", "How much is a degree?"), [
            ("Subir ou descer 1° de **latitude** anda sempre perto de **111 km**, em qualquer lugar do mundo.", "Going up or down 1° of **latitude** always covers about **111 km**, anywhere in the world."),
            ("Já 1° de **longitude** depende de onde você está. As linhas de longitude se encontram nos polos, então o espaço entre elas vai fechando.", "But 1° of **longitude** depends on where you are. Longitude lines meet at the poles, so the gap between them closes up.")],
            termo=(("Grau", "Degree"), ("Medida de ângulo. Só vira distância quando se sabe a latitude.", "A measure of angle. It only becomes a distance once you know the latitude."))),
        ideia(("A conta do encolhimento", "The shrinking sum"), [
            ("O tamanho de 1° de longitude é 111 km vezes o **cosseno** da latitude. No Equador, cosseno 1: vale 111 km. A 60°, cosseno 0,5: vale metade.", "The size of 1° of longitude is 111 km times the **cosine** of the latitude. At the Equator the cosine is 1: 111 km. At 60° it is 0.5: half of that.")], quem="siri",
            trecho=P("import math\nmath.cos(math.radians(60))  # 0.5", "import math\nmath.cos(math.radians(60))  # 0.5")),
    ], [
        numero(("De Natal (latitude -5,8) até a altura de Recife (latitude -8,1), indo reto para o sul. Quantos **quilômetros** são, usando 111 km por grau?", "From Natal (latitude -5.8) down to Recife's level (latitude -8.1), going straight south. How many **kilometres** is that, using 111 km per degree?"), 255.3,
               [("Quantos graus separam as duas latitudes?", "How many degrees separate the two latitudes?"), ("8,1 menos 5,8 dá 2,3 graus.", "8.1 minus 5.8 is 2.3 degrees."), ("De -10 a -13 seriam 3 graus: 3 × 111 = 333 km.", "From -10 to -13 it would be 3 degrees: 3 × 111 = 333 km.")],
               ("2,3 graus × 111 km = 255 km.", "2.3 degrees × 111 km = 255 km."), tol=1.5, unidade=("km", "km"),
               erros=[(2.3, "2,3 é a diferença em **graus**. Falta transformar em quilômetros.", "2.3 is the difference in **degrees**. It still has to become kilometres.", .05), (1542.9, "Você somou as latitudes. A distância sai da diferença entre elas.", "You added the latitudes. The distance comes from the difference.", 3)]),
        codigo(("Calcule quantos quilômetros tem 1° de longitude em cada cidade. Complete a conta com o cosseno da latitude.", "Work out how many kilometres 1° of longitude has at each city. Complete the sum with the cosine of the latitude."),
               '''import math

cidades = {"Macapá": 0.0, "Natal": -5.8, "Porto Alegre": -30.0, "Ushuaia": -54.8}

for nome, lat in cidades.items():
    km_grau = 111 * math.___(math.radians(___))
    print(nome, round(km_grau, 1), "km")''',
               '''import math

cidades = {"Macapá": 0.0, "Natal": -5.8, "Porto Alegre": -30.0, "Ushuaia": -54.8}

for nome, lat in cidades.items():
    km_grau = 111 * math.cos(math.radians(lat))
    print(nome, round(km_grau, 1), "km")''',
               [('"-" not in _saida', "Saiu distância negativa. O **cosseno** não faz isso aqui; o seno faz.", "A distance came out negative. The **cosine** does not do that here; the sine does."),
                ('"111.0" in _saida', "No Equador o grau vale os 111 km inteiros. Confira a função usada.", "At the Equator a degree is worth the full 111 km. Check the function used."),
                ('"96.1" in _saida and "64.0" in _saida', "A conta precisa usar a latitude de cada cidade, que está em `lat`.", "The sum must use each city's latitude, which is in `lat`.")],
               [("Qual função dá 1 no Equador e 0 no polo?", "Which function gives 1 at the Equator and 0 at the pole?"), ("O cosseno: `math.cos`. Ele quer radianos, por isso o `math.radians` em volta.", "The cosine: `math.cos`. It wants radians, hence the `math.radians` around it."), ("Para uma latitude só: `111 * math.cos(math.radians(45))` dá 78,5.", "For a single latitude: `111 * math.cos(math.radians(45))` gives 78.5.")],
               ("Em Ushuaia, o mesmo grau vale quase a metade do que vale em Macapá.", "In Ushuaia the same degree is worth about half of what it is in Macapá."), pecas=["cos", "sin", "lat", "nome"], semMapa=True),
        escolha(("Dois barcos andam 1° de longitude para leste: um em Macapá, outro em Porto Alegre. Qual andou mais?", "Two boats travel 1° of longitude east: one at Macapá, one at Porto Alegre. Which went further?"), [
            op("O de Macapá", "The Macapá one", "No Equador os meridianos estão mais afastados: 111 km contra uns 96.", "At the Equator the meridians are furthest apart: 111 km against about 96.", True),
            op("O de Porto Alegre", "The Porto Alegre one", "É o contrário: quanto mais longe do Equador, mais juntas ficam as linhas.", "The other way round: the further from the Equator, the closer the lines."),
            op("Andaram igual, 1° é 1°", "The same, 1° is 1°", "O ângulo é igual, o chão percorrido não.", "The angle is the same, the ground covered is not.")],
            [("Onde as linhas de longitude ficam mais afastadas?", "Where are longitude lines furthest apart?"), ("Elas se encontram nos polos.", "They meet at the poles."), ("Entre Belém e Buenos Aires, 1° vale mais em Belém, que fica perto do Equador.", "Between Belém and Buenos Aires, 1° is worth more in Belém, near the Equator.")],
            ("Grau de longitude encolhe na direção dos polos.", "Degrees of longitude shrink towards the poles.")),
    ], ("1° de latitude ≈ **111 km** sempre. 1° de longitude ≈ 111 km × **cosseno da latitude**.", "1° of latitude ≈ **111 km** always. 1° of longitude ≈ 111 km × **cosine of the latitude**.")),

    licao(("A linha mais curta é curva", "The shortest line is a curve"), 6, [
        ideia(("Medir por cima da esfera", "Measuring over the sphere"), [
            ("Num papel, a menor distância é uma linha reta. Na Terra, é um arco. Para medir esse arco usa-se a fórmula de **haversine**.", "On paper, the shortest distance is a straight line. On Earth it is an arc. To measure that arc we use the **haversine** formula."),
            ("Ninguém precisa decorar. O que importa é saber o que entra (dois pontos em graus) e o que sai (quilômetros).", "Nobody has to memorise it. What matters is what goes in (two points in degrees) and what comes out (kilometres).")],
            termo=(("Haversine", "Haversine"), ("Fórmula que calcula a distância entre dois pontos por cima de uma esfera do tamanho da Terra.", "Formula for the distance between two points over a sphere the size of Earth."))),
        ideia(("O erro de quem usa Pitágoras em graus", "The Pythagoras-in-degrees mistake"), [
            ("Fazer a raiz de `(diferença de lat)² + (diferença de lon)²` devolve um número em **graus**. Ele não é quilômetro nem metro, e nem dá para comparar dois deles com justiça.", "Taking the root of `(lat difference)² + (lon difference)²` returns a number in **degrees**. It is not kilometres or metres, and you cannot even compare two of them fairly.")], quem="iara"),
    ], [
        codigo(("A função já está pronta. Use-a para medir Natal até Recife e Natal até Salvador.", "The function is ready. Use it to measure Natal to Recife and Natal to Salvador."),
               HAV + '''
natal = (-5.8, -35.2)
recife = (-8.1, -34.9)
salvador = (-13.0, -38.5)

km_recife = distancia_km(natal, ___)
km_salvador = ___
print("Recife:", round(km_recife), "km")
print("Salvador:", round(km_salvador), "km")
imprimir([natal, recife, salvador], tinta="urucum", linha=True)''',
               HAV + '''
natal = (-5.8, -35.2)
recife = (-8.1, -34.9)
salvador = (-13.0, -38.5)

km_recife = distancia_km(natal, recife)
km_salvador = distancia_km(natal, salvador)
print("Recife:", round(km_recife), "km")
print("Salvador:", round(km_salvador), "km")
imprimir([natal, recife, salvador], tinta="urucum", linha=True)''',
               [('km_recife > 1', "A distância até Recife deu quase zero: você mediu de Natal até Natal.", "The distance to Recife is almost zero: you measured Natal to Natal."),
                (f'_perto(km_recife, {km(C["Natal"], C["Recife"]):.2f}, .01)', "Natal a Recife deveria dar perto de 258 km.", "Natal to Recife should be about 258 km."),
                (f'_perto(km_salvador, {km(C["Natal"], C["Salvador"]):.2f}, .01)', "Confira os dois pontos da segunda medida: de `natal` até `salvador`.", "Check the two points in the second measure: from `natal` to `salvador`.")],
               [("O que a função recebe entre os parênteses?", "What does the function take between its brackets?"), ("Dois pontos: o de partida e o de chegada, separados por vírgula.", "Two points: the start and the end, separated by a comma."), ("De Recife a Salvador seria `distancia_km(recife, salvador)`.", "From Recife to Salvador it would be `distance_km(recife, salvador)`.")],
               ("São 258 km até Recife e 879 km até Salvador, por cima da curva da Terra.", "It is 258 km to Recife and 879 km to Salvador, over the curve of the Earth."), pecas=["recife", "salvador", "distancia_km(natal, salvador)", "natal"],
               painel={"base": "brasil", "janela": [-46, -17, -30, -2]}),
        escolha(("Alguém calculou a distância entre duas vilas com Pitágoras direto nos graus e obteve **0,21**. O que esse número é?", "Someone worked out the distance between two villages with Pythagoras straight on the degrees and got **0.21**. What is that number?"), [
            op("Um valor em graus, que não serve como distância", "A value in degrees, useless as a distance", "Nem quilômetro nem metro. É preciso haversine ou uma projeção em metros.", "Neither kilometres nor metres. You need haversine or a projection in metres.", True),
            op("0,21 km, porque o Pitágoras sempre dá a distância em quilômetros", "0.21 km, because Pythagoras always gives a distance in kilometres", "Nada na conta transformou graus em quilômetros.", "Nothing in the sum turned degrees into kilometres."),
            op("21 km", "21 km", "Multiplicar por 100 não troca a unidade. O acerto seria coincidência.", "Multiplying by 100 does not change the unit. It would be a coincidence.")],
            [("Qual era a unidade dos números que entraram na conta?", "What was the unit of the numbers that went in?"), ("Raiz de graus ao quadrado continua em graus.", "The root of squared degrees is still in degrees."), ("Se entrasse metro, sairia metro. Entrou grau, saiu grau.", "If metres went in, metres would come out. Degrees in, degrees out.")],
            ("Pitágoras só mede bem quando as coordenadas estão em metros.", "Pythagoras only measures well when coordinates are in metres.")),
        numero(("Um avião vai de Natal a Brasília e a tela mostra **1.776 km**. A 800 km por hora, quantas **horas** leva? (uma casa decimal)", "A plane flies from Natal to Brasília and the screen shows **1,776 km**. At 800 km per hour, how many **hours** does it take? (one decimal)"), 2.2,
               [("Tempo é distância dividida por velocidade.", "Time is distance divided by speed."), ("1776 dividido por 800.", "1776 divided by 800."), ("900 km a 600 km/h: 900 ÷ 600 = 1,5 hora.", "900 km at 600 km/h: 900 ÷ 600 = 1.5 hours.")],
               ("1776 ÷ 800 ≈ 2,2 horas, sem contar subida e pouso.", "1776 ÷ 800 ≈ 2.2 hours, not counting take-off and landing."), tol=.05, unidade=("horas", "hours"), erros=[(.46, "A divisão está ao contrário: é distância por velocidade.", "The division is upside down: distance over speed.", .05)]),
    ], ("Entre dois pontos em graus, meça com **haversine**. Pitágoras em graus dá um número sem sentido.", "Between two points in degrees, measure with **haversine**. Pythagoras in degrees gives a meaningless number.")),

    licao(("Diga a unidade", "Say the unit"), 4, [
        ideia(("Número sem unidade é meio número", "A number without a unit is half a number"), [
            ("“A praia fica a 3.” Três o quê? Metros, quilômetros, milhas náuticas, minutos de barco? No mar, os mapas usam a **milha náutica**: 1.852 metros.", "“The beach is 3 away.” Three what? Metres, kilometres, nautical miles, minutes by boat? At sea, charts use the **nautical mile**: 1,852 metres.")],
            termo=(("Milha náutica", "Nautical mile"), ("1.852 metros. Nasceu do grau: é um sexagésimo de um grau de latitude.", "1,852 metres. It was born from the degree: one sixtieth of a degree of latitude."))),
        ideia(("Ponha a unidade no nome", "Put the unit in the name"), [
            ("Em Python, um número não sabe se é metro ou quilômetro. O truque é escrever isso no nome da variável: `raio_m`, `rota_km`.", "In Python, a number does not know if it is metres or kilometres. The trick is to write it in the variable name: `radius_m`, `route_km`.")], quem="siri",
            trecho=P("rota_km = 7.5\nrota_m = rota_km * 1000", "route_km = 7.5\nroute_m = route_km * 1000")),
    ], [
        banca(("Que unidade combina com cada medida?", "Which unit suits each measurement?"),
              {"tipo": "classificar", "categorias": [{"id": "m", "texto": P("Metros", "Metres")}, {"id": "km", "texto": P("Quilômetros", "Kilometres")}, {"id": "g", "texto": P("Graus", "Degrees")}], "itens": [
                  {"texto": P("Largura de uma rua", "Width of a street"), "certa": "m", "fb": P("Uma rua tem uns 8 metros. Em quilômetros seria 0,008.", "A street is about 8 metres wide. In kilometres that is 0.008.")},
                  {"texto": P("Distância entre duas capitais", "Distance between two state capitals"), "certa": "km", "fb": P("São centenas de milhares de metros: quilômetro fica legível.", "It is hundreds of thousands of metres: kilometres are easier to read.")},
                  {"texto": P("O valor `-35.48` que veio do GPS", "The value `-35.48` that came from the GPS"), "certa": "g", "fb": P("É uma longitude, um ângulo. Ainda não é distância.", "It is a longitude, an angle. It is not a distance yet.")},
                  {"texto": P("Erro de um celular ao ar livre", "Error of a phone outdoors"), "certa": "m", "fb": P("Fica em torno de 3 a 10 metros.", "It is around 3 to 10 metres.")}]},
              [("Que tamanho a coisa tem de verdade?", "How big is the thing really?"), ("Coordenada é ângulo; rua e erro de celular são pequenos.", "A coordinate is an angle; a street and a phone's error are small."), ("Altura de um coqueiro: metros. Comprimento do rio São Francisco: quilômetros.", "Height of a palm tree: metres. Length of the São Francisco river: kilometres.")],
              ("A unidade certa deixa o número fácil de imaginar.", "The right unit makes the number easy to picture.")),
        numero(("A carta náutica diz que o recife fica a **5 milhas náuticas**. Quantos **quilômetros** são?", "The nautical chart says the reef is **5 nautical miles** away. How many **kilometres** is that?"), 9.26,
               [("Quantos metros tem uma milha náutica?", "How many metres are in a nautical mile?"), ("5 × 1.852 metros. Depois divida por mil.", "5 × 1,852 metres. Then divide by a thousand."), ("2 milhas: 2 × 1852 = 3704 m = 3,704 km.", "2 miles: 2 × 1852 = 3704 m = 3.704 km.")],
               ("5 × 1.852 = 9.260 metros, ou 9,26 km.", "5 × 1,852 = 9,260 metres, or 9.26 km."), tol=.05, unidade=("km", "km"),
               erros=[(9260, "Isso é em **metros**. O pedido é em quilômetros.", "That is in **metres**. The request is in kilometres.", 5), (8.05, "Você usou a milha terrestre, de 1.609 m. No mar é 1.852 m.", "You used the land mile, 1,609 m. At sea it is 1,852 m.", .05)]),
        codigo(("O alcance do rádio é de **6 milhas náuticas**. Descubra quais barcos conseguem falar com o farol, convertendo tudo para quilômetros.", "The radio reaches **6 nautical miles**. Find out which boats can talk to the lighthouse, converting everything to kilometres."),
               '''barcos_km = {"Estrela": 7.9, "Maré Alta": 14.2, "Peixinho": 10.8, "Vento Sul": 11.6}

alcance_km = 6 * ___

for nome, km in barcos_km.items():
    if km ___ alcance_km:
        print(nome, "«ouve o farol|hears the lighthouse»")''',
               '''barcos_km = {"Estrela": 7.9, "Maré Alta": 14.2, "Peixinho": 10.8, "Vento Sul": 11.6}

alcance_km = 6 * 1.852

for nome, km in barcos_km.items():
    if km <= alcance_km:
        print(nome, "«ouve o farol|hears the lighthouse»")''',
               [('alcance_km < 1000', "O alcance ficou em metros, mas os barcos estão em quilômetros. Compare na mesma unidade.", "The reach is in metres, but the boats are in kilometres. Compare in the same unit."),
                ('_perto(alcance_km, 11.112, .001)', "Uma milha náutica tem 1,852 km.", "A nautical mile is 1.852 km."),
                ('"Maré Alta" not in _saida', "Saíram os barcos que estão longe. Confira o sinal da comparação.", "The far boats came out. Check the comparison sign."),
                ('"Peixinho" in _saida and "Estrela" in _saida and "Vento Sul" not in _saida', "Dois barcos ouvem: Estrela e Peixinho.", "Two boats can hear: Estrela and Peixinho.")],
               [("Quanto vale uma milha náutica em quilômetros?", "How long is a nautical mile in kilometres?"), ("1.852 metros são `1.852` quilômetros (no Python a vírgula é um ponto).", "1,852 metres are `1.852` kilometres."), ("Com 3 milhas: `3 * 1.852` dá 5,556 km; quem está a 5 km ouve porque `5 <= 5.556`.", "With 3 miles: `3 * 1.852` is 5.556 km; someone 5 km away hears because `5 <= 5.556`.")],
               ("O Vento Sul ficou de fora por meio quilômetro. Sem converter, ninguém entraria.", "Vento Sul missed out by half a kilometre. Without converting, nobody would get in."), pecas=["1.852", "1852", "<=", ">"], semMapa=True),
    ], ("Escreva a **unidade no nome** (`raio_m`, `rota_km`) e só compare medidas na mesma unidade.", "Write the **unit in the name** (`radius_m`, `route_km`) and only compare measures in the same unit.")),

    licao(("O GPS treme", "GPS wobbles"), 6, [
        ideia(("Parado, mas andando", "Still, but moving"), [
            ("Deixe o celular parado na areia e ele vai anotar pontos um pouco diferentes a cada segundo. O sinal vem de satélites e chega com um erro de alguns metros.", "Leave your phone still on the sand and it will record slightly different points each second. The signal comes from satellites and arrives with an error of a few metres."),
            ("Se você somar todos esses tremidos, a tartaruga que dormiu “andou” centenas de metros.", "Add up all those wobbles and the turtle that was asleep has “travelled” hundreds of metres.")],
            termo=(("Precisão do GPS", "GPS accuracy"), ("O tamanho do erro esperado. Um celular ao ar livre erra em geral de 3 a 10 metros.", "The size of the expected error. A phone outdoors is usually off by 3 to 10 metres."))),
        ideia(("Casas decimais demais", "Too many decimals"), [
            ("A quarta casa decimal de um grau vale uns **11 metros**; a quinta, 1 metro; a sexta, 11 centímetros. Escrever dez casas não melhora a medida, só finge precisão.", "The fourth decimal place of a degree is about **11 metres**; the fifth, 1 metre; the sixth, 11 centimetres. Writing ten places does not improve the measurement, it only fakes precision.")], quem="iara"),
    ], [
        escolha(("Um relatório diz que a tartaruga está em `-5.2087461938, -35.3341920571`, medido por um celular. O que é honesto escrever?", "A report says the turtle is at `-5.2087461938, -35.3341920571`, measured by a phone. What is honest to write?"), [
            op("`-5.2087, -35.3342`, com erro de cerca de 10 metros", "`-5.2087, -35.3342`, with an error of about 10 metres", "Quatro casas dão uns 11 metros, do tamanho do erro do celular.", "Four places are about 11 metres, the size of the phone's error.", True),
            op("As dez casas, porque mais números é sempre mais precisão", "All ten places, because more digits always means more precision", "A décima casa mede menos que um grão de areia. O celular não enxerga isso.", "The tenth place is smaller than a grain of sand. The phone cannot see that."),
            op("`-5, -35`, para não errar", "`-5, -35`, to be safe", "Aí o erro passa de 30 quilômetros: já é outra vila.", "Then the error is over 30 kilometres: another village altogether.")],
            [("De quantos metros é o erro do celular?", "How many metres is the phone's error?"), ("4 casas ≈ 11 m; 5 casas ≈ 1 m; 1 casa ≈ 11 km.", "4 places ≈ 11 m; 5 places ≈ 1 m; 1 place ≈ 11 km."), ("Para o centro de uma cidade, 2 casas (cerca de 1 km) já bastam.", "For a city centre, 2 places (about 1 km) are enough.")],
            ("Guarde só as casas que a medida sustenta e diga o erro.", "Keep only the places the measurement supports, and state the error.")),
        codigo(("A trilha da Turtle tem tremidos: saltos menores que 10 metros não são movimento. Some só os trechos de **10 metros ou mais**.", "Turtle's track has wobbles: jumps under 10 metres are not movement. Add only the legs of **10 metres or more**."),
               '''saltos_m = [3.1, 48.0, 5.2, 61.5, 2.4, 4.9, 55.3, 7.7, 1.8, 40.2]

bruto_m = sum(saltos_m)

limpo_m = 0
for salto in saltos_m:
    if ___:
        limpo_m = limpo_m + ___

print("«somando tudo|adding everything»:", round(bruto_m, 1), "m")
print("«sem os tremidos|without wobbles»:", round(limpo_m, 1), "m")''',
               '''saltos_m = [3.1, 48.0, 5.2, 61.5, 2.4, 4.9, 55.3, 7.7, 1.8, 40.2]

bruto_m = sum(saltos_m)

limpo_m = 0
for salto in saltos_m:
    if salto >= 10:
        limpo_m = limpo_m + salto

print("«somando tudo|adding everything»:", round(bruto_m, 1), "m")
print("«sem os tremidos|without wobbles»:", round(limpo_m, 1), "m")''',
               [('not _perto(limpo_m, 25.1)', "Você somou justamente os tremidos. Inverta a comparação.", "You added exactly the wobbles. Flip the comparison."),
                ('limpo_m != 4', "Você contou os trechos. O pedido é somar os metros de cada um.", "You counted the legs. The request is to add up their metres."),
                ('_perto(limpo_m, 205, .001)', "O total sem tremidos deveria dar 205 metros.", "The total without wobbles should be 205 metres.")],
               [("Qual condição separa passo de tremido?", "What condition separates a step from a wobble?"), ("`salto >= 10` deixa passar só o que é movimento.", "`jump >= 10` lets only real movement through."), ("Para somar só notas azuis: `if nota >= 7: total = total + nota`.", "To add only passing marks: `if mark >= 7: total = total + mark`.")],
               ("O tremor inventava 25 metros em dez pontos. Num dia inteiro, viram quilômetros.", "The wobble made up 25 metres in ten points. Over a whole day that becomes kilometres."), pecas=["salto >= 10", "salto < 10", "salto", "1"], semMapa=True),
        numero(("Uma coordenada foi arredondada para **três casas decimais**. Se quatro casas valem 11 metros, de quantos **metros** é o passo com três?", "A coordinate was rounded to **three decimal places**. If four places are 11 metres, how many **metres** is the step with three?"), 110,
               [("Uma casa a menos deixa o passo maior ou menor?", "Does one place fewer make the step bigger or smaller?"), ("Cada casa multiplica por dez.", "Each place multiplies by ten."), ("De 5 casas (1,1 m) para 4 casas: 11 m. Dez vezes mais.", "From 5 places (1.1 m) to 4 places: 11 m. Ten times more.")],
               ("Dez vezes 11: cerca de 110 metros, um quarteirão.", "Ten times 11: about 110 metres, a city block."), tol=2, unidade=("metros", "metres"), erros=[(1.1, "Isso seria com cinco casas. Com menos casas o passo cresce.", "That would be five places. With fewer places the step grows.", .1)]),
    ], ("GPS de celular erra de **3 a 10 metros**. Quatro casas decimais bastam, e tremido não é caminhada.", "Phone GPS is off by **3 to 10 metres**. Four decimals are enough, and a wobble is not a walk.")),
]

R1 = [(-5.21, -35.33), (-5.17, -35.40), (-5.14, -35.52), (-5.14, -35.63)]
R2 = [(-5.21, -35.33), (-5.06, -35.36), (-5.03, -35.55), (-5.14, -35.63)]
S1 = sum(km(a, b) for a, b in zip(R1, R1[1:]))
S2 = sum(km(a, b) for a, b in zip(R2, R2[1:]))
ROTAS = '''
costa = [(-5.21, -35.33), (-5.17, -35.40), (-5.14, -35.52), (-5.14, -35.63)]
mar_aberto = [(-5.21, -35.33), (-5.06, -35.36), (-5.03, -35.55), (-5.14, -35.63)]
'''
FIMR = '''
print("«pela costa|along the coast»:", round(costa_km, 1), "km")
print("«por fora|offshore»:", round(aberto_km, 1), "km")
imprimir(costa, tinta="urucum", nome="«Pela costa|Along the coast»", linha=True)
imprimir(mar_aberto, tinta="mata", nome="«Por fora|Offshore»", linha=True)'''

DESAFIO = licao(("Duas rotas para casa", "Two routes home"), 10, [
    ideia(("Qual caminho a Turtle deve pegar?", "Which way should Turtle go?"), [
        ("Do Farol até Barra Nova existem duas rotas: uma pela costa e outra por fora, no mar aberto. A comunidade quer saber quantos quilômetros a Turtle economiza na mais curta.", "From the Lighthouse to Barra Nova there are two routes: one along the coast and one offshore, in open sea. The community wants to know how many kilometres Turtle saves on the shorter one."),
        ("O primeiro cálculo que chegou dizia “0,31 contra 0,48”. Alguém somou graus e esqueceu a unidade. Refaça.", "The first calculation that came in said “0.31 against 0.48”. Someone added degrees and forgot the unit. Do it again.")], quem="iara"),
], [
    codigo(("Some os trechos de cada rota, sempre de um ponto até o **seguinte**. A função do arco já está pronta.", "Add up the legs of each route, always from one point to the **next**. The arc function is ready."),
           HAV + ROTAS + '''
def comprimento_km(rota):
    total = 0
    for i in range(len(rota) - 1):
        total = total + distancia_km(rota[i], ___)
    return total

costa_km = comprimento_km(costa)
aberto_km = ___''' + FIMR,
           HAV + ROTAS + '''
def comprimento_km(rota):
    total = 0
    for i in range(len(rota) - 1):
        total = total + distancia_km(rota[i], rota[i + 1])
    return total

costa_km = comprimento_km(costa)
aberto_km = comprimento_km(mar_aberto)''' + FIMR,
           [('costa_km > 1', "A rota deu zero: você mediu cada ponto até ele mesmo. O seguinte é `i + 1`.", "The route is zero: you measured each point to itself. The next one is `i + 1`."),
            (f'_perto(costa_km, {S1:.3f}, .01)', f"A rota da costa deveria dar perto de {S1:.1f} km. Cada trecho vai do ponto `i` até o ponto `i + 1`.".replace(".", ",", 1), f"The coastal route should be about {S1:.1f} km. Each leg goes from point `i` to point `i + 1`."),
            (f'_perto(aberto_km, {S2:.3f}, .01)', "Falta medir a segunda rota com a mesma função.", "The second route still has to be measured with the same function.")],
           [("Um trecho liga quais dois pontos da lista?", "Which two points of the list does a leg join?"), ("O ponto `i` e o vizinho dele, `rota[i + 1]`.", "Point `i` and its neighbour, `route[i + 1]`."), ("Para somar degraus de uma escada: `abs(alturas[i + 1] - alturas[i])`.", "To add the steps of a staircase: `abs(heights[i + 1] - heights[i])`.")],
           ("As duas rotas medidas em quilômetros, trecho por trecho.", "Both routes measured in kilometres, leg by leg."), pecas=["rota[i + 1]", "rota[i]", "comprimento_km(mar_aberto)", "costa_km"], painel=ENS),
    numero((f"A costa tem **{S1:.1f} km** e o mar aberto, **{S2:.1f} km**. Quantos **quilômetros** a rota da costa economiza?".replace(".", ",", 2), f"The coast is **{S1:.1f} km** and the open sea **{S2:.1f} km**. How many **kilometres** does the coastal route save?"), round(round(S2, 1) - round(S1, 1), 1),
           [("Economia é diferença ou soma?", "Is saving a difference or a sum?"), ("A maior menos a menor.", "The larger minus the smaller."), ("Entre 50 e 42 km, a economia é 8 km.", "Between 50 and 42 km, the saving is 8 km.")],
           ("É a diferença entre as duas, em quilômetros.", "It is the difference between the two, in kilometres."), tol=.15, unidade=("km", "km")),
    escolha(("O que falta para poder dizer “vá pela costa”?", "What is missing before you can say “take the coast”?"), [
        op("Saber de corrente, redes e barcos: mais curta não é mais segura", "Knowing about currents, nets and boats: shorter is not safer", "A distância responde só uma parte da pergunta.", "Distance answers only part of the question.", True),
        op("Nada: o programa já comparou as rotas, e a menor distância é sempre a melhor", "Nothing: the program compared the routes, and the shortest is always best", "Medimos comprimento, não perigo nem esforço.", "We measured length, not danger or effort."),
        op("Medir de novo com dez casas decimais", "Measuring again with ten decimals", "Os pontos têm erro de metros. Mais casas não mudam a decisão.", "The points are off by metres. More places do not change the decision.")],
        [("O que a conta mediu, e o que ela não viu?", "What did the sum measure, and what did it not see?"), ("Mapa de distância não mostra corrente nem rede de pesca.", "A distance map does not show currents or fishing nets."), ("No carro, o caminho mais curto pode ter estrada de terra: a conta não conta isso.", "By car, the shortest way may be a dirt road: the sum does not tell you.")],
        ("Entregue o número com a unidade e com o que ele não mostra.", "Hand in the number with its unit and with what it does not show.")),
], ("Rota é a soma dos trechos, em **quilômetros**. E a mais curta nem sempre é a melhor.", "A route is the sum of its legs, in **kilometres**. And the shortest is not always the best."), quem="iara")
DESAFIO["entrega"] = P("A Turtle escolheu a rota sabendo quantos quilômetros tem cada uma, e a unidade está escrita no mapa.", "Turtle chose the route knowing how many kilometres each one has, and the unit is written on the map.")
