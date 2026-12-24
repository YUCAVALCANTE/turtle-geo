#!/usr/bin/env python3
"""Grava conteudo/ a partir dos mundos escritos em ferramentas/mundos/ (não precisa de nenhuma biblioteca).

  python3 ferramentas/gerar_conteudo.py             # regrava
  python3 ferramentas/gerar_conteudo.py --conferir  # falha se algo estiver desatualizado (CI)
"""
import importlib
import json
import random
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from mundos.lugares import TERRA  # noqa: E402

RAIZ = AQUI.parent
DEST = RAIZ / "conteudo" / "jogo"
MODULOS = [importlib.import_module(f"mundos.m{n:02d}") for n in range(1, 11) if (AQUI / "mundos" / f"m{n:02d}.py").exists()]


def embaralhar_respostas(licoes):
    """Nos mundos a resposta certa é escrita primeiro; aqui ela ganha um lugar sorteado, igual em toda geração.

    Cada bloco de três perguntas usa uma vez cada lugar (A, B, C), e o mesmo lugar nunca aparece três vezes seguidas.
    """
    sorte = random.Random("turtle-geo")
    fila = []
    for u in licoes:
        for ex in u["exercicios"]:
            if ex["tipo"] != "escolha":
                continue
            if not fila:
                fila = [0, 1, 2]
                sorte.shuffle(fila)
            certa = next(o for o in ex["opcoes"] if o["ok"])
            outras = [o for o in ex["opcoes"] if not o["ok"]]
            outras.insert(fila.pop(), certa)
            ex["opcoes"] = outras


def conferir_padrao(licoes):
    """A resposta certa não pode ser adivinhada pelo lugar nem pelo tamanho do texto."""
    perguntas = [ex for u in licoes for ex in u["exercicios"] if ex["tipo"] == "escolha"]
    lugares = [next(i for i, o in enumerate(ex["opcoes"]) if o["ok"]) for ex in perguntas]
    for lugar in range(3):
        assert lugares.count(lugar) <= 0.4 * len(perguntas), f"resposta certa demais no lugar {'ABC'[lugar]}: {lugares.count(lugar)} de {len(perguntas)}"
    for k in ("pt", "en"):
        longas = 0
        for ex in perguntas:
            certa = next(len(o["texto"][k]) for o in ex["opcoes"] if o["ok"])
            outra = max(len(o["texto"][k]) for o in ex["opcoes"] if not o["ok"])
            longas += certa > outra
            assert certa <= max(1.6 * outra, outra + 15), (ex["id"], k, f"resposta certa longa demais: {certa} letras contra {outra}")
        assert longas <= 0.4 * len(perguntas), f"resposta certa é a mais longa em {longas} de {len(perguntas)} perguntas ({k})"


def montar():
    mundos, licoes = [], []
    for m in MODULOS:
        no = m.MUNDO["numero"]
        ids = []
        for i, u in enumerate([*m.LICOES, m.DESAFIO], 1):
            u = {"id": f"m{no}-{'missao' if i > len(m.LICOES) else i}", "mundo": no, "tipo": "desafio" if i > len(m.LICOES) else "licao", **u}
            u.pop("seo", None)
            if (RAIZ / "img" / "cenas" / f"{u['id']}-cor.svg").exists():
                u["figura"] = u["id"]
            for k, ex in enumerate(u["exercicios"], 1):
                ex["id"] = f"{u['id']}.{k}"
            ids.append(u["id"])
            licoes.append(u)
        mundos.append({**m.MUNDO, "jogavel": True, "licoes": ids[:-1], "desafio": ids[-1]})
    embaralhar_respostas(licoes)
    return mundos, licoes


def bilingue(o, onde):
    """Todo texto {pt, en} precisa dos dois lados preenchidos."""
    if isinstance(o, dict):
        if set(o) == {"pt", "en"}:
            assert bool(o["pt"]) == bool(o["en"]), (onde, o)
            return
        for k, v in o.items():
            bilingue(v, f"{onde}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            bilingue(v, f"{onde}[{i}]")


def conferir_conteudo(licoes):
    for u in licoes:
        bilingue(u, u["id"])
        for ex in u["exercicios"]:
            assert len(ex["pistas"]) == 3, (ex["id"], "pistas")
            if ex["tipo"] == "escolha":
                assert sum(o["ok"] for o in ex["opcoes"]) == 1, ex["id"]
            if ex["tipo"] == "codigo":
                for k in ("pt", "en"):
                    assert "«" not in ex["base"][k] + ex["solucao"][k], ex["id"]
                    assert "___" not in ex["solucao"][k], ex["id"]
                assert ex["verifica"]["pt"], ex["id"]


def bases():
    br = json.loads((AQUI / "fontes" / "brasil-contorno.json").read_text())
    pol = lambda anel, papel="terra": [{"papel": papel, "feicoes": [{"g": {"type": "Polygon", "coordinates": [[*anel, anel[0]]]}}]}]
    viz = json.loads((AQUI / "fontes" / "vizinhos-contorno.json").read_text())
    return {"brasil": [*(c for anel in viz for c in pol(anel, "vizinho")), *pol(br)], "enseada": pol(TERRA)}


def main():
    conferir = "--conferir" in sys.argv
    mundos, licoes = montar()
    conferir_conteudo(licoes)
    conferir_padrao(licoes)
    enxuto = lambda d: json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "\n"
    arqs = {DEST / "mundos.json": enxuto({"versao": 1, "mundos": mundos, "bases": bases()})}
    for m in mundos:
        arqs[DEST / f"mundo-{m['numero']}.json"] = json.dumps([u for u in licoes if u["mundo"] == m["numero"]], ensure_ascii=False, indent=1) + "\n"
    ruins = []
    for p, txt in arqs.items():
        if conferir:
            if not p.exists() or p.read_text(encoding="utf-8") != txt:
                ruins.append(str(p.relative_to(RAIZ)))
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(txt, encoding="utf-8")
    esq = RAIZ / "supabase" / "esquema.sql"
    if conferir and f"'licoes', 'concluida', {len(licoes)})" not in esq.read_text(encoding="utf-8"):
        ruins.append(f"supabase/esquema.sql: o mínimo do certificado deve ser {len(licoes)}")
    if ruins:
        sys.exit("Conteúdo desatualizado (rode python3 ferramentas/gerar_conteudo.py):\n  " + "\n  ".join(ruins))
    print("conteúdo em dia" if conferir else f"{len(mundos)} mundos, {len(licoes)} lições e missões, {sum(len(u['exercicios']) for u in licoes)} exercícios")


if __name__ == "__main__":
    main()
