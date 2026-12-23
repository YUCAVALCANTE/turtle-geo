"""As figuras das lições: cada lição tem a sua estampa, que mostra o assunto dela (a missão usa a cena do lugar).
O nome é o id da lição. Os continentes do globo são os do Natural Earth, reduzidos em mundo.json."""
import json
import math
from pathlib import Path

from shapely.geometry import Polygon

from cenas import ave, coqueiro, ondas
from gravar import AREIA, FOLHA, MAR, MATA, PAPEL, SOL, TINTA, URUCUM, Gravura, elipse, ret

MUNDO = json.loads((Path(__file__).parent / "mundo.json").read_text(encoding="utf-8"))
CLARO = "#fbf5e8"


def pino(g, x, y, s=1.0, tom=URUCUM):
    """Pino de mapa fincado: a ponta fica em (x, y)."""
    d = f"M{x} {y} C{x - 8 * s} {y - 26 * s} {x - 27 * s} {y - 36 * s} {x - 27 * s} {y - 58 * s} C{x - 27 * s} {y - 78 * s} {x - 14 * s} {y - 88 * s} {x} {y - 88 * s} C{x + 14 * s} {y - 88 * s} {x + 27 * s} {y - 78 * s} {x + 27 * s} {y - 58 * s} C{x + 27 * s} {y - 36 * s} {x + 8 * s} {y - 26 * s} {x} {y}Z"
    g.apagar(d).cor(d, tom).traco(d, 6.4 * min(1, s + .15))
    g.cor(elipse(x, y - 60 * s, 10 * s), CLARO).traco(elipse(x, y - 60 * s, 10 * s), 5 * min(1, s + .15))
    return g


def seta(g, x0, y0, x1, y1, w=9, tom=TINTA, dupla=False):
    a = math.atan2(y1 - y0, x1 - x0)
    c = 26 + w * .6

    def ponta(x, y, s):
        p = [(x + s * 6 * math.cos(a), y + s * 6 * math.sin(a))] + [(x - s * c * math.cos(a) + k * c * .62 * math.sin(a), y - s * c * math.sin(a) - k * c * .62 * math.cos(a)) for k in (-1, 1)]
        g.massa("M" + "L".join(f"{u:.1f} {v:.1f}" for u, v in p) + "Z", .7)
    g.traco(f"M{x0 + (18 * math.cos(a) if dupla else 0)} {y0 + (18 * math.sin(a) if dupla else 0)} L{x1 - 18 * math.cos(a)} {y1 - 18 * math.sin(a)}", w)
    ponta(x1, y1, 1)
    if dupla:
        ponta(x0, y0, -1)
    return g


