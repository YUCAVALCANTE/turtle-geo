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
    base_mar(g, 374, 20, 130)
    base_mar(g, 374, 410, 530)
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
    PL = "M196 22 L362 30 L358 134 L194 128Z"
    g.apagar(PL).cor(PL, CLARO).traco(PL, 8)
    # "0°" em tipo de madeira
    g.massa(elipse(262, 80, 25, 36), .8).vazar(elipse(262, 80, 9, 23), .3).massa(elipse(313, 60, 14), .5).vazar(elipse(313, 60, 6), .2)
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



def folha(g, d, tom=CLARO, sombra="#5f97b0"):
    """Folha de papel com a sombra da segunda chapa."""
    g.cor(d, sombra)
    t, p = g.cores.pop()
    from shapely import affinity
    g.cores.append((t, affinity.translate(p, 14, 14)))
    return g.apagar(d).cor(d, tom).traco(d, 7)


def poli(ps):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in ps) + "Z"


def casa(g, x, y, s=1.0, tom=URUCUM):
    """Casinha de duas águas; (x, y) é o meio do chão."""
    A = f"M{x - 24 * s} {y} V{y - 32 * s} L{x} {y - 56 * s} L{x + 24 * s} {y - 32 * s} V{y}Z"
    g.apagar(A).cor(A, CLARO).traco(A, 5)
    T = f"M{x - 34 * s} {y - 27 * s} L{x - 5 * s} {y - 61 * s} L{x + 5 * s} {y - 61 * s} L{x + 34 * s} {y - 27 * s}Z"
    g.apagar(T).cor(T, tom).traco(T, 5)
    return g.massa(ret(x - 6 * s, y - 20 * s, 12 * s, 20 * s), .4)


# ---------- Mundo 2 ----------
def m02_1():
    """Dois graus de longitude: gordo no equador, magro perto do polo."""
    g = Gravura(1201)
    cx, cy, R = 280, 212, 180
    g.cor(elipse(cx, cy, R), MAR)

    def p(lon, lat):
        a, b = math.radians(lon), math.radians(lat)
        return cx + R * math.cos(b) * math.sin(a), cy - R * math.sin(b)
    gomo = [p(-16, k) for k in range(-88, 90, 4)] + [p(16, k) for k in range(88, -90, -4)]
    g.cor(poli(gomo), SOL)
    for lat, tom in ((0, URUCUM), (60, URUCUM)):
        faixa = [p(-16, lat - 5), p(16, lat - 5), p(16, lat + 5), p(-16, lat + 5)]
        g.cor(poli(faixa), tom)
    for lat in (-60, -30, 0, 30, 60):
        a, b = p(-90, lat), p(90, lat)
        g.traco(f"M{a[0]} {a[1]} L{b[0]} {b[1]}", 7 if lat == 0 else 3.4)
    for lon in (-72, -44, -16, 16, 44, 72):
        g.traco("M" + "L".join("%.1f %.1f" % p(lon, k) for k in range(-90, 92, 5)), 6 if abs(lon) == 16 else 3.4)
    g.traco(elipse(cx, cy, R), 9)
    seta(g, p(-16, 0)[0] - 2, cy + 34, p(16, 0)[0] + 2, cy + 34, 8, dupla=True)
    x0, y = p(-16, 60)
    seta(g, x0 - 62, y + 26, x0 - 6, y + 26, 7)
    seta(g, p(16, 60)[0] + 62, y + 26, p(16, 60)[0] + 6, y + 26, 7)
    base_mar(g, 374, 20, 150)
    base_mar(g, 374, 410, 540)
    return g


def m02_2():
    """A rota que parece torta no papel é a corda esticada no globo."""
    g = Gravura(1202)
    pr, linha = globo(g, 280, 212, 180, -20, 22)
    a, b = (-38.5, -13), (-9.1, 38.7)  # Salvador e Lisboa

    def vet(lon, lat):
        lo, la = math.radians(lon), math.radians(lat)
        return math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)
    va, vb = vet(*a), vet(*b)
    om = math.acos(sum(x * y for x, y in zip(va, vb)))
    arco = []
    for k in range(41):
        t = k / 40
        v = [(math.sin((1 - t) * om) * x + math.sin(t * om) * y) / math.sin(om) for x, y in zip(va, vb)]
        arco.append((math.degrees(math.atan2(v[1], v[0])), math.degrees(math.asin(v[2]))))
    for d in linha(arco, 9):
        g.traco(d, 16)
        g.goiva(d, 9, .02)
        g.cores.append((SOL, Gravura(3).pincel([tuple(map(float, p.split())) for p in d[1:].split("L")], 10)))
    for q in (a, b):
        x, y, _ = pr(*q)
        pino(g, x, y, .72)
    ave(g, 74, 96, .9)
    ave(g, 500, 130, .7)
    base_mar(g, 374, 20, 150)
    base_mar(g, 374, 410, 540)
    return g


