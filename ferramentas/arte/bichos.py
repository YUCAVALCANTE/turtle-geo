"""Os três bichos do Turtle.geo, na mesma xilogravura da ementa: Turtle (tartaruga-verde, Chelonia mydas),
Siri (maria-farinha, Ocypode quadrata) e Dona Iara (peixe-boi-marinho, Trichechus manatus).
Cada parte que se mexe é uma chapa separada, para nadar, piscar e reagir sem redesenhar nada."""
from gravar import AREIA, FOLHA, MATA, PAPEL, SOL, TINTA, URUCUM, Gravura, elipse


def parte(classe, g, dx=4, dy=3):
    return f'<g class="{classe}">{g.cor_svg(dx, dy)}{g.matriz_svg()}</g>'


def olho(x, y, r):
    return (f'<g class="olho"><circle cx="{x}" cy="{y}" r="{r}" fill="{PAPEL}" stroke="{TINTA}" stroke-width="{r * .42:.1f}"/>'
            f'<circle class="pupila" cx="{x - r * .15:.1f}" cy="{y}" r="{r * .55:.1f}" fill="{TINTA}"/>'
            f'<path class="palpebra" d="M{x - r * 1.1:.1f} {y}a{r * 1.1:.1f} {r * 1.1:.1f} 0 0 1 {r * 2.2:.1f} 0z" fill="{TINTA}"/></g>')


def turtle():
    """Nadadeiras e pescoço nascem DEBAIXO do casco: a chapa do casco é a última e cobre as raízes, como no animal.
    Escudos da espécie: vertebrais em zigue-zague no alto, quatro costais grandes no lado e os marginais na beira."""
    CASCO = "M-108 -86 C-104 -118 -64 -146 -6 -154 C54 -158 106 -132 130 -96 C138 -84 136 -72 122 -68 C60 -60 -40 -60 -92 -66 C-106 -68 -110 -76 -108 -86Z"
    PLASTRAO = "M-88 -72 L112 -72 C104 -52 62 -42 10 -42 C-42 -42 -78 -50 -88 -72Z"
    CABECA = "M-60 -116 C-84 -114 -100 -118 -120 -126 C-144 -135 -172 -130 -187 -114 C-196 -105 -202 -95 -199 -86 C-196 -79 -188 -76 -178 -73 C-158 -68 -140 -70 -122 -74 C-104 -76 -84 -66 -56 -64Z"
    NAD_F = "M-92 -88 C-118 -70 -136 -44 -140 -14 C-142 4 -136 20 -124 27 C-117 30 -113 24 -112 16 C-109 -2 -100 -18 -84 -30 C-66 -42 -44 -50 -22 -56 L-24 -92Z"
    NAD_T = "M78 -92 C104 -82 138 -66 162 -44 C170 -36 164 -27 152 -28 C124 -30 98 -40 78 -54Z"
    RABO = "M112 -86 C126 -84 142 -80 154 -72 C140 -70 124 -68 110 -70Z"
    NAD_L = "M-52 -134 C-46 -176 -24 -208 12 -230 C22 -236 27 -228 22 -220 C8 -198 2 -170 0 -138Z"
    longe = Gravura(3).cor(NAD_L, "#5d8f7a").traco(NAD_L, 6.2)
    longe.entalhar("M-40 -146 C-36 -176 -14 -204 12 -222 C2 -200 -6 -176 -8 -146Z", 112, 9, 3, 16).traco("M-32 -158 C-24 -180 -10 -198 6 -211", 3, .7)
    tras = Gravura(7).cor(RABO, "#5d8f7a").traco(RABO, 4.4).cor(NAD_T, MATA).traco(NAD_T, 5.6)
    tras.traco("M104 -64 C122 -56 138 -47 152 -37M100 -52 C116 -45 130 -40 142 -36", 2.8, .7)
    barriga = Gravura(6).cor(PLASTRAO, AREIA).traco(PLASTRAO, 5.4)
    barriga.traco("M-34 -60 L-30 -45M16 -60 L17 -44M64 -60 L58 -47", 3.4)
    frente = Gravura(8).cor(NAD_F, MATA).traco(NAD_F, 6.8)
    # escamas grandes na beirada da frente da nadadeira e miúdas para dentro
    for x, y, t in [(-125, -44, 1.1), (-130, -22, 1), (-129, -2, .9), (-114, -62, 1.05), (-108, -40, .8), (-114, -20, .75), (-92, -52, .8), (-74, -60, .75), (-99, -70, .8), (-121, 14, .7)]:
        frente.massa(f"M{x - 6 * t} {y} l{5 * t} {-6 * t} l{7 * t} {2 * t} l{1 * t} {7 * t} l{-7 * t} {4 * t}Z", .4)
    cab = Gravura(11).cor(CABECA, MATA).cor("M-199 -88 C-184 -86 -166 -84 -152 -78 C-136 -76 -120 -76 -100 -72 L-56 -64 L-60 -72 L-110 -80 L-160 -90Z", "#cfd9b4").traco(CABECA, 6.4)
    # bico: a boca da tartaruga-verde é reta e cai no canto
    cab.traco("M-199 -90 C-188 -90 -172 -90 -160 -84 C-155 -82 -152 -81 -148 -80", 3.6, .3).traco("M-194 -101 l5 2", 3)
    for d in ["M-176 -121 L-160 -127 L-148 -124 L-154 -115 L-170 -114Z", "M-143 -124 L-128 -125 L-118 -119 L-128 -112 L-143 -114Z", "M-184 -112 L-178 -117 L-174 -110 L-180 -105Z",
              "M-139 -107 L-127 -106 L-124 -97 L-134 -93 L-143 -99Z", "M-120 -108 L-109 -105 L-107 -96 L-118 -95Z", "M-119 -90 L-108 -89 L-106 -82 L-117 -82Z"]:
        cab.massa(d, .5)
    cab.traco("M-98 -110 C-94 -100 -94 -90 -98 -80M-88 -108 C-84 -98 -84 -88 -88 -76", 3, .7)
    corpo = Gravura(5).cor(CASCO, "#d2943a").traco(CASCO, 7.6)
    corpo.traco("M-104 -86 C-60 -80 60 -80 131 -88", 4.6)
    for x in range(-88, 126, 21):
        corpo.traco(f"M{x} -82 l{(x - 10) * .03:.1f} 16", 3.4)
    zig = [(-96, -106), (-62, -122), (-40, -115), (-14, -131), (12, -120), (38, -131), (64, -117), (88, -120), (112, -106)]
    corpo.traco("M" + " L".join(f"{x} {y}" for x, y in zig), 4.6)
    for (x, y), (x1, y1) in zip(zig[2::2], [(-46, -82), (12, -81), (72, -83)]):
        corpo.traco(f"M{x} {y} L{x1} {y1}", 4.8)
    for (x, y), (x1, y1) in zip(zig[1::2], [(-55, -138), (-10, -152), (38, -151), (84, -136)]):
        corpo.traco(f"M{x} {y} L{x1} {y1}", 4.4)
    # raios que saem do alto de cada escudo, marca da espécie
    raios = Gravura(9)
    for cx, cy, y1, xs in [(-66, -113, -88, (-88, -76, -64, -56)), (-14, -121, -88, (-34, -22, -10, 2)), (39, -121, -88, (20, 32, 46, 60)), (92, -111, -90, (80, 92, 104, 114))]:
        for x in xs:
            corpo.traco(f"M{cx + (x - cx) * .3:.0f} {cy + 7} L{x} {y1}", 3, .9)
    for cx, cy in [(-34, -138), (13, -143), (62, -138)]:
        raios.traco(f"M{cx - 9} {cy + 4} q9 -9 18 -2M{cx - 4} {cy + 9} q6 -6 11 -2", 2.8, .8)
    corpo.hachura("M-100 -78 C-40 -72 60 -72 128 -80 L122 -70 C60 -63 -40 -63 -92 -68Z", 78, 7, 2.4, 9, falha=.05)
    claro = f'<path fill="{PAPEL}" d="{__import__("gravar").caminho(raios.chapa())}"/>'
    return ("-214 -242 396 276", '<g class="bicho turtle"><g class="nada">' + parte("nad-longe", longe) + parte("nad-tras", tras) + parte("barriga", barriga)
            + parte("nad-frente", frente) + f'<g class="cabeca">{cab.cor_svg()}{cab.matriz_svg()}{olho(-160, -103, 8)}</g>' + parte("casco", corpo) + claro + "</g></g>")


