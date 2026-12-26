#!/usr/bin/env python3
"""Gera index.html (o jogo, no endereço raiz) e 404.html, com a arte dos bichos e os ícones embutidos.

  python3 ferramentas/gerar_pagina.py             # regrava
  python3 ferramentas/gerar_pagina.py --conferir  # falha se estiver desatualizado (CI)
"""
import html
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
URL = "https://yucavalcante.com/turtle-geo/"
VERSAO = "2"
TITULO = "Curso de geoprocessamento com Python grátis · Turtle.geo"
DESC = "Aprenda geoprocessamento com Python de graça e jogando: coordenadas, projeções, Shapely, GeoPandas, mapas temáticos, rotas e satélite. 10 mundos, direto no navegador."
OG_ALT = "Tartaruga-verde em xilogravura de cordel nadando diante da costa, com o nome Turtle.geo."
SUPABASE = "https://mssudkzjvzbbdnlwnxso.supabase.co"
CSP = (f"default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data: https://*.goatcounter.com; font-src 'self'; worker-src 'self'; "
       f"connect-src 'self' {SUPABASE} https://*.goatcounter.com; manifest-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'")
e = lambda s: html.escape(s, quote=True)


def cabeca(titulo, desc, url, raiz="", tipo="website", extra=""):
    return f"""<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#f3ead6">
<meta name="color-scheme" content="light">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="pt-BR" href="{url}">
<link rel="icon" href="{raiz}img/icone.svg" type="image/svg+xml">
<link rel="icon" href="{raiz}img/favicon-48.png" sizes="48x48" type="image/png">
<link rel="apple-touch-icon" href="{raiz}img/apple-touch-icon.png">
<link rel="manifest" href="{raiz}manifest.webmanifest">
<meta property="og:type" content="{tipo}">
<meta property="og:site_name" content="Code Fauna">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{URL}img/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(OG_ALT)}">
<meta name="twitter:card" content="summary_large_image">
{extra}"""


def mundos():
    return json.loads((RAIZ / "conteudo/jogo/mundos.json").read_text(encoding="utf-8"))["mundos"]


def avancado():
    return json.loads((RAIZ / "conteudo/avancado/indice.json").read_text(encoding="utf-8"))


def json_ld():
    av = avancado()["missoes"]
    minutos = sum(m["minutos"] for m in av)
    d = {"@context": "https://schema.org", "@type": "Course", "name": TITULO, "description": DESC, "url": URL, "inLanguage": ["pt-BR", "en"], "isAccessibleForFree": True,
         "educationalLevel": "Intermediário", "coursePrerequisites": "Noções de Python: variáveis, listas, funções e condições",
         "teaches": ["Geoprocessamento", "Python", "GeoPandas", "Shapely", "Sistemas de referência de coordenadas", "Projeções cartográficas", "Junção espacial", "Mapas temáticos", "Análise de redes", "Sensoriamento remoto"],
         "image": URL + "img/og.png", "provider": {"@type": "Organization", "name": "Code Fauna", "url": "https://yucavalcante.com/code-fauna/"},
         "author": {"@type": "Person", "name": "Yury Cavalcante", "url": "https://yucavalcante.com/"}, "offers": {"@type": "Offer", "price": 0, "priceCurrency": "BRL", "category": "Free"},
         "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "courseWorkload": "PT11H"}, "license": "https://creativecommons.org/licenses/by-nc-sa/4.0/",
         # o nível avançado é opcional e fica fora do certificado: a duração dele não entra na do curso
         "hasPart": {"@type": "LearningResource", "name": "O Mar Alto: nível avançado", "description": f"{len(av)} casos reais resolvidos em Python, opcionais e fora do certificado.", "url": URL + "#/mar-alto",
                     "learningResourceType": "Projeto prático", "educationalLevel": "Avançado", "timeRequired": f"PT{minutos}M", "isAccessibleForFree": True, "inLanguage": ["pt-BR", "en"], "teaches": [m["titulo"]["pt"] for m in av]},
         "syllabusSections": [{"@type": "Syllabus", "name": f"Mundo {m['numero']}: {m['titulo']['pt']}", "description": m["competencia"]["pt"]} for m in mundos()]}
    return json.dumps(d, ensure_ascii=False, separators=(",", ":"))