def m02_3():
    """Régua de madeira e corda com nós: a mesma medida, duas unidades."""
    g = Gravura(1203)
    B = "M14 92 C120 40 440 20 540 28 L548 330 C440 370 120 402 34 388Z"
    g.cor(B, "#8b5a34").entalhar(B, -5, 16, 3, 60).hachura(B, -5, 26, 3, 70).traco("M34 388 C120 402 440 370 548 330", 6)
    R = "M40 210 L516 150 L528 236 L52 298Z"
    g.cor(R, SOL).traco(R, 8)
    for k in range(21):
        t = k / 20
        x, y = 54 + t * 450, 212 - t * 57
        c = 44 if k % 5 == 0 else 24
        g.traco(f"M{x} {y} l{c * .13} {c}", 6 if k % 5 == 0 else 3.6)
    g.entalhar("M60 286 L520 226 L522 232 L60 292Z", -7, 6, 2, 30).hachura("M66 268 L518 208 L522 228 L58 290Z", -7, 9, 2.4, 40)
    # corda com nós
    C = "M54 124 C150 70 210 140 300 92 C380 50 440 104 510 64"
    g.traco(C, 18).goiva(C, 9, .02)
    g.cores.append((AREIA, Gravura(5).pincel(__import__("gravar").subcaminhos(C)[0][0], 13)))
    for x, y in ((54, 124), (168, 103), (300, 92), (412, 74), (510, 64)):
        N = elipse(x, y, 17, 21)
        g.apagar(N).cor(N, URUCUM).traco(N, 6).goiva(f"M{x - 9} {y - 6} q9 -7 18 0M{x - 10} {y + 6} q10 -7 20 0", 2.4)
    # duas etiquetas penduradas: uma com um risco só, outra com mil
    for x, y, tom, n in ((128, 306, CLARO, 1), (372, 284, "#8fbfa8", 6)):
        E = f"M{x} {y + 26} L{x + 20} {y} H{x + 96} V{y + 84} H{x + 20} L{x} {y + 58}Z"
        g.traco(f"M{x + 10} {y + 42} C{x - 30} {y + 40} {x - 34} {y - 10} {x - 22} {y - 24}", 3.6)
        g.cor(E, tom).traco(E, 6).traco(elipse(x + 18, y + 42, 6), 3.4)
        for k in range(n):
            g.traco(f"M{x + 36 + k * 9} {y + 22} V{y + 64}" if n > 1 else f"M{x + 58} {y + 18} V{y + 66}", 3.6 if n > 1 else 13)
    return g


def m02_4():
    """O satélite, os sinais e os pontos que tremem em volta do lugar certo."""
    g = Gravura(1204)
    # satélite
    g.traco("M128 74 L250 118", 7)
    for d in ("M74 44 L142 24 L160 76 L92 98Z", "M226 104 L294 84 L312 138 L244 160Z"):
        g.cor(d, "#5f97b0").traco(d, 6.4)
    for k in (1, 2):
        g.traco(f"M{74 + k * 22.6} {44 - k * 6.6} l18 53M{226 + k * 22.6} {104 - k * 6.6} l18 54", 3.6)
    g.traco("M83 71 L151 50M235 132 L303 111", 3.6)
    S = "M166 64 L214 48 L232 104 L184 122Z"
    g.apagar(S).cor(S, SOL).traco(S, 7).massa("M196 120 l22 -8 l10 20 l-28 8Z", .6)
    for k, r in enumerate((40, 70, 100)):
        g.traco(f"M{222 + r * .1:.0f} {134 + r:.0f} Q{222 + r * .72:.0f} {134 + r * .82:.0f} {222 + r * .95:.0f} {134 + r * .12:.0f}", 6 - k, .5)
    # praia com a nuvem de leituras
    g.cor("M40 372 C150 300 420 290 526 366 C420 402 140 402 40 372Z", AREIA).traco("M40 372 C150 300 420 290 526 366", 6)
    c = elipse(372, 330, 104, 34)
    g.sobre(c, "#f0b27a").traco(c, 3.4, .3)
    r = g.r
    for _ in range(17):
        a, q = r.uniform(0, 6.28), r.uniform(.25, .92)
        g.massa(elipse(372 + 104 * q * math.cos(a), 330 + 34 * q * math.sin(a), 5.6, 4.4), .4)
    pino(g, 372, 332, .95)
    ondas(g, 396, 60, 510, 64)
    return g


