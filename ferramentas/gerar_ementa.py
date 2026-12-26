#!/usr/bin/env python3
"""Gera a ementa do Turtle.geo, ementa/index.html, a partir de ementa/fonte/.

Todo texto vai para o HTML nas duas línguas (atributos data-pt e data-en), com o português já escrito: o conteúdo existe
antes do JavaScript e ementa/site.js só troca o idioma. A arte é a mesma do jogo (img/).

Uso: python3 ferramentas/gerar_ementa.py            (escreve ementa/index.html)
     python3 ferramentas/gerar_ementa.py --conferir (falha se estiver desatualizado)
"""
import html, json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aulas_seo import SEO  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
S = json.loads((RAIZ / "ementa/fonte/ementa.json").read_text(encoding="utf-8"))
MUNDOS = json.loads((RAIZ / "conteudo/jogo/mundos.json").read_text(encoding="utf-8"))["mundos"]
LICOES = {d["id"]: d for m in MUNDOS for d in json.loads((RAIZ / f"conteudo/jogo/mundo-{m['numero']}.json").read_text(encoding="utf-8"))}
AV = json.loads((RAIZ / "conteudo/avancado/indice.json").read_text(encoding="utf-8"))
e = lambda s: html.escape(str(s), quote=False)
a = lambda s: html.escape(str(s), quote=True)
RAIZ_URL = f"https://yucavalcante.com/{S['slug']}/"
URL = RAIZ_URL + "ementa/"
CSP = ("default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data: https://*.goatcounter.com; font-src 'self'; "
       "connect-src 'self' https://*.goatcounter.com; manifest-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'")


def T(txt, tag="span", cls="", attrs=""):
    """Texto bilíngue: txt = {"pt": ..., "en": ...}."""
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}{attrs} data-pt="{a(txt["pt"])}" data-en="{a(txt["en"])}">{e(txt["pt"])}</{tag}>'


def L(pt, en):
    return {"pt": pt, "en": en}


def chapas(nome, cls="cena"):
    return (f'<div class="{cls}" aria-hidden="true"><img src="../img/{nome}-cor.svg" alt="" width="560" height="420" loading="lazy">'
            f'<img class="matriz" src="../img/{nome}-matriz.svg" alt="" width="560" height="420" loading="lazy"></div>')


def bicho(nome):
    return f'<img class="bicho" src="../img/bichos/{nome}.svg" alt="">'


nome, base, suf = S["nome"], S["base"], S["sufixo"]

# ---------- os mundos, ato por ato: cada ato é uma folha do atlas ----------
atos_html = ""
for k, at in enumerate(S["atos"], 1):
    linhas = ""
    for m in (x for x in S["mundos"] if x["ato"] == k):
        j = MUNDOS[m["n"] - 1]
        aulas = "".join(f'<li><a href="../aulas/{SEO[i][0]}/">{T(LICOES[i]["titulo"])}</a></li>' for i in j["licoes"])
        linhas += f'''
        <article class="mundo" id="mundo-{m["n"]:02d}" aria-labelledby="mt-{m["n"]}">
          {chapas("cenas/" + j["lugar"])}
          <div class="mundo-tx">
            <h4 id="mt-{m["n"]}"><small>{T(L(f"Mundo {m['n']:02d}", f"World {m['n']:02d} · {m['nome']}"))}</small>{T(j["titulo"])}</h4>
            {T(m["comp"], "p", "comp")}
            <dl>
              <div><dt>{T(L("Missão", "Mission"))}</dt>{T(m["missao"], "dd")}</div>
              <div><dt>{T(L("Você sai sabendo", "You leave able to"))}</dt>{T(m["sabe"], "dd")}</div>
            </dl>
            <h5>{T(L("Lições, que também dá para ler", "Lessons, also open to read (in Portuguese)"))}</h5>
            <ol class="aulas">{aulas}</ol>
          </div>
        </article>'''
    atos_html += f'''
      <section class="folha ato" aria-labelledby="ato-{k}">
        <header class="ato-cab"><h3 id="ato-{k}"><small>{T(L(f"Ato {k}", f"Act {k}"))}</small>{T(at["nome"])}</h3>{T(at["desc"], "p")}</header>{linhas}
      </section>'''

