"""As figuras das lições dos mundos 6 a 10 (as ferramentas de desenho estão em figuras.py)."""
import math

from shapely.geometry import LineString, Polygon

from cenas import SERRA_MUN, brasil, coqueiro, ondas, sol
from figuras import CLARO, casa, folha, pino, poli, seta
from gravar import AREIA, FOLHA, MAR, MATA, SOL, URUCUM, Gravura, elipse, ret
from mapa import tracejado

MADEIRA = "#a86f3f"


# ---------- Mundo 6 ----------
def m06_1():
    """Dentro, cruza, encosta: três pares de formas."""
    g = Gravura(1601)
    g.cor("M22 326 C130 300 430 300 540 326 L530 396 C430 408 130 408 32 396Z", MADEIRA).hachura("M22 326 C130 300 430 300 540 326 L530 396 C430 408 130 408 32 396Z", 0, 15, 3, 60)
    for x, y, tom in ((104, 196, SOL), (280, 168, MATA), (456, 196, URUCUM)):
        g.traco(f"M{x} {y + 70} V340", 8).massa(f"M{x - 30} 340 h60 v14 h-60Z", .6)
        P = poli([(x - 78, y - 74), (x + 76, y - 78), (x + 80, y + 72), (x - 74, y + 76)])
        g.apagar(P).cor(P, CLARO).traco(P, 7)
    # dentro
    a = elipse(104, 196, 54, 48)
    g.cor(a, SOL).traco(a, 6).massa(elipse(112, 200, 15), .6)
    # cruza
    b, c = elipse(258, 158, 38, 42), poli([(272, 142), (346, 128), (344, 206), (286, 214)])
    g.cor(b, MATA).sobre(c, "#e9c46a").traco(b, 6).traco(c, 6)
    # encosta
    d, e = poli([(394, 146), (454, 140), (458, 240), (398, 248)]), poli([(454, 140), (518, 146), (516, 244), (458, 240)])
    g.cor(d, URUCUM).cor(e, "#f0b27a").traco(d, 6).traco(e, 6).traco("M454 140 L458 240", 12)
    sol(g, 72, 62, 26)
    from cenas import ave
    ave(g, 470, 62, .8)
    return g


def m06_2():
    """O posto e a mancha em volta, com casas dentro e fora."""
    g = Gravura(1602)
    T = "M20 300 C40 180 150 96 290 92 C440 92 530 190 542 300 C470 396 100 396 20 300Z"
    g.cor(T, AREIA).traco(T, 6)
    c = elipse(268, 252, 172, 104)
    g.sobre(c, "#f2b75c").hachura(c, 26, 17, 2.8, 20)
    for k in range(34):
        a0, a1 = k / 34 * 2 * math.pi, (k + .55) / 34 * 2 * math.pi
        g.traco(f"M{268 + 172 * math.cos(a0):.1f} {252 + 104 * math.sin(a0):.1f} L{268 + 172 * math.cos(a1):.1f} {252 + 104 * math.sin(a1):.1f}", 6)
    casa(g, 170, 262, .8, MATA)
    casa(g, 356, 226, .8, MATA)
    casa(g, 236, 342, .8, MATA)
    casa(g, 486, 270, .8)
    casa(g, 74, 312, .8)
    casa(g, 372, 142, .7)
    # posto com a cruz
    P = "M228 282 V214 L272 180 L316 214 V282Z"
    g.apagar(P).cor(P, CLARO).traco(P, 6).massa("M214 218 L272 172 L330 218 L322 228 L272 190 L222 228Z", .8)
    Cz = "M264 214 h16 v14 h14 v16 h-14 v14 h-16 v-14 h-14 v-16 h14Z"
    g.cor(Cz, URUCUM).traco(Cz, 4)
    seta(g, 330, 268, 432, 268, 8)
    return g


def m06_3():
    """Duas camadas de papel costuradas com linha vermelha."""
    g = Gravura(1603)
    A = "M36 70 L306 50 L322 296 L52 318Z"
    B = "M236 130 L508 116 L524 358 L250 376Z"
    folha(g, A, "#cfe3ea", "#4f7f94")
    pts = [(110, 126), (176, 206), (96, 252)]
    for x, y in pts:
        g.massa(elipse(x, y, 11), .5).cor(elipse(x, y, 11), URUCUM)
    folha(g, B, "#f5dcae", "#4f7f94")
    g.cor("M238 160 C300 190 330 230 334 372 L250 376Z", FOLHA).cor("M334 372 C330 230 300 190 238 160 L236 130 L508 116 L514 210 C440 230 400 280 408 366Z", SOL)
    g.traco("M237 160 C300 190 330 230 334 370M513 210 C440 230 400 280 408 364", 6)
    for x, y in ((284, 262), (374, 200), (464, 296)):
        g.massa(elipse(x, y, 11), .5)
        g.cor(elipse(x, y, 11), URUCUM)
    # pontos da costura
    for k in range(10):
        x, y = 240 + k * 1.2, 150 + k * 23
        d = f"M{x - 24} {y - 7} L{x + 24} {y + 8}"
        g.traco(d, 12).goiva(d, 6.4, .02)
        g.cores.append((URUCUM, Gravura(k).pincel([(x - 24, y - 7), (x + 24, y + 8)], 8)))
    # agulha
    g.traco("M262 366 C300 400 356 408 402 388", 4)
    g.massa("M398 394 L520 340 L526 350 L404 404Z", .4).goiva("M406 396 L432 384", 4, .2)
    return g


