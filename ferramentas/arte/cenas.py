"""Os dez lugares do atlas, em xilogravura de cordel: um por mundo. Cada cena é uma chapa preta e uma chapa de cor,
separadas, porque no mapa o lugar que ainda não foi visitado aparece só entalhado e ganha tinta quando a pessoa chega."""
import json
import math
import random
from pathlib import Path

from gravar import AREIA, FOLHA, MAR, MATA, PAPEL, SOL, TINTA, URUCUM, Gravura, elipse, ret

W, H = 560, 420


def _serra_mun():
    """(nome, anel, classe da taxa) dos municípios inventados do mundo 07, os mesmos das lições."""
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from mundos.lugares import SERRA
    tx = lambda p, k: None if k is None else sum(k / p * 1000 > c for c in (2.45, 3.02, 4.76))
    return [(n, a, tx(p, k)) for _, n, p, k, a in SERRA]


SERRA_MUN = _serra_mun()


def sol(g, x, y, r, n=16, longo=.7):
    for i in range(n):
        a = i / n * 2 * math.pi + .1
        r1, r2 = r + r * .16, r + r * (longo if i % 2 else longo * .62)
        g.massa(f"M{x + r1 * math.cos(a - .05):.1f} {y + r1 * math.sin(a - .05):.1f} L{x + r2 * math.cos(a - .1):.1f} {y + r2 * math.sin(a - .1):.1f} L{x + r2 * math.cos(a + .1):.1f} {y + r2 * math.sin(a + .1):.1f} L{x + r1 * math.cos(a + .05):.1f} {y + r1 * math.sin(a + .05):.1f}Z", .6)
    g.cor(elipse(x, y, r), SOL).traco(elipse(x, y, r), 6)


def coqueiro(g, x, y, alt, tomba=26, s=1.0):
    """Coqueiro: tronco com anéis entalhados e folhas pretas rasgadas pela goiva."""
    tx, ty = x + tomba, y - alt
    g.massa(f"M{x - 8 * s} {y} C{x - 2 * s} {y - alt * .5} {tx - 12 * s} {y - alt * .8} {tx - 4 * s} {ty} L{tx + 5 * s} {ty} C{tx} {y - alt * .7} {x + 10 * s} {y - alt * .4} {x + 9 * s} {y}Z", .8)
    for k in range(1, int(alt / 11)):
        t = k * 11 / alt
        cx = x + tomba * t ** 1.6
        g.goiva(f"M{cx - 5 * s:.1f} {y - alt * t:.1f} q{5 * s} {4 * s} {10 * s} 0", 2.2)
    for ang, comp in [(-172, 74), (-142, 78), (-112, 62), (-70, 62), (-38, 78), (-8, 76), (14, 58), (168, 56)]:
        a = math.radians(ang)
        ex, ey = tx + comp * s * math.cos(a), ty + comp * s * math.sin(a) * .7 + 26 * s
        mx, my = (tx + ex) / 2 + 2 * math.cos(a), min(ty, (ty + ey) / 2) - 22 * s
        g.cor(f"M{tx} {ty} Q{mx} {my - 9 * s} {ex} {ey} Q{mx} {my + 13 * s} {tx} {ty}Z", MATA)
        g.massa(f"M{tx} {ty} Q{mx} {my - 9 * s} {ex} {ey} Q{mx} {my + 13 * s} {tx} {ty}Z", .7)
        for k in range(2, 9):
            t = k / 9.5
            px = (1 - t) ** 2 * tx + 2 * t * (1 - t) * mx + t * t * ex
            py = (1 - t) ** 2 * ty + 2 * t * (1 - t) * (my + 3 * s) + t * t * ey
            d = 1 if ex > tx else -1
            g.goiva(f"M{px:.1f} {py:.1f} l{d * 5 * s:.1f} {13 * s:.1f}", 2.5 * s, .4)
    for dx, dy in [(-7, 6), (4, 8), (-1, 1)]:
        g.massa(elipse(tx + dx * s, ty + dy * s, 6 * s), .4).cor(elipse(tx + dx * s, ty + dy * s, 6 * s), URUCUM)
    return g


def ave(g, x, y, s=1.0):
    """Tesourão (fragata) planando: asas em M e cauda em tesoura."""
    g.massa(f"M{x - 40 * s} {y + 3 * s} C{x - 28 * s} {y - 14 * s} {x - 16 * s} {y - 12 * s} {x} {y} C{x + 14 * s} {y - 14 * s} {x + 28 * s} {y - 16 * s} {x + 42 * s} {y - 2 * s} C{x + 28 * s} {y - 7 * s} {x + 16 * s} {y - 2 * s} {x + 6 * s} {y + 6 * s} L{x + 16 * s} {y + 22 * s} L{x + 4 * s} {y + 12 * s} L{x + 6 * s} {y + 24 * s} L{x - 3 * s} {y + 9 * s} L{x - 13 * s} {y + 5 * s} L{x - 5 * s} {y + 3 * s} C{x - 16 * s} {y - 4 * s} {x - 28 * s} {y - 4 * s} {x - 40 * s} {y + 3 * s}Z", .4)


