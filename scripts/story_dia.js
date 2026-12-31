// Story diário (Amanda, 31/12/2026: "Todo dia tem que postar um story, q não seja os reels").
// uso: node scripts/story_dia.js [AAAA-MM-DD ...]   lê stories-dia.json, grava kits/<data>/story-dia/story.{jpg,json}
const {chromium}=require('playwright'),fs=require('fs'),R=__dirname+'/..';
const b64=(p,m)=>`data:${m};base64,`+fs.readFileSync(p).toString('base64');
const m=s=>s.replace(/\*(.+?)\*/g,'<i>$1</i>'),so=process.argv.slice(2);
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
for(const s of JSON.parse(fs.readFileSync(R+'/stories-dia.json'))){if(so.length&&!so.includes(s.data))continue;
 await p.setContent(`<style>*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;background:#f2ede2;font-family:Inter,'DejaVu Sans',sans-serif;position:relative;color:#1f4014}
 .q{position:absolute;top:190px;height:210px;left:60px;right:60px;text-align:center;display:flex;flex-direction:column;justify-content:center}.q small{font-size:38px;font-weight:500;margin-bottom:10px}.q div{text-wrap:balance;font-size:60px;font-weight:800;line-height:1.15}
 i{background:#a5713a;color:#f7f2e7;border-radius:10px;padding:0 14px;font-style:normal;white-space:nowrap}
 .f{position:absolute;left:76px;top:425px;width:928px;height:1130px;border-radius:32px;overflow:hidden;box-shadow:0 14px 40px #0003;background:#ece5d6}.f>img{width:100%;height:100%;display:block;object-fit:cover;object-position:${s.pos||'50% 50%'}}
 .l{position:absolute;right:24px;top:22px;background:#f2ede2;border-radius:14px;padding:12px 16px}.l img{height:52px;display:block}
 .c{position:absolute;left:36px;right:36px;bottom:34px;background:#16300ef2;color:#f7f2e7;border-radius:22px;padding:26px 28px;text-align:center;text-wrap:balance;font-size:39px;font-weight:700;line-height:1.35}
 .c u{display:block;text-decoration:none;font-size:29px;font-weight:500;margin-top:12px}.c b{background:#a5713a;border-radius:8px;padding:0 10px}.il{position:absolute;left:0;right:0;top:1576px;text-align:center;font-size:25px;font-weight:600}</style>
 <div class=q><small>${m(s.sup)}</small><div>${m(s.tit)}</div></div>
 <div class=f><img ${s.mapa?'style="height:930px;object-fit:contain;object-position:50% 0"':''} src="${b64(R+'/'+s.foto,'image/jpeg')}"><div class=l><img src="${b64(R+'/assets/logo.png','image/png')}"></div><div class=c>${m(s.cap)}<u>${s.pe.replace(/\*(.+?)\*/g,'<b>$1</b>')}</u></div></div><div class=il>${s.nota||'Foto real de campo, Vertente'}</div>`);
 await p.evaluate(()=>document.fonts.ready);
 const k=`kits/${s.data}/story-dia`;fs.mkdirSync(`${R}/${k}`,{recursive:true});await p.screenshot({path:`${R}/${k}/story.jpg`,type:'jpeg',quality:93});
 fs.writeFileSync(`${R}/${k}/story.json`,JSON.stringify({tipo:'story',arquivos:[k+'/story.jpg']},null,1));}
await b.close()})();
