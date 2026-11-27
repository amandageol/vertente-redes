# vertente-redes

Publicação e leitura das redes da Vertente Geotecnia e Meio Ambiente.
Este repositório é público porque a API do Instagram só baixa imagens de endereços abertos.
Nenhuma senha ou token fica aqui: a credencial é injetada pelo ambiente.

- `scripts/instagram.py`: conta, publicar (carrossel, imagem, story, reel), comentários, responder e métricas.
- `scripts/linkedin.py`: conta e publicar (texto, imagem, documento PDF) no perfil da Amanda. Marque a página com {{vertente}} no texto (ID da página 145507779). Versão da API: 202610 (renovar a cada ~10 meses, o LinkedIn desativa versões com mais de 1 ano). Token vale 60 dias (gerado em 27/11/2026; renovar a partir de 19/01/2027).
- `kits/AAAA-MM-DD/`: artes aprovadas do dia e `post.json` de cada peça.

Cada peça só é publicada depois da aprovação explícita da responsável técnica (`--confirmo`).
Só suba para `kits/` o que já foi aprovado.