def m06_4():
    """Dois círculos sobrepostos e a mesma casa contada pelos dois."""
    g = Gravura(1604)
    a, b = elipse(196, 206, 158, 150), elipse(364, 206, 158, 150)
    g.cor(a, "#8fc3d6").sobre(b, "#f0b85c")
    from shapely.geometry import Point
    from shapely import affinity
    A, B = affinity.scale(Point(196, 206).buffer(1, 40), 158, 150), affinity.scale(Point(364, 206).buffer(1, 40), 158, 150)
    g.hachura(poli(list(A.intersection(B).exterior.coords)[:-1]), 70, 15, 3, 24)
    g.traco(a, 7).traco(b, 7)
    casa(g, 112, 236, .9, MATA)
    casa(g, 448, 236, .9, MATA)
    casa(g, 280, 244, 1.25)
    # dois dedos de contagem: risquinhos de tábua
    P = "M186 338 L376 332 L380 392 L190 398Z"
    g.apagar(P).cor(P, CLARO).traco(P, 6)
    g.traco("M226 350 V382M250 350 V382M314 348 V380M338 348 V380", 7).traco("M300 384 L352 344", 7)
    return g


# ---------- Mundo 7 ----------
def m07_1():
    """Cidade grande e vila: a mesma quantidade de pintas pesa diferente."""
    g = Gravura(1701)
    g.cor("M8 392 C6 260 10 190 30 168 C90 140 250 146 356 152 L368 212 C430 206 500 212 540 232 C556 280 552 360 546 392 C420 408 120 408 8 392Z", AREIA)
    # cidade: muitas casas, poucas marcadas
    for j, (y, n, x0) in enumerate(((214, 5, 70), (262, 6, 52), (312, 6, 60), (360, 6, 48))):
        for i in range(n):
            casa(g, x0 + i * 50, y, .8, URUCUM if (i * 3 + j * 5) % 11 == 0 else "#d9d2c3")
    # vila: quatro casas, duas marcadas
    casa(g, 430, 286, .95, URUCUM)
    casa(g, 500, 300, .95, "#d9d2c3")
    casa(g, 446, 356, .95, URUCUM)
    casa(g, 514, 364, .95, URUCUM)
    g.traco("M364 150 V382", 4, .2)
    # etiquetas em forma de balança: maior e menor
    P = "M62 62 L312 52 L316 116 L66 126Z"
    g.cor(P, CLARO).traco(P, 6).cor("M66 66 L104 64 L108 122 L70 124Z", URUCUM).traco("M104 64 L108 122", 5)
    Q = "M398 66 L534 60 L538 124 L402 130Z"
    g.cor(Q, CLARO).traco(Q, 6).cor("M402 70 L498 66 L502 124 L406 128Z", URUCUM).traco("M498 64 L502 124", 5)
    return g


def m07_2():
    """Quatro potes de tinta, do claro ao escuro, e a faca que corta a régua."""
    g = Gravura(1702)
    T = "M20 284 L540 276 L544 312 L24 322Z"
    g.cor(T, MADEIRA).traco(T, 7).entalhar(T, -1, 10, 3, 60)
    for k, tom in enumerate(("#f6dcb4", "#eba56c", "#d2603a", "#8f2a1b")):
        x = 86 + k * 130
        P = f"M{x - 50} 168 C{x - 58} 210 {x - 54} 262 {x - 44} 280 L{x + 44} 279 C{x + 54} 262 {x + 58} 210 {x + 50} 168Z"
        g.cor(P, tom).traco(P, 7)
        e = elipse(x, 168, 50, 15)
        g.cor(e, tom).traco(e, 6)
        for q in range(k):
            g.traco(f"M{x - 34 + q * 6} {226 + q * 13} L{x + 30} {204 + q * 13}M{x - 34} {262 - q * 9} L{x + 34 - q * 6} {240 - q * 9}", 3.6)
        # pincel dentro
        if k in (1, 3):
            g.traco(f"M{x + 6} 160 L{x + 40} 44", 11).goiva(f"M{x + 10} 146 L{x + 38} 54", 4, .1)
            g.cores.append((SOL, Gravura(k).pincel([(x + 6, 160), (x + 40, 44)], 8)))
    R = "M34 350 L520 342 L522 388 L36 396Z"
    g.cor(R, SOL).traco(R, 6)
    for k in range(25):
        g.traco(f"M{48 + k * 19.4:.0f} {350 - k * .3:.0f} v{12 if k % 3 else 20}", 3)
    for x in (142, 214, 344):
        g.traco(f"M{x} 336 V400", 8)
        g.massa(f"M{x - 11} 330 h22 l-11 18Z", .4)
    return g