ciclo_html = "".join(f'<li>{T(c["nome"], "b")}{T(c["desc"])}</li>' for c in S["ciclo"])
md = S["missao_demo"]
demo_html = "".join(f"<div><dt>{T(r)}</dt>{T(md[c], 'dd')}</div>" for r, c in (
    (L("A situação", "The situation"), "cena"), (L("O que você faz", "What you do"), "acao"),
    (L("Como sabe que acertou", "How you know you got it"), "criterio"), (L("E se mudar?", "What if it changes?"), "transferencia")))
BICHO = {"Turtle": "turtle", "Siri": "siri", "Dona Iara": "iara"}
pers_html = "".join(
    f'''
        <li><div class="pers-bicho" aria-hidden="true">{bicho(BICHO[p["nome"]])}</div>
          <h3>{e(p["nome"])}</h3>{T(p["papel"], "p", "papel")}{T(p["desc"], "p")}</li>''' for p in S["personagens"])
rub_regua = "".join(f'<span class="rg p{r["peso"]}"><b>{r["peso"]}</b></span>' for r in S["rubrica"])
rub_html = "".join(f'<div><dt>{T(r["nome"])} · {r["peso"]}</dt>{T(r["ev"], "dd")}</div>' for r in S["rubrica"])
princ_html = "".join(f'<li>{T(p["t"], "b")}{T(p["d"])}</li>' for p in S["principios"])

# ---------- o nível avançado: as treze ilhas, por água ----------
AVM = {m["id"]: m for m in AV["missoes"]}
horas = round(sum(m["minutos"] for m in AV["missoes"]) / 60)
aguas_html = "".join(
    f'<li><h3>{T(w["nome"])}</h3><ul>' + "".join(
        f'<li><div class="ilha-mini" aria-hidden="true">' + "".join(f'<img src="../img/cenas/{i}-{c}.svg" alt="" width="560" height="420" loading="lazy">' for c in ("papel", "cor", "matriz")) +
        f'</div><p>{T(AVM[i]["titulo"], "b")}{T(AVM[i]["resumo"])}<small>{T(L(f"Abre com o Mundo {AVM[i]['mundo']} · {AVM[i]['minutos']} min", f"Opens with World {AVM[i]['mundo']} · {AVM[i]['minutos']} min"))}</small></p></li>' for i in w["missoes"]) + "</ul></li>"
    for w in AV["aguas"])

course = {
    "@context": "https://schema.org", "@type": "Course", "name": S["seo"]["titulo"]["pt"],
    "description": S["seo"]["desc"]["pt"], "url": RAIZ_URL, "inLanguage": ["pt-BR", "en"], "isAccessibleForFree": True,
    "educationalLevel": "Iniciante", "teaches": S["seo"]["ensina"], "image": RAIZ_URL + "img/og.png",
    "provider": {"@type": "Organization", "name": "Code Fauna", "url": "https://yucavalcante.com/code-fauna/"},
    "author": {"@type": "Person", "name": "Yury Cavalcante", "url": "https://yucavalcante.com/"},
    "offers": {"@type": "Offer", "price": 0, "priceCurrency": "BRL", "category": "Free"},
    "syllabusSections": [{"@type": "Syllabus", "name": f"Mundo {m['n']}: {m['nome']}", "description": m["comp"]["pt"]} for m in S["mundos"]],
}

