"""O Mar Alto, o nível avançado: treze ilhas à noite, uma por missão, e o mar entalhado em papel sobre tinta azul.
Cada ilha tem três chapas: papel (o recorte claro que a solta do mar escuro), cor e matriz. Ilha fechada mostra só papel e
matriz; quando abre, a cor entra na prensa. Os bichos e as peças são os mesmos dos dez mundos."""
import math
import random

from shapely.geometry import Polygon
from shapely.ops import unary_union

from cenas import ave, coqueiro, ondas
from figuras import CLARO, casa, globo, pino, poli
from gravar import AREIA, FOLHA, MAR, MATA, PAPEL, SOL, URUCUM, Gravura, elipse, ret, subcaminhos

NOITE, CEU, FUNDO, LUZ = "#2a4a5a", "#1b2c38", "#3d6476", "#f4d58a"
MADEIRA, BARRO = "#b9793f", "#d2943a"


def ilha(g, x0, x1, y=352, tom=AREIA, pedra=False):
    """Chão da ilha: areia clara com beirada, ou pedra preta entalhada."""
    m = (x0 + x1) / 2
    d = f"M{x0} {y + 22} C{x0 + 26} {y - 8} {m - 90} {y - 18} {m} {y - 18} C{m + 90} {y - 18} {x1 - 26} {y - 8} {x1} {y + 22} C{x1 - 70} {y + 42} {x0 + 70} {y + 42} {x0} {y + 22}Z"
    if pedra:
        g.massa(d, 2.2).entalhar(d, -5, 12, 4.2, 28, 5)
    else:
        g.cor(d, tom).traco(d, 6).hachura(f"M{x0 + 40} {y + 14} L{x1 - 40} {y + 14} L{x1 - 90} {y + 30} L{x0 + 90} {y + 30}Z", 0, 8, 2.8, 20)
    ondas(g, y + 48, x0 + 10, x1 - 10, 62, .9)
    return g


def a01():  # marco geodésico: a pirâmide de concreto com a chapa, e duas etiquetas em branco ao vento
    g = ilha(Gravura(301), 70, 490, 346)
    b = "M196 338 L232 196 L328 196 L364 338Z"
    g.cor(b, "#e4dcc6").cor("M280 196 L328 196 L364 338 L292 338Z", "#c9bd9f").traco(b, 6.5).hachura("M296 206 L324 206 L352 330 L304 330Z", 76, 9, 3, 20)
    g.cor(ret(222, 176, 116, 22), CLARO).traco(ret(222, 176, 116, 22), 6)
    g.cor(elipse(280, 262, 27, 25), SOL).traco(elipse(280, 262, 27, 25), 5).traco("M280 246 V278M264 262 H296", 4)
    g.massa("M274 176 L277 116 L283 116 L286 176Z", .6)
    f = "M283 120 L372 108 L352 132 L376 156 L283 154Z"
    g.cor(f, URUCUM).traco(f, 5.4)
    g.traco("M176 190 C150 210 146 226 140 244M382 206 C402 214 412 226 424 236", 3.4)
    for d, t in (("M92 246 L150 236 L160 262 L148 288 L98 292Z", CLARO), ("M404 234 L462 246 L456 292 L402 284 L392 260Z", CLARO)):
        g.cor(d, t).traco(d, 5)
    g.massa(elipse(143, 262, 4.5), .3).massa(elipse(408, 260, 4.5), .3).traco("M108 262 h16M420 266 h20", 4.6)
    return g


def a02():  # o globo descascado em gomos, como uma laranja
    g = ilha(Gravura(302), 60, 500, 350)
    globo(g, 226, 208, 118, -52, -12)
    g.apagar("M262 86 L400 70 L400 326 L256 326 L292 280 L310 200Z")
    for k, (x, y, a) in enumerate(((330, 70, 8), (384, 96, 18), (436, 132, 30))):
        t = math.radians(a)
        q = lambda u, v: f"{x + u * math.cos(t) - v * math.sin(t):.0f} {y + u * math.sin(t) + v * math.cos(t):.0f}"
        d = f"M{q(0, 0)} C{q(38, 60)} {q(38, 160)} {q(0, 232)} C{q(-32, 160)} {q(-32, 60)} {q(0, 0)}Z"
        g.apagar(d).cor(d, (SOL, "#ecd9a6", MAR)[k]).traco(d, 5.6)
        g.traco(f"M{q(-24, 80)} L{q(28, 80)}M{q(-26, 120)} L{q(30, 120)}M{q(-22, 160)} L{q(26, 160)}M{q(0, 12)} L{q(0, 220)}", 3)
    g.traco("M278 92 C306 130 312 260 270 322", 5.4)
    return g