def farol():
    g = Gravura(101)
    # facho: raios em lança, entalhados, que afinam até sumir
    for lado in (-1, 1):
        for ang, comp in ((-15, 176), (-2, 214), (11, 184)):
            a = math.radians(ang)
            ux, uy = lado * math.cos(a), math.sin(a)
            p = lambda t, o: f"{300 + ux * t - uy * o:.0f} {80 + uy * t + ux * o:.0f}"
            d = f"M{p(42, -5)} L{p(comp * .62, -15)} L{p(comp, 0)} L{p(comp * .62, 15)} L{p(42, 5)}Z"
            g.cor(d, SOL).traco(d, 4.6)
            g.hachura(d, math.degrees(math.atan2(uy, ux)), 8, 2.4, 22, falha=.25)
    # torre
    T = "M266 118 L334 118 L352 332 L248 332Z"
    g.cor(T, "#fbf5e8")
    for y0, y1 in [(152, 194), (236, 280)]:
        e = lambda y: (266 - (y - 118) * .084, 334 + (y - 118) * .084)
        F = f"M{e(y0)[0]:.0f} {y0} L{e(y0)[1]:.0f} {y0 + 5} L{e(y1)[1]:.0f} {y1 + 5} L{e(y1)[0]:.0f} {y1}Z"
        g.cor(F, URUCUM).traco(F, 4)
    g.traco(T, 7).hachura("M308 122 L332 122 L350 330 L322 330Z", 4, 9, 3, 16)
    for y in (134, 214, 300):
        g.massa(ret(290, y - 9, 15, 20), .6).goiva(f"M297 {y - 6} v14", 2.4, 0)
    g.massa("M256 112 L344 112 L338 124 L262 124Z").traco("M260 96 V112M276 96 V112M324 96 V112M340 96 V112M258 96 H342", 4)
    L = "M274 62 H326 V96 H274Z"
    g.cor(L, SOL).traco(L, 5).traco("M291 62 V96M309 62 V96", 4)
    g.massa("M266 62 C270 38 290 28 300 26 C310 28 330 38 334 62Z").massa("M297 10 h6 v20 h-6Z", .4)
    g.entalhar("M272 60 C276 42 290 34 300 32 C310 34 324 42 328 60Z", 90, 8, 2.8, 18)
    # casa do faroleiro
    C = "M146 270 H236 V336 H146Z"
    g.cor(C, "#fbf5e8").traco(C, 5.5).cor("M134 272 L160 236 H226 L246 272Z", URUCUM).massa("M134 272 L160 236 H226 L246 272Z")
    g.entalhar("M140 270 L162 239 H224 L240 270Z", 90, 9, 3.4, 13)
    g.massa(ret(180, 294, 20, 42)).goiva("M190 300 V330", 3, .3).traco(ret(154, 290, 16, 16), 4).traco(ret(210, 290, 16, 16), 4)
    # rochedo, com a saia de areia que o prende à praia
    g.cor("M26 398 C60 362 110 350 150 344 L400 344 C450 350 500 372 530 398 C470 416 90 418 26 398Z", AREIA)
    g.traco("M30 398 C52 380 66 372 84 366M526 398 C506 382 492 374 474 366", 4.4, .5).traco("M96 404 C200 414 360 414 460 404M150 414 C240 420 330 420 410 414", 3.2, .7)
    R = "M60 388 C70 356 104 352 124 338 C160 326 210 334 246 330 C300 324 360 324 392 338 C424 346 452 352 480 388 C470 400 80 402 60 388Z"
    g.massa(R, 2.4)
    g.entalhar("M80 380 C96 356 130 348 200 342 L380 342 C420 350 446 360 462 382Z", -8, 12, 4.4, 30, 5)
    coqueiro(g, 418, 344, 116, 30, .9)
    ave(g, 106, 150, .9)
    ave(g, 176, 196, .55)
    return g


def ondas(g, y, x0, x1, passo=58, s=1.0, desl=0):
    x = x0 + desl
    while x < x1 - 30 * s:
        g.traco(f"M{x} {y} q{16 * s} {-15 * s} {33 * s} 0 q{-8 * s} {-3 * s} {-12 * s} {3 * s}", 4.4 * s, .35)
        x += passo


