const { chromium } = require('playwright'); const { spawn } = require('child_process');
const [,, html, out, dur, fps, t0, k, only] = process.argv;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
if(only){for(const ts of only.split(',')){await p.evaluate(t=>render(t),+t0+(+ts)*(+k));await p.screenshot({path:out.replace('.mp4',`_${ts}.jpg`),type:'jpeg',quality:80});}await b.close();return;}
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',fps,'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',out]);
const n=Math.round(+dur*+fps);
for(let i=0;i<n;i++){await p.evaluate(t=>render(t),+t0+(i/+fps)*(+k));const buf=await p.screenshot({type:'jpeg',quality:88});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();})();
