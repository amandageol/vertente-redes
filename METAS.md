# Metas da Vertente (propostas em 28/12/2026, a Amanda ajusta)
Base medida em 28/12: 137 seguidores; 10,7 interações por post (últimos 10); 13,5 por Reel (últimos 10); 20 comentários em 30 dias, contando as respostas da Vertente.

| Até | Seguidores | Interações por post | Leads qualificados no mês |
|---|---|---|---|
| 31/01/2027 | 170 | 13 | 2 |
| 28/02/2027 | 215 | 16 | 3 |
| 31/03/2027 | 275 | 20 | 5 |

São metas de esforço: não há histórico para prever. Revisão em 31/01 com os números reais.
Lead qualificado = QUENTE na regra do atendimento. Seguidor conta só se vier de forma orgânica.
Nunca: comprar seguidores ou curtidas, seguir e deixar de seguir em massa, robô de curtida, mensagem em massa.
Placar: python3 scripts/metas.py --gravar (state/metas.json).
LinkedIn: a API não informa seguidores nem visualizações; depende de um print por mês.
Página da Vertente no LinkedIn: 2 seguidores em 28/12 (print da busca do Google).

Alcance (scripts/insights.py, 28/12): Reels com mediana de 242 pessoas (18 posts); feed com 78 (14 posts). Reels de maio a julho: mediana 389 (9 posts); de dezembro: 176 (9 posts).
Acompanhar em todo Reel: alcance, envios, segundos assistidos e taxa de pulo (melhores até hoje: 50% a 52%).

## Teste do padrão (Amanda, 28/12: "Se estes 3 vídeos que a gente fez trouxerem resultados bons, vc repete o padrão")
Vídeos: quatro casas (30/12), água (07/01), rodovia (11/01). Padrão: pergunta no primeiro quadro, jogo ou suspense, resposta perto do fim, voz da Amanda, lei ou norma na tela, imagem real (quatro casas: só mapas).
Medir 3 dias após cada um. BOM = alcance de 242 ou mais (mediana dos 18 Reels) E pelo menos um: 3 envios ou mais, ou taxa de pulo de 52% ou menos (melhor marca até hoje).
Decisão em 14/01: 2 ou 3 bons = repetir o padrão nos próximos temas; 1 bom = repetir só o que diferencia o vencedor; nenhum = não repetir, avisar e propor mudança. Amostra pequena: tratar como indício, não prova. Comentários da própria equipe não contam.

### Se passar no teste: ciclo de cada vídeo novo (Amanda, 28/12: "se esse conteúdo engajar, vc repete o formato, coloca o loop, monta arte pra eu gravar e passa pela aprovação da banca")
1. Tema e pergunta, partindo de foto real dela (sem foto adequada, pedir).
2. Loop: pergunta no primeiro quadro, jogo ou suspense, resposta só no último terço; funciona no mudo; lei ou norma conferida na tela.
3. Arte montada sem voz e banca no mudo (média 6, nenhuma nota abaixo de 5). Reprovou: corrigir antes de pedir a gravação, para ela não gravar duas vezes.
4. Mandar a ela a arte com o texto pronto, com o tempo de cada frase; ela grava nesta conversa.
5. Voz, legenda, efeitos e trilha; banca final.
6. Mostrar aprovado; publicar só com o "pode". Artes dispensadas viram story.

## Final dos Reels (Amanda, 31/12/2026)
"No finalzinho faltou um CTA pra salvar curtir compartilhar. Qnd chega na animação da logo, as pessoas pulam."
- Todo Reel novo termina na própria cena, em movimento, com o painel Curta, Salve, Envie (scripts/cta_final.js e monta_cta.sh). Sem animação da logo no fim; a marca fica no selo do canto.
- Painel só com ícone e verbo, até x=940, som até o último quadro. O destinatário do envio e a pergunta para comentar continuam na tela.
- Quatro casas, 31/12 14h47: alcance 1.280, 31 curtidas, 1 envio, 0 salvamentos, 0 comentários, 14,1 s assistidos de 26.

Resultado 1 de 3, quatro casas: BOM (02/01: alcance 1.297, pulo 35,5%, 1 envio, 0 salvamentos, 0 comentários). Retém bem, não gera ação; testar o final novo na água.
