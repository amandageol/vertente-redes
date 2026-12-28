#!/usr/bin/env python3
"""Palavra-chave nos comentários -> material por mensagem direta.

Quem comenta uma palavra-chave (por exemplo POÇO) num post da Vertente recebe:
  1. uma resposta pública curta no comentário;
  2. uma resposta privada (mensagem direta) com o link do material e o convite para o WhatsApp.

A Meta permite UMA resposta privada por comentário, só texto, em até 7 dias.
O estado (ids já atendidos) fica em state/atendimento.json, campo "palavras_enviadas":
só ids, nunca nomes nem textos (o repositório é público).

Uso:
  python3 scripts/palavra_chave.py            (simulação: lista o que seria enviado)
  python3 scripts/palavra_chave.py --confirmo (envia de verdade e grava o estado)
"""
import argparse, json, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(__file__))
from instagram import api, IG_ID, RAW  # noqa: E402

RAIZ = os.path.join(os.path.dirname(__file__), "..")
ESTADO = os.path.join(RAIZ, "state", "atendimento.json")
CONTA = "vertentegeotecniameioambiente"
# Link de CDN: entrega o PDF como application/pdf e abre no navegador do Instagram
# (o raw.githubusercontent entrega como download e a tela fica branca).
CDN = "https://cdn.jsdelivr.net/gh/amandageol/vertente-redes@main/"

MATERIAIS = {
    "POCO": {
        "publica": "Deixamos uma mensagem no seu direct.",
        "privada": ("Olá! Agradecemos o interesse. Aqui está o checklist \"Seu poço está regular?\": "
                    + CDN + "materiais/checklist-poco.pdf\n\n"
                    "Se alguma resposta for \"não\" ou \"não sei\", podemos orientar. "
                    "Para indicarmos o próximo passo, responda por aqui: 1) cidade e estado; 2) uso da água (residência, condomínio, empresa, irrigação ou outro); 3) o poço já existe ou ainda será locado. Se preferir, fale conosco pelo WhatsApp (73) 93618-0464. Atendimento em todo o Brasil."),
    },
    "ENCOSTA": {
        "publica": "Deixamos uma mensagem no seu direct.",
        "privada": ("Olá! Agradecemos o interesse. Aqui está o checklist \"Sua encosta dá sinais?\": "
                    + CDN + "materiais/checklist-encosta.pdf\n\n"
                    "Se você marcou algum sinal, podemos orientar. "
                    "Para indicarmos o próximo passo, responda por aqui: 1) cidade e estado; 2) onde fica a encosta (imóvel, condomínio, obra, via ou outro); 3) há quanto tempo os sinais aparecem. Se preferir, fale conosco pelo WhatsApp (73) 93618-0464. Atendimento em todo o Brasil."),
    },
    "SONDAGEM": {
        "publica": "Deixamos uma mensagem no seu direct.",
        "privada": ("Olá! Agradecemos o interesse. Aqui está o checklist \"Antes de construir\": "
                    + CDN + "materiais/checklist-sondagem.pdf\n\n"
                    "Se alguma resposta for \"não\" ou \"não sei\", podemos orientar. "
                    "Para indicarmos o próximo passo, responda por aqui: 1) cidade e estado; 2) tipo de obra (casa, prédio, galpão, condomínio ou outro); 3) fase (compra do terreno, projeto ou obra). Se preferir, fale conosco pelo WhatsApp (73) 93618-0464. Atendimento em todo o Brasil."),
    },
    "TERRENO": {
        "publica": "Deixamos uma mensagem no seu direct.",
        "privada": ("Olá! Agradecemos o interesse. Aqui está o checklist \"Os mapas de que todo projeto precisa\": "
                    + CDN + "materiais/checklist-terreno.pdf\n\n"
                    "Se faltou algum mapa no seu projeto, podemos orientar. "
                    "Para indicarmos o próximo passo, responda por aqui: 1) cidade e estado; 2) tipo de empreendimento (loteamento, condomínio, turismo ou outro); 3) fase (compra do terreno, projeto ou licenciamento). Se preferir, fale conosco pelo WhatsApp (73) 93618-0464. Atendimento em todo o Brasil."),
    },
}

MATERIAIS["TALUDE"] = MATERIAIS["ENCOSTA"]  # posts antigos pedem TALUDE; a Vertente passou a dizer "encosta" em 28/12/2026


def normalizar(t):
    t = unicodedata.normalize("NFD", t or "").encode("ascii", "ignore").decode().upper()
    return re.sub(r"[^A-Z ]", " ", t)


def palavra_do_comentario(texto):
    lista = normalizar(texto).split()
    if not lista or len(lista) > 4:  # só comentários curtos ("POÇO", "poço!", "quero poço")
        return None
    palavras = set(lista)
    for chave in MATERIAIS:
        if chave in palavras or chave + "S" in palavras:
            return chave
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--confirmo", action="store_true")
    ap.add_argument("--posts", type=int, default=12)
    a = ap.parse_args()
    estado = json.load(open(ESTADO, encoding="utf-8"))
    feitos = set(estado.setdefault("palavras_enviadas", []))
    midias = api("GET", f"{IG_ID}/media", fields="id,comments_count", limit=a.posts)["data"]
    enviados = 0
    for md in midias:
        if not md.get("comments_count"):
            continue
        cs = api("GET", f"{md['id']}/comments", fields="id,text,username,timestamp", limit=100)["data"]
        for c in cs:
            if c["id"] in feitos or c.get("username") == CONTA:
                continue
            chave = palavra_do_comentario(c.get("text"))
            if not chave:
                continue
            m = MATERIAIS[chave]
            print(f"{'ENVIANDO' if a.confirmo else 'SIMULAÇÃO'}: comentário {c['id']} -> material {chave}")
            if a.confirmo:
                try:
                    api("POST", f"{IG_ID}/messages", recipient=json.dumps({"comment_id": c["id"]}),
                        message=json.dumps({"text": m["privada"]}))
                    feitos.add(c["id"]); enviados += 1
                    api("POST", f"{c['id']}/replies", message=m["publica"])
                except SystemExit as e:
                    print("  FALHOU:", e)
    if a.confirmo:
        estado["palavras_enviadas"] = sorted(feitos)
        json.dump(estado, open(ESTADO, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"Concluído: {enviados} envio(s).")


if __name__ == "__main__":
    main()