pagina = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<!-- Gerado por ferramentas/gerar_ementa.py a partir de ementa/fonte/. Não edite à mão. -->
<title>{e(S["seo"]["titulo"]["pt"])}</title>
<meta name="description" content="{a(S["seo"]["desc"]["pt"])}">
<meta name="theme-color" content="{S["cores"]["fundo"]}">
<meta name="color-scheme" content="{S.get("esquema", "dark")}">
<link rel="canonical" href="{URL}">
<link rel="alternate" hreflang="pt-BR" href="{URL}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Code Fauna">
<meta property="og:title" content="{a(S["seo"]["titulo"]["pt"])}">
<meta property="og:description" content="{a(S["seo"]["desc"]["pt"])}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{RAIZ_URL}img/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="pt_BR">
<meta property="og:locale:alternate" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../img/icone.svg" type="image/svg+xml">
<link rel="icon" href="../img/favicon-48.png" sizes="48x48" type="image/png">
<link rel="apple-touch-icon" href="../img/apple-touch-icon.png">
<link rel="manifest" href="../manifest.webmanifest">
<link rel="stylesheet" href="../css/aula.css?v={S["versao_css"]}">
<link rel="stylesheet" href="ementa.css?v={S["versao_css"]}">
<script type="application/ld+json">
{json.dumps(course, ensure_ascii=False, indent=1)}
</script>
</head>
<body class="ementa" data-titulo-pt="{a(S["seo"]["titulo"]["pt"])}" data-titulo-en="{a(S["seo"]["titulo"]["en"])}">
<a class="pular" href="#principal">{T(L("Pular para o conteúdo", "Skip to content"))}</a>
<header class="topo"><div class="topo-in">
  <a class="voltar-cf" href="/code-fauna/" aria-label="Voltar para a Code Fauna" data-aria-pt="Voltar para a Code Fauna" data-aria-en="Back to Code Fauna"><span aria-hidden="true">&lt;<span class="vt"> Code Fauna</span></span></a>
  <a class="marca" href="../"><img src="../img/marca.svg" alt="" width="36" height="36"><span>{e(base)}<b>{e(suf)}</b></span></a>
  <div class="lang" role="group" aria-label="Idioma / Language"><button type="button" data-set-lang="pt" aria-pressed="true">PT</button><button type="button" data-set-lang="en" aria-pressed="false">EN</button></div>
</div></header>

