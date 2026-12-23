"""O mapa dos mundos: uma folha comprida de atlas. O mar serpenteia entre as terras, a rota tracejada passa pelas lições
e cada mundo é uma faixa. Duas chapas por faixa (matriz e cor) e três formatos: computador, celular e celular fechado."""
import random

from gravar import AREIA, FOLHA, MAR, PAPEL, SOL, TINTA, URUCUM, Gravura, elipse
from cenas import ave, coqueiro, sol

AGUA = {1, 7, 9}  # mundos que acontecem na água: a cena fica no mar (índices de 0 a 9)
D = {"w": 1200, "h": 500}
M = {"w": 390, "h": 800}
F = {"w": 390, "h": 430}
# posição dos marcos (lições) em cada formato; o CSS usa as mesmas contas, em porcentagem
PINOS_D = {"esq": [(690, 84), (892, 158), (676, 236), (892, 314), (690, 396)], "dir": [(400, 84), (150, 158), (390, 236), (150, 314), (400, 396)]}
PINOS_M = [(58, 462), (112, 530), (58, 598), (112, 666), (58, 734)]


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
    g.cor(forma, AREIA)
    g.cru = getattr(g, 'cru', []) + [g.cores[-1]]
    g.cor(miolo, PAPEL)
    g.cru.append(g.cores[-1])  # praia e papel aparecem em todo o mapa; a cena é que só ganha cor quando o mundo abre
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


def margens_d(k):
    """Os pontos das duas praias dentro da faixa k, sempre os mesmos: a faixa vizinha usa estes pontos para emendar a curva."""
    r = random.Random(900 + k)
    j = lambda a: a + r.uniform(-16, 16)
    if k in AGUA:
        return [(j(110), 110), (j(52), 240), (j(80), 380)], [(j(1100), 110), (j(1150), 240), (j(1124), 380)]
    if k % 2 == 0:
        return [(j(480), 100), (j(560), 210), (j(530), 350)], [(j(1120), 110), (j(1158), 240), (j(1124), 390)]
    return [(j(80), 110), (j(44), 240), (j(76), 390)], [(j(716), 100), (j(640), 210), (j(668), 350)]


def emendar(k, qual, h):
    """Pontos da faixa k com os da vizinha de cima e da de baixo, para a linha passar inteira pela emenda."""
    if not 0 <= k <= 9:
        return []
    return [(x, y + h) for x, y in qual(k)]


def faixa_d(k):
    """Computador: a cena fica de um lado, o mar com a rota do outro."""
    g, h = Gravura(400 + k), D["h"]
    esq = k % 2 == 0
    lado = lambda n: lambda q: margens_d(q)[n]
    cima = ([(-60, 70), (60, 34), (270, 46)], [(1270, 100), (1190, 60), (1130, 50)]) if k == 0 else (emendar(k - 1, lado(0), -h), emendar(k - 1, lado(1), -h))
    baixo = ([(150, h - 66), (40, h - 34), (-60, h - 26)], [(1140, h - 60), (1196, h - 36), (1270, h - 30)]) if k == 9 else (emendar(k + 1, lado(0), h), emendar(k + 1, lado(1), h))
    e, d = cima[0] + margens_d(k)[0] + baixo[0], cima[1] + margens_d(k)[1] + baixo[1]
    if k == 0:  # logo abaixo da abertura a terra nasce na beira da folha, sem corte reto
        e[3:4] = []
    g.cor(f"M0 -1 H1200 V{h + 1} H0Z", MAR, .0)
    terra(g, e, f"L-90 {e[-1][1]} L-90 {e[0][1]} Z", (-20, 0))
    terra(g, d, f"L1290 {d[-1][1]} L1290 {d[0][1]} Z", (20, 0))
    pinos = PINOS_D["esq" if esq else "dir"]
    outro = PINOS_D["dir" if esq else "esq"]
    zonas = [(x - 30, y - 26, x + 220, y + 26) for x, y in pinos]
    if k in AGUA:
        zonas.append((40, 20, 580, 490) if esq else (640, 20, 1180, 490))
    zonas.append((40, 392, 560, 490) if esq else (640, 392, 1160, 490))
    ondas_livres(g, lambda x, y: interp(e, y) + 34 < x < interp(d, y) - 34, zonas, 1200, h)
    # um pouco de vida na terra pequena do outro lado
    if k not in AGUA:
        cx = 1166 if esq else 34
        g.cor(elipse(cx, 470, 34, 9), AREIA).traco(f"M{cx - 30} 470 C{cx - 14} 462 {cx + 14} 462 {cx + 30} 470", 4, .4).traco(f"M{cx - 20} 477 h34", 2.6, .6)
        coqueiro(g, cx, 468, 62, -9 if esq else 9, .4)
    antes = [] if k == 0 else [(x, y - h) for x, y in outro[-2:]]
    depois = [] if k == 9 else [(x, y + h) for x, y in outro[:2]]
    rota = tracejado(g, [*antes, *pinos, *depois])
    return g, rota


