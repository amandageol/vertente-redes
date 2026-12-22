import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', 'scripts'))
from quadro_parado import montar, caixa
def cal(x, y, marca):
    s = f'<rect x="{x}" y="{y}" width="130" height="120" fill="#F3EFE6"/><path d="M{x},{y+28} h130 M{x+30},{y-10} v20 M{x+100},{y-10} v20" stroke-width="2.6"/>'
    for r in range(3):
        for c in range(4): s += f'<rect x="{x+12+c*29}" y="{y+40+r*25}" width="18" height="16" stroke-width="1.8"/>'
    if marca == 'x': s += f'<circle cx="{x+80}" cy="{y+73}" r="20" stroke-width="3.2"/><path d="M{x+20},{y+40} l90,72 M{x+110},{y+40} l-90,72" stroke-width="4"/>'
    else: s += f'<circle cx="{x+80}" cy="{y+73}" r="20" stroke-width="3.2"/>'
    return s
def esq(x, y):
    s = f'<rect x="{x+40}" y="{y+250}" width="200" height="110" fill="#F3EFE6"/><path d="M{x+40},{y+305} h200 M{x+125},{y+275} h30 M{x+125},{y+330} h30" stroke-width="2.6"/>'
    s += f'<g transform="rotate(-8 {x+140} {y+220})"><rect x="{x+70}" y="{y+180}" width="140" height="75" fill="#F3EFE6"/><text x="{x+140}" y="{y+215}" class="cam" style="font-size:20px">CONDICIONANTES</text>'
    s += f'<path d="M{x+85},{y+232} h110" stroke-width="2"/></g>'
    s += cal(x+280, y+150, 'x')
    return s + caixa(x+20, y+430, 290, 52, 'PRAZO VENCIDO')
def dir_(x, y):
    s = f'<rect x="{x+40}" y="{y+130}" width="200" height="230" fill="#F3EFE6"/><text x="{x+140}" y="{y+165}" class="cam" style="font-size:20px">CONDICIONANTES</text>'
    for i in range(5):
        yy = y + 195 + i * 34
        s += f'<rect x="{x+58}" y="{yy-16}" width="20" height="20" stroke-width="2.2"/><path d="M{x+61},{yy-6} l6,7 l12,-16" stroke-width="3"/><path d="M{x+92},{yy-6} h125" stroke-width="2.2"/>'
    s += cal(x+280, y+150, 'v')
    return s + caixa(x+20, y+430, 340, 52, 'RENOVAÇÃO EM DIA')
montar(['A LICENÇA SAIU.', 'AS CONDICIONANTES', 'FICARAM NA', 'GAVETA.'], 'SEM CONTROLE', 'COM CONTROLE', esq, dir_, sys.argv[1])