def m07_3():
    """Leque de tiras: uma tinta que escurece, com o risco junto."""
    g = Gravura(1703)
    tons = ["#f6e3c4", "#f3c68e", "#e79a5c", "#d2603a", "#a83a22", "#6d2015"]
    cx, cy = 280, 330
    for k, tom in enumerate(tons):
        a0, a1 = math.radians(-168 + k * 26), math.radians(-168 + (k + 1) * 26)
        p = [(cx + r * math.cos(a), cy + r * .98 * math.sin(a)) for r, a in ((62, a0), (262, a0), (268, (a0 + a1) / 2), (262, a1), (62, a1))]
        d = poli(p)
        g.cor(d, tom).traco(d, 7)
        if k:
            g.hachura(d, math.degrees((a0 + a1) / 2) + 90, 26 - k * 3, 2.4 + k * .35, 26)
        m = (a0 + a1) / 2
        e = elipse(cx + 86 * math.cos(m), cy + 84 * math.sin(m), 6)
        g.vazar(e).traco(e, 3)
    e = elipse(cx, cy, 34)
    g.apagar(e).cor(e, SOL).traco(e, 8).massa(elipse(cx, cy, 11), .4)
    return g


def m07_4():
    """Um mapa temático com a legenda pendurada."""
    g = Gravura(1704)
    F = "M36 44 L386 30 L400 366 L50 382Z"
    folha(g, F, "#e9f0ee", "#4f7f94")
    tons = ["#f6dcb4", "#eba56c", "#d2603a", "#8f2a1b"]
    todos = [p for _, a, _ in SERRA_MUN for p in a]
    x0, x1, y0, y1 = min(p[0] for p in todos), max(p[0] for p in todos), min(p[1] for p in todos), max(p[1] for p in todos)
    for _, a, k in SERRA_MUN:
        d = poli([(66 + (x - x0) / (x1 - x0) * 304, 352 - (y - y0) / (y1 - y0) * 282) for x, y in a])
        g.cor(d, CLARO if k is None else tons[k])
        if k is not None and k > 1:
            g.hachura(d, 40, 16 - k * 2, 2.8, 18)
        g.traco(d, 5)
    g.traco("M404 74 C440 60 470 62 482 84", 4)
    L = "M412 100 L540 94 L546 340 L418 348Z"
    folha(g, L, CLARO, "#4f7f94")
    g.traco("M430 124 L522 120M430 142 L494 139", 7)
    for k, tom in enumerate([*tons, CLARO]):
        q = ret(434, 164 + k * 34, 30, 24)
        g.cor(q, tom).traco(q, 5).traco(f"M476 {177 + k * 34} L{520 - k % 2 * 14} {175 + k * 34}", 5)
        if 1 < k < 4:
            g.hachura(q, 40, 12 - k * 2, 2.6, 10)
    return g


# ---------- Mundo 8 ----------
def _corda(g, d, tom, w=17):
    g.traco(d, w).goiva(d, w * .56, .02)
    from gravar import subcaminhos
    for ps, _ in subcaminhos(d):
        g.cores.append((tom, Gravura(3).pincel(ps, w * .72)))


def _porto(g, x, y, tom=SOL, s=1.0):
    e = elipse(x, y, 20 * s)
    g.apagar(e).cor(e, tom).traco(e, 7)
    return g.massa(elipse(x, y, 6 * s), .3)


