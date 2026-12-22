import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', 'scripts'))
from quadro_parado import montar, caixa
def base(x, y):
    s = f'<path d="M{x+10},{y+330} L{x+340},{y+330}" stroke-width="3.2"/>'
    s += f'<path d="M{x+345},{y+100} q-20,60 0,115 t0,115 t0,115 t-5,45" stroke-width="3"/><path d="M{x+425},{y+100} q-20,60 0,115 t0,115 t0,115 t-5,45" stroke-width="3"/>'
    for i in range(6): s += f'<path d="M{x+370},{y+130+i*60} q12,-8 24,0" stroke-width="2.4" stroke="#3E7028"/>'
    s += f'<rect x="{x+185}" y="{y+110}" width="150" height="320" stroke-dasharray="10 10" stroke-width="2.4"/><text x="{x+260}" y="{y+150}" class="fs" style="text-anchor:middle">APP</text>'
    return s
def casa(x, y):
    return (f'<rect x="{x}" y="{y+250}" width="90" height="80" fill="#F3EFE6"/><path d="M{x-10},{y+252} L{x+45},{y+215} L{x+100},{y+252}"/>'
            f'<rect x="{x+35}" y="{y+290}" width="20" height="40" stroke-width="2.4"/>')
def esq(x, y): return base(x, y) + casa(x+215, y) + f'<text x="{x+260}" y="{y+205}" class="fs" style="text-anchor:middle">!</text>' + caixa(x+20, y+430, 290, 52, 'DENTRO DA APP')
def dir_(x, y):
    s = base(x, y) + casa(x+45, y)
    s += f'<path d="M{x+185},{y+370} H{x+340} m-14,-10 l14,10 l-14,10 M{x+199},{y+360} l-14,10 l14,10" stroke-width="3"/><text x="{x+262}" y="{y+405}" class="nota" style="text-anchor:middle">30 m</text>'
    return s + caixa(x+20, y+430, 270, 52, 'FORA DA APP')
montar(['LOTE COM VISTA', 'PARA O RIO.', 'A APP VEIO', 'JUNTO.'], 'SEM ESTUDO', 'COM ESTUDO', esq, dir_, sys.argv[1])
