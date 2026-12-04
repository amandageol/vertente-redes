// Gera lâminas de carrossel 1080x1350 no molde da Vertente a partir de um JSON.
// Uso: node scripts/carrossel.js <pasta_saida> <slides.json>
// slides.json: [{"tipo":"capa"|"texto"|"lista"|"foto"|"contato", "tag":"...", "titulo":"...", "destaque":"...",
//               "texto":"...", "itens":["..."], "caixa":"...", "fonte":"...", "foto":"caminho.jpg", "legenda":"...", "swipe":"..."}]
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const [, , OUT, JS] = process.argv; const S = JSON.parse(fs.readFileSync(JS, 'utf8'));
const b64 = p => 'data:image/' + (p.endsWith('.png') ? 'png' : 'jpeg') + ';base64,' + fs.readFileSync(p).toString('base64');
const LOGO = `<img src="${b64(path.join(__dirname, '..', 'assets', 'logo.png'))}" style="height:96px;display:block">`;
const esc = s => String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;');
const hl = (t, d) => d ? esc(t).replace(esc(d), `<span class="k">${esc(d)}</span>`) : esc(t);
const CSS = `@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500;600;700&display=swap');
*{box-sizing:border-box;margin:0;padding:0}body{width:1080px;font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased}
.s{position:relative;width:1080px;height:1350px;display:flex;flex-direction:column;overflow:hidden}
.in{flex:1;display:flex;flex-direction:column;padding:84px 88px 56px}
.dark{background:#3E7028;color:#F3EFE6}.light{background:#F3EFE6;color:#1E2A18}
.top{display:flex;justify-content:space-between;align-items:center}
.tag{font-family:'Space Grotesk';font-weight:700;letter-spacing:.12em;font-size:30px;padding:14px 24px;border-radius:8px;text-transform:uppercase}
.dark .tag{color:#3E7028;background:#F3EFE6}.light .tag{color:#F7F4ED;background:#9E703C}
.n{font-size:32px;font-weight:600;opacity:.75}
h1{font-family:'Space Grotesk';font-weight:700;line-height:1.14;letter-spacing:-.01em}
.dark h1{color:#F7F4ED}.light h1{color:#214215}
.k{background:linear-gradient(transparent 16%,#9E703C 16%,#9E703C 94%,transparent 94%);color:#F7F4ED;padding:0 .14em;border-radius:.12em;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.light .k{background:linear-gradient(transparent 16%,#3E7028 16%,#3E7028 94%,transparent 94%)}
.p{font-size:40px;line-height:1.4}.small{font-size:30px;line-height:1.45;opacity:.85}
.mid{flex:1;display:flex;flex-direction:column;justify-content:center;gap:40px}
.foot{background:#ECE7DC;display:flex;align-items:center;justify-content:space-between;padding:30px 88px 46px;border-top:1px solid #DDD6C8}
.foot .who{font-size:26px;color:#214215;font-weight:600}
.bar{position:absolute;left:0;right:0;bottom:0;height:18px;display:flex}.bar i{flex:1}
.swipe{font-size:32px;font-weight:600;opacity:.9}
.list{display:flex;flex-direction:column;gap:28px}.li{display:flex;gap:28px;align-items:flex-start;font-size:37px;line-height:1.35}
.dot{flex:0 0 62px;height:62px;border-radius:50%;background:#3E7028;color:#F7F4ED;font-family:'Space Grotesk';font-weight:700;font-size:30px;display:flex;align-items:center;justify-content:center;margin-top:-2px}
.box{background:#E9E0CF;border-left:12px solid #9E703C;padding:26px 32px;font-size:33px;line-height:1.4;border-radius:6px;color:#52310C;font-weight:500}
.dark .box{background:#356123;color:#F7F4ED;border-left-color:#6EC4DB}
.foto{position:relative;flex:1;margin:0 88px;border-radius:14px;overflow:hidden;background:#214215}.foto img{width:100%;height:100%;object-fit:cover;display:block}
.cap{font-size:32px;line-height:1.4;padding:28px 88px 0}`;
const bar = `<div class="bar"><i style="background:#9E703C"></i><i style="background:#3E7028"></i><i style="background:#6EC4DB"></i></div>`;
const foot = `<div class="foot">${LOGO}<div class="who">Atendimento em todo o Brasil</div></div>`;
const top = (s, i) => `<div class="top"><div class="tag">${esc(s.tag || 'Vertente')}</div><div class="n">${i + 1}/${S.length}</div></div>`;
const fonte = s => s.fonte ? `<div class="small"><b>Fonte:</b> ${esc(s.fonte)}</div>` : '';
function slide(s, i) {
  if (s.tipo === 'foto') return `<div class="s light"><div class="in" style="flex:0;padding-bottom:28px">${top(s, i)}<h1 style="font-size:${s.tam || 58}px;margin-top:34px">${hl(s.titulo, s.destaque)}</h1></div><div class="foto"><img src="${b64(s.foto)}"></div><div class="cap">${esc(s.legenda)}</div><div style="height:30px"></div>${foot}${bar}</div>`;
  const theme = (s.tipo === 'capa' || s.tipo === 'contato') ? 'dark' : 'light';
  let mid = `<h1 style="font-size:${s.tam || (s.tipo === 'capa' ? 92 : 72)}px">${hl(s.titulo, s.destaque)}</h1>`;
  if (s.texto) mid += `<div class="p">${esc(s.texto)}</div>`;
  if (s.itens) mid += `<div class="list">${s.itens.map((t, k) => `<div class="li"><div class="dot">${k + 1}</div><div>${esc(t)}</div></div>`).join('')}</div>`;
  if (s.caixa) mid += `<div class="box">${esc(s.caixa)}</div>`;
  if (s.tipo === 'contato') mid += `<div class="p">WhatsApp<br><b style="font-size:56px">(73) 93618-0464</b></div>`;
  mid += fonte(s);
  return `<div class="s ${theme}"><div class="in">${top(s, i)}<div class="mid">${mid}</div>${s.swipe ? `<div class="swipe">${esc(s.swipe)}</div>` : ''}</div>${foot}${bar}</div>`;
}
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (let i = 0; i < S.length; i++) {
    await pg.setContent(`<html><head><style>${CSS}</style></head><body>${slide(S[i], i)}</body></html>`);
    await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(300);
    await pg.screenshot({ path: path.join(OUT, `ig-${String(i + 1).padStart(2, '0')}.jpg`), type: 'jpeg', quality: 95 });
  }
  await b.close();
})();
