#!/usr/bin/env python3
"""Gera as aulas abertas do Turtle.geo: aulas/<slug>/index.html, uma por lição (as missões ficam só no jogo), e o índice aulas/.

Cada página é estática, legível sem JavaScript e indexável: a ideia da lição, as palavras, um exemplo resolvido, a regra do
caderno e o convite para praticar no jogo. O texto vem de conteudo/jogo/ e os títulos de busca de ferramentas/aulas_seo.py.

    python3 ferramentas/gerar_aulas.py             # grava aulas/ e imprime as URLs para o sitemap do site
    python3 ferramentas/gerar_aulas.py --conferir  # falha se alguma página estiver desatualizada (CI)
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aulas_seo import SEO  # noqa: E402
from gerar_pagina import RAIZ, URL, cabeca, e, mundos  # noqa: E402

JOGO = RAIZ / "conteudo/jogo"


def rico(s):
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", e(s))
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)


def paragrafos(txt, lg="pt", recuo="      "):
    return "\n".join(f"{recuo}<p>{rico(p[lg])}</p>" for p in (txt if isinstance(txt, list) else [txt]))


def codigo(txt, rot="Código Python"):
    return f'      <pre class="codigo" tabindex="0" role="region" aria-label="{rot}"><code>{e(txt)}</code></pre>'


def tabela(d):
    def cel(x):
        return rico(x["pt"] if isinstance(x, dict) else x)
    cab = "".join(f'<th scope="col">{cel(c)}</th>' for c in d.get("colunas", []))
    return ('      <div class="rolagem" tabindex="0" role="region" aria-label="Tabela"><table>' + (f"<thead><tr>{cab}</tr></thead>" if cab else "")
            + "<tbody>" + "".join("<tr>" + "".join(f"<td>{cel(c)}</td>" for c in l) + "</tr>" for l in d.get("linhas", [])) + "</tbody></table></div>")


def carregar():
    saida = []
    for m in mundos():
        for d in json.loads((JOGO / f"mundo-{m['numero']}.json").read_text(encoding="utf-8")):
            if d["id"] in m["licoes"]:
                saida.append((m, d))
    return saida


def json_ld(d):
    slug, titulo, desc = SEO[d["id"]]
    url = f"{URL}aulas/{slug}/"
    dado = [{"@context": "https://schema.org", "@type": "LearningResource", "name": titulo, "description": desc, "url": url, "inLanguage": "pt-BR", "isAccessibleForFree": True,
             "learningResourceType": ["Lesson", "Game"], "educationalLevel": "Intermediário", "teaches": [c["termo"]["termo"]["pt"] for c in d["cartoes"] if c.get("termo")] or [d["titulo"]["pt"]],
             "image": URL + "img/og.png", "license": "https://creativecommons.org/licenses/by-nc-sa/4.0/",
             "isPartOf": {"@type": "Course", "name": "Curso de geoprocessamento com Python grátis · Turtle.geo", "url": URL, "provider": {"@type": "Organization", "name": "Code Fauna", "url": "https://yucavalcante.com/code-fauna/"}}},
            {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Code Fauna", "item": "https://yucavalcante.com/code-fauna/"},
                {"@type": "ListItem", "position": 2, "name": "Turtle.geo", "item": URL},
                {"@type": "ListItem", "position": 3, "name": titulo.split(":")[0], "item": url}]}]
    return '<script type="application/ld+json">' + json.dumps(dado, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>"


def exemplo(d):
    """Um exercício do jogo já resolvido: a missão com código, quando há; senão a primeira pergunta com explicação."""
    ex = next((x for x in d["exercicios"] if x["tipo"] == "codigo"), None)
    if ex:
        return "\n".join([paragrafos(ex["pergunta"]), codigo(ex["solucao"]["pt"], "Solução em Python"), f'      <p class="conclusao">{rico(ex["certo"]["pt"])}</p>'])
    ex = next(x for x in d["exercicios"] if x["tipo"] in ("escolha", "numero"))
    r = next(o["texto"]["pt"] for o in ex["opcoes"] if o.get("ok")) if ex["tipo"] == "escolha" else str(ex["valor"]).replace(".", ",") + (" " + (ex["unidade"]["pt"] if isinstance(ex["unidade"], dict) else ex["unidade"]) if ex.get("unidade") else "")
    fb = next((o["fb"]["pt"] for o in ex.get("opcoes", []) if o.get("ok") and o.get("fb")), None) or ex["explicacao"]["pt"]
    return "\n".join([paragrafos(ex["pergunta"]), f"      <p><strong>Resposta:</strong> {rico(r)}</p>", f'      <p class="conclusao">{rico(fb)}</p>'])


def topo(raiz, jogar, texto):
    return f"""<a class="pular" href="#aula">Pular para o conteúdo</a>
