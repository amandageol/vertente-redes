import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', 'scripts'))
from quadro_parado import montar, caixa
def poco(x, y, nivel):
    s = f'<path d="M{x+10},{y+140} L{x+430},{y+140}" stroke-width="3.2"/>'
    s += f'<path d="M{x+90},{y+120} V{y+420} M{x+130},{y+120} V{y+420}" stroke-width="3.2"/>'
    s += f'<path d="M{x+92},{y+nivel} h36" stroke-width="2.6" stroke="#3E7028"/><path d="M{x+104},{y+nivel-10} l6,8 l6,-8" stroke-width="2" stroke="#3E7028"/>'
    for i in range(4): s += f'<path d="M{x+93},{y+nivel+14+i*14} h34" stroke-width="1.6" stroke="#3E7028"/>' if y+nivel+14+i*14 < y+420 else ''
    return s
def bomba(x, y, yb):
    return f'<path d="M{x+110},{y+120} V{y+yb}" stroke-width="2"/><rect x="{x+98}" y="{y+yb}" width="24" height="44" rx="5" fill="#F3EFE6"/>'
def esq(x, y):
    s = poco(x, y, 395) + bomba(x, y, 300)
    s += f'<path d="M{x+150},{y+330} q20,-30 40,-60" stroke-width="2.4"/><text x="{x+290}" y="{y+250}" class="nota" style="text-anchor:middle">NÍVEL ABAIXO</text><text x="{x+290}" y="{y+284}" class="nota" style="text-anchor:middle">DA BOMBA</text>'
    s += f'<text x="{x+290}" y="{y+210}" class="lab" style="font-size:56px">?</text>'
    return s + caixa(x+20, y+430, 280, 52, 'BOMBA A SECO')
def dir_(x, y):
    s = poco(x, y, 230) + bomba(x, y, 330)
    gx, gy = x + 200, y + 175
    s += f'<rect x="{gx}" y="{gy}" width="200" height="190" fill="#F3EFE6"/><path d="M{gx+22},{gy+20} V{gy+165} H{gx+185}" stroke-width="2.6"/>'
    s += f'<path d="M{gx+24},{gy+30} C{gx+50},{gy+110} {gx+90},{gy+130} {gx+180},{gy+136}" stroke-width="3"/>'
    s += f'<text x="{gx+110}" y="{gy+60}" class="cam" style="font-size:20px">REBAIXAMENTO</text><text x="{gx+104}" y="{gy+186}" class="cam" style="font-size:20px">TEMPO</text>'
    return s + caixa(x+20, y+430, 310, 52, 'VAZÃO DEFINIDA')
montar(['O POÇO TEM', 'ÁGUA. QUANTA,', 'NINGUÉM', 'SABE.'], 'SEM TESTE', 'COM TESTE', esq, dir_, sys.argv[1])