def m08_1():
    """Os rios viram linhas esticadas entre portos."""
    g = Gravura(1801)
    g.cor("M14 60 C90 20 200 26 290 30 C400 22 500 26 546 70 C556 180 552 300 540 372 C420 408 130 410 18 378 C6 280 4 150 14 60Z", FOLHA)
    ns = {"a": (70, 248), "b": (178, 108), "c": (206, 330), "d": (322, 190), "e": (386, 354), "f": (494, 236), "h": (446, 78)}
    for a, b in ("ab", "ac", "bd", "cd", "ce", "df", "ef", "dh", "fh", "bc"):
        (x0, y0), (x1, y1) = ns[a], ns[b]
        L = math.dist(ns[a], ns[b])
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        nx, ny = -(y1 - y0) / L * 16, (x1 - x0) / L * 16
        d = f"M{x0} {y0} C{(x0 + mx) / 2 + nx:.0f} {(y0 + my) / 2 + ny:.0f} {(x1 + mx) / 2 - nx:.0f} {(y1 + my) / 2 - ny:.0f} {x1} {y1}"
        _corda(g, d, "#5f97b0", 19)
    for k, (x, y) in ns.items():
        _porto(g, x, y, URUCUM if k == "c" else SOL, 1.35)
    for x, y in ((92, 70), (512, 330), (306, 260)):
        coqueiro(g, x, y + 40, 70, 12, .55)
    return g


def m08_2():
    """Uma corda vermelha pelo caminho mais curto entre dois portos."""
    g = Gravura(1802)
    g.cor("M14 60 C90 20 200 26 290 30 C400 22 500 26 546 70 C556 180 552 300 540 372 C420 408 130 410 18 378 C6 280 4 150 14 60Z", FOLHA)
    for d in ("M66 330 C70 220 100 120 210 84 C320 50 430 60 494 116", "M66 330 C180 396 380 398 474 330 C520 290 516 190 494 116"):
        _corda(g, d, "#5f97b0", 19)
    d = "M66 330 C140 310 190 250 262 236 C340 222 400 180 494 116"
    _corda(g, d, URUCUM, 24)
    for x, y in ((210, 84), (262, 236), (300, 380), (474, 330)):
        _porto(g, x, y, SOL)
    _porto(g, 66, 330, MATA, 1.5)
    pino(g, 494, 120, 1.0)
    # canoa no caminho
    x, y = 372, 186
    C = f"M{x - 60} {y - 4} C{x - 30} {y + 22} {x + 24} {y - 2} {x + 52} {y - 40} C{x + 40} {y - 34} {x + 24} {y - 28} {x + 6} {y - 18} C{x - 14} {y - 8} {x - 34} {y - 2} {x - 60} {y - 4}Z"
    g.apagar(C).cor(C, SOL).traco(C, 6)
    g.massa(f"M{x - 12} {y - 14} L{x - 16} {y - 44} C{x - 10} {y - 56} {x + 4} {y - 56} {x + 6} {y - 44} L{x + 6} {y - 20}Z", .6).massa(elipse(x - 5, y - 64, 10), .4).traco(f"M{x - 4} {y - 40} L{x + 30} {y - 34} L{x + 16} {y + 18}", 5)
    return g


def m08_3():
    """A corredeira curta e a volta calma, com uma ampulheta no meio."""
    g = Gravura(1803)
    g.cor("M14 60 C90 20 200 26 290 30 C400 22 500 26 546 70 C556 180 552 300 540 372 C420 408 130 410 18 378 C6 280 4 150 14 60Z", FOLHA)
    # rio curto, com pedras
    R1 = "M20 92 C150 60 400 60 540 92 L540 166 C400 134 150 134 20 166Z"
    g.cor(R1, MAR).traco("M20 92 C150 60 400 60 540 92M20 166 C150 134 400 134 540 166", 7)
    for x, y, s in ((150, 108, 1), (206, 128, .8), (262, 98, 1.1), (318, 126, .8), (372, 104, 1), (430, 128, .8)):
        P = f"M{x - 22 * s} {y + 12 * s} L{x - 14 * s} {y - 12 * s} L{x + 4 * s} {y - 18 * s} L{x + 20 * s} {y - 4 * s} L{x + 24 * s} {y + 13 * s}Z"
        g.apagar(P).massa(P).entalhar(P, 60, 8, 3, 12)
        g.goiva(f"M{x - 30 * s} {y + 18 * s} q{30 * s} {12 * s} {60 * s} 0", 3).traco(f"M{x - 34 * s} {y + 17 * s} q{34 * s} {14 * s} {68 * s} 0", 3.4, .5)
    # volta calma
    R2 = "M20 206 C40 300 120 330 280 330 C440 330 520 300 540 206 L540 292 C510 384 420 402 280 402 C140 402 50 384 20 292Z"
    g.cor(R2, "#a9d0dd").traco("M20 206 C40 300 120 330 280 330 C440 330 520 300 540 206M20 292 C50 384 140 402 280 402 C420 402 510 384 540 292", 7)
    ondas(g, 376, 232, 330, 58)
    ondas(g, 372, 370, 440, 58)
    C = "M104 336 C122 366 180 372 206 350 C184 354 130 350 104 336Z"
    g.apagar(C).cor(C, URUCUM).traco(C, 6)
    V2 = "M152 344 V286 L188 346Z"
    g.apagar(V2).cor(V2, CLARO).traco(V2, 6)
    # ampulheta
    for y in (184, 306):
        g.massa(f"M236 {y} h88 v12 h-88Z", .6)
    V = "M248 196 H312 C312 232 288 240 286 251 C288 262 312 270 312 306 H248 C248 270 272 262 274 251 C272 240 248 232 248 196Z"
    g.apagar(V).cor(V, CLARO).cor("M256 216 H304 C300 234 284 240 280 250 C276 240 260 234 256 216Z", SOL).cor("M252 304 C258 280 302 280 308 304Z", SOL).traco(V, 6).traco("M280 250 V282", 3)
    return g