# ---------- Mundo 3 ----------
def m03_1():
    """Ponto, linha e polígono: o poço, a trilha e a lagoa."""
    g = Gravura(1301)
    T = "M36 330 C90 250 180 232 270 240 C380 246 470 250 528 330 C470 384 100 388 36 330Z"
    g.cor(T, AREIA).traco(T, 6.4)
    L = "M344 292 C368 262 452 262 484 292 C492 326 440 348 396 342 C350 338 330 316 344 292Z"
    g.apagar(L).cor(L, MAR).traco(L, 8)
    ondas(g, 302, 372, 470, 46, .8)
    ondas(g, 324, 366, 460, 46, .8, 14)
    from mapa import tracejado
    pts = [(96, 338), (140, 306), (196, 316), (236, 280), (300, 268), (336, 284)]
    for t in tracejado(g, pts, 9):
        g.forma(t)
    pino(g, 96, 334, .9)
    # as três formas puras, em placas penduradas numa corda
    g.traco("M40 52 C180 84 380 84 520 50", 4.6)
    for x, y, tom in ((74, 64, URUCUM), (226, 78, SOL), (378, 70, MATA)):
        P = f"M{x} {y} L{x + 108} {y - 2} L{x + 110} {y + 106} L{x + 2} {y + 108}Z"
        g.apagar(P).cor(P, tom).traco(P, 6.4).massa(ret(x + 20, y - 14, 9, 22), .3).massa(ret(x + 80, y - 14, 9, 22), .3)
    g.massa(elipse(129, 118, 15), .8)
    g.traco("M246 164 L272 110 L300 146 L324 98", 10)
    Q = "M398 150 L410 98 L456 92 L474 134 L440 164Z"
    g.massa(Q).entalhar(Q, 50, 10, 4, 20)
    return g


def m03_2():
    """O carretel mede a beira; os quadrados enchem o miolo."""
    g = Gravura(1302)
    R = [(92, 320), (150, 128), (330, 78), (478, 168), (432, 336), (250, 372)]
    d = poli(R)
    g.cor(d, FOLHA)
    pol = Polygon(R)
    for i in range(12):
        for j in range(8):
            q = [(88 + i * 36, 78 + j * 38), (124 + i * 36, 78 + j * 38), (124 + i * 36, 116 + j * 38), (88 + i * 36, 116 + j * 38)]
            if pol.buffer(-5).contains(Polygon(q)):
                g.cor(poli(q), SOL if (i + j) % 2 else "#d9cf7a").traco(poli(q), 3.4)
    g.traco(d, 18)
    g.goiva(d, 7, .02)
    for a, b in zip(R, R[1:] + R[:1]):
        n = int(math.dist(a, b) / 24)
        for k in range(1, n):
            x, y = a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n
            L = math.dist(a, b)
            g.traco(f"M{x - (b[1] - a[1]) / L * 7:.1f} {y + (b[0] - a[0]) / L * 7:.1f} L{x + (b[1] - a[1]) / L * 7:.1f} {y - (b[0] - a[0]) / L * 7:.1f}", 3)
    for x, y in R:
        g.massa(elipse(x, y, 11), .5)
    # carretel de trena
    c = elipse(92, 320, 44)
    g.apagar(c).cor(c, URUCUM).traco(c, 8).traco(elipse(92, 320, 26), 4).massa(elipse(92, 320, 9), .4).traco("M92 320 L64 352", 7).massa(elipse(62, 355, 8), .4)
    return g