def jangada():
    g = Gravura(102)
    sol(g, 420, 132, 52)
    # ilha ao fundo
    I = "M56 330 C74 302 120 296 152 304 C182 308 206 318 220 332Z"
    g.cor(I, AREIA).massa("M50 332 C100 322 170 324 226 334 L222 342 C160 334 100 334 56 342Z", 1)
    g.traco("M60 328 C78 302 120 296 152 304 C182 308 204 318 218 330", 5)
    coqueiro(g, 128, 304, 100, -18, .82)
    # vela latina
    V = "M316 338 C300 240 292 130 300 48 C352 120 430 220 470 296 C420 300 360 304 318 306Z"
    g.apagar("M290 338 C284 240 280 130 296 38 C356 116 440 220 482 300 L482 344Z")
    g.cor(V, "#fbf5e8").cor("M301 168 C340 176 380 178 402 188 L436 236 C390 220 340 212 305 210Z", URUCUM)
    g.traco("M300 48 C352 120 430 220 470 296 C420 300 360 304 316 306", 6)
    g.massa("M294 40 C286 130 294 240 308 342 L322 342 C306 240 298 130 306 44Z", .8)
    g.traco("M302 168 C340 176 380 178 402 188M305 210 C340 212 390 220 436 236", 4)
    g.hachura("M308 262 C360 262 420 268 452 286 C400 296 350 300 316 300Z", 74, 10, 3.2, 22)
    g.hachura("M304 66 C330 104 356 138 380 166 L304 156Z", 84, 11, 2.8, 26)
    # casco de toras
    C = "M238 340 C250 336 460 334 490 330 C484 352 468 366 440 368 L276 370 C254 366 242 354 238 340Z"
    g.massa(C, 1.6).goiva("M252 348 C320 344 420 344 476 340", 4, .5).goiva("M262 358 C320 354 420 354 462 352", 4, .5)
    # jangadeiro sentado, de chapéu de palha
    g.massa("M392 334 C388 312 392 298 402 294 C414 292 422 304 420 318 L436 326 L434 336Z", .8).massa(elipse(405, 284, 9), .4)
    g.massa("M386 280 C396 270 414 270 426 280 C414 284 398 284 386 280Z", .5).traco("M414 306 L452 300 L470 344", 4.4)
    ondas(g, 384, 60, 520)
    ondas(g, 402, 90, 500, desl=14)
    ave(g, 206, 128, .8)
    return g


def mangue():
    g = Gravura(103)
    # dunas com vento entalhado
    D1 = "M20 356 C90 250 150 226 214 262 C250 284 270 320 330 356Z"
    D2 = "M250 356 C330 286 400 262 450 288 C490 306 520 330 540 356Z"
    for D in (D2, D1):
        g.apagar(D).cor(D, AREIA).traco(D.replace("Z", ""), 6)
    for k in range(6):
        g.traco(f"M{58 + k * 18} {338 - k * 10} C{100 + k * 14} {300 - k * 9} {140 + k * 10} {278 - k * 2} {178 + k * 13} {292 + k * 8}", 3.4, .8)
    for k in range(4):
        g.traco(f"M{352 + k * 22} {338 - k * 9} C{390 + k * 14} {312 - k * 5} {430 + k * 8} {304 + k * 2} {462 + k * 10} {318 + k * 6}", 3.4, .8)
    # trilha de estacas e corda subindo a duna
    pts = [(92, 350), (124, 318), (160, 290), (200, 274)]
    for x, y in pts:
        g.massa(ret(x - 4, y - 30, 8, 32), .6)
    g.traco("M92 326 Q108 318 124 294 Q142 284 160 266 Q182 262 200 250", 3.6)
    # mangue-vermelho: raízes-escora em arco, copa de folhas
    cx = 386
    for dx, alt in [(-92, 84), (-64, 104), (-36, 84), (34, 88), (62, 104), (92, 84)]:
        g.traco(f"M{cx} {322 - alt} C{cx + dx * .5} {318 - alt} {cx + dx * .95} {330 - alt * .5} {cx + dx} 366", 8)
    for dx in (-48, -18, 16, 46):
        g.traco(f"M{cx + dx * .3} 268 C{cx + dx * .8} 286 {cx + dx} 316 {cx + dx} 366", 6.4)
    g.massa(f"M{cx - 13} 290 C{cx - 8} 240 {cx - 14} 200 {cx - 34} 158 L{cx - 18} 152 C{cx} 184 {cx + 6} 184 {cx + 24} 146 L{cx + 38} 154 C{cx + 16} 200 {cx + 12} 240 {cx + 13} 290Z")
    g.goiva(f"M{cx - 2} 210 C{cx} 240 {cx - 4} 262 {cx - 2} 284", 4)
    COPA = "M262 172 C246 140 276 112 304 116 C308 82 350 62 384 76 C414 52 462 66 472 100 C508 104 522 142 500 168 C484 190 448 186 430 180 C410 196 372 196 352 182 C326 196 280 196 262 172Z"
    g.cor(COPA, MATA).massa(COPA, 3)
    g.entalhar("M276 170 C262 144 286 124 312 126 C318 94 352 76 384 90 C414 68 452 80 462 110 C494 114 506 142 490 162 C470 176 440 168 424 164 C400 180 376 178 356 166 C330 180 292 182 276 170Z", 28, 14, 7, 17, 5, .04)
    g.massa("M250 366 C320 354 460 354 536 368 C520 384 270 386 250 366Z", 1.6).entalhar("M268 366 H520 V378 H268Z", 0, 8, 3, 40)
    # garça-branca pescando
    g.massa("M300 366 L302 336 L306 336 L304 366Z M314 366 L313 338 L317 338 L318 366Z", .3)
    G = "M286 338 C290 318 310 310 326 318 C330 324 324 338 306 342Z"
    N = "M290 326 C276 312 296 300 286 288 C282 282 290 278 295 283 C304 294 288 306 302 318Z"
    g.apagar(G).apagar(N).cor(G, "#fbf5e8").cor(N, "#fbf5e8").traco(G, 4).traco(N, 3.4).massa("M286 282 L262 290 L288 288Z", .3)
    ave(g, 120, 128, .9)
    return g


