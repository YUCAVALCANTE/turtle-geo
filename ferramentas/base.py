"""Turtle.geo · peças para escrever as lições: textos bilíngues, código traduzido, cartões, exercícios e camadas.

O código das missões é escrito uma vez, em português, e vira inglês pelo glossário (nomes de variável, coluna e arquivo).
Onde o glossário não basta: «português|english» no meio do código e, nos comentários, "# português || english".
"""
import json
import math
import re
from pathlib import Path

FONTES = Path(__file__).resolve().parent / "fontes"

# Nomes que aparecem no código. A tradução vale para palavras inteiras, também em nomes de arquivo e de coluna.
GLOSSARIO = {
    "imprimir": "stamp", "tinta": "ink", "nome": "name", "coluna": "column", "linha": "line",
    "mar": "sea", "sol": "sun", "urucum": "annatto", "mata": "forest", "areia": "sand",
    "pontos": "points", "ponto": "point", "farol": "lighthouse", "praia": "beach", "vila": "village", "vilas": "villages",
    "certos": "right", "suspeitos": "suspects", "trocado": "swapped", "coletas": "samples", "coleta": "sample",
    "norte": "north", "sul": "south", "leste": "east", "oeste": "west",
    "distancia": "distance", "raio": "radius", "rota": "route", "rotas": "routes", "total": "total", "metros": "metres",
    "largura": "width", "altura": "height", "perto": "near", "longe": "far", "partida": "start", "chegada": "end",
    "trilha": "trail", "reserva": "reserve", "lagoa": "lagoon", "contorno": "outline", "torto": "twisted", "inteiro": "fixed",
    "area": "area", "dentro": "inside", "fora": "outside", "mangue": "mangrove", "trecho": "stretch", "pedaco": "piece",
    "cidade": "city", "bairros": "districts", "bairro": "district", "plano": "flat", "graus": "degrees", "erro": "error",
    "municipios": "municipalities", "municipio": "municipality", "postos": "posts", "posto": "post", "servicos": "services",
    "tipo": "kind", "saude": "health", "escola": "school", "escolas": "schools", "regiao": "region", "litoral": "coast", "sertao": "backlands",
    "casas": "homes", "casa": "home", "populacao": "population", "pessoas": "people", "casos": "cases", "taxa": "rate", "classe": "class",
    "abertos": "open_ones", "ausentes": "missing", "contagem": "count", "resumo": "summary", "alcance": "reach", "cruzado": "crossed",
    "atendidas": "served", "atendida": "served_one", "comunidades": "communities", "comunidade": "community", "unicas": "unique_ones", "codigo": "code",
    "rio": "river", "porto": "port", "portos": "ports", "rede": "network", "caminho": "path", "caminhos": "paths", "tempo": "time", "minutos": "minutes",
    "trechos": "stretches", "de": "origin", "para": "target", "fechado": "closed", "vermelho": "red", "infravermelho": "nir", "verde": "green",
    "imagem": "image", "agua": "water", "vegetacao": "vegetation", "corte": "cut", "pixels": "pixels", "tamanho": "size", "medias": "means",
    "km": "km", "resposta": "answer", "faltando": "missing_ones", "saida": "output", "atlas": "atlas", "relatorio": "report", "fonte": "source",
    "licenca": "licence", "ressalva": "caveat", "metodo": "method", "pergunta": "question", "verificacao": "checks", "projetado": "projected",
    "vizinhos": "neighbours", "soma": "total_sum", "maior": "largest", "menor": "smallest", "media": "mean", "dados": "data", "camada": "layer", "centro": "centre",
    "duplicadas": "duplicates", "antes": "before", "depois": "after", "quantas": "how_many", "estufa": "greenhouse", "melhor": "best", "leitura": "reading",
    "saltos": "jumps", "bruto": "raw", "limpo": "clean", "barcos": "boats", "comprimento": "length", "costa": "coast_route", "aberto": "open", "cidades": "cities", "grau": "degree",
    "ida": "trip", "municipal": "municipal", "estado": "state", "sigla": "abbr", "limite_km": "limit_km", "km_capital": "km_to_capital", "distantes": "far_ones", "percentual": "percentage", "ficha": "card", "tabela": "table", "ponto_capital": "capital_point", "medido": "measured", "testes": "tests", "passou": "passed", "epsg_estado": "state_epsg", "linhas": "rows", "colunas": "columns", "lado": "side", "cortada": "cut_up", "indice": "index", "quando": "when", "pixel_ha": "pixel_ha", "bloco": "block", "grosso": "coarse", "mata_antes": "forest_before", "mata_depois": "forest_after", "nuvem": "cloud", "perda": "loss", "sem_leitura": "no_reading", "visto": "seen", "seca": "dry", "ninho": "nest", "ninhos": "nests", "forma": "shape", "certo": "correct", "entregar": "hand_in", "pedra": "rock", "ponte": "bridge", "cajueiro": "cashew", "barco": "boat", "poco": "well",
    "reprojetar": "reproject", "destino": "target_crs", "exagero": "excess", "web": "web", "utm": "utm", "juiz": "judge", "erros": "errors", "escolhido": "chosen", "hectares": "hectares",
    "filtro": "filter_", "vias": "ways", "desenhar": "draw", "grafo": "graph", "curto": "shortest", "rapido": "fastest", "menos_paradas": "fewest_stops", "total_de": "total_of", "limite": "limit", "entrega": "delivery", "descida": "downstream", "subida": "upstream", "melhor_min": "best_min", "pequenos": "small_ones", "demais": "others", "comparaveis": "comparable", "por_casos": "by_cases", "por_taxa": "by_rate", "por_dia": "per_day", "com_dado": "with_data", "sem_regiao": "no_region", "limites": "boundaries",
    "partes": "parts", "parte": "part", "juntos": "joined", "alcances": "reaches", "repetidas": "repeated", "linhas": "rows", "mancha": "patch",
    "valor": "value", "dia": "day", "sede": "seat", "casos_ano": "cases_year", "destino_final": "last_stop", "banda": "band", "indice": "index", "limiar": "threshold",
    "cortes": "breaks", "casos_por_mil": "cases_per_thousand", "ordem": "order", 
    "sem_dado": "no_data", "por_mil": "per_thousand", "vaos": "gaps", "vao": "gap", "salto": "jump", "voltas": "turns", "passo": "step", "passos": "steps",
}


