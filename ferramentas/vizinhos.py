#!/usr/bin/env python3
"""Prepara fontes/vizinhos-contorno.json: a terra em volta do Brasil (Natural Earth, 1:50 milhões, domínio público), para
o país não aparecer como ilha nos mapas. Precisa de shapely; o resultado fica no repositório.

  python3 ferramentas/vizinhos.py ne_50m_admin_0_countries.geojson
"""
import json
import sys
from pathlib import Path

from shapely.geometry import Polygon, box, shape
from shapely.ops import unary_union

FONTES = Path(__file__).resolve().parent / "fontes"


def main():
    j = json.load(open(sys.argv[1], encoding="utf-8"))
    brasil = Polygon(json.loads((FONTES / "brasil-contorno.json").read_text())).buffer(0)
    folha = box(-95, -60, 20, 32)
    terra = unary_union([shape(f["geometry"]).intersection(folha) for f in j["features"] if f["properties"]["ADM0_A3"] != "BRA"]).simplify(.15)
    # o contorno do Brasil no jogo é mais simples que o dos vizinhos: fecha as frestas da fronteira, sem engordar a costa
    fronteira = terra.buffer(.9).intersection(brasil.buffer(.9))
    terra = unary_union([terra, fronteira.intersection(unary_union([terra, brasil]).buffer(.45).buffer(-.45)), brasil])
    # fecha o estuário do Prata, que na escala do jogo virava um risco solto na beira do mapa
    terra = terra.buffer(.8).buffer(-.8)
    aneis = [[[round(x, 2), round(y, 2)] for x, y in p.exterior.coords[:-1]] for p in getattr(terra, "geoms", [terra]) if p.area > .4]
    (FONTES / "vizinhos-contorno.json").write_text(json.dumps(aneis, separators=(",", ":")) + "\n")
    print(len(aneis), "terras,", sum(map(len, aneis)), "pontos")


main()
