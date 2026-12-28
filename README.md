# vertente-redes

Publicação e leitura das redes da Vertente Geotecnia e Meio Ambiente.
Este repositório é público porque a API do Instagram só baixa imagens de endereços abertos.
Nenhuma senha ou token fica aqui: a credencial é injetada pelo ambiente.

- `scripts/instagram.py`: conta, publicar (carrossel, imagem, story, reel), comentários, responder e métricas.
- `scripts/linkedin.py`: conta e publicar (texto, imagem, documento PDF) no perfil da Amanda. Marque a página com {{vertente}} no texto (ID da página 145507779). Versão da API: 202610 (renovar a cada ~10 meses, o LinkedIn desativa versões com mais de 1 ano). Token vale 60 dias (gerado em 27/11/2026; renovar a partir de 19/01/2027).
- `scripts/editar_reel.py` + `scripts/overlays.js`: editam o vídeo bruto da Amanda no molde da Vertente (1080x1920, cortes de silêncio, áudio, legenda, gancho, selo numerado, fonte e fechamento). Ver o docstring.
- `state/atendimento.json`: controle do atendimento automático (só ids e horários; este repositório é público, nunca grave nomes nem textos de pessoas).
- `kits/AAAA-MM-DD/`: artes aprovadas do dia e `post.json` de cada peça.

Cada peça só é publicada depois da aprovação explícita da responsável técnica (`--confirmo`).
Só suba para `kits/` o que já foi aprovado.

## Acessos da Meta (28/12/2026)
- graph.facebook.com: token do login unificado. Mensagens, comentários e publicação. NÃO lê insights.
- graph-video.facebook.com: token do usuário do sistema "Claude Vertente". Insights e outros perfis. NÃO lê mensagens (lista vazia).
Nunca trocar um pelo outro. Tokens só pelo formulário seguro.

## LinkedIn (28/12/2026)
Publica no perfil da Amanda. Publicar pela página da Vertente exige outra permissão, que pede domínio próprio. Decisão da Amanda: não pagar domínio agora e deixar como está. Não cobrar nem sugerir de novo; retomar só se ela pedir.
Token renovado em 28/12/2026; lembrete de renovação em 19/02/2027.
