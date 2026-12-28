"""Portão dos Reels (Amanda, 28/12/2026: "todos os reels tem que ter o loop de dopamina, passar pela estratégia de entrega do Instagram e ser aprovado pela banca").
O json do Reel leva: "portao": {"loop": "onde a dúvida abre e onde fecha", "entrega": {itens de ENTREGA: true}, "banca": {"media": 6.2, "minima": 5}, "amanda": "data e palavras do pode"}
ou "portao": {"excecao": "aprovação anterior à regra: data e palavras da Amanda"}. Sem isso, nada é publicado."""
import sys
ENTREGA = {"pergunta_no_primeiro_quadro": "pergunta legível e movimento no primeiro quadro, sem logo na abertura",
 "funciona_no_mudo": "a história e a dúvida se entendem só com a imagem e os textos",
 "algo_novo_a_cada_3s": "novidade na tela a cada 2 ou 3 segundos",
 "resposta_no_fim": "a resposta principal só aparece no terço final",
 "destinatario_do_envio": "um só pedido, com destinatário claro (envio) ou palavra-chave (comentário)",
 "original_sem_marca": "material próprio, sem marca d'água nem áudio de terceiros",
 "leis_na_tela": "lei ou norma conferida na cena do argumento e na legenda",
 "horario_e_intervalo": "horário do calendário e ao menos 48 horas do post anterior"}
def verificar(m, arquivo):
    p = m.get("portao") or {}
    if p.get("excecao"): print("PORTÃO: exceção registrada:", p["excecao"]); return
    f = []
    if not p.get("loop"): f.append("loop não descrito")
    f += ["entrega: " + t for k, t in ENTREGA.items() if not (p.get("entrega") or {}).get(k)]
    b = p.get("banca") or {}
    if b.get("media", 0) < 6 or b.get("minima", 0) < 5: f.append(f"banca não aprovou (média {b.get('media')}, menor nota {b.get('minima')}; corte 6 e 5)")
    if not p.get("amanda"): f.append('falta o "pode" da Amanda')
    if f: sys.exit(f"PORTÃO FECHADO, nada publicado: {arquivo}\n- " + "\n- ".join(f))
    print("PORTÃO: aprovado.")