def siri():
    CORPO = "M-58 -82 C-60 -104 -44 -114 0 -114 C44 -114 60 -104 58 -82 C54 -58 34 -46 0 -46 C-34 -46 -54 -58 -58 -82Z"
    G1 = "M-54 -84 C-84 -92 -108 -114 -104 -140 C-100 -158 -78 -164 -64 -152 C-60 -148 -62 -144 -68 -142 C-76 -140 -82 -134 -80 -126 C-72 -132 -62 -134 -56 -128 C-52 -124 -56 -120 -62 -118 C-70 -114 -66 -104 -46 -96Z"
    G2 = "M54 -84 C74 -92 90 -106 90 -124 C89 -136 76 -140 67 -133 C64 -130 66 -127 70 -126 C75 -124 77 -120 75 -115 C70 -118 63 -118 60 -113 C58 -110 62 -108 66 -106 C68 -102 60 -98 48 -94Z"
    pernas = Gravura(21)
    # quatro pares de pernas finas: sobem do corpo até o joelho e descem em ponta, abertas em leque
    for sx in (-1, 1):
        for i, (qx, qy, jx, jy, px, py) in enumerate([(50, -88, 88, -112, 132, -62), (52, -78, 92, -88, 128, -32), (48, -66, 82, -66, 108, -10), (38, -56, 62, -46, 78, 0)]):
            pernas.traco(f"M{sx * qx} {qy} L{sx * jx} {jy}", 8.6 - i * .4)
            pernas.massa(f"M{sx * (jx - 4)} {jy - 3} L{sx * (jx + 4)} {jy - 2} L{sx * px} {py} L{sx * (jx - 5)} {jy + 5}Z", .5)
    corpo = Gravura(22).cor(CORPO, AREIA).traco(CORPO, 6.6)
    corpo.hachura("M-44 -70 C-20 -60 20 -60 44 -70 L30 -50 L-30 -50Z", 74, 7, 2.8, 11, falha=.03)
    corpo.traco("M-20 -88 C-22 -80 -20 -74 -14 -70M20 -88 C22 -80 20 -74 14 -70", 3.4, .7)
    for x, y in [(-38, -92), (-32, -82), (36, -92), (30, -82), (-6, -104), (8, -104)]:
        corpo.massa(elipse(x, y, 2.2), .2)
    g1 = Gravura(23).cor(G1, "#e3a560").traco(G1, 6).traco("M-94 -138 l10 4M-92 -124 l9 3M-84 -110 l9 0", 3.2, .6)
    g2 = Gravura(24).cor(G2, "#e3a560").traco(G2, 5.2).traco("M84 -118 l-6 2M78 -106 l-7 0", 2.8, .6)
    hast = Gravura(25).traco("M-17 -110 L-23 -146M17 -110 L23 -146", 6.4)
    return ("-150 -178 300 182", '<g class="bicho siri">' + parte("pernas", pernas) + parte("garra-g", g1) + parte("garra-p", g2) + parte("corpo", corpo)
            + f'<g class="cabeca">{hast.matriz_svg()}{olho(-24, -156, 11)}{olho(24, -156, 11)}</g></g>')


