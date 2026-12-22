// Card de chamada antes da logo animada (1080x1920).
// Uso: node scripts/card_cta.js saida.png "Título com *destaque*" "Texto de apoio" "PALAVRA" [fundo.png | transparente] [altura, padrão 1920]  (palavra vazia = sem linha de palavra-chave)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const [, , out, titulo, texto, palavra, fundo, altura] = process.argv;
const H = parseInt(altura || '1920', 10); const transp = fundo === 'transparente';
const bg = fundo && !transp ? 'data:image/png;base64,' + fs.readFileSync(fundo).toString('base64') : '';
const esc = t => String(t || '').replace(/&/g, '&amp;').replace(/</g, '&lt;');
const tit = esc(titulo).replace(/\*(.+?)\*/g, '<b>$1</b>');
const logo = 'data:image/png;base64,' + fs.readFileSync(path.join(__dirname, '..', 'assets', 'logo.png')).toString('base64');
const html = `<html><head><link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@500;700&display=swap" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:${H}px;background:${transp ? 'transparent' : `#3E7028 ${bg ? `url(${bg}) center/cover` : ''}`};font-family:Inter;display:flex;align-items:center;justify-content:center}
.c{width:920px;background:#F3EFE6;border-radius:40px;padding:80px 70px;text-align:center;color:#214215}
.c img{height:120px;margin-bottom:50px}h1{font:700 78px/1.12 'Space Grotesk';margin-bottom:34px}h1 b{background:#9E703C;color:#F3EFE6;padding:0 16px;border-radius:12px}
p{font:500 40px/1.35 Inter;margin-bottom:46px}.z{display:inline-block;background:#214215;color:#F3EFE6;font:700 50px Inter;padding:26px 44px;border-radius:24px}
.k{margin-top:40px;font:700 38px Inter;color:#3E7028}.k span{background:#214215;color:#F3EFE6;padding:4px 18px;border-radius:10px}
.f{margin-top:36px;font:500 30px Inter;color:#5a6352}</style></head><body><div class="c"><img src="${logo}">
<h1>${tit}</h1>${texto ? `<p>${esc(texto)}</p>` : ''}
<div class="z">WhatsApp (73) 93618-0464</div>
${palavra ? `<div class="k">ou comente <span>${palavra}</span></div>` : ''}
<div class="f">Atendimento em todo o Brasil</div></div></body></html>`;
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: H } });
  await p.setContent(html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  await p.screenshot({ path: out, omitBackground: transp }); await b.close(); })();
