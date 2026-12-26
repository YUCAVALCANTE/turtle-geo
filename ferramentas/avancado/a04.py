"""a04 · A tabela que não casa com o mapa: chaves, repetição, nomes e o que ficou sem par."""
import csv as _csv
import random

from base import FONTES, arq

from .pecas import P, csv, escolha, escreva, ex, ideia, missao, numero, op

PD = ("pandas",)
_S1 = '''def chave(valor):
    if valor is None or valor != valor:
        return None
    texto = str(valor).strip()
    if texto.endswith(".0"):
        texto = texto[:-2]
    if not texto.isdigit() or len(texto) not in (6, 7):
        return None
    return texto[:6]

for v in (2408102, "240810", 240810.0, " 2408102 ", None, "Natal"):
    print(repr(v), "->", chave(v))'''
_S2 = '''from collections import Counter

def conferir_chaves(mapa, tabela):
    conta = Counter(tabela)
    return {
        "«mapa sem dado|map without data»": sorted(set(mapa) - set(tabela)),
        "«dado sem mapa|data without map»": sorted(set(tabela) - set(mapa)),
        "«repetidas|repeated»": sorted(c for c in conta if conta[c] > 1),
    }

mapa = ["240810", "240800", "240200"]
tabela = ["240810", "240810", "240800", "249999"]
print(conferir_chaves(mapa, tabela))'''
_S3 = '''import re
import unicodedata

def nome_limpo(texto):
    texto = unicodedata.normalize("NFD", texto.lower())
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return " ".join(re.sub("[^a-z0-9]", " ", texto).split())

for t in ("Olho-d'Água do Borges", "OLHO D AGUA  DO BORGES", "Açu", " Assú "):
    print(repr(t), "->", repr(nome_limpo(t)))'''
_LER = '''import re
import unicodedata
import pandas as pd

municipios = pd.read_csv("municipios.csv")
boletim = pd.read_csv("boletim.csv")

def nome_limpo(texto):
    texto = unicodedata.normalize("NFD", str(texto).lower())
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return " ".join(re.sub("[^a-z0-9]", " ", texto).split())

def chave(valor):
    texto = str(valor).strip().removesuffix(".0")
    return texto[:6] if texto.isdigit() and len(texto) in (6, 7) else None
'''
_FIM = '''
final = juntar(municipios, boletim)
print(len(municipios), len(final))
print(final["casos"].sum(), final["casos"].isna().sum())'''
_S4 = _LER + '''
def juntar(municipios, boletim):
    por_codigo = {chave(c): c for c in municipios["codigo"]}
    por_nome = {(nome_limpo(n), u): c for n, u, c in zip(municipios["nome"], municipios["uf"], municipios["codigo"])}
    soma = {}
    for codigo, nome, uf, casos in zip(boletim["codigo"], boletim["nome"], boletim["uf"], boletim["casos"]):
        dono = por_codigo.get(chave(codigo)) if chave(codigo) else por_nome.get((nome_limpo(nome), uf))
        if dono is not None:
            soma[dono] = soma.get(dono, 0) + casos
    r = municipios.copy()
    r["casos"] = r["codigo"].map(soma)
    return r
''' + _FIM
_ALT = _LER + '''
def juntar(municipios, boletim):
    m = municipios.assign(k=municipios["codigo"].map(chave), n=municipios["nome"].map(nome_limpo))
    b = boletim.assign(k=boletim["codigo"].map(chave), n=boletim["nome"].map(nome_limpo))
    sem = b["k"].isna()
    achado = b[sem].drop(columns="k").merge(m[["k", "n", "uf"]], on=["n", "uf"])
    total = pd.concat([b[~sem], achado]).groupby("k", as_index=False)["casos"].sum()
    return m.merge(total, on="k", how="left", validate="1:1").drop(columns=["k", "n"])
''' + _FIM


def _dados():
    r = random.Random(41)
    ms = [m for m in _csv.DictReader(open(FONTES / "municipios-5-estados.csv", encoding="utf-8")) if m["uf"] in ("RN", "SE")]
    fora = {m["codigo"] for m in r.sample([m for m in ms if m["nome"] not in ("Riachuelo", "Areia Branca", "Natal")], 9)}
    li = []
    for m in ms:
        if m["codigo"] in fora:
            continue
        for _ in range(2 if r.random() < .15 and m["nome"] not in ("Riachuelo", "Areia Branca", "Natal") else 1):
            sem = m["nome"] in ("Riachuelo", "Areia Branca") or r.random() < .3
            n = m["nome"].upper() if r.random() < .5 else m["nome"]
            li.append([None if sem else m["codigo"][:6 if r.random() < .6 else 7], n.replace("-", " ").replace("'", " "), m["uf"], r.randint(0, 90)])
    li += [["240000", P("Município ignorado", "Unknown municipality"), "RN", 12], [None, P("Não informado", "Not stated"), "SE", 5]]
    r.shuffle(li)
    return arq(municipios=csv(["codigo", "nome", "uf"], [[m["codigo"], m["nome"], m["uf"]] for m in ms]), boletim=csv(["codigo", "nome", "uf", "casos"], li))


