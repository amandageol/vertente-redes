# Banco de formatos de Reel
Leitura de outros perfis: LIBERADA desde 28/12/2026, só pelo endereço graph-video.facebook.com (em graph.facebook.com dá erro 10). Exemplo:
curl -s -G "https://graph-video.facebook.com/v23.0/17841426906147478" --data-urlencode "fields=business_discovery.username(natgeo){followers_count,media.limit(10){like_count,comments_count,permalink,timestamp,caption}}"
Números próprios: python3 scripts/insights.py 36

| Data | Formato | Evidência | Link | Situação |
|---|---|---|---|---|
| 28/12/2026 | "Como alguém sabe X sem ver X?": curiosidade para leigo, processo invisível mostrado por dentro | @explotools.brasil (indicado pela Amanda; 10.740 seg.): 103.694 visualizações e 4.751 curtidas (4,6%); mediana dos 86 Reels lidos: 1.417. Os outros mais curtidos por visualização também mostram o que acontece lá embaixo (wireline 5,5%, história 5,0%). Produto isolado: muita visualização com 0,1% de curtida, possível impulsionamento (suspeita) | https://www.instagram.com/reel/DhQMlC8IUMh/ | Ideia para teste: "Como alguém sabe que uma encosta pode descer, antes de ela descer?" Só estrutura, nunca copiar |

ESTILO (Amanda, 28/12/2026, sobre @explotools.brasil: gostou de tudo, menos da arte: "Tá pouco institucional e muito artificial. Prefiro o meu estilo"): de outros perfis, trazer só a pergunta, a curiosidade e o ritmo. A arte é sempre a da Vertente: institucional, elegante, verde, marrom e creme, letras grandes, logo inteiro, imagens reais sempre que houver. Nada com cara de arte gerada ou de joguinho; a banca confere este ponto.

## Rodada de 29/12/2026 (medido com python3 scripts/formatos.py; "x mediana" = visualizações divididas pela mediana do próprio perfil)
| Data | Formato | Evidência | Link | Situação |
|---|---|---|---|---|
| 29/12/2026 | A paisagem mudando em décadas, vista de satélite, com pergunta no início | VALIDADO: @nasaearth rio no Tibete 754.595 (5,6x) e Lençóis Maranhenses 449.991 (3,3x), mediana 134.308; @usgs um ano de um rio, câmera fixa, 2.636.610 (84x mediana) | https://www.instagram.com/reel/DOOcM84Dpdb/ ; https://www.instagram.com/reel/DfFXBkztiN_/ ; https://www.instagram.com/reel/Dcli1ypldjb/ | Proposto, 1º da fila. Dá para fazer com imagem pública de satélite (acesso testado) |
| 29/12/2026 | Detalhe real de obra ou de solo, com a causa e "qual outro erro você vê aqui?" | VALIDADO em um só perfil: @engenhariacivil calha 9.870.822 (41x) e solo borrachudo 6.763.122 (28x), mediana 241.886 | https://www.instagram.com/reel/DhNuAC_IMS8/ ; https://www.instagram.com/reel/DcqxayMORRG/ | Proposto. Precisa de vídeo de campo da Amanda |
| 29/12/2026 | "Qual a diferença entre A e B?" apontando para a rocha real | APOSTA (um vídeo): @rockdocdan 2.157.910 (44x), mediana 48.666 | https://www.instagram.com/reel/DPHaQEYDdJe/ | Proposto. Precisa de foto ou vídeo da Amanda |