def m03_3():
    """A cerca que se cruza no meio: o laço."""
    g = Gravura(1303)
    g.cor("M30 350 C120 290 440 290 532 350 C430 400 130 400 30 350Z", FOLHA)
    A, B, C, D = (96, 312), (440, 112), (462, 318), (104, 130)
    X = (Polygon([A, B, C]).intersection(Polygon([A, B, D]))).centroid
    # ponto do cruzamento de A-B com C-D
    x1, y1, x2, y2, x3, y3, x4, y4 = *A, *B, *C, *D
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    px = ((x1 * y2 - y1 * x2) * (x3 - x4) - (x1 - x2) * (x3 * y4 - y3 * x4)) / den
    py = ((x1 * y2 - y1 * x2) * (y3 - y4) - (y1 - y2) * (x3 * y4 - y3 * x4)) / den
    g.cor(poli([A, (px, py), D]), SOL).cor(poli([B, (px, py), C]), URUCUM)
    g.hachura(poli([A, (px, py), D]), 60, 13, 3, 24).hachura(poli([B, (px, py), C]), -60, 13, 3, 24)
    for a, b in ((A, B), (B, C), (C, D), (D, A)):  # arame entre mourões
        for o in (-11, 7):
            g.traco(f"M{a[0]} {a[1] + o} L{b[0]} {b[1] + o}", 4.4)
        n = max(2, int(math.dist(a, b) / 60))
        for k in range(1, n):
            x, y = a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n
            g.massa(f"M{x - 5} {y - 24} h10 v44 h-10Z", .5)
    for x, y in (A, B, C, D):
        M = f"M{x - 11} {y - 38} L{x} {y - 48} L{x + 11} {y - 38} V{y + 34} H{x - 11}Z"
        g.apagar(M).cor(M, "#d2943a").traco(M, 6).hachura(f"M{x - 7} {y - 34} H{x + 7} V{y + 30} H{x - 7}Z", 88, 6, 2.2, 18)
    # o nó do problema
    e = elipse(px, py, 34)
    g.traco(e, 7)
    for k in range(8):
        a = k * math.pi / 4 + .39
        g.traco(f"M{px + 46 * math.cos(a):.1f} {py + 46 * math.sin(a):.1f} L{px + 64 * math.cos(a):.1f} {py + 64 * math.sin(a):.1f}", 6, .4)
    return g


def m03_4():
    """Dentro, fora e na beira: três cabras e uma cerca."""
    g = Gravura(1304)
    g.cor("M14 372 C10 250 40 200 120 190 C220 176 380 176 460 196 C540 216 552 290 546 372 C440 408 120 408 14 372Z", FOLHA)
    E = elipse(286, 262, 190, 92)
    g.cor(E, SOL).hachura(elipse(286, 270, 150, 60), 4, 18, 3, 26)
    for k in range(26):
        a = k / 26 * 2 * math.pi
        x, y = 286 + 190 * math.cos(a), 262 + 92 * math.sin(a)
        g.massa(f"M{x - 5} {y - 30} L{x} {y - 37} L{x + 5} {y - 30} V{y + 8} H{x - 5}Z", .4)
    for o in (-22, -7):
        g.traco(elipse(286, 262 + o, 190, 92), 4.6)

    def cabra(x, y, s, tom):
        C = (f"M{x - 34 * s} {y - 34 * s} C{x - 20 * s} {y - 44 * s} {x + 10 * s} {y - 42 * s} {x + 22 * s} {y - 42 * s} L{x + 32 * s} {y - 66 * s} L{x + 42 * s} {y - 72 * s} L{x + 62 * s} {y - 56 * s} L{x + 58 * s} {y - 48 * s} L{x + 44 * s} {y - 48 * s} L{x + 36 * s} {y - 24 * s} L{x + 30 * s} {y - 14 * s}"
             f" L{x + 30 * s} {y} H{x + 22 * s} L{x + 20 * s} {y - 16 * s} L{x + 12 * s} {y - 15 * s} L{x + 13 * s} {y} H{x + 5 * s} L{x + 3 * s} {y - 15 * s} L{x - 16 * s} {y - 15 * s} L{x - 16 * s} {y} H{x - 24 * s} L{x - 26 * s} {y - 14 * s} L{x - 30 * s} {y} H{x - 38 * s} L{x - 36 * s} {y - 20 * s} L{x - 44 * s} {y - 42 * s}Z")
        g.apagar(C).cor(C, tom).traco(C, 5)
        g.traco(f"M{x + 42 * s} {y - 72 * s} Q{x + 34 * s} {y - 92 * s} {x + 20 * s} {y - 92 * s}", 5.4).massa(f"M{x + 34 * s} {y - 66 * s} L{x + 20 * s} {y - 60 * s} L{x + 32 * s} {y - 56 * s}Z", .3).massa(elipse(x + 47 * s, y - 61 * s, 2.6 * s), .1).massa(f"M{x + 48 * s} {y - 48 * s} L{x + 46 * s} {y - 34 * s} L{x + 42 * s} {y - 47 * s}Z", .2)
    cabra(272, 282, 1.15, CLARO)
    cabra(70, 226, .95, URUCUM)
    # a do limite pisa com as patas dos dois lados
    cabra(452, 312, 1.0, "#c08a4a")
    from cenas import sol
    sol(g, 456, 78, 34)
    return g