def faixa_m(k, fechada=False):
    """Celular: cada mundo é uma ilha que sai da margem esquerda, com a cena e a cartela dentro; a rota desce pelo canal
    da direita e, no mundo aberto, entra pelas lições embaixo da ilha. Mundo de água não tem ilha: a cena boia no mar."""
    L = F if fechada else M
    g, h = Gravura(500 + k + (50 if fechada else 0)), L["h"]
    j = lambda a, v=4: a + g.r.uniform(-v, v)
    g.cor(f"M0 -1 H390 V{h + 1} H0Z", MAR, .0)
    fim = 422
    if k not in AGUA:
        e = [(-40, 14), (j(60), j(13, 3)), (j(210), j(16, 3)), (j(318), 30), (j(347, 3), 92), (j(341, 3), 170), (j(350, 3), 250), (j(343, 3), 330), (j(328), 392), (j(230), j(fim - 6, 3)), (j(90), j(fim - 2, 3)), (-40, fim - 4)]
        terra(g, e, "Z", (-9, 0))
        terra_ate = lambda x, y: y < fim + 12
    else:
        terra_ate = lambda x, y: False
    pinos = [] if fechada else PINOS_M
    zonas = [(x - 26, y - 22, x + 262, y + 24) for x, y in pinos] + [(352, 0, 400, 440)]
    if k in AGUA:
        zonas.append((10, 14, 352, 428))
    ondas_livres(g, lambda x, y: not terra_ate(x, y), zonas, 390, h, (66, 33), .8)
    canal = [(369, -30), (373, 60), (366, 150), (373, 240), (367, 330)]
    if fechada:
        ps = canal + [(371, h), (369, h + 30)]
    else:
        ps = (canal + [(352, 424)] if k else []) + pinos + ([(210, 768), (330, 762), (366, 786), (369, h + 30)] if k < 9 else [])
    if k == 9 and fechada:
        ps = canal[:4]
    rota = tracejado(g, ps, 5)
    if fechada:  # a parada do mundo na rota: um losango vermelho na altura da cartela
        from shapely.geometry import Polygon
        x, y = 372, 240
        g.massa(f"M{x} {y - 17} L{x + 15} {y} L{x} {y + 17} L{x - 15} {y}Z", .5)
        g.vazar(f"M{x} {y - 11} L{x + 9} {y} L{x} {y + 11} L{x - 9} {y}Z", .3)
        rota = [r.difference(Polygon([(x - 18, y - 20), (x + 18, y - 20), (x + 18, y + 20), (x - 18, y + 20)])) for r in rota] + [Polygon([(x, y - 10), (x + 8, y), (x, y + 10), (x - 8, y)])]
    return g, rota


def abertura(cel=False):
    """O alto da folha: sol, praia com coqueiros e o mar onde a Turtle nada."""
    w, h = (390, 560) if cel else (1200, 560)
    g = Gravura(600 + cel)
    if cel:
        g.cor("M-20 250 L0 250 C80 236 150 262 230 250 C300 240 350 250 390 244 H410 V575 H-20Z", MAR)
        g.cor("M-20 246 L0 246 C60 226 130 236 176 258 C120 268 60 262 0 276 L-20 276Z", AREIA)
        g.traco("M0 250 C80 236 150 262 230 250 C300 240 350 250 390 244", 5)
        sol(g, 326, 62, 27)
        coqueiro(g, 44, 246, 130, 18, .82)
        coqueiro(g, 102, 246, 96, 16, .66)
        ave(g, 250, 226, .6)
        ondas_livres(g, lambda x, y: y > 282 - (x > 200) * 20, [(20, 280, 380, 580)], 400, h, (66, 34), .8)
        rota = []
    else:
        g.cor("M-20 286 L0 286 C120 268 250 296 380 326 C470 342 560 334 620 326 C760 312 860 290 980 270 C1080 254 1140 262 1200 252 H1220 V575 H-20Z", MAR)
        g.cor("M-20 282 L0 282 C120 262 260 288 400 326 C330 356 200 400 0 420 L-20 420Z", AREIA)
        g.traco("M0 286 C120 268 250 296 380 326 C470 342 560 334 620 326 C760 312 860 290 980 270 C1080 254 1140 262 1200 252", 6.4)
        sol(g, 1040, 122, 62)
        coqueiro(g, 74, 288, 168, 22, 1.0)
        coqueiro(g, 176, 292, 118, 26, .84)
        ave(g, 830, 60, .9)
        ave(g, 842, 150, .7)
        ondas_livres(g, lambda x, y: y > 356 - max(0, x - 600) * .13, [(0, 330, 150, 432), (150, 360, 600, 560), (640, 270, 1130, 500)], 1200, h)
        rota = []
    return g, rota, w, h
