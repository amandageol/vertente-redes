"""Números reais dos posts: python3 scripts/insights.py [quantidade] [--gravar]
Lê com o token só de números, no endereço graph-video.facebook.com (graph.facebook.com fica com mensagens e publicação)."""
import json, sys, urllib.request, urllib.parse, urllib.error, statistics as st
from concurrent.futures import ThreadPoolExecutor
B='https://graph-video.facebook.com/v23.0/'; IG='17841426906147478'
def g(p, **k):
    try:
        with urllib.request.urlopen(B+p+'?'+urllib.parse.urlencode(k), timeout=20) as r: return json.load(r)
    except urllib.error.HTTPError as e: return {'erro': json.loads(e.read() or b'{}').get('error',{}).get('message','?')}
def um(m):
    r=m['media_product_type']=='REELS'
    met=['reach','views','likes','comments','shares','saved','total_interactions']+(['ig_reels_avg_watch_time','reels_skip_rate'] if r else ['follows','profile_visits'])
    d=g(m['id']+'/insights',metric=','.join(met))
    if 'erro' in d:
        d=g(m['id']+'/insights',metric=','.join(met[:7]))
    v={x['name']:x['values'][0]['value'] for x in d.get('data',[])}
    if 'ig_reels_avg_watch_time' in v: v['segundos_assistidos']=round(v.pop('ig_reels_avg_watch_time')/1000,1)
    return dict(id=m['id'],data=m['timestamp'][:10],tipo='Reel' if r else 'Feed',texto=(m.get('caption') or '')[:40].replace('\n',' '),**v,**({'erro':d['erro']} if 'erro' in d else {}))
n=next((int(a) for a in sys.argv[1:] if a.isdigit()),12)
l=g(IG+'/media',fields='id,timestamp,media_product_type,caption',limit=n)
if 'erro' in l: sys.exit('ALERTA: insights sem acesso: '+l['erro'])
with ThreadPoolExecutor(6) as ex: L=list(ex.map(um,l['data']))
for x in L: print(json.dumps({k:v for k,v in x.items() if k!='id'},ensure_ascii=False))
for t in ('Reel','Feed'):
    a=[x['reach'] for x in L if x['tipo']==t and 'reach' in x]
    if a: print(f'{t}: alcance mediano {st.median(a):.0f} em {len(a)} posts')
if '--gravar' in sys.argv: json.dump(L,open('state/insights.json','w'),ensure_ascii=False,indent=1)
