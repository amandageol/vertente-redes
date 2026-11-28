#!/usr/bin/env python3
"""Edita o vídeo bruto da Amanda no molde da Vertente (Reel 1080x1920).

Uso:
  python3 scripts/editar_reel.py config.json
config.json:
 {"entradas": ["bruto1.mp4", "bruto2.mp4"],      # vídeos brutos, na ordem
  "saida": "kits/AAAA-MM-DD/reel/reel.mp4",
  "gancho": "Poço funcionando não é poço regular", "destaque": "poço regular",
  "selo_num": "01", "selo_nome": "Jeito errado x jeito certo",
  "legendas": "Texto falado, uma frase por linha, na ordem em que foi dito",
  "fonte": "Lei federal nº 9.433/1997, art. 12",       # faixa opcional (últimos 12 s antes do fechamento)
  "gancho_segundos": 2.5, "fechamento_segundos": 3.0, "limite_segundos": 45}
Passos: junta e enquadra em 9x16, corta silêncios longos, normaliza o áudio, aplica cor leve,
queima legendas (distribuídas pelo roteiro, sem transcrição automática), gancho, selo e fechamento.
"""
import json, os, re, subprocess, sys, tempfile

def sh(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode: sys.exit("Erro: " + " ".join(cmd[:3]) + "\n" + r.stderr[-1500:])
    return r

def dur(p): return float(sh(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]).stdout)

def silencios(p, db="-34dB", min_s=0.55):
    r = subprocess.run(["ffmpeg","-i",p,"-af",f"silencedetect=noise={db}:d={min_s}","-f","null","-"], capture_output=True, text=True)
    ini = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    fim = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    return list(zip(ini, fim))

def trechos(p, folga=0.12):
    d, sil, cur, out = dur(p), silencios(p), 0.0, []
    for a, b in sil:
        if a - cur > 0.3: out.append((cur, a + folga))
        cur = max(b - folga, 0)
    if d - cur > 0.3: out.append((cur, d))
    return out or [(0, d)]

def ass(frases, total, ini, fim, destino):
    palavras = [len(f.split()) for f in frases]; soma = sum(palavras) or 1
    util = max(total - ini - fim, 1); t = ini
    cab = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n\n[V4+ Styles]\n"
           "Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\n"
           "Style: V,Inter,78,&H00E6EFF3,&H00E6EFF3,&H00154221,&H80000000,-1,0,0,0,100,100,0,0,1,6,2,2,80,80,520,1\n\n[Events]\n"
           "Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n")
    def f(s): h=int(s//3600); m=int(s%3600//60); return f"{h}:{m:02d}:{s%60:05.2f}"
    ev = []
    for fr, n in zip(frases, palavras):
        d = util * n / soma
        pal = fr.split(); pedaco = 3
        grupos = [" ".join(pal[i:i+pedaco]) for i in range(0, len(pal), pedaco)]
        dg = d / len(grupos)
        for i, g in enumerate(grupos):
            ev.append(f"Dialogue: 0,{f(t+i*dg)},{f(t+(i+1)*dg)},V,,0,0,0,,{g.upper()}")
        t += d
    open(destino, "w", encoding="utf-8").write(cab + "\n".join(ev) + "\n")

def main(cfg_path):
    c = json.load(open(cfg_path, encoding="utf-8")); tmp = tempfile.mkdtemp()
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    # 1) trechos sem silêncio, enquadrados em 1080x1920
    partes = []
    for i, e in enumerate(c["entradas"]):
        for j, (a, b) in enumerate(trechos(e)):
            o = os.path.join(tmp, f"p{i}_{j}.mp4")
            sh(["ffmpeg","-y","-ss",f"{a:.2f}","-to",f"{b:.2f}","-i",e,
                "-vf","scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1,eq=contrast=1.04:saturation=1.06",
                "-af","aresample=48000","-c:v","libx264","-preset","fast","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-ar","48000",o])
            partes.append(o)
    lista = os.path.join(tmp, "l.txt"); open(lista, "w").write("".join(f"file '{p}'\n" for p in partes))
    base = os.path.join(tmp, "base.mp4")
    sh(["ffmpeg","-y","-f","concat","-safe","0","-i",lista,"-af","loudnorm=I=-16:TP=-1.5:LRA=11","-c:v","copy","-c:a","aac","-ar","48000",base])
    total = dur(base); lim = c.get("limite_segundos", 45)
    if total > lim: print(f"ATENÇÃO: o vídeo tem {total:.1f}s, acima de {lim}s. Reduza o bruto ou corte trechos.")
    # 2) artes e legendas
    arte = os.path.join(tmp, "arte"); os.makedirs(arte)
    sh(["node", os.path.join(raiz, "scripts", "overlays.js"), arte, json.dumps({k: c.get(k, "") for k in ("gancho","destaque","selo_num","selo_nome","fonte")})])
    gs, fs_ = c.get("gancho_segundos", 2.5), c.get("fechamento_segundos", 3.0)
    frases = [l.strip() for l in c["legendas"].splitlines() if l.strip()]
    leg = os.path.join(tmp, "leg.ass"); ass(frases, total, gs, fs_, leg)
    # 3) composição
    ent = ["-i", base, "-i", f"{arte}/gancho.png", "-i", f"{arte}/selo.png", "-i", f"{arte}/rodape.png"]
    fonte = os.path.exists(f"{arte}/fonte.png")
    if fonte: ent += ["-i", f"{arte}/fonte.png"]
    fim_ini = max(total - fs_, 0)
    f = (f"[0:v]ass={leg.replace(':', '\\:')}[v0];[v0][1:v]overlay=enable='between(t,0,{gs})'[v1];"
         f"[v1][2:v]overlay[v2];[v2][3:v]overlay=enable='gte(t,{fim_ini:.2f})'[v3]")
    ultimo = "v3"
    if fonte:
        f += f";[v3][4:v]overlay=enable='between(t,{max(gs,fim_ini-12):.2f},{fim_ini:.2f})'[v4]"; ultimo = "v4"
    os.makedirs(os.path.dirname(os.path.abspath(c["saida"])), exist_ok=True)
    sh(["ffmpeg","-y"] + ent + ["-filter_complex", f, "-map", f"[{ultimo}]", "-map", "0:a", "-c:v","libx264","-preset","medium","-crf","20",
        "-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-movflags","+faststart", c["saida"]])
    tam = os.path.getsize(c["saida"]) / 1e6
    print(f"OK: {c['saida']} | {dur(c['saida']):.1f}s | {tam:.1f} MB")
    capa = c["saida"].rsplit(".", 1)[0] + "-capa.jpg"
    sh(["ffmpeg","-y","-ss","1.0","-i",c["saida"],"-frames:v","1","-q:v","2",capa]); print("Capa:", capa)

if __name__ == "__main__":
    main(sys.argv[1])
