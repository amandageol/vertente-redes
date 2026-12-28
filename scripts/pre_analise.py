#!/usr/bin/env python3
"""Pré-análise de Reel (parte medida). Uso: pre_analise.py video.mp4 [...]
Mede o que dá para medir no arquivo; as seis notas (pular, continuar, até o fim, curtir, comentar, enviar) são dadas pela banca, ver PRE-ANALISE.md.
Não prevê alcance: indica problemas de roteiro e edição antes de publicar."""
import json, re, subprocess, sys, numpy as np
def medir(f):
    p = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,width,height,pix_fmt', '-of', 'json', f], capture_output=True, text=True).stdout)
    d = float(p['format']['duration']); v = [s for s in p['streams'] if s['codec_type'] == 'video'][0]; som = any(s['codec_type'] == 'audio' for s in p['streams'])
    q = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', 'fps=5,scale=54:96,format=gray', '-f', 'rawvideo', '-'], capture_output=True, stdin=subprocess.DEVNULL).stdout, np.uint8).reshape(-1, 96 * 54).astype(float)
    m = np.abs(np.diff(q, axis=0)).mean(1); par = pior = 0
    for x in m: par = par + 1 if x < .35 else 0; pior = max(pior, par)
    lufs = None
    if som:
        r = re.findall(r'I:\s+(-?[\d.]+) LUFS', subprocess.run(['ffmpeg', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True, stdin=subprocess.DEVNULL).stderr); lufs = float(r[-1]) if r else None
    R = {'duracao_s': round(d, 1), 'vertical_9x16': abs(v['width'] / v['height'] - 9 / 16) < .01, 'movimento_1o_segundo': round(float(m[:5].mean()), 2), 'maior_trecho_parado_s': round(pior / 5, 1), 'parte_parada_%': round(float((m < .35).mean() * 100)), 'volume_LUFS': lufs}
    A = []
    if not R['vertical_9x16']: A.append('não é 9:16')
    if v.get('pix_fmt') not in ('yuv420p', 'yuvj420p'): A.append('formato não abre no celular: ' + str(v.get('pix_fmt')))
    if d > 20: A.append('passa de 20 s')
    if R['movimento_1o_segundo'] < .35: A.append('abertura parada')
    if R['maior_trecho_parado_s'] > 2.5: A.append('mais de 2,5 s sem nada novo na tela')
    if lufs is None or lufs < -20: A.append('som ausente ou baixo')
    return {**R, 'alertas': A}
for f in sys.argv[1:]: print(f, json.dumps(medir(f), ensure_ascii=False))
