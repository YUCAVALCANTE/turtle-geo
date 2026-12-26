"""Turtle.geo: o que existe em volta do código da pessoa.

- imprimir()/stamp(): "imprime" uma camada no mapa do jogo (vira GeoJSON em graus, com tinta, nome e coluna).
- read_file()/to_file() do GeoPandas em versão leve, só para GeoJSON (as bibliotecas de arquivo pesam 10 MB e não fazem falta).
- _rodar(): executa o código, guarda a saída e roda as verificações da missão, na ordem.
"""
import ast
import contextlib
import copy
import io
import json
import math
import os
import re
import sys
import traceback

TINTAS = {"mar": "mar", "sea": "mar", "sol": "sol", "sun": "sol", "urucum": "urucum", "annatto": "urucum",
          "mata": "mata", "forest": "mata", "tinta": "tinta", "ink": "tinta", "areia": "areia", "sand": "areia"}
_LIMITE = 900  # pontos ou formas por camada, para o mapa continuar leve
_CAMADAS = []


def _num(v):
    try:
        f = float(v)
    except (TypeError, ValueError):
        return None if v is None else str(v)
    if math.isnan(f) or math.isinf(f):
        return None
    return int(f) if f == int(f) and abs(f) < 1e15 else round(f, 6)


def _lat_lon(p):
    """Aceita {"lat": , "lon": } ou (lat, lon) com nomes nas duas línguas."""
    if isinstance(p, dict):
        return p["lat"], p["lon"]
    return p[0], p[1]


def _feicao(geometria, nome=None, valor=None):
    return {"g": geometria, "n": None if nome is None else str(nome), "v": _num(valor)}


def _de_pontos(pontos, linha):
    if linha:
        return [_feicao({"type": "LineString", "coordinates": [[float(b), float(a)] for a, b in map(_lat_lon, pontos)]})]
    fs = []
    for p in pontos:
        la, lo = _lat_lon(p)
        nome = (p.get("nome") or p.get("name")) if isinstance(p, dict) else None
        fs.append(_feicao({"type": "Point", "coordinates": [float(lo), float(la)]}, nome))
    return fs


def _shapely(geoms, nomes=None, valores=None):
    from shapely.geometry import mapping
    fs = []
    for i, g in enumerate(geoms):
        if g is None or g.is_empty:
            continue
        fs.append(_feicao(mapping(g), nomes[i] if nomes else None, valores[i] if valores else None))
    return fs


def imprimir(camada, tinta="mar", nome=None, coluna=None, linha=False, cortes=None):
    """Imprime uma camada no mapa do jogo. cortes: limites de cima das classes, do menor para o maior."""
    t = TINTAS.get(str(tinta))
    if t is None:
        raise ValueError(f"tinta/ink {tinta!r}: " + ", ".join(sorted(set(TINTAS))))
    unidade, reg = "graus", {}
    mod = type(camada).__module__
    if mod.startswith("numpy") and getattr(camada, "ndim", 0) == 2:
        reg = {"grade": [[_num(v) for v in lin] for lin in camada.tolist()]}
        fs = []
    elif mod.startswith("geopandas"):
        c = camada
        if c.crs is not None and not c.crs.is_geographic:
            c = c.to_crs(4326)
        elif c.crs is None and len(c) and max(abs(v) for v in c.total_bounds) > 360:
            unidade = "metros"
        geo = list(c.geometry)
        tem = hasattr(c, "columns")
        nomes = next((list(c[k]) for k in ("nome", "name") if tem and k in c.columns), None)
        vals = list(c[coluna]) if coluna else None
        fs = _shapely(geo, nomes, vals)
    elif hasattr(camada, "geom_type"):
        fs = _shapely([camada])
        if max(abs(v) for v in camada.bounds or (0,)) > 360:
            unidade = "metros"
    elif isinstance(camada, (list, tuple)) and camada and hasattr(camada[0], "geom_type"):
        fs = _shapely(camada)
        if max(abs(v) for g in camada for v in g.bounds) > 360:
            unidade = "metros"
    elif isinstance(camada, dict) and "lat" in camada:
        fs = _de_pontos([camada], False)
    else:
        fs = _de_pontos(list(camada), linha)
    _CAMADAS.append({"tinta": t, "nome": None if nome is None else str(nome), "coluna": coluna, "unidade": unidade, "feicoes": fs[:_LIMITE], **reg})
    if cortes is not None:
        _CAMADAS[-1]["cortes"] = sorted(float(c) for c in cortes)


