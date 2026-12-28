#!/usr/bin/env python3
"""Corta as pausas da gravação da Amanda e calcula os tempos da legenda para scripts/reel_vivo.js.
Uso: narracao.py pasta_do_kit gravacao.m4a saida.wav [velocidade 1.2] [duração 10.5]  (grava saida.wav e saida.wav.json)
Usa o campo "fala" do carrossel.json: lista de {cena, texto com *destaque*, corte [ini, fim] em segundos na gravação}.
Voz natural: só passa-alta leve e rubberband. Não grave a narração solta no repositório (é público)."""
import json, subprocess, sys, numpy as np
kit, ent, sai = sys.argv[1:4]; v = float(sys.argv[4]) if len(sys.argv) > 4 else 1.2; dur = float(sys.argv[5]) if len(sys.argv) > 5 else 10.5
sr, GAP, t = 48000, .15, .08; out = np.zeros(int((dur + .4) * sr), np.float32); L = []
for f in json.load(open(kit + '/carrossel.json'))['fala']:
    a, b = f['corte']
    y = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', ent, '-af', f'atrim={a}:{b},asetpts=PTS-STARTPTS,highpass=f=70,rubberband=tempo={v}:formant=preserved', '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True, stdin=subprocess.DEVNULL).stdout, np.float32).copy()
    y = y[:int((b - a) / v * sr)]; n = int(.02 * sr); y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n)
    k = int(t * sr); assert k + len(y) <= len(out), 'fala maior que o vídeo'; out[k:k + len(y)] += y
    # tempo de cada palavra: proporcional ao tamanho, dentro do trecho realmente falado
    m = np.where(np.abs(y) > .03)[0]; i0, i1 = t + m[0] / sr, t + m[-1] / sr
    ps = f['texto'].replace('*', '').split(); w = np.array([len(p) + 1.2 for p in ps]); c = np.concatenate([[0], np.cumsum(w) / w.sum()])
    L.append({**f, 'ini': round(t, 3), 'fim': round(t + len(y) / sr, 3), 'palavras': [round(float(i0 + (i1 - i0) * x), 3) for x in c[:-1]]}); t += len(y) / sr + GAP
fala = out[np.abs(out) > .02]; out *= 10 ** (-16 / 20) / np.sqrt((fala ** 2).mean())
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', '-af', 'alimiter=limit=0.8:level=0', sai], input=out.tobytes(), check=True)
json.dump({'dur': dur, 'fala': L}, open(sai + '.json', 'w'), ensure_ascii=False, indent=1); print('fala termina em', round(t - GAP, 2))
