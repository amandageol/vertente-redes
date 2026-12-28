#!/usr/bin/env python3
"""Publicação e leitura do Instagram da Vertente pela API da Meta.

O token NÃO fica no código nem em variável: o proxy do ambiente injeta o cabeçalho
Authorization nas chamadas a graph.facebook.com. Por isso nada aqui lê chave.

Uso:
  python3 scripts/instagram.py conta
  python3 scripts/instagram.py publicar kits/2026-12-01/post.json            (simulação)
  python3 scripts/instagram.py publicar kits/2026-12-01/post.json --confirmo (publica de verdade)
  python3 scripts/instagram.py comentarios [--limite 20]
  python3 scripts/instagram.py responder COMENTARIO_ID "texto" --confirmo
  python3 scripts/instagram.py insights MEDIA_ID
  python3 scripts/instagram.py mensagens [--limite 15]         (conversas recentes; só leitura)
  python3 scripts/instagram.py enviar USUARIO_ID "texto" --confirmo   (resposta em direct; só dentro de 24h da última mensagem da pessoa)
Publicar e responder só rodam de verdade com --confirmo, que só se usa depois da
aprovação explícita da Amanda para aquela peça.
"""
import argparse, json, sys, time, urllib.parse, urllib.request, urllib.error

GRAPH = "https://graph.facebook.com/v23.0"
IG_ID = "17841426906147478"  # @vertentegeotecniameioambiente
RAW = "https://raw.githubusercontent.com/amandageol/vertente-redes/main/"


def api(metodo, caminho, **params):
    url = f"{GRAPH}/{caminho}"
    dados = urllib.parse.urlencode(params).encode() if metodo == "POST" else None
    if metodo == "GET" and params:
        url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, data=dados, method=metodo)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        corpo = e.read().decode(errors="replace")
        sys.exit(f"Erro {e.code} em {metodo} {caminho}: {corpo}")


def esperar(container_id, tentativas=120):
    for _ in range(tentativas):
        st = api("GET", container_id, fields="status_code,status")
        if st.get("status_code") == "FINISHED":
            return
        if st.get("status_code") in ("ERROR", "EXPIRED"):
            sys.exit(f"Container {container_id} falhou: {st}")
        time.sleep(3)
    sys.exit(f"Container {container_id} não terminou a tempo")


def url_publica(caminho_relativo):
    return RAW + caminho_relativo.lstrip("/")


