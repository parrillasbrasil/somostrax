# -*- coding: utf-8 -*-
"""Gera o site estático da SOMOSTRAX (consultoria de IA e operações) em ./docs   (python3 build.py)
Só usa a biblioteca padrão do Python. Textos em content.py, ilustrações em art.py, estilos em src/css, interações em src/js."""
import html, json, os, re, shutil, sys
from content import *
from art import art

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "docs")   # pasta publicada pelo GitHub Pages
BUILD_DATE = "2026-11-26"


def esc(s):
    return html.escape(s, quote=False)


def qa(s):
    return html.escape(s, quote=True)


CHAT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7.9 20A9 9 0 1 0 4 16.1L2 22z"/><path d="M8.5 11h.01M12 11h.01M15.5 11h.01" stroke-width="2.4" stroke-linecap="round"/></svg>'
LOGO_W = '<img src="assets/img/logo-sm.webp" width="549" height="64" alt="SOMOSTRAX">'
HEAD_JS = ("(function(){var r=document.documentElement;r.className+=' js';"
           "try{if(sessionStorage.getItem('stx_t')){sessionStorage.removeItem('stx_t');r.className+=' tr-in'}}catch(e){}})();")
DIAG = f"{CTA_HREF}"


def marks(t, d=None):
    """*trecho* vira marca-texto; d = atraso da animação em segundos."""
    out = ""
    st = f' style="--d:{d:.1f}s"' if d is not None else ""
    for part in re.split(r"(\*[^*]+\*)", t):
        if len(part) > 2 and part.startswith("*") and part.endswith("*"):
            out += f'<mark class="mk"{st}>{esc(part[1:-1])}</mark>'
        else:
            out += esc(part)
    return out


# ------------------------------------------------------------------ peças de layout
def header(cur):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{l}</a>' for h, l in NAV)
    return f'''<header class="hd dk" role="banner"><div class="w hd-in">
<a class="hd-logo" href="index.html" aria-label="SOMOSTRAX, página inicial">{LOGO_W}</a>
<nav class="hd-nav" aria-label="Principal">{links}</nav>
<a class="btn btn--sm" href="{CTA_HREF}">{CTA_LABEL}</a>
<button class="burger" id="burger" type="button" aria-label="Abrir menu" aria-expanded="false" aria-controls="menu"><span></span><span></span></button>
</div></header>'''


def menu(cur):
    items = "".join(f'<a class="mi"{" aria-current=\"page\"" if h == cur else ""} href="{h}">{l}</a>' for h, l in NAV)
    items += f'<a class="mi mi--cta" href="{CTA_HREF}">{CTA_LABEL}</a>'
    return f'''<nav class="menu dk" id="menu" aria-label="Menu principal" aria-hidden="true">
<div class="menu-list">{items}</div>
<div class="menu-ft">SOMOSTRAX, uma empresa da MODTRAX</div></nav>'''


def footer():
    sv = "".join(f'<li><a href="solucao-{f["slug"]}.html">{f["title"]}</a></li>' for f in FRONTS)
    return f'''<footer class="ft dk"><div class="w"><div class="ft-cols">
<div><h3>Soluções</h3><ul>{sv}</ul></div>
<div><h3>Empresa</h3><ul><li><a href="metodo.html">Como trabalhamos</a></li><li><a href="casos.html">Casos</a></li><li><a href="sobre.html">Sobre</a></li><li><a href="privacidade.html">Política de privacidade</a></li></ul></div>
<div><h3>Contato</h3><ul><li><a href="{CTA_HREF}">Diagnóstico gratuito</a></li><li><a data-wa-link hidden href="#">WhatsApp</a></li><li data-email-wrap hidden><a data-email href="#" hidden></a></li></ul></div>
<div><h3>Redes</h3><ul data-social></ul></div></div>
<div class="ft-brand"><img src="assets/img/logo-full.webp" width="1844" height="312" loading="lazy" alt="SOMOSTRAX, consultoria de IA e operações, a MODTRAX company"></div>
<div class="ft-bar"><span>© <span data-year>{SITE["year"]}</span> SOMOSTRAX</span><span>Uma empresa da MODTRAX, do Grupo Industriale</span><a href="privacidade.html">Política de privacidade</a></div></div></footer>'''


def head(title, desc, path, og_title=None, schema=None, noindex=False):
    url = SITE["url"] + "/" + ("" if path == "index.html" else path)
    ogt = og_title or title
    sch = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in (schema or []))
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    return f'''<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(title)}</title><meta name="description" content="{qa(desc)}">{robots}
<meta name="theme-color" content="#0B0C0A"><meta name="color-scheme" content="light">
<link rel="canonical" href="{url}"><link rel="icon" href="favicon.ico" sizes="any"><link rel="icon" href="favicon.png" type="image/png" sizes="64x64"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR"><meta property="og:site_name" content="SOMOSTRAX">
<meta property="og:title" content="{qa(ogt)}"><meta property="og:description" content="{qa(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE["url"]}/assets/img/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="SOMOSTRAX, consultoria de IA e operações">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{qa(ogt)}"><meta name="twitter:description" content="{qa(desc)}"><meta name="twitter:image" content="{SITE["url"]}/assets/img/og.jpg">
<link rel="preload" href="assets/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="assets/fonts/space-grotesk.woff2" as="font" type="font/woff2" crossorigin>
<script>{HEAD_JS}</script><link rel="stylesheet" href="assets/css/site.css">{sch}'''


