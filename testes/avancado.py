#!/usr/bin/env python3
"""Confere as missões avançadas (o Mar Alto) no Python desta máquina, em português e em inglês: a solução oficial e as
soluções alternativas passam; o código inicial e cada erro conhecido falham, e o erro cai no teste que o explica.
Precisa de shapely, pyproj, geopandas e networkx.

  python3 testes/avancado.py            # todas as missões
  python3 testes/avancado.py a03 a08    # só estas        -v mostra a saída de cada solução
"""
import json
import os
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(RAIZ / "ferramentas"), str(RAIZ / "js" / "python")]


def pedido(ex, k, codigo, antes=""):
    return json.dumps({"pacotes": ex.get("pacotes", []), "arquivos": ex.get("arquivos", {}).get(k, {}), "junta": antes, "antes": ex.get("antes", {}).get(k, ""), "codigo": codigo,
                       "provas": ex.get("provas", {}).get(k, ""), "verifica": [v["teste"] for v in ex["verifica"][k]]})


def uma(mid):
    import gerar_avancado
    import preludio
    from avancado_alternativas import CERTAS, ERRADAS, USA
    gerar_avancado.montar_curso()
    m = next(x for x in gerar_avancado.carregar() if x["id"] == mid)
    ruins, n, pior = [], 0, 0
    sol = {ex["id"]: ex for ex in m["exercicios"]}
    for ex in m["exercicios"]:
        if ex["tipo"] != "codigo":
            continue
        for k in ("pt", "en"):
            antes = "".join(sol[i]["solucao"][k] + "\n\n" for i in ex.get("junta", []))

            def rodar(c, antes=antes):
                nonlocal n, pior
                n += 1
                with tempfile.TemporaryDirectory() as d:
                    os.chdir(d)
                    t = time.time()
                    r = json.loads(preludio._rodar(pedido(ex, k, c, antes)))
                    pior = max(pior, time.time() - t)
                    os.chdir(RAIZ)
                return r
            for nome, c, a in [("a solução", ex["solucao"][k], antes), *((f"a alternativa {i}", c[k], c["antes"][k] + "\n\n" if "antes" in c else antes) for i, c in enumerate(ex.get("_outras", []), 1))]:
                r = rodar(c, a)
                if not r["ok"] or r["verifica"] != -1:
                    ruins.append(f"{ex['id']} {k}: {nome} não passa: {r['erro'] or ex['verifica'][k][r['verifica']]['fb']} {r.get('quebra', '')} {r.get('nota', '')}\n{r['saida']}")
                elif "-v" in sys.argv and nome == "a solução":
                    print(f"--- {ex['id']} {k}\n{r['saida']}")
            if k == "pt":  # escritas sem olhar a oficial, só em português
                for i, c in enumerate(CERTAS.get(ex["id"], []), 1):
                    r = rodar((sol[USA[ex["id"]]]["solucao"][k] + "\n" if ex["id"] in USA else "") + c)
                    if r["verifica"] != -1:
                        ruins.append(f"{ex['id']}: a solução de fora {i} devia passar: {r['erro'] or ex['verifica'][k][r['verifica']]['fb']} {r.get('quebra', '')} {r.get('nota', '')}")
                for i, (c, frase) in enumerate(ERRADAS.get(ex["id"], []), 1):
                    r = rodar(c)
                    fb = "passou" if r["verifica"] == -1 else ex["verifica"][k][r["verifica"]]["fb"] if r["ok"] else str(r["erro"])
                    if r["verifica"] == -1 or frase not in fb:
                        ruins.append(f"{ex['id']}: o erro de fora {i} devia falar de '{frase}' e veio: {fb}")
            r = rodar(ex["base"][k])
            if not r["ok"] and "não estava" not in str(r["erro"]):
                ruins.append(f"{ex['id']} {k}: o código inicial nem roda: {r['erro']}")
            if r["ok"] and r["verifica"] == -1:
                ruins.append(f"{ex['id']} {k}: o código inicial já passa, sem a pessoa fazer nada")
            for i, (c, quer) in enumerate(ex.get("_erradas", []), 1):
                r = rodar(c[k])
                veio = r["verifica"] if r["ok"] else r["erro"]["tipo"]
                if veio != quer:
                    ruins.append(f"{ex['id']} {k}: o erro conhecido {i} devia cair em {quer} e caiu em {veio} {r.get('quebra', '')} {r.get('nota', '')}")
    print(f"{mid}: {n} execuções, a mais longa em {pior:.1f} s")
    if ruins:
        sys.exit("\n".join(ruins))


def main():
    if "--uma" in sys.argv:
        return uma(sys.argv[2])
    ids = [a for a in sys.argv[1:] if a.startswith("a")] or [p.stem for p in sorted((RAIZ / "ferramentas/avancado").glob("a[0-9][0-9].py"))]
    v = ["-v"] if "-v" in sys.argv else []
    with ThreadPoolExecutor(min(3, os.cpu_count() or 2)) as ex:
        rs = list(ex.map(lambda i: subprocess.run([sys.executable, __file__, "--uma", i, *v], capture_output=True, text=True), ids))
    for r in rs:
        print(r.stdout, r.stderr, sep="", end="")
    sys.exit(any(r.returncode for r in rs))


if __name__ == "__main__":
    main()
