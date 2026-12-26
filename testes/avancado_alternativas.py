"""Soluções do Mar Alto escritas por quem não viu a oficial (só em português), com outras bibliotecas, laços e formatos de saída.
CERTAS precisam passar. ERRADAS precisam falhar, e a frase indicada precisa aparecer no retorno. testes/avancado.py lê daqui."""

CERTAS = {
    "a01.2": ['''def epsg_utm(lon, lat):
    from math import floor
    zona = floor(lon / 6) + 31
    return zona + (31960 if lat < 0 else 31954)''', '''def epsg_utm(lon, lat):
    zona = 1
    while -180 + 6 * zona <= lon:
        zona += 1
    if lat < 0:
        return int("319" + str(60 + zona))
    return 31954 + zona'''],
    "a01.3": ['''import geopandas as gpd
def suspeitos_epsg(pontos, centro, raio_km, candidatos):
    alvo = gpd.GeoSeries(gpd.points_from_xy([centro[0]], [centro[1]]), crs=4674).to_crs(f"+proj=aeqd +lon_0={centro[0]} +lat_0={centro[1]} +ellps=GRS80")
    saida = []
    for c in candidatos:
        g = gpd.GeoSeries(gpd.points_from_xy([p[0] for p in pontos], [p[1] for p in pontos]), crs=c).to_crs(alvo.crs)
        if (g.distance(alvo.iloc[0]) <= raio_km * 1000).all():
            saida.append(c)
    return saida''', '''from pyproj import Geod, Transformer
def suspeitos_epsg(pontos, centro, raio_km, candidatos):
    def longe(e):
        lons, lats = Transformer.from_crs(e, "EPSG:4326", always_xy=True).transform(*zip(*pontos))
        if any(abs(a) > 90 for a in lats):
            return True
        n = len(lons)
        return max(Geod(ellps="WGS84").inv(lons, lats, [centro[0]] * n, [centro[1]] * n)[2]) / 1000 > raio_km
    return [e for e in candidatos if not longe(e)]'''],
    "a01.4": ['''import geopandas as gpd
def consertar(camada, certo_epsg):
    nova = gpd.GeoDataFrame(camada.drop(columns="geometry"), geometry=list(camada.geometry), crs=f"EPSG:{certo_epsg}")
    return nova.to_crs("EPSG:4674")''', '''def consertar(camada, certo_epsg):
    c = camada.copy()
    c = c.set_crs(None, allow_override=True) if c.crs else c
    c.crs = certo_epsg
    return c.to_crs(epsg=4674)'''],
    "a02.2": ['''from pyproj import Geod, Transformer
import geopandas as gpd
from shapely.geometry import box
def fator_area(lon, lat, epsg):
    q = box(lon - .001, lat - .001, lon + .001, lat + .001)
    chao = gpd.GeoSeries([q], crs=4674).to_crs(f"+proj=laea +lon_0={lon} +lat_0={lat} +ellps=GRS80").area[0]
    return gpd.GeoSeries([q], crs=4674).to_crs(epsg).area[0] / chao''', '''from pyproj import Geod, Transformer
def fator_area(lon, lat, epsg):
    d = 0.002
    xs, ys = [lon - d, lon + d, lon + d, lon - d], [lat - d, lat - d, lat + d, lat + d]
    a, b = Transformer.from_crs(4326, epsg, always_xy=True).transform(xs, ys)
    laco = abs(sum(a[i] * b[(i + 1) % 4] - a[(i + 1) % 4] * b[i] for i in range(4))) / 2
    return laco / abs(Geod(ellps="WGS84").polygon_area_perimeter(xs, ys)[0])'''],
    "a02.3": ['''from pyproj import Geod, Transformer
def fatores(lon, lat, epsg):
    g = Geod(ellps="GRS80")
    t = Transformer.from_crs(4674, epsg, always_xy=True)
    x0, y0 = t.transform(lon, lat)
    def escala(rumo):
        a, b, _ = g.fwd(lon, lat, rumo, 10)
        x, y = t.transform(a, b)
        return ((x - x0) ** 2 + (y - y0) ** 2) ** .5 / 10
    return [escala(0), escala(90)]'''],
    "a02.4": ['''import geopandas as gpd
from pyproj import Geod
def melhor_para_area(poligono, candidatos):
    s = gpd.GeoSeries([poligono], crs=4674)
    certa = abs(Geod(ellps="GRS80").geometry_area_perimeter(poligono)[0])
    erros = {c: abs(s.to_crs(c).area.iloc[0] - certa) / certa * 100 for c in candidatos}
    m = min(erros, key=erros.get)
    return m, erros[m]'''],
    "a02.5": ['''def crs_sob_medida(poligono):
    x, y = poligono.representative_point().x, poligono.centroid.y
    return f"+proj=laea +lon_0={poligono.centroid.x} +lat_0={y} +datum=WGS84 +units=m +no_defs"''', '''from pyproj import CRS
def crs_sob_medida(poligono):
    x0, y0, x1, y1 = poligono.bounds
    return CRS.from_dict({"proj": "laea", "lat_0": (y0 + y1) / 2, "lon_0": (x0 + x1) / 2, "ellps": "GRS80"})'''],
    "a03.2": ['''from shapely import make_valid
from shapely.geometry import MultiPolygon
def consertar(g):
    if g.is_valid:
        return g
    def abrir(v):
        if v.geom_type == "Polygon":
            return [v]
        return [p for q in getattr(v, "geoms", []) for p in abrir(q)]
    return MultiPolygon(abrir(make_valid(g)))''', '''from shapely.ops import unary_union
from shapely import extract_unique_points, get_parts, make_valid
def consertar(g):
    return unary_union([p for p in get_parts(make_valid(g)) if p.area > 0])'''],
    "a03.3": ['''from shapely.validation import explain_validity
def defeitos(camada):
    achados = []
    for _, linha in camada.iterrows():
        g = linha["geometry"]
        if g is None or g.is_empty:
            achados.append([linha["codigo"], "sem geometria"])
            continue
        motivo = explain_validity(g).partition("[")[0]
        if motivo != "Valid Geometry":
            achados.append([linha["codigo"], motivo])
    return achados'''],
    "a03.4": ['''from itertools import combinations
def sobrepostos(camada, minimo):
    pares = []
    for (a, f), (b, g) in combinations(zip(camada["codigo"], camada["geometry"]), 2):
        if f.intersection(g).area > minimo:
            pares.append((min(a, b), max(a, b)))
    pares.sort()
    return pares''', '''def sobrepostos(camada, minimo):
    c = camada.sort_values("codigo").reset_index(drop=True)
    i, j = c.sindex.query(c.geometry, predicate="intersects")
    return [(c.codigo[a], c.codigo[b]) for a, b in sorted(zip(i, j)) if a < b and c.geometry[a].intersection(c.geometry[b]).area > minimo]'''],
    "a03.5": ['''import geopandas as gpd
from shapely import make_valid
from shapely.ops import unary_union
def limpar(camada, coluna):
    linhas = []
    for valor in sorted(camada[coluna].dropna().unique()):
        partes = []
        for g in camada.loc[camada[coluna] == valor, "geometry"]:
            if g is None or g.is_empty:
                continue
            v = make_valid(g)
            partes += [p for p in getattr(v, "geoms", [v]) if p.area > 0]
        if partes:
            u = unary_union(partes)
            linhas.append({coluna: valor, "geometry": u, "area_ha": u.area / 1e4})
    return gpd.GeoDataFrame(linhas, crs=camada.crs)'''],
    "a04.2": ['''import math
def chave(valor):
    if valor is None:
        return None
    if isinstance(valor, float):
        if math.isnan(valor):
            return None
        valor = int(valor)
    s = "".join(str(valor).split())
    if s.endswith(".0"):
        s = s[:-2]
    return s[:6] if s.isdigit() and 6 <= len(s) <= 7 else None'''],
    "a04.3": ['''def conferir_chaves(mapa, tabela):
    vistas, rep = set(), set()
    for t in tabela:
        (rep if t in vistas else vistas).add(t)
    return {"repetidas": sorted(rep), "mapa sem dado": sorted({m for m in mapa if m not in vistas}), "dado sem mapa": sorted(vistas.difference(mapa))}'''],
    "a04.4": ['''import unicodedata
def nome_limpo(texto):
    r = ""
    for c in unicodedata.normalize("NFKD", texto.casefold()):
        if unicodedata.category(c) == "Mn":
            continue
        r += c if c.isalnum() else " "
    return " ".join(r.split())''', '''def nome_limpo(texto):
    t = texto.lower().translate(str.maketrans("áàâãéêíóôõúüç", "aaaaeeiooouuc"))
    for c in "-'’":
        t = t.replace(c, " ")
    while "  " in t:
        t = t.replace("  ", " ")
    return t.strip()'''],
    "a05.2": ['''import geopandas as gpd
def repartir(bairros, varzea):
    agua = gpd.GeoDataFrame(geometry=[varzea], crs=bairros.crs)
    b = bairros.assign(cheia=bairros.area)
    d = gpd.overlay(b, agua, how="intersection")
    return (d["pessoas"] * d.area / d["cheia"]).sum()''', '''def repartir(bairros, varzea):
    total = 0
    for _, b in bairros.iterrows():
        total += b["pessoas"] * b.geometry.intersection(varzea).area / b.geometry.area
    return total'''],
    "a05.4": ['''import geopandas as gpd
def repartir_casas(bairros, casas, varzea):
    b = bairros.reset_index(drop=True)
    j = gpd.sjoin(casas, b, predicate="within")
    j["molhada"] = j.within(varzea)
    f = j.groupby("index_right")["molhada"].mean()
    area = b.intersection(varzea).area / b.area
    return float((b["pessoas"] * f.reindex(b.index).fillna(area)).sum())'''],
    "a05.6": ['''def plano_abrigos(bairros, casas, varzea, abrigos):
    a = abrigos.to_crs(31985)
    plano = {n: 0 for n, g in zip(a["nome"], a.geometry) if not varzea.contains(g)}
    lugar = dict(zip(a["nome"], a.geometry))
    for _, b in bairros.iterrows():
        minhas = [c for c in casas.geometry if b.geometry.contains(c)]
        for c in minhas:
            if varzea.contains(c):
                alvo = min(plano, key=lambda n: lugar[n].distance(c))
                plano[alvo] += b["pessoas"] / len(minhas)
    return plano'''],
    "a06.2": ['''def caixas_tocam(a, b):
    separadas = a[2] < b[0] or b[2] < a[0] or a[3] < b[1] or b[3] < a[1]
    return not separadas''', '''def caixas_tocam(a, b):
    return max(a[0], b[0]) <= min(a[2], b[2]) and max(a[1], b[1]) <= min(a[3], b[3])'''],
    "a06.3": ['''from collections import defaultdict
from math import floor
def montar_grade(pontos, lado):
    g = defaultdict(list)
    for i in range(len(pontos)):
        g[floor(pontos[i][0] / lado), floor(pontos[i][1] / lado)].append(i)
    return g'''],
    "a06.4": ['''from math import floor, hypot
def perto_de(pontos, grade, lado, x, y, raio):
    n = int(raio / lado) + 1
    c, l = floor(x / lado), floor(y / lado)
    r = set()
    for i in range(c - n, c + n + 1):
        for j in range(l - n, l + n + 1):
            for k in grade.get((i, j), ()):
                p = pontos[k]
                if hypot(p[0] - x, p[1] - y) <= raio:
                    r.add(k)
    return sorted(r)'''],
    "a06.6": ['''import geopandas as gpd
def em_qual(pontos, bairros):
    p, b = gpd.GeoDataFrame(geometry=pontos), gpd.GeoDataFrame(geometry=bairros)
    j = gpd.sjoin(p, b, predicate="intersects").groupby(level=0)["index_right"].min()
    return [int(j[i]) if i in j.index else None for i in range(len(pontos))]''', '''from shapely.strtree import STRtree
def em_qual(pontos, bairros):
    t = STRtree(bairros)
    r = []
    for p in pontos:
        k = sorted(t.query(p, predicate="covered_by"))
        r.append(k[0] if k else None)
    return r'''],
    "a07.2": ['''import pandas as pd
def taxa_por_grade(lugares, lado):
    d = pd.DataFrame(lugares, columns=["x", "y", "c", "p"])
    s = d.groupby([(d.x // lado).astype(int), (d.y // lado).astype(int)])[["c", "p"]].sum()
    s = s[s.p > 0]
    return (1000 * s.c / s.p).to_dict()'''],
    "a07.3": ['''import numpy as np
def suavizar(casos, pessoas):
    c, p = np.array(casos, float), np.array(pessoas, float)
    m = c.sum() / p.sum()
    if m == 0:
        return [0.0] * len(c)
    v = max((p * (c / p - m) ** 2).sum() / p.sum() - m / p.mean(), 0)
    w = v / (v + m / p)
    return w * c / p + (1 - w) * m'''],
    "a07.5": ['''import numpy as np
def consertar_mapa(camada):
    r = camada.copy()
    v = r[r["casos"].notnull() & r["populacao"].gt(0)]
    r["taxa"] = np.nan
    r.loc[v.index, "taxa"] = np.array(suavizar(v["casos"].tolist(), v["populacao"].tolist())) * 10000
    q = np.nanpercentile(r["taxa"], [25, 50, 75])
    r["classe"] = np.where(r["taxa"].isna(), 0, 1 + np.searchsorted(q, r["taxa"], side="left"))
    return r
''' ],
    "a08.2": ['''def vizinhos(camada):
    c = camada.reset_index(drop=True)
    r = {i: [] for i in range(len(c))}
    for i, j in zip(*c.sindex.query(c.geometry, predicate="intersects")):
        if i != j:
            r[int(i)].append(int(j))
    return {i: sorted(v) for i, v in r.items()}''', '''def vizinhos(camada):
    g = list(camada.geometry)
    r = {}
    for i, a in enumerate(g):
        r[i] = []
        for j, b in enumerate(g):
            if i != j and a.distance(b) == 0:
                r[i].append(j)
    return r'''],
    "a08.3": ['''import numpy as np
def moran(valores, viz):
    z = np.array(valores, float) - np.mean(valores)
    w = np.zeros((len(z), len(z)))
    for i, js in viz.items():
        w[i, js] = 1
    return float(len(z) / w.sum() * (z @ w @ z) / (z @ z))'''],
    "a08.4": ['''import random
def valor_p(valores, viz, vezes, semente):
    r = random.Random(semente)
    alvo = moran(valores, viz)
    n = sum(moran(r.sample(valores, len(valores)), viz) >= alvo for _ in range(vezes))
    return (n + 1) / (vezes + 1)
import random
def moran(valores, viz):
    m = sum(valores) / len(valores)
    z = [v - m for v in valores]
    return len(z) / sum(map(len, viz.values())) * sum(z[i] * z[j] for i in viz for j in viz[i]) / sum(a * a for a in z)'''],
    "a09.2": ['''import numpy as np
def idw(estacoes, x, y, potencia):
    e = np.array(estacoes, float)
    d = np.hypot(e[:, 0] - x, e[:, 1] - y)
    if (d == 0).any():
        return e[d.argmin(), 2]
    return np.average(e[:, 2], weights=d ** -potencia)'''],
    "a09.4": ['''import numpy as np
def erro_por_bloco(estacoes, potencia, lado):
    e = np.array(estacoes, float)
    blocos = {}
    for k, (x, y) in enumerate((e[:, :2] // lado).astype(int)):
        blocos.setdefault((x, y), []).append(k)
    erros = []
    for fora in blocos.values():
        treino = np.delete(e, fora, axis=0)
        if not len(treino):
            continue
        for x, y, chuva in e[fora]:
            d = np.maximum(np.hypot(treino[:, 0] - x, treino[:, 1] - y), 1e-12)
            erros.append(np.average(treino[:, 2], weights=d ** -float(potencia)) - chuva)
    return float(np.sqrt(np.mean(np.square(erros))))'''],
    "a10.2": ['''import networkx as nx
def montar_rio(trechos, barco):
    g = nx.DiGraph()
    for a, b, km, c in trechos:
        g.add_weighted_edges_from([(a, b, 60 * km / (barco + c))], weight="minutos")
        if c < barco:
            g.add_weighted_edges_from([(b, a, 60 * km / (barco - c))], weight="minutos")
    return g'''],
    "a10.3": ['''import networkx as nx
def quem_chega(grafo, posto, limite):
    ok = []
    for v in grafo.nodes:
        if nx.has_path(grafo, v, posto) and nx.dijkstra_path_length(grafo, v, posto, weight="minutos") <= limite:
            ok.append(v)
    return sorted(ok)''', '''import networkx as nx
def quem_chega(grafo, posto, limite):
    t = nx.shortest_path_length(grafo, target=posto, weight="minutos")
    return sorted(v for v, m in t.items() if m <= limite)'''],
    "a10.4": ['''import networkx as nx
def melhor_lugar(grafo, candidatos, pessoas):
    melhor = None
    for c in candidatos:
        t = dict(nx.shortest_path_length(grafo, target=c, weight="minutos"))
        try:
            nota = sum(n * t[v] for v, n in pessoas.items()) / sum(pessoas.values())
        except KeyError:
            continue
        if melhor is None or nota < melhor[1]:
            melhor = (c, nota)
    return melhor'''],
    "a10.6": ['''import networkx as nx
def dois_postos(grafo, candidatos, pessoas, limite):
    c = sorted(candidatos)
    t = {k: nx.shortest_path_length(grafo, target=k, weight="minutos") for k in c}
    pares = [(a, b) for i, a in enumerate(c) for b in c[i + 1:]]
    conta = lambda p: sum(n for v, n in pessoas.items() if min(t[p[0]].get(v, 1e9), t[p[1]].get(v, 1e9)) <= limite)
    m = max(pares, key=conta)
    return [list(m), conta(m)]'''],
    "a11.2": ['''def pixel_de(origem, lado, forma, x, y):
    dx, dy = x - origem[0], origem[1] - y
    if dx < 0 or dy < 0 or dx >= forma[1] * lado or dy >= forma[0] * lado:
        return None
    return int(dy / lado), int(dx / lado)'''],
    "a11.3": ['''import numpy as np
def ndvi(vermelho, infravermelho, nuvem):
    v, i = vermelho.astype("int64"), infravermelho.astype("int64")
    s = np.where(nuvem | (v + i == 0), np.nan, v + i)
    return (i - v) / s'''],
    "a11.4": ['''import numpy as np
def media_por_zona(indice, zonas):
    r = {}
    for z in set(zonas.ravel().tolist()) - {0}:
        m = np.nanmean(np.append(indice[zonas == z], np.nan)) if np.isfinite(indice[zonas == z]).any() else None
        r[z] = m
    return r'''],
    "a11.5": ['''import numpy as np
def conferir_mapa(mapa, campo):
    m, c = np.array(mapa), np.array(campo)
    vp, fp, fn = int(((m == 1) & (c == 1)).sum()), int(((m == 1) & (c == 0)).sum()), int(((m == 0) & (c == 1)).sum())
    return {"geral": float((m == c).mean()), "usuário": vp / (vp + fp) if vp + fp else None, "produtor": vp / (vp + fn) if vp + fn else None}'''],
    "a11.6": ['''import numpy as np
def calibrar(indice, origem, lado, treino, teste):
    def valores(ps):
        v = []
        for x, y, m in ps:
            c, l = int((x - origem[0]) // lado), int((origem[1] - y) // lado)
            if l in range(indice.shape[0]) and c in range(indice.shape[1]) and np.isfinite(indice[l, c]):
                v.append([indice[l, c], m])
        return np.array(v)
    a, b = valores(treino), valores(teste)
    melhor, nota = None, -1
    for corte in np.arange(0.05, 0.96, 0.05):
        n = ((a[:, 0] >= corte) == (a[:, 1] == 1)).mean()
        if n > nota:
            melhor, nota = corte, n
    return melhor, ((b[:, 0] >= melhor) == (b[:, 1] == 1)).mean()'''],
    "a12.2": ['''import hashlib
def impressao(linhas):
    t = sorted(repr(sorted(l.items())) for l in linhas)
    return hashlib.sha256(repr(t).encode("utf-8")).hexdigest()'''],
    "a12.3": ['''import random
def amostra(itens, n, semente):
    s = random.Random(semente)
    fila = sorted(itens)
    s.shuffle(fila)
    return sorted(fila[:n])''', '''import numpy as np
def amostra(itens, n, semente):
    g = np.random.default_rng(semente)
    return sorted(str(x) for x in g.choice(sorted(itens), n, replace=False))'''],
    "a12.4": ['''import math
def conferir_contrato(linhas, contrato):
    ruins = []
    for n in range(len(linhas)):
        for col in contrato:
            t, a, b = contrato[col]
            v = linhas[n].get(col)
            if v is None or (isinstance(v, float) and math.isnan(v)):
                motivo = "falta"
            elif type(v) is not t:
                motivo = "tipo"
            elif v < a or v > b:
                motivo = "fora"
            else:
                continue
            ruins.append([n, col, motivo])
    return ruins'''],
    "a13.1": ['''import csv
from pyproj import Geod
PERGUNTA = "B"
def ler_sedes(uf):
    with open("municipios.csv", encoding="utf-8") as f:
        return [{"nome": l["nome"], "lat": float(l["lat"]), "lon": float(l["lon"]), "capital": l["capital"] == "1"} for l in csv.DictReader(f) if l["uf"] == uf]
from math import cos, radians, hypot
def analise(sedes, limite):
    r = []
    for a in sedes:
        n = -1
        for b in sedes:
            dy = (a["lat"] - b["lat"]) * 111
            dx = (a["lon"] - b["lon"]) * 111.3 * cos(radians((a["lat"] + b["lat"]) / 2))
            n += hypot(dx, dy) <= limite
        if n >= 5:
            r.append(a["nome"])
    r.sort()
    return r''', '''import csv
import networkx as nx
from pyproj import Transformer
PERGUNTA = "C"
def analise(sedes, limite):
    x0, y0 = sedes[0]["lon"], sedes[0]["lat"]
    t = Transformer.from_crs(4674, f"+proj=aeqd +lon_0={x0} +lat_0={y0} +ellps=GRS80", always_xy=True)
    p = {s["nome"]: t.transform(s["lon"], s["lat"]) for s in sedes}
    g = nx.Graph()
    g.add_nodes_from(p)
    for a in p:
        for b in p:
            if a < b and ((p[a][0] - p[b][0]) ** 2 + (p[a][1] - p[b][1]) ** 2) ** .5 <= limite * 1000:
                g.add_edge(a, b)
    return sorted(nx.node_connected_component(g, next(s["nome"] for s in sedes if s["capital"])))'''],
}
# a07.5 e outras usam funções que o código inicial já traz
USA = {"a07.5": "a07.3"}

