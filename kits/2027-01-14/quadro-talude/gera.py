import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', 'scripts'))
from quadro_parado import montar, caixa
def casa(x, y):
    return (f'<rect x="{x}" y="{y-50}" width="60" height="50" fill="#F3EFE6"/><path d="M{x-8},{y-48} L{x+30},{y-78} L{x+68},{y-48}"/>')
def esq(x, y):
    s = f'<path d="M{x+10},{y+160} L{x+210},{y+160} L{x+228},{y+360} L{x+430},{y+360}" stroke-width="3.4"/>'
    s += casa(x+50, y+160)
    s += f'<path d="M{x+150},{y+160} Q{x+165},{y+300} {x+290},{y+360}" stroke-dasharray="10 8" stroke-width="2.6"/>'
    s += f'<path d="M{x+228},{y+360} q30,-40 70,-6 q20,10 10,6" stroke-width="3"/>'
    s += f'<path d="M{x+205},{y+200} l30,40 m-14,0 l14,0 l0,-14" stroke-width="3"/>'
    s += f'<text x="{x+340}" y="{y+230}" class="fs" style="text-anchor:middle">FS = ?</text>'
    return s + caixa(x+20, y+430, 260, 52, 'CORTE A OLHO')
def dir_(x, y):
    s = f'<path d="M{x+10},{y+160} L{x+130},{y+160} L{x+215},{y+255} L{x+260},{y+255} L{x+340},{y+360} L{x+430},{y+360}" stroke-width="3.4"/>'
    s += casa(x+40, y+160)
    s += f'<path d="M{x+228},{y+255} v-10 M{x+246},{y+255} v-10" stroke-width="2.4"/><path d="M{x+228},{y+250} q9,8 18,0" stroke-width="2" stroke="#3E7028"/>'
    for i in range(4): s += f'<path d="M{x+150+i*16},{y+185+i*18} l10,-6" stroke-width="2.2" stroke="#3E7028"/>'
    s += f'<text x="{x+335}" y="{y+230}" class="fs" style="text-anchor:middle">FS = 1,5</text>'
    s += f'<text x="{x+238}" y="{y+300}" class="cam" style="font-size:22px">BERMA</text>'
    return s + caixa(x+20, y+430, 330, 52, 'CORTE CALCULADO')
montar(['O CORTE FICOU', 'BONITO.', 'O FATOR DE', 'SEGURANÇA, NÃO.'], 'SEM ANÁLISE', 'COM ANÁLISE', esq, dir_, sys.argv[1])
