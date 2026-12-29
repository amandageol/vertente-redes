"""Mede Reels públicos por perfil (só leitura): python3 scripts/formatos.py [-t] usuario1 usuario2 ...   (-t: só temas de terreno, encosta e água)"""
import json,re,statistics as st,sys,urllib.parse,urllib.request
from concurrent.futures import ThreadPoolExecutor
F="like_count,comments_count,permalink,timestamp,caption,media_product_type,view_count"
T=re.compile(r"encosta|talude|desliza|desmoron|solo|terreno|muro|conten|funda|sondag|poço|aquífer|água subterr|eros|barranco|landslid|slope|soil|sinkhole|retaining|groundwater|erosion|aquifer|foundation|rockfall",re.I)
def um(u):
    L=[];d={};ap=''
    try:
        for _ in range(3):
            q=f'business_discovery.username({u}){{followers_count,media.limit(50){ap}{{{F}}}}}'
            with urllib.request.urlopen('https://graph-video.facebook.com/v23.0/17841426906147478?'+urllib.parse.urlencode({'fields':q}),timeout=40) as r:d=json.load(r)['business_discovery']
            L+=d['media']['data'];c=d['media'].get('paging',{}).get('cursors',{}).get('after')
            if not c:break
            ap=f'.after({c})'
    except Exception:pass
    return u,d,L
if __name__=='__main__':
    tema='-t' in sys.argv
    for u,d,L in ThreadPoolExecutor(6).map(um,[a for a in sys.argv[1:] if a!='-t']):
        k=lambda m:m.get('view_count') or 0
        R=[m for m in L if m['media_product_type']=='REELS']
        if not R:print('--',u);continue
        print(f"\n@{u} {d.get('followers_count')} seg, {len(R)} Reels, mediana {st.median(map(k,R)):.0f}")
        S=[m for m in R if T.search(m.get('caption') or '')] if tema else R
        for m in sorted(S,key=k,reverse=True)[:5]:print('  ',m['timestamp'][:10],'v',k(m),'c',m.get('like_count'),'com',m['comments_count'],m['permalink'],repr((m.get('caption')or'')[:230]))