def P(pt, en):
    return {"pt": pt, "en": en}


def _marcas(t, k):
    return re.sub(r"«([^|»]*)\|([^»]*)»", lambda m: m.group(k), t)


def _glossar(t):
    """Traduz os nomes do código; o que veio marcado com « » fica como foi escrito."""
    partes = re.split(r"(«[^|»]*\|[^»]*»)", t)
    return "".join(_marcas(p, 2) if p.startswith("«") else re.sub(r"[A-Za-zÀ-ÿ_][A-Za-zÀ-ÿ_]*", lambda m: _nome(m.group(0)), p) for p in partes)


def _nome(w):
    if w.startswith("_"):  # nomes internos das verificações
        return w
    if w in GLOSSARIO:
        return GLOSSARIO[w]
    if w.endswith("_") and w[:-1] in GLOSSARIO:  # pedaço de f-string: "vermelho_{quando}.csv"
        return GLOSSARIO[w[:-1]] + "_"
    if w.endswith("_") or w in GLOSSARIO.values():
        return w
    if "_" in w:  # nomes compostos: total_km, km_rota
        return "_".join(GLOSSARIO.get(x, x) for x in w.split("_"))
    return w


def cod(t):
    """Código em português -> {"pt": ..., "en": ...}."""
    t = t.strip("\n")
    pt, en = [], []
    for lin in t.split("\n"):
        c, sep, com = lin.partition("# ")
        if sep and "||" in com and c.count('"') % 2 == 0:
            a, b = com.split("||", 1)
            pt.append(_marcas(c, 1) + "# " + a.strip())
            en.append(_glossar(c) + "# " + b.strip())
        else:
            pt.append(_marcas(lin, 1))
            en.append(_glossar(lin))
    return {"pt": "\n".join(pt), "en": "\n".join(en)}


def arq(**nomes):
    """Arquivos da missão: nome_sem_extensao=(extensão, texto pt, texto en)."""
    r = {"pt": {}, "en": {}}
    for n, (ext, a, b) in nomes.items():
        r["pt"][f"{n}.{ext}"] = a
        r["en"][f"{_nome(n)}.{ext}"] = b
    return r


def geojson(feicoes, crs=None):
    """[(geometria, {coluna: valor ou P()})] -> (ext, pt, en), com as colunas traduzidas pelo glossário."""
    def um(k):
        fs = [{"type": "Feature", "properties": {(c if k == "pt" else _nome(c)): (v[k] if isinstance(v, dict) else v) for c, v in p.items()}, "geometry": g} for g, p in feicoes]
        d = {"type": "FeatureCollection", **({"crs": {"type": "name", "properties": {"name": crs}}} if crs else {}), "features": fs}
        return json.dumps(d, ensure_ascii=False, separators=(",", ":"))
    return "geojson", um("pt"), um("en")


