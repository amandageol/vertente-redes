# uso (dentro da pasta da cena): bash ../montacta.sh NOME   vídeo termina na cena com o CTA, sem logo animada
set -e
TOT=$(python3 -c "import json;print(json.load(open('tempo.json'))['TOT'])")
for a in voz sfx3;do ffmpeg -v error -y -i $a.wav -af apad=whole_dur=$TOT -ar 48000 p_$a.wav;done
eval "$(grep '^ffmpeg.*mus2.wav' ../monta3d.sh | sed 's/-i sfx3.wav -i voz.wav/-i p_sfx3.wav -i p_voz.wav/')"
ffmpeg -v error -y -framerate 30 -i f/%04d.jpg -i mix.wav -filter_complex "[0:v]scale=in_range=pc:out_range=tv,fps=30,format=yuv420p,setsar=1[v]" -map "[v]" -map 1:a -c:v libx264 -profile:v high -crf 20 -preset fast -c:a aac -b:a 192k -movflags +faststart -t $TOT $1.mp4
ffmpeg -v error -y -i $1.mp4 -vf "scale=720:1280,format=yuv420p" -c:v libx264 -profile:v main -level 3.1 -preset fast -b:v 1900k -maxrate 2300k -bufsize 4000k -c:a aac -ar 44100 -b:a 160k -movflags +faststart $1-celular.mp4