MISSAO = missao(("A tabela que não casa com o mapa", "The table that will not match the map"), 50, "05",
    ("Ligar uma tabela suja a um mapa sem perder linha, sem duplicar gente e sem misturar homônimos.", "Tie a messy table to a map without losing rows, doubling people or mixing up namesakes."), [
    ideia(("A junção que perde calada", "The join that loses quietly"), [
        ("No Mundo 05 você cruzou camadas pelo **lugar**. Metade do trabalho real, porém, chega em planilha: uma coluna de código ou de nome, e nenhuma geometria. Aí quem liga é a **chave**.", "In World 05 you crossed layers by **place**. Half of real work, though, arrives as a spreadsheet: a column of codes or names, and no geometry. There the link is the **key**."),
        ("O `merge` do pandas não avisa quando dá errado. Sem par, a linha some. Com par repetido, ela se multiplica. O mapa sai bonito nos dois casos.", "The pandas `merge` does not warn you when it goes wrong. With no match, the row vanishes. With a repeated match, it multiplies. The map looks fine either way.")]),
    ex(("O mesmo município, quatro códigos", "The same municipality, four codes"), [
        ("O código do IBGE tem 7 algarismos, e o último é um dígito verificador. Vários arquivos do DATASUS, como os do CNES, usam só os 6 primeiros. E o pandas transforma a coluna em decimal quando falta algum valor: `240810.0`.", "The IBGE code has 7 digits, and the last is a check digit. Several files from DATASUS, the health ministry's data office, use only the first 6. And pandas turns the column into decimals when a value is missing: `240810.0`."),
        ("A saída é levar os dois lados para **uma forma só** antes de juntar: texto, 6 algarismos.", "The way out is to bring both sides to **one single form** before joining: text, 6 digits.")],
        '''import pandas as pd

mapa = pd.DataFrame({"codigo": [2408102, 2408003], "nome": ["Natal", "Mossoró"]})
dados = pd.DataFrame({"codigo": ["240810", "240800"], "casos": [90, 41]})

dados["codigo"] = dados["codigo"].astype(int)
print(len(mapa.merge(dados, on="codigo")))   # 0
mapa["codigo"] = mapa["codigo"] // 10
print(len(mapa.merge(dados, on="codigo")))   # 2''', quem="iara",
        termo=(("Chave", "Key"), ("Coluna que identifica cada linha sem repetir. Uma junção só é segura quando a chave é única em pelo menos um dos lados.", "A column that identifies each row without repeating. A join is only safe when the key is unique on at least one side."))),
    ideia(("Peça contas à junção", "Make the join show its accounts"), [
        ("Três perguntas antes de qualquer mapa: quem está no mapa e **não** na tabela, quem está na tabela e **não** no mapa, e que chaves se **repetem**. As três listas vazias valem mais que olhar as cinco primeiras linhas.", "Three questions before any map: who is on the map and **not** in the table, who is in the table and **not** on the map, and which keys **repeat**. Three empty lists are worth more than glancing at the first five rows."),
        ("O pandas ajuda: `validate=\"1:1\"` interrompe se houver repetição, e `indicator=True` conta de que lado veio cada linha.", "Pandas helps: `validate=\"1:1\"` stops if anything repeats, and `indicator=True` tells which side each row came from.")], quem="iara"),
    ideia(("Quando só há o nome", "When there is only the name"), [
        ("Nome é chave ruim: acento, maiúscula, hífen e espaço duplo mudam o texto sem mudar o lugar. Limpe os dois lados com a **mesma** função.", "A name is a poor key: accents, capitals, hyphens and double spaces change the text without changing the place. Clean both sides with the **same** function."),
        ("E há homônimos. Existe Areia Branca no Rio Grande do Norte e em Sergipe, e Riachuelo também. Nome sozinho junta os dois. Nome **e** estado separam.", "And there are namesakes. There is an Areia Branca in Rio Grande do Norte and one in Sergipe, and a Riachuelo in both too. The name alone merges them. Name **and** state keep them apart.")], quem="siri"),
], [
    numero(("O mapa tem 167 municípios. A tabela de casos traz **duas linhas** para cada um, uma por semestre. Depois do `merge` pelo código, quantas linhas tem o resultado?", "The map has 167 municipalities. The table of cases has **two rows** for each, one per half-year. After the `merge` by code, how many rows does the result have?"), 334,
           [("O que acontece com a linha do mapa quando ela acha dois pares?", "What happens to the map's row when it finds two matches?"), ("Uma linha sai para cada par encontrado.", "One row comes out for each match found."), ("Três camisas e duas calças dão seis conjuntos. Aqui, cada município é uma camisa com duas calças.", "Three shirts and two pairs of trousers make six outfits. Here, each municipality is a shirt with two pairs of trousers.")],
           ("167 × 2 = 334. Somar a população dessa tabela dobraria o estado. Some os casos por município **antes** de juntar.", "167 × 2 = 334. Adding up the population in that table would double the state. Sum the cases per municipality **before** joining."), erros=[(167, "167 é o tamanho do mapa antes. Cada município acha dois pares e sai duas vezes.", "167 is the size of the map before. Each municipality finds two matches and comes out twice.")]),
    escreva("chave", ("Escreva `chave(valor)`: devolva o código como **texto de 6 algarismos**. Aceite 6 ou 7 algarismos, em número inteiro, decimal ou texto com espaços. O que não for código vira `None`.", "Write `key(value)`: return the code as **6-digit text**. Accept 6 or 7 digits, as an integer, a decimal or text with spaces. Anything that is not a code becomes `None`."),
        '''def chave(valor):
    return str(valor)

for v in (2408102, "240810", 240810.0, " 2408102 ", None, "Natal"):
    print(repr(v), "->", chave(v))''', _S1,
        [('_confere(chave, [2408102, "2800308", 240810, "280030"], _ref)', "Guarde só os 6 primeiros algarismos, como texto.", "Keep only the first 6 digits, as text."),
         ('_confere(chave, [240810.0, " 2408102 ", 2800308.0], _ref)', "Trate o `.0` do decimal e os espaços nas pontas.", "Handle the decimal's `.0` and the spaces at the ends."),
         ('_confere(chave, [None, float("nan"), "Natal", "", "2408", 24081023, "24081O"], _ref)', "Vazio, texto e código com outro tamanho devem virar `None`.", "Empty values, text and codes of another length should become `None`.")],
        [("Quais das seis linhas impressas ainda estão erradas?", "Which of the six printed lines are still wrong?"), ("Converta para texto, `strip()`, tire o `.0` do fim, confira `isdigit()` e o tamanho, corte com `[:6]`.", "Convert to text, `strip()`, remove the trailing `.0`, check `isdigit()` and the length, slice with `[:6]`."), ("Para um CEP: `\" 59000-000 \"` vira `\"59000000\"` depois de tirar espaço e hífen. Só então se confere se tem 8 algarismos.", "For a postcode: `\" 59000-000 \"` becomes `\"59000000\"` after removing space and hyphen. Only then do you check that it has 8 digits.")],
        ("Agora os dois sistemas falam a mesma língua.", "Now both systems speak the same language."),
        provas='''def _ref(v):
    t = str(v).strip()
    t = t[:-2] if t.endswith(".0") else t
    return t[:6] if t.isdigit() and len(t) in (6, 7) else None''',
        erradas=[([("texto[:6]", "texto")], 1), ([('    if texto.endswith(".0"):\n        texto = texto[:-2]\n', "")], 2), ([(" or len(texto) not in (6, 7)", "")], 3)],
        outras=['''import re
def chave(valor):
    m = re.fullmatch(r"\\s*(\\d{6})\\d?(\\.0)?\\s*", str(valor))
    return m and m.group(1)'''], semMapa=True),
    escreva("conferir_chaves", ("Escreva `conferir_chaves(mapa, tabela)`. As duas entradas são listas de chaves. Devolva um dicionário com três listas em ordem e sem repetir: `\"mapa sem dado\"`, `\"dado sem mapa\"` e `\"repetidas\"` (as que se repetem na tabela).", "Write `check_keys(base_map, table)`. Both inputs are lists of keys. Return a dictionary with three sorted lists, without repeats: `\"map without data\"`, `\"data without map\"` and `\"repeated\"` (those that repeat in the table)."),
        '''def conferir_chaves(mapa, tabela):
    return {"«mapa sem dado|map without data»": [], "«dado sem mapa|data without map»": [], "«repetidas|repeated»": []}

mapa = ["240810", "240800", "240200"]
tabela = ["240810", "240810", "240800", "249999"]
print(conferir_chaves(mapa, tabela))''', _S2,
        [('_confere(conferir_chaves, [(["a", "b", "c"], ["a", "b", "d"]), (["c", "b", "a"], [])], _ref)', "Compare os dois lados: `set(mapa) - set(tabela)` e o contrário. As listas saem em ordem.", "Compare both sides: `set(base_map) - set(table)` and the other way round. The lists come out sorted."),
         ('_confere(conferir_chaves, [(["a", "b"], ["b", "a", "b", "b"]), (["a"], ["z", "z", "a", "y", "y"])], _ref)', "Uma chave que aparece 3 vezes entra uma vez só em `repetidas`. Uma chave fora do mapa também pode se repetir.", "A key that appears 3 times goes into `repeated` only once. A key that is not on the map can repeat too."),
         ('_confere(conferir_chaves, [([], []), (["a"], ["a"])], _ref)', "Quando tudo casa, as três listas ficam vazias.", "When everything matches, the three lists are empty.")],
        [("Que operação entre conjuntos diz quem está num e falta no outro?", "Which set operation tells who is in one and missing from the other?"), ("`sorted(set(a) - set(b))`. Para as repetidas, `Counter(tabela)` conta cada chave.", "`sorted(set(a) - set(b))`. For the repeated ones, `Counter(table)` counts each key."), ("`Counter(\"arara\")` devolve a: 3 e r: 2. As duas letras se repetem.", "`Counter(\"level\")` returns l: 2, e: 2 and v: 1. Two of the letters repeat.")],
        ("Três listas curtas que evitam um mapa errado.", "Three short lists that prevent a wrong map."),
        provas='''from collections import Counter as _K
def _ref(m, t):
    return {"«mapa sem dado|map without data»": sorted(set(m) - set(t)), "«dado sem mapa|data without map»": sorted(set(t) - set(m)), "«repetidas|repeated»": sorted(c for c, n in _K(t).items() if n > 1)}''',
        erradas=[([("sorted(c for c in conta if conta[c] > 1)", "sorted(c for c in tabela if conta[c] > 1)")], 2), ([("sorted(set(tabela) - set(mapa))", "sorted(set(mapa) - set(tabela))")], 1)], semMapa=True),
    escreva("nome_limpo", ("Escreva `nome_limpo(texto)`: minúsculas, sem acento, com hífen e apóstrofo trocados por espaço, e um espaço só entre as palavras.", "Write `clean_name(text)`: lower case, no accents, with hyphens and apostrophes replaced by a space, and a single space between words."),
        '''def nome_limpo(texto):
    return texto.lower()

for t in ("Olho-d'Água do Borges", "OLHO D AGUA  DO BORGES", "Açu", " Assú "):
    print(repr(t), "->", repr(nome_limpo(t)))''', _S3,
        [('_confere(nome_limpo, ["Mossoró", "São Gonçalo do Amarante", "BRASILÉIA", "Açu"], _ref)', "Tire os acentos: `unicodedata.normalize(\"NFD\", texto)` separa a letra do acento, e `combining` diz o que é acento.", "Remove the accents: `unicodedata.normalize(\"NFD\", text)` splits the letter from its accent, and `combining` says what is an accent."),
         ('_confere(nome_limpo, ["Olho-d\'Água do Borges", "Ceará-Mirim", "Lagoa d’Anta", "Venha-Ver"], _ref)', "Hífen e apóstrofo viram **espaço**. Apagar juntaria as palavras.", "Hyphens and apostrophes become a **space**. Deleting them would glue the words together."),
         ('_confere(nome_limpo, ["  Natal ", "OLHO D AGUA  DO BORGES", "Lagoa   Nova"], _ref)', "Sobrou espaço nas pontas ou dobrado. `\" \".join(texto.split())` resolve.", "There is a leading, trailing or double space left. `\" \".join(text.split())` fixes it.")],
        [("Que diferenças restam entre as duas primeiras linhas impressas?", "What differences remain between the first two printed lines?"), ("Três passos: tirar acento com `unicodedata`, trocar o que não é letra por espaço com `re.sub`, juntar com um espaço.", "Three steps: strip accents with `unicodedata`, replace non-letters with a space using `re.sub`, join with one space."), ("`re.sub(\"[^0-9]\", \" \", \"12/03-2026\")` devolve `\"12 03 2026\"`.", "`re.sub(\"[^0-9]\", \" \", \"12/03-2026\")` returns `\"12 03 2026\"`.")],
        ("Repare: `Açu` e `Assú` continuam diferentes. Grafia diferente não é sujeira, e exige uma lista de apelidos feita por gente.", "Notice: `Açu` and `Assú` are still different. A different spelling is not dirt, and needs a list of aliases made by people."),
        provas='''import re as _re, unicodedata as _u
def _ref(t):
    t = "".join(c for c in _u.normalize("NFD", t.lower()) if not _u.combining(c))
    return " ".join(_re.sub("[^a-z0-9]", " ", t).split())''',
        erradas=[([('re.sub("[^a-z0-9]", " ", texto)', 're.sub("[^a-z0-9 ]", "", texto)')], 2), ([('" ".join(re.sub("[^a-z0-9]", " ", texto).split())', 're.sub("[^a-z0-9]", " ", texto)')], 3), ([("    texto = \"\".join(c for c in texto if not unicodedata.combining(c))\n", "")], 1)], semMapa=True),
    escreva("juntar", ("Chegou um boletim de casos (números inventados) para os municípios reais do Rio Grande do Norte e de Sergipe. Há códigos de 6 e de 7 algarismos, linhas só com o nome e municípios em mais de uma linha. Escreva `juntar(municipios, boletim)`: as **mesmas linhas** de `municipios`, na mesma ordem, com a coluna `casos` somada. Quem não aparece no boletim fica **sem valor**, e não com zero.", "A bulletin of cases has arrived (made-up numbers) for the real municipalities of Rio Grande do Norte and Sergipe. There are 6 and 7-digit codes, rows with only the name, and municipalities on more than one row. Write `join_up(municipalities, bulletin)`: the **same rows** as `municipalities`, in the same order, with the summed `cases` column. Those that are not in the bulletin stay **without a value**, not zero."),
        _LER + '''
def juntar(municipios, boletim):
    return municipios.merge(boletim, on=["codigo", "nome", "uf"])
''' + _FIM, _S4,
        [('len(_r) == len(_m) and list(_r["codigo"]) == list(_m["codigo"])', "O resultado precisa ter as mesmas linhas de `municipios`, uma por município. Some o boletim antes de juntar.", "The result must have the same rows as `municipalities`, one each. Sum the bulletin before joining."),
         ('_igual(_v("Natal", "RN"), _q("Natal", "RN")) and _igual([_v(n, u) for n, u in zip(_m["nome"], _m["uf"]) if n in ("Riachuelo", "Areia Branca")], [_q(n, u) for n, u in zip(_m["nome"], _m["uf"]) if n in ("Riachuelo", "Areia Branca")])', "Riachuelo e Areia Branca existem nos dois estados. Use o nome **e** a UF.", "Riachuelo and Areia Branca exist in both states. Use the name **and** the state."),
         ('_igual([_v(n, u) for n, u in _achados], [_q(n, u) for n, u in _achados])', "Há municípios com o total errado. Confira as linhas sem código, que só têm o nome, e as repetidas, que se somam.", "Some municipalities have the wrong total. Check the rows with no code, which only have the name, and the repeated ones, which add up."),
         ('int(_r["casos"].isna().sum()) == 9', "Nove municípios não mandaram dado. Eles devem ficar sem valor (`NaN`): zero diria que não houve caso.", "Nine municipalities sent no data. They should stay without a value (`NaN`): zero would say there were no cases."),
         ('_igual([None if x != x else x for x in juntar(_m2, _b2)["casos"].tolist()], [7, None, 4])', "Falhou numa tabela menor, em que nenhuma linha tem código.", "It failed on a smaller table in which no row has a code.")],
        [("Separe o boletim em dois montes: linhas com código e linhas sem. Como cada monte acha o município?", "Split the bulletin into two piles: rows with a code and rows without. How does each pile find the municipality?"), ("Dois dicionários resolvem: chave → código e (nome limpo, uf) → código. Some por código e use `.map(soma)`.", "Two dictionaries do it: key → code and (clean name, state) → code. Sum by code and use `.map(totals)`."), ("Um carteiro com cartas sem CEP: ele olha a rua **e** a cidade. As cartas sem endereço nenhum ele anota numa lista à parte.", "A postman with letters missing the postcode: they look at the street **and** the town. Letters with no address at all go on a separate list.")],
        ("Mesmas linhas, casos no lugar certo e nove vazios honestos. O boletim ainda tem 17 casos sem município: diga isso na legenda.", "Same rows, cases in the right place and nine honest blanks. The bulletin still has 17 cases with no municipality: say so in the caption."),
        provas='''import unicodedata as _u, re as _re, pandas as _pd
_m, _b = _pd.read_csv("municipios.csv"), _pd.read_csv("boletim.csv", dtype={"codigo": str})
def _n(t):
    t = "".join(c for c in _u.normalize("NFD", str(t).lower()) if not _u.combining(c))
    return " ".join(_re.sub("[^a-z0-9]", " ", t).split())
_cod = {str(c)[:6]: (n, u) for c, n, u in zip(_m["codigo"], _m["nome"], _m["uf"])}
_nom = {(_n(n), u): (n, u) for n, u in zip(_m["nome"], _m["uf"])}
_tot = {}
for _c, _x, _y, _z in zip(_b["codigo"], _b["nome"], _b["uf"], _b["casos"]):
    _d = _cod.get(_c[:6]) if isinstance(_c, str) else _nom.get((_n(_x), _y))
    if _d:
        _tot[_d] = _tot.get(_d, 0) + _z
_achados = list(_tot)
_q = lambda n, u: _tot[(n, u)]
_r = juntar(_m.copy(), _pd.read_csv("boletim.csv"))
_v = lambda n, u: float(_r["casos"][(_r["nome"] == n) & (_r["uf"] == u)].iloc[0])
_m2 = _pd.DataFrame({"codigo": [2700300, 2408102, 2800308], "nome": ["Arapiraca", "Natal", "Aracaju"], "uf": ["AL", "RN", "SE"]})
_b2 = _pd.DataFrame({"codigo": [None, None, None], "nome": ["ARACAJÚ", "arapiraca", "Arapiraca "], "uf": ["SE", "AL", "AL"], "casos": [4, 5, 2]})''',
        erradas=[([('por_nome.get((nome_limpo(nome), uf))', 'por_nome.get(nome_limpo(nome))'), ('{(nome_limpo(n), u): c for n, u, c in zip(municipios["nome"], municipios["uf"], municipios["codigo"])}', '{nome_limpo(n): c for n, c in zip(municipios["nome"], municipios["codigo"])}')], 2),
                 ([('r["codigo"].map(soma)', 'r["codigo"].map(soma).fillna(0)')], 4), ([(' else por_nome.get((nome_limpo(nome), uf))', " else None")], 2), ([("soma.get(dono, 0) + casos", "casos")], 3)],
        outras=[_ALT], pacotes=PD, arquivos=_dados(), semMapa=True),
    escolha(("Você entrega o mapa de casos amanhã. O que fazer com os nove municípios que não mandaram dado?", "You deliver the case map tomorrow. What do you do with the nine municipalities that sent no data?"), [
        op("Pintar com a cor de sem dado e dizer na legenda quantos são", "Paint them in the no-data colour and say in the caption how many there are", "Quem lê separa silêncio de ausência de caso, e alguém pode cobrar o dado.", "Readers can tell silence from absence of cases, and someone can chase the data.", True),
        op("Preencher com a média dos vizinhos, para o mapa não ficar com buracos", "Fill in with the neighbours' average, so the map has no holes in it", "Inventa um número e esconde que ele foi inventado.", "It makes up a number and hides that it was made up."),
        op("Pintar com a cor mais clara, já que nenhum caso foi registrado neles", "Paint them in the lightest colour, since no cases were recorded there", "Não registrar não é não ter. O pior lugar pode ser o que parou de avisar.", "Not recorded is not the same as none. The worst place may be the one that stopped reporting.")],
        [("Que diferença há entre zero e silêncio?", "What is the difference between zero and silence?"), ("Escolha a opção que deixa essa diferença visível.", "Choose the option that keeps that difference visible."), ("Num livro de ponto, dia em branco não é dia trabalhado nem falta: é pergunta a fazer.", "On a timesheet, a blank day is neither worked nor missed: it is a question to ask.")],
        ("Vazio também é informação.", "A blank is information too.")),
], ("Antes de juntar, leve a chave a **uma forma só** e liste quem ficou sem par. Some antes do `merge`. Só com o nome, use nome **e** estado. Sem dado não é zero.", "Before joining, bring the key to **one single form** and list what is unmatched. Sum before the `merge`. With only a name, use name **and** state. No data is not zero."), quem="iara")
