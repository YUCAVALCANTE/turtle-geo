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
from bichos import BICHOS  # noqa: E402
from cenas import CENAS  # noqa: E402
from gravar import AREIA, MAR, PAPEL, TINTA, URUCUM, Gravura, caminho, ret  # noqa: E402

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


def main():
    total = 0
    for i, (nome, f) in enumerate(CENAS):
        g = f()
        g.falhar(.5)
        total += chapas("cenas", nome, g, 560, 420)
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
