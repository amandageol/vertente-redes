// Carrossel "Como você vê / Como a geóloga vê / Como fica com o projeto" (1080x1350).
// Uso: node scripts/carrossel_ve.js config.json pasta_saida
// config: {"foto": "base.jpg", "slides": [{"texto": "COMO VOCÊ VÊ", "destaque": "VÊ", "svg": "<path .../>", "animar": false}, ...]}
// "classe": "gr" (pergunta grande de abertura) ou "fr" (frase em caixa no rodapé); sem ela, título curto padrão.
// Cada slide gera slide-N.jpg; com "animar": true também slide-N-mudo.mp4 (traços começam no primeiro quadro; "quadros" = duração do desenho, padrão 45 = 1,5 s; "parado" = quadros parados no fim, padrão 75).
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path'); const { spawn } = require('child_process');
const [, , cfgPath, out] = process.argv; const cfg = JSON.parse(fs.readFileSync(cfgPath, 'utf8'));
const b64 = f => fs.readFileSync(f).toString('base64');
const foto = 'data:image/jpeg;base64,' + b64(cfg.foto);
const logo = 'data:image/png;base64,' + b64(path.join(__dirname, '..', 'assets', 'logo.png'));
fs.mkdirSync(out, { recursive: true });
const pagina = s => `<html><head><link href="https://fonts.googleapis.com/css2?family=Inter:ital,wght@0,600;0,800;1,800&display=swap" rel="stylesheet"><style>
*{margin:0;padding:0}body{width:1080px;height:1350px;overflow:hidden;background:#214215;font-family:Inter}
.f{position:absolute;inset:0;background:url(${foto}) center/cover}
svg{position:absolute;inset:0}svg .t{fill:none;stroke:#F3EFE6;stroke-width:5.5;stroke-linecap:round;stroke-linejoin:round;filter:drop-shadow(0 0 2px rgba(10,20,8,1)) drop-shadow(0 0 6px rgba(10,20,8,.85))}
svg .fino{stroke-width:3.6}svg .tr{stroke-dasharray:14 12}
.rot{font:700 27px Inter;letter-spacing:1.2px;fill:#F3EFE6;paint-order:stroke;stroke:rgba(16,28,12,.92);stroke-width:9px;stroke-linejoin:round}
.tx{position:absolute;left:0;right:0;top:1200px;text-align:center;color:#F3EFE6;font:800 44px Inter;letter-spacing:2px;text-shadow:0 2px 10px rgba(0,0,0,.7)}
.tx i{font-style:italic;color:#F3EFE6;background:#9E703C;padding:0 12px;border-radius:8px}
.fr{position:absolute;left:50px;right:50px;bottom:64px;text-align:center;color:#F3EFE6;font:800 46px/1.28 Inter;background:rgba(16,28,12,.84);border-radius:22px;padding:24px 34px}
.gr{position:absolute;left:60px;right:60px;top:430px;color:#F3EFE6;font:800 78px/1.16 Inter;letter-spacing:-1px;background:rgba(16,28,12,.80);border-radius:28px;padding:46px 50px}
.gr i,.fr i{white-space:nowrap;font-style:italic;background:#9E703C;padding:0 12px;border-radius:8px}.gr small{display:block;font:600 45px/1.25 Inter;letter-spacing:0;margin-bottom:22px}
.dica{position:absolute;left:0;right:0;top:1272px;text-align:center}.dica span{display:inline-flex;align-items:center;gap:12px;background:rgba(243,239,230,.94);color:#214215;font:700 26px Inter;letter-spacing:1px;padding:10px 22px;border-radius:30px;box-shadow:0 2px 10px rgba(0,0,0,.35)}.dica b{font-size:30px;line-height:1}
.lg{position:absolute;right:36px;top:36px;background:rgba(243,239,230,.92);border-radius:16px;padding:10px 16px}.lg img{height:54px;display:block}
.n{position:absolute;left:40px;top:44px;color:#F3EFE6;font:600 26px Inter;background:rgba(33,66,21,.7);padding:6px 16px;border-radius:30px}
</style></head><body><div class="f"></div>${s.svg ? '<div style="position:absolute;inset:0;background:rgba(14,24,10,.22)"></div>' : ''}
<svg viewBox="0 0 1080 1350" width="1080" height="1350">${s.svg || ''}</svg>
<div class="lg"><img src="${logo}"></div>
<div class="${s.classe || 'tx'}"${s.topo ? ` style="top:${s.topo}px"` : ''}>${s.texto.replace(s.destaque, `<i>${s.destaque}</i>`)}</div>${s.dica ? '<div class="dica"><span>ARRASTE PARA O LADO <b>&#8594;</b></span></div>' : ''}
<script>{
const tr=[...document.querySelectorAll('svg .t')];tr.forEach(p=>{const L=p.getTotalLength?p.getTotalLength():1;p.style.strokeDasharray=p.classList.contains('tr')?'14 12':L;p.dataset.L=L});
window.caixas=()=>document.querySelectorAll('svg .rot').forEach(t=>{const b=t.getBBox();const r=document.createElementNS('http://www.w3.org/2000/svg','rect');r.setAttribute('x',b.x-12);r.setAttribute('y',b.y-6);r.setAttribute('width',b.width+24);r.setAttribute('height',b.height+12);r.setAttribute('rx',10);r.setAttribute('fill','rgba(16,28,12,.78)');r.classList.add('fx');t.parentNode.insertBefore(r,t);rot.push(r)});
const rot=[...document.querySelectorAll('svg .rot, svg .fx')];
window.prog=t=>{tr.forEach((p,i)=>{const a=Math.min(1,Math.max(0,(t-i*0.04)/0.55));if(p.classList.contains('tr')){p.style.opacity=a>0?1:0;p.style.clipPath='inset(0 '+(100-a*100)+'% 0 0)'}else p.style.strokeDashoffset=p.dataset.L*(1-a)});
rot.forEach(r=>r.style.opacity=Math.min(1,Math.max(0,(t-0.45)/0.3)))};window.prog(1);}
</script></body></html>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 } }); p.on('pageerror', e => console.error('ERRO NA PÁGINA:', e.message));
  for (let i = 0; i < cfg.slides.length; i++) {
    const s = { ...cfg.slides[i], n: i + 1 };
    await p.setContent(pagina(s)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300); await p.evaluate(() => { window.caixas && window.caixas(); window.prog(1); });
    await p.screenshot({ path: path.join(out, `slide-${i + 1}.jpg`), type: 'jpeg', quality: 92 });
    if (s.animar) {
      const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-i', '-', '-vf', 'format=yuv420p', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-movflags', '+faststart', path.join(out, `slide-${i + 1}-mudo.mp4`)]);
      const N = s.quadros || 45, H = s.parado ?? 75;
      for (let f = 0; f < N + H; f++) { await p.evaluate(t => new Promise(r => { window.prog(t); requestAnimationFrame(() => requestAnimationFrame(r)); }), Math.min(1, f / N)); ff.stdin.write(await p.screenshot({ type: 'jpeg', quality: 90 })); }
      ff.stdin.end(); await new Promise(r => ff.on('close', r));
    }
  }
  await b.close();
})();