<main id="principal">
  <section class="abre-mar" aria-labelledby="titulo">
    <div class="ceu" aria-hidden="true"><img class="so-d" src="../img/mapa/abertura-d-cor.svg" alt=""><img class="so-d" src="../img/mapa/abertura-d-matriz.svg" alt=""><img class="so-m" src="../img/mapa/abertura-m-cor.svg" alt=""><img class="so-m" src="../img/mapa/abertura-m-matriz.svg" alt="">{bicho("turtle")}</div>
    <h1 id="titulo"><span class="h1-nome">{e(base)}<b>{e(suf)}</b></span><span class="h1-sub">{T(L("Ementa do curso de geoprocessamento com Python", "Geospatial Python course syllabus"))}</span></h1>
    <div class="cartela">
      {T(S["hero"]["lead"], "p")}
      <p><a class="btn" href="../">{T(L("Jogar agora", "Play now"))}</a></p>
      {T(L("10 mundos · 40 lições · 10 missões · grátis", "10 worlds · 40 lessons · 10 missions · free"), "p", "contas")}
    </div>
  </section>

  <section class="folha" id="sobre" aria-labelledby="t-sobre">
    <h2 id="t-sobre">{T(L("Sobre o curso", "About the course"))}</h2>
    {T(S["sobre"]["texto"], "p", "lead")}
    <dl class="duas">
      <div><dt>{T(L("Para quem é", "Who it is for"))}</dt>{T(S["sobre"]["publico"], "dd")}</div>
      <div><dt>{T(L("Lugar na coleção", "Place in the collection"))}</dt>{T(S["sobre"]["lugar"], "dd")}</div>
    </dl>
  </section>

  <section id="jornada" aria-labelledby="t-jornada">
    <div class="faixa-t"><h2 id="t-jornada">{T(S["jornada"]["titulo"])}</h2></div>{atos_html}
  </section>

  <section class="folha" id="missao" aria-labelledby="t-missao">
    <h2 id="t-missao">{T(L("Como funciona uma missão", "How a mission works"))}</h2>
    <ol class="rota">{ciclo_html}</ol>
    <div class="abre demo">
      <div><p class="kicker">{T(L("Missão de exemplo", "Sample mission"))}</p>{T(md["titulo"], "h3")}<dl>{demo_html}</dl></div>
      {chapas("cenas/posto")}
    </div>
  </section>

  <section class="folha" id="personagens" aria-labelledby="t-pers">
    <h2 id="t-pers">{T(S["personagens_titulo"])}</h2>
    <ul class="pers">{pers_html}
    </ul>
  </section>

  <section class="folha" id="projeto" aria-labelledby="t-proj">
    <div class="abre"><div><p class="kicker">{T(L("Projeto final", "Final project"))}</p><h2 id="t-proj">{T(S["projeto"]["titulo"])}</h2>{T(S["projeto"]["texto"], "p")}</div>{chapas("cenas/atlas")}</div>
    <h3>{T(L("Como o atlas é avaliado, de 0 a 100", "How the atlas is graded, from 0 to 100"))}</h3>
    <div class="regua" aria-hidden="true">{rub_regua}</div>
    <dl class="quatro">{rub_html}</dl>
    {T(S["rubrica_nota"], "p")}
    <p><a class="btn" href="../">{T(L("Começar a jornada", "Start the journey"))}</a> <a class="lido" href="../aulas/">{T(L("ou ler as 40 aulas abertas", "or read the 40 open lessons (in Portuguese)"))}</a></p>
  </section>

  <section class="mar-alto" id="avancado" aria-labelledby="t-av">
    <div class="ma-in">
      <p class="kicker">{T(L("Nível avançado", "Advanced level"))}</p>
      <h2 id="t-av">{T(L("O Mar Alto", "The High Seas"))}</h2>
      {T(L(f"Depois do atlas, {len(AVM)} casos inteiros para resolver escrevendo código, cerca de {horas} horas. É opcional: cada ilha abre com um mundo, em qualquer ordem, e nada aqui muda o certificado.", f"Past the atlas, {len(AVM)} whole cases to solve by writing code, about {horas} hours. It is optional: each island opens with a world, in any order, and nothing here changes the certificate."), "p", "lead")}
      <ul class="aguas">{aguas_html}</ul>
      <p><a class="btn" href="../#/mar-alto">{T(L("Olhar o Mar Alto", "Look at the High Seas"))}</a></p>
    </div>
  </section>

  <section class="folha" id="principios" aria-labelledby="t-princ">
    <h2 id="t-princ">{T(S["principios_titulo"])}</h2>
    <ul class="princ">{princ_html}</ul>
  </section>
</main>

<footer class="rodape-mar">
  {T(L(f"{nome} faz parte da Code Fauna, uma coleção gratuita e open source de jogos para aprender tecnologia.", f"{nome} is part of Code Fauna, a free and open source collection of games to learn technology."), "p")}
  <p class="links"><a href="/code-fauna/">{T(L("Todos os jogos", "All games"))}</a> <a href="https://github.com/YUCAVALCANTE/code-fauna/blob/main/docs/gdd/{S["slug"]}.md">{T(L("Documento de design", "Design document"))}</a> <a href="https://github.com/YUCAVALCANTE/turtle-geo">GitHub</a> <a href="/code-fauna/privacidade/">{T(L("Privacidade", "Privacy"))}</a> <a href="/code-fauna/termos/">{T(L("Termos de uso", "Terms of use"))}</a></p>
  {T(L("Código sob AGPL-3.0, conteúdo e arte sob CC BY-NC-SA 4.0.", "Code under AGPL-3.0, content and art under CC BY-NC-SA 4.0."), "p")}
</footer>
<script src="site.js?v={S["versao_css"]}"></script>
<script src="/code-fauna/js/medicao.js" defer></script>
</body>
</html>
'''

arq = RAIZ / "ementa/index.html"
if "--conferir" in sys.argv:
    if not arq.exists() or arq.read_text(encoding="utf-8") != pagina:
        sys.exit("ementa/index.html desatualizado: rode python3 ferramentas/gerar_ementa.py")
    print("ementa/index.html em dia com ementa/fonte/.")
else:
    arq.write_text(pagina, encoding="utf-8")
    print(f"ementa/index.html gerado: {len(S['mundos'])} mundos.")