def globo(g, cx, cy, R, lon0, lat0, grade=True):
    """Globo em projeção ortográfica, com os continentes de verdade."""
    lo0, la0 = math.radians(lon0), math.radians(lat0)

    def pr(lon, lat):
        lo, la = math.radians(lon) - lo0, math.radians(lat)
        z = math.sin(la0) * math.sin(la) + math.cos(la0) * math.cos(la) * math.cos(lo)
        return cx + R * math.cos(la) * math.sin(lo), cy - R * (math.cos(la0) * math.sin(la) - math.sin(la0) * math.cos(la) * math.cos(lo)), z
    g.cor(elipse(cx, cy, R), MAR)
    for anel in MUNDO:
        ps = []
        for lon, lat in anel:
            x, y, z = pr(lon, lat)
            if z < 0:  # atrás do globo: encosta na borda
                d = math.hypot(x - cx, y - cy) or 1
                x, y = cx + (x - cx) / d * R, cy + (y - cy) / d * R
            ps.append((x, y, z))
        if max(z for *_, z in ps) <= 0:
            continue
        pol = Polygon([(x, y) for x, y, _ in ps]).buffer(0)
        for q in (pol.geoms if hasattr(pol, "geoms") else [pol]):
            if q.area < 60:
                continue
            d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in q.exterior.coords[:-1]) + "Z"
            g.cor(d, "#ecd9a6", .3).traco(d, 3.8)

    def linha(ps, w, on=None):
        trecho, lista = [], []
        for lon, lat in ps:
            x, y, z = pr(lon, lat)
            if z > .02:
                trecho.append((x, y))
            elif trecho:
                lista.append(trecho)
                trecho = []
        lista.append(trecho)
        return ["M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in t) for t in lista if len(t) > 2]
    if grade:
        for lat in (-60, -30, 30, 60):
            for d in linha([(lon0 - 90 + k * 6, lat) for k in range(31)], 2):
                g.traco(d, 2.2, .1)
        for lon in range(-180, 180, 30):
            for d in linha([(lon, -84 + k * 6) for k in range(29)], 2):
                g.traco(d, 2.2, .1)
    g.traco(elipse(cx, cy, R), 9)
    return pr, linha


def base_mar(g, y=372, x0=30, x1=530):
    ondas(g, y, x0, x1, 62, 1.0, 0)
    ondas(g, y + 26, x0, x1, 62, 1.0, 30)


# ---------- Mundo 1 ----------
def m01_1():
    """Equador e Greenwich no globo, e o pino no Brasil."""
    g = Gravura(1101)
    pr, linha = globo(g, 280, 206, 176, -28, -4)
    for ps, tom in [([(-28 - 90 + k * 3, 0) for k in range(61)], URUCUM), ([(0, -84 + k * 4) for k in range(43)], SOL)]:
        for d in linha(ps, 9):
            g.traco(d, 15)
            g.goiva(d, 8.6, .02)
            g.cores.append((tom, Gravura(3).pincel([tuple(map(float, p.split())) for p in d[1:].split("L")], 10)))
    x, y, _ = pr(-38, -6)
    pino(g, x, y, .95)
    base_mar(g, 394, 20, 130)
    base_mar(g, 394, 410, 530)
    return g


def m01_2():
    """O poste de placas: uma sobe, a outra anda para o lado."""
    g = Gravura(1102)
    g.cor("M70 380 C130 336 240 324 330 330 C420 334 480 352 506 380 C440 404 140 406 70 380Z", AREIA)
    g.traco("M70 380 C130 336 240 324 330 330 C420 334 480 352 506 380", 6).hachura("M110 384 C200 362 380 362 470 384 L440 396 L140 396Z", 4, 10, 3, 24)
    g.cor(ret(266, 40, 22, 318), "#d2943a").traco(ret(266, 40, 22, 318), 6).entalhar(ret(268, 44, 18, 310), 90, 8, 2.6, 30)
    P1 = "M92 66 L436 56 L440 140 L96 150Z"
    P2 = "M212 164 L344 160 L350 316 L206 320Z"
    for d, tom in ((P1, SOL), (P2, "#6ea38a")):
        g.apagar(d).cor(d, tom).traco(d, 7)
    seta(g, 124, 106, 408, 98, 13, dupla=True)
    seta(g, 278, 178, 278, 304, 13, dupla=True)
    for x, y in [(108, 80), (110, 136), (424, 72), (426, 126), (226, 176), (330, 174), (222, 306), (336, 304)]:
        g.massa(elipse(x, y, 4), .3)
    coqueiro(g, 452, 354, 120, 34, .8)
    ave(g, 120, 210, .8)
    ondas(g, 408, 40, 520, 64)
    return g


def m01_3():
    """Uma folha de mapa com três pinos na costa e o rolo de tinta."""
    g = Gravura(1103)
    F = "M60 76 L444 52 L470 352 L84 380Z"
    g.cor("M76 92 L460 68 L486 368 L100 396Z", "#5f97b0").cor(F, CLARO)
    g.cor("M63 116 C130 108 170 150 214 190 C250 222 300 180 344 176 C390 176 410 260 426 355 L84 380Z", AREIA)
    g.traco("M63 116 C130 108 170 150 214 190 C250 222 300 180 344 176 C390 176 410 260 426 355", 6.4).traco(F, 7.4)
    for i in range(4):
        ondas(g, 100 + i * 28, 170 + i * 18, 440, 58, .8, (i % 2) * 24)
    for x, y in [(150, 152), (246, 206), (352, 186)]:
        pino(g, x, y, .74)
    g.apagar("M330 284 H484 V340 H330Z M398 368 H418 V414 H398Z")
    g.traco("M330 312 H316 V368 H498 V312 H484", 8).cor("M398 368 H418 V414 H398Z", "#d2943a").traco("M398 368 H418 V414 H398Z", 6)
    R = "M330 284 H484 V340 H330Z"
    g.cor(R, URUCUM).traco(R, 7.4).entalhar("M338 292 H476 V332 H338Z", 0, 9, 2.8, 26)
    return g


def m01_4():
    """A boia do ponto zero, zero: o lugar no meio do mar onde param os dados errados."""
    g = Gravura(1104)
    B = "M206 236 L354 236 L388 330 L172 330Z"
    g.cor(B, URUCUM).traco(B, 8).cor("M196 264 L364 264 L374 294 L186 294Z", CLARO).traco("M196 264 L364 264M186 294 L374 294", 5)
    T = "M238 236 L262 128 L298 128 L322 236Z"
    g.cor(T, SOL).traco(T, 7).traco("M246 200 L306 160M314 200 L254 160M238 236 L306 160", 4.6)
    PL = "M206 26 L350 34 L346 134 L204 128Z"
    g.apagar(PL).cor(PL, CLARO).traco(PL, 8)
    # "0, 0" em tipo de madeira
    for x, y in ((242, 80), (311, 84)):
        g.massa(elipse(x, y, 19, 34), .8).vazar(elipse(x, y, 7, 22), .3)
    g.massa("M268 100 h17 v12 l-11 14 h-9 l5 -13Z", .4)
    C = "M116 330 C200 316 360 316 444 330 C420 372 360 384 280 384 C200 384 140 372 116 330Z"
    g.massa(C).entalhar("M136 338 C200 328 360 328 424 338 C400 362 340 374 280 374 C220 374 160 362 136 338Z", 2, 10, 3.2, 26)
    ave(g, 110, 110, 1)
    ave(g, 456, 176, .8)
    for y, d in [(352, 0), (384, 30), (408, 8)]:
        ondas(g, y, 20, 150 + d, 62, 1, d)
        ondas(g, y, 420 - d, 540, 62, 1, d)
    for x, y, s in [(196, 402, 1), (330, 404, .8)]:
        # peixe que passa
        g.cor(f"M{x} {y} q{26 * s} {-22 * s} {56 * s} 0 q{-30 * s} {22 * s} {-56 * s} 0Z", SOL)
        g.traco(f"M{x} {y} q{26 * s} {-22 * s} {56 * s} 0 q{-30 * s} {22 * s} {-56 * s} 0Z", 4.4).massa(f"M{x + 52 * s} {y} l{20 * s} {-13 * s} l{-3 * s} {13 * s} l{3 * s} {13 * s}Z", .5).massa(elipse(x + 13 * s, y - 2, 3 * s), .2)
    return g


FIGURAS = {k.replace("_", "-"): f for k, f in list(globals().items()) if k[0] == "m" and k[1:3].isdigit() and callable(f)}
if __name__ == "__main__":
    import sys
    for k, f in FIGURAS.items():
        if len(sys.argv) < 2 or any(k.startswith(a) for a in sys.argv[1:]):
            g = f()
            open(f"/tmp/t/f-{k}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 420">{g.cor_svg()}{g.matriz_svg()}</svg>')
