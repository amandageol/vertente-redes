#!/usr/bin/env python3
"""Aplica a logo completa da Vertente no rodapé de uma arte de quadro parado (1080x1350).
Uso: python3 scripts/logo_quadro.py entrada.jpg saida.jpg"""
import os, sys
from PIL import Image
raiz = os.path.join(os.path.dirname(__file__), "..")
im = Image.open(sys.argv[1]).convert("RGB")
logo = Image.open(os.path.join(raiz, "assets", "logo.png")).convert("RGBA")
w = 340; logo = logo.resize((w, round(logo.height * w / logo.width)), Image.LANCZOS)
im.paste(logo, (82, 1290 - logo.height), logo)
im.save(sys.argv[2], quality=92)