def csv(colunas, linhas):
    def um(k):
        f = lambda v: "" if v is None else str(v[k] if isinstance(v, dict) else v)
        return "\n".join([",".join(c if k == "pt" else _nome(c) for c in colunas)] + [",".join(map(f, ln)) for ln in linhas]) + "\n"
    return "csv", um("pt"), um("en")


# ---------- cartões e exercícios ----------
def ideia(titulo, texto, quem=None, termo=None, **mais):
    c = {"titulo": P(*titulo), "texto": [P(*t) for t in texto]}
    if quem:
        c["quem"] = quem
    if termo:
        c["termo"] = {"termo": P(*termo[0]), "def": P(*termo[1])}
    c.update(mais)
    return c


def _mais(e, quem, mais):
    if quem:
        e["quem"] = quem
    e.update(mais)
    return e


def op(pt, en, fb_pt, fb_en, ok=False):
    return {"texto": P(pt, en), "ok": ok, "fb": P(fb_pt, fb_en)}


def escolha(pergunta, opcoes, pistas, explica, quem=None, **mais):
    return _mais({"tipo": "escolha", "pergunta": P(*pergunta), "opcoes": opcoes, "pistas": [P(*p) for p in pistas], "explicacao": P(*explica)}, quem, mais)


def numero(pergunta, valor, pistas, explica, tol=0, unidade=None, erros=(), quem=None, **mais):
    e = {"tipo": "numero", "pergunta": P(*pergunta), "valor": valor, "tol": tol, "erros": [{"valor": v, "fb": P(a, b), **({"tol": t[0]} if t else {})} for v, a, b, *t in erros],
         "pistas": [P(*p) for p in pistas], "explicacao": P(*explica)}
    if unidade:
        e["unidade"] = P(*unidade)
    return _mais(e, quem, mais)


def banca(pergunta, bancada, pistas, explica, previsao=None, quem=None, **mais):
    e = {"tipo": "bancada", "pergunta": P(*pergunta), "bancada": bancada, "pistas": [P(*p) for p in pistas], "explicacao": P(*explica)}
    if previsao:
        q, ops, certa, ex = previsao
        e["previsao"] = {"pergunta": P(*q), "opcoes": [P(*o) for o in ops], "certa": certa, "explica": P(*ex)}
    return _mais(e, quem, mais)


def codigo(pergunta, base, solucao, verifica, pistas, certo, pacotes=(), pecas=(), arquivos=None, painel=None, quem=None, **mais):
    """verifica: [(teste em Python, retorno pt, retorno en)], do erro mais comum para o mais fino."""
    v = {"pt": [], "en": []}
    for teste, a, b in verifica:
        c = cod(teste)
        v["pt"].append({"teste": c["pt"], "fb": a})
        v["en"].append({"teste": c["en"], "fb": b})
    e = {"tipo": "codigo", "pergunta": P(*pergunta), "base": cod(base), "solucao": cod(solucao), "verifica": v,
         "pistas": [P(*p) for p in pistas], "certo": P(*certo)}
    if pecas:
        cs = [cod(p) for p in pecas]
        e["pecas"] = {"pt": [c["pt"] for c in cs], "en": [c["en"] for c in cs]}
    if pacotes:
        e["pacotes"] = list(pacotes)
    if arquivos:
        e["arquivos"] = arquivos
    if painel:
        e["painel"] = painel
    return _mais(e, quem, mais)


def licao(titulo, minutos, cartoes, exercicios, diario, quem="turtle", seo=None):
    return {"titulo": P(*titulo), "minutos": minutos, "quem": quem, "cartoes": cartoes, "exercicios": exercicios, "diario": P(*diario), "seo": seo}


# ---------- geometria para os mapas ----------
def ponto(lat, lon, nome=None):
    return {"g": {"type": "Point", "coordinates": [lon, lat]}, "n": P(*nome) if isinstance(nome, tuple) else nome, "v": None}


def forma(tipo, coords, nome=None, v=None):
    return {"g": {"type": tipo, "coordinates": coords}, "n": P(*nome) if isinstance(nome, tuple) else nome, "v": v}


def cam(tinta, nome, feicoes, **mais):
    return {"tinta": tinta, "nome": P(*nome), "feicoes": feicoes, **mais}


def km(a, b):
    """Haversine em km entre (lat, lon)."""
    (la, lo), (lb, lc) = a, b
    r = math.radians
    x = math.sin(r(lb - la) / 2) ** 2 + math.cos(r(la)) * math.cos(r(lb)) * math.sin(r(lc - lo) / 2) ** 2
    return 2 * 6371 * math.asin(math.sqrt(x))