def page(file, title, desc, body, cur=None, schema=None, og_title=None, noindex=False, scn_map=False):
    cur = cur if cur is not None else file
    extra = ""
    if scn_map:
        m = {s["slug"]: dict(fronts=s["fronts"], seed=s["seed"]) for s in SCENARIOS}
        extra = f'<script>window.STX_SCN={json.dumps(m, ensure_ascii=False)};</script>'
    doc = f'''<!doctype html>
<html lang="pt-BR"><head>{head(title, desc, file, og_title, schema, noindex)}</head>
<body>
<a class="skip" href="#main">Pular para o conteúdo</a><div class="sp" aria-hidden="true"></div>
{header(cur)}{menu(cur)}
<main id="main">{body}</main>
{footer()}
<a class="wa" id="wa" href="#" aria-label="Falar com a SOMOSTRAX no WhatsApp">{CHAT}</a>
<div class="curtain" aria-hidden="true"><i></i><i></i></div>
{extra}<script src="assets/js/config.js"></script><script src="assets/js/site.js" defer></script>
</body></html>'''
    with open(os.path.join(DIST, file), "w", encoding="utf-8") as f:
        f.write(doc)
    return doc


def crumb(items):
    out = []
    for h, l in items:
        out.append(f'<a href="{h}">{l}</a>' if h else f'<span aria-current="page">{l}</span>')
    return '<nav class="crumb" aria-label="Você está em">' + "<span aria-hidden=\"true\">/</span>".join(out) + "</nav>"


def cta_band(title, text, label=CTA_LABEL, href=CTA_HREF):
    return f'''<section class="cta-b" aria-label="Chamada para o diagnóstico"><div class="w"><h2 class="h2">{title}</h2>
<div><p>{text}</p><a class="btn btn--lg" href="{href}">{label}</a></div></div></section>'''


def faq_list(items):
    return '<div class="faq">' + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in items) + "</div>"


def led_item(f, i=0):
    return f'''<li><a href="solucao-{f["slug"]}.html"><span class="art" aria-hidden="true">{art(f["art"], i + 3, i)}</span>
<span><h3 class="h3">{f["title"]}</h3><p class="led-d">{esc(f["short"])}</p></span></a></li>'''


def commit_list():
    return '<ul class="cm">' + "".join(f'<li><h3>{esc(h)}</h3><p>{esc(p)}</p></li>' for h, p in COMMIT) + "</ul>"


# ------------------------------------------------------------------ HERO (relatório de exemplo)
PEN_PATH = "M8 22C6 8 52 4 102 4S196 9 194 22 150 37 100 37 10 35 8 22Z"


def hero_doc():
    d = HERO_DOC
    rows, j = "", 0
    for s in d["steps"]:
        if not s["pen"]:
            rows += f'<li class="fs"><span class="fs-t">{esc(s["t"])}</span></li>'
            continue
        c = 0.7 + j * 1.1
        rows += (f'<li class="fs"><div class="fs-row"><span class="circ"><span class="fs-t">{esc(s["t"])}</span>'
                 f'<svg viewBox="0 0 200 40" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="{PEN_PATH}" style="--d:{c:.1f}s"/></svg></span>'
                 f'<span class="pen-n" style="--d:{c + .6:.1f}s">{esc(s["pen"])}</span></div>'
                 f'<p class="fs-fix"><mark class="mk" style="--d:{c + .95:.1f}s">{esc(s["fix"])}</mark></p></li>')
        j += 1
    return f'''<figure class="doc" data-rv aria-label="Exemplo ilustrativo de mapa da operação, com os problemas marcados em vermelho e as soluções em verde">
<figcaption class="doc-bar"><b>{d["title"]}</b><span>{d["tag"]}</span></figcaption>
<ol class="flow">{rows}</ol>
<div class="doc-ft"><span><span class="pen">{esc(d["legend"][0])}</span></span><span><mark class="mk" style="--d:{0.7 + j * 1.1 + .4:.1f}s">{esc(d["legend"][1])}</mark></span></div></figure>'''


# ------------------------------------------------------------------ HOME
def ladder_list(detail=False):
    out = ""
    for i, s in enumerate(LADDER):
        gets = "".join(f"<li>{esc(g)}</li>" for g in s["get"])
        out += f'''<li><span class="lad-n" aria-hidden="true">{i + 1}</span><div class="lad-b"><h3 class="h3">{s["title"]}</h3><span class="tag{'' if i == 0 else ' tag--line'}">{esc(s["tag"])}</span>
<p>{esc(s["long"] if detail else s["short"])}</p><ul class="get">{gets}</ul><p class="lad-time">{esc(s["time"])}</p></div></li>'''
    return f'<ol class="lad">{out}</ol>'