# ---------- Mundo 4 ----------


def gomos(g, cx, cy, larg, alt, n=6):
    """O mundo de verdade aberto em gomos (projeção sinusoidal interrompida)."""
    from shapely.geometry import box
    passo, kx, ky = 360 / n, larg / 360, alt / 180
    terras = [Polygon(a).buffer(0) for a in MUNDO]
    for i in range(n):
        lo = -180 + passo * i
        meio = lo + passo / 2

        def p(lon, lat):
            return cx + meio * kx + (lon - meio) * math.cos(math.radians(lat)) * kx, cy - lat * ky
        beira = [p(lo, k) for k in range(-90, 91, 5)] + [p(lo + passo, k) for k in range(90, -91, -5)]
        g.cor(poli(beira), MAR if i % 2 else "#6fa6be")
        for t in terras:
            q = t.intersection(box(lo, -90, lo + passo, 90))
            for r in getattr(q, "geoms", [q]):
                if r.geom_type == "Polygon" and r.area > 60:
                    d = poli([p(*c) for c in r.segmentize(6).exterior.coords[:-1]])
                    g.cor(d, "#ecd9a6", .3).traco(d, 3.2)
        g.traco(poli(beira), 6)


# ---------- Mundo 4 ----------
def m04_1():
    """A casca do globo aberta em gomos, com a laranja descascada ao lado."""
    g = Gravura(1401)
    B = "M18 300 C120 270 440 270 544 300 L532 396 C420 412 140 412 28 396Z"
    g.cor(B, "#a86f3f").entalhar(B, 0, 13, 3, 60).hachura(B, 0, 21, 3, 70).traco("M18 300 C120 270 440 270 544 300", 6)
    F = "M22 34 L540 26 L546 262 L30 272Z"
    folha(g, F, CLARO, "#8b5a34")
    gomos(g, 284, 148, 488, 206)
    # laranja com a casca em espiral
    L = elipse(148, 336, 50, 48)
    g.apagar(L).cor(L, "#e8903a").traco(L, 7).hachura(elipse(160, 346, 34, 30), 20, 10, 2.8, 9).traco("M142 290 q8 -8 16 0", 5)
    E = "M196 352 C214 392 262 398 290 372 C312 350 344 344 362 366 C376 386 408 392 432 376"
    g.traco(E, 27).goiva(E, 17, .02)
    g.cores.append(("#e8903a", Gravura(4).pincel(__import__("gravar").subcaminhos(E)[0][0], 20)))
    return g


def m04_2():
    """A carteira de identidade das coordenadas."""
    g = Gravura(1402)
    C = "M54 74 L496 52 L512 334 L72 358Z"
    folha(g, C, "#dfe9d8", "#4f7f94")
    g.cor("M55 76 L496 54 L499 106 L58 128Z", MATA).traco("M58 128 L499 106", 6)
    g.traco("M92 100 L330 88", 12).traco("M400 86 L462 83", 7)
    # retrato: um pedaço de mapa com pino
    R = "M92 156 L224 149 L232 292 L100 300Z"
    g.cor(R, MAR).cor("M94 236 C130 214 150 250 180 232 C204 216 220 226 229 218 L232 292 L100 300Z", AREIA).traco("M94 236 C130 214 150 250 180 232 C204 216 220 226 229 218", 5).traco(R, 6.4)
    pino(g, 164, 246, .82)
    # campos preenchidos
    for k, (a, b) in enumerate(((330, 470), (392, 440), (300, 472))):
        y = 168 + k * 42
        g.traco(f"M262 {y} L{a} {y - 4}", 9).traco(f"M262 {y + 17} L{b} {y + 7}", 3)
    # impressão digital que é curva de nível
    for r in (6, 14, 22, 30, 38):
        g.traco(f"M{430 - r} {298 + r * .3} C{430 - r} {298 - r * 1.25} {430 + r} {296 - r * 1.25} {430 + r} {296 + r * .3}", 3.6)
    g.traco("M414 312 C418 320 442 320 446 310M404 316 C414 332 446 332 456 314", 3.6)
    # carimbo
    K = elipse(284, 326, 52, 36)
    g.sobre(K, "#e58a72").traco(K, 6).traco(elipse(284, 326, 40, 26), 3).traco("M256 332 L278 344 L316 308", 9)
    return g


