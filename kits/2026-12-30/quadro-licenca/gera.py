import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', 'scripts'))
from quadro_parado import montar, caixa
def chao(x, y): return f'<path d="M{x+10},{y+330} L{x+430},{y+330}" stroke-width="3.2"/>'
def esq(x, y):
    s = chao(x, y)
    s += f'<rect x="{x+70}" y="{y+160}" width="200" height="170"/>'
    for i in range(1, 4): s += f'<path d="M{x+70},{y+160+i*42} h200" stroke-width="2.2"/>'
    for i in range(1, 4): s += f'<path d="M{x+70+i*50},{y+160} v170" stroke-width="2.2"/>'
    s += f'<g transform="rotate(-14 {x+220} {y+245})"><rect x="{x+20}" y="{y+220}" width="400" height="50" fill="#F3EFE6"/>'
    for i in range(10): s += f'<path d="M{x+30+i*40},{y+222} l20,46" stroke-width="3"/>'
    s += f'<rect x="{x+120}" y="{y+226}" width="200" height="38" fill="#F3EFE6"/><text x="{x+220}" y="{y+256}" class="nota" style="text-anchor:middle">EMBARGADA</text></g>'
    s += f'<rect x="{x+320}" y="{y+110}" width="90" height="80" fill="#F3EFE6"/><path d="M{x+320},{y+132} h90" stroke-width="2.4"/><text x="{x+365}" y="{y+175}" class="nota" style="text-anchor:middle">?!</text>'
    return s + caixa(x+20, y+430, 250, 52, 'OBRA PARADA')
def dir_(x, y):
    s = chao(x, y)
    for i, t in enumerate(['LP', 'LI', 'LO']):
        bx = x+30+i*135
        s += f'<rect x="{bx}" y="{y+110}" width="95" height="60" rx="8" fill="#F3EFE6"/><text x="{bx+47}" y="{y+152}" class="fs" style="text-anchor:middle">{t}</text>'
        if i < 2: s += f'<path d="M{bx+100},{y+140} h28 m-10,-8 l10,8 l-10,8" stroke-width="3"/>'
    s += f'<rect x="{x+120}" y="{y+200}" width="200" height="130" fill="#F3EFE6"/><path d="M{x+110},{y+202} L{x+220},{y+178} L{x+330},{y+202}"/>'
    for r in range(2):
        for c in range(4): s += f'<rect x="{x+140+c*45}" y="{y+222+r*50}" width="24" height="28" stroke-width="2.4"/>'
    return s + caixa(x+20, y+430, 300, 52, 'OBRA NO PRAZO')
montar(['COMECEI ANTES', 'DA LICENÇA.', 'A OBRA PAROU.', 'O PRAZO, NÃO.'], 'SEM LICENÇA', 'COM LICENÇA', esq, dir_, sys.argv[1])