def build_home():
    signs = "".join(f"<li>{marks(t, 0.15 + (i % 2) * .15 + (i // 2) * .1)}</li>" for i, t in enumerate(SIGNS))
    leds = "".join(led_item(f, i) for i, f in enumerate(FRONTS))
    rep = "".join(f'<div class="rpt-s"><h3>{esc(h)}</h3><p>{esc(p)}</p></div>' for h, p in REPORT)
    body = f'''
<section class="hero" id="inicio" aria-labelledby="h1"><div class="w hero-grid">
<div class="hero-t"><h1 class="h1" id="h1">Descobrimos onde a sua empresa perde tempo e dinheiro. Depois, resolvemos.</h1>
<p class="lead">Consultoria de IA e operações para pequenas e médias empresas. Começamos com um diagnóstico gratuito de 60 minutos e terminamos com algo funcionando, não com uma apresentação.</p>
<div class="row"><a class="btn btn--lg" href="{CTA_HREF}">Pedir diagnóstico gratuito</a><a class="tlink" href="metodo.html">Ver como funciona</a></div>
<p class="hero-note">60 minutos de conversa, sem custo e sem compromisso de contratar.</p></div>
{hero_doc()}</div></section>

<section class="sec sec--alt" id="sinais" aria-labelledby="sg-h"><div class="w">
<div class="sec-h"><h2 class="h2" id="sg-h">Alguma destas frases é familiar?</h2></div>
<ul class="sg" data-rv>{signs}</ul>
<div class="sg-after"><p>São sinais de uma operação que cresceu sem ser organizada. É comum, e tem conserto.</p><a class="btn" href="{CTA_HREF}">Pedir diagnóstico gratuito</a></div></div></section>

<section class="sec dk" id="como" aria-labelledby="lad-h"><div class="w lad-wrap">
<div class="lad-side"><h2 class="h2" id="lad-h">Você não assina um projeto grande no escuro.</h2>
<p>Começa de graça, decide se continua e vê um resultado funcionando antes de investir mais. Cada degrau só acontece se o anterior valeu a pena.</p>
<a class="btn" href="{CTA_HREF}">Pedir diagnóstico gratuito</a><a class="tlink" href="metodo.html">Ver cada passo em detalhe</a></div>
{ladder_list()}</div></section>

<section class="sec" id="solucoes" aria-labelledby="sol-h"><div class="w">
<div class="sec-h"><h2 class="h2" id="sol-h">Oito frentes. Você começa por uma.</h2><p class="lead">Cada frente funciona sozinha ou combinada com as outras. O diagnóstico aponta por onde começar.</p></div>
<ul class="led">{leds}</ul>
<div class="led-more"><p class="dim">Não achou o que procura? Conte o que acontece na sua empresa e a gente diz se faz sentido.</p><a class="tlink" href="solucoes.html">Ver todas as soluções em detalhe</a></div></div></section>

<section class="sec sec--alt" id="relatorio" aria-labelledby="rep-h"><div class="w rep-grid">
<div class="rep-t"><h2 class="h2" id="rep-h">O que você recebe depois da conversa.</h2>
<p>Um relatório escrito sobre o seu caso, em português simples. Ele é seu, mesmo que você decida não contratar nada.</p><a class="btn" href="{CTA_HREF}">Pedir diagnóstico gratuito</a></div>
<figure class="doc rpt"><figcaption class="doc-bar"><b>Relatório do diagnóstico</b><span>Modelo: o seu vem preenchido com o seu caso</span></figcaption>{rep}</figure></div></section>

<section class="sec dk" id="compromissos" aria-labelledby="cm-h"><div class="w">
<div class="sec-h"><h2 class="h2" id="cm-h">O que combinamos antes de começar.</h2></div>{commit_list()}</div></section>

<section class="sec" id="casos" aria-labelledby="cs-h"><div class="w cs-t">
<div><h2 class="h2" id="cs-h">Um caso real: o caixa de um cartório de notas.</h2></div>
<div><p>Uma rotina do setor de escrituras passou de cerca de 1h32 para 24 minutos, e o relatório do dia anterior, de um dia inteiro para 40 minutos. Os números, a conta e o que ainda é parcial estão na página do caso.</p>
<div class="row"><a class="tlink" href="casos.html">Ver o Caso 01</a></div></div></div></section>

<section class="sec sec--alt" id="faq" aria-labelledby="fq-h"><div class="w faq-g">
<h2 class="h2" id="fq-h">Perguntas frequentes</h2>{faq_list(FAQ)}</div></section>
{cta_band("Vamos olhar a sua operação?", "São 60 minutos de conversa e um relatório escrito depois. Sem custo e sem compromisso.", "Pedir diagnóstico gratuito")}'''
    schema = [
        {"@context": "https://schema.org", "@type": "ProfessionalService", "name": "SOMOSTRAX", "url": SITE["url"], "description": SITE["desc"],
         "parentOrganization": {"@type": "Organization", "name": "MODTRAX"}},
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
    ]
    return page("index.html", "SOMOSTRAX | Consultoria de IA e operações para pequenas e médias empresas", SITE["desc"], body, schema=schema,
                og_title="SOMOSTRAX, consultoria de IA e operações")


# ------------------------------------------------------------------ COMO TRABALHAMOS
def build_metodo():
    mt = ""
    for i, s in enumerate(LADDER):
        gets = "".join(f"<li>{esc(g)}</li>" for g in s["get"])
        mt += f'''<li><span class="mt-n" aria-hidden="true">{i + 1}</span><div class="mt-h"><h2 class="h2" style="font-size:clamp(1.6rem,2.8vw,2.6rem)">{s["title"]}</h2><span class="tag{'' if i == 0 else ' tag--line'}">{esc(s["tag"])}</span></div>
<div class="mt-b"><p>{esc(s["long"])}</p><h4>Você recebe</h4><ul class="get">{gets}</ul><p class="dim small">{esc(s["time"])}</p></div></li>'''
    pr = "".join(f'<li><h3 class="h3">{esc(h)}</h3><p>{esc(p)}</p></li>' for h, p in PRINCIPLES)
    body = f'''
<section class="ph"><div class="w">{crumb([("index.html", "Início"), (None, "Como trabalhamos")])}
<div class="ph-t"><h1 class="h1">Um caminho em degraus, e você pode parar em qualquer um.</h1>
<p class="lead">Cada degrau só acontece se o anterior valeu a pena. O primeiro não custa nada.</p>
<div class="row"><a class="btn btn--lg" href="{CTA_HREF}">Pedir diagnóstico gratuito</a></div></div></div></section>
<section class="sec" style="padding-top:0"><div class="w"><ol class="mt">{mt}</ol></div></section>
<section class="sec dk" aria-labelledby="pr-h"><div class="w"><div class="sec-h"><h2 class="h2" id="pr-h">Como pensamos o trabalho.</h2></div><ul class="pr">{pr}</ul></div></section>
<section class="sec"><div class="w"><div class="sec-h"><h2 class="h2">O que combinamos antes de começar.</h2></div>{commit_list()}</div></section>
{cta_band("Pronto para o primeiro degrau?", "Uma conversa de 60 minutos e um relatório escrito. Sem custo e sem compromisso.", "Pedir diagnóstico gratuito")}'''
    return page("metodo.html", "Como trabalhamos | SOMOSTRAX",
                "Do diagnóstico gratuito à solução sob medida: o caminho da SOMOSTRAX em cinco degraus, com escopo e valor fechados antes de cada um.", body)


