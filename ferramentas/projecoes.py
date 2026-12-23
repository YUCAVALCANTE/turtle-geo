#!/usr/bin/env python3
"""Prepara fontes/projecoes.json: o Brasil e a Groenlândia (Natural Earth, 1:50 milhões) em três projeções, já em metros,
para a bancada do Mundo 4. Precisa de shapely e pyproj; o resultado fica no repositório.

  python3 ferramentas/projecoes.py ne_50m_admin_0_countries.geojson
"""
import json
import sys
from pathlib import Path

from pyproj import Geod, Transformer
from shapely import affinity
from shapely.geometry import shape
from shapely import transform

PROJ = {"mercator": "EPSG:3857", "equivalente": "+proj=cea +lat_ts=0 +datum=WGS84", "graus": None}


def main():
    j = json.load(open(sys.argv[1], encoding="utf-8"))
    pais = {f["properties"]["ADM0_A3"]: shape(f["geometry"]) for f in j["features"] if f["properties"]["ADM0_A3"] in ("BRA", "GRL")}
    fora = {}
    for nome, crs in PROJ.items():
        fora[nome] = {}
        for k, g in pais.items():
            g = max(getattr(g, "geoms", [g]), key=lambda p: p.area)
            real = abs(Geod(ellps="WGS84").geometry_area_perimeter(g)[0]) / 1e12
            q = transform(g, Transformer.from_crs("EPSG:4326", crs, always_xy=True).transform, interleaved=False) if crs else affinity.scale(g, 111320, 111320, origin=(0, 0))
            area = q.area / 1e12
            q = q.simplify(45000 if nome != "mercator" else 90000)
            fora[nome][k] = {"area": round(area, 2), "real": round(real, 2), "anel": [[round(x), round(y)] for x, y in q.exterior.coords[:-1]]}
            print(nome, k, fora[nome][k]["area"], fora[nome][k]["real"], len(fora[nome][k]["anel"]))
    Path(__file__).with_name("fontes").joinpath("projecoes.json").write_text(json.dumps(fora, separators=(",", ":")) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
