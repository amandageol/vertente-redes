import random, math
random.seed(7)
W,H=1080,1350
def head(ox,oy,sad):
    # perfil voltado para a esquerda, coordenadas relativas ao painel
    p=f"M{ox+150},{oy+470} C{ox+150},{oy+420} {ox+140},{oy+400} {ox+120},{oy+390} C{ox+95},{oy+380} {ox+70},{oy+385} {ox+68},{oy+365} C{ox+66},{oy+352} {ox+75},{oy+345} {ox+72},{oy+335} C{ox+60},{oy+330} {ox+62},{oy+318} {ox+72},{oy+312} C{ox+60},{oy+300} {ox+40},{oy+290} {ox+62},{oy+262} C{ox+75},{oy+245} {ox+85},{oy+230} {ox+90},{oy+200} C{ox+95},{oy+110} {ox+170},{oy+60} {ox+255},{oy+62} C{ox+350},{oy+64} {ox+410},{oy+140} {ox+405},{oy+235} C{ox+400},{oy+320} {ox+350},{oy+360} {ox+345},{oy+400} C{ox+342},{oy+430} {ox+350},{oy+455} {ox+360},{oy+470}"
    eye=f'<circle cx="{ox+110}" cy="{oy+262}" r="6" fill="#214215"/>'
    if sad: m=f'<path d="M{ox+92},{oy+335} q14,-16 28,0" />'
    else: m=f'<path d="M{ox+95},{oy+318} q16,16 34,-2" />'
    return f'<path d="{p}"/>'+eye+m
def scribble(cx,cy,rx,ry,n=70):
    pts=[(cx+rx*random.uniform(0.25,1)*math.cos(a), cy+ry*random.uniform(0.25,1)*math.sin(a)) for a in [random.uniform(0,2*math.pi) for _ in range(n)]]
    d=f"M{pts[0][0]:.0f},{pts[0][1]:.0f}"
    for i in range(1,n-2,3):
        d+=f" C{pts[i][0]:.0f},{pts[i][1]:.0f} {pts[i+1][0]:.0f},{pts[i+1][1]:.0f} {pts[i+2][0]:.0f},{pts[i+2][1]:.0f}"
    return f'<path d="{d}" stroke-width="3"/>'
def strata(cx,cy,rx,ry):
    cid="br"
    out=f'<clipPath id="{cid}"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/></clipPath><g clip-path="url(#{cid})">'
    top=cy-ry; bands=6; h=2*ry/bands
    ys=[top+h*i for i in range(bands+1)]
    for i,y in enumerate(ys[1:-1]):
        out+=f'<path d="M{cx-rx-10},{y:.0f} q{rx*0.5:.0f},{-8 if i%2 else 8} {rx:.0f},0 t{rx:.0f},0 t{rx*0.4:.0f},0" stroke-width="3"/>'
    # texturas por camada
    for i in range(bands):
        y0,y1=ys[i]+8,ys[i+1]-8
        if i in (0,3):  # areia: pontos
            for _ in range(60):
                x=random.uniform(cx-rx,cx+rx); y=random.uniform(y0,y1)
                out+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2" fill="#214215" stroke="none"/>'
        elif i in (1,4):  # argila: traços horizontais
            for _ in range(22):
                x=random.uniform(cx-rx,cx+rx-20); y=random.uniform(y0,y1)
                out+=f'<path d="M{x:.0f},{y:.0f} h18" stroke-width="2.4"/>'
        else:  # rocha: blocos
            for x in range(int(cx-rx),int(cx+rx),36):
                out+=f'<path d="M{x},{y0:.0f} v{y1-y0:.0f}" stroke-width="2.4"/>'
    out+='</g>'+f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" stroke-width="3.5"/>'
    return out
pw,ph=440,500; y0=640; x1,x2=75,565
def house(x,y,ang=0,cracks=False):
    g=f'<g transform="rotate({ang} {x+40} {y+60})"><rect x="{x}" y="{y+30}" width="80" height="60"/><path d="M{x-8},{y+32} L{x+40},{y} L{x+88},{y+32}"/><rect x="{x+30}" y="{y+58}" width="20" height="32"/><rect x="{x+10}" y="{y+42}" width="14" height="12"/>'
    if cracks: g+=f'<path d="M{x+62},{y+34} l-6,12 l8,8 l-7,12 l6,10" stroke-width="2.5"/>'
    return g+'</g>'
def deslizado(x,y):
    o=''
    o+=f'<path d="M{x+10},{y+190} L{x+150},{y+190}"/>'
    # cicatriz (escarpa)
    o+=f'<path d="M{x+150},{y+190} C{x+165},{y+220} {x+170},{y+255} {x+195},{y+280}"/>'
    # massa deslizada com lombadas
    o+=f'<path d="M{x+195},{y+280} C{x+225},{y+295} {x+245},{y+318} {x+272},{y+318} C{x+300},{y+316} {x+305},{y+322} {x+325},{y+328} C{x+350},{y+336} {x+360},{y+352} {x+378},{y+366} C{x+400},{y+384} {x+420},{y+420} {x+432},{y+452}"/>'
    # superficie original tracejada
    o+=f'<path d="M{x+150},{y+190} L{x+432},{y+452}" stroke-dasharray="10 10" stroke-width="2.4"/>'
    # blocos e torroes
    for bx,by in [(250,306),(290,306),(330,318),(360,340),(388,362),(405,392),(415,420)]:
        o+=f'<path d="M{x+bx},{y+by} l12,-6 l10,8 l-6,10 l-14,-2 z" stroke-width="2.4"/>'
    # trincas de tracao no topo
    for cx in (70,105):
        o+=f'<path d="M{x+cx},{y+190} l6,14 l6,-14" stroke-width="2.4"/>'
    o+=house(x+60,y+98,9,True)
    o+=f'<text x="{x+30}" y="{y+462}" class="fs">FS = 1,1</text>'
    # arvore tombada
    o+=f'<path d="M{x+300},{y+312} L{x+352},{y+282}" stroke-width="4"/>'
    o+=f'<path d="M{x+350},{y+282} c10,-22 40,-20 42,0 c18,4 14,30 -6,30 c-6,14 -34,10 -36,-6 c-16,-2 -14,-20 0,-24" stroke-width="2.6"/>'
    # chuva
    for rx in range(210,420,38):
        for ry in (120,155):
            o+=f'<path d="M{x+rx+(ry%2)*12},{y+ry} l-8,16" stroke-width="2.2"/>'
    return o