def stamp(layer, ink="sea", name=None, column=None, line=False, breaks=None):
    """Stamps a layer on the game map."""
    imprimir(layer, ink, name, column, line, breaks)


def _geopandas_leve():
    import geopandas as gpd
    if getattr(gpd, "_leve", False):
        return
    from shapely.geometry import shape

    def read_file(caminho, *_, **__):
        with open(caminho, encoding="utf-8") as f:
            d = json.load(f)
        fs = d["features"]
        crs = d.get("crs", {}).get("properties", {}).get("name", "EPSG:4326")
        cols = {}
        for k in (fs[0]["properties"] if fs else {}):
            cols[k] = [x["properties"].get(k) for x in fs]
        return gpd.GeoDataFrame(cols, geometry=[shape(x["geometry"]) if x["geometry"] else None for x in fs], crs=crs)

    def to_file(self, caminho, *_, **__):
        with open(caminho, "w", encoding="utf-8") as f:
            f.write(self.to_json())

    gpd.read_file = read_file
    gpd.GeoDataFrame.to_file = to_file
    gpd._leve = True


def _perto(a, b, tol=.01):
    """a está perto de b? tol é relativa (0.01 = 1%)."""
    try:
        return abs(float(a) - float(b)) <= max(abs(b) * tol, 1e-9)
    except (TypeError, ValueError):
        return False


def _igual(a, b, tol=1e-6):
    """Compara respostas de qualquer formato: números com folga, listas, dicionários, conjuntos, grades e vazios."""
    if hasattr(a, "tolist"):
        a = a.tolist()
    if hasattr(b, "tolist"):
        b = b.tolist()
    if a is None or b is None or isinstance(a, bool) or isinstance(b, bool):
        return a is b or (isinstance(a, bool) and isinstance(b, bool) and a == b)
    if isinstance(b, (int, float)):
        if not isinstance(a, (int, float)):
            return False
        if math.isnan(b) or math.isnan(a):
            return math.isnan(b) and math.isnan(a)
        return a == b or abs(a - b) <= max(abs(b) * tol, 1e-9)
    if isinstance(b, (list, tuple)):
        return isinstance(a, (list, tuple)) and len(a) == len(b) and all(_igual(x, y, tol) for x, y in zip(a, b))
    if isinstance(b, dict):
        return isinstance(a, dict) and set(a) == set(b) and all(_igual(a[k], b[k], tol) for k in b)
    return type(a) is type(b) and a == b


_NOTA = {}


def _curto(v):
    t = " ".join(repr(v.tolist() if hasattr(v, "tolist") else v).split())
    return t if len(t) <= 150 else t[:147] + "..."


def _confere(f, casos, esperado, tol=1e-6):
    """Chama a função da pessoa em cada caso e compara com a referência. Guarda o caso que falhou, para mostrar."""
    for c in casos:
        c = c if isinstance(c, tuple) else (c,)
        _NOTA.clear()
        _NOTA["chamada"] = f"{f.__name__}({', '.join(map(_curto, c))})"
        quer = esperado(*copy.deepcopy(c))
        veio = f(*copy.deepcopy(c))
        if not _igual(veio, quer, tol):
            _NOTA.update(veio=_curto(veio), quer=_curto(quer))
            return False
    _NOTA.clear()
    return True


