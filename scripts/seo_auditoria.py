"""Auditoria técnica do site: python3 scripts/seo_auditoria.py"""
import glob, re, os, json
R='site'; tit={}; sm=open(f'{R}/sitemap.xml').read(); n=0
IGNORA=('googlecd70b27e590fc943.html','google574571d4c63bbe42.html')  # verificação do Search Console (conta da Vertente e a antiga): não apagar
for f in sorted(glob.glob(R+'/**/*.html',recursive=True)):
    if f.endswith(IGNORA): continue
    h=open(f).read(); p=[]; b=os.path.relpath(f,R)
    t=re.search(r'<title>(.*?)</title>',h,re.S); t=t.group(1).strip() if t else ''
    dm=re.search(r'<meta[^>]+name="description"[^>]*>',h); de=re.search(r'content="([^"]*)"',dm.group(0)) if dm else None; de=de.group(1) if de else ''
    if not t: p.append('sem título')
    elif len(t)>65: p.append(f'título com {len(t)} caracteres')
    if t in tit: p.append('título igual a '+tit[t])
    tit[t]=b
    if not 70<=len(de)<=160: p.append(f'descrição com {len(de)} caracteres')
    c=len(re.findall(r'<h1[ >]',h))
    if c!=1: p.append(f'{c} H1')
    for nome,x in [('canonical','rel="canonical"'),('og:image','og:image'),('viewport','name="viewport"'),('dados estruturados','application/ld+json')]:
        if x not in h: p.append('sem '+nome)
    for j in re.findall(r'<script[^>]*ld\+json[^>]*>(.*?)</script>',h,re.S):
        try: json.loads(j)
        except ValueError: p.append('dados estruturados inválidos')
    for i in re.findall(r'<img\b[^>]*>',h):
        if not re.search(r'alt="[^"]+"',i): p.append('imagem sem alt')
    for l in set(re.findall(r'(?:href|src)="([^"#?]+)',h)):
        if re.match(r'(https?:|mailto:|tel:|data:|//|\$|javascript)',l): continue
        a=os.path.normpath(os.path.join(R if l.startswith('/') else os.path.dirname(f),l.lstrip('/')))
        if not os.path.exists(a): p.append('link quebrado '+l)
    u=b.replace('index.html','')
    if u and u not in sm: p.append('fora do sitemap')
    n+=len(p); print(('OK  ' if not p else 'VER ')+b,'|',len(h)//1024,'KB |','; '.join(p))
for f in glob.glob(R+'/**/*.*',recursive=True):
    if re.search(r'\.(jpe?g|png|webp)$',f) and os.path.getsize(f)>400e3: n+=1; print('IMAGEM PESADA',f,os.path.getsize(f)//1024,'KB')
print('pontos a ver:',n)
