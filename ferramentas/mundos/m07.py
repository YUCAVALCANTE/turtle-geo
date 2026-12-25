"""Mundo 07 · Colors: contagem e taxa, classes, cor com sentido e legenda honesta."""
from base import P, arq, banca, cam, codigo, escolha, forma, geojson, ideia, licao, numero, op

from .lugares import JANELA_SERRA, SERRA

MUNDO = {"numero": "07", "nome": "Colors", "lugar": "casario", "titulo": P("O casario colorido", "The painted houses"),
         "abertura": P("Cor é afirmação. Uma casa pintada de vermelho forte diz “olhe para mim”, tenha ela razão ou não.", "Colour is a claim. A house painted deep red says “look at me”, whether it is right or not."),
         "competencia": P("Mapas temáticos: classes, normalização e legenda", "Thematic maps: classes, normalisation and legend")}
SER = {"janela": JANELA_SERRA, "fundo": "papel"}
GP = ("geopandas",)
FONTE = P("municípios e casos inventados, ano de 2025, CC BY-NC-SA.", "invented municipalities and cases, year 2025, CC BY-NC-SA.")
FM = geojson([({"type": "Polygon", "coordinates": [[list(p) for p in [*a, a[0]]]]}, {"codigo": c, "nome": n, "populacao": pop, "casos": k}) for c, n, pop, k, a in SERRA], "EPSG:4326")
MUN = arq(municipios=FM)
LE = 'import geopandas as gpd\n\nmunicipios = gpd.read_file("municipios.geojson")\n'


def _mapa(valor, nome, **mais):
    return cam("urucum", nome, [forma("Polygon", [[list(p) for p in [*a, a[0]]]], n, valor(pop, k)) for _, n, pop, k, a in SERRA], coluna=P("valor", "value"), **mais)


CONTA = lambda pop, k: k
TAXA = lambda pop, k: None if k is None else round(k / pop * 1000, 2)
POP = lambda pop, k: pop

