// Gera artes de story 1080x1920 da Vertente.
// Uso:
//   node scripts/story.js sobreposicao saida.png '{"titulo":"...","destaque":"...","sub":"..."}'
//      -> PNG transparente com cartão de texto para pôr sobre foto ou vídeo real (story 1)
//   node scripts/story.js cartao saida.jpg '{"titulo":"...","destaque":"...","texto":"...","palavra":"ENCOSTA"}'
//      -> cartão verde da marca com chamada "Responda este story com PALAVRA" e WhatsApp (story 2)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const [, , modo, saida, json] = process.argv; const o = JSON.parse(json || '{}');
const logo = 'data:image/png;base64,' + fs.readFileSync(path.join(__dirname, '..', 'assets', 'logo.png')).toString('base64');
const esc = s => String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;');
const tit = esc(o.titulo).replace(esc(o.destaque), `<span class="k">${esc(o.destaque)}</span>`);
const css = `@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@500;600;700&display=swap');*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;background:transparent;font-family:Inter}.h{font-family:'Space Grotesk';font-weight:700}.k{background:#9E703C;color:#F7F4ED;padding:0 14px;border-radius:12px;box-decoration-break:clone;-webkit-box-decoration-break:clone}`;
const bar = `<div style="position:absolute;left:0;right:0;bottom:0;height:18px;display:flex"><i style="flex:1;background:#9E703C"></i><i style="flex:1;background:#3E7028"></i><i style="flex:1;background:#6EC4DB"></i></div>`;
const pages = {
  sobreposicao: `<div style="position:absolute;left:60px;right:60px;top:${o.topo || 1240}px;background:rgba(243,239,230,.94);border-radius:28px;padding:34px 38px;box-shadow:0 14px 40px rgba(0,0,0,.3)"><div class="h" style="font-size:62px;line-height:1.14;color:#214215">${tit}</div>${o.sub ? `<div style="font:600 34px/1.35 Inter;color:#3a4a33;margin-top:18px">${esc(o.sub)}</div>` : ''}</div>${bar}`,
  cartao: `<div style="position:absolute;inset:0;background:#3E7028"></div><div style="position:absolute;left:70px;top:110px;display:inline-block;background:#ECE7DC;border-radius:16px;padding:14px 20px"><img src="${logo}" style="height:96px;display:block"></div>
  <div class="h" style="position:absolute;left:70px;right:70px;top:500px;font-size:92px;line-height:1.12;color:#F7F4ED">${tit}</div>
  <div style="position:absolute;left:70px;right:70px;top:${o.topoTexto || 880}px;font:500 44px/1.4 Inter;color:#F3EFE6">${esc(o.texto)}${o.palavra ? ` Responda este story com a palavra <b style="background:#F3EFE6;color:#214215;padding:2px 16px;border-radius:10px">${esc(o.palavra)}</b> e enviaremos o checklist por mensagem direta.` : ''}</div>
  <div style="position:absolute;left:70px;right:70px;top:1400px;background:#F3EFE6;border-radius:26px;padding:30px 36px"><div class="h" style="font-size:44px;color:#214215">Solicite uma avaliação técnica</div><div style="font:700 40px Inter;color:#3E7028;margin-top:10px">WhatsApp (73) 93618-0464</div></div>${bar}`,
};
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.setContent(`<html><head><style>${css}</style></head><body>${pages[modo]}</body></html>`);
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  const jpg = saida.endsWith('.jpg');
  await p.screenshot({ path: saida, omitBackground: modo === 'sobreposicao', type: jpg ? 'jpeg' : 'png', ...(jpg ? { quality: 92 } : {}) });
  await b.close();
})();