def m08_4():
    """O trecho seco: tronco caído, placa e o barco parado."""
    g = Gravura(1804)
    M1 = "M18 60 H542 V396 H18Z"
    g.cor("M18 96 C160 60 400 60 542 96 L542 380 C400 408 160 408 18 380Z", FOLHA)
    A = "M18 190 C100 170 160 176 214 196 L208 306 C150 288 90 292 18 312Z"
    B = "M542 190 C470 168 400 172 352 194 L346 306 C410 286 470 290 542 312Z"
    S = "M214 196 C260 206 310 206 352 194 L346 306 C300 318 250 316 208 306Z"
    g.apagar(A).apagar(B).apagar(S).cor(A, MAR).cor(B, MAR).cor(S, "#d8a765").traco(A, 6).traco(B, 6)
    # chão rachado
    g.traco("M236 204 L248 232 L232 254 L250 284 L240 308M248 232 L284 226 L300 204M284 226 L292 256 L250 284M292 256 L330 250 L346 226M292 256 L306 286 L300 312M330 250 L344 276", 4.4)
    # placa com X
    g.massa("M272 118 h14 v96 h-14Z", .6)
    P = "M214 34 L342 28 L346 118 L218 126Z"
    g.apagar(P).cor(P, SOL).traco(P, 7).traco("M250 50 L312 106M312 48 L250 108", 14)
    # barco encalhado
    C = "M60 236 C80 270 150 272 184 230 L176 226 C140 238 100 242 60 236Z"
    g.cor(C, URUCUM).traco(C, 6)
    K = "M96 236 V208 H150 V232 C130 238 112 238 96 236Z"
    g.cor(K, CLARO).traco(K, 5).massa("M86 208 L94 196 H154 L162 208Z", .5)
    ondas(g, 286, 40, 190, 58)
    ondas(g, 226, 386, 520, 58)
    ondas(g, 262, 400, 530, 58)
    # desvio
    for t in tracejado(g, [(120, 326), (190, 356), (290, 366), (390, 348), (446, 316)], 10):
        g.forma(t)
    g.massa("M444 330 L464 300 L432 306Z", .5)
    for x, y in ((56, 160), (476, 158), (510, 374)):
        coqueiro(g, x, y, 74, 14, .55)
    return g


# ---------- Mundo 9 ----------
def _grade(g, x0, y0, n, m, z, tom, traco=3.4):
    for i in range(m):
        for j in range(n):
            q = ret(x0 + j * z, y0 + i * z, z, z)
            g.cor(q, tom(i, j), .5)
    for i in range(m + 1):
        g.traco(f"M{x0} {y0 + i * z} H{x0 + n * z}", traco)
    for j in range(n + 1):
        g.traco(f"M{x0 + j * z} {y0} V{y0 + m * z}", traco)
    return g.traco(ret(x0, y0, n * z, m * z), 7)


def m09_1():
    """Metade desenho, metade quadradinhos."""
    g = Gravura(1901)
    A = "M36 40 H282 V380 H36Z"
    g.cor(A, MATA)
    rio = "M36 250 C110 214 150 300 282 236 L282 304 C170 350 120 280 36 318Z"
    g.cor(rio, MAR).traco("M36 250 C110 214 150 300 282 236M36 318 C120 280 170 350 282 304", 6)
    for x, y in ((74, 110), (130, 90), (186, 116), (240, 92), (100, 172), (160, 176), (222, 178), (80, 366), (214, 368), (150, 370)):
        T = elipse(x, y, 25, 22)
        g.apagar(T).cor(T, FOLHA if x % 4 else "#4f8a70").traco(T, 5).hachura(elipse(x + 5, y + 5, 15, 12), 40, 7, 2.4, 9)
        g.massa(ret(x - 3, y + 20, 6, 12), .3)
    ondas(g, 290, 60, 130, 50, .8)
    ondas(g, 290, 200, 260, 50, .8)
    g.traco(A, 7)
    lin = LineString([(282, 270), (340, 250), (420, 290), (530, 262)])
    from shapely.geometry import box

    def tom(i, j):
        c = box(282 + j * 34, 40 + i * 34, 316 + j * 34, 74 + i * 34)
        d = lin.distance(c.centroid)
        return "#6aa3ba" if d < 34 else ("#5b957f", "#7bb092", "#a8c47a", "#4f8a70")[(i * 7 + j * 5 + i * j) % 4]
    _grade(g, 282, 40, 7, 10, 34, tom)
    g.traco("M282 24 V396", 10)
    return g