# ------------------------------------------------------------------ SOLUÇÕES
def build_solucoes():
    leds = "".join(led_item(f, i) for i, f in enumerate(FRONTS))
    body = f'''
<section class="ph"><div class="w">{crumb([("index.html", "Início"), (None, "Soluções")])}
<div class="ph-t"><h1 class="h1">Oito frentes para uma empresa funcionar com menos retrabalho.</h1>
<p class="lead">Quase tudo o que se faz com inteligência artificial, com software ou com pessoas, a gente monta com a equipe certa para o seu caso. Você começa por uma.</p></div></div></section>
<section class="sec" style="padding-top:0"><div class="w"><ul class="led">{leds}</ul></div></section>
<section class="sec sec--alt"><div class="w start"><div><h2 class="h2" style="font-size:clamp(1.8rem,3.2vw,3rem)">Não sabe por onde começar?</h2></div>
<div><p class="big">É para isso que existe o diagnóstico. Em 60 minutos a gente descobre qual frente resolve o que mais pesa hoje.</p><div class="row"><a class="btn btn--lg" href="{CTA_HREF}">Pedir diagnóstico gratuito</a></div></div></div></section>'''
    return page("solucoes.html", "Soluções de IA e operações | SOMOSTRAX",
                "Automação de processos, agentes de IA, atendimento inteligente, dados e painéis, sistemas sob medida, vendas e CRM, presença e demanda, treinamento e adoção.", body)