def iara():
    CORPO = "M-150 -84 C-152 -118 -120 -137 -70 -139 C0 -141 80 -128 130 -106 C146 -99 158 -92 160 -82 C150 -68 110 -61 60 -58 C0 -55 -80 -53 -120 -58 C-140 -62 -150 -70 -150 -84Z"
    BARRIGA = "M-140 -70 C-80 -62 40 -62 150 -82 C110 -64 40 -58 -40 -56 C-90 -56 -130 -60 -140 -70Z"
    CAUDA = "M146 -100 C172 -124 214 -127 234 -106 C243 -92 236 -68 214 -62 C190 -56 166 -64 146 -74Z"
    NAD = "M-92 -72 C-102 -52 -116 -36 -132 -27 C-139 -22 -134 -15 -125 -17 C-102 -25 -82 -42 -68 -64Z"
    FOC = "M-146 -98 C-164 -98 -174 -89 -172 -78 C-170 -67 -158 -62 -142 -65Z"
    cauda = Gravura(31).cor(CAUDA, "#8a9aa8").traco(CAUDA, 6)
    for i in range(4):
        cauda.traco(f"M{172 + i * 13} -103 C{175 + i * 13} -92 {175 + i * 13} -80 {172 + i * 13} -70", 3, .7)
    corpo = Gravura(32).cor(CORPO, "#9aaab6").cor(BARRIGA, "#c8d2da").traco(CORPO, 6.6)
    for x in range(-46, 134, 20):
        corpo.traco(f"M{x} {-127 + max(0, x) * .1:.0f} C{x + 5} -116 {x + 5} -104 {x} -94", 3, .8)
    corpo.hachura("M-110 -80 C-40 -72 60 -72 134 -88 L124 -76 C60 -64 -40 -62 -110 -68Z", 70, 8, 2.6, 10, falha=.05)
    corpo.traco("M-98 -122 C-92 -110 -92 -98 -98 -88", 3, .8)
    nad = Gravura(33).cor(NAD, "#7a8a98").traco(NAD, 5.4).traco("M-131 -26 l-3 5M-124 -21 l-2 5M-117 -22 l-1 5", 2.6)
    cab = Gravura(34).cor(FOC, "#b0bcc6").traco("M-146 -98 C-164 -98 -174 -89 -172 -78 C-170 -67 -158 -62 -142 -65", 5.4)
    cab.traco("M-170 -76 C-160 -72 -150 -73 -142 -78", 3.2, .4).traco("M-170 -84 l-13 -4M-171 -79 l-13 2M-168 -73 l-11 6M-150 -96 l3 5", 2.2, .3)
    for x, y in [(-163, -88), (-157, -83), (-164, -80), (-155, -91)]:
        cab.massa(elipse(x, y, 1.6), .1)
    return ("-192 -152 440 144", '<g class="bicho iara"><g class="nada">' + parte("cauda", cauda) + parte("corpo", corpo) + parte("nad-frente", nad)
            + f'<g class="cabeca">{cab.cor_svg()}{cab.matriz_svg()}{olho(-128, -105, 6)}</g></g></g>')


BICHOS = {"turtle": turtle, "siri": siri, "iara": iara}
if __name__ == "__main__":
    for k, f in BICHOS.items():
        vb, s = f()
        open(f"/tmp/t/{k}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{s.replace("class=" + chr(34) + "palpebra", "opacity=" + chr(34) + "0" + chr(34) + " class=" + chr(34) + "palpebra")}</svg>')
        print(k, len(s))
