"""Peças do nível avançado, o Mar Alto. Usa as mesmas peças dos mundos (ferramentas/base.py), mais o exercício de
escrever uma função inteira, com casos de teste escondidos, soluções alternativas e erros conhecidos (só para o CI)."""
import re

import base
from base import P, banca, cam, cod, codigo, csv, escolha, forma, geojson, ideia, numero, op, ponto  # noqa: F401

# nomes que só aparecem aqui; os mundos 01 a 10 continuam com o glossário deles
base.GLOSSARIO.update(__import__("json").loads((base.FONTES.parent / "avancado" / "glossario.json").read_text(encoding="utf-8")))

GP, PJ, NP, NX = ("geopandas",), ("pyproj",), ("numpy",), ("networkx",)


def ex(titulo, texto, trecho, quem=None, **mais):
    """Cartão com exemplo resolvido: o trecho vem do mesmo código em português, traduzido pelo glossário."""
    return ideia(titulo, texto, quem, trecho=cod(trecho), **mais)


def troca(sol, *pares):
    """Uma variação da solução oficial, trocando pedaços do código."""
    for a, b in pares:
        assert a in sol, f"trecho não existe na solução: {a}"
        sol = sol.replace(a, b)
    return sol


def escreva(nome, pergunta, base_, solucao, verifica, pistas, certo, provas="", erradas=(), outras=(), **mais):
    """A pessoa escreve a função `nome`. erradas: [(pares de troca ou código, número do teste que deve falhar)]; outras: soluções
    diferentes que também precisam passar. As duas listas não vão para o jogo: testes/avancado.py lê daqui."""
    v = [(f'callable(globals().get("{nome}"))', f"Falta a função `{nome}`. Mantenha o nome e os parâmetros do enunciado.", f"The function `{base._nome(nome)}` is missing. Keep the name and parameters given in the task."), *verifica]
    e = codigo(pergunta, base_, solucao, v, pistas, certo, **mais)
    if provas:
        e["provas"] = cod(provas)
    fonte = lambda x: cod(x if isinstance(x, str) else troca(solucao, *x))
    e["_erradas"] = [(fonte(c), n) for c, n in erradas]
    e["_outras"] = [fonte(c) for c in outras]
    return e


def missao(titulo, minutos, mundo, resumo, cartoes, exercicios, diario, quem="turtle", **mais):
    return {"titulo": P(*titulo), "minutos": minutos, "mundo": mundo, "resumo": P(*resumo), "quem": quem, "cartoes": cartoes, "exercicios": exercicios, "diario": P(*diario), **mais}
