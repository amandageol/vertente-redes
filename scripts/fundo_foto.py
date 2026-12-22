#!/usr/bin/env python3
"""Fundo 1080x1920 com foto real sob véu verde da Vertente (#3E7028, opacidade 0.68), como nos carrosséis.
Uso: python3 scripts/fundo_foto.py foto.jpg saida.png [quadro.jpg]
Com quadro.jpg (arte 1080x1350), recorta o papel com cantos arredondados e centraliza sobre o fundo."""
import sys
from PIL import Image, ImageDraw, ImageOps
W, H = 1080, 1920
foto = ImageOps.exif_transpose(Image.open(sys.argv[1])).convert("RGB")
s = max(W / foto.width, H / foto.height)
foto = foto.resize((round(foto.width * s), round(foto.height * s)), Image.LANCZOS)
l, t = (foto.width - W) // 2, (foto.height - H) // 2
fundo = foto.crop((l, t, l + W, t + H))
fundo = Image.blend(fundo, Image.new("RGB", (W, H), (0x3E, 0x70, 0x28)), 0.68)
if len(sys.argv) > 3:
    q = Image.open(sys.argv[3]).convert("RGB")
    papel = q.crop((38, 30, 1058, 1320))
    m = Image.new("L", papel.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, papel.width - 1, papel.height - 1), 34, fill=255)
    fundo.paste(papel, ((W - papel.width) // 2, (H - papel.height) // 2), m)
fundo.save(sys.argv[2])
