"""O mapa dos mundos: uma folha comprida de atlas. O mar serpenteia entre as terras, a rota tracejada passa pelas lições
e cada mundo é uma faixa. Duas chapas por faixa (matriz e cor) e três formatos: computador, celular e celular fechado."""
from gravar import AREIA, FOLHA, MAR, PAPEL, SOL, TINTA, URUCUM, Gravura, elipse
from cenas import ave, coqueiro, sol

AGUA = {1, 7, 9}  # mundos que acontecem na água: a cena fica no mar (índices de 0 a 9)
D = {"w": 1200, "h": 500}
M = {"w": 390, "h": 740}
F = {"w": 390, "h": 380}
# posição dos marcos (lições) em cada formato; o CSS usa as mesmas contas, em porcentagem
PINOS_D = {"esq": [(690, 84), (892, 158), (676, 236), (892, 314), (690, 396)], "dir": [(400, 84), (150, 158), (390, 236), (150, 314), (400, 396)]}
PINOS_M = [(58, 398), (112, 464), (58, 530), (112, 596), (58, 662)]


def curva(ps):
    """Curva suave que passa pelos pontos (Catmull-Rom em Bézier)."""
    s = f"M{ps[0][0]} {ps[0][1]}"
    for i in range(len(ps) - 1):
        p0, p1, p2, p3 = ps[max(0, i - 1)], ps[i], ps[i + 1], ps[min(len(ps) - 1, i + 2)]
        s += f" C{p1[0] + (p2[0] - p0[0]) / 6:.1f} {p1[1] + (p2[1] - p0[1]) / 6:.1f} {p2[0] - (p3[0] - p1[0]) / 6:.1f} {p2[1] - (p3[1] - p1[1]) / 6:.1f} {p2[0]} {p2[1]}"
    return s


def onda(g, x, y, s=1.0):
    g.traco(f"M{x} {y} q{16 * s} {-15 * s} {33 * s} 0 q{-8 * s} {-3 * s} {-12 * s} {3 * s}", 4.2 * s, .35)


def terra(g, borda, fecha, dentro):
    """Uma terra: praia de areia na beira, papel no miolo, contorno forte. dentro = para que lado fica o miolo (dx, dy)."""
    forma = curva(borda) + " " + fecha
    miolo = curva([(x + dentro[0], y + dentro[1]) for x, y in borda]) + " " + fecha
    g.cor(forma, AREIA).cor(miolo, PAPEL)
    g.traco(curva(borda), 6)
    # respingo: linha d'água acompanhando a praia
    g.traco(curva([(x - dentro[0] * .62, y - dentro[1] * .62) for x, y in borda]), 2.6, .3)


def tracejado(g, ps, w=6):
    from shapely.geometry import LineString
    from gravar import subcaminhos
    pts = subcaminhos(curva(ps), 4)[0][0]
    ls, p, on = LineString(pts), 0, 15
    fora = []
    while p < ls.length - 4:
        a, b = ls.interpolate(p), ls.interpolate(min(p + on, ls.length))
        g2 = g.pincel([(a.x, a.y), (b.x, b.y)], w, .15)
        if g2 is not None:
            fora.append(g2)
        p += on + 12
    return fora


def livre(x, y, zonas):
    return all(not (x0 - 40 < x < x1 and y0 - 6 < y < y1 + 16) for x0, y0, x1, y1 in zonas)


def ondas_livres(g, dentro_mar, zonas, w, h, passo=(74, 38), s=.9):
    lin = 0
    y = 26
    while y < h - 6:
        x = 8 + (lin % 2) * passo[0] / 2
        while x < w - 30:
            if dentro_mar(x + 4, y) and dentro_mar(x + 32, y) and livre(x, y, zonas) and g.r.random() > .16:
                onda(g, x + g.r.uniform(-5, 5), y + g.r.uniform(-3, 3), s)
            x += passo[0]
        y += passo[1]
        lin += 1


def interp(borda, y):
    for (x0, y0), (x1, y1) in zip(borda, borda[1:]):
        if y0 <= y <= y1:
            t = (y - y0) / (y1 - y0)
            t = t * t * (3 - 2 * t)
            return x0 + (x1 - x0) * t
    return borda[-1][0]


