// Reel curto (12,9 s, 1080x1920) em roteiro de loop, a partir do carrossel.json (campo "frases").
// Uso: node scripts/reel_loop.js pasta_do_kit saida.mp4 [quadro_unico_em_segundos]
// 0 a 2,2 s pergunta | 2,2 a 5,2 virada com traços | 5,2 a 7,5 nova pergunta com o projeto | 7,5 a 10,5 obra pronta, ganho e chamada | logo animada.
// Com voz: VOZ=narracao.wav TEMPOS=fim_pergunta,fim_virada,fim_gancho,fim_total (segundos). As cenas acompanham a fala e a música abaixa.
// Áudio: assets/trilha/reel-curto-12s.m4a (trilha padrão, com efeito em 7,4 s e sino em 10,45 s).
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), { spawn, execFileSync } = require('child_process');
const [, , K, OUT, UM] = process.argv; const VOZ = process.env.VOZ, B = [0, 2.2, 5.2, 7.5, 10.5], W = VOZ ? [0, ...process.env.TEMPOS.split(',').map(Number)] : B, D = W[4];
const warp = t => { for (let i = 1; i < 5; i++) if (t <= W[i] || i == 4) return B[i - 1] + (t - W[i - 1]) * (B[i] - B[i - 1]) / (W[i] - W[i - 1]) }; const R = path.join(__dirname, '..'); const c = JSON.parse(fs.readFileSync(K + '/carrossel.json', 'utf8')), F = c.frases;
const u = (f, m) => `data:image/${m};base64,` + fs.readFileSync(f).toString('base64'); const base = u(K + '/base.jpg', 'jpeg'), obra = u(K + '/render.jpg', 'jpeg'), logo = u(R + '/assets/logo.png', 'png');
const d = f => f.texto.replace(new RegExp(f.destaque.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?!.*' + f.destaque.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')'), `<i>${f.destaque}</i>`);
const html = `<html><head><link href="https://fonts.googleapis.com/css2?family=Inter:ital,wght@0,600;0,700;0,800;1,800&display=swap" rel="stylesheet"><style>
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:#214215;font-family:Inter;position:relative}
.bg{position:absolute;inset:-40px;background:linear-gradient(rgba(33,66,21,.80),rgba(33,66,21,.80)),url(${base}) center/cover;filter:blur(3px)}
.lg{position:absolute;left:50%;transform:translateX(-50%);top:84px;background:rgba(243,239,230,.95);border-radius:18px;padding:12px 22px}.lg img{height:66px;display:block}
.q{position:absolute;left:0;top:500px;width:1080px;height:1350px;overflow:hidden}.z{position:absolute;inset:0;transform-origin:50% 45%}.z>*{position:absolute;inset:0;width:1080px;height:1350px}
.v{background:rgba(14,24,10,.24)}#o{clip-path:inset(0 0 0 100%)}
svg .t{fill:none;stroke:#F3EFE6;stroke-width:7;stroke-linecap:round;stroke-linejoin:round;filter:drop-shadow(0 0 3px rgba(10,20,8,1)) drop-shadow(0 0 7px rgba(10,20,8,.85))}svg .fino{stroke-width:4.4}svg .gr{stroke-width:20;stroke:#F2C14E}
.rot{font:700 32px Inter;letter-spacing:.6px;fill:#F3EFE6}
.x{position:absolute;left:50px;right:50px;top:196px;height:290px;display:flex;flex-direction:column;justify-content:center;text-align:center;color:#F3EFE6;font:800 58px/1.24 Inter;opacity:0}
.x small{font:600 45px/1.25 Inter;margin-bottom:14px;display:block}.x.g{font-size:88px;line-height:1.12}.x i{font-style:italic;background:#9E703C;padding:0 16px;border-radius:12px;white-space:nowrap}
#il{position:absolute;left:30px;top:14px;font:700 24px Inter;letter-spacing:1px;color:#F3EFE6;background:rgba(16,28,12,.8);padding:8px 16px;border-radius:10px;z-index:3}
#ch{position:absolute;left:70px;right:70px;top:1190px;background:#F3EFE6;color:#214215;border-radius:26px;padding:30px 24px;text-align:center;font:700 44px/1.35 Inter;box-shadow:0 10px 40px rgba(0,0,0,.45);opacity:0}#ch b{background:#214215;color:#F3EFE6;padding:2px 18px;border-radius:12px}
</style></head><body><div class="bg"></div><div class="lg"><img src="${logo}"></div>
<div class="q"><div class="z"><img src="${base}"><div class="v" id="v"></div><svg id="s1" viewBox="0 0 1080 1350">${c.svg1||''}</svg><svg id="s2" viewBox="0 0 1080 1350">${c.svg2}</svg><svg id="s3" viewBox="0 0 1080 1350">${c.svg3}</svg></div>
<div id="o" style="position:absolute;inset:0"><div class="z"><img src="${obra}"><svg id="s4" viewBox="0 0 1080 1350">${c.svg_render}</svg></div><div id="il">IMAGEM ILUSTRATIVA</div></div></div>
<div class="x g" id="a"><div>${d(F.abertura)}</div></div><div class="x" id="b"><div>${d(F.drible)}</div></div><div class="x" id="c"><div>${d(F.gancho)}</div></div><div class="x" id="d"><div>${d(F.ganho)}</div></div>
<div id="ch">Quais sinais a sua encosta já dá?<br>Comente <b>${c.cta.palavra}</b> e receba o checklist</div>
<script>{const $=i=>document.getElementById(i),k=x=>Math.min(1,Math.max(0,x)),e=x=>1-Math.pow(1-k(x),3);
const P={};window.pronto=()=>{for(const s of['s1','s2','s3','s4']){const S=$(s);const t=[...S.querySelectorAll('.t')].map(p=>({p,L:p.getTotalLength(),tr:p.classList.contains('tr')}));t.forEach(o=>{o.p.style.strokeDasharray=o.tr?'14 12':o.L});
const r=[];S.querySelectorAll('.rot').forEach(x=>{let b=x.getBBox();const dx=b.x<48?48-b.x:b.x+b.width>1030?1030-b.x-b.width:0;if(dx){x.setAttribute('x',+x.getAttribute('x')+dx);b=x.getBBox()}const q=document.createElementNS('http://www.w3.org/2000/svg','rect');for(const[a,v]of Object.entries({x:b.x-14,y:b.y-7,width:b.width+28,height:b.height+14,rx:11,fill:'rgba(16,28,12,.84)'}))q.setAttribute(a,v);x.parentNode.insertBefore(q,x);r.push(x,q)});P[s]={t,r}}};
const svg=(s,t,dur)=>{P[s].t.forEach((o,i)=>{const a=k((t-i*.05*dur)/(.6*dur));if(o.tr){o.p.style.opacity=a>0?1:0;o.p.style.clipPath='inset(-20px '+(100-a*100)+'% -20px -20px)'}else{o.p.style.opacity=a>0?1:0;o.p.style.strokeDashoffset=o.L*(1-a)}});P[s].r.forEach(x=>x.style.opacity=k((t-.4*dur)/(.25*dur)))};
const tx=(i,t,a,b)=>{const y=e((t-a)/.3),z=k((b-t)/.15),n=a<0?1:y;$(i).style.opacity=Math.min(n,z)*(t>=a?1:0);$(i).style.transform='translateY('+(1-n)*30+'px)'};
window.em=t=>{document.querySelectorAll('.z').forEach(z=>z.style.transform='scale('+(1.012+.05*k(t/10.5)+.10*(1-e(t/.6)))+')');
tx('a',t,-1,2.2);tx('b',t,2.2,5.2);tx('c',t,5.2,7.5);tx('d',t,7.55,20);
$('s1').style.opacity=k((2.3-t)/.2);svg('s1',t+.25,1.7);$('v').style.opacity=k((t-2.1)/.3);$('s2').style.opacity=k((5.35-t)/.2);svg('s2',t-2.2,1.6);$('s3').style.opacity=t>5.2?1:0;svg('s3',t-5.25,1.5);
$('o').style.clipPath='inset(0 0 0 '+(100-100*e((t-7.45)/.45))+'%)';svg('s4',t-7.7,.7);if(t>8.6)P.s4.r.forEach(x=>x.style.opacity=k((8.85-t)/.25));
const h=e((t-8.7)/.35);$('ch').style.opacity=h;$('ch').style.transform='translateY('+(1-h)*60+'px)'}}</script></body></html>`;
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => { console.error('ERRO', e.message); process.exitCode = 1 });
  await p.setContent(html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400); await p.evaluate(() => window.pronto());
  const q = async t0 => { const t = warp(t0); await p.evaluate(t => new Promise(r => { window.em(t); requestAnimationFrame(() => requestAnimationFrame(r)) }), t); return p.screenshot({ type: 'jpeg', quality: 91 }) };
  if (UM) { for (const t of UM.split(',')) fs.writeFileSync(OUT.replace('%', t), await q(+t)); return b.close() }
  const v = OUT + '.v.mp4', ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-i', '-', '-i', R + '/assets/outro-logo-animada.mp4', '-filter_complex', '[0:v]fps=30,format=yuv420p,setsar=1[a];[1:v]fps=30,format=yuv420p,setsar=1[b];[a][b]xfade=transition=fade:duration=0.4:offset=' + D + '[v]', '-map', '[v]', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '19', '-preset', 'veryfast', v], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = 0; f < Math.round((D + .4) * 30); f++) if (!ff.stdin.write(await q(f / 30))) await new Promise(r => ff.stdin.once('drain', r));
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close();
  if (VOZ) {
    const T = R + '/assets/trilha/', w = Math.round((W[3] - .1) * 1000), s = Math.round((D - .05) * 1000);
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', v, '-i', T + 'trilha-limpa-12s.wav', '-i', VOZ, '-i', T + 'reel-curto-12s-sem-musica.m4a', '-filter_complex',
      `[2:a]aresample=48000,pan=stereo|c0=c0|c1=c0,apad,asplit[v1][v2];[1:a]volume=-5dB[m0];[m0][v1]sidechaincompress=threshold=0.05:ratio=4:attack=40:release=400[m];[3:a]asplit[x][y];[x]atrim=7.35:8.2,asetpts=PTS-STARTPTS,volume=-8dB,adelay=${w}|${w}[w];[y]atrim=10.4:12.8,asetpts=PTS-STARTPTS,volume=-3dB,adelay=${s}|${s}[s];[m][v2][w][s]amix=inputs=4:normalize=0:duration=first,alimiter=limit=0.89[a]`,
      '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', OUT]); fs.unlinkSync(v); return;
  }
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', v, '-i', R + '/assets/trilha/reel-curto-12s.m4a', '-map', '0:v', '-map', '1:a', '-c', 'copy', '-shortest', '-movflags', '+faststart', OUT]); fs.unlinkSync(v);
})();