def simbolos():
    s = (RAIZ / "img/ui/icones.svg").read_text(encoding="utf-8").strip()
    s = s.replace('symbol id="', 'symbol id="i-')
    return re.sub(r"^<svg[^>]*>", '<svg class="simbolos" width="0" height="0" aria-hidden="true" focusable="false">', s)


def bichos():
    return "\n".join(f'<template id="tpl-{q}">{(RAIZ / f"img/bichos/{q}.svg").read_text(encoding="utf-8").strip()}</template>' for q in ("turtle", "siri", "iara"))


def pagina():
    ms = "".join(f"<li><b>{e(m['titulo']['pt'])}</b>: {e(m['competencia']['pt'])}.</li>" for m in mundos())
    pre = '<link rel="preload" href="fontes/alfa-slab-one-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="preload" href="fontes/source-sans-3-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>'
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
{cabeca(TITULO, DESC, URL, extra=pre)}
<link rel="stylesheet" href="css/jogo.css?v={VERSAO}">
<link rel="modulepreload" href="js/jogo/app.js">
<script type="application/ld+json">{json_ld()}</script>
</head>
<body>
<!-- Gerado por ferramentas/gerar_pagina.py. Não edite à mão. -->
<a class="pular" href="#app">Pular para o conteúdo / Skip to content</a>
<header id="topo" class="topo"></header>
<main id="app" tabindex="-1">
  <div class="envelope vazio">
    <h1>Turtle.geo: curso de geoprocessamento com Python, grátis</h1>
    <p>{e(DESC)}</p>
    <ol>{ms}</ol>
    <p><b>Nível avançado, opcional:</b> {len(avancado()["missoes"])} casos para resolver escrevendo código, fora do certificado.</p>
    <p><a href="ementa/">Ementa completa</a> · <a href="aulas/">Aulas abertas</a> · <a href="/code-fauna/">Todos os jogos da Code Fauna</a></p>
    <noscript><p><b>O jogo precisa de JavaScript.</b> A ementa e as aulas abertas funcionam sem ele.</p></noscript>
  </div>
</main>
<div id="anuncio" class="visualmente-oculto" role="status" aria-live="polite"></div>
{simbolos()}
{bichos()}
<script type="module" src="js/jogo/app.js"></script>
<script src="/code-fauna/js/medicao.js" defer></script>
</body>
</html>
"""


def pagina_404():
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
{cabeca("Fora do mapa · Turtle.geo", "Esta página não existe no Turtle.geo.", URL, "/turtle-geo/").replace('<meta name="description"', '<meta name="robots" content="noindex"><meta name="description"', 1)}
<link rel="stylesheet" href="/turtle-geo/css/jogo.css?v={VERSAO}">
</head>
<body>
<header class="topo"><div class="envelope topo-linha"><a class="voltar-cf" href="/code-fauna/" aria-label="Voltar para a Code Fauna"><span aria-hidden="true">&lt;</span><span class="vt" aria-hidden="true"> Code Fauna</span></a><a class="marca" href="/turtle-geo/">Turtle<b>.geo</b></a></div></header>
<main class="envelope pagina">
  <img src="/turtle-geo/img/bichos/turtle.svg" alt="" width="390" height="256">
  <h1>Fora do mapa</h1>
  <p class="lead">Este endereço não existe. Talvez a latitude e a longitude estejam trocadas.</p>
  <p class="lead" lang="en">This address does not exist. Maybe latitude and longitude got swapped.</p>
  <p><a class="btn primario" href="/turtle-geo/">Voltar ao jogo / Back to the game</a></p>
</main>
<script src="/code-fauna/js/medicao.js" defer></script>
</body>
</html>
"""


def main():
    ruins = []
    for nome, txt in {"index.html": pagina(), "404.html": pagina_404()}.items():
        p = RAIZ / nome
        if "--conferir" in sys.argv:
            if not p.exists() or p.read_text(encoding="utf-8") != txt:
                ruins.append(nome)
        else:
            p.write_text(txt, encoding="utf-8")
    if ruins:
        sys.exit("Desatualizado (rode python3 ferramentas/gerar_pagina.py): " + ", ".join(ruins))
    print("página em dia" if "--conferir" in sys.argv else "index.html e 404.html gravados")


if __name__ == "__main__":
    main()
