#!/bin/bash
# Carrossel padrão de 5 lâminas a partir de kits/.../carrossel.json (base, svg2, svg3, render_ops, svg_render, cta, legenda).
# Uso: scripts/carrossel_completo.sh pasta_do_kit
set -e
K="$1"; R=$(cd "$(dirname "$0")/.." && pwd); T=$(mktemp -d)
python3 - "$K" "$T" <<'PY'
import json, sys
k, t = sys.argv[1], sys.argv[2]; c = json.load(open(f"{k}/carrossel.json", encoding="utf-8"))
json.dump(c["render_ops"], open(f"{t}/ops.json", "w"), ensure_ascii=False)
json.dump({"foto": f"{k}/base.jpg", "slides": [
  {"texto": "COMO VOCÊ VÊ", "destaque": "VÊ", "dica": True},
  {"texto": "COMO A GEÓLOGA VÊ", "destaque": "GEÓLOGA", "animar": True, "quadros": 45, "parado": 75, "svg": c["svg2"]},
  {"texto": "COMO FICA COM O PROJETO", "destaque": "PROJETO", "animar": True, "quadros": 24, "parado": 6, "svg": c["svg3"]}]},
  open(f"{t}/a.json", "w"), ensure_ascii=False)
json.dump({"foto": f"{t}/render.jpg", "slides": [{"texto": "COMO FICA COM O PROJETO", "destaque": "PROJETO", "animar": True, "quadros": 24, "parado": 90,
  "svg": c["svg_render"] + "<text class='rot' x='1040' y='1320' text-anchor='end' style='font-size:20px'>IMAGEM ILUSTRATIVA</text>"}]},
  open(f"{t}/b.json", "w"), ensure_ascii=False)
open(f"{t}/cta.txt", "w").write("\n".join([c["cta"]["titulo"], c["cta"]["texto"], c["cta"].get("palavra", "")]))
PY
python3 "$R/scripts/render_obra.py" "$K/base.jpg" "$T/render.jpg" "$T/ops.json"
cp "$T/render.jpg" "$K/render.jpg"
node "$R/scripts/carrossel_ve.js" "$T/a.json" "$T/a"
node "$R/scripts/carrossel_ve.js" "$T/b.json" "$T/b"
cp "$T/a/slide-1.jpg" "$K/slide-1.jpg"; cp "$T/a/slide-2-mudo.mp4" "$K/slide-2.mp4"
ffmpeg -v error -y -i "$T/a/slide-3-mudo.mp4" -i "$T/b/slide-1-mudo.mp4" -filter_complex "[0:v]fps=30,format=yuv420p[a];[1:v]fps=30,format=yuv420p[b];[a][b]xfade=transition=fade:duration=0.35:offset=0.75[v]" -map "[v]" -c:v libx264 -crf 20 -preset veryfast -movflags +faststart "$K/slide-3.mp4"
mapfile -t L < "$T/cta.txt"
"$R/scripts/carrossel_fecho.sh" "$K/base.jpg" "$K" "${L[0]}" "${L[1]}" "${L[2]}"
rm -f "$K"/slide-4.jpg "$K"/slide-5.jpg
python3 - "$K" <<'PY'
import json, sys
k = sys.argv[1]; c = json.load(open(f"{k}/carrossel.json", encoding="utf-8"))
json.dump({"tipo": "carrossel", "legenda": c["legenda"], "arquivos": [f"{k}/slide-1.jpg"] + [f"{k}/slide-{i}.mp4" for i in (2, 3, 4, 5)]},
          open(f"{k}/post.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
PY
rm -rf "$T"; echo "pronto: $K"
