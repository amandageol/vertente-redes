#!/usr/bin/env python3
"""Publica a pasta site/ no Netlify (vertentegeotecniaemeioambiente.netlify.app).

O token NÃO fica no código: o proxy do ambiente injeta o cabeçalho Authorization
nas chamadas a api.netlify.com. Arquivos que já estão no ar e não existem em site/
são mantidos (deploy por digest a partir do deploy publicado).

Uso: python3 scripts/site_deploy.py            (simulação: mostra o que mudaria)
     python3 scripts/site_deploy.py --confirmo (publica)
"""
import hashlib, json, os, sys, time, urllib.parse, urllib.request

SITE = "dee4d4ba-ae50-4c07-9bd5-51260c0fe3da"
API = "https://api.netlify.com/api/v1"
PASTA = os.path.join(os.path.dirname(__file__), "..", "site")


def chamar(metodo, url, dados=None, tipo="application/json"):
    r = urllib.request.Request(url, data=dados, method=metodo,
                               headers={"Content-Type": tipo, "Authorization": "Bearer proxy-injected"})
    with urllib.request.urlopen(r, timeout=300) as x:
        return json.loads(x.read() or b"{}")


def main():
    site = chamar("GET", f"{API}/sites/{SITE}")
    atuais = {f["id"]: f["sha"] for f in chamar("GET", f"{API}/deploys/{site['published_deploy']['id']}/files")}
    arquivos, locais = dict(atuais), {}
    for raiz, _, nomes in os.walk(PASTA):
        for n in nomes:
            cam = os.path.join(raiz, n)
            rel = "/" + os.path.relpath(cam, PASTA).replace(os.sep, "/")
            b = open(cam, "rb").read()
            locais[rel] = b
            arquivos[rel] = hashlib.sha1(b).hexdigest()
    tirar = [a.split("=", 1)[1] for a in sys.argv if a.startswith("--remover=")]  # ex.: --remover=/arquivo.html
    for p in tirar:
        print("Remover:", p, "existe" if arquivos.pop(p, None) else "não existe")
    mudam = [p for p in locais if p in arquivos and atuais.get(p) != arquivos[p]]
    print("Arquivos novos ou alterados:", mudam or "nenhum")
    if "--confirmo" not in sys.argv:
        print("SIMULAÇÃO: nada foi publicado. Use --confirmo."); return
    d = chamar("POST", f"{API}/sites/{SITE}/deploys", json.dumps({"files": arquivos}).encode())
    precisa = set(d.get("required", []))
    for p, b in locais.items():
        if arquivos.get(p) in precisa:
            chamar("PUT", f"{API}/deploys/{d['id']}/files{urllib.parse.quote(p)}", b, "application/octet-stream")
    for _ in range(60):
        s = chamar("GET", f"{API}/deploys/{d['id']}")
        if s["state"] in ("ready", "error"):
            break
        time.sleep(3)
    print("Deploy", d["id"], "estado:", s["state"], s.get("error_message") or "")


if __name__ == "__main__":
    main()
