// Gera materiais/checklist-terreno.pdf (material de apoio enviado a quem comenta TERRENO).
// Uso: node scripts/material_terreno.js [pasta_previa_jpg]
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const raiz = path.join(__dirname, '..');
const logo = 'data:image/png;base64,' + fs.readFileSync(path.join(raiz, 'assets', 'logo.png')).toString('base64');
const previa = process.argv[2];
const css = `@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500;600;700&display=swap');
*{margin:0;padding:0;box-sizing:border-box}body{font-family:Inter;color:#1E2A18}
.pg{width:1080px;height:1350px;position:relative;background:#F3EFE6;overflow:hidden;page-break-after:always}
.h{font-family:'Space Grotesk';font-weight:700;color:#214215}.k{background:#9E703C;color:#F7F4ED;padding:0 14px;border-radius:10px}
.ft{position:absolute;left:0;right:0;bottom:0;height:170px;background:#ECE7DC;display:flex;align-items:center;justify-content:space-between;padding:0 70px 14px}
.ft img{height:92px}.ft div{font:600 28px Inter;color:#214215}
.bar{position:absolute;left:0;right:0;bottom:0;height:16px;display:flex}.bar i{flex:1}
.tag{display:inline-block;background:#E9E0CF;color:#214215;font:700 24px Inter;letter-spacing:.12em;padding:10px 20px;border-radius:10px;text-transform:uppercase}
.q{display:flex;gap:26px;align-items:flex-start;background:#FBF8F1;border:3px solid #E0D6C2;border-radius:22px;padding:18px 28px;margin-bottom:12px}
.n{flex:0 0 64px;height:64px;border-radius:50%;background:#3E7028;color:#F7F4ED;font:700 32px 'Space Grotesk';display:flex;align-items:center;justify-content:center}
.q p{font:500 27px/1.3 Inter}.q b{color:#214215}.box{flex:0 0 46px;height:46px;border:4px solid #9E703C;border-radius:10px;margin-top:8px}`;
const foot = `<div class="ft"><img src="${logo}"><div>Atendimento em todo o Brasil</div></div><div class="bar"><i style="background:#9E703C"></i><i style="background:#3E7028"></i><i style="background:#6EC4DB"></i></div>`;
const Q = ['<b>Altitude (hipsometria):</b> mostra as cotas do terreno, do ponto mais baixo ao mais alto.',
 '<b>Declividade:</b> indica onde a encosta é íngreme demais para ocupar sem estudo de estabilidade.',
 '<b>Formas do relevo:</b> separa topos, encostas e vales, cada um com comportamento diferente.',
 '<b>Hidrografia e APP:</b> localiza os cursos d’água e as faixas de preservação permanente.',
 '<b>Vegetação:</b> identifica os estágios da mata e as áreas com supressão autorizada.',
 '<b>Restrições e aptidão:</b> cruza tudo num só mapa e mostra onde ocupar e onde preservar.',
 '<b>Corte e aterro:</b> compara o terreno natural com o projetado e mostra onde o solo sai e onde entra.'];
const html = `<html><head><style>${css}</style></head><body>
<div class="pg" style="background:#3E7028"><div style="position:absolute;left:80px;top:90px" class="tag">Material de apoio · Vertente</div>
<div class="h" style="position:absolute;left:80px;right:80px;top:300px;font-size:96px;line-height:1.12;color:#F7F4ED">Os <span class="k">mapas</span> de que todo projeto precisa</div>
<div style="position:absolute;left:80px;right:80px;top:720px;font:500 40px/1.4 Inter;color:#F3EFE6">Checklist com 7 mapas para conhecer o terreno antes de definir onde e como construir.</div>${foot}</div>
<div class="pg"><div style="padding:64px 70px 0"><div class="tag">Checklist</div><div class="h" style="font-size:48px;margin:18px 0 24px">Seu projeto tem estes mapas?</div>
${Q.map((q, i) => `<div class="q"><div class="n">${i + 1}</div><p style="flex:1">${q}</p><div class="box"></div></div>`).join('')}</div>${foot}</div>
<div class="pg"><div style="padding:70px 80px 0"><div class="tag">Resultado</div>
<div class="h" style="font-size:64px;line-height:1.15;margin:24px 0">Faltou algum <span class="k">mapa</span>?</div>
<p style="font:500 30px/1.42 Inter;margin-bottom:20px">Sem a leitura do terreno, o projeto pode ocupar áreas íngremes, faixas de APP ou trechos que exigem cortes e aterros maiores que o necessário. Corrigir isso durante a obra costuma custar mais caro.</p>
<p style="font:500 30px/1.42 Inter;margin-bottom:28px">A Vertente elabora a caracterização do terreno, a carta de restrições e aptidão e o estudo de corte e aterro, em apoio ao projetista e ao empreendedor.</p>
<div style="background:#3E7028;border-radius:26px;padding:34px 40px;color:#F7F4ED"><div class="h" style="color:#F7F4ED;font-size:52px">Solicite uma avaliação técnica</div><div style="font:700 40px Inter;margin-top:14px">WhatsApp (73) 93618-0464</div><div style="font:500 28px Inter;margin-top:10px">Informe a cidade, o estado e o tipo de empreendimento.</div></div>
<p style="font:500 24px/1.4 Inter;color:#56604f;margin-top:22px">Fontes: Lei nº 12.651/2012, art. 4º (Áreas de Preservação Permanente) e Lei nº 6.766/1979, art. 3º (parcelamento do solo em áreas de declividade igual ou superior a 30%). Material informativo; não substitui a análise técnica do caso.</p></div>${foot}</div>
</body></html>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.setContent(html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  await p.pdf({ path: path.join(raiz, 'materiais', 'checklist-terreno.pdf'), width: '1080px', height: '1350px', printBackground: true });
  if (previa) { const els = await p.$$('.pg'); for (let i = 0; i < els.length; i++) await els[i].screenshot({ path: path.join(previa, `ck-${i + 1}.jpg`), type: 'jpeg', quality: 85 }); }
  await b.close();
})();
