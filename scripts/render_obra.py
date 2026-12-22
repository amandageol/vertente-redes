#!/usr/bin/env python3
"""Imagem ilustrativa da obra pronta, montada sobre a própria foto (1080x1350).
Uso: python3 scripts/render_obra.py base.jpg saida.jpg ops.json
ops: lista de {"op": "concreto"|"grama"|"tela"|"canaleta"|"escada"|"barbacas"|"colar"|"borrar", ...}
  concreto: poly, juntas (bool, padrão true), frente (altura da face frontal, opcional)
  grama: poly | tela: poly, passo | canaleta: linha, largura | escada: linha, largura
  barbacas: pontos | colar: caixa [x0,y0,x1,y1] (recoloca a foto original por cima) | borrar: caixa"""
import json, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
rng = np.random.default_rng(7)
base = Image.open(sys.argv[1]).convert("RGB"); W, H = base.size
orig = base.copy(); out = base.copy(); ops = json.load(open(sys.argv[3], encoding="utf-8"))

def mascara(poly):
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon([tuple(p) for p in poly], fill=255); return m

def ruido(s, b):
    n = rng.normal(0, 1, (H, W))
    return np.asarray(Image.fromarray(((n * s) + 128).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(b))).astype(np.float32) - 128

def pontos_dentro(m, n):
    a = np.asarray(m) > 0; ys, xs = np.nonzero(a)
    if len(xs) == 0: return []
    i = rng.integers(0, len(xs), n); return list(zip(xs[i], ys[i]))

for o in ops:
    k = o["op"]
    if k == "concreto":
        m = mascara(o["poly"]); yy, xx = np.mgrid[0:H, 0:W]
        c = np.zeros((H, W, 3), np.float32) + np.array(o.get("cor", [172, 168, 159]), np.float32)
        c += ruido(20, 1.2)[..., None] * 0.7 + ruido(40, 18)[..., None] * 0.25
        ys = [p[1] for p in o["poly"]]; y0, y1 = min(ys), max(ys)
        c *= (0.93 + 0.1 * ((yy - y0) / max(1, y1 - y0)).clip(0, 1))[..., None]
        if o.get("juntas", True):
            for y in range(int(y0), int(y1), 66): c[np.abs(yy - y) < 1.5] *= 0.72
            for x in range(90, W, 180): c[np.abs(xx - x) < 1.5] *= 0.72
        if o.get("luz"):
            xs_ = [p[0] for p in o["poly"]]; x0_, x1_ = min(xs_), max(xs_)
            c *= (1.08 - 0.22 * ((xx - x0_) / max(1, x1_ - x0_)).clip(0, 1))[..., None]
        out = Image.composite(Image.fromarray(c.clip(0, 255).astype(np.uint8)), out, m)
        if o.get("borda"):
            b = Image.new("L", (W, H), 0); ImageDraw.Draw(b).line([tuple(p) for p in o["poly"] + o["poly"][:1]], fill=160, width=10)
            out = Image.composite(Image.new("RGB", (W, H), (60, 58, 54)), out, b.filter(ImageFilter.GaussianBlur(4)))
        if o.get("frente"):
            p = o["poly"]; fr = [p[-1], p[-2], [p[-2][0], p[-2][1] + o["frente"]], [p[-1][0], p[-1][1] + o["frente"]]]
            ImageDraw.Draw(out).polygon([tuple(q) for q in fr], fill=(120, 117, 110))
    elif k == "grama":
        m = mascara(o["poly"]); yy, xx = np.mgrid[0:H, 0:W]
        g = np.zeros((H, W, 3), np.float32) + np.array([78, 104, 48], np.float32)
        g += ruido(30, 2.5)[..., None] * np.array([0.45, 0.6, 0.3]) + ruido(60, 25)[..., None] * np.array([0.25, 0.3, 0.15])
        out = Image.composite(Image.fromarray(g.clip(0, 255).astype(np.uint8)), out, m)
        d = ImageDraw.Draw(out, "RGBA"); cores = [[64, 90, 40], [96, 124, 58], [112, 138, 70], [54, 78, 34], [120, 128, 72]]
        for x, y in pontos_dentro(m, int(np.asarray(m).sum() / 255 / 45)):
            h = rng.uniform(7, 18); dx = rng.uniform(-5, 5); c = tuple(cores[rng.integers(0, 5)]) + (185,)
            d.line([(x, y), (x + dx, y - h)], fill=c, width=2)
        sm = Image.new("L", (W, H), 0); ImageDraw.Draw(sm).line([tuple(p) for p in o["poly"][:2]], fill=80, width=18)
        out = Image.composite(Image.new("RGB", (W, H), (36, 38, 32)), out, sm.filter(ImageFilter.GaussianBlur(8)))
    elif k == "tela":
        m = mascara(o["poly"]); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); s = o.get("passo", 46)
        for x in range(-H, W + H, s):
            d.line([(x, 0), (x + H, H)], fill=(205, 208, 210, 150), width=2); d.line([(x, H), (x + H, 0)], fill=(205, 208, 210, 150), width=2)
        for y in range(60, H, 190):
            for x in range(70 + (y // 190 % 2) * 95, W, 190):
                d.rectangle([x - 13, y - 13, x + 13, y + 13], fill=(150, 152, 150, 255), outline=(225, 225, 222, 255), width=2)
                d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(70, 70, 68, 255))
        lay.putalpha(Image.fromarray((np.asarray(lay.getchannel("A")).astype(np.float32) * (np.asarray(m) / 255)).astype(np.uint8)))
        out = Image.alpha_composite(out.convert("RGBA"), lay).convert("RGB")
    elif k in ("canaleta", "escada"):
        d = ImageDraw.Draw(out); ln = [tuple(p) for p in o["linha"]]; w = o.get("largura", 26)
        d.line(ln, fill=(192, 188, 180), width=w, joint="curve"); d.line(ln, fill=(90, 88, 84), width=max(4, w // 2), joint="curve")
        if k == "escada":
            for (x0, y0), (x1, y1) in zip(ln, ln[1:]):
                n = int(((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5 // 34)
                for i in range(1, n):
                    x = x0 + (x1 - x0) * i / n; y = y0 + (y1 - y0) * i / n
                    d.line([(x - w / 2, y), (x + w / 2, y)], fill=(200, 196, 188), width=4)
    elif k == "barbacas":
        d = ImageDraw.Draw(out, "RGBA")
        for x, y in o["pontos"]:
            d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=(58, 56, 52, 255), outline=(205, 201, 193, 255), width=3)
            d.line([(x, y + 13), (x, y + 32)], fill=(110, 108, 100, 80), width=6)
    elif k == "colar":
        x0, y0, x1, y1 = o["caixa"]; out.paste(orig.crop((x0, y0, x1, y1)), (x0, y0))
    elif k == "borrar":
        x0, y0, x1, y1 = o["caixa"]; out.paste(out.crop((x0, y0, x1, y1)).filter(ImageFilter.GaussianBlur(14)), (x0, y0))
out.filter(ImageFilter.GaussianBlur(0.5)).save(sys.argv[2], quality=94)
