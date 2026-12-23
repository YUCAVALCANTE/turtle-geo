"""Turtle.geo · a goiva: transforma traços simples em xilogravura de cordel, só com vetores (sem filtros de SVG).

A matriz preta é uma forma só: traços de largura irregular e massas de tinta, menos os entalhes brancos da goiva e as
falhas de impressão. A cor vai numa segunda chapa, um pouco fora de registro. Como tudo vira contorno, a arte fica
nítida em qualquer tamanho, anima sem pesar e não depende do navegador. Precisa de shapely (só para gerar, nunca no site).
"""
import math
import random
import re

from shapely import affinity
from shapely.geometry import LineString, MultiPolygon, Point, Polygon, box
from shapely.ops import unary_union

TINTA, PAPEL = "#1d1b18", "#f3ead6"
MAR, AREIA, SOL, URUCUM, MATA, FOLHA = "#7fb3c9", "#e8c97a", "#e3a13a", "#c8442c", "#6ea38a", "#a8c47a"


def _mistura(a, b):
    """Duas tintas sobrepostas (multiplicação, com o papel cru como branco)."""
    q = lambda c: [int(c[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{min(255, round(x * y / p)):02x}" for x, y, p in zip(q(a), q(b), q("#fbf5e8")))


# ---------- caminhos SVG -> pontos ----------
def subcaminhos(d, passo=5):
    """Lê M L H V C Q Z (maiúsculas e minúsculas) e devolve [(pontos, fechado)]."""
    tk = re.findall(r"[MmLlHhVvCcQqZz]|-?\d*\.?\d+(?:e-?\d+)?", d)
    i, cmd, x, y, sx, sy = 0, "M", 0, 0, 0, 0
    fora, atual, fechado = [], [], False

    def num():
        nonlocal i
        i += 1
        return float(tk[i - 1])

    def curva(ps):
        comp = sum(math.dist(a, b) for a, b in zip(ps, ps[1:]))
        n = max(2, int(comp / passo))
        for k in range(1, n + 1):
            t, q = k / n, list(ps)
            while len(q) > 1:
                q = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for a, b in zip(q, q[1:])]
            atual.append(q[0])
    while i < len(tk):
        if tk[i].isalpha():
            cmd = tk[i]
            i += 1
            if cmd in "Zz":
                fora.append((atual, True))
                atual, x, y = [], sx, sy
                continue
        rel = cmd.islower()
        ox, oy = (x, y) if rel else (0, 0)
        c = cmd.upper()
        if c == "M":
            if atual:
                fora.append((atual, False))
            x, y = ox + num(), oy + num()
            sx, sy, atual = x, y, [(x, y)]
            cmd = "l" if rel else "L"
            continue
        if not atual:
            atual = [(x, y)]
        if c == "L":
            p = [(ox + num(), oy + num())]
        elif c == "H":
            p = [(ox + num(), y)]
        elif c == "V":
            p = [(x, oy + num())]
        elif c == "C":
            p = [(ox + num(), oy + num()) for _ in range(3)]
        else:
            p = [(ox + num(), oy + num()) for _ in range(2)]
        curva([(x, y)] + p)
        x, y = p[-1]
    if atual:
        fora.append((atual, False))
    return fora


def reamostrar(ps, passo):
    ls = LineString(ps)
    n = max(2, int(ls.length / passo))
    return [ls.interpolate(k / n, normalized=True).coords[0] for k in range(n + 1)]


class Gravura:
    """Uma chapa: vai acumulando tinta e entalhes; no fim, sai um caminho só."""

    def __init__(self, semente=1, rudeza=1.0):
        self.r = random.Random(semente)
        self.rud = rudeza
        self.tinta, self.corte, self.cores = [], [], []

    # borda irregular de madeira
    def _rugoso(self, ps, amp, fechado=True):
        r, n = self.r, len(ps)
        f1, f2 = r.uniform(0, 9), r.uniform(0, 9)
        fora = []
        for k, (x, y) in enumerate(ps):
            a, b = ps[(k - 1) % n if fechado else max(0, k - 1)], ps[(k + 1) % n if fechado else min(n - 1, k + 1)]
            dx, dy = b[0] - a[0], b[1] - a[1]
            L = math.hypot(dx, dy) or 1
            o = amp * (.55 * math.sin(k * 1.9 + f1) + .45 * math.sin(k * .73 + f2) + r.uniform(-.75, .75))
            fora.append((x - dy / L * o, y + dx / L * o))
        return fora

    def _poli(self, ps):
        p = Polygon(ps).buffer(0) if len(ps) > 3 else None
        return p if p and not p.is_empty else None

    def pincel(self, ps, w, ponta=.0, amp=None, passo=None):
        """Traço de largura viva. ponta=1 afina nas duas pontas (corte de goiva); 0 mantém a largura."""
        passo = passo or max(2.2, w * .7)
        if LineString(ps).length < .5:
            return None
        ps = reamostrar(ps, passo)
        n, amp = len(ps), (w * .09 + .25) * self.rud if amp is None else amp
        esq, dir_ = [], []
        fase = self.r.uniform(0, 9)
        for k, (x, y) in enumerate(ps):
            a, b = ps[max(0, k - 1)], ps[min(n - 1, k + 1)]
            dx, dy = b[0] - a[0], b[1] - a[1]
            L = math.hypot(dx, dy) or 1
            t = k / (n - 1)
            larg = w / 2 * (1 - ponta + ponta * math.sin(math.pi * min(max(t, .02), .98)) ** .8) * (1 + .1 * math.sin(k * .6 + fase))
            nx, ny = -dy / L, dx / L
            e1, e2 = larg + self.r.uniform(-amp, amp), larg + self.r.uniform(-amp, amp)
            esq.append((x + nx * e1, y + ny * e1))
            dir_.append((x - nx * e2, y - ny * e2))
        p = Polygon(esq + dir_[::-1]).buffer(0)
        if ponta < .5:
            p = p.union(Point(ps[0]).buffer(w * .46, 3)).union(Point(ps[-1]).buffer(w * .46, 3))
        return p

    # ---------- tinta ----------
    def traco(self, d, w=6, ponta=0.0):
        for ps, fechado in subcaminhos(d):
            if fechado:
                ps = ps + [ps[0]]
            g = self.pincel(ps, w, ponta)
            if g is not None:
                self.tinta.append(g)
        return self

    def massa(self, d, amp=1.3):
        for ps, _ in subcaminhos(d):
            p = self._poli(self._rugoso(reamostrar(ps + [ps[0]], 5)[:-1], amp * self.rud))
            if p:
                self.tinta.append(p)
        return self

    def forma(self, geom):
        self.tinta.append(geom)
        return self

    # ---------- entalhes ----------
    def goiva(self, d, w=4, ponta=1.0):
        for ps, fechado in subcaminhos(d):
            g = self.pincel(ps + ([ps[0]] if fechado else []), w, ponta)
            if g is not None:
                self.corte.append(g)
        return self

    def vazar(self, d, amp=.8):
        for ps, _ in subcaminhos(d):
            p = self._poli(self._rugoso(reamostrar(ps + [ps[0]], 4)[:-1], amp * self.rud))
            if p:
                self.corte.append(p)
        return self

    def _riscos(self, d, ang, passo, w, comp, curva=0, falha=.12):
        """Riscos paralelos dentro de uma região, em fileiras desencontradas."""
        reg = unary_union([Polygon(ps).buffer(0) for ps, _ in subcaminhos(d)])
        x0, y0, x1, y1 = reg.bounds
        cx, cy, R = (x0 + x1) / 2, (y0 + y1) / 2, math.hypot(x1 - x0, y1 - y0) / 2 + passo
        ca, sa, r, fora = math.cos(math.radians(ang)), math.sin(math.radians(ang)), self.r, []
        v = -R
        lin = 0
        while v < R:
            u = -R + (lin % 2) * comp * .55 + r.uniform(-4, 4)
            while u < R:
                c = comp * r.uniform(.7, 1.15)
                if r.random() > falha:
                    vv = v + r.uniform(-.12, .12) * passo
                    ps = [(u, vv), (u + c / 2, vv + curva), (u + c, vv)]
                    ps = [(cx + a * ca - b * sa, cy + a * sa + b * ca) for a, b in ps]
                    if reg.contains(Point(ps[1])):
                        g = self.pincel(ps, w * r.uniform(.75, 1.2), 1)
                        g = g.intersection(reg) if g is not None else None
                        if g is not None and g.area > w * 2:
                            fora.append(g)
                u += c + comp * .28
            v += passo
            lin += 1
        return [g for g in fora if g is not None]

    def entalhar(self, d, ang=0, passo=9, w=3.4, comp=34, curva=0, falha=.12):
        self.corte += self._riscos(d, ang, passo, w, comp, curva, falha)
        return self

    def hachura(self, d, ang=60, passo=8, w=2.6, comp=18, curva=0, falha=.1):
        self.tinta += self._riscos(d, ang, passo, w, comp, curva, falha)
        return self

    # ---------- cor ----------
    def cor(self, d, tom, amp=1.2, falhas=0):
        ps_ = []
        for ps, _ in subcaminhos(d):
            p = self._poli(self._rugoso(reamostrar(ps + [ps[0]], 7)[:-1], amp))
            if p:
                ps_.append(p)
        g = unary_union(ps_)
        if falhas:
            g = g.difference(self._pontos(g, falhas, 2.2))
        self.cores.append((tom, g))
        return self

    def sobre(self, d, tom, amp=1.2):
        """Tinta transparente: onde cai em cima de outra cor, nasce uma terceira, como na prensa de verdade."""
        self.cor(d, tom, amp)
        nova = self.cores.pop()[1]
        partes, livre = [], nova
        for t, g in reversed(self.cores):
            i = g.intersection(livre)
            if i.area > 4:
                partes.append((_mistura(t, tom), i))
                livre = livre.difference(g)
        self.cores += [(tom, nova), *partes]
        return self

    def _pontos(self, g, n, tam):
        x0, y0, x1, y1 = g.bounds
        fora = []
        for _ in range(n):
            x, y, s = self.r.uniform(x0, x1), self.r.uniform(y0, y1), tam * self.r.uniform(.35, 1)
            fora.append(affinity.rotate(affinity.scale(Point(x, y).buffer(s, 2), 1.5, .8), self.r.uniform(0, 180)))
        return unary_union(fora)

    def juntar(self, outra, dx=0, dy=0, sx=1.0, sy=None):
        """Traz outra gravura para dentro desta (para montar cenas): a tinta dela já sai recortada."""
        sy = sy or sx

        def mover(g):
            return affinity.translate(affinity.scale(g, sx, sy, origin=(0, 0)), dx, dy)
        self.tinta.append(mover(outra.chapa()))
        self.cores += [(t, mover(g)) for t, g in outra.cores]
        return self

    def apagar(self, d):
        """Abre espaço na chapa e na cor já feitas (o que vem depois fica na frente)."""
        reg = unary_union([Polygon(ps).buffer(0) for ps, _ in subcaminhos(d)])
        base = self.chapa().difference(reg)
        self.tinta, self.corte = [base], []
        self.cores = [(t, g.difference(reg)) for t, g in self.cores]
        return self

    def falhar(self, por=1.0):
        """Falhas de tinta, proporcionais à área impressa."""
        g = self.chapa()
        x0, y0, x1, y1 = g.bounds
        n = int((x1 - x0) * (y1 - y0) / 900 * por)
        self.corte.append(self._pontos(g, n, 1.5))
        return self

    def chapa(self):
        g = unary_union([x for x in self.tinta if x is not None])
        return g.difference(unary_union([x for x in self.corte if x is not None])) if self.corte else g

    # ---------- saída ----------
    def matriz_svg(self, classe="", tom=TINTA):
        return f'<path{f" class={chr(34)}{classe}{chr(34)}" if classe else ""} fill="{tom}" d="{caminho(self.chapa())}"/>'

    def cor_svg(self, dx=4, dy=3):
        return f'<g transform="translate({dx} {dy})">' + "".join(f'<path fill="{t}" d="{caminho(g)}"/>' for t, g in self.cores if not g.is_empty) + "</g>"


def caminho(g, tol=.28, minimo=.9):
    """Geometria -> atributo d, com uma casa decimal, em coordenadas relativas (arquivos menores)."""
    g = g.simplify(tol)
    ps = [p for p in (g.geoms if hasattr(g, "geoms") else [g]) if isinstance(p, Polygon) and p.area > minimo]
    s = []

    def n(v):
        t = f"{v:.1f}".rstrip("0").rstrip(".")
        t = "0" if t in ("-0", "") else t
        return t.replace("0.", ".", 1) if t.startswith("0.") else t.replace("-0.", "-.", 1) if t.startswith("-0.") else t
    for p in ps:
        for anel in [p.exterior, *p.interiors]:
            if Polygon(anel).area < minimo:
                continue
            c = [(round(x, 1), round(y, 1)) for x, y in anel.coords[:-1]]
            s.append(f"M{n(c[0][0])} {n(c[0][1])}l")
            seg = []
            for (ax, ay), (bx, by) in zip(c, c[1:]):
                a, b = n(bx - ax), n(by - ay)
                seg.append(a + ("" if b.startswith("-") else " ") + b)
            corpo = seg[0] if seg else "0 0"
            for q in seg[1:]:
                corpo += ("" if q.startswith("-") else " ") + q
            s.append(corpo + "z")
    return "".join(s)


def elipse(cx, cy, rx, ry=None):
    ry = ry or rx
    k = .5523
    return (f"M{cx - rx} {cy}C{cx - rx} {cy - ry * k} {cx - rx * k} {cy - ry} {cx} {cy - ry}C{cx + rx * k} {cy - ry} {cx + rx} {cy - ry * k} {cx + rx} {cy}"
            f"C{cx + rx} {cy + ry * k} {cx + rx * k} {cy + ry} {cx} {cy + ry}C{cx - rx * k} {cy + ry} {cx - rx} {cy + ry * k} {cx - rx} {cy}Z")


def ret(x, y, w, h):
    return f"M{x} {y}L{x + w} {y}L{x + w} {y + h}L{x} {y + h}Z"