LICOES = [
    licao(("Contagem ou taxa", "Count or rate"), 5, [
        ideia(("Mais gente, mais tudo", "More people, more of everything"), [
            ("Serra do Baião teve 284 casos de dengue; Três Umbus, 50. Parece claro onde está o problema. Só que na primeira moram 142 mil pessoas e na segunda, 7.600.", "Serra do Baião had 284 dengue cases; Três Umbus, 50. It seems clear where the problem is. But 142,000 people live in the first and 7,600 in the second."),
            ("Quase tudo que se conta cresce com a população: casos, farmácias, padarias. O mapa de contagens costuma virar um **mapa de onde mora gente**.", "Almost anything you count grows with population: cases, pharmacies, bakeries. A map of counts tends to become a **map of where people live**.")]),
        ideia(("Dividir para comparar", "Divide to compare"), [
            ("**Normalizar** é dividir pela base certa: casos por mil habitantes, árvores por km², vagas por criança.", "**Normalising** means dividing by the right base: cases per thousand people, trees per km², places per child.")], quem="iara",
            trecho=P("por_mil = casos / populacao * 1000", "per_thousand = cases / population * 1000"),
            termo=(("Taxa", "Rate"), ("Contagem dividida por uma base, como habitantes ou área. Permite comparar lugares de tamanhos diferentes.", "A count divided by a base, such as people or area. It lets you compare places of different sizes."))),
    ], [
        numero(("Três Umbus teve **50** casos e tem **7.600** habitantes. Quantos casos **por mil habitantes**? Use uma casa decimal.", "Três Umbus had **50** cases and has **7,600** people. How many cases **per thousand people**? Use one decimal."), 6.6,
               [("Quantos milhares de pessoas moram lá?", "How many thousands of people live there?"), ("50 ÷ 7.600 × 1.000.", "50 ÷ 7,600 × 1,000."), ("30 casos em 12.000 pessoas: 30 ÷ 12 = 2,5 por mil.", "30 cases in 12,000 people: 30 ÷ 12 = 2.5 per thousand.")],
               ("50 ÷ 7,6 = 6,6 por mil. Em Serra do Baião são 2,0.", "50 ÷ 7.6 = 6.6 per thousand. In Serra do Baião it is 2.0."), tol=.06, erros=[(.0066, "Essa é a parte por **uma** pessoa. Multiplique por mil.", "That is the share per **one** person. Multiply by a thousand.", .0002), (152, "Você dividiu a população pelos casos. É o contrário.", "You divided population by cases. It is the other way round.", 1)]),
        banca(("A verba vai para onde o **risco de adoecer** é maior. Com qual mapa você decide?", "Funds go where the **risk of falling ill** is highest. Which map do you decide with?"),
              {"tipo": "comparar", "mapa": {**SER, "rotulos": True}, "opcoes": [
                  {"rotulo": P("Casos", "Cases"), "mapa": {"camadas": [_mapa(CONTA, ("Casos em 2025", "Cases in 2025"))]}, "numeros": [[P("Mais escuro", "Darkest"), P("Serra do Baião, 284 casos", "Serra do Baião, 284 cases")]], "ok": False, "fb": P("Esse mapa é quase igual ao da população. Ele mostra onde há mais gente, não onde o risco é maior.", "This map is almost the same as the population one. It shows where more people are, not where risk is higher.")},
                  {"rotulo": P("População", "Population"), "mapa": {"camadas": [_mapa(POP, ("Habitantes", "People"))]}, "numeros": [[P("Mais escuro", "Darkest"), P("Serra do Baião, 142.000", "Serra do Baião, 142,000")]], "ok": False, "fb": P("Aqui nem aparece a doença. Compare com o mapa de casos: são parecidos, e é esse o aviso.", "The disease is not even here. Compare it with the cases map: they look alike, and that is the warning.")},
                  {"rotulo": P("Casos por mil habitantes", "Cases per thousand people"), "mapa": {"camadas": [_mapa(TAXA, ("Casos por mil habitantes, 2025", "Cases per thousand people, 2025"))]}, "numeros": [[P("Três Umbus", "Três Umbus"), P("6,6 por mil", "6.6 per thousand")], [P("Serra do Baião", "Serra do Baião"), P("2,0 por mil", "2.0 per thousand")]], "ok": True, "fb": P("A taxa compara o risco. Serra do Baião, a mais escura na contagem, fica entre as mais claras.", "The rate compares risk. Serra do Baião, darkest in the count, is among the lightest here.")}]},
              [("A pergunta é sobre quantas pessoas ou sobre a chance de cada uma?", "Is the question about how many people or about each person's chance?"), ("Chance pede divisão pela população.", "Chance calls for dividing by population."), ("Acidentes por estrada comparam melhor por mil veículos do que no total.", "Road accidents compare better per thousand vehicles than in total.")],
              ("Risco se compara com taxa.", "Risk is compared with rates."),
              previsao=(("O mapa de casos vai se parecer com qual?", "Which one will the cases map resemble?"), [("Com o de população", "The population map"), ("Com o de taxa", "The rate map"), ("Com nenhum dos dois", "Neither")], 0, ("Onde há mais gente, há mais casos. Por isso os dois se parecem.", "Where there are more people there are more cases. That is why they look alike."))),
        escolha(("A prefeitura quer saber **quantos leitos** de hospital vai precisar em cada município. Contagem ou taxa?", "The council wants to know **how many hospital beds** each municipality will need. Count or rate?"), [
            op("Contagem: cada doente precisa de um leito, não de uma fração", "Count: each patient needs a bed, not a fraction", "Para dimensionar recurso, o número absoluto é o que vale.", "To size resources, the absolute number is what matters.", True),
            op("Taxa, sempre: é o único jeito justo de comparar municípios de tamanho diferente", "Rate, always: it is the only fair way to compare municipalities of different sizes", "A taxa diz onde o risco é maior. Leito se compra por pessoa doente.", "The rate says where risk is higher. Beds are bought per sick person."),
            op("Nenhuma das duas", "Neither", "Sem número nenhum fica difícil comprar leito.", "With no number at all it is hard to buy beds.")],
            [("A pergunta é “quanto?” ou “qual a chance?”", "Is the question “how many?” or “what chance?”"), ("“Quantos leitos” é quantidade.", "“How many beds” is a quantity."), ("Para comprar merenda conta-se aluno; para comparar escolas, usa-se nota média.", "To buy school meals you count pupils; to compare schools you use average marks.")],
            ("Contagem dimensiona recurso. Taxa compara risco.", "Counts size resources. Rates compare risk.")),
    ], ("**Contagem** responde “quanto”. **Taxa** compara lugares de tamanhos diferentes. Diga sempre **por quanto**: por mil, por km².", "**Counts** answer “how many”. **Rates** compare places of different sizes. Always say **per what**: per thousand, per km².")),

    licao(("Onde cortar as classes", "Where to cut the classes"), 6, [
        ideia(("Quatro potes de tinta", "Four pots of ink"), [
            ("O mapa pinta com poucas cores, então cada valor cai numa **classe**. Quem escolhe os cortes muda o desenho, sem mexer em nenhum dado.", "The map prints with few colours, so each value falls in a **class**. Whoever picks the breaks changes the picture without touching any data.")],
            termo=(("Classe", "Class"), ("Faixa de valores pintada com a mesma cor.", "A range of values printed in the same colour."))),
        ideia(("Dois jeitos comuns", "Two common ways"), [
            ("**Intervalos iguais**: todas as faixas têm a mesma largura. Um valor muito alto empurra todo o resto para a cor mais clara.", "**Equal intervals**: all bands have the same width. One very high value pushes everything else into the lightest colour."),
            ("**Quantis**: cada classe leva a mesma quantidade de lugares. Sempre há mapa colorido, mas valores quase iguais podem cair em cores diferentes.", "**Quantiles**: each class gets the same number of places. The map is always colourful, but nearly equal values may land in different colours.")], quem="siri"),
    ], [
        banca(("Os dados são os mesmos nos três. Qual versão deixa ver as **diferenças entre os municípios menores**?", "The data is the same in all three. Which version shows the **differences between the smaller municipalities**?"),
              {"tipo": "comparar", "mapa": SER, "legenda": P("Jeito de cortar", "Way of cutting"), "opcoes": [
                  {"rotulo": P("Casos, 4 intervalos iguais", "Cases, 4 equal intervals"), "mapa": {"camadas": [_mapa(CONTA, ("Casos em 2025", "Cases in 2025"), esquema="iguais")]}, "numeros": [[P("Na cor mais clara", "In the lightest colour"), P("8 de 11", "8 of 11")]], "ok": False, "fb": P("Um valor de 284 esticou as faixas: quase todos ficaram na mesma cor.", "One value of 284 stretched the bands: almost all got the same colour.")},
                  {"rotulo": P("Casos, 2 classes", "Cases, 2 classes"), "mapa": {"camadas": [_mapa(CONTA, ("Casos em 2025", "Cases in 2025"), classes=2)]}, "numeros": [[P("Cores", "Colours"), P("2", "2")]], "ok": False, "fb": P("Com duas cores só dá para dizer “metade de baixo, metade de cima”.", "With two colours you can only say “bottom half, top half”.")},
                  {"rotulo": P("Casos, 4 quantis", "Cases, 4 quantiles"), "mapa": {"camadas": [_mapa(CONTA, ("Casos em 2025", "Cases in 2025"))]}, "numeros": [[P("Em cada cor", "In each colour"), P("2 ou 3 municípios", "2 or 3 municipalities")]], "ok": True, "fb": P("Os pequenos se separam. O preço: 148 e 284 ficam na mesma cor, e a legenda precisa contar isso.", "The small ones separate. The price: 148 and 284 share a colour, and the legend must say so.")}]},
              [("Em qual versão quase todos têm a mesma cor?", "In which version does almost everyone share a colour?"), ("Quantis põem quantidades iguais em cada cor.", "Quantiles put equal numbers in each colour."), ("Salários de 2, 3, 4 e 90 mil: com intervalos iguais, três ficam na mesma faixa.", "Salaries of 2, 3, 4 and 90 thousand: with equal intervals, three share a band.")],
              ("Não existe corte neutro. Existe corte declarado.", "There is no neutral break. There is a declared one.")),
        codigo(("Calcule a taxa e use **quantis** para achar os três cortes que formam quatro classes.", "Compute the rate and use **quantiles** to find the three breaks that make four classes."),
               LE + '''
municipios["por_mil"] = municipios["casos"] / municipios[___] * 1000
cortes = municipios["por_mil"].quantile([0.25, ___, 0.75])

print("«cortes|breaks»:", cortes.round(2).tolist())
imprimir(municipios, tinta="urucum", nome="«Casos por mil hab.|Cases per 1,000»", coluna="por_mil", cortes=___)''',
               LE + '''
municipios["por_mil"] = municipios["casos"] / municipios["populacao"] * 1000
cortes = municipios["por_mil"].quantile([0.25, 0.5, 0.75])

print("«cortes|breaks»:", cortes.round(2).tolist())
imprimir(municipios, tinta="urucum", nome="«Casos por mil hab.|Cases per 1,000»", coluna="por_mil", cortes=cortes)''',
               [('_perto(municipios["por_mil"].max(), 7.28, .01)', "A taxa divide os casos pela **população**.", "The rate divides cases by **population**."),
                ('len(cortes) == 3 and _perto(cortes.iloc[1], 3.02, .01)', "O corte do meio é a mediana, `0.5`.", "The middle break is the median, `0.5`."),
                ('_camadas and len(_camadas[-1].get("«cortes|cortes»", [])) == 3', "Entregue os cortes ao mapa: `cortes=cortes`.", "Hand the breaks to the map: `breaks=breaks`.")],
               [("25%, meio, 75%: qual é o número do meio?", "25%, middle, 75%: what is the middle number?"), ("Metade é `0.5`. A divisão é por `\"populacao\"`.", "Half is `0.5`. Divide by `\"population\"`."), ("Cinco classes pedem quatro cortes: `quantile([0.2, 0.4, 0.6, 0.8])`.", "Five classes need four breaks: `quantile([0.2, 0.4, 0.6, 0.8])`.")],
               ("Três cortes, quatro cores, e o município sem dado ficou em branco.", "Three breaks, four colours, and the municipality without data stayed blank."), pacotes=GP, pecas=['"populacao"', "0.5", "cortes", '"casos"'], arquivos=MUN, painel=SER, fonte=FONTE),
        numero(("Os valores vão de **0 a 80** e você quer **4 intervalos iguais**. Onde fica o **primeiro corte**?", "Values go from **0 to 80** and you want **4 equal intervals**. Where is the **first break**?"), 20,
               [("Qual a largura de cada faixa?", "How wide is each band?"), ("80 ÷ 4.", "80 ÷ 4."), ("De 10 a 40 em 3 faixas: largura 10, primeiro corte em 20.", "From 10 to 40 in 3 bands: width 10, first break at 20.")],
               ("80 ÷ 4 = 20. Os cortes ficam em 20, 40 e 60.", "80 ÷ 4 = 20. The breaks are at 20, 40 and 60."), erros=[(4, "Esse é o número de classes.", "That is the number of classes.")]),
    ], ("Quantil enche todas as cores; intervalo igual respeita a distância. **Escreva na legenda qual você usou.**", "Quantiles fill every colour; equal intervals respect distance. **Say in the legend which one you used.**")),

    licao(("A cor certa para cada dado", "The right colour for each kind of data"), 5, [
        ideia(("Do claro ao escuro", "From light to dark"), [
            ("Dado que vai de pouco a muito pede **uma cor que escurece**. Quem olha entende sem ler: mais tinta, mais quantidade.", "Data running from little to much needs **one colour getting darker**. People understand without reading: more ink, more quantity."),
            ("Se existe um meio com sentido, como zero ou a média, use **duas cores que se afastam** a partir dele. Se são só tipos diferentes, use cores sem ordem.", "If there is a meaningful middle, such as zero or the average, use **two colours moving apart** from it. If they are just different kinds, use colours with no order.")],
            termo=(("Paleta sequencial e divergente", "Sequential and diverging palette"), ("Sequencial: uma cor do claro ao escuro. Divergente: duas cores que se afastam de um meio.", "Sequential: one colour from light to dark. Diverging: two colours moving away from a middle."))),
        ideia(("Quem não distingue as cores", "People who cannot tell colours apart"), [
            ("Cerca de 1 em cada 12 homens confunde vermelho com verde. Por isso as tintas daqui também mudam de **risco**: cada classe tem o seu.", "About 1 in 12 men confuses red with green. That is why the inks here also change their **hatching**: each class has its own.")], quem="siri"),
    ], [
        banca(("Que paleta combina com cada dado?", "Which palette fits each kind of data?"),
              {"tipo": "classificar", "categorias": [{"id": "s", "texto": P("Claro ao escuro", "Light to dark")}, {"id": "d", "texto": P("Duas cores com meio", "Two colours with a middle")}, {"id": "q", "texto": P("Cores sem ordem", "Colours with no order")}], "itens": [
                  {"texto": P("Habitantes por km²", "People per km²"), "certa": "s", "fb": P("Vai de pouco a muito, sem um meio especial.", "It runs from little to much, with no special middle.")},
                  {"texto": P("Variação da chuva: de -40% a +40% da média", "Rain change: from -40% to +40% of the average"), "certa": "d", "fb": P("O zero é um meio com sentido: abaixo e acima da média.", "Zero is a meaningful middle: below and above average.")},
                  {"texto": P("Tipo de vegetação: caatinga, mangue, mata", "Vegetation type: caatinga, mangrove, forest"), "certa": "q", "fb": P("Nenhuma é “mais” que a outra. São só diferentes.", "None is “more” than another. They are just different.")},
                  {"texto": P("Percentual de casas com água tratada", "Share of homes with treated water"), "certa": "s", "fb": P("De 0 a 100%, uma direção só.", "From 0 to 100%, a single direction.")}]},
              [("O dado tem ordem? Tem um meio importante?", "Does the data have an order? Does it have an important middle?"), ("Ordem sem meio: claro ao escuro. Com meio: duas cores.", "Order without a middle: light to dark. With a middle: two colours."), ("Temperatura acima ou abaixo de zero pede duas cores.", "Temperature above or below zero needs two colours.")],
              ("A paleta acompanha o tipo do dado.", "The palette follows the kind of data.")),
        escolha(("Lajedo Grande não enviou os casos de 2025. Como ele aparece?", "Lajedo Grande did not send its 2025 cases. How should it appear?"), [
            op("Em branco, com “sem dado” na legenda", "Blank, with “no data” in the legend", "Assim ninguém confunde com “poucos casos”.", "That way nobody mistakes it for “few cases”.", True),
            op("Na cor mais clara", "In the lightest colour", "Clara quer dizer valor baixo. Ninguém sabe se é baixo.", "Light means a low value. Nobody knows whether it is low."),
            op("Com a média dos vizinhos, sem avisar", "With the neighbours' average, without saying so", "Estimar até pode, mas escondido não.", "Estimating may be fine, but not in secret.")],
            [("O que a cor mais clara diz a quem lê?", "What does the lightest colour tell the reader?"), ("Que o valor é baixo. E aqui não há valor.", "That the value is low. Here there is no value."), ("No boletim, “não fez a prova” é diferente de nota zero.", "On a report card, “did not sit the test” is different from a zero.")],
            ("Sem dado é uma categoria própria, fora da escala.", "No data is its own category, off the scale.")),
        escolha(("Um mapa usa vermelho para “bom” e verde para “ruim”. Onde está o problema principal?", "A map uses red for “good” and green for “bad”. What is the main problem?"), [
            op("Vai contra o costume e, para parte das pessoas, as duas cores se confundem", "It goes against habit and, for some people, the two colours look the same", "Dois tropeços na mesma legenda.", "Two stumbles in one legend.", True),
            op("Vermelho gasta mais tinta", "Red uses more ink", "Na gráfica do cordel até pode ser, mas não é isso.", "In the cordel print shop, maybe, but that is not it."),
            op("Nenhum: com uma legenda bem escrita, qualquer par de cores funciona igual para todos", "None: with a well-written legend, any pair of colours works just as well for everyone", "A legenda ajuda, mas o primeiro olhar já foi para o lado errado.", "The legend helps, but the first glance already went the wrong way.")],
            [("O que vermelho e verde costumam querer dizer?", "What do red and green usually mean?"), ("Pense no semáforo, e em quem não distingue as duas.", "Think of traffic lights, and of those who cannot tell them apart."), ("Torneira azul com água quente: dá para avisar, mas alguém vai se queimar.", "A blue tap with hot water: you can put up a sign, but someone will get burned.")],
            ("Siga o costume e nunca dependa só da cor.", "Follow habit and never rely on colour alone.")),
    ], ("Pouco a muito: **claro ao escuro**. Com meio: **duas cores**. Sem dado: **fora da escala**. E risco junto com a cor.", "Little to much: **light to dark**. With a middle: **two colours**. No data: **off the scale**. And hatching along with colour.")),

    licao(("A legenda conta tudo", "The legend tells all"), 5, [
        ideia(("Título que responde", "A title that answers"), [
            ("“Mapa da dengue” não diz nada. “Casos de dengue por mil habitantes, 2025” diz **o quê, em que unidade e quando**. Faltou só a fonte, que vai no rodapé.", "“Dengue map” says nothing. “Dengue cases per thousand people, 2025” says **what, in which unit and when**. Only the source is missing, and it goes in the footer.")]),
        ideia(("Lugar pequeno, taxa nervosa", "Small place, jumpy rate"), [
            ("Pedra Solta tem 412 habitantes e teve 3 casos: 7,3 por mil, a taxa mais alta da serra. Se uma pessoa a menos tivesse adoecido, seriam 4,9.", "Pedra Solta has 412 people and had 3 cases: 7.3 per thousand, the highest rate in the hills. With one person fewer ill, it would be 4.9."),
            ("Taxa de lugar muito pequeno **pula por acaso**. Marque esses lugares em vez de apontar o dedo.", "Rates in very small places **jump by chance**. Flag those places instead of pointing a finger.")], quem="iara",
            termo=(("Taxa instável", "Unstable rate"), ("Taxa calculada sobre pouca gente: um caso a mais ou a menos muda tudo.", "A rate computed on few people: one case more or less changes everything."))),
    ], [
        numero(("Um povoado de **500** pessoas teve **1** caso. No ano seguinte teve **2**. A taxa por mil passou de 2 para quanto?", "A hamlet of **500** people had **1** case. The next year it had **2**. The rate per thousand went from 2 to what?"), 4,
               [("Quanto é 2 dividido por 500, vezes mil?", "What is 2 divided by 500, times a thousand?"), ("2 ÷ 0,5.", "2 ÷ 0.5."), ("Em 250 pessoas, um caso já são 4 por mil.", "In 250 people, one case is already 4 per thousand.")],
               ("4 por mil: a taxa **dobrou** com uma pessoa a mais.", "4 per thousand: the rate **doubled** with one more person.")),
        codigo(("Marque quem tem **menos de 1.000** habitantes e mostre a maior taxa entre os demais.", "Flag places with **fewer than 1,000** people and show the highest rate among the rest."),
               LE + '''municipios["por_mil"] = municipios["casos"] / municipios["populacao"] * 1000

pequenos = municipios[municipios["populacao"] ___ 1000]
demais = municipios[municipios["populacao"] >= 1000]
maior = demais.loc[demais["por_mil"].___()]

print("«taxa instável|unstable rate»:", pequenos["nome"].tolist())
print("«maior taxa|highest rate»:", maior["nome"], round(maior["por_mil"], 1), "«por mil|per thousand»")
imprimir(demais, tinta="urucum", nome="«Casos por mil hab., 2025|Cases per 1,000, 2025»", coluna="por_mil")
imprimir(pequenos, tinta="areia", nome="«Menos de 1.000 hab.: taxa instável|Under 1,000 people: unstable rate»")''',
               LE + '''municipios["por_mil"] = municipios["casos"] / municipios["populacao"] * 1000

pequenos = municipios[municipios["populacao"] < 1000]
demais = municipios[municipios["populacao"] >= 1000]
maior = demais.loc[demais["por_mil"].idxmax()]

print("«taxa instável|unstable rate»:", pequenos["nome"].tolist())
print("«maior taxa|highest rate»:", maior["nome"], round(maior["por_mil"], 1), "«por mil|per thousand»")
imprimir(demais, tinta="urucum", nome="«Casos por mil hab., 2025|Cases per 1,000, 2025»", coluna="por_mil")
imprimir(pequenos, tinta="areia", nome="«Menos de 1.000 hab.: taxa instável|Under 1,000 people: unstable rate»")''',
               [('len(pequenos) == 1', "Só um município tem menos de mil pessoas. Confira o sinal da comparação.", "Only one municipality has fewer than a thousand people. Check the comparison sign."),
                ('maior["codigo"] == "M08"', "`idxmax` devolve a linha do **maior** valor. O `max` devolve só o número.", "`idxmax` returns the row of the **largest** value. `max` returns only the number.")],
               [("Você quer o valor maior ou a linha onde ele está?", "Do you want the largest value or the row it sits in?"), ("`<` para os pequenos e `idxmax` para a linha.", "`<` for the small ones and `idxmax` for the row."), ("O barco mais comprido: `barcos.loc[barcos[\"metros\"].idxmax()]`.", "The longest boat: `boats.loc[boats[\"metres\"].idxmax()]`.")],
               ("Três Umbus lidera entre os que têm gente suficiente para comparar.", "Três Umbus leads among those with enough people to compare."), pacotes=GP, pecas=["<", ">", "idxmax", "max"], arquivos=MUN, painel=SER, fonte=FONTE),
        escolha(("Qual título serve para o mapa?", "Which title suits the map?"), [
            op("“Casos de dengue por mil habitantes, 2025. Quatro quantis.”", "“Dengue cases per thousand people, 2025. Four quantiles.”", "O quê, unidade, ano e jeito de cortar.", "What, unit, year and how it was cut.", True),
            op("“Os municípios mais perigosos”", "“The most dangerous municipalities”", "Isso é julgamento, e o mapa não mediu perigo.", "That is a judgement, and the map did not measure danger."),
            op("“Dengue em 2025: municípios com valores altos e com valores baixos”", "“Dengue in 2025: municipalities with high and with low values”", "Altos em quê? Casos, taxa, mortes?", "High in what? Cases, rate, deaths?")],
            [("Lendo só o título, dá para saber a unidade?", "From the title alone, can you tell the unit?"), ("Procure: o quê, por quanto, quando.", "Look for: what, per what, when."), ("“Chuva acumulada em milímetros, março de 2025”.", "“Total rainfall in millimetres, March 2025”.")],
            ("Bom título deixa o mapa andar sozinho.", "A good title lets the map travel alone.")),
    ], ("Legenda: **o quê, unidade, ano, classes, sem dado, fonte**. Lugar pequeno tem taxa instável: avise.", "Legend: **what, unit, year, classes, no data, source**. Small places have unstable rates: say so.")),
]