def a03():  # curral de peixe com a cerca cruzada em laço
    g = Gravura(303)
    d = "M74 352 C120 326 430 326 486 352 C440 382 124 382 74 352Z"
    g.cor(d, MAR).traco(d, 5)
    L, R = "M120 190 L280 262 L124 340Z", "M440 184 L280 262 L444 338Z"
    g.cor(L, SOL).cor(R, URUCUM)
    for x, y0, y1 in ((120, 130, 344), (164, 176, 330), (208, 196, 312), (440, 124, 342), (396, 172, 330), (352, 194, 312)):
        g.cor(ret(x - 8, y0, 16, y1 - y0), MADEIRA).traco(ret(x - 8, y0, 16, y1 - y0), 4.6)
    g.traco("M118 188 L442 338M120 340 L442 184M118 214 L440 316M122 316 L440 208", 6)
    for t in (.12, .24, .36, .64, .76, .88):
        x, a, b = 120 + 322 * t, 188 + 150 * t, 340 - 156 * t
        g.traco(f"M{x} {a:.0f} L{x + 4} {b:.0f}", 3)
    g.apagar(elipse(281, 263, 22)).cor(elipse(281, 263, 22), CLARO).traco(elipse(281, 263, 22), 5.4).traco("M270 252 L292 274M292 252 L270 274", 6)
    for x, y, s in ((210, 354, 1), (330, 360, -1)):
        p = f"M{x} {y} q{16 * s} -11 {32 * s} 0 l{12 * s} -8 l{-2 * s} 16 l{-10 * s} -7 q{-16 * s} 11 {-32 * s} -1Z"
        g.cor(p, SOL).traco(p, 3.6)
    ondas(g, 392, 90, 480, 62, .9)
    ave(g, 280, 120, .8)
    return g


def a04():  # correio de escaninhos: uma carta sem lugar
    g = ilha(Gravura(304), 66, 494, 350)
    g.cor("M134 128 L280 70 L426 128 L426 146 L134 146Z", URUCUM).traco("M134 128 L280 70 L426 128 L426 146 L134 146Z", 6.4).hachura("M170 124 L280 82 L390 124 L390 138 L170 138Z", 66, 9, 3, 14)
    g.cor(ret(148, 146, 264, 190), MADEIRA).traco(ret(148, 146, 264, 190), 6.6)
    r = random.Random(4)
    for i in range(4):
        for j in range(3):
            x, y = 160 + i * 62, 158 + j * 58
            g.massa(ret(x, y, 54, 48), .8)
            if (i, j) != (2, 1):
                t = (CLARO, SOL, FOLHA, MAR)[r.randrange(4)]
                c = f"M{x + 8} {y + 42} L{x + 9} {y + 14} L{x + 44} {y + 11} L{x + 46} {y + 42}Z"
                g.vazar(c).cor(c, t).traco(f"M{x + 10} {y + 15} L{x + 26} {y + 29} L{x + 43} {y + 13}", 3)
    c = "M384 214 L486 194 L500 262 L398 282Z"
    g.apagar(c).cor(c, CLARO).traco(c, 6).traco("M384 216 L450 244 L486 196", 4.4).traco("M414 268 L436 263", 4)
    g.cor(elipse(474, 246, 9), URUCUM).traco(elipse(474, 246, 9), 3)
    return g


def a05():  # palafita: metade seca, metade na água
    g = Gravura(305)
    w = "M50 306 C120 296 220 300 282 304 L282 372 C200 384 100 380 50 362Z"
    t = "M282 304 C360 296 450 300 512 318 C520 346 500 368 470 374 C410 384 330 380 282 372Z"
    g.cor(w, MAR).cor(t, FOLHA).traco("M50 306 C120 296 220 300 282 304 C360 296 450 300 512 318 C520 346 500 368 470 374 C410 384 330 380 282 372 C200 384 100 380 50 362Z", 6)
    for x in (128, 190, 252, 314, 376, 430):
        g.cor(ret(x - 7, 232, 14, 110), MADEIRA).traco(ret(x - 7, 232, 14, 110), 4.6)
    g.cor(ret(104, 222, 350, 16), MADEIRA).traco(ret(104, 222, 350, 16), 5.4)
    for x, tom, tel in ((124, "#cfe0e6", URUCUM), (296, SOL, MATA)):
        g.cor(ret(x, 140, 136, 82), tom).traco(ret(x, 140, 136, 82), 6)
        T = f"M{x - 18} 144 L{x + 22} 86 L{x + 114} 86 L{x + 154} 144Z"
        g.cor(T, tel).traco(T, 6.4).hachura(T, 78, 10, 3.2, 22)
        g.massa(ret(x + 54, 164, 30, 58)).goiva(f"M{x + 69} 172 v42", 3, .2)
        for z in (x + 16, x + 98):
            g.cor(ret(z, 164, 24, 24), LUZ).traco(ret(z, 164, 24, 24), 4).traco(f"M{z + 12} 164 v24M{z} 176 h24", 2.6)
    ondas(g, 330, 62, 270, 56, .9)
    ondas(g, 354, 74, 270, 56, .9, 12)
    g.traco("M282 252 V300M282 312 V326M282 340 V356", 5)
    ondas(g, 402, 100, 470, 62, .9)
    return g