<header class="topo"><div class="topo-in">
  <a class="voltar-cf" href="/code-fauna/" aria-label="Voltar para a Code Fauna"><span aria-hidden="true">&lt;<span class="vt"> Code Fauna</span></span></a>
  <a class="marca" href="{raiz}"><img src="{raiz}img/marca.svg" alt="" width="36" height="36"><span>Turtle<b>.geo</b></span></a>
  <a class="btn" href="{jogar}">{texto}</a>
</div></header>"""


RODAPE = """<footer class="rodape">
  <p>Turtle.geo faz parte da <a href="/code-fauna/">Code Fauna</a>: jogos educacionais gratuitos e open source. Conteúdo sob CC BY-NC-SA 4.0.</p>
  <p><a href="/code-fauna/privacidade/">Privacidade</a> · <a href="/code-fauna/termos/">Termos de uso</a> · <a href="https://github.com/YUCAVALCANTE/turtle-geo">Código no GitHub</a></p>
</footer>
<script src="/code-fauna/js/medicao.js" defer></script>"""


def html_pagina(titulo, desc, url, raiz, corpo, extra="", tipo="article"):
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
{cabeca(titulo, desc, url, raiz, tipo)}<link rel="stylesheet" href="{raiz}css/aula.css?v=1">
{extra}
</head>
<body>
<!-- Gerado por ferramentas/gerar_aulas.py. Não edite à mão. -->
{corpo}
{RODAPE}
</body>
</html>
"""


def cena(d, m, raiz):
    f = d.get("figura") or m["lugar"]
    return (f'<div class="cena" aria-hidden="true"><img src="{raiz}img/cenas/{f}-cor.svg" alt="" width="560" height="420">'
            f'<img class="matriz" src="{raiz}img/cenas/{f}-matriz.svg" alt="" width="560" height="420"></div>')


def pagina(m, d, todas):
    slug, titulo, desc = SEO[d["id"]]
    jogar = f'../../#/licao/{d["id"]}'
    ideia = []
    for c in d["cartoes"]:
        if c.get("titulo"):
            ideia.append(f'      <h3>{e(c["titulo"]["pt"])}</h3>')
        ideia.append(paragrafos(c["texto"]))
        if c.get("tabela"):
            ideia.append(tabela(c["tabela"]))
        if c.get("trecho"):
            ideia.append(codigo(c["trecho"]["pt"]))
    termos = "".join(f'<div><dt>{e(c["termo"]["termo"]["pt"])}</dt><dd>{rico(c["termo"]["def"]["pt"])}</dd></div>' for c in d["cartoes"] if c.get("termo"))
    k = next(i for i, (_, x) in enumerate(todas) if x["id"] == d["id"])
    viz = "".join(f'<li>{rot}: <a href="../{SEO[todas[i][1]["id"]][0]}/">{e(SEO[todas[i][1]["id"]][1])}</a></li>' for rot, i in (("Antes", k - 1), ("Depois", k + 1)) if 0 <= i < len(todas))
    nl = "\n"
    corpo = f"""{topo("../../", jogar, "Praticar no jogo")}
<main id="aula" class="folha">
  <nav class="trilha" aria-label="Você está em"><a href="../../">Turtle.geo</a> › <a href="../">Aulas</a> › Mundo {m["numero"]}</nav>
  <div class="abre">
    <div>
      <p class="kicker">Aula grátis · Mundo {m["numero"]} · {e(m["titulo"]["pt"])}</p>
      <h1>{e(titulo)}</h1>
      <p class="lead">{e(desc)}</p>
    </div>
    {cena(d, m, "../../")}
  </div>
  <section aria-labelledby="t-ideia"><h2 id="t-ideia">A ideia</h2>
{nl.join(ideia)}
  </section>
{f'  <section aria-labelledby="t-termos"><h2 id="t-termos">Palavra nova</h2><dl>{termos}</dl></section>{nl}' if termos else ""}  <section aria-labelledby="t-ex"><h2 id="t-ex">Exemplo resolvido</h2>
{exemplo(d)}
  </section>
  <section class="caderno" aria-labelledby="t-cad"><h2 id="t-cad">Para o caderno</h2>
    <p>{rico(d["diario"]["pt"])}</p>
  </section>
  <section aria-labelledby="t-prat"><h2 id="t-prat">Agora, no mapa</h2>
    <p>No jogo, esta lição vira prática: você mexe no mapa, escreve Python de verdade no navegador e vê a camada ser impressa. Grátis, sem instalar nada e com a primeira missão sem conta.</p>
    <p><a class="btn" href="{jogar}">Jogar “{e(d["titulo"]["pt"])}”</a></p>
  </section>
  <details lang="en"><summary>In English: {e(d["titulo"]["en"])}</summary>
{nl.join(paragrafos(c["texto"], "en") for c in d["cartoes"])}
    <p>{rico(d["diario"]["en"])}</p>
    <p><a href="../../?lang=en#/licao/{d["id"]}">Practise it in the game</a></p>
  </details>
  <nav class="vizinhas" aria-label="Outras aulas"><ul>{viz}<li><a href="../">Todas as 40 aulas</a></li></ul></nav>
</main>"""
    return html_pagina(f"{titulo} · Turtle.geo", desc, f"{URL}aulas/{slug}/", "../../", corpo, json_ld(d))