def m04_3():
    """O mesmo pino em duas folhas: uma de graus, outra de metros."""
    g = Gravura(1403)
    A = "M34 92 L232 66 L252 312 L54 340Z"
    B = "M328 60 L522 84 L502 336 L308 312Z"
    folha(g, A, "#f5dcae", "#5f97b0")
    folha(g, B, "#cfe0d2", "#5f97b0")
    # grade curva (graus) e grade reta (metros)
    for k in range(1, 5):
        t = k / 5
        g.traco(f"M{34 + 198 * t:.0f} {92 - 26 * t:.0f} Q{34 + 198 * t + 30 * (t - .5):.0f} {200 - 20 * t:.0f} {54 + 198 * t:.0f} {340 - 28 * t:.0f}", 3)
        g.traco(f"M{34 + 20 * t:.0f} {92 + 248 * t:.0f} Q140 {92 + 236 * t + 24:.0f} {232 + 20 * t:.0f} {66 + 246 * t:.0f}", 3)
        g.traco(f"M{328 + 194 * t:.0f} {60 + 24 * t:.0f} L{308 + 194 * t:.0f} {312 + 24 * t:.0f}M{328 - 20 * t:.0f} {60 + 252 * t:.0f} L{522 - 20 * t:.0f} {84 + 252 * t:.0f}", 3)
    pino(g, 142, 230, 1.0)
    pino(g, 418, 226, 1.0)
    S = "M196 372 C240 412 326 412 368 370"
    g.traco(S, 11).massa("M384 350 L382 392 L348 376Z", .6)
    g.traco("M236 40 C262 22 298 22 322 34", 4, .4)
    ave(g, 280, 118, .8)
    return g


def m04_4():
    """A mesma reserva pesada duas vezes: no papel esticado e no chão."""
    g = Gravura(1404)
    g.cor("M60 376 C150 340 410 340 500 376 C420 402 140 402 60 376Z", AREIA)
    g.massa("M270 112 H290 V352 H270Z").massa("M206 352 C236 338 324 338 354 352 L364 370 H196Z", 1).entalhar("M212 356 H350 V366 H212Z", 0, 6, 2.6, 26)
    g.massa(elipse(280, 100, 17), .6).cor(elipse(280, 100, 9), SOL)
    g.traco("M112 158 C190 122 240 116 280 112 C330 108 380 88 452 70", 13)
    for x, y, s in ((112, 158, 1), (452, 70, 1)):
        g.traco(f"M{x} {y} L{x - 62} {y + 116}M{x} {y} L{x + 62} {y + 116}", 4)
        P = f"M{x - 78} {y + 116} C{x - 60} {y + 154} {x + 60} {y + 154} {x + 78} {y + 116}Z"
        g.cor(P, SOL).traco(P, 7).entalhar(P, 0, 9, 3, 20)
    # reserva pequena (chão) e reserva inflada (mapa)
    forma = [(-46, 0), (-40, -30), (-12, -46), (10, -34), (38, -40), (48, -12), (40, 0)]
    for x, y, k, tom in ((452, 184, .78, MATA), (112, 272, 1.36, URUCUM)):
        d = poli([(x + a * k, y + b * k) for a, b in forma])
        g.apagar(d).cor(d, tom).traco(d, 6).hachura(d, 50, 11, 3, 18)
    return g


