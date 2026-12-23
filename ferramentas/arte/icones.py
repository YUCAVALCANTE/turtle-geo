"""Ícones do jogo em xilogravura (nada de emoji): um arquivo de símbolos, img/ui/icones.svg, usado com <use>."""
import math

from gravar import Gravura, elipse, ret


def estrela(cx, cy, r, n=5, f=.45):
    ps = []
    for i in range(n * 2):
        a = -math.pi / 2 + i * math.pi / n
        q = r if i % 2 == 0 else r * f
        ps.append(f"{cx + q * math.cos(a):.1f} {cy + q * math.sin(a):.1f}")
    return "M" + "L".join(ps) + "Z"


def desenhos():
    G = lambda: Gravura(len(d) + 700, .7)
    d = {}
    d["pino"] = G().massa("M32 60 C14 40 10 32 10 24 C10 10 20 4 32 4 C44 4 54 10 54 24 C54 32 50 40 32 60Z", .8).vazar(elipse(32, 24, 8), .4)
    d["certo"] = G().massa("M6 34 L16 24 L27 36 L50 8 L60 16 L28 56Z", .9)
    d["errado"] = G().massa("M10 18 L18 10 L32 24 L46 10 L54 18 L40 32 L54 46 L46 54 L32 40 L18 54 L10 46 L24 32Z", .8)
    d["cadeado"] = G().massa("M12 28 H52 V58 H12Z", .9).traco("M20 30 V20 C20 6 44 6 44 20 V30", 7).vazar("M29 38 h6 v12 h-6Z", .3)
    d["bandeira"] = G().massa("M14 4 H20 V60 H14Z", .6).massa("M20 8 C32 2 40 16 56 8 L52 34 C38 42 32 28 20 34Z", .7).goiva("M24 18 C34 14 40 22 50 18M24 26 C34 22 40 30 48 26", 3.2, .6)
    d["rosa"] = (G().massa("M32 2 L38 26 L62 32 L38 38 L32 62 L26 38 L2 32 L26 26Z", .5).massa("M14 14 L30 26 L26 30Z M50 14 L38 30 L34 26Z M50 50 L34 38 L38 34Z M14 50 L26 34 L30 38Z", .3)
                 .goiva("M32 8 V30M56 32 H34", 3, .7))
    d["livro"] = G().massa("M4 14 C14 8 24 10 31 16 V56 C24 50 14 48 4 52Z M60 14 C50 8 40 10 33 16 V56 C40 50 50 48 60 52Z", .7).goiva("M10 22 C16 19 22 20 26 23M10 31 C16 28 22 29 26 32M10 40 C16 37 22 38 26 41M54 22 C48 19 42 20 38 23M54 31 C48 28 42 29 38 32M54 40 C48 37 42 38 38 41", 3, .4)
    d["baixar"] = G().traco("M32 8 L32 34", 8).massa("M16 28 L48 28 L32 46Z", .5).traco("M12 42 L12 55 L52 55 L52 42", 7)
    d["volta"] = G().traco("M50 22 C42 8 20 8 13 24 C7 42 24 56 40 50 C48 47 52 40 53 34", 7).massa("M56 8 L56 28 L37 25Z", .5)
    d["medalha"] = G().massa("M20 34 L12 62 L24 54 L32 62 L40 54 L52 62 L44 34Z", .6).massa(elipse(32, 24, 21), .8).vazar(estrela(32, 24, 13), .2)
    d["chama"] = G().massa("M32 3 C36 16 52 24 52 42 C52 54 43 61 32 61 C21 61 12 54 12 42 C12 34 17 28 21 22 C22 30 25 32 28 32 C27 20 28 12 32 3Z", .8).vazar("M32 38 C35 44 40 46 40 51 C40 55 36 57 32 57 C28 57 24 55 24 51 C24 46 30 44 32 38Z", .4)
    d["som"] = G().massa("M4 24 H16 L32 10 V54 L16 40 H4Z", .7).traco("M40 22 C46 28 46 36 40 42M48 13 C59 24 59 40 48 51", 5.4)
    d["mudo"] = G().massa("M4 24 H16 L32 10 V54 L16 40 H4Z", .7).traco("M42 24 L58 40M58 24 L42 40", 6)
    d["ajustes"] = G().traco("M8 16 H56M8 32 H56M8 48 H56", 5).massa(elipse(42, 16, 8), .5).massa(elipse(20, 32, 8), .5).massa(elipse(38, 48, 8), .5)
    d["pessoa"] = G().massa(elipse(32, 18, 13), .6).massa("M8 60 C8 40 20 35 32 35 C44 35 56 40 56 60Z", .8)
    d["lupa"] = G().traco(elipse(26, 26, 17), 7).traco("M39 39 L57 57", 9)
    d["lampada"] = G().massa("M32 4 C16 4 8 16 12 28 C14 36 22 38 23 46 H41 C42 38 50 36 52 28 C56 16 48 4 32 4Z", .8).massa("M23 50 H41 V55 H23Z M26 58 H38 V62 H26Z", .3).goiva("M22 16 C24 12 28 10 32 10", 3.6, .4)
    d["rodar"] = G().massa("M14 6 L56 32 L14 58Z", 1)
    d["seta"] = G().massa("M4 25 H36 V10 L60 32 L36 54 V39 H4Z", .9)
    d["camadas"] = G().massa("M32 4 L60 18 L32 32 L4 18Z", .6).traco("M6 30 L32 43 L58 30M6 42 L32 55 L58 42", 5.4)
    d["estrela"] = G().massa(estrela(32, 34, 30), .8)
    d["casa"] = G().massa("M4 32 L32 6 L60 32 L55 38 L32 17 L9 38Z", .7).massa("M12 38 L32 21 L52 38 V60 H38 V44 H26 V60 H12Z", .6)
    d["regua"] = G().massa("M4 22 H60 V44 H4Z", .8).goiva("M12 24 V34M20 24 V30M28 24 V34M36 24 V30M44 24 V34M52 24 V30", 3, .1)
    return d


def gerar(grava, svg):
    s = "".join(f'<symbol id="{k}" viewBox="0 0 64 64">{g.matriz_svg("", "currentColor")}</symbol>' for k, g in desenhos().items())
    grava("ui/icones.svg", f'<svg xmlns="http://www.w3.org/2000/svg">{s}</svg>\n')
