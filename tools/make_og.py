# -*- coding: utf-8 -*-
"""Gera src/assets/img/og.jpg (1200x630), a imagem que aparece ao compartilhar o site (python3 tools/make_og.py).
Precisa de Playwright com Chromium. Usa as mesmas fontes e cores do site."""
import os, tempfile
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "src", "assets")
HTML = f"""<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:Archivo;src:url(file://{A}/fonts/archivo.woff2);font-weight:100 900;font-stretch:62% 125%}}
@font-face{{font-family:SG;src:url(file://{A}/fonts/space-grotesk.woff2);font-weight:300 700}}
*{{box-sizing:border-box;margin:0}}
body{{width:1200px;height:630px;background:#EDEFE9;color:#0C0D0B;font-family:SG;position:relative;overflow:hidden}}
.bar{{height:96px;background:#0B0C0A;display:flex;align-items:center;padding-left:65px}}
.bar img{{height:44px}}
h1{{position:absolute;left:65px;top:150px;width:800px;font:800 72px/1.0 Archivo;font-stretch:112%;letter-spacing:-.022em}}
mark{{background:linear-gradient(#B4FA03,#B4FA03) 0 86%/100% .64em no-repeat;color:#0C0D0B;padding:0 .14em;margin:0 -.14em;-webkit-box-decoration-break:clone;box-decoration-break:clone}}
p{{position:absolute;left:65px;top:396px;width:820px;font-size:31px;line-height:1.5}}
.tag{{position:absolute;left:65px;top:536px;background:#B4FA03;padding:12px 18px;font-size:24px;font-weight:700}}
</style>
<div class="bar"><img src="file://{A}/img/logo-sm.webp"></div>
<h1>Descobrimos onde a sua empresa <mark>perde tempo e dinheiro.</mark></h1>
<p>Consultoria de IA e operações para pequenas e médias empresas.</p>
<div class="tag">Diagnóstico gratuito de 60 minutos</div>"""

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, "og.html")
        open(f, "w", encoding="utf-8").write(HTML)
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={"width": 1200, "height": 630})
            pg.goto("file://" + f)
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(400)
            pg.screenshot(path=os.path.join(A, "img", "og.jpg"), type="jpeg", quality=90)
            b.close()
    print("og.jpg gerado")