def m09_2():
    """A mesma casa em pixels pequenos e em pixels grandes."""
    g = Gravura(1902)
    from shapely.geometry import box
    telhado, corpo, porta = Polygon([(0, 100), (90, 20), (180, 100)]), box(22, 100, 158, 184), box(76, 128, 108, 184)

    def cores(z):
        def f(i, j):
            c = box(j * z - 6, i * z, j * z + z - 6, i * z + z)
            p = [(telhado, (200, 68, 44)), (corpo.difference(porta), (246, 232, 200)), (porta, (90, 60, 40))]
            tot, rgb = 0, [0, 0, 0]
            for q, cc in p:
                a = c.intersection(q).area / c.area
                tot += a
                rgb = [u + a * v for u, v in zip(rgb, cc)]
            rgb = [u + (1 - tot) * v for u, v in zip(rgb, (150, 188, 130))]
            return "#%02x%02x%02x" % tuple(min(255, round(v)) for v in rgb)
        return f
    _grade(g, 34, 84, 16, 16, 12, cores(12), 1.7)
    _grade(g, 334, 84, 4, 4, 48, cores(48), 4)
    seta(g, 246, 180, 316, 180, 11)
    # lupa sobre o lado grosso
    for x, w in ((34, 12), (334, 48)):  # régua do pixel
        g.traco(f"M{x} 304 v20M{x + w} 304 v20M{x} 314 h{w}", 6)
    g.cor("M24 358 H536 V380 H24Z", SOL).traco("M24 358 H536 V380 H24Z", 6)
    for k in range(43):
        g.traco(f"M{30 + k * 12} 359 v{14 if k % 4 == 0 else 8}", 2.8)
    return g


def m09_3():
    """A folha devolve pouca luz vermelha e muita infravermelha."""
    g = Gravura(1903)
    sol(g, 92, 84, 40)
    F = "M200 356 C120 290 130 180 236 130 C330 90 430 110 500 60 C506 180 480 300 380 346 C310 374 250 372 200 356Z"
    g.cor(F, MATA).hachura("M236 340 C300 356 420 320 470 200 C478 170 482 130 486 96 C500 220 450 330 340 356Z", 40, 12, 3.2, 22).traco(F, 8)
    g.traco("M158 396 C200 340 300 230 460 104", 8)
    for a, b in (((236, 300), (212, 216)), ((286, 246), (274, 158)), ((344, 196), (346, 124)), ((262, 274), (352, 312)), ((318, 220), (420, 254)), ((378, 168), (462, 184))):
        g.traco(f"M{a[0]} {a[1]} Q{(a[0] + b[0]) / 2 + 6} {(a[1] + b[1]) / 2 + 6} {b[0]} {b[1]}", 4.6)
    # luz que chega, luz que volta
    seta(g, 146, 116, 214, 160, 8)
    d = "M330 116 C340 96 330 76 342 40"
    _corda(g, "M250 122 C244 100 252 80 246 60", URUCUM, 11)
    for x, o in ((330, 0), (376, -4), (422, -14)):
        _corda(g, f"M{x} {108 + o} C{x + 12} {84 + o} {x - 8} {62 + o} {x + 4} {30 + o * .4}", "#8d3f7a", 18)
        y = 22 + o * .4
        g.massa(f"M{x + 6} {y - 16} L{x - 14} {y + 12} L{x + 24} {y + 12}Z", .5)
    g.massa("M247 40 L236 62 L258 62Z", .4)
    return g