def serra():
    g = Gravura(104)
    M3 = "M20 358 C80 240 130 190 176 184 C214 190 250 256 300 300 L340 358Z"
    M2 = "M210 358 C262 250 300 214 338 210 C376 206 404 250 440 288 C478 310 516 332 540 358Z"
    for M, tom in ((M3, FOLHA), (M2, MATA)):
        g.apagar(M).cor(M, tom).traco(M.replace("Z", ""), 7)
    # encosta em luz e sombra
    g.massa("M176 184 C214 190 250 256 300 300 L322 336 C270 330 214 290 196 250 C186 226 180 204 176 184Z", 2)
    g.entalhar("M184 200 C212 206 244 262 288 300 L300 322 C264 312 220 284 202 246Z", 58, 11, 4.4, 28, 4)
    g.massa("M338 210 C376 206 404 250 440 288 C470 306 500 326 522 346 C460 344 400 320 370 280 C350 256 342 234 338 210Z", 2)
    g.entalhar("M348 224 C376 222 402 262 436 296 L490 332 C440 330 400 306 376 274Z", 48, 11, 4.4, 30, 4)
    g.hachura("M60 346 C96 266 130 214 168 200 C176 250 196 300 232 340Z", -62, 15, 3.4, 26)
    g.hachura("M250 350 C290 262 312 232 332 226 C344 276 370 312 420 346Z", -64, 16, 3.4, 24)
    # balão de papel de seda: os gomos são fusos, como os de um globo desmontado
    bx, by, R = 262, 84, 64
    B = f"M{bx} {by - R} C{bx + R * 1.12} {by - R} {bx + R * 1.1} {by + R * .35} {bx + 16} {by + R * 1.1} L{bx - 16} {by + R * 1.1} C{bx - R * 1.1} {by + R * .35} {bx - R * 1.12} {by - R} {bx} {by - R}Z"
    g.apagar(B)
    fr = [-1.0, -.62, -.22, .22, .62, 1.0]
    for i, (a, b) in enumerate(zip(fr, fr[1:])):
        def lado(f):
            return f"C{bx + R * 1.12 * f:.1f} {by - R} {bx + R * 1.1 * f:.1f} {by + R * .35} {bx + 16 * f:.1f} {by + R * 1.1}"
        volta = f"L{bx + 16 * b:.1f} {by + R * 1.1} C{bx + R * 1.1 * b:.1f} {by + R * .35} {bx + R * 1.12 * b:.1f} {by - R} {bx} {by - R}Z"
        g.cor(f"M{bx} {by - R} {lado(a)} {volta}", [URUCUM, "#fbf5e8", SOL, "#fbf5e8", URUCUM][i])
        if i:
            g.traco(f"M{bx} {by - R} {lado(a)}", 4)
    g.traco(B, 6.4)
    g.hachura(f"M{bx + 40} {by - 50} C{bx + 68} {by - 18} {bx + 58} {by + 26} {bx + 24} {by + 60} L{bx + 18} {by + 52} C{bx + 42} {by + 18} {bx + 48} {by - 18} {bx + 40} {by - 50}Z", 6, 9, 3, 18)
    g.traco(f"M{bx - 52} {by + 10} Q{bx} {by + 30} {bx + 52} {by + 10}", 3.6)
    g.traco(f"M{bx - 13} {by + 74} L{bx - 10} {by + 88}M{bx + 13} {by + 74} L{bx + 10} {by + 88}", 3.4)
    g.massa(f"M{bx - 14} {by + 87} H{bx + 14} L{bx + 11} {by + 106} H{bx - 11}Z").entalhar(f"M{bx - 11} {by + 90} H{bx + 11} L{bx + 9} {by + 103} H{bx - 9}Z", 0, 6, 2.2, 9)
    g.massa("M20 356 C160 346 400 346 540 356 C520 376 60 376 20 356Z", 1.8).entalhar("M46 356 H510 V368 H46Z", 0, 8, 3, 44)
    # casinhas do vale
    for x, y, s in [(110, 344, 1), (150, 348, .8), (430, 346, .9)]:
        A = f"M{x} {y} v{-22 * s} l{16 * s} {-14 * s} l{16 * s} {14 * s} v{22 * s}Z"
        g.apagar(A).cor(A, "#fbf5e8").traco(A, 4).massa(f"M{x - 5} {y - 20 * s} L{x + 16 * s} {y - 41 * s} L{x + 32 * s + 5} {y - 20 * s} L{x + 32 * s} {y - 17 * s} L{x + 16 * s} {y - 33 * s} L{x} {y - 17 * s}Z", .4).massa(ret(x + 12 * s, y - 14 * s, 8 * s, 14 * s), .3)
    ave(g, 466, 130, .9)
    ave(g, 96, 128, .6)
    return g


