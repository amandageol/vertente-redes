const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');
const P=__dirname,D=17.03,b64=f=>'data:image/'+(f.endsWith('png')?'png':'jpeg')+';base64,'+fs.readFileSync(f).toString('base64');
const L=JSON.parse(fs.readFileSync(P+'/fala.json'));
const html=`<style>*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:#111;font-family:Inter;position:relative}
.s{position:absolute;inset:0;overflow:hidden}.s>img{position:absolute;transform-origin:0 0;left:0;top:0}
#g{position:absolute;inset:0 0 auto;height:820px;background:linear-gradient(rgba(8,18,8,.80),rgba(8,18,8,.66) 65%,transparent)}
#lp{position:absolute;width:400px;height:400px;border-radius:50%;border:12px solid #F3EFE6;box-shadow:0 14px 50px rgba(0,0,0,.55),inset 0 0 40px rgba(0,0,0,.35);overflow:hidden;background:#222}#lp img{position:absolute;transform-origin:0 0;left:0;top:0}
#cb{position:absolute;width:150px;height:30px;border-radius:15px;background:#F3EFE6;transform-origin:0 50%;box-shadow:0 8px 24px rgba(0,0,0,.5)}
.x{position:absolute;left:60px;width:860px;top:290px;height:310px;display:flex;align-items:center;justify-content:center;text-align:center;color:#F3EFE6;font-weight:800;line-height:1.2;letter-spacing:-1px;text-shadow:0 3px 14px rgba(0,0,0,.6)}
.x>div{text-wrap:balance;position:relative;isolation:isolate}.w{display:inline-block;position:relative;white-space:nowrap}.w.d::before{content:'';position:absolute;inset:4px -10px;border-radius:16px;background:#9E703C;z-index:-1;transform:scaleX(var(--p,0));transform-origin:0 50%}.w.d+.w.d::before{left:-21px}
.et{position:absolute;font:700 36px Inter;color:#214215;background:#F3EFE6;border-radius:14px;padding:12px 20px;box-shadow:0 8px 26px rgba(0,0,0,.4)}
#lg{position:absolute;left:60px;top:1420px;background:rgba(243,239,230,.95);border-radius:16px;padding:10px 18px}#lg img{height:62px;display:block}
svg{position:absolute;inset:0}</style>
<div class=s id=sv><img id=v></div><div class=s id=sf><img id=f src="${b64(P+'/foto.jpg')}"></div>
<div id=cb></div><div id=lp><img id=f2 src="${b64(P+'/foto.jpg')}"></div>
<svg width=1080 height=1920><path id=l1 fill=none stroke=#F3EFE6 stroke-width=6 stroke-linecap=round d="M330 922 L455 1000"/><path id=l2 fill=none stroke=#F3EFE6 stroke-width=6 stroke-linecap=round d="M700 1275 L715 1385"/></svg>
<div class=et id=e1>Análise química</div><div class=et id=e2>Coliformes e E. coli</div>
<div id=g></div>${L.map((f,i)=>{let on=false;return `<div class=x data-i=${i} style="font-size:${f.tam}px"><div>${f.t.split(' ').map((w,j)=>{if(w[0]=='*')on=true;const h=`<span class="w${on?' d':''}" data-j=${j}>${w.replace(/\*/g,'')}</span>`;if(w.endsWith('*'))on=false;return h}).join(' ')}</div></div>`}).join('')}
<div id=lg><img src="${b64('/home/user/vertente-redes/assets/logo.png')}"></div>
<script>const L=${JSON.stringify(L)},$=i=>document.getElementById(i),k=x=>Math.min(1,Math.max(0,x)),s=x=>{x=k(x);return x*x*x*(x*(6*x-15)+10)},eo=x=>1-Math.pow(1-k(x),4),mx=(a,b,u)=>a+(b-a)*u;
const zoom=(el,S,X,Y,cy=960)=>{el.style.transform='translate('+(540-S*X)+'px,'+(cy-S*Y)+'px) scale('+S+')'};
const NV=[0, 1.647, 4.85, 7.57, 10.657, 13.913, 15.487, 18],AN=[0,2.0,6.1,8.2,10.75,12.9,15,17],mp=t=>{let i=0;while(i<6&&t>=NV[i+1])i++;return AN[i]+(t-NV[i])/(NV[i+1]-NV[i])*(AN[i+1]-AN[i])};window.em=async(tr,src)=>{const t=mp(tr);const foto=(t>=2.0&&t<6.1)||(t>=8.15&&t<10.75);$('sf').style.opacity=foto?1:0;
if(src){$('v').src=src;await $('v').decode()}
const seg=t<2?[0,2,1.0,1.10,540,1440]:t<8.2?[6.1,8.15,1.0,1.09,540,1440]:[10.75,12.9,1.12,1.0,540,1440];{const u=k((t-seg[0])/(seg[1]-seg[0]));const S=mx(seg[2],seg[3],s(u*.5+.25)*1);$('v').style.transform='translate('+(540-S*seg[4])+'px,'+(1100-S*1500)+'px) scale('+S+')'}
// foto 1512x2016
let S,X,Y;if(t<6.2){const u=s((t-1.4)/5);S=mx(1.12,1.28,u);X=mx(730,770,u);Y=mx(900,890,u)}else{const u=eo((t-8.15)/2.4);S=mx(1.2,1.08,u);X=mx(780,760,u);Y=mx(1000,932,u)}
X+=Math.sin(t*1.1)*5;zoom($('f'),S,X,Y,1000);
// lupa: percorre a garrafa e o frasco
const K=[[2.0,900,1500],[2.7,760,700],[3.6,745,1010],[4.5,745,1200],[5.3,700,860],[5.75,700,860],[6.1,690,840]];let i=0;while(i<K.length-2&&t>K[i+1][0])i++;const u=s((t-K[i][0])/(K[i+1][0]-K[i][0])),lx=mx(K[i][1],K[i+1][1],u),ly=mx(K[i][2],K[i+1][2],u);
const on=t>=2.05&&t<6.1,ap=eo((t-2.05)/.5),R=200,cx=540+S*(lx-X),cy=1000+S*(ly-Y),Z=S*2.6;
$('lp').style.opacity=$('cb').style.opacity=on?ap*(1-s((t-5.72)/.33)):0;$('lp').style.transform='translate('+(cx-R)+'px,'+(cy-R)+'px) scale('+(.7+.3*ap)+')';$('f2').style.transform='translate('+(188-Z*lx)+'px,'+(188-Z*ly)+'px) scale('+Z+')';
$('cb').style.transform='translate('+(cx+137)+'px,'+(cy+122)+'px) rotate(45deg)';
[['e1','l1',8.75,90,850],['e2','l2',9.35,500,1205]].forEach(([e,l,t0,x,y])=>{const a=foto&&t>8.1?eo((t-t0)/.5):0;$(e).style.opacity=a;$(e).style.transform='translate('+x+'px,'+(y+(1-a)*24)+'px)';$(e).style.left=$(e).style.top='0';$(l).style.opacity=a;$(l).style.strokeDasharray=170;$(l).style.strokeDashoffset=170*(1-a)});
{const t=tr;document.querySelectorAll('.x').forEach((x,i)=>{const f=L[i],fim=i<L.length-1?L[i+1].ini-.08:99,y=i?eo((t-f.ini+.1)/.35):1,z=1-s((t-fim+.12)/.16);x.style.opacity=t<f.ini-.1&&i?0:Math.min(y,z);x.style.transform='translateY('+(1-y)*24+'px)';
const ws=[...x.querySelectorAll('.w')],T=ws.map(w=>w.textContent.length+1.2),tot=T.reduce((a,b)=>a+b);let c=0;ws.forEach((w,j)=>{const t0=f.ini+(f.fim-f.ini)*c/tot;c+=T[j];const a=eo((t-t0+.06)/.25);w.style.opacity=i?.45+.55*a:1;w.style.transform='translateY('+(-4*Math.sin(Math.PI*k((t-t0+.06)/.4)))+'px)';w.style.setProperty('--p',i?s((t-t0+.06)/.32):Math.max(.0,s((t+.25)/.35)))})})}}</script>`;
(async()=>{const b=await chromium.launch(),mk=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.error('ERRO',e.message));await p.setContent(html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);return p};
const NV=[0, 1.647, 4.85, 7.57, 10.657, 13.913, 15.487, 18];const quad=t=>{let l,n,m;if(t<NV[1]){l='a';n=t*30;m=72}else if(t<NV[3]){l='c';n=(t-NV[2])/(NV[3]-NV[2])*77;m=78}else if(t<NV[5]){l='d';n=(t-NV[4])*30;m=102}else if(t<NV[6]){l='g';n=(t-NV[5])*30;m=78}else{l='e';n=(t-NV[6])*30;m=69}return b64(P+'/q/'+l+String(Math.max(1,Math.min(m,Math.round(n)+1))).padStart(3,'0')+'.jpg')};
const q=async(p,t)=>{const v=t<NV[1]+.05||(t>NV[2]-.1&&t<NV[3]+.05)||t>NV[4]-.05;await p.evaluate(([t,s])=>window.em(t,s),[t,v?quad(t):null]);return p.screenshot({type:'jpeg',quality:93})};
if(process.argv[2]){const p=await mk();for(const t of process.argv[2].split(','))fs.writeFileSync(P+'/t_'+t+'.jpg',await q(p,+t));return b.close()}
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',P+'/v.mp4'],{stdio:['pipe','inherit','inherit']});const W=4,ps=await Promise.all([...Array(W)].map(mk)),n=Math.round((D+.4)*30);
for(let f=0;f<n;f+=W)for(const j of await Promise.all(ps.slice(0,Math.min(W,n-f)).map((p,i)=>q(p,(f+i)/30))))if(!ff.stdin.write(j))await new Promise(r=>ff.stdin.once('drain',r));
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close()})();
