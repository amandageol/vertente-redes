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
def perfil(x,y):
    o=''
    gs=y+215
    o+=f'<path d="M{x+8},{gs} L{x+432},{gs}" stroke-width="3.2"/>'
    o+=f'<path d="M{x+8},{y+262} q110,-6 212,0 t212,0" stroke-width="2.2"/>'
    o+=f'<path d="M{x+8},{y+372} q110,6 212,0 t212,0" stroke-width="2.2"/>'
    for _ in range(26):
        cx=random.uniform(x+20,x+425); cy=random.uniform(gs+10,y+255)
        o+=f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="4" stroke-width="2"/>'
    for _ in range(40):
        cx=random.uniform(x+20,x+410); cy=random.uniform(y+275,y+362)
        o+=f'<path d="M{cx:.0f},{cy:.0f} h16" stroke-width="2"/>'
    for _ in range(110):
        cx=random.uniform(x+15,x+425); cy=random.uniform(y+382,y+490)
        o+=f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="2" fill="#214215" stroke="none"/>'
    return o
def rotulos(x,y):
    o=''
    for ty,t,w in ((250,'ATERRO',96),(300,'ARGILA MOLE',150),(410,'CAMADA RESISTENTE',232)):
        o+=f'<rect x="{x+428-w}" y="{y+ty-24}" width="{w}" height="32" fill="#F3EFE6" stroke="none"/><text x="{x+425}" y="{y+ty}" class="cam">{t}</text>'
    return o
def predio(x,y,ang,cracks):
    g=f'<g transform="rotate({ang} {x+60} {y+215})"><rect x="{x}" y="{y+95}" width="120" height="120" fill="#F3EFE6"/>'
    for r in range(2):
        for c in range(3):
            g+=f'<rect x="{x+14+c*36}" y="{y+110+r*48}" width="20" height="24" stroke-width="2.4"/>'
    if cracks:
        g+=f'<path d="M{x+20},{y+100} l14,22 l-8,14 l16,22 l-6,16" stroke-width="2.6"/><path d="M{x+104},{y+150} l-12,18 l8,14 l-10,20" stroke-width="2.6"/>'
    return g+'</g>'
def sem_sond(x,y):
    o=perfil(x,y)
    o+=f'<rect x="{x+70}" y="{y+215}" width="140" height="22" fill="#F3EFE6"/>'
    o+=predio(x+80,y+16,7,True)
    for ax in (95,195):
        o+=f'<path d="M{x+ax},{y+240} v34 m-8,-10 l8,10 l8,-10" stroke-width="2.6"/>'
    o+=f'<text x="{x+232}" y="{y+150}" class="nota">RECALQUE</text><text x="{x+232}" y="{y+185}" class="nota">E TRINCAS</text>'
    o+=f'<rect x="{x+20}" y="{y+430}" width="170" height="52" fill="#F3EFE6"/><text x="{x+32}" y="{y+468}" class="fs">0 FUROS</text>'
    return o+rotulos(x,y)
def com_sond(x,y):
    o=perfil(x,y)
    for px in (92,140,188):
        o+=f'<path d="M{x+px},{y+215} V{y+405}" stroke-width="5"/>'
    o+=f'<path d="M{x+76},{y+215} h128" stroke-width="5"/>'
    o+=predio(x+80,y+0,0,False)
    for fx in (40,250,410):
        o+=f'<path d="M{x+fx},{y+215} V{y+440}" stroke-dasharray="7 7" stroke-width="2.4"/><path d="M{x+fx-9},{y+213} l9,-16 l9,16 z" stroke-width="2.2"/>'
    o+=f'<text x="{x+232}" y="{y+150}" class="nota">ESTACAS ATÉ</text><text x="{x+232}" y="{y+185}" class="nota">A CAMADA FIRME</text>'
    o+=f'<rect x="{x+20}" y="{y+430}" width="232" height="52" fill="#F3EFE6"/><text x="{x+32}" y="{y+468}" class="fs">3 FUROS SPT</text>'
    return o+rotulos(x,y)
L=f'<rect x="{x1}" y="{y0}" width="{pw}" height="{ph}"/>'+f'<text x="{x1+pw/2}" y="{y0+70}" class="lab">SEM SONDAGEM</text>'+sem_sond(x1,y0)
R=f'<rect x="{x2}" y="{y0}" width="{pw}" height="{ph}"/>'+f'<text x="{x2+pw/2}" y="{y0+70}" class="lab">COM SONDAGEM</text>'+com_sond(x2,y0)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs><filter id="rough"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="4"/></filter>
<filter id="paper"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="3" seed="9"/><feColorMatrix values="0 0 0 0 0.45  0 0 0 0 0.42  0 0 0 0 0.36  0 0 0 0.06 0"/></filter></defs>
<rect width="{W}" height="{H}" fill="#3E7028"/>
<rect x="38" y="30" width="{W-60}" height="{H-60}" rx="34" fill="#F3EFE6"/>
<rect x="38" y="30" width="{W-60}" height="{H-60}" rx="34" filter="url(#paper)"/>
<g fill="none" stroke="#214215" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" filter="url(#rough)">
<text x="95" y="175" class="big">MESMO PRÉDIO,</text>
<text x="95" y="285" class="big">MESMO TERRENO.</text>
<text x="95" y="395" class="big">A DIFERENÇA ESTÁ</text>
<text x="95" y="525" class="big">NA SONDAGEM.</text>
<path d="M95,548 Q400,540 720,550" />
<path d="M150,600 Q540,592 960,600" />
{L}{R}
</g>
<text x="{W-80}" y="{H-58}" class="sig">@vertentegeotecniameioambiente</text>
<style>text{{font-family:'Patrick Hand',cursive;fill:#214215;stroke:none}}.big{{font-size:112px;letter-spacing:3px}}.lab{{font-size:62px;text-anchor:middle}}.tag{{font-size:40px;text-anchor:middle}}.fs{{font-size:40px}}.cam{{font-size:22px;text-anchor:end;letter-spacing:1px}}.nota{{font-size:30px}}.sig{{font-size:26px;text-anchor:end;fill:#3E7028}}</style>
</svg>'''
open('/tmp/claude-0/-home-user/248d058b-69c1-5b48-b7d9-e9de249e01c8/scratchpad/trend/s.html','w').write(f'''<html><head><link href="https://fonts.googleapis.com/css2?family=Patrick+Hand&display=swap" rel="stylesheet"><style>body{{margin:0}}</style></head><body>{svg}</body></html>''')
