#!/bin/bash
# Lâminas 4 e 5 do carrossel (1080x1350): card de chamada animado sobre a foto com véu verde e logo animada de fechamento.
# Uso: scripts/carrossel_fecho.sh foto.jpg pasta_saida "Título com *destaque*" "Texto de apoio" [PALAVRA]
set -e
FOTO="$1"; OUT="$2"; TIT="$3"; TXT="$4"; PAL="${5:-}"; R=$(cd "$(dirname "$0")/.." && pwd)
mkdir -p "$OUT"; T=$(mktemp -d)
python3 - "$FOTO" "$T/bg.png" <<'PY'
import sys
from PIL import Image, ImageOps
i=ImageOps.exif_transpose(Image.open(sys.argv[1])).convert("RGB"); W,H=1080,1350
s=max(W/i.width,H/i.height); i=i.resize((round(i.width*s),round(i.height*s)),Image.LANCZOS)
l,t=(i.width-W)//2,(i.height-H)//2; i=i.crop((l,t,l+W,t+H))
Image.blend(i,Image.new("RGB",(W,H),(0x3E,0x70,0x28)),0.68).save(sys.argv[2])
PY
node "$R/scripts/card_cta.js" "$T/card.png" "$TIT" "$TXT" "$PAL" transparente 1350
# lâmina 4: card sobe e aparece em 0,5 s sobre o fundo; 3,5 s no total
ffmpeg -v error -y -loop 1 -framerate 30 -t 3.5 -i "$T/bg.png" -loop 1 -framerate 30 -t 3.5 -i "$T/card.png" -filter_complex "[1:v]format=rgba,fade=t=in:st=0:d=0.45:alpha=1[c];[0:v][c]overlay=x=0:y='120*max(0,1-t/0.5)*max(0,1-t/0.5)',format=yuv420p[v]" -map "[v]" -c:v libx264 -pix_fmt yuv420p -crf 20 -preset veryfast -r 30 -movflags +faststart "$OUT/slide-4.mp4"
ffmpeg -v error -y -i "$T/bg.png" -i "$T/card.png" -filter_complex "[0][1]overlay" -q:v 2 "$OUT/slide-4.jpg"
# lâmina 5: logo animada recortada para 4:5, com o último quadro parado até 3,5 s
ffmpeg -v error -y -i "$R/assets/outro-logo-animada.mp4" -vf "fps=30,crop=1080:1350:0:(ih-1350)/2,tpad=stop_mode=clone:stop_duration=1.2,format=yuv420p" -an -c:v libx264 -pix_fmt yuv420p -crf 20 -preset veryfast -movflags +faststart "$OUT/slide-5.mp4"
ffmpeg -v error -y -sseof -0.05 -i "$OUT/slide-5.mp4" -frames:v 1 -q:v 2 "$OUT/slide-5.jpg"
rm -rf "$T"