# ---------- Mundo 5 ----------
def m05_1():
    """Uma tabela em que a última coluna é o desenho da forma."""
    g = Gravura(1501)
    F = "M44 60 L500 42 L516 366 L62 386Z"
    folha(g, F, CLARO, "#5f97b0")
    g.cor("M45 61 L500 43 L504 104 L48 122Z", SOL).cor("M380 108 L504 104 L516 366 L396 372Z", "#cfe3ea")
    for k in range(5):
        y = 122 + k * 66
        g.traco(f"M{48 + k * 3.4:.0f} {y} L{504 + k * 3:.0f} {y - 18}", 5 if k else 7)
    for x in (178, 284, 380):
        g.traco(f"M{x} {56 - (x - 44) * .04:.0f} L{x + 16} {380 - (x - 60) * .044:.0f}", 5)
    g.traco("M74 90 L150 87M206 85 L258 83M312 81 L356 79M410 78 L476 75", 10)
    r = g.r
    for k in range(4):
        y = 152 + k * 66
        g.traco(f"M{76 + k * 3} {y + 6} L{150 + r.randint(-20, 12) + k * 3} {y + 3}", 7).traco(f"M{204 + k * 3} {y} L{262 + k * 3 - r.randint(0, 20)} {y - 2}", 7)
        g.traco(f"M{310 + k * 3} {y - 4} L{352 + k * 3 - r.randint(0, 14)} {y - 6}", 7)
    pino(g, 444, 156, .5)
    g.traco("M408 208 L432 184 L452 202 L484 172", 7)
    P = "M412 274 L418 246 L452 236 L486 250 L478 276 L444 286Z"
    g.cor(P, MATA).traco(P, 5).hachura(P, 50, 9, 2.6, 14)
    pino(g, 456, 352, .5, SOL)
    g.massa("M250 24 h26 v44 h-26Z", .6).goiva("M263 30 V62", 3, .3)
    return g


def m05_2():
    """A peneira: só passa o que responde sim."""
    g = Gravura(1502)
    r = g.r
    g.cor("M40 384 C120 352 440 352 520 384 C440 404 120 404 40 384Z", AREIA)
    # peneira de palha
    A = elipse(280, 196, 196, 62)
    g.cor(A, "#e9cf8d").traco(A, 15)
    from shapely.geometry import Point
    from shapely import affinity
    dentro = affinity.scale(Point(280, 196).buffer(1, 32), 186, 54)
    from shapely.geometry import LineString
    for k in range(-9, 10):
        for ln in (LineString([(280 + k * 38 - 110, 110), (280 + k * 38 + 110, 282)]), LineString([(280 + k * 38 + 110, 110), (280 + k * 38 - 110, 282)])):
            q = ln.intersection(dentro)
            if q.length > 20:
                a, b = q.coords
                g.traco(f"M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}", 3)
    g.traco("M86 210 C96 262 200 286 280 286 C360 286 464 262 474 210", 11)
    g.cor("M88 214 C98 262 200 284 280 284 C360 284 462 262 472 214 C440 250 350 260 280 260 C210 260 120 250 88 214Z", "#c98f45")
    # em cima: grãos de dois tipos; embaixo só o urucum
    for x, y in ((150, 176), (204, 158), (262, 186), (330, 160), (388, 182), (240, 214), (322, 212)):
        q = ret(x - 13, y - 13, 26, 26)
        g.apagar(q).cor(q, "#5f97b0").traco(q, 5)
    for x, y in ((178, 206), (296, 166), (362, 208), (426, 194), (120, 40), (246, 24), (372, 48), (206, 324), (286, 344), (356, 318), (250, 376), (318, 380), (180, 376), (384, 372)):
        g.apagar(elipse(x, y, 13)).cor(elipse(x, y, 13), URUCUM).traco(elipse(x, y, 13), 5)
    for x, y in ((180, 60), (316, 52), (440, 70)):
        q = ret(x - 13, y - 13, 26, 26)
        g.cor(q, "#5f97b0").traco(q, 5)
    for x in (150, 280, 410):
        g.traco(f"M{x} 84 V118", 4, .5)
    return g