def folheto(g, x, y, w, h, tom, desenho):
    F = ret(x, y, w, h)
    g.apagar(F).cor(F, tom).traco(F, 4.2).traco(f"M{x + 6} {y + 8} H{x + w - 6}M{x + 10} {y + 14} H{x + w - 10}", 2.6)
    ax, ay, u = x + w / 2, y + h * .62, w / 40
    if desenho == "sol":
        g.massa(elipse(ax, ay, 7 * u), .4)
        for i in range(8):
            a = i * math.pi / 4
            g.traco(f"M{ax + 10 * u * math.cos(a):.1f} {ay + 10 * u * math.sin(a):.1f} L{ax + 14 * u * math.cos(a):.1f} {ay + 14 * u * math.sin(a):.1f}", 2.6)
    elif desenho == "peixe":
        g.massa(f"M{ax - 14 * u} {ay} Q{ax - 2 * u} {ay - 12 * u} {ax + 8 * u} {ay} L{ax + 15 * u} {ay - 8 * u} V{ay + 8 * u} L{ax + 8 * u} {ay} Q{ax - 2 * u} {ay + 12 * u} {ax - 14 * u} {ay}Z", .4)
        g.vazar(elipse(ax - 7 * u, ay - 2 * u, 1.8 * u), .1).goiva(f"M{ax - 1 * u} {ay - 6 * u} q{4 * u} {6 * u} 0 {12 * u}", 2)
    elif desenho == "mapa":
        g.traco(f"M{ax - 13 * u} {ay + 10 * u} q{6 * u} {-16 * u} {13 * u} {-8 * u} q{7 * u} {8 * u} {13 * u} {-12 * u}", 3).massa(elipse(ax + 12 * u, ay - 11 * u, 3.4 * u), .2)
    elif desenho == "barco":
        g.massa(f"M{ax - 14 * u} {ay + 6 * u} H{ax + 14 * u} L{ax + 9 * u} {ay + 13 * u} H{ax - 9 * u}Z M{ax - 1 * u} {ay + 3 * u} V{ay - 14 * u} L{ax + 12 * u} {ay + 3 * u}Z", .4)
    elif desenho == "folha":
        g.massa(f"M{ax} {ay + 14 * u} C{ax - 16 * u} {ay} {ax - 8 * u} {ay - 12 * u} {ax} {ay - 15 * u} C{ax + 8 * u} {ay - 12 * u} {ax + 16 * u} {ay} {ax} {ay + 14 * u}Z", .4).goiva(f"M{ax} {ay + 10 * u} V{ay - 10 * u}", 2.6, .4)


def feira():
    g = Gravura(105)
    # toldo listrado
    n, x0, x1 = 8, 96, 464
    for i in range(n):
        a, b = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n
        ta, tb = 130 + 300 * i / n, 130 + 300 * (i + 1) / n
        F = f"M{ta} 92 L{tb} 92 L{b} 150 Q{b} 172 {(a + b) / 2} 172 Q{a} 172 {a} 150Z"
        g.cor(F, URUCUM if i % 2 == 0 else "#fbf5e8").traco(F, 5)
        if i % 2:
            g.hachura(f"M{ta + 4} 98 L{tb - 4} 98 L{b - 6} 148 L{a + 6} 148Z", 88, 12, 2.6, 20)
    g.massa("M122 84 H438 V96 H122Z")
    g.massa(ret(112, 168, 11, 196)).massa(ret(438, 168, 11, 196))
    # cordão de folhetos: camadas penduradas
    g.traco("M118 196 C200 214 360 214 444 196", 3.6)
    itens = [(132, 205, AREIA, "sol"), (188, 210, MAR, "peixe"), (244, 213, SOL, "mapa"), (300, 213, FOLHA, "folha"), (356, 210, "#fbf5e8", "barco")]
    for x, y, tom, d in itens:
        folheto(g, x, y, 46, 62, tom, d)
        g.massa(ret(x + 20, y - 10, 7, 14), .3)
    # banca
    M = "M88 300 H472 V322 H88Z"
    g.apagar(M).massa(M).entalhar("M96 304 H464 V318 H96Z", 0, 8, 3, 50)
    B = "M100 322 H460 V366 H100Z"
    g.cor(B, AREIA).traco(B, 5.5)
    for x in range(136, 460, 36):
        g.traco(f"M{x} 324 V364", 3.6)
    # pilhas de folhetos em cima da banca
    for x, k, tom in [(116, 4, MAR), (404, 5, URUCUM), (356, 2, SOL)]:
        for j in range(k):
            P = ret(x + (j % 2) * 3, 292 - j * 8, 40, 8)
            g.cor(P, tom).traco(P, 3.4)
    g.massa("M50 364 C160 358 400 358 512 364 C500 380 70 380 50 364Z", 1.4).entalhar("M70 364 H490 V374 H70Z", 0, 7, 2.8, 44)
    # bandeirinhas
    bandeirinhas(g, 24, 60, 536, 52, 14)
    return g


def bandeirinhas(g, x0, y0, x1, y1, n):
    g.traco(f"M{x0} {y0} Q{(x0 + x1) / 2} {max(y0, y1) + 34} {x1} {y1}", 3.2)
    tons = [URUCUM, SOL, MATA, MAR]
    for i in range(n):
        t = (i + .5) / n
        x = (1 - t) ** 2 * x0 + 2 * t * (1 - t) * (x0 + x1) / 2 + t * t * x1
        y = (1 - t) ** 2 * y0 + 2 * t * (1 - t) * (max(y0, y1) + 34) + t * t * y1
        F = f"M{x - 9:.0f} {y:.0f} h18 v24 l-9 -9 l-9 9Z"
        g.cor(F, tons[i % 4]).traco(F, 3)