def faixa_d(k):
    """Computador: a cena fica de um lado, o mar com a rota do outro."""
    g, h = Gravura(400 + k), D["h"]
    esq = k % 2 == 0
    r = g.r
    j = lambda a: a + r.uniform(-16, 16)
    if k in AGUA:
        e = [(236, 0), (j(110), 90), (j(46), 230), (j(70), 380), (236, h)]
        d = [(964, 0), (j(1090), 90), (j(1154), 230), (j(1130), 380), (964, h)]
    elif esq:
        e = [(236, 0), (j(470), 90), (j(560), 210), (j(540), 340), (j(430), 440), (236, h)]
        d = [(964, 0), (j(1110), 100), (j(1160), 240), (j(1130), 390), (964, h)]
    else:
        e = [(236, 0), (j(80), 100), (j(44), 240), (j(70), 390), (236, h)]
        d = [(964, 0), (j(730), 90), (j(640), 210), (j(662), 340), (j(770), 440), (964, h)]
    g.cor(f"M0 -1 H1200 V{h + 1} H0Z", MAR, .0)
    terra(g, e, f"L0 {h} L0 0 Z", (-20, 0))
    terra(g, d, f"L1200 {h} L1200 0 Z", (20, 0))
    pinos = PINOS_D["esq" if esq else "dir"]
    zonas = [(x - 30, y - 26, x + 220, y + 26) for x, y in pinos]
    if k in AGUA:
        zonas.append((40, 20, 580, 490) if esq else (640, 20, 1180, 490))
    zonas.append((40, 392, 560, 490) if esq else (640, 392, 1160, 490))
    ondas_livres(g, lambda x, y: interp(e, y) + 34 < x < interp(d, y) - 34, zonas, 1200, h)
    # um pouco de vida na terra pequena do outro lado
    if k not in AGUA:
        if esq:
            coqueiro(g, 1160, 470, 84, -10, .62)
        else:
            coqueiro(g, 34, 470, 84, 12, .62)
    rota = tracejado(g, [(600, -10), *pinos, (600, h + 10)])
    return g, rota


def faixa_m(k, fechada=False):
    """Celular: a cena em cima, a rota embaixo; o mar passa pela direita da cena e abre numa baía para as lições."""
    L = F if fechada else M
    g, h = Gravura(500 + k + (50 if fechada else 0)), L["h"]
    r = g.r
    j = lambda a, v=8: a + r.uniform(-v, v)
    g.cor(f"M0 -1 H390 V{h + 1} H0Z", MAR, .0)
    if k in AGUA:
        e = [(18, 0), (j(10, 4), 120), (j(14, 4), 260), (18, h)] if fechada else [(18, 0), (j(8, 4), 140), (j(14, 4), 330), (j(10, 4), 540), (18, h)]
        terra(g, e, f"L-12 {h} L-12 0 Z", (-9, 0))
        dentro = lambda x, y: x > 30
    else:
        e = ([(18, 0), (j(150), 14), (j(318), 34), (j(346, 4), 130), (j(344, 4), 240), (j(300), 330), (j(130), 362), (18, h)] if fechada else
             [(18, 0), (j(150), 14), (j(318), 34), (j(346, 4), 130), (j(344, 4), 240), (j(300), 330), (j(120), 356), (j(16, 3), 400), (j(12, 3), 560), (18, h)])
        terra(g, e, f"L-12 {h} L-12 0 Z", (-9, -4))

        def dentro(x, y):
            return x > 40 and y > 372 or x > 356
    pinos = [] if fechada else PINOS_M
    zonas = [(x - 26, y - 22, x + 262, y + 24) for x, y in pinos]
    if k in AGUA:
        zonas.append((0, 0, 380, 372))
    ondas_livres(g, dentro, zonas, 400, h, (66, 33), .8)
    rota = tracejado(g, [(368, -8), (368, 120), (366, 300), *([(330, 356)] + pinos + [(250, 712)] if pinos else []), (368, h + 8)], 5)
    return g, rota


def abertura(cel=False):
    """O alto da folha: sol, praia com coqueiros e o mar onde a Turtle nada."""
    w, h = (390, 560) if cel else (1200, 560)
    g = Gravura(600 + cel)
    if cel:
        g.cor("M0 250 C80 236 150 262 230 250 C300 240 350 250 390 244 V561 H0Z", MAR)
        g.cor("M0 246 C60 226 130 236 176 258 C120 268 60 262 0 276Z", AREIA)
        g.traco("M0 250 C80 236 150 262 230 250 C300 240 350 250 390 244", 5)
        sol(g, 318, 74, 34)
        coqueiro(g, 44, 246, 130, 18, .82)
        coqueiro(g, 102, 246, 96, 16, .66)
        ave(g, 210, 60, .7)
        ondas_livres(g, lambda x, y: y > 282 - (x > 200) * 20, [(20, 280, 380, 470)], 400, h, (66, 34), .8)
        rota = tracejado(g, [(120, 440), (180, 500), (300, 520), (368, 570)], 5)
    else:
        g.cor("M0 330 C200 312 380 352 620 326 C760 312 860 290 980 270 C1080 254 1140 262 1200 252 V561 H0Z", MAR)
        g.cor("M0 326 C140 292 330 300 520 330 C400 350 200 352 0 366Z", AREIA)
        g.traco("M0 330 C200 312 380 352 620 326 C760 312 860 290 980 270 C1080 254 1140 262 1200 252", 6.4)
        sol(g, 1040, 122, 62)
        coqueiro(g, 60, 326, 190, 26, 1.1)
        coqueiro(g, 150, 326, 138, 26, .9)
        ave(g, 760, 96, 1.1)
        ave(g, 842, 150, .7)
        ondas_livres(g, lambda x, y: y > 356 - max(0, x - 600) * .13, [(150, 360, 600, 560), (640, 270, 1130, 500)], 1200, h)
        rota = tracejado(g, [(800, 440), (740, 480), (640, 500), (600, 570)])
    return g, rota, w, h