def m09_4():
    """A faca corta a pilha de quadradinhos: claro de um lado, mata do outro."""
    g = Gravura(1904)
    T = "M18 316 L542 308 L546 350 L22 360Z"
    g.cor(T, MADEIRA).traco(T, 7).entalhar(T, -1, 10, 3, 60)
    alt = [1, 2, 4, 3, 1, 1, 3, 5, 6, 4]
    tons = ["#5f97b0", "#7fb3c9", "#c9b25c", "#dcc672", "#e8d48a", "#b9cf86", "#8fbf7a", "#6ea38a", "#55917a", "#3f7a64"]
    for j, n in enumerate(alt):
        x = 40 + j * 48 + (8 if j > 5 else 0)
        for i in range(n):
            q = ret(x, 312 - j * .8 - (i + 1) * 36, 40, 36)
            g.cor(q, tons[j]).traco(q, 5)
            if j > 5:
                a, b = x + 20, 312 - j * .8 - i * 36 - 8
                g.massa(f"M{a - 11} {b} L{a} {b - 21} L{a + 11} {b}Z", .3)
    # faca
    L = "M304 40 L336 58 C336 150 330 230 322 336 L314 336 C308 230 304 140 304 40Z"
    g.apagar(L).cor(L, "#dfe6e6").traco(L, 6).goiva("M314 80 C316 160 318 230 318 300", 2, .3)
    C = "M302 44 L300 -4 C312 -12 332 -8 338 0 L338 60Z"
    C = "M300 46 V12 C308 2 332 2 340 12 V60Z"
    g.cor(C, URUCUM).traco(C, 6).massa(elipse(320, 24, 4), .2).massa(elipse(320, 42, 4), .2)
    seta(g, 286, 384, 190, 386, 8)
    seta(g, 354, 384, 450, 382, 8)
    return g


# ---------- Mundo 10 ----------
def m10_1():
    """O mapa do Brasil com a interrogação virando pino."""
    g = Gravura(2001)
    F = "M40 58 L506 38 L524 366 L58 388Z"
    folha(g, F, "#dcebee", "#4f7f94")
    for k in range(1, 5):
        g.traco(f"M{44 + k * 3.6:.0f} {58 + k * 66} L{506 + k * 3.6:.0f} {38 + k * 66}", 2, .1).traco(f"M{40 + k * 93} {55 - k * 4} L{58 + k * 93} {386 - k * 4}", 2, .1)
    B = brasil(262, 214, 292)
    g.cor(B, FOLHA).traco(B, 7)
    for x, y in ((352, 158), (326, 232), (244, 252), (180, 176)):
        g.massa(elipse(x, y, 6), .3)
    # lupa
    L = elipse(372, 176, 82)
    g.apagar(L).cor(L, CLARO)
    g.traco("M436 240 L500 318", 24).goiva("M446 254 L494 312", 8, .1)
    g.cores.append((SOL, Gravura(2).pincel([(436, 240), (500, 318)], 18)))
    Q = "M338 158 C338 112 410 112 408 158 C406 184 374 184 374 212"
    g.traco(Q, 20).goiva(Q, 11, .02)
    from gravar import subcaminhos
    g.cores.append((URUCUM, Gravura(2).pincel(subcaminhos(Q)[0][0], 15)))
    g.massa(elipse(374, 236, 9), .4).traco(L, 13)
    return g


def m10_2():
    """Arquivo de gavetas com os municípios dentro."""
    g = Gravura(2002)
    A = "M70 40 L450 28 L466 380 L86 394Z"
    folha(g, A, MADEIRA, "#4f7f94")
    g.entalhar("M80 50 L444 38 L458 372 L94 384Z", 88, 17, 2.4, 50)
    for k in range(3):
        for j in range(2):
            x, y = 90 + j * 182 + k * 5, 58 + k * 108 - j * 6
            G = f"M{x} {y} L{x + 164} {y - 5} L{x + 168} {y + 84} L{x + 4} {y + 90}Z"
            g.apagar(G).cor(G, "#d2943a" if (k + j) % 2 else SOL).traco(G, 6)
            e = f"M{x + 46} {y + 16} L{x + 118} {y + 13} L{x + 119} {y + 38} L{x + 47} {y + 41}Z"
            g.cor(e, CLARO).traco(e, 4).traco(f"M{x + 58} {y + 29} L{x + 106} {y + 26}", 5)
            g.traco(f"M{x + 58} {y + 62} L{x + 110} {y + 60}", 10)
    # gaveta aberta com fichas e pinos
    G = "M242 196 L520 184 L534 318 L254 332Z"
    for k in range(4):
        f = f"M{268 + k * 58} {120 + k % 2 * 14} h50 l4 {90} h-54Z"
        g.apagar(f).cor(f, (CLARO, "#cfe3ea", "#f5dcae", CLARO)[k]).traco(f, 5)
        if k % 2 == 0:
            pino(g, 294 + k * 58, 176, .5)
        else:
            g.traco(f"M{278 + k * 58} 156 h30M{278 + k * 58} 170 h22", 5)
    g.apagar(G).cor(G, URUCUM).traco(G, 8)
    e = "M322 212 L444 206 L446 248 L324 254Z"
    g.cor(e, CLARO).traco(e, 5).traco("M340 232 L428 227", 7)
    g.traco("M344 288 L428 284", 13)
    return g


