import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', 'scripts'))
from quadro_parado import montar, caixa
def poco(x, y):
    s = f'<path d="M{x+10},{y+300} L{x+430},{y+300}" stroke-width="3.2"/>'
    for i in range(14): s += f'<path d="M{x+20+i*30},{y+330+(i%3)*40} h14" stroke-width="2"/>'
    s += f'<path d="M{x+135},{y+262} V{y+480} M{x+165},{y+262} V{y+480}" stroke-width="3.2"/>'
    s += f'<rect x="{x+118}" y="{y+232}" width="64" height="32" fill="#F3EFE6"/><path d="M{x+182},{y+248} h70 v40" stroke-width="3"/>'
    s += f'<path d="M{x+242},{y+300} q10,14 20,0 M{x+262},{y+312} q8,12 16,0" stroke-width="2.4"/>'
    for i in range(5): s += f'<path d="M{x+142},{y+400+i*16} h16" stroke-width="2" stroke="#3E7028"/>'
    return s
def doc(x, y, l1, l2, marca):
    s = f'<g transform="rotate(-6 {x+80} {y+90})"><rect x="{x}" y="{y}" width="170" height="190" fill="#F3EFE6"/>'
    s += f'<text x="{x+85}" y="{y+44}" class="nota" style="text-anchor:middle">{l1}</text><text x="{x+85}" y="{y+78}" class="nota" style="text-anchor:middle">{l2}</text>'
    for i in range(3): s += f'<path d="M{x+22},{y+105+i*22} h126" stroke-width="2.2"/>'
    s += (f'<path d="M{x+60},{y+150} l50,30 M{x+110},{y+150} l-50,30" stroke-width="5"/>' if marca == 'x' else f'<path d="M{x+58},{y+160} l18,18 l36,-38" stroke-width="5"/>')
    return s + '</g>'
def esq(x, y): return poco(x, y) + doc(x+240, y+100, 'AUTO DE', 'INFRAÇÃO', 'x') + caixa(x+20, y+430, 320, 52, 'USO SEM OUTORGA')
def dir_(x, y): return poco(x, y) + doc(x+240, y+100, 'OUTORGA', 'VÁLIDA', 'v') + caixa(x+20, y+430, 320, 52, 'VAZÃO E PRAZO OK')
montar(['MEU POÇO É', 'PEQUENO.', 'A MULTA', 'NÃO FOI.'], 'SEM OUTORGA', 'COM OUTORGA', esq, dir_, sys.argv[1])
