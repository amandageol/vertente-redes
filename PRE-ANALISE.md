# Pré-análise de Reels (Amanda, 28/12/2026)
FOTO PRIMEIRO (Amanda, 28/12/2026: "de todos vc tem que partir das fotos e depois abstrair pra animação"): todo Reel abre com foto ou vídeo real dela e só depois vira animação, com passagem suave entre os dois. Etiqueta "Foto real" ou "Modelo ilustrativo". Sem foto adequada, pedir a ela.

**Única exceção (Amanda, 28/12/2026):** o Reel das quatro casas é só animação, porque o dado real dele são os mapas temáticos, e não uma foto. Não pedir foto para ele. Todos os outros partem de foto ou vídeo real.
ESTILO (Amanda, 28/12/2026): a banca também responde "parece institucional e da Vertente, ou parece artificial?". Se parecer artificial, corrigir antes de mostrar a ela.
PORTÃO OBRIGATÓRIO (Amanda, 28/12/2026: "Daqui em diante todos os reels tem que ter o loop de dopamina, passar pela estratégia de entrega do Instagram e ser aprovado pela banca"). Ordem: 1. loop no roteiro e na imagem (ROTEIRO-LOOP.md), antes de pedir a voz; 2. estratégia de entrega, item por item (lista em scripts/portao.py); 3. banca nova, média 6 ou mais e nenhuma nota abaixo de 5; 4. "pode" da Amanda. O publicador recusa Reel sem os quatro. Nunca preencher um item sem ter conferido. Exceção só com palavras dela.
Nenhum Reel é mostrado à Amanda sem passar por aqui. Ela dá o "pode" final; a banca não publica nem barra sozinha.
1. MEDIDA: `python3 scripts/pre_analise.py video.mp4` (duração, formato, movimento na abertura, trecho parado, volume). Alerta se corrige ou se justifica.
2. BANCA: um agente novo, que não participou da criação, vê os quadros e a narração como um desconhecido rolando o feed e dá nota de 0 a 10 para: deixar de pular (2 s), continuar (5 s), ver até o fim, curtir, comentar, enviar. Cada nota com o segundo e o motivo, até 4 mudanças em ordem de impacto e defeitos visuais (250 px de cima, 20% de baixo e faixa direita são cobertos pelo aplicativo).
3. CORTE: média 6 ou mais e nenhuma nota abaixo de 5. Abaixo disso, corrigir e passar uma única vez por outra banca nova. Se continuar abaixo, mostrar à Amanda com a nota real e a recomendação. Nunca arredondar nota para passar.
4. CONTA: antes de publicar, sem marca d'água de outro aplicativo, sem música ou imagem de terceiros, sem promessa ou alarmismo. A situação da conta só a Amanda vê (Configurações, Status da conta).
5. DEPOIS: 1 e 3 dias após publicar, anotar curtidas e comentários e, com print da Amanda, visualizações, tempo médio e envios, ao lado das notas. A cada 5 Reels, comparar nota e resultado e ajustar os pesos.
LIMITE: a nota não prevê alcance. Nos Reels antigos a parte medida NÃO acompanhou as curtidas: o mais curtido desde dezembro (trend, 35) é parado e receberia alerta. Por enquanto serve para tirar defeitos.

Números reais por post: python3 scripts/insights.py 12 --gravar (alcance, envios, segundos assistidos, taxa de pulo).

LEIS (Amanda, 28/12/2026: "Não esqueça de colocar todas as leis que sustentem os argumentos dos videos"): todo Reel mostra, na cena do argumento, a lei ou norma com artigo, e a legenda termina com a lista. Conferir cada artigo em fonte antes de citar; o que não for confirmado não entra. Norma ABNT é norma técnica, não lei.
Conferidas em 28/12: Lei 12.651/2012, art. 4º, I (APP de curso d'água); Lei 6.766/1979, art. 3º, parágrafo único, I (área sujeita a inundação) e III (declividade de 30% ou mais, cerca de 17°), que tratam de parcelamento do solo; ABNT NBR 11682 (encostas); ABNT NBR 5681 (controle de aterros).
MOSTRAR SÓ APROVADO (Amanda, 28/12: "so me mostre aqui depois que os agentes aprovarem a nota do video"): vídeo reprovado pela banca não vai para ela; vai só o aviso com a nota real.
FORMATO: conferir com ffprobe que o vídeo é yuv420p, perfil High ou Main; yuv444p não abre no celular (aconteceu em 28/12/2026).
SOM (Amanda, 28/12/2026): efeito próprio para cada movimento; som contínuo (como chuva) só na cena em que acontece; a música abaixa quando o efeito entra. Base: kits/rascunho/reel-mapa-3d/som.py.