def a06():  # pombal: cada casinha guarda o que é do seu quadrado
    g = ilha(Gravura(306), 80, 480, 352)
    g.cor(ret(266, 288, 28, 56), MADEIRA).traco(ret(266, 288, 28, 56), 5.6)
    g.cor(ret(160, 128, 240, 164), CLARO).traco(ret(160, 128, 240, 164), 6.6)
    T = "M136 132 L280 52 L424 132Z"
    g.cor(T, URUCUM).traco(T, 6.6).hachura("M176 122 L280 64 L384 122Z", 62, 10, 3.2, 20)
    for i in range(4):
        for j in range(3):
            x, y = 172 + i * 56, 140 + j * 50
            tom = ("#cfe0e6", LUZ, "#d9e3c2")[(i * 2 + j) % 3]
            g.cor(ret(x, y, 48, 42), tom).traco(ret(x, y, 48, 42), 3.8).massa(f"M{x + 12} {y + 40} V{y + 22} C{x + 12} {y + 6} {x + 36} {y + 6} {x + 36} {y + 22} V{y + 40}Z", .6)
    for x, y, s in ((196, 170, 1), (308, 270, -1), (420, 214, -1), (110, 196, 1)):
        c = f"M{x - 34 * s} {y - 2} L{x - 14 * s} {y - 12} C{x - 6 * s} {y - 18} {x + 4 * s} {y - 16} {x + 8 * s} {y - 24} C{x + 10 * s} {y - 34} {x + 26 * s} {y - 34} {x + 27 * s} {y - 23} L{x + 36 * s} {y - 19} L{x + 26 * s} {y - 15} C{x + 26 * s} {y + 4} {x + 10 * s} {y + 12} {x - 6 * s} {y + 8} C{x - 16 * s} {y + 6} {x - 22 * s} {y + 2} {x - 34 * s} {y - 2}Z"
        g.apagar(c).cor(c, "#c8d2da" if s > 0 else CLARO).traco(c, 4.2).massa(elipse(x + 18 * s, y - 24, 2.4), .1)
        g.traco(f"M{x - 12 * s} {y - 5} C{x - 2 * s} {y + 4} {x + 8 * s} {y + 2} {x + 12 * s} {y - 8}M{x} {y + 9} v8M{x + 8 * s} {y + 9} v8", 3)
    return g


def a07():  # circo no mar: o espelho que estica
    g = ilha(Gravura(307), 60, 500, 350)
    B = "M112 214 L448 214 L430 340 L130 340Z"
    g.cor(B, CLARO)
    for k in range(4):
        x = 130 + k * 84
        g.cor(f"M{x} 214 h42 L{x + 38} 340 h-34Z", URUCUM)
    T = "M280 62 C262 130 180 190 92 216 L468 216 C380 190 298 130 280 62Z"
    g.cor(T, SOL).cor("M280 62 C270 130 226 190 196 216 L248 216 C262 170 276 120 280 62Z", URUCUM).cor("M280 62 C290 130 334 190 364 216 L312 216 C298 170 284 120 280 62Z", URUCUM)
    g.traco(T, 6.4).traco("M280 66 C270 130 226 190 196 214M280 66 C276 120 262 170 248 214M280 66 C284 120 298 170 312 214M280 66 C290 130 334 190 364 214", 3.8)
    g.traco("M92 216 q24 24 47 0 q24 24 47 0 q24 24 47 0 q24 24 47 0 q24 24 47 0 q24 24 47 0 q24 24 47 0 q24 24 47 0", 5).traco("M114 226 L130 340 H430 L446 226", 6)
    g.massa("M277 24 h6 v44 h-6Z", .4).cor("M283 26 L330 36 L283 50Z", MATA).traco("M283 26 L330 36 L283 50Z", 4.4)
    g.apagar(elipse(280, 292, 46, 52)).cor(elipse(280, 292, 46, 52), "#cfe0e6").traco(elipse(280, 292, 46, 52), 6.4)
    # no espelho, uma casinha só parece enorme
    casa(g, 280, 336, 1.32)
    casa(g, 196, 346, .5)
    return g


