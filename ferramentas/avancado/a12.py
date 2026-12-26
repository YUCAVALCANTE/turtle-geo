"""a12 · Outra pessoa chega ao mesmo número? Impressão digital, sorteio com semente, contrato de dados e manifesto."""
from .pecas import P, banca, escolha, escreva, ex, ideia, missao, op

_H = '''import hashlib
import json

def impressao(linhas):
    textos = sorted(json.dumps(l, sort_keys=True, ensure_ascii=False) for l in linhas)
    return hashlib.sha256("\\n".join(textos).encode()).hexdigest()
'''
_S1 = _H + '''
a = [{"codigo": 1, "casos": 7}, {"codigo": 2, "casos": 0}]
b = [{"casos": 0, "codigo": 2}, {"casos": 7, "codigo": 1}]
print(impressao(a)[:12], impressao(b)[:12])'''
_S2 = '''import random

def amostra(itens, n, semente):
    return sorted(random.Random(semente).sample(sorted(itens), n))

print(amostra(["Foz", "Ilha", "Vila", "Cais", "Alto"], 2, 7))
print(amostra(["Alto", "Cais", "Foz", "Ilha", "Vila"], 2, 7))'''
_S3 = '''def conferir_contrato(linhas, contrato):
    r = []
    for i, linha in enumerate(linhas):
        for coluna, (tipo, minimo, maximo) in contrato.items():
            valor = linha.get(coluna)
            if valor is None or valor != valor:
                r.append((i, coluna, "«falta|missing»"))
            elif not isinstance(valor, tipo):
                r.append((i, coluna, "«tipo|type»"))
            elif not minimo <= valor <= maximo:
                r.append((i, coluna, "«fora|out»"))
    return r

contrato = {"lat": (float, -34, 6), "lon": (float, -74, -28), "casos": (int, 0, 100000)}
linhas = [{"lat": -5.8, "lon": -35.2, "casos": 12}, {"lat": -35.2, "lon": -5.8, "casos": "7"}, {"lat": -9.6, "lon": -35.7}]
print(conferir_contrato(linhas, contrato))'''
_B4 = _H.replace("import json", "import copy\nimport json\nimport random") + '''
def tirar_vazios(linhas, sorte):
    return [l for l in linhas if l["casos"] is not None]

def sortear_visitas(linhas, sorte):
    for l in linhas:
        l["visita"] = sorte.randint(1, 5)
    return linhas

dados = [{"codigo": 1, "casos": 7}, {"codigo": 2, "casos": None}, {"codigo": 3, "casos": 2}]
'''
_FIM = '''
resultado, manifesto = rodar_tudo(dados, [tirar_vazios, sortear_visitas], 42)
print(resultado)
print(json.dumps(manifesto, indent=1))'''
_S4 = _B4 + '''
def rodar_tudo(linhas, passos, semente):
    sorte = random.Random(semente)
    atual = copy.deepcopy(linhas)
    for passo in passos:
        atual = passo(atual, sorte)
    return atual, {
        "«entrada|input»": impressao(linhas),
        "«passos|steps»": [passo.__name__ for passo in passos],
        "«semente|seed»": semente,
        "«saida|output»": impressao(atual),
    }
''' + _FIM