def indice(todas):
    blocos = []
    for m in mundos():
        itens = "".join(f'<li><a href="{SEO[d["id"]][0]}/">{e(SEO[d["id"]][1])}</a></li>' for x, d in todas if x["numero"] == m["numero"])
        blocos.append(f'  <section class="mundo" aria-labelledby="m{m["numero"]}">{cena({}, m, "../")}<div><h2 id="m{m["numero"]}"><small>Mundo {m["numero"]}</small> {e(m["titulo"]["pt"])}</h2><ul>{itens}</ul></div></section>')
    corpo = f"""{topo("../", "../", "Jogar")}
<main id="aula" class="folha">
  <h1>40 aulas grátis de geoprocessamento com Python</h1>
  <p class="lead">Cada aula é uma lição do jogo escrita para ler: a ideia, um exemplo resolvido em Python e a regra para o caderno.</p>
{chr(10).join(blocos)}
</main>"""
    return html_pagina("Aulas grátis de geoprocessamento com Python · Turtle.geo", "40 aulas curtas e gratuitas de geoprocessamento com Python: coordenadas, projeções, Shapely, GeoPandas, mapas temáticos, NetworkX e NDVI.", f"{URL}aulas/", "../", corpo, tipo="website")


def arquivos():
    todas = carregar()
    assert {d["id"] for _, d in todas} == set(SEO), "aulas_seo.py não bate com as lições"
    assert len({s[0] for s in SEO.values()}) == len(SEO), "slug repetido"
    saida = {RAIZ / "aulas" / SEO[d["id"]][0] / "index.html": pagina(m, d, todas) for m, d in todas}
    saida[RAIZ / "aulas/index.html"] = indice(todas)
    return saida


def main():
    ruins = []
    for p, txt in arquivos().items():
        if "--conferir" in sys.argv:
            if not p.exists() or p.read_text(encoding="utf-8") != txt:
                ruins.append(str(p.relative_to(RAIZ)))
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(txt, encoding="utf-8")
    if ruins:
        sys.exit("aulas desatualizadas (rode python3 ferramentas/gerar_aulas.py):\n  " + "\n  ".join(ruins))
    if "--conferir" in sys.argv:
        print("aulas em dia")
    else:
        print("URLs para o sitemap do site:", URL, URL + "ementa/", URL + "aulas/", *(f"{URL}aulas/{s[0]}/" for s in SEO.values()), sep="\n  ")


if __name__ == "__main__":
    main()