def a08():  # colcha de retalhos no varal: mancha ou acaso
    g = ilha(Gravura(308), 50, 510, 354)
    for x in (92, 468):
        g.cor(ret(x - 9, 74, 18, 272), BARRO).traco(ret(x - 9, 74, 18, 272), 5.6)
    g.traco("M76 92 C200 110 360 110 484 92", 5)
    val = [[0, 0, 1, 0, 1, 2], [0, 1, 0, 2, 3, 3], [1, 0, 2, 3, 3, 2], [0, 1, 1, 2, 3, 3]]
    cor = ("#fbf5e8", "#efc59a", "#dd7f55", URUCUM)
    for j, l in enumerate(val):
        for i, v in enumerate(l):
            y = lambda u: 104 + 8 * math.sin((u + .4) / 6.4 * math.pi)
            x = 124 + i * 52
            d = f"M{x} {y(i) + j * 50:.0f} L{x + 52} {y(i + 1) + j * 50:.0f} L{x + 52} {y(i + 1) + j * 50 + 50:.0f} L{x} {y(i) + j * 50 + 50:.0f}Z"
            g.cor(d, cor[v]).traco(d, 3.8)
            if v == 3:
                g.hachura(d, 45, 9, 2.8, 14)
            elif v == 2:
                g.hachura(d, 45, 14, 2.4, 10)
    g.traco("M124 106 L436 106", 1).traco("M124 108 V308M436 108 V308", 6)
    for x in (150, 280, 410):
        g.cor(ret(x - 6, 88, 12, 30), SOL).traco(ret(x - 6, 88, 12, 30), 4)
    return g


def a09():  # pluviômetros sob a nuvem, com um vão no meio
    g = ilha(Gravura(309), 50, 510, 350)
    N = "M126 168 C96 166 88 128 118 118 C116 84 160 70 186 90 C204 54 268 50 288 86 C316 60 368 70 372 104 C412 96 440 126 424 154 C420 170 404 170 392 170Z"
    g.cor(N, "#cfe0e6").traco(N, 7).hachura("M140 146 L410 146 L400 162 L140 162Z", 0, 8, 3, 24)
    for x in range(140, 412, 27):
        g.traco(f"M{x} {184 + x % 3 * 6} l-9 28M{x - 12} {232 + x % 4 * 5} l-7 22", 3.8, .4)
    for x, n in ((122, 60), (208, 30), (436, 84)):
        g.apagar(ret(x - 22, 214, 44, 118)).cor(ret(x - 18, 326 - n, 36, n), MAR).traco(ret(x - 20, 218, 40, 110), 5.6)
        g.massa(f"M{x - 28} 214 h56 l-8 12 h-40Z", .6).traco("".join(f"M{x + 6} {318 - k * 18} h12" for k in range(5)), 3)
        g.massa(ret(x - 30, 328, 60, 10), .8)
    c = elipse(322, 288, 36)
    g.apagar(c).cor(c, CLARO)
    g.traco("".join(f"M{322 + 36 * math.cos(a):.0f} {288 + 36 * math.sin(a):.0f} L{322 + 36 * math.cos(a + .35):.0f} {288 + 36 * math.sin(a + .35):.0f}" for a in [k * math.pi / 5 for k in range(10)]), 5)
    g.traco("M308 278 C308 260 338 260 336 280 C334 292 322 290 322 302", 7).massa(elipse(322, 313, 4.6), .2)
    return g


