const { chromium } = require('playwright'); const fs=require('fs'); const {spawn}=require('child_process');
const [,,mode,from,to,out,step]=process.argv; const FPS=30;
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
 const logo='data:image/png;base64,'+fs.readFileSync('/home/user/vertente-redes/assets/logo.png').toString('base64');
 const ph=n=>'data:image/jpeg;base64,'+fs.readFileSync(__dirname+'/'+n+'.jpg').toString('base64'); await pg.addInitScript(`window.LOGO=${JSON.stringify(logo)};window.PH=${JSON.stringify({corte:ph('corte'),escada:ph('escada'),muro:ph('muro')})};window.HOOK=${process.env.HOOK||5};window.NARR=57.5;`);
 await pg.goto('file://'+__dirname+'/anim.html'); await pg.evaluate(()=>document.fonts.ready); await pg.waitForTimeout(800);
 const a=+from,z=+to,st=+(step||1/FPS);
 if(mode==='png'){fs.mkdirSync(out,{recursive:true});let i=0;for(let t=a;t<z-1e-6;t+=st){await pg.evaluate(t=>render(t),t);await pg.screenshot({path:`${out}/${String(i++).padStart(5,'0')}.png`,omitBackground:true});}}
 else if(mode==='still'){for(const t of from.split(',')){await pg.evaluate(t=>render(t),+t);await pg.screenshot({path:`${out}-${t}.jpg`,type:'jpeg',quality:80});}}
 else {const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','veryfast',out]);
  for(let t=a;t<z-1e-6;t+=st){await pg.evaluate(t=>render(t),t);const buf=await pg.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));}
 await b.close();})();