MISSAO = missao(("Outra pessoa chega ao mesmo número?", "Would someone else get the same number?"), 45, "10",
    ("Dar impressão digital aos dados, fixar o sorteio, barrar arquivo estranho e deixar o rastro de cada passo.", "Fingerprint the data, fix the draw, stop strange files and leave a trail of every step."), [
    ideia(("\"Na minha máquina deu 412\"", "\"I got 412 on my machine\""), [
        ("Seis meses depois do relatório, alguém roda o seu código e encontra 398. Ninguém mentiu. O arquivo no site mudou, a biblioteca mudou de versão ou um sorteio saiu diferente. Sem rastro, não dá para saber qual.", "Six months after the report, someone runs your code and finds 398. Nobody lied. The file on the site changed, the library changed version or a draw came out differently. With no trail, you cannot tell which."),
        ("No Mundo 10 você publicou fonte, licença e ressalva. Aqui a máquina passa a **conferir** o que o texto promete.", "In World 10 you published source, licence and caveat. Here the machine starts to **check** what the text promises.")]),
    ex(("A impressão digital do dado", "The data's fingerprint"), [
        ("Um **hash** transforma qualquer texto em 64 caracteres. Mudou uma vírgula, muda tudo. Guarde o hash do arquivo que você usou: quem repetir a conta descobre em um segundo se partiu do mesmo lugar.", "A **hash** turns any text into 64 characters. Change one comma and it all changes. Keep the hash of the file you used: whoever repeats the sum finds out in a second whether they started from the same place."),
        ("Cuidado: a mesma tabela com as linhas em outra ordem dá outro hash. Antes de carimbar, ponha linhas e colunas numa ordem combinada.", "Careful: the same table with its rows in another order gives another hash. Before stamping, put rows and columns in an agreed order.")],
        '''import hashlib

def h(t):
    return hashlib.sha256(t.encode()).hexdigest()[:8]

print(h("Natal,90"), h("Natal,91"))
print(h("Natal,90") == h("Natal,90"))   # True''', quem="iara",
        termo=(("Hash", "Hash"), ("Resumo de tamanho fixo calculado do conteúdo. O mesmo conteúdo dá sempre o mesmo resumo, e na prática conteúdos diferentes dão resumos diferentes.", "A fixed-size digest worked out from the content. The same content always gives the same digest, and in practice different contents give different digests."))),
    ideia(("Sorteio que se repete", "A draw that repeats"), [
        ("Amostra, embaralho e modelo usam sorteio. Com **semente**, a sequência é sempre a mesma, desde que a versão do Python também seja: por isso ela vai anotada. Crie um sorteador seu, `random.Random(42)`, em vez de mexer no geral: outra parte do programa pode usá-lo no meio do caminho.", "Samples, shuffles and models use random draws. With a **seed**, the sequence is always the same, as long as the Python version is too: that is why you write it down. Create your own generator, `random.Random(42)`, rather than touching the global one: another part of the program may use it halfway through."),
        ("A semente fixa os números, e não a lista. Se os itens chegam em outra ordem, os sorteados mudam. Ordene antes.", "The seed fixes the numbers, not the list. If the items arrive in another order, the ones drawn change. Sort first.")], quem="siri"),
    ideia(("Contrato na porta", "A contract at the door"), [
        ("Um **contrato de dados** diz o que cada coluna precisa ser: tipo e limites. Arquivo que não cumpre para na entrada, com a linha e o motivo, em vez de virar um mapa torto dois passos depois.", "A **data contract** says what each column must be: type and limits. A file that breaks it stops at the entrance, with the row and the reason, instead of becoming a crooked map two steps later."),
        ("Latitude e longitude trocadas, por exemplo, quase sempre furam os limites do Brasil: a latitude vai de −34 a 6, e a longitude, de −74 a −28.", "Swapped latitude and longitude, for example, nearly always break Brazil's limits: latitude runs from −34 to 6, and longitude from −74 to −28.")], quem="iara"),
], [
    banca(("O que fixa o resultado, e o que o deixa solto?", "What pins the result down, and what leaves it loose?"),
          {"tipo": "classificar", "categorias": [{"id": "f", "texto": P("Fixa o resultado", "Pins the result")}, {"id": "s", "texto": P("Deixa solto", "Leaves it loose")}], "itens": [
              {"texto": P("Guardar o hash do arquivo de entrada e conferir antes de rodar", "Storing the input file's hash and checking it before running"), "certa": "f", "fb": P("Se o arquivo mudar, o programa avisa na hora.", "If the file changes, the program warns you at once.")},
              {"texto": P("Baixar do site, a cada execução, a versão mais recente da tabela", "Downloading the latest version of the table from the site on each run"), "certa": "s", "fb": P("O dado muda sem aviso. Guarde a cópia usada e o dia em que baixou.", "The data changes without warning. Keep the copy you used and the day you downloaded it.")},
              {"texto": P("Anotar as versões exatas das bibliotecas num arquivo do projeto", "Recording the exact library versions in a project file"), "certa": "f", "fb": P("Uma versão nova pode mudar um padrão da conta.", "A new version may change a default in the calculation.")},
              {"texto": P("Percorrer um `set` de nomes para numerar os bairros", "Looping over a `set` of names to number the districts"), "certa": "s", "fb": P("O Python não promete a ordem de um conjunto de textos, e ela muda de uma execução para outra. Use `sorted`.", "Python does not promise the order of a set of strings, and it changes from one run to the next. Use `sorted`.")},
              {"texto": P("Corrigir três valores na planilha e seguir com o código", "Fixing three values in the spreadsheet and carrying on with the code"), "certa": "s", "fb": P("A correção não deixou rastro. Faça-a no código, com o motivo.", "The fix left no trail. Do it in the code, with the reason.")}]},
          [("Se outra pessoa repetir amanhã, isso pode sair diferente?", "If someone else repeats it tomorrow, could it come out differently?"), ("Procure o que depende de um lugar, de uma hora ou de uma mão que ninguém anotou.", "Look for whatever depends on a place, a time or a hand that nobody recorded."), ("Receita: \"200 g de farinha\" fixa. \"Farinha até dar o ponto\" deixa solto.", "Recipe: \"200 g of flour\" pins it down. \"Flour until it feels right\" leaves it loose.")],
          ("O que ninguém anotou é o que vai mudar.", "Whatever nobody recorded is what will change.")),
    escreva("impressao", ("Escreva `impressao(linhas)`: o SHA-256, em hexadecimal, de uma lista de dicionários. A mesma tabela com as linhas **ou as colunas** em outra ordem deve dar o mesmo hash. Qualquer valor diferente, ou linha a mais, deve mudar.", "Write `fingerprint(rows)`: the SHA-256, in hexadecimal, of a list of dictionaries. The same table with its rows **or columns** in another order must give the same hash. Any different value, or an extra row, must change it."),
        '''import hashlib
import json

def impressao(linhas):
    return hashlib.sha256(json.dumps(linhas).encode()).hexdigest()

a = [{"codigo": 1, "casos": 7}, {"codigo": 2, "casos": 0}]
b = [{"casos": 0, "codigo": 2}, {"casos": 7, "codigo": 1}]
print(impressao(a)[:12], impressao(b)[:12])''', _S1,
        [('isinstance(impressao(_a), str) and len(impressao(_a)) == 64 and impressao(_a) == impressao([dict(reversed(list(l.items()))) for l in _a])', "Trocar a ordem das colunas mudou o hash. `json.dumps(linha, sort_keys=True)` põe as chaves em ordem.", "Swapping the column order changed the hash. `json.dumps(row, sort_keys=True)` puts the keys in order."),
         ('impressao(_a) == impressao(_a[::-1]) == impressao(_a[1:] + _a[:1])', "Trocar a ordem das linhas mudou o hash. Transforme cada linha em texto e ordene os textos.", "Swapping the row order changed the hash. Turn each row into text and sort the texts."),
         ('len({impressao(t) for t in _ts}) == len(_ts)', "Duas tabelas diferentes deram o mesmo hash. Linha repetida conta, o nome da coluna faz parte, e texto com 1 dentro não é o número 1.", "Two different tables gave the same hash. A repeated row counts, the column name is part of it, and text holding a 1 is not the number 1.")],
        [("Por que `a` e `b`, que têm o mesmo conteúdo, dão hashes diferentes?", "Why do `a` and `b`, with the same content, give different hashes?"), ("Um texto por linha com `sort_keys=True`, `sorted(...)` nos textos, junte com uma quebra de linha e calcule um hash só.", "One text per row with `sort_keys=True`, `sorted(...)` on the texts, join with a line break and compute a single hash."), ("Para comparar duas malas, tire tudo e ponha na cama na mesma ordem. Só então olhe.", "To compare two suitcases, take everything out and lay it on the bed in the same order. Only then look.")],
        ("Mesma tabela, mesma impressão, venha como vier.", "Same table, same fingerprint, however it arrives."),
        provas='''_a = [{"codigo": 1, "casos": 7, "nome": "Foz"}, {"codigo": 2, "casos": 0, "nome": "Açu"}, {"codigo": 3, "casos": None, "nome": "Ilha"}]
_ts = [_a, _a[:2], _a + _a[:1], [], [{"codigo": 1, "casos": 8, "nome": "Foz"}] + _a[1:], [{"codigo": 1, "obitos": 7, "nome": "Foz"}] + _a[1:], [{"codigo": 7, "casos": 1, "nome": "Foz"}] + _a[1:], [{"codigo": "1", "casos": 7, "nome": "Foz"}] + _a[1:]]''',
        erradas=[([(", sort_keys=True", "")], 1), ([("sorted(json.dumps(l, sort_keys=True, ensure_ascii=False) for l in linhas)", "[json.dumps(l, sort_keys=True) for l in linhas]")], 2), ([("json.dumps(l, sort_keys=True, ensure_ascii=False)", "str(sorted(map(str, l.values())))")], 3)], semMapa=True),
    escreva("amostra", ("Escreva `amostra(itens, n, semente)`: sorteie `n` itens diferentes e devolva-os em ordem alfabética. Mesmos itens e mesma semente dão sempre a mesma amostra, **venha a lista na ordem que vier**. Não mexa no sorteio geral do Python nem na lista recebida.", "Write `sample_of(items, n, seed)`: draw `n` different items and return them in alphabetical order. The same items and the same seed always give the same sample, **whatever order the list arrives in**. Do not touch Python's global random state or the list you received."),
        '''import random

def amostra(itens, n, semente):
    return random.sample(itens, n)

print(amostra(["Foz", "Ilha", "Vila", "Cais", "Alto"], 2, 7))
print(amostra(["Alto", "Cais", "Foz", "Ilha", "Vila"], 2, 7))''', _S2,
        [('_forma()', "A amostra precisa ter `n` itens diferentes da lista, em ordem alfabética.", "The sample must have `n` different items from the list, in alphabetical order."),
         ('len({tuple(amostra(list(_i), 5, 3)) for _ in range(6)}) == 1', "Com a mesma semente, a amostra mudou de uma chamada para outra. Use `random.Random(semente)`.", "With the same seed, the sample changed from one call to the next. Use `random.Random(seed)`."),
         ('amostra(list(_i), 5, 3) == amostra(_i[::-1], 5, 3) == amostra(_i[7:] + _i[:7], 5, 3)', "Os mesmos itens em outra ordem deram outra amostra. Ordene antes de sortear.", "The same items in another order gave another sample. Sort before drawing."),
         ('len({tuple(amostra(list(_i), 5, s)) for s in range(12)}) > 6', "Sementes diferentes precisam dar amostras diferentes. Você está mesmo usando a semente?", "Different seeds must give different samples. Are you really using the seed?"),
         ('_quieto()', "A função mexeu na lista recebida ou no sorteio geral. Crie um sorteador só seu e use `sorted`, que devolve uma lista nova.", "The function touched the list it received or the global random state. Create your own generator and use `sorted`, which returns a new list.")],
        [("Que duas coisas mudam entre uma chamada e outra?", "Which two things change between one call and the next?"), ("`random.Random(semente).sample(lista, n)`, com a lista já em ordem.", "`random.Random(seed).sample(the_list, n)`, with the list already sorted."), ("Tirar sempre a 3ª e a 7ª carta só dá a mesma mão se o baralho estiver na mesma ordem.", "Always taking the 3rd and 7th card only gives the same hand if the deck is in the same order.")],
        ("Sorteio que qualquer pessoa repete, e que não estraga o dos outros.", "A draw anyone can repeat, and that does not spoil anyone else's."),
        provas='''import random as _r
_i = [f"casa {k:02d}" for k in range(30)]
_r.Random(2).shuffle(_i)
def _forma():
    a = amostra(list(_i), 6, 1)
    return len(a) == 6 and len(set(a)) == 6 and set(a) <= set(_i) and list(a) == sorted(a)
def _quieto():
    e, l = _r.getstate(), list(_i)
    amostra(l, 4, 9)
    return _r.getstate() == e and l == _i''',
        erradas=[("import random\ndef amostra(itens, n, semente):\n    return sorted(random.sample(sorted(itens), n))", 2), ([(".sample(sorted(itens), n)", ".sample(itens, n)")], 3), ("def amostra(itens, n, semente):\n    return sorted(itens)[:n]", 4), ("import random\ndef amostra(itens, n, semente):\n    random.seed(semente)\n    return sorted(random.sample(sorted(itens), n))", 5), ("import random\ndef amostra(itens, n, semente):\n    itens.sort()\n    return sorted(random.Random(semente).sample(itens, n))", 5)], semMapa=True),
    escreva("conferir_contrato", ("Escreva `conferir_contrato(linhas, contrato)`. O contrato diz, para cada coluna, `(tipo, mínimo, máximo)`. Devolva a lista de problemas `(número da linha, coluna, motivo)`, linha por linha, na ordem das colunas do contrato. Motivos: `\"falta\"` (ausente, `None` ou `nan`), `\"tipo\"` e `\"fora\"` dos limites.", "Write `check_contract(rows, contract)`. The contract gives, for each column, `(type, minimum, maximum)`. Return the list of problems `(row number, column, reason)`, row by row, in the order of the contract's columns. Reasons: `\"missing\"` (absent, `None` or `nan`), `\"type\"` and `\"out\"` of limits."),
        '''def conferir_contrato(linhas, contrato):
    return []

contrato = {"lat": (float, -34, 6), "lon": (float, -74, -28), "casos": (int, 0, 100000)}
linhas = [{"lat": -5.8, "lon": -35.2, "casos": 12}, {"lat": -35.2, "lon": -5.8, "casos": "7"}, {"lat": -9.6, "lon": -35.7}]
print(conferir_contrato(linhas, contrato))''', _S3,
        [('_confere(conferir_contrato, [([{"lat": -5.8, "casos": 12}], _k), ([{"lat": -35.2, "casos": 3}, {"lat": 6.5, "casos": -1}], _k), ([{"lat": 6.0, "casos": 0}], _k)], _ref)', "Os limites falharam. O valor igual ao mínimo ou ao máximo está dentro.", "The limits failed. A value equal to the minimum or maximum is inside."),
         ('_confere(conferir_contrato, [([{"lat": -5.0}, {"casos": 3, "lat": None}, {"casos": 1, "lat": float("nan")}], _k)], _ref)', "Coluna ausente, `None` e `nan` são todos \"falta\". Use `linha.get(coluna)`, e lembre que `nan != nan`.", "An absent column, `None` and `nan` are all \"missing\". Use `row.get(column)`, and remember that `nan != nan`."),
         ('_confere(conferir_contrato, [([{"lat": "-5.0", "casos": 3}, {"lat": -99.0, "casos": 2.5}, {"extra": 1}], _k)], _ref)', "Texto onde se espera número deve virar \"tipo\", sem quebrar na comparação. Confira o tipo antes dos limites.", "Text where a number is expected should become \"type\", without breaking in the comparison. Check the type before the limits.")],
        [("Em que ordem testar os três motivos para o código não quebrar?", "In what order should you test the three reasons so the code does not break?"), ("Dois laços, e dentro `if` falta, `elif` tipo, `elif` fora. `isinstance(valor, tipo)` confere o tipo.", "Two loops, and inside `if` missing, `elif` type, `elif` out. `isinstance(value, kind)` checks the type."), ("Na portaria: primeiro \"tem ingresso?\", depois \"é desta festa?\", e só então \"é a sua idade?\".", "At the door: first \"do you have a ticket?\", then \"is it for this party?\", and only then \"are you old enough?\".")],
        ("A linha 1, com latitude e longitude trocadas, foi pega sem nenhum mapa.", "Row 1, with latitude and longitude swapped, was caught with no map at all."),
        provas='''_k = {"lat": (float, -34, 6), "casos": (int, 0, 100000)}
def _ref(ls, k):
    r = []
    for i, l in enumerate(ls):
        for c, (t, a, b) in k.items():
            v = l.get(c)
            m = "«falta|missing»" if v is None or v != v else "«tipo|type»" if not isinstance(v, t) else None if a <= v <= b else "«fora|out»"
            if m:
                r.append((i, c, m))
    return r''',
        erradas=[([("minimo <= valor <= maximo", "minimo < valor < maximo")], 1), ([(" or valor != valor", "")], 2), ([('''            elif not isinstance(valor, tipo):
                r.append((i, coluna, "«tipo|type»"))
''', "")], "TypeError")], semMapa=True),
    escolha(("O número do seu relatório é 412. Uma colega rodou o mesmo código e achou 398. O que conferir **primeiro**?", "Your report says 412. A colleague ran the same code and got 398. What do you check **first**?"), [
        op("O hash do arquivo de entrada nas duas máquinas, antes de abrir o código", "The hash of the input file on both machines, before opening the code", "Leva segundos e corta metade das causas: ou o dado mudou, ou foi o processamento.", "It takes seconds and cuts out half the causes: either the data changed, or the processing did.", True),
        op("Cada linha do código, até achar o ponto em que os valores se separam", "Each line of the code, until you find the point where the values part ways", "Pode chegar lá, mas o código é o mesmo. Comece pelo que pode ter mudado sem ninguém ver.", "It may get there, but the code is the same. Start with what may have changed without anyone seeing."),
        op("A sua máquina, rodando de novo várias vezes para ver se o 412 se repete", "Your own machine, running it again several times to see if 412 repeats", "Se repetir, você só sabe que o seu dado e a sua versão não mudaram. Falta o lado dela.", "If it repeats, all you know is that your data and version did not change. Their side is missing.")],
        [("O que é igual nas duas máquinas, e o que ninguém garantiu que é?", "What is the same on both machines, and what has nobody guaranteed?"), ("Procure o teste mais barato que divide as causas em duas.", "Look for the cheapest test that splits the causes in two."), ("Dois bolos da mesma receita saíram diferentes. Antes de reler a receita, confira se a farinha é a mesma.", "Two cakes from the same recipe came out different. Before rereading the recipe, check that the flour is the same.")],
        ("Primeiro a entrada, depois as versões, por fim o código.", "First the input, then the versions, and the code last.")),
    escreva("rodar_tudo", ("O maestro. Escreva `rodar_tudo(linhas, passos, semente)`: aplique os passos em ordem e devolva `(resultado, manifesto)`. Cada passo é uma função `passo(linhas, sorte)` que devolve a tabela nova. **Um** sorteador com a semente serve a todos. O manifesto tem `\"entrada\"` e `\"saida\"` (as impressões), `\"passos\"` (os nomes das funções) e `\"semente\"`. Os dados originais não podem mudar, mesmo que um passo os altere.", "The conductor. Write `run_all(rows, steps, seed)`: apply the steps in order and return `(result, manifest)`. Each step is a function `step(rows, luck)` that returns the new table. **One** generator with the seed serves them all. The manifest has `\"input\"` and `\"output\"` (the fingerprints), `\"steps\"` (the function names) and `\"seed\"`. The original data must not change, even if a step alters it."),
        _B4 + '''
def rodar_tudo(linhas, passos, semente):
    return linhas, {}
''' + _FIM, _S4,
        [('_igual(_roda(_d1, [_dobra, _corta], 5)[0], _ref(_d1, [_dobra, _corta], 5)[0]) and _igual(_roda(_d1, [_corta, _dobra], 5)[0], _ref(_d1, [_corta, _dobra], 5)[0])', "O resultado não bate. A saída de um passo é a entrada do próximo, na ordem da lista.", "The result does not match. One step's output is the next one's input, in the order of the list."),
         ('_guarda()', "Os dados originais mudaram. Copie com `copy.deepcopy` antes do primeiro passo: `list(linhas)` copia a lista, mas não os dicionários.", "The original data changed. Copy with `copy.deepcopy` before the first step: `list(rows)` copies the list, but not the dictionaries."),
         ('_igual(_roda(_d1, [_sorteia, _sorteia], 8)[0], _ref(_d1, [_sorteia, _sorteia], 8)[0])', "Com dois passos que sorteiam, o resultado não bate. Crie **um** `random.Random(semente)` antes do laço e passe o mesmo a todos.", "With two steps that draw, the result does not match. Create **one** `random.Random(seed)` before the loop and pass the same one to all."),
         ('_igual(_roda(_d1, [_corta, _estraga], 3)[1], _ref(_d1, [_corta, _estraga], 3)[1])', "O manifesto não bate. São quatro chaves, e as impressões são da entrada **original** e da saída final.", "The manifest does not match. It has four keys, and the fingerprints are of the **original** input and the final output.")],
        [("O que precisa existir antes do laço, e o que se calcula depois dele?", "What must exist before the loop, and what is worked out after it?"), ("Antes: sorteador e cópia. No laço: `atual = passo(atual, sorte)`. Depois: o dicionário, com `passo.__name__`.", "Before: generator and copy. In the loop: `now = step(now, luck)`. After: the dictionary, with `step.__name__`."), ("Linha de montagem: a peça sai de uma mesa e entra na outra. Na etiqueta vão a matéria-prima, as mesas e o produto.", "Assembly line: the part leaves one bench and enters the next. The label lists the raw material, the benches and the product.")],
        ("Com esse manifesto no pé do mapa, qualquer pessoa confere o seu número sem falar com você.", "With this manifest at the foot of the map, anyone can check your number without talking to you."),
        provas='''import copy as _cp, json as _js, random as _r, hashlib as _hl
def _dobra(ls, s):
    return [{**l, "casos": l["casos"] * 2} for l in ls]
def _corta(ls, s):
    return [l for l in ls if l["casos"] > 5]
def _sorteia(ls, s):
    return [{**l, "s": l.get("s", 0) * 10 + s.randint(1, 9)} for l in ls]
def _estraga(ls, s):
    for l in ls:
        l["casos"] = 0
    return ls
_d1 = [{"codigo": i, "casos": i * 7 % 11} for i in range(8)]
_im = lambda ls: _hl.sha256("\\n".join(sorted(_js.dumps(l, sort_keys=True, ensure_ascii=False) for l in ls)).encode()).hexdigest()
def _ref(ls, ps, s):
    r, a = _r.Random(s), _cp.deepcopy(ls)
    for p in ps:
        a = p(a, r)
    return a, {"«entrada|input»": _im(ls), "«passos|steps»": [p.__name__ for p in ps], "«semente|seed»": s, "«saida|output»": _im(a)}
def _roda(ls, ps, s):
    r = rodar_tudo(_cp.deepcopy(ls), ps, s)
    return list(r[0]), dict(r[1])
def _guarda():
    a = _cp.deepcopy(_d1)
    rodar_tudo(a, [_estraga], 1)
    return a == _d1''',
        erradas=[([("copy.deepcopy(linhas)", "list(linhas)")], 2), ([("passo(atual, sorte)", "passo(atual, random.Random(semente))")], 3), ([("passo(atual, sorte)", "passo(copy.deepcopy(linhas), sorte)")], 1), ([("copy.deepcopy(linhas)\n", "copy.deepcopy(linhas)\n    linhas = atual\n")], 4)], semMapa=True),
], ("Carimbe a entrada com um **hash**, sorteie com um gerador **seu**, com semente e lista em ordem, barre na porta o que fere o contrato e guarde um manifesto com cada passo.", "Stamp the input with a **hash**, draw with **your own** seeded generator from a sorted list, stop at the door whatever breaks the contract and keep a manifest of every step."), quem="siri")
