# vertente-redes

Publicação e leitura das redes da Vertente Geotecnia e Meio Ambiente.
Este repositório é público porque a API do Instagram só baixa imagens de endereços abertos.
Nenhuma senha ou token fica aqui: a credencial é injetada pelo ambiente.

- `scripts/instagram.py`: conta, publicar (carrossel, imagem, story, reel), comentários, responder e métricas.
- `kits/AAAA-MM-DD/`: artes aprovadas do dia e `post.json` de cada peça.

Cada peça só é publicada depois da aprovação explícita da responsável técnica (`--confirmo`).
Só suba para `kits/` o que já foi aprovado.