def posto():
    g = Gravura(106)
    # morro atrás
    Mo = "M20 356 C90 280 170 268 250 300 C330 262 440 262 540 356Z"
    g.cor(Mo, FOLHA).traco(Mo.replace("Z", ""), 6)
    g.hachura("M50 350 C110 296 170 286 230 306 L230 350Z", -50, 15, 3.2, 22)
    g.hachura("M430 350 C420 320 440 300 460 304 C490 320 510 340 520 350Z", 50, 13, 3.2, 20)
    # casa do posto
    P = "M148 224 H412 V360 H148Z"
    g.apagar(P).cor(P, "#fbf5e8").traco(P, 6.4)
    T = "M126 226 L166 164 H394 L434 226Z"
    g.apagar(T).cor(T, URUCUM).massa(T, 1.6)
    for k in range(4):
        y = 172 + k * 14
        g.entalhar(f"M{166 - k * 8} {y - 5} H{394 + k * 8} V{y + 6} H{166 - k * 8}Z", 0, 30, 4.6, 15, 6, 0)
    F = "M230 220 V146 L280 112 L330 146 V220Z"
    g.apagar(F).cor(F, "#fbf5e8").traco(F, 6).massa("M218 152 L280 104 L342 152 L336 160 L280 118 L224 160Z", .8)
    Cz = "M271 146 h18 v16 h16 v18 h-16 v16 h-18 v-16 h-16 v-18 h16Z"
    g.cor(Cz, URUCUM).traco(Cz, 4)
    D = "M256 270 H304 V360 H256Z"
    g.cor(D, MATA).traco(D, 5.4).traco("M280 272 V358", 3.6).massa(elipse(273, 318, 3), .2).massa(elipse(288, 318, 3), .2)
    for x in (172, 344):
        J = ret(x, 256, 44, 46)
        g.cor(J, MAR).traco(J, 5).traco(f"M{x + 22} 258 V300M{x + 2} 279 H{x + 42}", 3.4)
    g.hachura("M154 316 H250 V354 H154Z", 88, 12, 2.6, 18).hachura("M310 316 H406 V354 H310Z", 88, 12, 2.6, 18)
    # caminho
    C = "M256 360 L304 360 C330 372 350 384 380 398 L180 398 C210 384 236 372 256 360Z"
    g.massa("M20 354 C160 348 400 348 540 354 C530 380 30 380 20 354Z", 1.6).entalhar("M44 356 H516 V372 H44Z", 0, 9, 3.2, 44)
    g.apagar(C).cor(C, AREIA).traco("M256 360 C236 372 210 384 180 398M304 360 C330 372 350 384 380 398", 4.6)
    coqueiro(g, 90, 356, 170, -20, 1)
    # bicicleta de quem chegou de longe
    for x in (436, 486):
        g.traco(elipse(x, 342, 17), 4)
    g.traco("M436 342 L454 316 L478 316 L460 342 Z M454 316 L460 342M478 316 L486 342M474 306 L478 316M468 304 h12M450 312 h10", 4)
    ave(g, 480, 110, .8)
    return g


def casario():
    g = Gravura(107)
    casas = [(40, 92, 176, SOL, "reto"), (132, 86, 214, URUCUM, "bico"), (218, 100, 188, MATA, "volta"), (318, 88, 224, MAR, "degrau"), (406, 112, 182, AREIA, "bico")]
    base = 358
    for x, w, h, tom, tipo in casas:
        y = base - h
        topo = {"reto": f"M{x} {y} H{x + w}", "bico": f"M{x} {y} L{x + w / 2} {y - 30} L{x + w} {y}",
                "volta": f"M{x} {y} C{x + w * .1} {y - 2} {x + w * .2} {y - 30} {x + w / 2} {y - 32} C{x + w * .8} {y - 30} {x + w * .9} {y - 2} {x + w} {y}",
                "degrau": f"M{x} {y} V{y - 12} H{x + w * .22} V{y - 28} H{x + w * .78} V{y - 12} H{x + w} V{y}"}[tipo]
        F = topo + f" V{base} H{x}Z"
        g.apagar(F).cor(F, tom).traco(F, 6)
        g.massa(ret(x - 3, y - 2, w + 6, 9), .7)
        for k in range(2):
            jx = x + w * (.27 + .46 * k)
            J = f"M{jx - 11} {y + 74} V{y + 40} Q{jx - 11} {y + 26} {jx} {y + 26} Q{jx + 11} {y + 26} {jx + 11} {y + 40} V{y + 74}Z"
            g.cor(J, "#fbf5e8").traco(J, 4).traco(f"M{jx} {y + 28} V{y + 72}M{jx - 10} {y + 50} H{jx + 10}", 2.8)
        g.traco(f"M{x + 6} {y + 78} H{x + w - 6}M{x + 6} {y + 88} H{x + w - 6}", 3)
        for bx in range(int(x + 10), int(x + w - 6), 8):
            g.traco(f"M{bx} {y + 78} V{y + 88}", 2.2)
        for k in range(2):
            px = x + w * (.27 + .46 * k)
            D = f"M{px - 13} {base} V{base - 50} Q{px - 13} {base - 64} {px} {base - 64} Q{px + 13} {base - 64} {px + 13} {base - 50} V{base}Z"
            g.massa(D, .8).goiva(f"M{px} {base - 56} V{base - 6}", 3, .2).goiva(f"M{px - 7} {base - 46} V{base - 8}M{px + 7} {base - 46} V{base - 8}", 2.6, .5)
    g.massa("M20 356 C160 350 400 350 540 356 C530 380 30 380 20 356Z", 1.4)
    # calçamento de pedra
    g.entalhar("M40 358 H520 V374 H40Z", 0, 8, 4, 18)
    bandeirinhas(g, 30, 96, 530, 84, 15)
    ave(g, 470, 60, .7)
    return g


