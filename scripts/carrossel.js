// Gera lâminas de carrossel 1080x1350 no molde da Vertente a partir de um JSON.
// Uso: node scripts/carrossel.js <pasta_saida> <slides.json>
// slides.json: [{"tipo":"capa"|"texto"|"lista"|"foto"|"contato", "tag":"...", "titulo":"...", "destaque":"...",
//               tipos visuais: "anotada" (foto com setas: foto, recorte [y0,y1], notas [{x,y,titulo,texto}]), "versus" (esq/dir {nome,itens}, escala), "fluxo" (linhas [[causa,efeito]], cabecalho), "etapas" (passos [{t,d}]); capa aceita "chips"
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
.cap{font-size:32px;line-height:1.4;padding:28px 88px 0}
.chips{display:flex;align-items:center;gap:18px;flex-wrap:wrap}.chip{font-family:'Space Grotesk';font-weight:700;font-size:38px;padding:14px 28px;border-radius:40px;background:#F3EFE6;color:#214215}.arw{font-size:44px;color:#6EC4DB;font-weight:700}
.lbl{position:absolute;width:350px;background:#E9E0CF;border-left:10px solid #9E703C;border-radius:8px;padding:16px 20px}.lbl b{display:block;font-family:'Space Grotesk';font-size:33px;color:#214215;line-height:1.15}.lbl span{display:block;font-size:26px;line-height:1.35;color:#3a3a30;margin-top:6px}
.vs{display:flex;gap:0;align-items:stretch}.col{flex:1;border-radius:18px;padding:30px 30px 34px}.col h3{font-family:'Space Grotesk';font-size:50px;margin-bottom:18px}.col .it{font-size:34px;line-height:1.35;margin:14px 0;padding-left:44px;position:relative}.col .it:before{content:'';position:absolute;left:0;top:12px;width:24px;height:24px;border-radius:50%;background:currentColor;opacity:.55}
.vsmid{flex:0 0 90px;display:flex;align-items:center;justify-content:center;font-family:'Space Grotesk';font-weight:700;font-size:40px;color:#9E703C}
.esc{margin-top:34px}.esc .bar2{height:22px;border-radius:12px;background:linear-gradient(90deg,#E9C48F,#9E703C 50%,#5b3b1a)}.esc .ends{display:flex;justify-content:space-between;font-size:29px;font-weight:600;margin-top:10px;color:#214215}
.fl{display:flex;flex-direction:column;gap:26px}.row{display:flex;align-items:center}.ca{flex:0 0 380px;background:#E9E0CF;border-radius:14px;padding:22px 24px;font-size:30px;line-height:1.3;font-weight:600;color:#52310C}.ef{flex:1;background:#3E7028;border-radius:14px;padding:22px 24px;font-size:30px;line-height:1.3;font-weight:600;color:#F7F4ED}.conn{flex:0 0 96px;height:40px}
.et{display:flex;flex-direction:column}.st{display:flex;gap:30px;align-items:flex-start}.st .c{flex:0 0 84px;height:84px;border-radius:50%;background:#3E7028;color:#F7F4ED;font-family:'Space Grotesk';font-weight:700;font-size:40px;display:flex;align-items:center;justify-content:center}.st .tx b{display:block;font-family:'Space Grotesk';font-size:42px;color:#214215;line-height:1.1;margin-top:6px}.st .tx span{font-size:30px;color:#3a3a30;line-height:1.35}.vl{width:84px;height:56px;display:flex;justify-content:center}`;
const bar = `<div class="bar"><i style="background:#9E703C"></i><i style="background:#3E7028"></i><i style="background:#6EC4DB"></i></div>`;
const foot = `<div class="foot">${LOGO}<div class="who">Atendimento em todo o Brasil</div></div>`;
const top = (s, i) => `<div class="top"><div class="tag">${esc(s.tag || 'Vertente')}</div><div class="n">${i + 1}/${S.length}</div></div>`;
const fonte = s => s.fonte ? `<div class="small"><b>Fonte:</b> ${esc(s.fonte)}</div>` : '';
const AR = (c) => `<svg class="conn" viewBox="0 0 96 40"><line x1="8" y1="20" x2="78" y2="20" stroke="${c}" stroke-width="6" stroke-linecap="round"/><path d="M70 8 L90 20 L70 32 Z" fill="${c}"/></svg>`;
function extra(s, i) {
  const head = `<div class="in" style="flex:0;padding-bottom:0">${top(s, i)}<h1 style="font-size:${s.tam || 62}px;margin-top:34px">${hl(s.titulo, s.destaque)}</h1></div>`;
  if (s.tipo === 'anotada') {
    const W = s.largura || 540, H = W * (s.proporcao || 1600 / 720), [y0, y1] = s.recorte || [0, 1], bh = (y1 - y0) * H;
    const T0 = s.topoFoto || 330, PX = 88, LX = PX + W + 50, n = s.notas.length, gap = 24, lh = s.alturaNota || 190;
    const tot = n * lh + (n - 1) * gap, LY = T0 + Math.max(0, (bh - tot) / 2);
    let svg = '', lab = '';
    s.notas.forEach((nt, k) => {
      const dx = PX + nt.x * W, dy = T0 + (nt.y - y0) * H, ly = LY + k * (lh + gap) + 40;
      svg += `<path d="M${LX - 4} ${ly} C ${LX - 60} ${ly}, ${dx + 60} ${dy}, ${dx + 16} ${dy}" stroke="#9E703C" stroke-width="5" fill="none" marker-end="url(#ah)"/><circle cx="${dx}" cy="${dy}" r="13" fill="#F3EFE6" stroke="#9E703C" stroke-width="6"/>`;
      lab += `<div class="lbl" style="width:${992 - LX}px;left:${LX}px;top:${LY + k * (lh + gap)}px;min-height:${lh}px"><b>${esc(nt.titulo)}</b><span>${esc(nt.texto)}</span></div>`;
    });
    return `<div class="s light">${head}<div style="position:absolute;left:${PX}px;top:${T0}px;width:${W}px;height:${bh}px;border-radius:14px;overflow:hidden"><img src="${b64(s.foto)}" style="position:absolute;left:0;top:${-y0 * H}px;width:${W}px;height:${H}px"></div>${lab}<svg style="position:absolute;left:0;top:0" width="1080" height="1350"><defs><marker id="ah" markerWidth="10" markerHeight="10" refX="5" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#9E703C"/></marker></defs>${svg}</svg><div style="flex:1"></div>${s.legenda ? `<div class="box" style="margin:0 88px 34px">${esc(s.legenda)}</div>` : ''}${foot}${bar}</div>`;
  }
  let body = '';
  if (s.tipo === 'versus') {
    const col = (c, bg, fg, dot) => `<div class="col" style="background:${bg};color:${fg}"><h3 style="color:${fg}">${esc(c.nome)}</h3>${c.itens.map(t => `<div class="it">${esc(t)}<style>.col .it:before{}</style></div>`).join('')}</div>`;
    body = `<div class="vs">${col(s.esq, '#E9E0CF', '#52310C')}<div class="vsmid">×</div>${col(s.dir, '#9E703C', '#F7F4ED')}</div>`;
    body = body.replace(/<style>.*?<\/style>/g, '');
    if (s.escala) body += `<div class="esc"><div class="bar2"></div><div class="ends"><span>← ${esc(s.escala[0])}</span><span>${esc(s.escala[1])} →</span></div></div>`;
  }
  if (s.tipo === 'fluxo') {
    body = `${s.cabecalho ? `<div class="row" style="font:700 26px 'Space Grotesk';letter-spacing:.1em;text-transform:uppercase;color:#9E703C"><div style="flex:0 0 380px">${esc(s.cabecalho[0])}</div><div style="flex:0 0 96px"></div><div style="flex:1;color:#3E7028">${esc(s.cabecalho[1])}</div></div>` : ''}<div class="fl">${s.linhas.map(([a, b]) => `<div class="row"><div class="ca">${esc(a)}</div>${AR('#9E703C')}<div class="ef">${esc(b)}</div></div>`).join('')}</div>`;
  }
  if (s.tipo === 'etapas') {
    body = `<div class="et">${s.passos.map((p, k) => `${k ? `<div class="vl"><svg width="30" height="56"><line x1="15" y1="4" x2="15" y2="40" stroke="#6EC4DB" stroke-width="6"/><path d="M4 36 L15 54 L26 36 Z" fill="#6EC4DB"/></svg></div>` : ''}<div class="st"><div class="c">${k + 1}</div><div class="tx"><b>${esc(p.t)}</b><span>${esc(p.d)}</span></div></div>`).join('')}</div>`;
  }
  return `<div class="s light"><div class="in">${top(s, i)}<div class="mid"><h1 style="font-size:${s.tam || 62}px">${hl(s.titulo, s.destaque)}</h1>${body}${fonte(s)}</div></div>${foot}${bar}</div>`;
}
function slide(s, i) {
  if (['anotada', 'versus', 'fluxo', 'etapas'].includes(s.tipo)) return extra(s, i);
  if (s.tipo === 'foto') return `<div class="s light"><div class="in" style="flex:0;padding-bottom:28px">${top(s, i)}<h1 style="font-size:${s.tam || 58}px;margin-top:34px">${hl(s.titulo, s.destaque)}</h1></div><div class="foto"><img src="${b64(s.foto)}"></div><div class="cap">${esc(s.legenda)}</div><div style="height:30px"></div>${foot}${bar}</div>`;
  const theme = (s.tipo === 'capa' || s.tipo === 'contato') ? 'dark' : 'light';
  let mid = `<h1 style="font-size:${s.tam || (s.tipo === 'capa' ? 92 : 72)}px">${hl(s.titulo, s.destaque)}</h1>`;
  if (s.texto) mid += `<div class="p">${esc(s.texto)}</div>`;
  if (s.itens) mid += `<div class="list">${s.itens.map((t, k) => `<div class="li"><div class="dot">${k + 1}</div><div>${esc(t)}</div></div>`).join('')}</div>`;
  if (s.caixa) mid += `<div class="box">${esc(s.caixa)}</div>`;
  if (s.chips) mid += `<div class="chips">${s.chips.map(c => `<span class="chip">${esc(c)}</span>`).join('<span class="arw">→</span>')}</div>`;
  if (s.tipo === 'contato') mid += `<div class="p">WhatsApp<br><b style="font-size:56px">(73) 93618-0464</b></div>`;
  mid += fonte(s);
  const bg = s.fundo ? `<img src="${b64(s.fundo)}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"><div style="position:absolute;inset:0;background:rgba(62,112,40,${s.veu || 0.82})"></div>` : '';
  return `<div class="s ${theme}">${bg}<div class="in" style="position:relative">${top(s, i)}<div class="mid">${mid}</div>${s.swipe ? `<div class="swipe">${esc(s.swipe)}</div>` : ''}</div><div style="position:relative">${foot}</div>${bar}</div>`;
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
