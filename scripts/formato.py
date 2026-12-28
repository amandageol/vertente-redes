"""Trava de formato: vídeo fora de H.264 yuv420p pode não abrir no celular (28/12/2026)."""
import subprocess, sys
def conferir(arquivos):
    for f in arquivos:
        if not f.lower().endswith((".mp4", ".mov")): continue
        try: p = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=codec_name,pix_fmt", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip()
        except FileNotFoundError: print("AVISO: ffprobe ausente, formato não conferido."); return
        if p not in ("h264,yuv420p", "h264,yuvj420p"):
            sys.exit(f"FORMATO ERRADO, nada publicado: {f} ({p or 'ilegível'}). Converta: ffmpeg -i ENTRADA -vf format=yuv420p -c:v libx264 -profile:v high -crf 17 -c:a copy -movflags +faststart SAIDA; depois commit, push e publique de novo.")
