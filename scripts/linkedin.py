#!/usr/bin/env python3
"""Publicação no LinkedIn (perfil da Amanda) pela API oficial.

O token NÃO fica no código: o proxy do ambiente injeta o cabeçalho Authorization
nas chamadas a api.linkedin.com. O token vale 60 dias (gerado em 27/11/2026).

Uso:
  python3 scripts/linkedin.py conta
  python3 scripts/linkedin.py publicar kits/AAAA-MM-DD/linkedin.json            (simulação)
  python3 scripts/linkedin.py publicar kits/AAAA-MM-DD/linkedin.json --confirmo (publica)

No texto, escreva {{vertente}} onde a página da Vertente deve ser marcada.
linkedin.json: {"tipo": "texto" | "imagem" | "documento",
                "texto": "...", "arquivo": "kits/.../arte.jpg ou .pdf", "titulo": "título do documento"}
Só roda de verdade com --confirmo, depois da aprovação explícita da Amanda.
"""
import argparse, json, re, sys, urllib.request, urllib.error

BASE = "https://api.linkedin.com"
VERSAO = "202610"
ORG_ID = "145507779"  # página da Vertente (linkedin.com/company/145507779)
MENCAO = "@[Vertente Geotecnia e Meio Ambiente](urn:li:organization:" + ORG_ID + ")"
AUTOR = "urn:li:person:TmPl2Gccq_"  # perfil da Amanda Alves (campo "sub" do userinfo)
HDR = {"LinkedIn-Version": VERSAO, "X-Restli-Protocol-Version": "2.0.0", "Content-Type": "application/json"}


def chamar(metodo, url, corpo=None, bruto=None, extra=None):
    h = dict(HDR); h.update(extra or {})
    dados = bruto if bruto is not None else (json.dumps(corpo).encode() if corpo is not None else None)
    req = urllib.request.Request(url, data=dados, method=metodo, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            txt = r.read().decode() or "{}"
            return (json.loads(txt) if txt.strip().startswith(("{", "[")) else {}), dict(r.headers)
    except urllib.error.HTTPError as e:
        sys.exit(f"Erro {e.code} em {metodo} {url}: {e.read().decode(errors='replace')}")


def escapar(texto):
    """Escapa os caracteres reservados do LinkedIn, transforma #Tag em hashtag e
    troca o marcador {{vertente}} pela menção à página da Vertente."""
    if "{{vertente}}" in texto:
        return MENCAO.join(escapar(p) for p in texto.split("{{vertente}}"))
    reservados = r'\|{}@[]()<>#*_~'
    saida, i = [], 0
    for parte in re.split(r'(#[\wÀ-ÿ]+)', texto):
        if re.fullmatch(r'#[\wÀ-ÿ]+', parte):
            saida.append("{hashtag|\\#|" + parte[1:] + "}")
        else:
            saida.append(''.join('\\' + c if c in reservados else c for c in parte))
    return ''.join(saida)


def enviar_arquivo(tipo, caminho):
    rota = "images" if tipo == "imagem" else "documents"
    ini, _ = chamar("POST", f"{BASE}/rest/{rota}?action=initializeUpload",
                    {"initializeUploadRequest": {"owner": AUTOR}})
    v = ini["value"]
    with open(caminho, "rb") as f:
        chamar("PUT", v["uploadUrl"], bruto=f.read(), extra={"Content-Type": "application/octet-stream"})
    return v["image"] if tipo == "imagem" else v["document"]


def publicar(manifesto, confirmo):
    m = json.load(open(manifesto, encoding="utf-8"))
    tipo, texto = m["tipo"], m["texto"]
    print(f"Peça LinkedIn: {tipo} | texto de {len(texto)} caracteres" + (f" | arquivo {m['arquivo']}" if m.get("arquivo") else ""))
    if len(texto) > 3000:
        sys.exit("Texto acima de 3.000 caracteres: reduza.")
    if not confirmo:
        print("SIMULAÇÃO: nada foi publicado. Use --confirmo após a aprovação da Amanda."); return
    post = {"author": AUTOR, "commentary": escapar(texto), "visibility": "PUBLIC",
            "distribution": {"feedDistribution": "MAIN_FEED", "targetEntities": [], "thirdPartyDistributionChannels": []},
            "lifecycleState": "PUBLISHED", "isReshareDisabledByAuthor": False}
    if tipo in ("imagem", "documento"):
        midia = {"id": enviar_arquivo(tipo, m["arquivo"])}
        if tipo == "documento":
            midia["title"] = m.get("titulo", "Vertente Geotecnia e Meio Ambiente")
        post["content"] = {"media": midia}
    elif tipo != "texto":
        sys.exit(f"Tipo desconhecido: {tipo}")
    _, h = chamar("POST", f"{BASE}/rest/posts", post)
    h = {k.lower(): v for k, v in h.items()}
    urn = h.get("x-restli-id") or h.get("x-linkedin-id")
    if urn:
        print("PUBLICADO:", f"https://www.linkedin.com/feed/update/{urn}/")
    else:
        print("PUBLICADO (o LinkedIn não devolveu o link; confira em Atividade no perfil).",
              "Cabeçalhos:", {k: v for k, v in h.items() if "id" in k or "urn" in k})


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("conta")
    p = sub.add_parser("publicar"); p.add_argument("manifesto"); p.add_argument("--confirmo", action="store_true")
    a = ap.parse_args()
    if a.cmd == "conta":
        r, _ = chamar("GET", f"{BASE}/v2/userinfo"); print(r.get("name"), r.get("sub"))
    else:
        publicar(a.manifesto, a.confirmo)


if __name__ == "__main__":
    main()
