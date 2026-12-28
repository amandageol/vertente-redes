#!/usr/bin/env python3
"""Lista só o que é novo para o atendimento: conversas cuja última mensagem é da pessoa e
ainda não foram tratadas, e comentários de pessoas ainda sem resposta (conforme state/atendimento.json).
Uso: python3 scripts/novidades.py"""
import json, os, subprocess, sys
RAIZ = os.path.join(os.path.dirname(__file__), "..")
e = json.load(open(os.path.join(RAIZ, "state", "atendimento.json"), encoding="utf-8"))
ig = [sys.executable, os.path.join(os.path.dirname(__file__), "instagram.py")]
dm = subprocess.run(ig + ["mensagens", "--limite", "50"], capture_output=True, text=True).stdout.splitlines()
if not dm:
    print("ALERTA: nenhuma conversa lida. O acesso às mensagens diretas falhou; avise a Amanda e NÃO diga que não há mensagens novas.")
for l in dm:
    c = json.loads(l)
    if c["ultima_de"] != "vertentegeotecniameioambiente" and f'{c["usuario_id"]}|{c["atualizada"]}' not in e["mensagens_tratadas"]:
        print("DM NOVA:", json.dumps({k: c[k] for k in ("com", "atualizada", "usuario_id", "recentes")}, ensure_ascii=False))
s = subprocess.run(ig + ["comentarios", "--limite", "30"], capture_output=True, text=True).stdout
dec, i = json.JSONDecoder(), 0
while s[i:].strip():
    s2 = s[i:].lstrip(); o, n = dec.raw_decode(s2); i = len(s) - len(s2) + n
    for c in o["comentarios"]:
        if c["username"] != "vertentegeotecniameioambiente" and c["id"] not in e["comentarios_tratados"] and c["id"] not in e.get("palavras_enviadas", []):
            print("COMENTÁRIO NOVO:", o["post"], json.dumps(c, ensure_ascii=False))
print("fim")
