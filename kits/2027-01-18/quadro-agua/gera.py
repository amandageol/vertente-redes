import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', 'scripts'))
from quadro_parado import montar, caixa
def esq(x, y):
    s = f'<path d="M{x+50},{y+160} L{x+70},{y+340} H{x+170} L{x+190},{y+160}" stroke-width="3.4"/>'
    s += f'<path d="M{x+56},{y+205} q20,-8 42,0 t42,0 t44,0" stroke-width="2.6" stroke="#3E7028"/>'
    s += f'<circle cx="{x+305}" cy="{y+230}" r="72" fill="#F3EFE6"/><path d="M{x+356},{y+282} l52,52" stroke-width="9"/>'
    for dx, dy, r in [(-30,-20,20),(15,-35,-30),(20,10,10),(-20,25,40),(35,30,-15)]:
        s += f'<g transform="rotate({r} {x+305+dx} {y+230+dy})"><rect x="{x+305+dx-11}" y="{y+230+dy-5}" width="22" height="10" rx="5" stroke-width="2.4"/></g>'
    s += f'<path d="M{x+110},{y+260} m-4,0 a4,4 0 1,0 8,0 a4,4 0 1,0 -8,0" stroke-width="2"/>'
    return s + caixa(x+20, y+430, 260, 52, 'PARECE LIMPA')
def dir_(x, y):
    s = f'<rect x="{x+60}" y="{y+200}" width="90" height="140" rx="12" fill="#F3EFE6"/><rect x="{x+78}" y="{y+170}" width="54" height="30" fill="#F3EFE6"/>'
    s += f'<path d="M{x+64},{y+240} q22,-8 41,0 t41,0" stroke-width="2.4" stroke="#3E7028"/><rect x="{x+64}" y="{y+270}" width="82" height="34" fill="#F3EFE6" stroke-width="2.4"/>'
    s += f'<text x="{x+105}" y="{y+294}" class="cam" style="font-size:16px">AMOSTRA</text>'
    s += f'<g transform="rotate(-5 {x+310} {y+250})"><rect x="{x+215}" y="{y+150}" width="180" height="200" fill="#F3EFE6"/>'
    s += f'<text x="{x+305}" y="{y+192}" class="nota" style="text-anchor:middle">LAUDO</text>'
    for i in range(4): s += f'<path d="M{x+238},{y+218+i*22} h120" stroke-width="2.2"/>'
    s += f'<path d="M{x+275},{y+318} l18,18 l38,-40" stroke-width="5"/></g>'
    return s + caixa(x+20, y+430, 300, 52, 'LAUDO CONFORME')
montar(['A ÁGUA É', 'CRISTALINA.', 'O LAUDO,', 'NÃO.'], 'SEM ANÁLISE', 'COM ANÁLISE', esq, dir_, sys.argv[1])