def seguro(x,y):
    o=''
    pts=[(10,190),(140,190),(195,262),(250,262),(305,334),(360,334),(415,406),(432,406)]
    o+='<path d="M'+' L'.join(f'{x+a},{y+b}' for a,b in pts)+'"/>'
    # canaletas nas bermas
    for bx,by in [(222,262),(332,334)]:
        o+=f'<path d="M{x+bx-11},{y+by} q11,16 22,0" stroke-width="2.6"/>'
    # grama nos taludes
    for (a,b),(c,d) in [((140,190),(195,262)),((250,262),(305,334)),((360,334),(415,406))]:
        for t in (0.2,0.45,0.7):
            gx=x+a+(c-a)*t; gy=y+b+(d-b)*t
            o+=f'<path d="M{gx:.0f},{gy:.0f} l-4,-12 M{gx:.0f},{gy:.0f} l2,-14 M{gx:.0f},{gy:.0f} l8,-10" stroke-width="2.2"/>'
    # drenagem de topo e casa recuada da crista
    o+=f'<path d="M{x+118},{y+190} q8,12 16,0" stroke-width="2.4"/>'
    # solo grampeado: grampos inclinados com placa na face e revestimento
    for (a,b),(c,d) in [((140,190),(195,262)),((250,262),(305,334)),((360,334),(415,406))]:
        o+=f'<path d="M{x+a-5},{y+b+4} L{x+c-5},{y+d+4}" stroke-width="2.2"/>'
        for t in (0.3,0.72):
            gx=x+a+(c-a)*t; gy=y+b+(d-b)*t
            o+=f'<path d="M{gx:.0f},{gy:.0f} l-78,22" stroke-width="2.6"/>'
            o+=f'<rect x="{gx-6:.0f}" y="{gy-6:.0f}" width="12" height="12" fill="#F3EFE6" stroke-width="2.4"/>'
    o+=f'<text x="{x+30}" y="{y+462}" class="fs">FS = 1,5</text>'
    o+=house(x+25,y+100,0,False)
    # sol
    o+=f'<circle cx="{x+360}" cy="{y+150}" r="26"/>'
    for k in range(8):
        a=k*math.pi/4; o+=f'<path d="M{x+360+36*math.cos(a):.0f},{y+150+36*math.sin(a):.0f} L{x+360+50*math.cos(a):.0f},{y+150+50*math.sin(a):.0f}" stroke-width="2.4"/>'
    return o
L=f'<rect x="{x1}" y="{y0}" width="{pw}" height="{ph}"/>'+f'<text x="{x1+pw/2}" y="{y0+70}" class="lab">SEM MIGO</text>'+deslizado(x1,y0)
R=f'<rect x="{x2}" y="{y0}" width="{pw}" height="{ph}"/>'+f'<text x="{x2+pw/2}" y="{y0+70}" class="lab">COMIGO</text>'+seguro(x2,y0)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs><filter id="rough"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="4"/></filter>
<filter id="paper"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="3" seed="9"/><feColorMatrix values="0 0 0 0 0.45  0 0 0 0 0.42  0 0 0 0 0.36  0 0 0 0.06 0"/></filter></defs>
<rect width="{W}" height="{H}" fill="#3E7028"/>
<rect x="38" y="30" width="{W-60}" height="{H-60}" rx="34" fill="#F3EFE6"/>
<rect x="38" y="30" width="{W-60}" height="{H-60}" rx="34" filter="url(#paper)"/>
<g fill="none" stroke="#214215" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" filter="url(#rough)">
<text x="95" y="175" class="big">CANSEI DE ANÚNCIO</text>
<text x="95" y="285" class="big">FEITO COM IA.</text>
<text x="95" y="395" class="big">AQUI ESTÁ O MEU:</text>
<text x="95" y="525" class="big">SOU GEÓLOGA</text>
<path d="M95,548 Q420,540 760,550" />
<path d="M150,600 Q540,592 960,600" />
{L}{R}
</g>
<text x="{W-80}" y="{H-58}" class="sig">@vertentegeotecniameioambiente</text>
<style>text{{font-family:'Patrick Hand',cursive;fill:#214215;stroke:none}}.big{{font-size:112px;letter-spacing:3px}}.lab{{font-size:62px;text-anchor:middle}}.tag{{font-size:40px;text-anchor:middle}}.fs{{font-size:46px}}.sig{{font-size:26px;text-anchor:end;fill:#3E7028}}</style>
</svg>'''
open('/tmp/claude-0/-home-user/248d058b-69c1-5b48-b7d9-e9de249e01c8/scratchpad/trend/t.html','w').write(f'''<html><head><link href="https://fonts.googleapis.com/css2?family=Patrick+Hand&display=swap" rel="stylesheet"><style>body{{margin:0}}</style></head><body>{svg}</body></html>''')
