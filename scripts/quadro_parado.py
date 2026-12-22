#!/usr/bin/env python3
"""Gera a arte de "quadro parado" da Vertente (desenho de caderno, dois quadros) em HTML.
Uso como módulo: montar(linhas_titulo, lab_esq, lab_dir, corpo_esq, corpo_dir, saida_html)
corpo_* são funções (x, y) -> SVG, em coordenadas do quadro (440 x 500).
Renderize com: node <scratch>/r.js saida.html saida.jpg (Playwright, 1080x1350)."""
W, H = 1080, 1350
PW, PH, Y0, X1, X2 = 440, 500, 640, 75, 565
CSS = ("text{font-family:'Patrick Hand',cursive;fill:#214215;stroke:none}.big{font-size:112px;letter-spacing:3px}"
       ".lab{font-size:62px;text-anchor:middle}.tag{font-size:40px;text-anchor:middle}.fs{font-size:38px}"
       ".cam{font-size:24px;text-anchor:middle;letter-spacing:1px}.nota{font-size:30px}.sig{font-size:26px;text-anchor:end;fill:#3E7028}")


def caixa(x, y, w, h, texto, cls="fs"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#F3EFE6"/>'
            f'<text x="{x + w / 2}" y="{y + h * 0.7}" class="{cls}" style="text-anchor:middle">{texto}</text>')


def montar(linhas, lab_esq, lab_dir, corpo_esq, corpo_dir, saida):
    tit = "".join(f'<text x="95" y="{175 + 110 * i}" class="big">{t}</text>' for i, t in enumerate(linhas))
    ult = 175 + 110 * (len(linhas) - 1)
    larg = min(900, 60 * len(linhas[-1]) + 40)
    L = f'<rect x="{X1}" y="{Y0}" width="{PW}" height="{PH}"/><text x="{X1 + PW / 2}" y="{Y0 + 70}" class="lab">{lab_esq}</text>' + corpo_esq(X1, Y0)
    R = f'<rect x="{X2}" y="{Y0}" width="{PW}" height="{PH}"/><text x="{X2 + PW / 2}" y="{Y0 + 70}" class="lab">{lab_dir}</text>' + corpo_dir(X2, Y0)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs><filter id="rough"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="4"/></filter>
<filter id="paper"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="3" seed="9"/><feColorMatrix values="0 0 0 0 0.45  0 0 0 0 0.42  0 0 0 0 0.36  0 0 0 0.06 0"/></filter></defs>
<rect width="{W}" height="{H}" fill="#3E7028"/><rect x="38" y="30" width="{W - 60}" height="{H - 60}" rx="34" fill="#F3EFE6"/>
<rect x="38" y="30" width="{W - 60}" height="{H - 60}" rx="34" filter="url(#paper)"/>
<g fill="none" stroke="#214215" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" filter="url(#rough)">
{tit}<path d="M95,{ult + 23} Q{95 + larg / 2},{ult + 15} {95 + larg},{ult + 25}"/><path d="M150,600 Q540,592 960,600"/>{L}{R}</g>
<text x="{W - 80}" y="{H - 58}" class="sig">@vertentegeotecniameioambiente</text><style>{CSS}</style></svg>'''
    open(saida, "w", encoding="utf-8").write(
        '<html><head><link href="https://fonts.googleapis.com/css2?family=Patrick+Hand&display=swap" rel="stylesheet">'
        f'<style>body{{margin:0}}</style></head><body>{svg}</body></html>')