def publicar(manifesto, confirmo):
    m = json.load(open(manifesto, encoding="utf-8"))
    tipo, legenda = m["tipo"], m.get("legenda", "")
    from formato import conferir; conferir(m["arquivos"])
    if tipo == "reel":
        from portao import verificar; verificar(m, manifesto)
    midias = [url_publica(p) for p in m["arquivos"]]
    print(f"Peça: {tipo} | {len(midias)} arquivo(s) | legenda de {len(legenda)} caracteres")
    for u in midias:
        print("  ", u)
    if not confirmo:
        print("SIMULAÇÃO: nada foi publicado. Use --confirmo após a aprovação da Amanda.")
        return
    extra = {"collaborators": json.dumps(m["colaboradores"])} if m.get("colaboradores") else {}
    if tipo == "carrossel":
        filhos = []
        for u in midias:
            if u.lower().endswith((".mp4", ".mov")):
                c = api("POST", f"{IG_ID}/media", media_type="VIDEO", video_url=u, is_carousel_item="true")["id"]
            else:
                c = api("POST", f"{IG_ID}/media", image_url=u, is_carousel_item="true")["id"]
            esperar(c); filhos.append(c)
        pai = api("POST", f"{IG_ID}/media", media_type="CAROUSEL",
                  children=",".join(filhos), caption=legenda, **extra)["id"]
    elif tipo == "imagem":
        pai = api("POST", f"{IG_ID}/media", image_url=midias[0], caption=legenda, **extra)["id"]
    elif tipo == "story":
        campo = "video_url" if midias[0].lower().endswith((".mp4", ".mov")) else "image_url"
        pai = api("POST", f"{IG_ID}/media", media_type="STORIES", **{campo: midias[0]})["id"]
    elif tipo == "reel" and m.get("teste"):
        # Reel de teste: aparece só para quem não segue. Nunca cai para publicação normal:
        # se a API recusar, o script para com erro.
        pai = api("POST", f"{IG_ID}/media", media_type="REELS", video_url=midias[0],
                  caption=legenda, thumb_offset=str(m.get("capa_ms", 0)),
                  trial_params=json.dumps({"graduation_strategy": "MANUAL"}))["id"]
    elif tipo == "reel":
        pai = api("POST", f"{IG_ID}/media", media_type="REELS", video_url=midias[0],
                  caption=legenda, share_to_feed="true",
                  thumb_offset=str(m.get("capa_ms", 0)), **extra)["id"]
    else:
        sys.exit(f"Tipo desconhecido: {tipo}")
    esperar(pai)
    post = api("POST", f"{IG_ID}/media_publish", creation_id=pai)["id"]
    info = api("GET", post, fields="permalink")
    print("PUBLICADO:", info.get("permalink", post))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("conta")
    p = sub.add_parser("publicar"); p.add_argument("manifesto"); p.add_argument("--confirmo", action="store_true")
    p = sub.add_parser("comentarios"); p.add_argument("--limite", type=int, default=20)
    p = sub.add_parser("responder"); p.add_argument("comentario_id"); p.add_argument("texto"); p.add_argument("--confirmo", action="store_true")
    p = sub.add_parser("insights"); p.add_argument("media_id")
    p = sub.add_parser("mensagens"); p.add_argument("--limite", type=int, default=15)
    p = sub.add_parser("enviar"); p.add_argument("usuario_id"); p.add_argument("texto"); p.add_argument("--confirmo", action="store_true")
    a = ap.parse_args()
    if a.cmd == "conta":
        print(json.dumps(api("GET", IG_ID, fields="username,followers_count,media_count"), ensure_ascii=False, indent=1))
    elif a.cmd == "publicar":
        publicar(a.manifesto, a.confirmo)
    elif a.cmd == "comentarios":
        midias = api("GET", f"{IG_ID}/media", fields="id,permalink,timestamp,comments_count", limit=a.limite)["data"]
        for md in midias:
            if md.get("comments_count"):
                cs = api("GET", f"{md['id']}/comments", fields="id,text,username,timestamp")["data"]
                print(json.dumps({"post": md["permalink"], "comentarios": cs}, ensure_ascii=False, indent=1))
    elif a.cmd == "responder":
        if not a.confirmo:
            print("SIMULAÇÃO: resposta não enviada. Use --confirmo após a aprovação."); return
        print(api("POST", f"{a.comentario_id}/replies", message=a.texto))
    elif a.cmd == "mensagens":
        r = api("GET", f"{IG_ID}/conversations", platform="instagram", limit=a.limite,
                fields="id,updated_time,participants,messages.limit(4){message,from,created_time}")
        for c in r.get("data", []):
            outros = [x["username"] for x in c["participants"]["data"] if x["id"] != IG_ID]
            ms = c.get("messages", {}).get("data", [])
            ult = ms[0] if ms else {}
            print(json.dumps({"com": outros, "atualizada": c["updated_time"], "ultima_de": ult.get("from", {}).get("username"),
                              "ultima": ult.get("message"), "usuario_id": next((x["id"] for x in c["participants"]["data"] if x["id"] != IG_ID), None),
                              "recentes": [{"de": m["from"]["username"], "texto": m.get("message"), "quando": m["created_time"]} for m in ms]},
                             ensure_ascii=False))
    elif a.cmd == "enviar":
        if not a.confirmo:
            print("SIMULAÇÃO: mensagem não enviada. Use --confirmo após a aprovação."); return
        print(api("POST", f"{IG_ID}/messages", recipient=json.dumps({"id": a.usuario_id}), message=json.dumps({"text": a.texto})))
    elif a.cmd == "insights":
        print(json.dumps(api("GET", f"{a.media_id}/insights", metric="reach,saved,shares,total_interactions"), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