def build_front(f):
    signs = "".join(f"<li>{esc(t)}</li>" for t in f["signs"])
    dl = "".join(f"<li>{esc(t)}</li>" for t in f["deliver"])
    rel = ""
    for i, slug in enumerate(f["related"]):
        r = FR[slug]
        rel += f'<a class="rc" href="solucao-{slug}.html"><span class="art" aria-hidden="true">{art(r["art"], i + 11, i)}</span><h3 class="h3">{r["title"]}</h3><p>{esc(r["short"])}</p></a>'
    body = f'''
<section class="ph"><div class="w">{crumb([("index.html", "Início"), ("solucoes.html", "Soluções"), (None, f["title"])])}
<div class="ph-grid"><div class="ph-t"><h1 class="h1">{esc(f["head"])}</h1><p class="lead">{esc(f["lead"])}</p>
<div class="row"><a class="btn btn--lg" href="{CTA_HREF}?frente={f["slug"]}">Pedir diagnóstico gratuito</a><a class="tlink" href="solucoes.html">Ver todas as soluções</a></div></div>
<div class="ph-art art" aria-hidden="true">{art(f["art"], int(len(f["slug"])) + 5, 1)}</div></div></div></section>
<section class="sec sec--alt" aria-labelledby="s-h"><div class="w"><div class="sec-h"><h2 class="h2" id="s-h">Sinais de que esta frente serve para você.</h2></div><ul class="sg">{signs}</ul></div></section>
<section class="sec" aria-labelledby="d-h"><div class="w dl"><div class="dl-h"><h2 class="h2" id="d-h">O que fazemos.</h2><p>Esta é uma das oito frentes da SOMOSTRAX. Escolhemos, junto com você, só o que dá retorno.</p></div><ul class="dl-l">{dl}</ul></div></section>
<section class="sec dk" aria-labelledby="st-h"><div class="w start"><h2 class="h2" id="st-h" style="font-size:clamp(1.8rem,3.2vw,3rem)">Por onde começamos.</h2>
<div><p class="big">{esc(f["start"])}</p><div class="row"><a class="btn btn--lg" href="{CTA_HREF}?frente={f["slug"]}">Pedir diagnóstico gratuito</a></div></div></div></section>
<section class="sec" aria-labelledby="r-h"><div class="w"><div class="sec-h"><h2 class="h2" id="r-h">Costuma andar junto com.</h2></div><div class="rel">{rel}</div></div></section>
<section class="sec sec--alt" aria-labelledby="f-h"><div class="w faq-g"><h2 class="h2" id="f-h">Perguntas sobre esta frente</h2>{faq_list(f["faq"])}</div></section>
{cta_band("Vamos ver se isso serve para você?", "O diagnóstico é uma conversa de 60 minutos e um relatório escrito. Sem custo e sem compromisso.", "Pedir diagnóstico gratuito")}'''
    schema = [{"@context": "https://schema.org", "@type": "Service", "name": f["title"], "description": f["lead"],
               "provider": {"@type": "ProfessionalService", "name": "SOMOSTRAX", "url": SITE["url"]}},
              {"@context": "https://schema.org", "@type": "FAQPage",
               "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in f["faq"]]}]
    return page(f"solucao-{f['slug']}.html", f"{f['title']} para pequenas e médias empresas | SOMOSTRAX", f["short"], body, cur="solucoes.html", schema=schema)


# ------------------------------------------------------------------ CASOS
def build_casos():
    c = CASE01
    esc = lambda t: html.escape(t, quote=False).replace("R$ ", "R$\u00a0")   # "R$" nunca fica sozinho no fim da linha
    ps = lambda xs: "".join(f"<p>{esc(x)}</p>" for x in xs)
    fig_rows = "".join(
        f'<tr><th scope="row">{esc(a)}</th><td data-l="Antes">{esc(b)}</td><td data-l="Depois"><b>{esc(d)}</b></td><td class="how" data-l="Como se lê">{esc(h)}</td></tr>' for a, b, d, h in c["figs"])
    notes = "".join(f"<li>{esc(n)}</li>" for n in c["notes"])
    cards = ""
    for s in SCENARIOS:
        chips = "".join(f'<span>{LABEL[x]}</span>' for x in s["fronts"])
        cards += f'''<article class="scn"><span class="tag">Cenário ilustrativo</span><h3 class="h3">{s["title"]}</h3>
<dl><div><dt>Como costuma ser hoje</dt><dd>{esc(s["today"])}</dd></div><div><dt>O que mapearíamos</dt><dd>{esc(s["map"])}</dd></div><div><dt>Um primeiro passo possível</dt><dd>{esc(s["win"])}</dd></div></dl>
<div class="scn-links">{chips}</div><a class="tlink" href="{CTA_HREF}?cenario={s["slug"]}">Pedir um diagnóstico para um caso parecido</a></article>'''
    items = [("A situação de partida", "Como a empresa funcionava antes."), ("O que mapeamos", "Os pontos de atrito que encontramos."),
             ("O que entregamos", "O que foi para produção, e em quanto tempo."), ("O que medimos, antes e depois", "Só números que o cliente confirma."),
             ("A autorização do cliente", "Por escrito. Sem autorização, o caso não entra.")]
    cl = "".join(f"<li>{esc(a)}<small>{esc(b)}</small></li>" for a, b in items)
    body = f'''
<section class="ph"><div class="w">{crumb([("index.html", "Início"), (None, "Casos")])}
<div class="ph-t"><h1 class="h1">O nosso primeiro caso, com a conta à mostra.</h1>
<p class="lead">Um cartório de notas e um sistema financeiro sob medida. Os próximos casos entram aqui quando estiverem medidos e autorizados.</p></div></div></section>

<section class="sec sec--alt" id="caso-01" aria-labelledby="c1-h"><div class="w case">
<div class="case-h"><span class="tag">{esc(c["tag"])} · {esc(c["sector"])}</span><h2 class="h2" id="c1-h" style="font-size:clamp(1.8rem,3.4vw,3.2rem)">{esc(c["title"])}</h2>
<p>{esc(c["credit"])}</p></div>
<div class="case-b">
<div class="case-s"><h3 class="h3">Antes</h3>{ps(c["before"])}</div>
<div class="case-s"><h3 class="h3">O que fizemos</h3>{ps(c["did"])}</div>
<div class="case-s"><h3 class="h3">Depois</h3>{ps(c["after"])}</div>
<figure class="doc fig" data-rv><figcaption class="doc-bar"><b>Os números do caso</b><span>Informados pela equipe do projeto</span></figcaption>
<table><thead><tr><th scope="col">O que medimos</th><th scope="col">Antes</th><th scope="col">Depois</th><th scope="col">Como se lê</th></tr></thead><tbody>{fig_rows}</tbody></table>
<div class="doc-ft"><span class="pen">tempo 74% menor</span><span>1.440 ÷ 5.538 = 26%, e 100% − 26% = 74%.</span></div></figure>
<div class="case-s case-n"><h3 class="h3">Como ler estes números</h3><ul class="dl-l">{notes}</ul></div>
</div></div></section>

<section class="sec" aria-labelledby="n-h"><div class="w notice"><div><h2 class="h2" id="n-h" style="font-size:clamp(1.7rem,3vw,2.8rem)">Como um caso entra aqui.</h2>
<p style="margin-top:18px">Só publicamos um caso depois que o projeto está no ar, que os números foram medidos e que o cliente autorizou por escrito. Nada de cliente fictício, depoimento inventado ou percentual sem origem.</p></div>
<ul class="cs-list">{cl}</ul></div></section>
<section class="sec sec--alt" aria-labelledby="c-h"><div class="w"><div class="sec-h"><h2 class="h2" id="c-h">Quatro cenários ilustrativos.</h2>
<p class="lead">São situações comuns que conhecemos, descritas por nós. Não são clientes e não trazem resultados: mostram como a conversa costuma começar.</p></div><div class="scn-grid">{cards}</div></div></section>
{cta_band("Quer que o seu seja o próximo?", "Peça o diagnóstico. Se o projeto for adiante e você autorizar, ele pode virar um caso aqui.", "Pedir diagnóstico gratuito")}'''
    return page("casos.html", "Casos | SOMOSTRAX", "Caso 01: o caixa de um cartório de notas, do fechamento de um dia inteiro a 40 minutos, com os números e a conta à mostra. Veja também cenários ilustrativos.", body)


# ------------------------------------------------------------------ SOBRE
def build_sobre():
    body = f'''
<section class="ph"><div class="w">{crumb([("index.html", "Início"), (None, "Sobre")])}
<div class="ab-lead"><h1 class="h1">Uma consultoria que põe a mão na operação.</h1>
<p class="lead">A SOMOSTRAX é a consultoria de IA e operações da MODTRAX, empresa de software sob medida com inteligência artificial. Ajudamos pequenas e médias empresas a trabalhar com menos retrabalho e mais clareza.</p></div></div></section>
<section class="sec sec--alt" aria-labelledby="o-h"><div class="w dl"><div class="dl-h"><h2 class="h2" id="o-h">De onde viemos.</h2></div>
<div class="copy"><p>Começamos como estúdio criativo. Hoje a criação é uma das nossas oito frentes, e o foco passou para o que acontece dentro da empresa: processos, dados, atendimento e vendas.</p>
<p>Estamos em Porto Alegre, no Rio Grande do Sul, e atendemos de forma remota. Quando o projeto pede, combinamos visita presencial.</p></div></div></section>
<section class="sec" aria-labelledby="t-h"><div class="w dl"><div class="dl-h"><h2 class="h2" id="t-h">Um time montado para cada projeto.</h2></div>
<div class="copy"><p>Cada projeto tem um responsável que conduz do início ao fim e chama especialistas conforme a necessidade: automação, dados, design, vídeo, desenvolvimento. Você sempre sabe quem está trabalhando em quê.</p>
<p>Todos assinam NDA antes de ter acesso a qualquer dado da sua empresa. Esse formato nos permite oferecer quase qualquer solução de IA, de software ou de pessoas, sem manter uma equipe parada.</p></div></div></section>
<section class="sec dk" aria-labelledby="g-h"><div class="w dl"><div class="dl-h"><h2 class="h2" id="g-h">Parte de um grupo.</h2><p>Quando o seu processo pede software que não existe pronto, a MODTRAX desenvolve.</p></div>
<div class="eco" role="list" aria-label="Estrutura do grupo"><div role="listitem" style="--lv:0">Grupo Industriale<small>ecossistema empresarial</small></div><div role="listitem" style="--lv:1">MODTRAX<small>software sob medida com IA</small></div><div role="listitem" style="--lv:2">SOMOSTRAX<small>consultoria de IA e operações</small></div></div></div></section>
{cta_band("Vamos conversar?", "Conte como a sua empresa funciona hoje. A primeira conversa é gratuita.", "Pedir diagnóstico gratuito")}'''
    return page("sobre.html", "Sobre | SOMOSTRAX", "A SOMOSTRAX é a consultoria de IA e operações da MODTRAX, de Porto Alegre. Times montados por projeto, sempre sob NDA.", body)


# ------------------------------------------------------------------ DIAGNÓSTICO (formulário)
def build_diag():
    picks = "".join(f'<label><input type="checkbox" name="frente" value="{v}"><span>{l}</span></label>' for v, l in FORM_FRONTS)
    seg = '<option value="">Selecione</option>' + "".join(f"<option>{esc(b)}</option>" for b in SEGMENTOS)
    por = '<option value="">Selecione</option>' + "".join(f"<option>{esc(b)}</option>" for b in PORTES)
    ini = '<option value="">Selecione</option>' + "".join(f"<option>{esc(b)}</option>" for b in INICIO)
    outs = '''<div class="row"><button class="btn btn--ghost" type="button" data-copy>Copiar pedido</button>
<a class="btn btn--ghost" data-wa-out hidden href="#">Enviar por WhatsApp</a><a class="btn btn--ghost" data-mail-out hidden href="#">Enviar por e-mail</a></div>'''
    body = f'''
<section class="ph" style="padding-bottom:clamp(40px,6vw,100px)"><div class="w">{crumb([("index.html", "Início"), (None, "Diagnóstico gratuito")])}
<div class="ct-grid"><div class="ct-side"><h1 class="h1" style="font-size:clamp(2.1rem,4vw,3.8rem)">Peça o seu diagnóstico gratuito.</h1>
<p class="lead">São 60 minutos de conversa e um relatório escrito, sem custo e sem compromisso. Quanto mais você contar, mais útil o relatório.</p>
<ol class="ct-steps"><li><span>Lemos o seu pedido e respondemos em até 2 dias úteis para marcar a conversa.</span></li>
<li><span>Conversamos por 60 minutos sobre como a empresa funciona hoje.</span></li>
<li><span>Você recebe o relatório: 3 ineficiências, 2 quick wins e a avaliação de viabilidade.</span></li></ol>
<div class="ct-direct"><a data-wa-link hidden href="#">Prefere falar pelo WhatsApp?</a><span data-email-wrap hidden>E-mail: <a data-email href="#" hidden></a></span></div></div>
<form class="fm" id="briefing" novalidate data-state="idle" aria-labelledby="fm-t"><h2 class="sr" id="fm-t">Pedido de diagnóstico gratuito</h2>
<div class="fm-body"><ol class="stepper" aria-hidden="true"><li class="on"></li><li></li><li></li></ol><div class="fm-meta" id="fmLabel">Etapa 1 de 3</div>
<fieldset class="fm-step on"><legend class="sr">Seus dados</legend><h2>Com quem vamos falar?</h2>
<div class="fld"><label class="lb" for="f-nome">Nome <em>*</em></label><input id="f-nome" name="nome" autocomplete="name" required aria-describedby="e-nome"><div class="et" id="e-nome" aria-live="polite"></div></div>
<div class="fld"><label class="lb" for="f-email">E-mail <em>*</em></label><input id="f-email" name="email" type="email" autocomplete="email" inputmode="email" required aria-describedby="e-email"><div class="et" id="e-email" aria-live="polite"></div></div>
<div class="fld"><label class="lb" for="f-whats">WhatsApp <em>*</em></label><input id="f-whats" name="whatsapp" type="tel" autocomplete="tel" inputmode="tel" placeholder="(51) 99999-9999" required aria-describedby="e-whats"><div class="et" id="e-whats" aria-live="polite"></div></div></fieldset>
<fieldset class="fm-step"><legend class="sr">Sua empresa e o que atrapalha</legend><h2>Sobre a empresa e o que atrapalha.</h2>
<div class="fld"><label class="lb" for="f-empresa">Nome da empresa <em>*</em></label><input id="f-empresa" name="empresa" autocomplete="organization" required aria-describedby="e-empresa"><div class="et" id="e-empresa" aria-live="polite"></div></div>
<div class="f2"><div class="fld"><label class="lb" for="f-segmento">Segmento <small>opcional</small></label><select id="f-segmento" name="segmento">{seg}</select></div>
<div class="fld"><label class="lb" for="f-porte">Tamanho da equipe <small>opcional</small></label><select id="f-porte" name="porte">{por}</select></div></div>
<div class="fld" id="f-svc" role="group" aria-labelledby="lb-svc"><span class="lb" id="lb-svc">O que mais pesa hoje? <em>*</em> <small>pode marcar mais de um</small></span><div class="pick">{picks}</div><div class="et" aria-live="polite"></div></div>
<div class="fld"><label class="lb" for="f-desc">Conte em poucas linhas <em>*</em></label><textarea id="f-desc" name="descricao" required aria-describedby="e-desc" placeholder="O que a equipe faz hoje à mão, onde as coisas travam, o que você gostaria que fosse diferente."></textarea><div class="et" id="e-desc" aria-live="polite"></div></div></fieldset>
<fieldset class="fm-step"><legend class="sr">Último passo</legend><h2>Último passo.</h2>
<div class="fld"><label class="lb" for="f-prazo">Quando você quer começar? <small>opcional</small></label><select id="f-prazo" name="prazo">{ini}</select></div>
<div class="hp" aria-hidden="true"><label for="f-site">Não preencha este campo</label><input id="f-site" name="website" tabindex="-1" autocomplete="off"></div>
<div class="fld"><label class="consent" for="f-consent"><input type="checkbox" id="f-consent" name="consent"><span>Concordo com o tratamento dos meus dados para contato sobre este pedido, conforme a <a href="privacidade.html" target="_blank" rel="noopener">Política de Privacidade</a>.</span></label><div class="et" aria-live="polite"></div></div></fieldset>
<div class="fm-nav"><button class="btn btn--ghost" type="button" id="fmPrev" hidden>Voltar</button><button class="btn" type="button" id="fmNext" style="margin-left:auto"><span>Continuar</span></button><button class="btn" type="submit" id="fmSend" hidden style="margin-left:auto"><span>Enviar pedido</span></button></div></div>
<div class="fm-out ok" role="status"><h2>Pedido enviado.</h2><p>Recebemos o seu pedido. Vamos ler e responder pelo e-mail ou WhatsApp que você informou, em até 2 dias úteis.</p><div class="row"><button class="btn btn--ghost" type="button" data-new>Enviar outro pedido</button></div></div>
<div class="fm-out er" role="alert"><h2>Não foi possível enviar.</h2><p data-err-text>Não foi possível enviar agora. Seus dados continuam aqui.</p><div class="row"><button class="btn" type="button" data-back>Voltar ao formulário</button></div>{outs}</div>
<div class="fm-out un" role="status"><h2>Pedido não enviado.</h2><p>Este formulário ainda não está conectado a um destino, por isso nada foi enviado. Copie o pedido e mande por um dos canais abaixo.</p>{outs}<div class="row"><button class="btn" type="button" data-back>Voltar ao formulário</button></div></div>
<div class="fm-live" aria-live="polite"></div></form></div></div></section>'''
    return page("diagnostico.html", "Diagnóstico gratuito | SOMOSTRAX",
                "Peça o diagnóstico gratuito da SOMOSTRAX: 60 minutos de conversa sobre a sua operação e um relatório escrito com 3 ineficiências, 2 quick wins e a avaliação de viabilidade.",
                body, scn_map=True)


# ------------------------------------------------------------------ PRIVACIDADE / 404
def build_privacy():
    body = f'''
<section class="ph"><div class="w">{crumb([("index.html", "Início"), (None, "Privacidade")])}
<h1 class="h1">Política de privacidade</h1>
<div class="prose" style="margin-top:clamp(28px,4vw,56px)">
<p>Última atualização: <mark>[inserir data]</mark>. Esta política explica como o site da SOMOSTRAX trata os dados pessoais de quem entra em contato conosco, de acordo com a Lei Geral de Proteção de Dados (Lei nº 13.709/2018).</p>
<h2>1. Quem é o controlador</h2>
<p><mark>[razão social]</mark>, CNPJ <mark>[CNPJ]</mark>, responsável pelo site e pelas decisões sobre o tratamento dos seus dados. A SOMOSTRAX é uma empresa da MODTRAX, do Grupo Industriale.</p>
<h2>2. Quais dados coletamos</h2>
<p>Ao preencher o formulário de diagnóstico, coletamos os dados que você informa:</p>
<ul><li>nome, e-mail, WhatsApp e nome da empresa;</li><li>segmento e tamanho da equipe (opcionais);</li><li>as frentes que mais pesam e a descrição do que atrapalha;</li><li>quando você quer começar (opcional);</li><li>data e hora do envio e o registro do seu consentimento.</li></ul>
<p>Se você chegar por uma campanha, também podemos registrar os parâmetros de origem do link (por exemplo, utm_source).</p>
<h2>3. Para que usamos</h2>
<p>Usamos os dados para responder ao seu pedido, marcar a conversa, preparar o relatório do diagnóstico e, se você quiser, uma proposta. Não tomamos decisões automatizadas sobre você.</p>
<h2>4. Base legal</h2>
<p>Tratamos os dados com base no seu consentimento (art. 7º, I) e, quando você pede o diagnóstico ou uma proposta, para a execução de procedimentos preliminares relacionados a um contrato (art. 7º, V).</p>
<h2>5. Com quem compartilhamos</h2>
<p>Os dados podem ser tratados pela MODTRAX, empresa do mesmo grupo, por profissionais que atuam no seu caso sob acordo de confidencialidade e por fornecedores de infraestrutura e de gestão de contatos (como CRM e e-mail), somente para atender o seu pedido. <mark>[revisar a lista de fornecedores antes de publicar]</mark></p>
<h2>6. Por quanto tempo guardamos</h2>
<p>Guardamos os dados pelo tempo necessário para tratar o seu pedido e cumprir obrigações legais. <mark>[definir prazo de retenção]</mark></p>
<h2>7. Cookies e armazenamento do navegador</h2>
<p>Este site não usa cookies de rastreamento nem ferramentas de análise por padrão. Ele usa apenas o armazenamento temporário da sessão do navegador (sessionStorage) para a transição entre páginas e para limitar tentativas repetidas de envio do formulário. Esses dados saem do seu navegador quando você fecha a aba.</p>
<h2>8. Seus direitos</h2>
<p>Você pode pedir a confirmação do tratamento, o acesso, a correção, a anonimização, a portabilidade, a eliminação dos dados, a informação sobre compartilhamento e a revogação do consentimento, conforme o art. 18 da LGPD.</p>
<h2>9. Como falar com a gente</h2>
<p>Para exercer seus direitos, escreva para <mark>[e-mail do encarregado (DPO)]</mark>.</p>
</div></div></section>'''
    return page("privacidade.html", "Política de privacidade | SOMOSTRAX",
                "Como a SOMOSTRAX trata os dados pessoais enviados pelo formulário de diagnóstico, conforme a LGPD.", body, cur="")


def build_404():
    body = f'''<section class="nf"><div class="w" style="display:grid;gap:24px;justify-items:start"><h1 class="h1">Esta página não existe.</h1>
<p class="lead">O endereço pode ter mudado ou ter sido digitado errado. Volte ao início ou peça o diagnóstico.</p>
<div class="row"><a class="btn btn--lg" href="index.html">Voltar ao início</a><a class="tlink" href="{CTA_HREF}">Pedir diagnóstico gratuito</a></div></div></section>'''
    return page("404.html", "Página não encontrada | SOMOSTRAX", "Página não encontrada.", body, cur="", noindex=True)


# ------------------------------------------------------------------ assets
def copy_assets():
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)   # sempre gera do zero: páginas antigas não sobram
    os.makedirs(os.path.join(DIST, "assets", "css"))
    os.makedirs(os.path.join(DIST, "assets", "js"))
    css = ""
    for f in sorted(os.listdir(os.path.join(ROOT, "src", "css"))):
        css += open(os.path.join(ROOT, "src", "css", f), encoding="utf-8").read() + "\n"
    open(os.path.join(DIST, "assets", "css", "site.css"), "w", encoding="utf-8").write(css)
    for f in ("site.js", "config.js"):
        shutil.copy(os.path.join(ROOT, "src", "js", f), os.path.join(DIST, "assets", "js", f))
    for f in ("favicon.png", "favicon.ico", "apple-touch-icon.png"):
        shutil.copy(os.path.join(ROOT, "src", f), os.path.join(DIST, f))
    shutil.copytree(os.path.join(ROOT, "src", "assets"), os.path.join(DIST, "assets"), dirs_exist_ok=True, ignore=shutil.ignore_patterns("logo-original.png"))
    open(os.path.join(DIST, ".nojekyll"), "w").close()


def sitemap(files):
    u = SITE["url"]
    items = "".join(f"<url><loc>{u}/{'' if f == 'index.html' else f}</loc><lastmod>{BUILD_DATE}</lastmod></url>\n" for f in files)
    open(os.path.join(DIST, "sitemap.xml"), "w", encoding="utf-8").write(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{items}</urlset>\n')
    open(os.path.join(DIST, "robots.txt"), "w", encoding="utf-8").write(f"User-agent: *\nAllow: /\nSitemap: {u}/sitemap.xml\n")


def main():
    copy_assets()
    docs = {"index.html": build_home(), "metodo.html": build_metodo(), "solucoes.html": build_solucoes()}
    for f in FRONTS:
        docs[f"solucao-{f['slug']}.html"] = build_front(f)
    docs["casos.html"] = build_casos()
    docs["sobre.html"] = build_sobre()
    docs["diagnostico.html"] = build_diag()
    docs["privacidade.html"] = build_privacy()
    build_404()
    sitemap(list(docs))
    print(len(docs) + 1, "páginas geradas em", DIST)


if __name__ == "__main__":
    main()