def rio():
    g = Gravura(108)
    # mata da outra margem
    for k, x in enumerate(range(24, 540, 44)):
        r_ = 30 + (k * 7) % 14
        A = elipse(x + 16, 232 - (k * 13) % 18, r_, r_ * .9)
        g.cor(A, MATA if k % 2 else FOLHA).massa(A, 2)
        g.entalhar(elipse(x + 13, 229 - (k * 13) % 18, r_ * .74, r_ * .64), 20 + k * 17, 11, 4.6, 13, 3, .02)
        g.massa(ret(x + 12, 240, 8, 30), .6)
    g.massa("M14 262 C160 254 400 254 546 262 L546 272 C400 266 160 266 14 272Z", 1)
    # gaiola: barco de dois andares
    C = "M96 326 H470 C462 356 446 372 420 374 L150 376 C120 372 104 352 96 326Z"
    corpo = "M130 220 H420 V326 H130Z"
    g.apagar("M116 206 H436 V326 H116Z").apagar(C)
    g.cor(corpo, "#fbf5e8").cor(C, URUCUM).traco(C, 6)
    g.massa("M112 212 L124 200 H430 L442 212Z").massa("M112 264 H442 V274 H112Z", .8).massa("M90 322 H476 V332 H90Z", .8)
    for x in range(132, 430, 48):
        g.traco(f"M{x} 212 V324", 5)
    # redes de dormir e parapeito
    for k, x in enumerate(range(134, 420, 48)):
        R = f"M{x} 224 Q{x + 24} 258 {x + 47} 224 Q{x + 24} 244 {x} 224Z"
        g.cor(R, [SOL, MATA, URUCUM][k % 3]).massa(R, .5)
        g.traco(f"M{x} 300 H{x + 46}M{x + 12} 300 V322M{x + 24} 300 V322M{x + 36} 300 V322", 2.8)
    g.hachura("M106 340 H458 L440 366 H128Z", 0, 9, 3.2, 40)
    Ch = "M340 200 L344 152 H372 L376 200Z"
    g.apagar(Ch).cor(Ch, SOL).traco(Ch, 5).massa("M338 146 H378 V158 H338Z")
    # fumaça: uma fita só, que nasce na chaminé
    g.traco("M358 144 C350 122 372 116 366 98 C360 80 390 78 398 62 C406 44 436 50 452 34", 9, .75)
    Ca = "M196 200 V166 H262 V200Z"
    g.cor(Ca, "#fbf5e8").traco(Ca, 5).cor(ret(206, 176, 18, 14), MAR).cor(ret(234, 176, 18, 14), MAR).traco(ret(206, 176, 18, 14), 3.4).traco(ret(234, 176, 18, 14), 3.4)
    g.massa("M190 158 H268 V168 H190Z").traco("M170 200 V128", 4.4)
    B = "M172 130 L200 138 L172 148Z"
    g.cor(B, MATA).traco(B, 3.4)
    ondas(g, 392, 30, 530)
    ondas(g, 408, 50, 520, desl=20)
    ave(g, 90, 116, .9)
    return g