def m05_3():
    """Prateleira de potes: um está cheio, um tem zero, um ninguém abriu."""
    g = Gravura(1503)
    T = "M26 322 L532 310 L536 344 L30 358Z"
    g.cor(T, "#a86f3f").traco(T, 7).entalhar(T, -1, 10, 3, 60)
    g.massa("M84 354 h20 v44 h-20Z M456 344 h20 v44 h-20Z", .8)

    def pote(x, nivel, tom, tampa=True):
        P = f"M{x - 58} {160} C{x - 70} 200 {x - 66} 300 {x - 54} 320 L{x + 54} 317 C{x + 66} 296 {x + 70} 200 {x + 58} 160Z"
        g.cor(P, "#dcebee")
        if nivel:
            y = 316 - nivel
            g.cor(f"M{x - 65} {y} L{x + 65} {y - 2} C{x + 66} 290 {x + 58} 312 {x + 52} 315 L{x - 52} 318 C{x - 60} 310 {x - 66} 290 {x - 65} {y}Z", tom).traco(f"M{x - 63} {y} L{x + 63} {y - 2}", 4)
            for _ in range(26):
                g.massa(elipse(x + g.r.uniform(-48, 48), g.r.uniform(y + 14, 306), 3.4), .3)
        g.traco(P, 7)
        t = f"M{x - 54} 134 H{x + 54} V160 H{x - 54}Z"
        g.cor(t, URUCUM).traco(t, 6).entalhar(t, 90, 11, 3, 16)
    pote(112, 116, SOL)
    pote(278, 0, SOL)
    g.traco("M224 306 C250 300 306 300 332 304", 3)
    # o terceiro: embrulhado, com ponto de interrogação
    x = 444
    E = f"M{x - 62} 150 L{x - 20} 128 L{x} 90 L{x + 20} 128 L{x + 62} 150 C{x + 72} 210 {x + 68} 290 {x + 56} 314 L{x - 56} 317 C{x - 68} 290 {x - 72} 210 {x - 62} 150Z"
    g.cor(E, "#c08a4a").traco(E, 7).traco(f"M{x - 60} 152 C{x - 30} 166 {x + 30} 166 {x + 60} 152", 6).hachura(f"M{x + 26} 176 L{x + 60} 170 L{x + 60} 300 L{x + 30} 306Z", 86, 10, 3, 24)
    g.traco(f"M{x - 28} 208 C{x - 28} 178 {x + 18} 178 {x + 16} 208 C{x + 14} 228 {x - 6} 228 {x - 6} 252", 13).massa(elipse(x - 6, 278, 8.6), .4)
    # etiquetas dos dois primeiros: traços e um zero
    for px, tipo in ((112, "n"), (278, "0")):
        e = ret(px - 30, 226, 60, 42)
        g.apagar(e).cor(e, CLARO).traco(e, 5)
        if tipo == "n":
            g.traco(f"M{px - 16} 256 V238M{px} 256 V238M{px + 16} 256 V238", 6)
        else:
            g.massa(elipse(px, 247, 10, 14), .3).vazar(elipse(px, 247, 3.6, 8), .2)
    return g


def m05_4():
    """Três chapas de tinta separadas no ar, e o mapa pronto embaixo."""
    g = Gravura(1504)

    def plano(cx, cy, tom, w=196, h=56):
        d = f"M{cx - w} {cy} L{cx} {cy - h} L{cx + w} {cy} L{cx} {cy + h}Z"
        g.apagar(d).cor(d, tom).traco(d, 6)

    def iso(cx, cy, u, v):  # u, v de -1 a 1
        return cx + (u - v) * 98, cy + (u + v) * 28
    plano(270, 334, CLARO)
    plano(270, 236, "#dcebee")
    plano(270, 150, "#f6e6bd")
    for cy in (334, 150):  # áreas
        pass
    area = [(-.9, -.4), (-.3, -.7), (.5, -.5), (.9, .1), (.5, .8), (-.4, .7)]
    lin = [(-.9, .3), (-.3, .1), (.2, .3), (.9, -.2)]
    pts = [(-.3, -.3), (.35, 0), (0, .55)]
    for cy, quem in ((236, "a"), (150, "l"), (334, "alp")):
        if "a" in quem:
            d = poli([iso(270, cy, *p) for p in area])
            g.cor(d, FOLHA).traco(d, 5)
        if "l" in quem:
            q = [iso(270, cy, *p) for p in lin]
            g.traco("M" + "L".join(f"{x:.0f} {y:.0f}" for x, y in q), 9)
    plano(270, 64, "#f3cdbf")
    for cy, s in ((64, .5), (334, .5)):
        for p in pts:
            x, y = iso(270, cy, *p)
            pino(g, x, y, s)
    for x in (62, 478):
        g.traco(f"M{x} 74 V318", 3.4).traco(f"M{x} 90 v14M{x} 180 v14M{x} 270 v14", 9)
    g.massa("M52 312 h20 l-10 20Z M468 312 h20 l-10 20Z", .4)
    return g


def todas():
    import figuras_b
    return {k.replace("_", "-"): f for k, f in [*globals().items(), *vars(figuras_b).items()] if k[0] == "m" and k[1:3].isdigit() and callable(f)}


if __name__ == "__main__":
    import sys
    for k, f in todas().items():
        if len(sys.argv) < 2 or any(k.startswith(a) for a in sys.argv[1:]):
            g = f()
            open(f"/tmp/t/f-{k}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 420">{g.cor_svg()}{g.matriz_svg()}</svg>')
