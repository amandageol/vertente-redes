import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', 'scripts'))
from quadro_parado import montar, caixa
k = 0.958
def sy(x): return 130 + (x - 60) * k
def esq(x, y):
    s = f'<path d="M{x+10},{y+130} L{x+60},{y+130} L{x+150},{y+sy(150):.0f} V{y+290} H{x+227} L{x+300},{y+360} L{x+430},{y+360}" stroke-width="3.4"/>'
    s += f'<rect x="{x+162}" y="{y+245}" width="56" height="45" fill="#F3EFE6"/><path d="M{x+155},{y+247} L{x+190},{y+222} L{x+225},{y+247}"/>'
    s += f'<path d="M{x+95},{y+150} l10,14 l-8,10 l12,16" stroke-width="2.6"/><path d="M{x+120},{y+172} l8,12 l-7,9" stroke-width="2.4"/>'
    s += f'<path d="M{x+60},{y+112} L{x+130},{y+180} m-16,-2 l16,2 l-2,-16" stroke-width="3"/>'
    for i in range(3): s += f'<path d="M{x+240+i*14},{y+300+i*8} q4,8 0,12" stroke-width="2.2" stroke="#3E7028"/>'
    s += f'<text x="{x+330}" y="{y+250}" class="lab" style="font-size:70px">!</text>'
    return s + caixa(x+20, y+430, 300, 52, 'CORTE SEM ESTUDO')
def dir_(x, y):
    s = f'<path d="M{x+10},{y+130} L{x+60},{y+130} L{x+300},{y+360} L{x+430},{y+360}" stroke-width="3.4"/>'
    for xi in range(75, 295, 20): s += f'<path d="M{x+xi},{y+sy(xi)+6:.0f} l-14,26" stroke-width="2" stroke="#3E7028"/>'
    s += f'<path d="M{x+300},{y+360} V{y+120}" stroke-dasharray="8 8" stroke-width="2.2"/>'
    s += f'<text x="{x+105}" y="{y+330}" class="nota" style="text-anchor:middle">RISCO ALTO</text>'
    s += f'<rect x="{x+330}" y="{y+305}" width="60" height="55" fill="#F3EFE6"/><path d="M{x+322},{y+307} L{x+360},{y+278} L{x+398},{y+307}"/>'
    s += f'<text x="{x+365}" y="{y+250}" class="nota" style="text-anchor:middle">APTA</text>'
    return s + caixa(x+20, y+430, 330, 52, 'CASA NA ÁREA APTA')
montar(['O MORRO ESTÁ', 'ALI HÁ MILÊNIOS.', 'A CASA,', 'HÁ DOIS ANOS.'], 'SEM MAPA', 'COM MAPA', esq, dir_, sys.argv[1])