def a10():  # corredeira: o barco sobe
    g = Gravura(310)
    d = "M92 74 C150 60 240 70 262 112 C292 172 360 196 470 200 C520 206 528 330 486 366 C380 388 190 386 96 364 C50 340 60 130 92 74Z"
    g.cor(d, FOLHA).traco(d, 6)
    r = "M140 74 C190 70 226 86 236 124 C256 196 340 222 512 224 L516 318 C330 330 170 280 150 150 C146 120 142 96 140 74Z"
    g.cor(r, MAR).traco("M140 74 C142 96 146 120 150 150 C170 280 330 330 516 318M236 124 C256 196 340 222 512 224M190 70 C226 86 230 100 236 124", 5.4)
    for x, y, s in ((206, 196, 1), (262, 238, 1.1), (246, 284, .8), (330, 286, .9)):
        p = f"M{x - 24 * s} {y + 12 * s} C{x - 18 * s} {y - 12 * s} {x + 6 * s} {y - 18 * s} {x + 16 * s} {y - 6 * s} C{x + 26 * s} {y} {x + 26 * s} {y + 10 * s} {x + 24 * s} {y + 12 * s}Z"
        g.massa(p).entalhar(p, -20, 7, 2.6, 12)
    for p in ("M176 120 q8 22 14 44M204 112 q6 26 18 48M300 262 q26 12 56 14M384 246 q30 4 60 4M390 300 q34 2 64 -2", "M456 280 q20 0 40 -2M178 178 q10 26 28 46"):
        g.traco(p, 4, .6)
    b = "M362 262 C390 270 440 270 474 252 C472 280 454 294 424 296 C392 296 370 284 362 262Z"
    g.apagar(b).cor(b, URUCUM).traco(b, 5.6)
    g.massa("M408 262 C402 238 408 224 420 222 C432 224 436 240 432 262Z", .6).massa(elipse(420, 212, 9), .3).traco("M430 236 L470 306", 4.6)
    g.apagar("M330 212 L296 186 L302 178 L268 162 L288 196 L292 190 L326 220Z").massa("M334 214 L300 190 L306 182 L268 162 L288 200 L293 193 L328 222Z", .6)
    coqueiro(g, 418, 200, 92, 16, .74)
    coqueiro(g, 112, 330, 92, -12, .74)
    ondas(g, 400, 100, 480, 62, .9)
    return g


def a11():  # antena e o mosaico de pixels que cai do céu
    g = ilha(Gravura(311), 60, 500, 352, pedra=True)
    r = random.Random(7)
    for i in range(5):
        for j in range(4):
            x, y = 288 + i * 38, 172 + j * 38
            t = (MATA, FOLHA, "#cfe0b2", MAR, AREIA)[min(4, max(0, int(i * .7 + j * .3 + r.uniform(-.6, .9))))]
            g.cor(ret(x, y, 38, 38), t).traco(ret(x, y, 38, 38), 3.6)
    g.cor(elipse(383, 248, 13), CLARO).traco(elipse(383, 248, 13), 5).traco("M383 226 V270M361 248 H405", 4.6)
    g.traco("M150 344 L190 210 L230 344M164 300 H216M174 264 H206M162 302 L206 266M218 302 L174 266", 5.6)
    P = "M112 128 C104 190 160 240 224 224Z"
    g.apagar(P).cor(P, CLARO).traco(P, 6.6).hachura("M122 150 C126 196 170 226 210 220 L160 176Z", 40, 9, 3, 18)
    g.traco("M166 178 L206 136", 5).cor(elipse(210, 132, 9), URUCUM).traco(elipse(210, 132, 9), 4)
    g.traco("M228 110 q14 -2 20 12M232 90 q30 -4 40 26M238 70 q46 -4 58 40", 4.6, .4)
    for x, y, t in ((330, 128, FOLHA), (392, 104, MATA), (448, 134, AREIA)):
        g.cor(ret(x, y, 24, 24), t).traco(ret(x, y, 24, 24), 3.8)
    return g


def a12():  # a prensa: duas folhas iguais
    g = ilha(Gravura(312), 56, 504, 352)
    for x in (178, 366):
        g.cor(ret(x, 92, 24, 246), MADEIRA).traco(ret(x, 92, 24, 246), 6).entalhar(ret(x + 4, 100, 16, 230), 90, 7, 2.4, 26)
    g.cor(ret(162, 72, 244, 30), MADEIRA).traco(ret(162, 72, 244, 30), 6.4)
    g.massa("M272 96 h24 v92 h-24Z", .7).entalhar(ret(274, 104, 20, 78), -18, 9, 4, 24, falha=0)
    g.traco("M284 134 L446 112", 8.5).cor(elipse(450, 111, 12), URUCUM).traco(elipse(450, 111, 12), 5)
    g.cor(ret(212, 188, 144, 26), SOL).traco(ret(212, 188, 144, 26), 6)
    g.cor(ret(150, 286, 268, 24), MADEIRA).traco(ret(150, 286, 268, 24), 6.4)
    f = "M214 286 L222 230 L346 230 L354 286Z"
    g.cor(f, CLARO).traco(f, 5)
    for x, a in ((66, -6), (424, 6)):
        t = math.radians(a)
        q = lambda u, v: f"{x + u * math.cos(t) - v * math.sin(t):.0f} {216 + u * math.sin(t) + v * math.cos(t):.0f}"
        d = f"M{q(0, 0)} L{q(76, 0)} L{q(76, 98)} L{q(0, 98)}Z"
        g.apagar(d).cor(d, CLARO).traco(d, 5.4)
        k = f"M{q(14, 60)} C{q(16, 24)} {q(48, 10)} {q(60, 30)} C{q(68, 52)} {q(40, 66)} {q(14, 60)}Z"
        g.cor(k, MATA).traco(k, 4).traco(f"M{q(14, 78)} L{q(62, 78)}M{q(14, 88)} L{q(46, 88)}", 3.4)
    g.cor("M228 282 C230 246 330 240 340 282Z", MATA).traco("M228 282 C230 246 330 240 340 282", 4)
    return g