DESAFIO = licao(("A manchete do jornal", "The newspaper headline"), 10, [
    ideia(("A capa de amanhã", "Tomorrow's front page"), [
        ("O jornal vai publicar “**Serra do Baião é o foco da dengue**”, com um mapa de contagens. A moradora de Três Umbus discorda, e você tem os dados.", "The paper is about to print “**Serra do Baião is the dengue hotspot**”, with a map of counts. A resident of Três Umbus disagrees, and you have the data."),
        ("Compare as duas ordens, a de casos e a de taxas, e faça um mapa que não engane.", "Compare both rankings, by cases and by rate, and make a map that does not mislead.")], quem="iara"),
], [
    codigo(("Ordene por casos e por taxa, e imprima o mapa honesto: taxa, sem os lugares minúsculos.", "Rank by cases and by rate, then print the honest map: rate, without the tiny places."),
           LE + '''municipios["por_mil"] = ___ * 1000

comparaveis = municipios[(municipios["populacao"] >= 1000) & municipios["casos"].___()]
por_casos = comparaveis.sort_values("casos", ascending=False)
por_taxa = comparaveis.sort_values(___, ascending=False)

print("«mais casos|most cases»:", por_casos["nome"].head(3).tolist())
print("«maior taxa|highest rate»:", por_taxa["nome"].head(3).tolist())

fora = municipios[~municipios["codigo"].isin(comparaveis["codigo"])]
imprimir(comparaveis, tinta="urucum", nome="«Casos por mil hab., 2025|Cases per 1,000, 2025»", coluna="por_mil")
imprimir(fora, tinta="areia", nome="«Sem dado ou taxa instável|No data or unstable rate»")''',
           LE + '''municipios["por_mil"] = municipios["casos"] / municipios["populacao"] * 1000

comparaveis = municipios[(municipios["populacao"] >= 1000) & municipios["casos"].notna()]
por_casos = comparaveis.sort_values("casos", ascending=False)
por_taxa = comparaveis.sort_values("por_mil", ascending=False)

print("«mais casos|most cases»:", por_casos["nome"].head(3).tolist())
print("«maior taxa|highest rate»:", por_taxa["nome"].head(3).tolist())

fora = municipios[~municipios["codigo"].isin(comparaveis["codigo"])]
imprimir(comparaveis, tinta="urucum", nome="«Casos por mil hab., 2025|Cases per 1,000, 2025»", coluna="por_mil")
imprimir(fora, tinta="areia", nome="«Sem dado ou taxa instável|No data or unstable rate»")''',
           [('_perto(municipios["por_mil"].max(), 7.28, .01)', "A taxa é casos dividido por população, vezes mil.", "The rate is cases divided by population, times a thousand."),
            ('len(comparaveis) == 10', "Devem ficar 10: sem Pedra Solta, que é minúscula, e sem Lajedo Grande, que não tem dado.", "10 should remain: without Pedra Solta, which is tiny, and Lajedo Grande, which has no data."),
            ('por_taxa["codigo"].iloc[0] == "M08"', "A segunda ordem é pela taxa, a coluna `por_mil`.", "The second ranking is by rate, the `per_thousand` column.")],
           [("Quem informou os casos? Existe um método que pergunta isso.", "Who reported their cases? There is a method that asks."), ("`notna` para quem informou; a ordem usa `\"por_mil\"`; a taxa é `municipios[\"casos\"] / municipios[\"populacao\"]`.", "`notna` for those that reported; the ranking uses `\"per_thousand\"`; the rate is `municipalities[\"cases\"] / municipalities[\"population\"]`."), ("Escolas por taxa de aprovação: `escolas[\"aprovados\"] / escolas[\"alunos\"]`.", "Schools by pass rate: `schools[\"passed\"] / schools[\"pupils\"]`.")],
           ("As duas listas têm nomes diferentes. A manchete estava olhando só a primeira.", "The two lists have different names. The headline was looking only at the first."), pacotes=GP, pecas=['municipios["casos"] / municipios["populacao"]', "notna", '"por_mil"', '"casos"'], arquivos=MUN, painel=SER, fonte=FONTE),
    banca(("Separe o que o mapa mostra do que ele **não** mostra.", "Separate what the map shows from what it does **not** show."),
          {"tipo": "classificar", "categorias": [{"id": "s", "texto": P("O mapa mostra", "The map shows")}, {"id": "n", "texto": P("O mapa não mostra", "The map does not show")}], "itens": [
              {"texto": P("Três Umbus teve mais casos por habitante que Serra do Baião", "Três Umbus had more cases per person than Serra do Baião"), "certa": "s", "fb": P("6,6 contra 2,0 por mil. Está no mapa.", "6.6 against 2.0 per thousand. It is on the map.")},
              {"texto": P("A água parada de Três Umbus causou os casos", "Standing water in Três Umbus caused the cases"), "certa": "n", "fb": P("O mapa mostra onde, não por quê. Causa pede outro estudo.", "The map shows where, not why. Cause needs another study.")},
              {"texto": P("Lajedo Grande não teve dengue", "Lajedo Grande had no dengue"), "certa": "n", "fb": P("Ele não enviou o dado. Não dá para afirmar.", "It did not send its data. You cannot claim that.")},
              {"texto": P("Serra do Baião teve o maior número de casos", "Serra do Baião had the largest number of cases"), "certa": "s", "fb": P("284 casos: é verdade, só não é a resposta sobre risco.", "284 cases: true, it is just not the answer about risk.")}]},
          [("A frase fala de onde e quanto, ou de por quê?", "Does the sentence say where and how much, or why?"), ("Mapa não prova causa. E sem dado não é zero.", "A map does not prove cause. And no data is not zero."), ("“Choveu mais aqui” o mapa mostra. “Choveu porque há serra” ele não mostra.", "“It rained more here” the map shows. “It rained because of the hills” it does not.")],
          ("Onde e quanto, sim. Por quê, só com outro estudo.", "Where and how much, yes. Why, only with another study.")),
    escolha(("Qual manchete os dados sustentam?", "Which headline do the data support?"), [
        op("“Três Umbus tem a maior taxa de dengue entre os 10 municípios comparáveis”", "“Três Umbus has the highest dengue rate among the 10 comparable municipalities”", "Diz a medida e com quem foi comparada.", "It states the measure and who it was compared with.", True),
        op("“Serra do Baião é o foco da dengue: nenhum outro município teve tantos casos”", "“Serra do Baião is the dengue hotspot: no other municipality had so many cases”", "Ela tem mais casos porque tem mais gente. A taxa dela é a menor.", "It has more cases because it has more people. Its rate is the lowest."),
        op("“Pedra Solta vive uma epidemia”", "“Pedra Solta faces an epidemic”", "Foram três pessoas. A taxa é alta, mas instável.", "It was three people. The rate is high, but unstable.")],
        [("Qual frase continua verdadeira se alguém conferir?", "Which sentence stays true if someone checks?"), ("Precisa da medida, a taxa, e do grupo comparado.", "It needs the measure, the rate, and the group compared."), ("“Maior nota média entre escolas com mais de 100 alunos.”", "“Highest average mark among schools with over 100 pupils.”")],
        ("A manchete honesta cabe numa linha também.", "The honest headline fits on one line too.")),
], ("Antes de apontar o lugar mais escuro, pergunte: **é taxa ou é só mais gente?**", "Before pointing at the darkest place, ask: **is it a rate, or just more people?**"), quem="iara")
DESAFIO["entrega"] = P("O jornal trocou a capa, e a moradora de Três Umbus recortou o mapa.", "The paper changed its front page, and the Três Umbus resident cut out the map.")
