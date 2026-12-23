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
    CASCO = "M-104 -92 C-96 -134 -40 -154 20 -152 C80 -150 122 -124 124 -92 C126 -76 118 -66 104 -64 L-90 -64 C-104 -68 -108 -82 -104 -96Z"
    PLASTRAO = "M-90 -64 L104 -64 C96 -52 60 -46 10 -46 C-40 -46 -80 -52 -90 -64Z"
    CABECA = "M-90 -98 C-110 -114 -144 -121 -168 -113 C-184 -107 -196 -95 -201 -84 C-192 -68 -168 -59 -140 -59 C-118 -61 -100 -70 -88 -80Z"
    NAD_F = "M-66 -78 C-90 -56 -130 -32 -176 -10 C-190 -4 -194 4 -184 6 C-140 2 -94 -16 -44 -56"
    NAD_T = "M90 -72 C112 -60 136 -48 160 -46 C168 -46 168 -39 160 -37 C132 -33 104 -40 84 -56Z"
    NAD_L = "M-44 -138 C-32 -186 -6 -212 30 -227 C39 -229 41 -222 34 -216 C14 -196 2 -172 -4 -142Z"
    longe = Gravura(3).cor(NAD_L, "#5d8f7a").traco(NAD_L, 6.5)
    longe.traco("M-30 -158 C-16 -184 4 -203 24 -215M-20 -156C-8 -178 8 -194 20 -203", 3.4, .6)
    corpo = Gravura(5).cor(CASCO, "#d2943a").cor(PLASTRAO, AREIA).traco(CASCO, 7.5).traco(PLASTRAO, 5)
    corpo.traco("M-86 -119 C-40 -138 40 -140 108 -116", 5).traco("M-100 -80 C-40 -86 40 -86 120 -78", 4.6)
    for x0, x1, y in [(-52, -44, -138), (-9, -4, -147), (32, 36, -147), (72, 75, -139)]:
        corpo.traco(f"M{x0} {y} L{x1} -131", 5)
    for x0, x1 in [(-50, -60), (-3, -8), (46, 44), (90, 92)]:
        corpo.traco(f"M{x0} -133 L{x1} -83", 5)
    for x in range(-84, 118, 18):
        corpo.traco(f"M{x} -82 l-2 16", 3.6)
    # sombra em hachura na base das placas e raios de goiva saindo do alto de cada uma, como no casco da espécie
    corpo.hachura("M-92 -98 C-40 -104 40 -104 114 -96 L116 -84 C40 -90 -40 -90 -96 -86Z", 66, 7, 2.8, 11, falha=.03)
    luz = []
    for x, y in [(-32, -139), (10, -141), (52, -136), (-84, -106), (-36, -112), (14, -114), (62, -111), (98, -102)]:
        luz.append(f"M{x} {y}q9 -9 18 0M{x + 3} {y + 7}q6 -6 12 0")
    claro = Gravura(9)
    for d in luz:
        claro.traco(d, 3.4, .8)
    tras = Gravura(7).cor(NAD_T, MATA).traco(NAD_T, 5.4).traco("M104 -56 C120 -48 136 -44 150 -43", 3, .7)
    frente = Gravura(8).cor(NAD_F, MATA).traco(NAD_F, 6.6)
    for x, y in [(-90, -46), (-112, -34), (-134, -24), (-156, -14), (-98, -58), (-120, -44)]:
        frente.massa(f"M{x} {y} l11 -5 l3 9Z", .5)
    cab = Gravura(11).cor(CABECA, MATA).traco(CABECA, 6.4).traco("M-199 -82 C-190 -76 -178 -73 -162 -76", 3.8, .4)
    for x, y in [(-142, -97), (-125, -91), (-134, -77), (-117, -76), (-108, -92)]:
        cab.traco(f"M{x} {y} l8 -6 l8 6 l-8 6Z", 2.8)
    cab.massa("M-150 -110 l10 -4 l8 3 l-9 5Z", .4).massa("M-134 -112 l9 -2 l6 4 l-8 3Z", .4)
    return ("-210 -240 390 256", '<g class="bicho turtle"><g class="nada">' + parte("nad-longe", longe) + parte("nad-tras", tras) + parte("casco", corpo)
            + f'<path fill="{PAPEL}" d="{__import__("gravar").caminho(claro.chapa())}"/>' + parte("nad-frente", frente)
            + f'<g class="cabeca">{cab.cor_svg()}{cab.matriz_svg()}{olho(-160, -92, 8)}</g></g></g>')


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
