#!/usr/bin/env python3
"""Imprime toda a arte do jogo (img/) a partir das chapas desenhadas em bichos.py, cenas.py e mapa.py.
Precisa de shapely; o site só usa os arquivos prontos. Uso: python3 ferramentas/arte/gerar_arte.py"""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from shapely.ops import unary_union  # noqa: E402

import icones  # noqa: E402
import mapa  # noqa: E402
import mar_alto  # noqa: E402
from bichos import BICHOS  # noqa: E402
from cenas import CENAS, ondas  # noqa: E402
from figuras import todas  # noqa: E402
from gravar import AREIA, MAR, MATA, PAPEL, SOL, TINTA, URUCUM, Gravura, caminho, elipse, ret  # noqa: E402

IMG = AQUI.parents[1] / "img"


def svg(vb, corpo, extra=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{extra}>{corpo}</svg>\n'


def grava(nome, txt):
    p = IMG / nome
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(txt, encoding="utf-8")
    return len(txt)


def chapas(pasta, nome, g, w, h, rota=None, dx=4, dy=3, tira=False):
    ex = ' preserveAspectRatio="none"' if tira else ""
    m = g.matriz_svg() + (f'<path fill="{URUCUM}" d="{caminho(unary_union(rota))}"/>' if rota else "")
    # a chapa de cor do mapa cobre a faixa inteira: o fundo não desloca, para as faixas emendarem sem falha
    if tira:
        fundo = f'<rect y="-1" width="{w}" height="{h + 2}" fill="{MAR}"/>'
        cor = fundo + "".join(f'<path fill="{t}" d="{caminho(q)}"/>' for t, q in g.cores[1:])
    else:
        cor = g.cor_svg(dx, dy)
    if tira:
        grava(f"{pasta}/{nome}-terra.svg", svg(f"0 0 {w} {h}", "".join(f'<path fill="{t}" d="{caminho(q)}"/>' for t, q in getattr(g, "cru", [])), ex))
    return grava(f"{pasta}/{nome}-matriz.svg", svg(f"0 0 {w} {h}", m, ex)) + grava(f"{pasta}/{nome}-cor.svg", svg(f"0 0 {w} {h}", cor, ex))


def moldura(nome, tinta, fundo, w=7, semente=1, dupla=False):
    """Moldura de nove partes (border-image): borda entalhada à mão, sem repetir a emenda."""
    g = Gravura(semente)
    g.traco("M10 10 L110 10 L110 110 L10 110Z", w)
    if dupla:
        g.traco("M19 19 L101 19 L101 101 L19 101Z", 2.4)
    f = f'<path fill="{fundo}" d="M10 10H110V110H10z"/>' if fundo else ""
    return grava(f"ui/{nome}.svg", svg("0 0 120 120", f + g.matriz_svg("", tinta), ' width="120" height="120"'))


def carimbo(nome, tinta, semente):
    """Bloco cheio de tinta, com beirada de madeira e falhas: os botões principais."""
    g = Gravura(semente).massa("M8 8 L112 8 L112 112 L8 112Z", 1.8)
    return grava(f"ui/{nome}.svg", svg("0 0 120 120", g.matriz_svg("", tinta), ' width="120" height="120"'))


def beira(nome, areia, chao, mar=MAR):
    """A beira da praia, em ladrilho de 600: o rodapé da lição é a areia onde o mar termina."""
    import math
    y = lambda x: 17 + 6 * math.sin(x / 600 * 2 * math.pi) + 3.4 * math.sin(x / 600 * 6 * math.pi + 1)
    linha = lambda dy: "M" + "L".join(f"{x} {y(x) + dy:.1f}" for x in range(-20, 621, 10))
    g = Gravura(61, .8)
    g.cor(linha(0) + "L620 60 L-20 60Z", areia, .0).cor(linha(13) + "L620 60 L-20 60Z", chao, .0)
    g.traco(linha(0), 5.4).traco(linha(-9), 2.2, .3)
    g.corte.append(__import__("shapely.geometry", fromlist=["box"]).box(-40, -9, 640, 2))
    # a espuma entre as duas linhas cobre o que passa por baixo: o texto some na água, não atravessado pelo traço
    agua = caminho(__import__("shapely.geometry", fromlist=["Polygon"]).Polygon([(x, max(0, y(x) - 9)) for x in range(-20, 621, 10)] + [(620, 30), (-20, 30)]))
    return grava(f"ui/{nome}.svg", svg("0 0 600 44", f'<path fill="{mar}" d="{agua}"/>' + g.cor_svg(0, 0) + g.matriz_svg(), ' width="600" height="44"'))


def etiqueta(nome, fundo, semente, w=5, cheia=False):
    """Etiqueta de ponta para os marcos da rota (nove partes, a ponta fica na fatia da direita)."""
    d = "M8 8 L166 8 L190 40 L166 72 L8 72Z"
    g = Gravura(semente).cor(d, fundo).traco(d, w)
    return grava(f"ui/{nome}.svg", svg("0 0 198 80", g.cor_svg(0, 0) + g.matriz_svg(), ' width="198" height="80"'))


def pecas():
    """As peças de cena da interface: água da poça, corda do varal, mourão, bandeirinhas e rosa dos ventos."""
    import math
    P = "M20 62 C40 40 120 30 200 34 C290 30 370 42 392 64 C372 92 280 100 200 98 C120 100 40 90 20 62Z"
    g = Gravura(62).cor(P, MAR).cor("M70 66 C120 50 280 50 340 66 C290 84 120 84 70 66Z", "#5f97b0")
    g.traco("M22 60 C44 42 90 34 140 34M260 33 C330 34 376 46 390 62M60 88 C120 100 190 99 230 99M280 96 C320 93 350 88 368 80", 4.4, .5)
    ondas(g, 62, 60, 360, 66, .9)
    ondas(g, 84, 90, 330, 66, .9, 20)
    grava("ui/poca.svg", svg("0 0 412 112", g.cor_svg(2, 2) + g.matriz_svg()))
    g = Gravura(63).traco("M-4 6 C70 34 230 34 304 6", 5.2)
    for k in range(3, 38):
        t = k / 40
        x, y = -4 + 308 * t, 6 + 4 * 21 * t * (1 - t)
        g.goiva(f"M{x - 2:.1f} {y - 3:.1f} l4 6", 1.6, .2)
    grava("ui/corda.svg", svg("0 0 300 40", g.matriz_svg(), ' preserveAspectRatio="none"'))
    g = Gravura(64).cor(ret(9, 6, 14, 176), "#d2943a").traco(ret(9, 6, 14, 176), 5).entalhar(ret(11, 10, 10, 160), 90, 5, 2, 26)
    g.traco("M7 20 H25M7 27 H25", 4).traco("M-4 172 C6 164 26 164 38 172M0 184 C10 178 24 178 34 184", 3.4, .4)
    grava("ui/mourao.svg", svg("-6 0 46 190", g.cor_svg(2, 1) + g.matriz_svg()))
    # bandeirinhas: dois mourões, a corda que cede e as bandeiras penduradas nela
    g = Gravura(65)
    for x in (24, 936):
        g.cor(ret(x - 9, 8, 18, 320), "#d2943a").traco(ret(x - 9, 8, 18, 320), 6).entalhar(ret(x - 6, 12, 12, 300), 90, 6, 2.4, 30)
        g.traco(f"M{x - 12} 26 H{x + 12}M{x - 12} 34 H{x + 12}", 5)
    for x in (24, 936):
        g.traco(f"M{x - 30} 322 C{x - 14} 312 {x + 14} 312 {x + 30} 322M{x - 40} 308 C{x - 30} 303 {x - 22} 303 {x - 14} 306", 4, .4)
    corda = lambda x: 30 + 4 * 24 * ((x - 24) / 912) * (1 - (x - 24) / 912)
    tons = [URUCUM, SOL, "#6ea38a", PAPEL]
    for k in range(13):
        x = 62 + k * 65
        y0, y1 = corda(x), corda(x + 48)
        d = f"M{x} {y0:.0f} L{x + 48} {y1:.0f} L{x + 46} {y1 + 62:.0f} L{x + 24} {(y0 + y1) / 2 + 42:.0f} L{x + 2} {y0 + 62:.0f}Z"
        g.cor(d, tons[k % 4]).traco(d, 4.6)
        cx, cy = x + 24, (y0 + y1) / 2 + 20
        g.massa([elipse(cx, cy, 7), f"M{cx} {cy - 10} l9 10 l-9 10 l-9 -10Z", f"M{cx - 10} {cy - 3} h20 v5 h-20Z M{cx - 10} {cy + 6} h20 v5 h-20Z", f"M{cx} {cy - 11} l4 8 l9 1 l-7 6 l2 9 l-8 -5 l-8 5 l2 -9 l-7 -6 l9 -1Z"][k % 4], .4)
    g.traco("M" + "L".join(f"{x} {corda(x):.1f}" for x in range(24, 937, 12)), 5.6)
    grava("ui/bandeirolas.svg", svg("0 0 960 330", g.cor_svg(3, 2) + g.matriz_svg()))
    g = Gravura(66)
    g.traco(elipse(120, 120, 108), 5).traco(elipse(120, 120, 98), 2.4)
    for k in range(32):
        a = k * math.pi / 16
        r0 = 84 if k % 4 == 0 else 90
        g.traco(f"M{120 + r0 * math.cos(a):.1f} {120 + r0 * math.sin(a):.1f}L{120 + 97 * math.cos(a):.1f} {120 + 97 * math.sin(a):.1f}", 2.4)
    for k in range(4):  # pontas colaterais e cardeais, metade tinta e metade papel
        for base, r, l, tom in ((math.pi / 4, 62, 15, "#6ea38a"), (0, 86, 20, URUCUM)):
            a = base + k * math.pi / 2
            q = lambda r_, b: f"{120 + r_ * math.cos(b):.1f} {120 + r_ * math.sin(b):.1f}"
            g.cor(f"M120 120L{q(l * 1.4, a - math.pi / 4)}L{q(r, a)}Z", tom).cor(f"M120 120L{q(l * 1.4, a + math.pi / 4)}L{q(r, a)}Z", "#fbf5e8")
            g.traco(f"M120 120L{q(l * 1.4, a - math.pi / 4)}L{q(r, a)}L{q(l * 1.4, a + math.pi / 4)}Z", 3.6).traco(f"M120 120L{q(r, a)}", 3)
    grava("ui/rosa.svg", svg("0 0 240 240", f'<path fill="#fbf5e8" d="{elipse(120, 120, 108)}"/>' + g.cor_svg(2, 1) + g.matriz_svg()))


def noite():
    """O Mar Alto: ilhas com recorte de papel."""
    total = 0
    for nome, f in mar_alto.ILHAS.items():
        g = f().falhar(.4)
        total += chapas("cenas", nome, g, 560, 420)
        total += grava(f"cenas/{nome}-papel.svg", svg("0 0 560 420", f'<path fill="{PAPEL}" d="{caminho(mar_alto.recorte(g))}"/>'))
    A = mar_alto
    for nome, w, h, resto in (("ceu-d", 1200, 440, ((930, 150), (560, 130, .92), 62, 352, 341, (500, 14))), ("ceu-m", 390, 470, ((312, 92), (338, 292, .6), 38, 408, 342, (286, 14)))):
        g = A.ceu(w, h, *resto)
        total += grava(f"mar-alto/{nome}.svg", svg(f"0 0 {w} {h}", f'<rect width="{w}" height="{h}" fill="{A.CEU}"/>' + g.cor_svg(0, 0)))
    total += grava("mar-alto/agua.svg", svg("0 0 480 360", A.agua().cor_svg(0, 0), ' width="480" height="360"'))
    for nome, vb in (("baleia", "20 30 380 360"), ("garrafa", "10 34 330 140"), ("cardume", "0 0 300 124")):
        g = getattr(A, nome)()
        total += grava(f"mar-alto/{nome}.svg", svg(vb, f'<path fill="{PAPEL}" d="{caminho(A.recorte(g, 7))}"/>' + g.cor_svg(3, 2) + g.matriz_svg()))
    total += grava("mar-alto/placa.svg", svg("0 0 242 82", A.placa().cor_svg(0, 0) + A.placa().matriz_svg(), ' width="242" height="82"'))
    g = A.borda()
    total += grava("mar-alto/borda.svg", svg("0 0 600 70", g.cor_svg(0, 0) + g.matriz_svg(), ' width="600" height="70"'))
    for nome, areia, chao in (("beira-noite", AREIA, "#f3ead6"), ("beira-noite-ok", "#9dbf97", "#cfdcc0"), ("beira-noite-nao", "#e0a184", "#f3d3bd"), ("beira-noite-tinta", AREIA, TINTA)):
        beira(nome, areia, chao, A.NOITE)
    return total


def main():
    total = 0
    for i, (nome, f) in enumerate(CENAS):
        g = f()
        g.falhar(.5)
        total += chapas("cenas", nome, g, 560, 420)
    for nome, f in todas().items():
        total += chapas("cenas", nome, f(), 560, 420)
    total += noite()
    pecas()
    beira("beira", AREIA, "#f3ead6")
    beira("beira-ok", "#9dbf97", "#cfdcc0")
    beira("beira-nao", "#e0a184", "#f3d3bd")
    beira("beira-tinta", AREIA, TINTA)
    etiqueta("etiqueta", "#fbf5e8", 81)
    etiqueta("etiqueta-sol", SOL, 82)
    etiqueta("etiqueta-papel", "#e6dabb", 83, 3)
    carimbo("bloco-palha", "#efe3c6", 12)
    carimbo("bloco-areia", AREIA, 10)
    carimbo("bloco-sol", SOL, 11)
    for k in range(10):
        g, rota = mapa.faixa_d(k)
        total += chapas("mapa", f"d{k + 1:02d}", g, 1200, mapa.D["h"], rota, tira=True)
        g, rota = mapa.faixa_m(k)
        total += chapas("mapa", f"m{k + 1:02d}", g, 390, mapa.M["h"], rota, tira=True)
        g, rota = mapa.faixa_m(k, True)
        total += chapas("mapa", f"f{k + 1:02d}", g, 390, mapa.F["h"], rota, tira=True)
    for cel in (False, True):
        g, rota, w, h = mapa.abertura(cel)
        total += chapas("mapa", "abertura-m" if cel else "abertura-d", g, w, h, rota)
    for q, f in BICHOS.items():
        vb, corpo = f()
        grava(f"bichos/{q}.svg", svg(vb, corpo.replace('class="palpebra"', 'class="palpebra" opacity="0"')))
    # o cabo torneado dos carimbos de madeira
    P = "M8 3 C16 -1 28 -1 36 3 C42 9 38 15 30 17 L30 30 L14 30 L14 17 C6 15 2 9 8 3Z"
    g = Gravura(78, .5).cor(P, "#dba553", .3).traco(P, 4)
    grava("ui/cabo.svg", svg("-2 -3 48 33", g.cor_svg(0, 0) + g.matriz_svg(), ' preserveAspectRatio="none"'))
    g = Gravura(77)
    g.cor("M10 40 C60 14 150 8 230 20 C280 26 300 34 312 44 C250 58 80 60 10 40Z", AREIA)
    g.traco("M8 42 C60 16 150 8 230 20 C280 26 302 34 314 44", 5)
    g.massa("M8 42 C80 54 250 54 314 44 C290 62 220 70 160 70 C90 70 30 60 8 42Z", 1.6)
    grava("ui/ilhota.svg", svg("0 0 322 76", g.cor_svg(2, 2) + g.matriz_svg()))
    moldura("moldura", TINTA, None, 7, 1)
    moldura("moldura-dupla", TINTA, None, 7, 2, True)
    moldura("moldura-fina", TINTA, None, 4.4, 3)
    moldura("moldura-urucum", "#a23a26", None, 7, 4)
    moldura("moldura-mata", "#2f6b4f", None, 7, 5)
    carimbo("bloco-tinta", TINTA, 6)
    carimbo("bloco-urucum", "#a23a26", 7)
    carimbo("bloco-papel", "#fbf5e8", 8)
    carimbo("bloco-mata", "#2f6b4f", 9)
    # água entalhada para o fundo das lições (ladrilho)
    g = Gravura(70)
    for x, y in [(14, 34), (92, 34), (170, 34), (52, 78), (130, 78), (208 - 4, 78)]:
        mapa.onda(g, x, y, .9)
    grava("ui/agua.svg", svg("0 0 240 88", f'<rect width="240" height="88" fill="{MAR}"/>' + g.matriz_svg("", "#5f97b0"), ' width="240" height="88"'))
    icones.gerar(grava, svg)
    print("arte:", total // 1024, "KB em cenas e mapa")


if __name__ == "__main__":
    main()
