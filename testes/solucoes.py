#!/usr/bin/env python3
"""Roda no Python desta máquina a solução de cada missão de código, em português e em inglês, com as mesmas verificações
do navegador, e confere que o código inicial (com lacunas) não passa. Precisa de shapely, pyproj, geopandas e networkx.

  python3 testes/solucoes.py            # todos os mundos
  python3 testes/solucoes.py 04 06      # só estes
"""
import json
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def um_lote(caminho):
    """Um processo por mundo: cada um roda as próprias missões numa pasta temporária."""
    sys.path.insert(0, str(RAIZ / "js" / "python"))
    import preludio
    ruins, feitas = [], 0
    for u in json.loads(Path(caminho).read_text(encoding="utf-8")):
        for ex in u["exercicios"]:
            if ex["tipo"] != "codigo":
                continue
            for k in ("pt", "en"):
                with tempfile.TemporaryDirectory() as d:
                    os.chdir(d)
                    pedido = lambda c: json.dumps({"pacotes": ex.get("pacotes", []), "arquivos": ex.get("arquivos", {}).get(k, {}), "antes": ex.get("antes", {}).get(k, ""), "codigo": c,
                                                   "verifica": [v["teste"] for v in ex["verifica"][k]]})
                    r = json.loads(preludio._rodar(pedido(ex["solucao"][k])))
                    feitas += 1
                    if not r["ok"] or r["verifica"] != -1:
                        ruins.append(f"{ex['id']} {k}: a solução não passa: {r['erro'] or ex['verifica'][k][r['verifica']]} {r.get('falha', '')}\n{r['saida']}")
                    elif "-v" in sys.argv:
                        print(f"--- {ex['id']} {k}\n{r['saida']}")
                    b = json.loads(preludio._rodar(pedido(ex["base"][k])))
                    if b["ok"] and b["verifica"] == -1:
                        ruins.append(f"{ex['id']} {k}: o código inicial já passa, sem a pessoa fazer nada")
                    os.chdir(RAIZ)
    print(f"{Path(caminho).stem}: {feitas} soluções")
    if ruins:
        sys.exit("\n".join(ruins))


def projeto():
    """O projeto final aceita mais de uma resposta: cada estado com o UTM dele passa, e um CRS que mede errado não passa."""
    sys.path.insert(0, str(RAIZ / "js" / "python"))
    import preludio
    u = next(x for x in json.loads((RAIZ / "conteudo/jogo/mundo-10.json").read_text(encoding="utf-8")) if x.get("projeto"))
    ex = next(x for x in u["exercicios"] if x.get("exporta"))
    for sigla, km, epsg, passa in [("RN", 100, 31985, True), ("SE", 100, 31984, True), ("RJ", 150, 31983, True), ("AC", 300, 31979, True), ("RR", 120, 31974, True),
                                   ("RJ", 100, 3857, False), ("RN", 100, 31982, False), ("RN", 100, 4326, False), ("SE", 5000, 31984, False), ("SP", 100, 31983, False)]:
        cod = ex["base"]["pt"]
        for v in (f'"{sigla}"', str(km), str(epsg), "1000"):
            cod = cod.replace("___", v, 1)
        with tempfile.TemporaryDirectory() as d:
            os.chdir(d)
            r = json.loads(preludio._rodar(json.dumps({"pacotes": ex["pacotes"], "arquivos": ex["arquivos"]["pt"], "codigo": cod, "verifica": [v["teste"] for v in ex["verifica"]["pt"]]})))
            os.chdir(RAIZ)
        assert (r["ok"] and r["verifica"] == -1) == passa, (sigla, km, epsg, r["erro"], r["verifica"], r.get("falha"))
    print("projeto final: 10 variações")


def main():
    if "--lote" in sys.argv:
        return um_lote(sys.argv[2])
    quais = [a for a in sys.argv[1:] if a.isdigit()]
    arqs = [p for p in sorted((RAIZ / "conteudo/jogo").glob("mundo-*.json")) if not quais or p.stem[-2:] in quais]
    v = ["-v"] if "-v" in sys.argv else []
    with ThreadPoolExecutor(os.cpu_count() or 2) as ex:
        rs = list(ex.map(lambda p: subprocess.run([sys.executable, __file__, "--lote", str(p), *v], capture_output=True, text=True), arqs))
    for r in rs:
        print(r.stdout, r.stderr, sep="", end="")
    if not quais or "10" in quais:
        projeto()
    sys.exit(any(r.returncode for r in rs))


if __name__ == "__main__":
    main()