def a13():  # a nau que sai para o mar com a carta na vela
    g = Gravura(313)
    c = "M96 286 C160 306 380 306 466 276 L500 262 C490 326 456 366 400 372 L180 374 C130 362 104 330 96 286Z"
    g.cor(c, MADEIRA).traco(c, 6.8)
    g.massa("M96 286 C160 306 380 306 466 276 L500 262 L496 282 C400 320 170 322 100 306Z", 1)
    g.traco("M118 332 C200 346 380 346 474 320M136 354 C220 364 370 364 446 350", 4.4)
    for x in (190, 250, 310, 370):
        g.cor(elipse(x, 330, 9), LUZ).traco(elipse(x, 330, 9), 4)
    for x, y0 in ((196, 66), (340, 30)):
        g.massa(f"M{x - 5} {y0} h10 V300 h-10Z", .8)
    v1 = "M122 92 C150 84 240 84 266 92 C284 140 284 190 268 238 C230 230 160 230 124 240 C142 190 140 140 122 92Z"
    v2 = "M262 56 C300 46 392 46 424 58 C444 120 444 190 424 254 C380 244 300 244 264 256 C286 190 284 120 262 56Z"
    for v in (v1, v2):
        g.apagar(v).cor(v, CLARO).traco(v, 6.4)
    # na vela grande, a carta: costa, rota e destino
    k = "M300 86 C330 74 352 92 344 118 C366 132 356 166 330 172 C318 196 290 184 296 156 C280 138 284 104 300 86Z"
    g.cor(k, FOLHA).traco(k, 4.6)
    g.traco("M352 200 q12 -2 14 -14M372 176 q4 -12 14 -14M394 152 q8 -4 8 -16", 5)
    pino(g, 402, 128, .5)
    e = "M" + "L".join(f"{196 + (34 if i % 2 == 0 else 13) * math.sin(i * math.pi / 8):.0f} {164 - (34 if i % 2 == 0 else 13) * math.cos(i * math.pi / 8):.0f}" for i in range(16)) + "Z"
    g.cor(e, SOL).traco(e, 4)
    for x, y0, t in ((196, 66, URUCUM), (340, 30, SOL)):
        d = f"M{x} {y0 - 16} L{x + 52} {y0 - 6} L{x} {y0 + 8}Z"
        g.cor(d, t).traco(d, 4.6)
    ondas(g, 392, 70, 500, 58, 1)
    ondas(g, 408, 90, 480, 58, .9, 16)
    return g


ILHAS = {f.__name__: f for f in (a01, a02, a03, a04, a05, a06, a07, a08, a09, a10, a11, a12, a13)}


def recorte(g, folga=9):
    """O papel em volta da ilha: a sombra inteira do desenho, um pouco maior e sem furos."""
    s = unary_union([g.chapa(), *(c for _, c in g.cores)]).buffer(folga, 4).buffer(5).buffer(-5)
    ps = [Polygon(p.exterior) for p in (s.geoms if hasattr(s, "geoms") else [s]) if p.area > 60]
    return unary_union(ps)


# ---------- o lugar ----------
def estrela(g, x, y, r, n=4, tom=PAPEL):
    ps = [(x + (r if k % 2 == 0 else r * .3) * math.sin(k * math.pi / n), y - (r if k % 2 == 0 else r * .3) * math.cos(k * math.pi / n)) for k in range(2 * n)]
    return g.cor(poli(ps), tom, .4)


