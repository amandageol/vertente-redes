#!/bin/bash
# Reel de quadro parado: 8 s da imagem + 3,5 s de card de chamada, com transições (deslize e dissolve) + logo animada, trilha padrão a -3 dB.
# MUS_VOL=-90dB para a versão do LinkedIn (sem música, só os efeitos).
# Uso: scripts/reel_quadro.sh imagem.jpg saida.mp4 "Título com *destaque*" "Texto de apoio" PALAVRA foto_de_fundo.jpg
# (palavra pode ser ""; a foto real fica sob véu verde 0.68 no fundo do quadro e do card)
set -e
IMG="$1"; OUT="$2"; MUS_VOL="${MUS_VOL:--3dB}"; TIT="$3"; TXT="$4"; PAL="${5:-}"; FOTO="$6"; R=$(cd "$(dirname "$0")/.." && pwd)
T=$(mktemp -d)
python3 "$R/scripts/fundo_foto.py" "$FOTO" "$T/bg.png"
python3 "$R/scripts/fundo_foto.py" "$FOTO" "$T/quadro.png" "$IMG"
node "$R/scripts/card_cta.js" "$T/card.png" "$TIT" "$TXT" "$PAL" "$T/bg.png"
ffmpeg -v error -y -loop 1 -framerate 30 -t 8 -i "$T/quadro.png" -loop 1 -framerate 30 -t 3.5 -i "$T/card.png" -i "$R/assets/outro-logo-animada.mp4" -filter_complex "[0:v]scale=1080:1920,fps=30,format=yuv420p,setsar=1[a];[1:v]scale=1080:1920,fps=30,format=yuv420p,setsar=1[c];[2:v]fps=30,format=yuv420p,setsar=1[b];[a][c]xfade=transition=slideleft:duration=0.5:offset=7.5[ac];[ac][b]xfade=transition=fade:duration=0.5:offset=10.5[v]" -map "[v]" -c:v libx264 -pix_fmt yuv420p -crf 20 -preset veryfast -r 30 "$T/v.mp4"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$T/v.mp4")
# efeitos de transição: whoosh (ruído filtrado com envelope) no deslize e toque suave (sino) na logo
ffmpeg -v error -y -f lavfi -i "anoisesrc=d=0.7:c=pink:a=0.9" -af "highpass=f=400,lowpass=f=5000,afade=t=in:d=0.35:curve=exp,afade=t=out:st=0.35:d=0.35,volume=12dB,aformat=channel_layouts=stereo" -ar 48000 "$T/whoosh.wav"
ffmpeg -v error -y -f lavfi -i "aevalsrc='0.35*sin(2*PI*1046.5*t)*exp(-4*t)+0.2*sin(2*PI*1568*t)*exp(-5*t)':d=1.4:s=48000" -af "aformat=channel_layouts=stereo,volume=1dB" "$T/sino.wav"
ffmpeg -v error -y -i /home/user/vertente-banco/trilha-padrao-reels.m4a -i "$T/whoosh.wav" -i "$T/sino.wav" -filter_complex "[0:a]aresample=48000,atrim=0:$D,volume=$MUS_VOL,afade=t=in:d=0.4,afade=t=out:st=$(echo "$D-1.5"|bc):d=1.5[m];[1:a]adelay=7400|7400[w];[2:a]adelay=10450|10450[s];[m][w][s]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.89" -c:a aac -b:a 192k -ar 48000 "$T/a.m4a"
ffmpeg -v error -y -i "$T/v.mp4" -i "$T/a.m4a" -c copy -shortest -movflags +faststart "$OUT"
rm -rf "$T"
