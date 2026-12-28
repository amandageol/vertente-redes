"""Placar das metas: python3 scripts/metas.py [--gravar]. Só números agregados, nenhum dado de pessoa."""
import json, sys, urllib.request, urllib.parse, datetime as d
IG='17841426906147478'; H='state/metas.json'
def g(p, **k):
    with urllib.request.urlopen(f'https://graph.facebook.com/v23.0/{p}?'+urllib.parse.urlencode(k), timeout=20) as r: return json.load(r)
c=g(IG, fields='followers_count,follows_count,media_count')
m=g(IG+'/media', fields='timestamp,like_count,comments_count,media_product_type,caption,permalink', limit=50)['data']
hoje=d.datetime.now(d.timezone.utc)
for x in m: x['dias']=(hoje-d.datetime.strptime(x['timestamp'],'%Y-%m-%dT%H:%M:%S%z')).days
def media(l): return round(sum(x.get('like_count',0)+x['comments_count'] for x in l)/len(l),1) if l else None
r=dict(data=(hoje-d.timedelta(hours=3)).date().isoformat(), seguidores=c['followers_count'], seguindo=c['follows_count'], posts=c['media_count'],
  interacoes_ult10=media(m[:10]), interacoes_reels_ult10=media([x for x in m if x['media_product_type']=='REELS'][:10]), interacoes_todos=media(m), comentarios_30d=sum(x['comments_count'] for x in m if x['dias']<30), posts_30d=sum(x['dias']<30 for x in m))
r['engajamento_%']=round(100*r['interacoes_ult10']/r['seguidores'],1)
print(json.dumps(r,ensure_ascii=False))
if '-v' in sys.argv:
    for x in m: print(x['timestamp'][:10],x['media_product_type'],x.get('like_count'),x['comments_count'],(x.get('caption') or '')[:50].replace('\n',' '))
if '--gravar' in sys.argv:
    try: h=json.load(open(H))
    except FileNotFoundError: h=[]
    h=[x for x in h if x['data']!=r['data']]+[r]; json.dump(h,open(H,'w'),ensure_ascii=False,indent=1)