def m10_3():
    """Prumo, esquadro e a lista de conferência."""
    g = Gravura(2003)
    F = "M44 50 L330 38 L344 372 L58 388Z"
    folha(g, F, CLARO, "#4f7f94")
    g.massa("M150 26 h76 v32 h-76Z").entalhar("M156 32 h64 v20 h-64Z", 0, 6, 2.6, 14)
    for k in range(4):
        y = 116 + k * 66
        q = f"M{78 + k * 3} {y - 18} h36 v36 h-36Z"
        g.cor(q, "#cfe0d2" if k < 3 else "#f3cdbf").traco(q, 6)
        g.traco(f"M{136 + k * 3} {y - 6} L{300 - (k * 37) % 60} {y - 12}M{136 + k * 3} {y + 12} L{250 - (k * 23) % 40} {y + 8}", 6)
        if k < 3:
            g.traco(f"M{84 + k * 3} {y - 2} L{96 + k * 3} {y + 11} L{124 + k * 3} {y - 26}", 9)
    g.traco("M92 304 l18 20M110 304 l-18 20", 7)
    # prumo
    g.massa("M392 30 h132 v14 h-132Z").traco("M458 40 V232", 4)
    P = "M432 236 H484 L478 288 L458 340 L438 288Z"
    g.cor(P, SOL).traco(P, 7).traco("M434 252 H482", 5).hachura("M460 256 H480 L475 286 L460 324Z", 88, 7, 2.8, 16)
    g.massa("M446 224 h24 v14 h-24Z", .5)
    g.traco("M392 366 C420 356 500 356 530 366", 6, .4).traco("M458 346 V360", 4)
    return g


def m10_4():
    """O bilhete na garrafa, com o mapa enrolado dentro, chega à praia."""
    g = Gravura(2004)
    g.cor("M16 330 C130 290 420 282 546 324 L540 400 C420 412 130 412 22 400Z", AREIA).traco("M16 330 C130 290 420 282 546 324", 6)
    g.hachura("M40 372 C160 344 400 340 526 368 L520 392 C400 402 160 402 44 392Z", 3, 13, 3, 28)
    for k, y in enumerate((46, 92, 138, 184, 230, 276)):
        ondas(g, y, 20, 545, 74, 1, (k % 2) * 34)
    import math as m_
    a = m_.radians(-16)

    def t(x, y):
        return 270 + x * m_.cos(a) - y * m_.sin(a), 236 + x * m_.sin(a) + y * m_.cos(a)

    def d(ps):
        return "".join(c if isinstance(c, str) else "%.1f %.1f " % t(*c) for c in ps)
    G = d(["M", (-190, -62), "C", (-206, -40), (-206, 40), (-190, 62), "L", (62, 62), "C", (110, 60), (112, 24), (150, 22), "L", (214, 22), "L", (214, -22), "L", (150, -22), "C", (112, -24), (110, -60), (62, -62), "Z"])
    g.apagar(G).cor(G, "#bfe0d6")
    R = d(["M", (-160, -38), "L", (44, -40), "L", (46, 40), "L", (-160, 38), "Z"])
    g.cor(R, CLARO).traco(R, 5)
    # mapa enrolado
    g.cor(d(["M", (-150, 6), "C", (-110, -26), (-80, 24), (-40, -4), "C", (-10, -24), (20, 0), (38, -10), "L", (40, 34), "L", (-152, 32), "Z"]), FOLHA)
    g.traco(d(["M", (-150, 6), "C", (-110, -26), (-80, 24), (-40, -4), "C", (-10, -24), (20, 0), (38, -10)]), 4.4)
    x, y = t(-44, 4)
    pino(g, x, y, .46)
    for dy in (-26, -17):
        g.traco(d(["M", (-140, dy), "L", (-84, dy)]), 3.6)
    g.traco(G, 9).goiva(d(["M", (-180, -48), "C", (-100, -52), (0, -52), (60, -48)]), 3.4, .8)
    g.traco(d(["M", (-172, 50), "C", (-90, 53), (0, 53), (56, 50)]), 3.4, .6)
    C = d(["M", (204, -18), "L", (246, -20), "L", (246, 20), "L", (204, 18), "Z"])
    g.apagar(C).cor(C, MADEIRA).traco(C, 6)
    E = "M420 352 l10 -20 l10 20 l22 2 l-17 14 l6 21 l-21 -12 l-21 12 l6 -21 l-17 -14Z"
    g.apagar(E).cor(E, URUCUM).traco(E, 5)
    return g
