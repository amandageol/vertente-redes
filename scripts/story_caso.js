// Stories a partir das artes dispensadas dos carrosséis (Amanda, 28/12).
// uso: node scripts/story_caso.js   (lê CASOS, grava kits/<data>/story-*/story.jpg e story.json)
const {chromium}=require('playwright'),fs=require('fs'),R=__dirname+'/..';
const b64=(p,m)=>`data:${m};base64,`+fs.readFileSync(p).toString('base64');
const enc=s=>s.replace(/NO PÉ DO TALUDE/g,'NO PÉ DA ENCOSTA').replace(/TALUDE REVEGETADO/g,'ENCOSTA REVEGETADA');
const CASOS=[
 ['2026-12-28/carrossel-cicatriz-via','sinais','2027-01-12/story-rodovia-sinais',{sup:'Há uma rodovia no pé desta encosta.',tit:'A lona é <i>suficiente?</i>',cap:'A lona é <i>provisória.</i> A água já abriu sulcos na encosta.',pe:'Reel completo no perfil'}],
 ['2026-12-30/carrossel-rocha-fraturada','sinais','2027-01-13/story-rocha-sinais',{pe:'Reel amanhã, às 18h, no perfil'}],
 ['2026-12-30/carrossel-rocha-fraturada','obra','2027-01-15/story-rocha-obra'],
 ['2027-01-03/carrossel-corte-sulcos','sinais','2027-01-20/story-sulcos-sinais',{pe:'Reel amanhã, às 18h, no perfil'}],
 ['2027-01-03/carrossel-corte-sulcos','obra','2027-01-22/story-sulcos-obra'],
 ['2027-01-05/carrossel-escarpa-topo','sinais','2027-01-27/story-topo-sinais',{pe:'Reel amanhã, às 18h, no perfil'}],
 ['2027-01-05/carrossel-escarpa-topo','obra','2027-01-29/story-topo-obra'],
 ['2027-01-07/carrossel-bloco-balanco','sinais','2027-02-03/story-bloco-sinais',{pe:'Reel amanhã, às 18h, no perfil'}],
 ['2027-01-07/carrossel-bloco-balanco','obra','2027-02-05/story-bloco-obra']];
const marca=f=>f.texto.replace(f.destaque,`<i>${f.destaque}</i>`);
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [kit,modo,dest,o={}] of CASOS){const d=`${R}/kits/${kit}`,c=JSON.parse(fs.readFileSync(d+'/carrossel.json'));
 const ob=modo=='obra',m=marca(ob?c.frases.gancho:c.frases.abertura).match(/^(?:<small>(.*?)<\/small>)?(.*)$/);
 const sup=o.sup||m[1]||'Uma solução possível',tit=o.tit||m[2],cap=o.cap||marca(ob?c.frases.ganho:c.frases.drible),pe=o.pe||'Responda <b>ENCOSTA</b> e receba o checklist';
 await p.setContent(`<style>*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;background:#f2ede2;font-family:Inter,'DejaVu Sans',sans-serif;position:relative;color:#1f4014}
 .q{position:absolute;top:200px;left:60px;right:60px;text-align:center}.q small{display:block;font-size:36px;font-weight:500;margin-bottom:8px}.q div{text-wrap:balance;font-size:54px;font-weight:800;line-height:1.15}
 i{background:#a5713a;color:#f7f2e7;border-radius:10px;padding:0 14px;font-style:normal;white-space:nowrap}
 .f{position:absolute;left:76px;top:400px;width:1080px;height:1350px;transform:scale(.86);transform-origin:0 0;border-radius:36px;overflow:hidden;box-shadow:0 14px 40px #0003}.f>img{width:1080px;height:1350px;display:block}.f svg{position:absolute;inset:0}
 .l{position:absolute;right:28px;top:24px;background:#f2ede2;border-radius:14px;padding:12px 16px}.l img{height:56px;display:block}
 .t{fill:none;stroke:#f7f2e7;stroke-width:6;stroke-linecap:round;stroke-linejoin:round;filter:drop-shadow(0 2px 3px #000a)}.fino{stroke-width:4}.tr{stroke-dasharray:16 12}
 .cx{fill:#16300eee}.rot{font:800 26px Inter;fill:#f7f2e7;letter-spacing:.8px}
 .c{position:absolute;left:76px;width:929px;top:1330px;padding:0 40px}.c div{background:#16300ef2;color:#f7f2e7;border-radius:22px;padding:24px 28px;text-align:center;text-wrap:balance;font-size:38px;font-weight:700;line-height:1.35}
 .c u{display:block;text-decoration:none;font-size:27px;font-weight:500;margin-top:10px;opacity:.95}.il{position:absolute;left:0;right:0;top:1580px;text-align:center;font-size:25px;font-weight:600}</style>
 <div class=q><small>${sup}</small><div>${tit}</div></div>
 <div class=f><img src="${b64(d+(ob?'/render.jpg':'/base.jpg'),'image/jpeg')}"><svg viewBox="0 0 1080 1350" width=1080 height=1350>${enc(ob?c.svg_render:c.svg2)}</svg><div class=l><img src="${b64(R+'/assets/logo.png','image/png')}"></div></div>
 <div class=c><div>${cap}<u>${pe}</u></div></div><div class=il>${ob?'Imagem ilustrativa. A solução depende de análise técnica.':'Foto real de campo, Vertente'}</div>`);
 await p.evaluate(async()=>{await document.fonts.ready;document.querySelectorAll('.rot').forEach(t=>{const q=t.getBBox(),r=document.createElementNS('http://www.w3.org/2000/svg','rect');for(const [k,v] of Object.entries({x:q.x-14,y:q.y-6,width:q.width+28,height:q.height+12,rx:10,class:'cx'}))r.setAttribute(k,v);t.before(r)})});
 const D=`${R}/kits/${dest}`;fs.mkdirSync(D,{recursive:true});await p.screenshot({path:D+'/story.jpg',type:'jpeg',quality:93});
 fs.writeFileSync(D+'/story.json',JSON.stringify({tipo:'story',arquivos:[`kits/${dest}/story.jpg`]},null,1));}
await b.close()})();
