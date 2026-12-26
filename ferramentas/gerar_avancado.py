#!/usr/bin/env python3
"""Grava conteudo/avancado/ (o Mar Alto) a partir de ferramentas/avancado/. Fica fora dos mundos: não entra na ordem das
lições, no percentual, no certificado nem no sorteio das respostas do curso.

  python3 ferramentas/gerar_avancado.py             # regrava
  python3 ferramentas/gerar_avancado.py --conferir  # falha se algo estiver desatualizado (CI)
"""
import importlib
import json
import random
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from gerar_conteudo import bilingue, conferir_conteudo, conferir_padrao, montar as montar_curso  # noqa: E402

RAIZ = AQUI.parent
DEST = RAIZ / "conteudo" / "avancado"
AGUAS = [  # as cinco águas do Mar Alto e as missões de cada uma
    ("a01", "a02", "a03"), ("a04", "a05", "a06"), ("a07", "a08", "a09"), ("a10", "a11"), ("a12", "a13")]
NOMES = [("Águas da Medida", "Waters of Measure"), ("Águas do Encontro", "Waters of Crossing"), ("Águas da Dúvida", "Waters of Doubt"),
         ("Águas do Caminho e do Céu", "Waters of Paths and Sky"), ("Porto de Chegada", "Home Port")]


def carregar():
    """As missões com as listas internas (_erradas, _outras) que só os testes usam."""
    ms = []
    for f in sorted((AQUI / "avancado").glob("a[0-9][0-9].py")):
        m = {"id": f.stem, "tipo": "desafio", **importlib.import_module(f"avancado.{f.stem}").MISSAO}
        if (RAIZ / "img" / "cenas" / f"{f.stem}-cor.svg").exists():
            m["figura"] = f.stem
        for k, ex in enumerate(m["exercicios"], 1):
            ex["id"] = f"{f.stem}.{k}"
        ms.append(m)
    sortear(ms)
    return ms


def sortear(ms):
    """Sorteio próprio do lugar da resposta certa: o do curso não muda quando uma missão nova entra aqui."""
    sorte, fila = random.Random("mar-alto"), []
    for m in ms:
        for ex in m["exercicios"]:
            if ex["tipo"] == "escolha":
                if not fila:
                    fila = [0, 1, 2]
                    sorte.shuffle(fila)
                certa = next(o for o in ex["opcoes"] if o["ok"])
                ex["opcoes"] = [o for o in ex["opcoes"] if not o["ok"]]
                ex["opcoes"].insert(fila.pop(), certa)


def publico(m):
    return {**m, "exercicios": [{k: v for k, v in ex.items() if not k.startswith("_")} for ex in m["exercicios"]]}


def main():
    conferir = "--conferir" in sys.argv
    montar_curso()  # o curso é montado antes, com o glossário dele
    ms = carregar()
    pub = [publico(m) for m in ms]
    conferir_conteudo(pub)
    conferir_padrao(pub)
    ids = [i for a in AGUAS for i in a]
    assert "--parcial" in sys.argv or [m["id"] for m in pub] == ids, "as missões e as águas não batem"
    for m in pub:
        bilingue(m, m["id"])
    indice = {"versao": 1, "aguas": [{"nome": {"pt": a, "en": b}, "missoes": list(i)} for (a, b), i in zip(NOMES, AGUAS)],
              "missoes": [{k: m[k] for k in ("id", "titulo", "resumo", "mundo", "minutos")} | {"exercicios": len(m["exercicios"])} for m in pub]}
    arqs = {DEST / "indice.json": json.dumps(indice, ensure_ascii=False, indent=1) + "\n"}
    for m in pub:
        arqs[DEST / f"{m['id']}.json"] = json.dumps(m, ensure_ascii=False, indent=1) + "\n"
    ruins = []
    for p, txt in arqs.items():
        if conferir:
            if not p.exists() or p.read_text(encoding="utf-8") != txt:
                ruins.append(str(p.relative_to(RAIZ)))
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(txt, encoding="utf-8")
    if ruins:
        sys.exit("Mar Alto desatualizado (rode python3 ferramentas/gerar_avancado.py):\n  " + "\n  ".join(ruins))
    print("Mar Alto em dia" if conferir else f"{len(pub)} missões avançadas, {sum(len(m['exercicios']) for m in pub)} exercícios")


if __name__ == "__main__":
    main()
