"""Lê perfis profissionais públicos: python3 scripts/perfis.py usuario1 usuario2 ... (só leitura)"""
import json, sys, urllib.request, urllib.parse, urllib.error
from concurrent.futures import ThreadPoolExecutor
def um(u):
    f=f'business_discovery.username({u}){{name,biography,followers_count,media.limit(4){{like_count,comments_count,permalink,timestamp,caption,media_product_type}}}}'
    try:
        with urllib.request.urlopen('https://graph-video.facebook.com/v23.0/17841426906147478?'+urllib.parse.urlencode({'fields':f}),timeout=20) as r: return u,json.load(r)['business_discovery']
    except urllib.error.HTTPError as e: return u,None
with ThreadPoolExecutor(8) as ex:
    for u,d in ex.map(um,[a for a in sys.argv[1:] if a!='-v']):
        if not d: print('--',u,'não encontrado ou não profissional'); continue
        print(f"\n@{u} | {d.get('name')} | {d['followers_count']} seg | {(d.get('biography') or '')[:110]!r}")
        for m in d.get('media',{}).get('data',[]): print('  ',m['timestamp'][:10],m['media_product_type'],m.get('like_count'),m['comments_count'],m['permalink'],repr((m.get('caption') or '')[:(900 if '-v' in sys.argv else 170)]))