def _usa(codigo, *nomes):
    """O código usa algum destes nomes (função, método, atributo ou variável)? Comentários não contam."""
    try:
        arv = ast.parse(codigo)
    except SyntaxError:
        return False
    vistos = {n.id for n in ast.walk(arv) if isinstance(n, ast.Name)} | {n.attr for n in ast.walk(arv) if isinstance(n, ast.Attribute)}
    vistos |= {n.arg for n in ast.walk(arv) if isinstance(n, ast.keyword)} | {str(n.value) for n in ast.walk(arv) if isinstance(n, ast.Constant)}
    return any(n in vistos for n in nomes)


def _rodar(pedido):
    p = json.loads(pedido)
    _CAMADAS.clear()
    for nome, txt in p.get("arquivos", {}).items():
        if os.path.dirname(nome):
            os.makedirs(os.path.dirname(nome), exist_ok=True)
        with open(nome, "w", encoding="utf-8") as f:
            f.write(txt)
    if "geopandas" in p.get("pacotes", []):
        _geopandas_leve()
    saida = io.StringIO()
    ns = {"__name__": "__main__", "imprimir": imprimir, "stamp": stamp}
    r = {"ok": True, "erro": None, "verifica": None}
    with contextlib.redirect_stdout(saida), contextlib.redirect_stderr(io.StringIO()):
        try:
            if p.get("junta"):  # projeto avançado: o código das etapas anteriores roda calado e sem sujar o mapa
                with contextlib.redirect_stdout(io.StringIO()):
                    exec(compile(p["junta"], "<junta>", "exec"), ns)
                _CAMADAS.clear()
            if p.get("antes"):
                exec(compile(p["antes"], "<antes>", "exec"), ns)
            arv = ast.parse(p["codigo"], "<codigo>")
            # como num notebook: se a última linha é uma expressão, o valor dela aparece
            fim = arv.body.pop() if arv.body and isinstance(arv.body[-1], ast.Expr) else None
            exec(compile(arv, "<codigo>", "exec"), ns)
            if fim is not None:
                v = eval(compile(ast.Expression(fim.value), "<codigo>", "eval"), ns)
                if v is not None:
                    print(v)
        except BaseException as e:  # noqa: BLE001
            r["ok"] = False
            linha = getattr(e, "lineno", None) if isinstance(e, SyntaxError) else None
            if linha is None:
                for q in traceback.extract_tb(e.__traceback__):
                    if q.filename == "<codigo>":
                        linha = q.lineno
            r["erro"] = {"tipo": type(e).__name__, "msg": str(e.msg if isinstance(e, SyntaxError) else e)[:400], "linha": linha}
    txt = saida.getvalue()
    r["saida"] = txt if len(txt) < 6000 else txt[:6000] + "\n(...)"
    if r["ok"] and p.get("verifica"):
        _NOTA.clear()
        ns.update(_perto=_perto, _usa=_usa, _confere=_confere, _igual=_igual, _saida=txt, _camadas=_CAMADAS, _codigo=p["codigo"], math=math, re=re, json=json)
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            # nível avançado: a referência e os casos escondidos entram depois do código da pessoa; se uma chamada dela
            # quebrar aqui, o teste que depende do resultado falha e mostra o motivo
            camadas = len(_CAMADAS)
            for bloco in ast.parse(p.get("provas") or "").body:
                try:
                    exec(compile(ast.Module([bloco], []), "<provas>", "exec"), ns)
                except Exception as e:  # noqa: BLE001
                    r.setdefault("quebra", f"{type(e).__name__}: {e}"[:300])
            del _CAMADAS[camadas:]
            for i, teste in enumerate(p["verifica"]):
                try:
                    bom = bool(eval(teste, ns))
                except Exception as e:  # noqa: BLE001
                    bom = False
                    # um nome das provas que não chegou a existir é só o eco da quebra anterior, que já está guardada
                    if not ("quebra" in r and isinstance(e, NameError) and str(getattr(e, "name", "")).startswith("_")):
                        r["quebra"] = f"{type(e).__name__}: {e}"[:300]
                if not bom:
                    r["verifica"] = i
                    if _NOTA:
                        r["nota"] = dict(_NOTA)
                    break
            else:
                r["verifica"] = -1
    r["camadas"] = list(_CAMADAS)
    return json.dumps(r, allow_nan=False, default=str)