ERRADAS = {
    "a01.2": [("def epsg_utm(lon, lat):\n    return 32700 + int((lon + 180) // 6) + 1", "31960")],
    "a01.4": [("def consertar(camada, certo_epsg):\n    return camada.to_crs(4674)", "etiqueta")],
    "a02.2": [("import geopandas as gpd\nfrom shapely.geometry import box\ndef fator_area(lon, lat, epsg):\n    q = gpd.GeoSeries([box(lon - .01, lat - .01, lon + .01, lat + .01)], crs=4674)\n    return q.to_crs(epsg).area[0] / q.area[0]", "Geod")],
    "a02.3": [("from pyproj import CRS, Proj\ndef fatores(lon, lat, epsg):\n    f = Proj(CRS(epsg)).get_factors(lon, lat)\n    return f.meridional_scale, f.parallel_scale", "distância entre os pontos"), ("from math import cos, radians\ndef fatores(lon, lat, epsg):\n    return 1 / cos(radians(lat)), 1 / cos(radians(lat))", "100")],
    "a03.4": [("def sobrepostos(camada, minimo):\n    r = []\n    for i, a in camada.iterrows():\n        for j, b in camada.iterrows():\n            if i != j and a.geometry.overlaps(b.geometry):\n                r.append((a.codigo, b.codigo))\n    return r", "encostam")],
    "a03.5": [("def limpar(camada, coluna):\n    c = camada.dissolve(by=coluna, as_index=False)\n    c['area_ha'] = c.area / 10000\n    return c", "aldeia")],
    "a04.2": [("def chave(valor):\n    try:\n        return str(int(valor))[:6]\n    except (TypeError, ValueError):\n        return None", "tamanho")],
    "a04.5": [("def juntar(municipios, boletim):\n    return municipios.merge(boletim[['codigo', 'casos']], on='codigo', how='left')", "mesmas linhas")],
    "a05.6": [("def plano_abrigos(bairros, casas, varzea, abrigos):\n    return {'I': 450, 'E': 425}", "quatro bairros")],
    "a06.6": [("from shapely import STRtree\ndef em_qual(pontos, bairros):\n    t = STRtree(bairros)\n    return [int(t.nearest(p)) for p in pontos]", "candidatos")],
    "a07.3": [("def suavizar(casos, pessoas):\n    m = sum(casos) / sum(pessoas)\n    return [(c / p + m) / 2 for c, p in zip(casos, pessoas)]", "fórmula")],
    "a08.3": [("def moran(valores, viz):\n    m = sum(valores) / len(valores)\n    z = [v - m for v in valores]\n    return sum(z[i] * z[j] for i in viz for j in viz[i]) / sum(a * a for a in z)", "0,333")],
    "a09.4": [("def erro_por_bloco(estacoes, potencia, lado):\n    q = []\n    for i, e in enumerate(estacoes):\n        o = estacoes[:i] + estacoes[i + 1:]\n        q.append((idw(o, e[0], e[1], potencia) - e[2]) ** 2)\n    return (sum(q) / len(q)) ** .5\ndef idw(es, x, y, p):\n    a = b = 0\n    for u, v, c in es:\n        d = ((u - x) ** 2 + (v - y) ** 2) ** .5\n        a += c / d ** p\n        b += 1 / d ** p\n    return a / b", "vizinhos")],
    "a10.3": [("import networkx as nx\ndef quem_chega(grafo, posto, limite):\n    return sorted(nx.single_source_dijkstra_path_length(grafo.to_undirected(), posto, cutoff=limite, weight='minutos'))", "Vire as setas")],
    "a10.6": [("def dois_postos(grafo, candidatos, pessoas, limite):\n    a, b = sorted(sorted(candidatos), key=lambda c: -pessoas[c])[:2]\n    return (min(a, b), max(a, b)), pessoas[a] + pessoas[b]", "união")],
    "a11.3": [("def ndvi(vermelho, infravermelho, nuvem):\n    r = (infravermelho.astype('int16') - vermelho.astype('int16')) / (infravermelho.astype('int16') + vermelho.astype('int16'))\n    r[nuvem] = float('nan')\n    return r", "65.535")],
    "a11.6": [("import numpy as np\ndef calibrar(indice, origem, lado, treino, teste):\n    return 0.3, 0.5", "sorteada")],
    "a12.2": [("import hashlib\ndef impressao(linhas):\n    return hashlib.sha256(str(sorted({str(sorted(l.items())) for l in linhas})).encode()).hexdigest()", "repetida")],
    "a12.4": [("def conferir_contrato(linhas, contrato):\n    return [(i, c, 'fora') for i, l in enumerate(linhas) for c, (t, a, b) in contrato.items() if not a <= l.get(c, a - 1) <= b]", "falta")],
    "a13.1": [("PERGUNTA = 'A'\ndef analise(sedes, limite):\n    return ['Baraúna', 'Caraúbas']", "mapa escondido")],
}