CRUZEIRO = [(0, -62, 15), (-4, 64, 17), (-46, 2, 14), (42, -14, 12), (20, 18, 7)]  # Gacrux, Acrux, Mimosa, Imai e Ginan


def ceu(w, h, lua, cruz, raio, horizonte, semente, texto):
    """O céu da noite: tinta azul-escura com lua, Cruzeiro do Sul e estrelas entalhadas em papel. `texto` (x, y) é o canto de baixo à direita
    da área em que a tela escreve: ali não há estrela."""
    g, r = Gravura(semente), random.Random(semente)
    lx, ly = lua
    for k, (a, b) in enumerate(((1.34, 1.62), (1.78, 1.98), (2.14, 2.26))):  # halos de goiva em volta da lua
        n = int(26 + 12 * k)
        for i in range(n):
            t0 = i / n * 2 * math.pi + k * .1
            q = [(lx + raio * (a + b) / 2 * math.cos(t0 + d), ly + raio * (a + b) / 2 * math.sin(t0 + d)) for d in (0, .05, .1, .15)]
            p = g.pincel(q, 5.2 - k, 1)
            if p is not None:
                g.cores.append((LUZ, p))
    g.cor(elipse(lx, ly, raio), LUZ)
    for x, y, s in ((-.3, -.2, .2), (.28, .16, .26), (-.1, .46, .14), (.2, -.5, .1)):
        g.cor(elipse(lx + raio * x, ly + raio * y, raio * s, raio * s * .8), "#e3b95e")
    cx, cy, e = cruz
    for dx, dy, s in CRUZEIRO:
        estrela(g, cx + dx * e, cy + dy * e, s * e * 1.15)
    livre = lambda x, y: math.dist((x, y), lua) > raio * 2.6 and math.dist((x, y), (cx, cy)) > 100 * e and (x > texto[0] or y < texto[1])
    n = 0
    while n < w * horizonte / 9000:
        x, y = r.uniform(14, w - 14), r.uniform(14, horizonte - 50)
        if livre(x, y):
            estrela(g, x, y, r.choice((3.4, 4.4, 6.5)))
            n += 1
    linha = lambda dy: [(x, horizonte + dy + 9 * math.sin(x / 190) + 5 * math.sin(x / 67 + 1)) for x in range(-20, w + 21, 12)]
    mar = "M" + "L".join(f"{x} {y:.1f}" for x, y in linha(0)) + f"L{w + 20} {h + 10} L-20 {h + 10}Z"
    g.cor(mar, NOITE, .6)
    for dy, wd, op in ((0, 5.4, PAPEL), (13, 2.8, PAPEL)):
        p = g.pincel(linha(dy), wd, .1)
        g.cores.append((op, p))
    for k in range(9):  # o caminho da lua na água
        yy = horizonte + 26 + k * 13
        m = raio * (.5 + .13 * k)
        if yy < h - 8:
            g.cores.append((LUZ, unary_union([p for p in (g.pincel([(lx + s * m * a, yy), (lx + s * m * a + 26, yy + 2)], 4.4, 1) for s, a in ((1, .1), (-1, .7), (1, .8))) if p is not None])))
    return g


def onda_clara(g, x, y, tom, s=1.0, w=4.0):
    p = g.pincel(subcaminhos(f"M{x} {y} q{16 * s} {-15 * s} {33 * s} 0 q{-8 * s} {-3 * s} {-12 * s} {3 * s}")[0][0], w * s, .35)
    g.cores.append((tom, p))


def agua():
    """Ladrilho 480 x 360 de mar noturno: ondinhas claras e fundas, desencontradas."""
    g = Gravura(330)
    for i, (x, y) in enumerate(((30, 40), (190, 28), (350, 52), (100, 112), (270, 100), (420, 124), (24, 188), (180, 176), (336, 196), (96, 256), (256, 246), (412, 262), (20, 326), (170, 318), (330, 334))):
        onda_clara(g, x, y, "#8fb4c0" if i % 3 == 0 else FUNDO, .9)
    return g