def floresta():
    g = Gravura(109)
    r = random.Random(4)
    # copas do fundo
    for k, (x, y, R) in enumerate([(66, 262, 48), (140, 232, 52), (430, 238, 54), (506, 268, 44)]):
        A = f"M{x - R} {y + 8} C{x - R * 1.1} {y - R * .7} {x - R * .3} {y - R} {x} {y - R * .9} C{x + R * .5} {y - R * 1.1} {x + R * 1.1} {y - R * .5} {x + R} {y + 8} C{x + R * .4} {y + 20} {x - R * .4} {y + 20} {x - R} {y + 8}Z"
        g.massa(f"M{x - 6} {y} H{x + 7} L{x + 10} 360 H{x - 9}Z").goiva(f"M{x} {y + 30} V350", 3, .5)
        g.cor(A, FOLHA if k % 2 else MATA).massa(A, 2.6)
        g.entalhar(f"M{x - R * .84} {y + 4} C{x - R * .9} {y - R * .56} {x - R * .3} {y - R * .8} {x} {y - R * .74} C{x + R * .5} {y - R * .9} {x + R * .9} {y - R * .4} {x + R * .84} {y + 4}Z", 24, 13, 6, 15, 4, .03)
    # samaúma: tronco claro com sapopemas (raízes em tábua)
    T = "M262 172 C266 230 262 270 246 306 C232 334 206 350 178 362 L238 362 C250 352 258 340 264 326 C264 340 262 352 256 362 L306 362 C300 350 298 338 298 324 C306 342 318 354 332 362 L396 362 C362 350 334 334 318 304 C302 268 300 230 304 172Z"
    g.apagar(T).cor(T, AREIA).traco(T, 6).hachura("M288 180 L302 180 C298 230 302 270 316 306 L340 342 C310 330 298 300 292 260Z", 82, 8, 3.4, 26)
    COPA = "M112 164 C96 130 132 104 168 110 C180 74 232 62 262 80 C294 52 356 60 372 94 C414 84 454 118 440 152 C430 184 380 186 352 176 C322 196 280 194 256 180 C222 198 176 192 160 182 C136 188 118 180 112 164Z"
    g.apagar(COPA).cor(COPA, MATA).massa(COPA, 3)
    g.entalhar("M126 160 C116 136 142 116 176 122 C190 88 232 76 260 94 C296 68 346 72 362 106 C400 98 438 122 426 148 C416 170 380 172 352 162 C322 180 284 178 258 166 C222 182 180 178 164 168 C146 172 132 170 126 160Z", 16, 14, 7, 19, 5, .03)
    # satélite observando, com as asas de painel
    sx, sy = 452, 52
    for lado in (-1, 1):
        P = f"M{sx + lado * 20} {sy - 13 + lado * 5} L{sx + lado * 70} {sy - 13 + lado * 17} L{sx + lado * 70} {sy + 13 + lado * 17} L{sx + lado * 20} {sy + 13 + lado * 5}Z"
        g.cor(P, MAR).traco(P, 4.4)
        for t in (.33, .66):
            g.traco(f"M{sx + lado * (20 + 50 * t):.0f} {sy - 13 + lado * (5 + 12 * t):.0f} v26", 3)
    B = f"M{sx - 15} {sy - 17} L{sx + 15} {sy - 11} L{sx + 15} {sy + 17} L{sx - 15} {sy + 11}Z"
    g.cor(B, SOL).traco(B, 5)
    g.traco(f"M{sx - 4} {sy + 14} L{sx - 14} {sy + 34}", 4).massa(f"M{sx - 28} {sy + 26} Q{sx - 14} {sy + 44} {sx - 2} {sy + 36} Q{sx - 14} {sy + 30} {sx - 28} {sy + 26}Z", .4)
    ave(g, 74, 96, .9)
    ave(g, 140, 62, .55)
    g.massa("M20 356 C160 350 400 350 540 356 C530 380 30 380 20 356Z", 1.6).entalhar("M44 358 H516 V373 H44Z", 0, 9, 3.4, 36)
    return g


def brasil(cx, cy, larg):
    """Contorno do Brasil (Natural Earth, domínio público), para a vela do barco-atlas."""
    f = Path(__file__).resolve().parents[1] / "fontes" / "brasil-contorno.json"
    ps = json.loads(f.read_text())
    x0, x1 = min(p[0] for p in ps), max(p[0] for p in ps)
    y0, y1 = min(p[1] for p in ps), max(p[1] for p in ps)
    k = larg / (x1 - x0)
    return "M" + "L".join(f"{cx + (x - (x0 + x1) / 2) * k:.1f} {cy - (y - (y0 + y1) / 2) * k:.1f}" for x, y in ps) + "Z"


def atlas():
    g = Gravura(110)
    sol(g, 104, 120, 42)
    # vela grande: o mapa que você completou
    V = "M196 84 C260 72 380 72 446 86 C462 150 462 220 446 286 C380 270 260 270 196 286 C214 220 214 150 196 84Z"
    g.apagar(V).cor(V, "#fbf5e8")
    BR = brasil(328, 178, 164)
    g.cor(BR, FOLHA).traco(BR, 5)
    g.traco("M262 160 C290 176 300 200 336 196 C360 192 380 172 396 178", 3.4, .2)
    for x, y in [(262, 160), (336, 196), (394, 178)]:
        g.massa(elipse(x, y, 6), .3).cor(elipse(x, y, 6), URUCUM)
    g.traco(V, 7).massa("M184 74 H458 V88 H184Z").massa("M184 282 H458 V294 H184Z", 1)
    g.hachura("M424 100 C440 150 440 220 426 272 L408 268 C418 210 418 150 408 98Z", 4, 11, 3, 15)
    g.massa("M316 34 H326 V76 H316Z").massa("M315 292 H327 V336 H315Z")
    B = "M326 36 C346 28 360 46 384 38 L380 58 C360 64 346 48 326 56Z"
    g.cor(B, URUCUM).traco(B, 4)
    # casco e roda de proa
    C = "M150 326 C240 338 400 338 500 316 C492 356 462 380 420 382 L222 384 C186 380 160 358 150 326Z"
    g.cor(C, SOL).massa(C, 2)
    g.entalhar("M172 338 C260 350 400 350 484 332 C474 356 456 370 420 372 L226 374 C200 370 182 356 172 338Z", 0, 11, 5, 56)
    K = "M176 372 C146 352 126 316 128 270 C130 258 146 256 150 268 C154 300 166 322 188 336Z"
    g.apagar(K).cor(K, URUCUM).traco(K, 5.4).goiva("M138 272 C142 306 156 332 176 352", 4, .5)
    g.traco("M142 262 L196 92", 3)
    ondas(g, 398, 60, 530)
    ondas(g, 412, 40, 520, desl=20)
    ave(g, 512, 130, .8)
    return g


CENAS = [("farol", farol), ("jangada", jangada), ("mangue", mangue), ("serra", serra), ("feira", feira),
         ("posto", posto), ("casario", casario), ("rio", rio), ("floresta", floresta), ("atlas", atlas)]
