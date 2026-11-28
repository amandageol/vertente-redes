// Gera as artes PNG transparentes do Reel no molde da Vertente.
// Uso: node scripts/overlays.js <pasta_saida> '<json>'  (json: {"gancho":"...","destaque":"...","selo_num":"01","selo_nome":"Jeito errado x jeito certo","fonte":"..."})
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const out = process.argv[2]; const o = JSON.parse(process.argv[3]);
const logo = 'data:image/png;base64,' + fs.readFileSync(path.join(__dirname, '..', 'assets', 'logo.png')).toString('base64');
const css = `@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@500;600;700&display=swap');
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;background:transparent;font-family:Inter}
.k{background:#9E703C;color:#F7F4ED;padding:0 14px;border-radius:10px;box-decoration-break:clone;-webkit-box-decoration-break:clone}`;
const esc = s => s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
const gancho = esc(o.gancho).replace(esc(o.destaque), `<span class="k">${esc(o.destaque)}</span>`);
const pages = {
 gancho: `<div style="position:absolute;left:70px;right:70px;top:300px;font-family:'Space Grotesk';font-weight:700;font-size:112px;line-height:1.18;color:#F7F4ED;text-shadow:0 4px 24px rgba(0,0,0,.55)">${gancho}</div>`,
 selo: `<div style="position:absolute;left:56px;top:70px;display:flex;align-items:center;gap:20px">
  <div style="width:112px;height:112px;border-radius:50%;background:#9E703C;color:#F7F4ED;font-family:'Space Grotesk';font-weight:700;font-size:52px;display:flex;align-items:center;justify-content:center;box-shadow:0 4px 18px rgba(0,0,0,.4)">${esc(o.selo_num)}</div>
  <div><div style="font-size:26px;font-weight:600;color:#F3EFE6;text-shadow:0 2px 10px rgba(0,0,0,.6);letter-spacing:.06em;text-transform:uppercase">Formato técnico</div><div style="font-family:'Space Grotesk';font-weight:700;font-size:42px;color:#F7F4ED;text-shadow:0 2px 12px rgba(0,0,0,.6)">${esc(o.selo_nome)}</div></div></div>`,
 rodape: `<div style="position:absolute;left:0;right:0;bottom:0;background:#ECE7DC;height:300px;display:flex;align-items:center;justify-content:space-between;padding:0 70px 20px"><img src="${logo}" style="height:130px"><div style="text-align:right;font-size:36px;font-weight:600;color:#214215;line-height:1.3"><span style="font-weight:500;opacity:.8">Responsável técnica</span><br>Eng. Geóloga Amanda Alves</div></div>
  <div style="position:absolute;left:0;right:0;bottom:0;height:18px;display:flex"><i style="flex:1;background:#9E703C"></i><i style="flex:1;background:#3E7028"></i><i style="flex:1;background:#6EC4DB"></i></div>
  <div style="position:absolute;left:70px;right:70px;bottom:360px;font-family:'Space Grotesk';font-weight:700;font-size:76px;line-height:1.2;color:#F7F4ED;text-shadow:0 4px 24px rgba(0,0,0,.6)">Solicite uma <span class="k">avaliação técnica</span></div>`,
 fonte: o.fonte ? `<div style="position:absolute;left:0;right:0;bottom:330px;background:rgba(33,66,21,.88);color:#F3EFE6;font-size:34px;font-weight:600;padding:18px 70px"><b>Fonte:</b> ${esc(o.fonte)}</div>` : '',
};
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
 for (const [n, h] of Object.entries(pages)) { if (!h) continue;
  await p.setContent(`<html><head><style>${css}</style></head><body>${h}</body></html>`); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(250);
  await p.screenshot({ path: path.join(out, n + '.png'), omitBackground: true }); }
 await b.close(); })();
