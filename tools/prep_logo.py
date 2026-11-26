# -*- coding: utf-8 -*-
"""Gera os arquivos de logo do site a partir de src/assets/logo-original.png (python3 tools/prep_logo.py).
O logo original é preto com verde-limão, sobre fundo transparente. O cabeçalho e o rodapé são escuros, então
a versão do site troca o preto por branco-papel e mantém o verde. Precisa de Pillow e NumPy."""
import os
import numpy as np
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src", "assets", "logo-original.png")
IMG = os.path.join(ROOT, "src", "assets", "img")
LIGHT = (241, 242, 238)      # mesmo --fg das seções escuras
DARK = (11, 12, 10)          # mesmo --bg das seções escuras
FULL = (168, 226, 2012, 538)  # ícone + nome + linha de assinatura
MARK = (168, 226, 2012, 441)  # ícone + nome


def clean():
    a = np.array(Image.open(SRC).convert("RGBA")).astype(float)
    rgb, alpha = a[..., :3], a[..., 3]
    alpha = np.clip((alpha - 24) * 255 / (250 - 24), 0, 255)   # tira o halo quase invisível das bordas
    green = (rgb[..., 1] - rgb[..., 2]) > 120
    out = np.zeros_like(a)
    for i in range(3):
        out[..., i] = np.where(green, rgb[..., i], LIGHT[i])
    out[..., 3] = alpha
    return Image.fromarray(out.astype("uint8"), "RGBA")


def save(im, box, name, height=None, width=None):
    c = im.crop(box)
    w, h = c.size
    if height:
        c = c.resize((round(w * height / h), height), Image.LANCZOS)
    elif width:
        c = c.resize((width, round(h * width / w)), Image.LANCZOS)
    c.save(os.path.join(IMG, name), "WEBP", quality=92, method=6)
    print(name, c.size, os.path.getsize(os.path.join(IMG, name)) // 1024, "KB")
    return c.size


def tile(im, size, radius):
    """Ícone (os cantos) sobre quadrado escuro, para favicon e ícone de celular."""
    icon = im.crop((168, 226, 400, 441))
    t = Image.new("RGBA", (size, size), DARK + (255,))
    k = size * 0.60 / icon.size[0]
    icon = icon.resize((round(icon.size[0] * k), round(icon.size[1] * k)), Image.LANCZOS)
    t.alpha_composite(icon, ((size - icon.size[0]) // 2, (size - icon.size[1]) // 2))
    if radius:
        m = Image.new("L", (size, size), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, size - 1, size - 1), radius, fill=255)
        t.putalpha(m)
    return t


if __name__ == "__main__":
    im = clean()
    save(im, MARK, "logo-sm.webp", height=64)       # cabeçalho (exibido a 32 px de altura, 2x)
    save(im, FULL, "logo-full.webp", width=1844)     # rodapé
    big = tile(im, 512, 112)
    big.resize((64, 64), Image.LANCZOS).save(os.path.join(ROOT, "src", "favicon.png"))
    big.save(os.path.join(ROOT, "src", "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
    tile(im, 180, 0).convert("RGB").save(os.path.join(ROOT, "src", "apple-touch-icon.png"))
    print("favicon.png, favicon.ico, apple-touch-icon.png")
