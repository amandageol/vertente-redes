const { chromium } = require('playwright'); const { spawn } = require('child_process');
const [,, url, out, dur, fps, t0, k, only] = process.argv;
(async()=>{const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.error('ERR',e.message));
await p.goto(url);await p.waitForFunction(()=>window.pronto===true,{timeout:60000});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
if(only){for(const ts of only.split(',')){await p.evaluate(t=>render(t),+t0+(+ts)*(+k));await p.screenshot({path:out.replace('.mp4',`_${ts}.jpg`),type:'jpeg',quality:80});}await b.close();return;}
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',fps,'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',out]);
const n=Math.round(+dur*+fps);const t1=Date.now();
for(let i=0;i<n;i++){await p.evaluate(t=>render(t),+t0+(i/+fps)*(+k));const buf=await p.screenshot({type:'jpeg',quality:88});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%300==0)console.log(i,((Date.now()-t1)/1000).toFixed(0)+'s');}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();})();