def baleia():
    """Jubarte saltando: dorso escuro, ventre com sulcos, nadadeira comprida."""
    g = Gravura(331)
    c = "M96 330 C110 220 176 104 292 58 C330 44 366 56 372 82 C378 112 350 128 330 142 C268 186 236 262 232 336 C190 350 130 350 96 330Z"
    v = "M372 84 C376 112 350 128 330 142 C268 186 236 262 232 336 C214 340 196 342 180 342 C186 260 230 150 372 84Z"
    g.cor(c, FUNDO).cor(v, "#e4dcc6").traco(c, 7).traco("M180 338 C186 260 230 150 368 86", 4.6)
    for k in range(1, 5):
        t = k / 5
        g.traco(f"M{180 + 52 * t:.0f} {334 - 4 * t:.0f} C{186 + 46 * t:.0f} {262 + 6 * t:.0f} {232 + 26 * t:.0f} {160 + 26 * t:.0f} {330 - 14 * k + 20 * t:.0f} {104 + 34 * t:.0f}", 3)
    g.hachura("M108 316 C124 226 180 124 280 78 L250 130 C200 190 172 260 168 330Z", 118, 11, 3.2, 24)
    n = "M206 196 C170 210 112 214 62 176 C56 170 64 164 72 168 C112 184 160 166 200 148Z"
    g.apagar(n).cor(n, "#e4dcc6").traco(n, 5.4)
    g.cor(elipse(316, 92, 5.4), CLARO).traco(elipse(316, 92, 5.4), 3.6)
    for x, y in ((342, 62), (328, 60), (354, 70)):
        g.massa(elipse(x, y, 3), .2)
    g.traco("M60 338 C86 314 118 318 134 338M210 340 C226 312 262 310 284 336M36 352 C120 370 240 370 320 350M84 372 C150 382 220 382 280 372", 5, .3)
    for x, y in ((70, 300), (48, 316), (274, 296), (300, 312), (252, 286)):
        g.cor(elipse(x, y, 5), CLARO).traco(elipse(x, y, 5), 3)
    return g


def garrafa():
    """A mensagem na garrafa: o convite para o Mar Alto."""
    g = Gravura(332)
    b = "M40 92 C36 60 60 46 92 50 L214 62 C232 64 238 54 250 54 L292 58 L290 92 L248 92 C236 92 230 102 212 106 L98 128 C62 134 44 122 40 92Z"
    g.cor(b, "#bcd9d2").traco(b, 6.4)
    p = "M74 72 L190 76 L186 104 L84 114Z"
    g.cor(p, CLARO).traco(p, 4.4).traco("M94 86 q16 -6 28 2 q14 8 30 -2", 3.6).traco("M160 84 L172 96M172 84 L160 96", 4.4)
    g.cor("M290 58 L318 60 L316 90 L290 92Z", MADEIRA).traco("M290 58 L318 60 L316 90 L290 92Z", 5)
    ondas(g, 146, 24, 330, 60, 1)
    ondas(g, 164, 48, 310, 60, .9)
    return g


def placa():
    """Tábua pregada, em nove partes, para o nome de cada água."""
    g = Gravura(333)
    d = "M8 10 L232 7 L234 72 L10 74Z"
    g.cor(d, BARRO).traco(d, 5.6)
    for x, y in ((22, 22), (218, 20), (22, 60), (218, 60)):
        g.massa(elipse(x, y, 3.4), .2)
    return g


def cardume():
    g = Gravura(334)
    for x, y, s in ((40, 60, 1), (110, 34, .9), (112, 88, 1.1), (184, 58, 1), (250, 32, .8), (252, 92, .9)):
        d = f"M{x - 28 * s} {y} C{x - 14 * s} {y - 18 * s} {x + 10 * s} {y - 16 * s} {x + 20 * s} {y} L{x + 36 * s} {y - 13 * s} L{x + 34 * s} {y + 13 * s} L{x + 20 * s} {y + 2} C{x + 10 * s} {y + 17 * s} {x - 14 * s} {y + 17 * s} {x - 28 * s} {y}Z"
        g.cor(d, SOL if x != 184 else URUCUM).traco(d, 4.4).massa(elipse(x - 15 * s, y - 3, 2.6), .1).traco(f"M{x - 4 * s} {y - 9 * s} q5 9 0 18", 3)
    return g


def borda():
    """Onde a tarde vira noite: a linha d'água que separa o mapa dos mundos do Mar Alto (ladrilho de 600)."""
    y = lambda x: 34 + 9 * math.sin(x / 600 * 4 * math.pi) + 4 * math.sin(x / 600 * 10 * math.pi + 1)
    linha = lambda dy: [(x, y(x) + dy) for x in range(-20, 621, 10)]
    g = Gravura(335)
    g.cor("M" + "L".join(f"{a} {b:.1f}" for a, b in linha(0)) + "L620 90 L-20 90Z", CEU, 0)
    g.traco("M" + "L".join(f"{a} {b:.1f}" for a, b in linha(0)), 6)
    g.cores.append((PAPEL, g.pincel(linha(11), 2.8, .1)))
    return g
