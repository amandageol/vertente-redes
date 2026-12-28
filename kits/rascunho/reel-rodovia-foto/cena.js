const W=1080,H=1920,c01=x=>Math.max(0,Math.min(1,x)),s=(a,b,x)=>{x=c01((x-a)/(b-a));return x*x*x*(x*(x*6-15)+10)},mix=(a,b,k)=>a+(b-a)*k,$=i=>document.getElementById(i);
const G=[[[300,310],[335,470],[365,590],[405,640],[425,700],[435,780],[450,860],[468,940],[466,985]],[[515,300],[535,430],[570,540],[610,620],[655,690],[668,800],[682,900],[692,1005]],[[500,720],[540,800],[565,890],[580,960],[578,1025]],[[675,220],[690,440],[735,540],[745,620],[748,700],[735,790],[735,900],[740,995]]];
const CR=[[205,350],[420,356],[620,366],[800,378],[905,388]],ME=[[205,672],[420,682],[640,698],[905,722]],DE=[[905,340],[905,1000]],PE=[[1080,985],[905,1012],[800,1030],[700,1058],[600,1088],[500,1132],[400,1186],[300,1256],[190,1345],[150,1385]];
const tela=f=>{const c=document.createElement('canvas');c.width=1080;c.height=1350;f(c.getContext('2d'));return c};
// textura A: R = proximidade do sulco, G = posição ao longo dele (água); B = canaletas (proximidade)
const linhas=(x,P,esc,cor)=>{x.lineCap='round';x.lineJoin='round';for(const [w,a] of esc){x.lineWidth=w;x.strokeStyle=cor(a);x.beginPath();P.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));x.stroke()}};
const suave=P=>{const o=[];for(let i=0;i<P.length-1;i++){const p0=P[Math.max(0,i-1)],p1=P[i],p2=P[i+1],p3=P[Math.min(P.length-1,i+2)];for(let k=0;k<14;k++){const t=k/14,f=j=>.5*(2*p1[j]+(p2[j]-p0[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t*t+(3*p1[j]-p0[j]-3*p2[j]+p3[j])*t*t*t);o.push([f(0),f(1)])}}o.push(P[P.length-1]);return o};
const Gs=G.map(suave);
const TA=tela(x=>{x.fillStyle='#000';x.fillRect(0,0,1080,1350);x.globalCompositeOperation='lighten';const e=[];for(let w=150;w>=6;w-=6)e.push([w,Math.round(255*(1-w/156))]);Gs.forEach(P=>linhas(x,P,e,a=>`rgb(${a},0,0)`))});
const cg=document.createElement('canvas');cg.width=W;cg.height=H;cg.id='gl';document.body.prepend(cg);const gl=cg.getContext('webgl2',{preserveDrawingBuffer:true,antialias:false});
const VS=`#version 300 es
in vec2 a;void main(){gl_Position=vec4(a,0.,1.);}`,FS=`#version 300 es
precision highp float;uniform sampler2D F,A;uniform float T,wet,flow,crk,sl,wipe,reg,gr,flw2;uniform vec3 cam;out vec4 O;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float v=0.,a=.5;for(int i=0;i<5;i++){v+=a*n(p);p=mat2(1.6,1.2,-1.2,1.6)*p;a*=.5;}return v;}
vec3 ph(vec2 p){vec2 u=p/vec2(1080.,1350.);u=1.-abs(1.-mod(u,2.));return texture(F,u).rgb;}
vec3 phl(vec2 p,float l){vec2 u=p/vec2(1080.,1350.);u=1.-abs(1.-mod(u,2.));return textureLod(F,u,l).rgb;}
// massa: >0 dentro
float vo(vec2 p){vec2 i=floor(p),f=fract(p);float d=9.;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 g=vec2(float(x),float(y)),o=vec2(h(i+g),h(i+g+17.));vec2 q=g+.15+.7*o-f;d=min(d,dot(q,q));}return sqrt(d);}
float alt(vec2 p){vec2 w=p+14.*vec2(fb(p*.03)-.5,fb(p*.03+5.)-.5);return .60*(1.-vo(w*.021))+.34*(1.-vo(w*.052+9.))+.20*(1.-vo(w*.13+3.))+.30*fb(p*.10);}
float M(vec2 p){float x=(p.x-575.)/(225.+70.*smoothstep(300.,900.,p.y)),e=fb(p*.012)*.28-.14;float t=smoothstep(0.,1.,(p.y-(330.+95.*x*x+60.*(fb(vec2(p.x*.02,3.))-.5)))/26.),b=1.-smoothstep(900.,960.,p.y+40.*(fb(p*.02)-.5));return min(min(t,b),smoothstep(0.,.10,1.-abs(x)+e));}
float Mw(vec2 p,float k){float x=(p.x-575.)/(225.+70.*smoothstep(300.,900.,p.y)+75.*k*smoothstep(880.,1040.,p.y)),e=fb(p*.012)*.28-.14;float yt=330.+95.*x*x+60.*(fb(vec2(p.x*.02,3.))-.5)+k*(250.-70.*x*x+80.*(fb(vec2(p.x*.017,8.))-.5));float yb=930.+k*(318.-250.*x*x+90.*(fb(vec2(p.x*.018,21.))-.5)+26.*(n(vec2(p.x*.06,4.))-.5));return min(min(smoothstep(0.,1.,(p.y-yt)/30.),smoothstep(0.,1.,(yb-p.y)/34.)),smoothstep(0.,.10,1.-abs(x)+e));}
float hh(vec2 p){vec2 w=p+22.*vec2(fb(p*.02)-.5,fb(p*.02+5.)-.5);float a=fb(w*.026),b=1.-abs(2.*fb(w*.045+3.)-1.);return 1.05*a+.42*b+.22*n(w*.11)+.07*n(w*.24);}
vec4 vc(vec2 p){vec2 i=floor(p),f=fract(p);float a=9.,b=9.;vec2 v=vec2(0.),id=vec2(0.);for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 g=vec2(float(x),float(y)),q=g+.12+.76*vec2(h(i+g),h(i+g+17.))-f;float d=length(q);if(d<a){b=a;a=d;v=q;id=i+g;}else if(d<b)b=d;}return vec4(b-a,v,h(id+31.));}
vec3 bloco(vec2 kp,float tam,float ab){vec2 w=kp+tam*.75*vec2(fb(kp*(2.6/tam))-.5,fb(kp*(2.6/tam)+7.)-.5)+tam*.22*vec2(n(kp*(7./tam))-.5,n(kp*(7./tam)+3.)-.5);vec4 c=vc(w/tam);float gi=(c.w-.5)*.8*ab;vec2 v=c.yz*tam;vec2 o=vec2(v.x*cos(gi)-v.y*sin(gi),v.x*sin(gi)+v.y*cos(gi))-v;vec2 u=kp-o+ab*(vec2(h(vec2(c.w,2.)),h(vec2(c.w,5.)))-.5)*tam*.7;u.y=min(u.y,1000.);vec3 k=ph(u);
 float luz=dot(normalize(c.yz+1e-4),normalize(vec2(.45,.85)))*smoothstep(.05,.5,length(c.yz));k*=mix(1.,(.84+.30*c.w)*(1.+.26*luz),ab);float gp=(.03+.22*smoothstep(.40,.72,fb(kp*(1.6/tam)+c.w)))*ab;return k*mix(1.,.55,ab*smoothstep(gp,gp*.2,c.x));}
float seg(vec2 p,vec2 a,vec2 b){vec2 q=p-a,d=b-a;return length(q-d*clamp(dot(q,d)/dot(d,d),0.,1.));}
void main(){vec2 sc=vec2(gl_FragCoord.x,1920.-gl_FragCoord.y);vec2 p=vec2((sc.x-540.)/cam.z+cam.x,(sc.y-960.)/cam.z+cam.y);
 vec3 c0=ph(p),c=c0;float gv=texture(A,clamp(p/vec2(1080.,1350.),0.,1.)).r;
 float lado=step(p.x,wipe*1500.-260.+40.*n(vec2(p.y*.01,1.)));// 1 = cenário com obra
 float estr=smoothstep(-6.,6.,0.);
 // ---------- cenário sem controle
 float solo=1.-smoothstep(960.,1010.,p.y+20.*sin(p.x*.02));
 float mo=wet*smoothstep(.0,.75,gv*1.15+.55*(fb(p*.014+7.)-.5)+wet*.75-.42)*solo;vec3 a=c*mix(vec3(1.),vec3(.60,.50,.45),mo);
 float ag=flow*smoothstep(.87,.97,gv+.10*(fb(vec2(p.x*.05,p.y*.02-T*.8))-.5)+.05*(n(p*vec2(.12,.04)-vec2(0.,T*9.))-.5));float al=fb(vec2(p.x*.16,p.y*.035-T*7.));vec3 ca=mix(vec3(.34,.40,.40),vec3(.86,.93,.94),smoothstep(.45,.72,al));a=mix(a,mix(a*vec3(.62,.68,.70),ca,.55),ag*.85);
 // salpico de chuva no chão
 vec2 ri=floor(p/26.);float rt=fract(h(ri)+T*1.7);vec2 rc=(ri+.5+.35*(vec2(h(ri+3.),h(ri+9.))-.5))*26.;float rr=length(p-rc);a+=.20*flow*step(.55,h(ri+floor(h(ri)+T*1.7)))*smoothstep(1.6,0.,abs(rr-rt*7.))*(1.-rt);
 // trinca antes da ruptura
 float m0=M(p);float tr=crk*(1.-sl*.6)*smoothstep(.0,.35,m0)*smoothstep(1.,.65,m0)*step(p.y,720.)*step(fb(vec2(p.x*.02,9.))*.6+abs(p.x-575.)/420.,crk*1.25);a=mix(a,vec3(.13,.07,.05),tr*.92);
 if(sl>0.){float x=(p.x-575.)/300.;vec2 kp=p-vec2(.08,1.)*sl*318.;float tb=smoothstep(.0,.42,sl);float m1=smoothstep(.25,.6,Mw(p,sl));
  float dentro=smoothstep(.15,.55,m0);vec3 ci=phl(p+vec2(37.,-140.),1.2);float lum=dot(ci,vec3(.33));ci=mix(ci,vec3(.56,.37,.29)*lum*1.6,.5)*(.80+.34*fb(vec2(p.x*.05,p.y*.008)));ci*=mix(.42,1.,smoothstep(0.,.09*sl+.001,(p.y-(330.+95.*x*x*1.6))/420.));ci*=mix(.62,1.,smoothstep(.55,1.,m0));
  a=mix(a,ci,dentro*smoothstep(0.,.10,sl));
  // sombra: a frente tem espessura
  float sh=smoothstep(.0,1.,Mw(p+vec2(-14.,-30.*tb-4.),sl));a*=1.-.5*sh*(1.-m1)*smoothstep(0.,.1,sl);
  float pe=smoothstep(420.,930.,kp.y+170.*(fb(kp*.012)-.5));vec3 g1=bloco(kp,58.,tb),g2=bloco(kp,25.,tb),g3=bloco(kp,12.,tb);float qa=fb(kp*.021+60.)+.45*pe;vec3 ma=mix(g1,g2,smoothstep(.52,.62,qa));ma=mix(ma,g3,smoothstep(.70,.82,qa));ma=mix(ma,ma*(.72+.56*fb(kp*.05+9.)),tb);float gk=texture(A,clamp(kp/vec2(1080.,1350.),0.,1.)).r;
  float mk=wet*smoothstep(.0,.75,gk*1.15+.55*(fb(kp*.014+7.)-.5)+wet*.75-.42);vec3 um=mix(vec3(1.),vec3(.60,.50,.45),mk);
  // cor: o próprio solo da foto, mais úmido e em blocos de tons diferentes
  ma*=mix(um,vec3(.80,.71,.65)*(.90+.22*fb(kp*.01+40.)),tb);
  float bo=smoothstep(.25,1.,Mw(p+vec2(0.,26.),sl)),bt=smoothstep(.25,1.,Mw(p-vec2(0.,16.),sl));ma*=mix(1.,mix(.62,1.,bo)*mix(1.18,1.,bt),tb);
  a=mix(a,ma,m1);a=mix(a,ca,ag*.55*(1.-tb)*m1);
  for(int i=0;i<4;i++){float g=20.+float(i)*11.;vec2 id=floor((kp+float(i)*40.)/g);vec2 cc=(id+.5+.34*(vec2(h(id),h(id+5.))-.5))*g-float(i)*40.;float r=g*(.09+.17*h(id+2.));vec2 cw=cc+vec2(.08,1.)*sl*318.;float fr=Mw(cw-vec2(0.,26.+48.*h(id+8.)),sl);float ex=step(.60,h(id+13.))*smoothstep(.05,.4,fr)*(1.-m1)*tb;vec2 dl=kp-cc;float an=atan(dl.y,dl.x);float ds=length(dl)*(1.+.30*(n(vec2(an*1.6+h(id)*20.,h(id+4.)*9.))-.5)+.14*sin(an*3.+h(id)*6.))+2.*(n(kp*.5)-.5);a*=1.-.40*ex*smoothstep(r+2.5,r-1.,length(dl-vec2(1.5,2.5)));vec3 tc=ph(cc+dl*.8)*vec3(.80,.70,.64)*(1.+.30*clamp(-(dl.y+dl.x*.5)/r,-1.,.8));a=mix(a,tc,ex*smoothstep(r+1.,r-1.,ds));}
 }
 // ---------- cenário com drenagem
 vec3 b=c0;float area=smoothstep(140.,230.,p.x+110.*(fb(p*.012)-.5))*(1.-smoothstep(960.,1030.,p.x+70.*(fb(p*.014+4.)-.5)))*smoothstep(330.,372.,p.y);float yroad=mix(1190.,985.,clamp((p.x-400.)/680.,0.,1.))-70.*sin(3.1416*clamp((p.x-400.)/680.,0.,1.))*.35;float abx=1.-smoothstep(-24.,-8.,p.y-(p.x<400.?1190.+(400.-p.x)*.62:yroad));area*=abx;
 float rf=smoothstep(0.,.12,reg*1.2-(p.y-330.)/900.);vec3 lisa=phl(p,5.5);lisa=mix(lisa,ph(vec2(p.x+60.,mod(p.y,260.)+90.)),.10)*(.94+.14*fb(p*.05));b=mix(b,lisa,area*rf);
 float gf=smoothstep(0.,.16,gr*1.25-(p.y-330.)/900.-.10*fb(p*.03));float gb=fb(p*vec2(.42,.16)),gb2=n(p*vec2(.9,.32));vec3 gc=mix(vec3(.25,.30,.17),vec3(.55,.58,.37),gb*.75+gb2*.3)*(.72+.56*fb(p*.009))*mix(vec3(1.),1.35*dot(ph(p),vec3(.33))/vec3(.60),.55);b=mix(b,gc,area*gf*(.70+.30*smoothstep(.35,.6,fb(p*.035+3.))));
 O=vec4(mix(a,b,lado),1.);
 O.rgb=mix(O.rgb,vec3(.953,.937,.902),smoothstep(1318.,1350.,p.y));float bd=abs(p.x-(wipe*1500.-260.+40.*n(vec2(p.y*.01,1.))));if(wipe>0.&&wipe<1.)O.rgb=mix(O.rgb,vec3(.95,.94,.90),smoothstep(9.,3.,bd));
}`;
const sh=(t,q)=>{const o=gl.createShader(t);gl.shaderSource(o,q);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))console.error(gl.getShaderInfoLog(o));return o},pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(pr);gl.useProgram(pr);
gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.bindAttribLocation(pr,0,'a');gl.vertexAttribPointer(gl.getAttribLocation(pr,'a'),2,gl.FLOAT,false,0,0);
const tex=(u,im)=>{gl.activeTexture(gl.TEXTURE0+u);gl.bindTexture(gl.TEXTURE_2D,gl.createTexture());gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE)};const U=(k,...v)=>gl['uniform'+v.length+'f'](gl.getUniformLocation(pr,k),...v);
// camada 2D: drenagem em concreto, água nas canaletas e chuva
const cv=document.createElement('canvas');cv.width=W;cv.height=H;cg.after(cv);const x=cv.getContext('2d');
let sd=5;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647,CH=[...Array(420)].map(()=>[rnd()*W*1.2,rnd()*H,.7+rnd()*.6]);
const comp=P=>{let L=[0];for(let i=1;i<P.length;i++)L.push(L[i-1]+Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]));return L},corta=(P,k)=>{const L=comp(P),T=L[L.length-1]*k,o=[P[0]];for(let i=1;i<P.length;i++){if(L[i]<=T)o.push(P[i]);else{const u=(T-L[i-1])/(L[i]-L[i-1]);o.push([mix(P[i-1][0],P[i][0],u),mix(P[i-1][1],P[i][1],u)]);break}}return o};
const OBR=[[suave(CR),17,8.3,.75],[suave(ME),17,8.8,.75],[DE,30,9.35,.75],[suave(PE),19,9.95,.75]];
const cam=t=>{const K=[[-1,1.62,565,800],[.6,1.5,565,800],[3.3,1.55,562,805],[5.0,1.58,562,815],[6.6,1.44,572,840],[7.9,1.40,572,840],[8.9,1.27,590,640],[13.75,1.31,590,636]];let i=0;while(i<K.length-2&&t>=K[i+1][0])i++;const u=s(K[i][0],K[i+1][0],t);return [1,2,3].map(j=>mix(K[i][j],K[i+1][j],u))};
const pins=[1,2,3].map(k=>{const d=document.createElement('div');d.className='p';d.textContent=k;$('pins').append(d);return d}),LOC=[[505,1122],[590,1150],[735,1178]],PQ=[5.8,6.12,6.48];
const LB=[['Canaleta de crista',430,440,8.4],['Berma com canaleta',400,652,8.9],['Descida d’água em degraus',655,560,9.4],['Proteção vegetal',430,880,9.95]].map(([q,a,b,t0],i,A)=>{const d=document.createElement('div');d.className='l';d.textContent=q;$('pins').append(d);return [d,a,b,t0,11.25]});
window.quadro=async t=>{const pre=t<.5,[z,cx,cy]=cam(t),tr=[[5.05,5,.6],[6.2,10,.7]].reduce((a,[q,m,d])=>a+(t>q&&t<q+d?m*(1-(t-q)/d)**2:0),0),X=cx+Math.sin(t*71)*tr*.6+Math.sin(t*.8)*2,Y=cy+Math.sin(t*93)*tr*.6,S=(a,b)=>[(a-X)*z+540,(b-Y)*z+960],wipe=s(7.95,8.45,t);
 gl.viewport(0,0,W,H);[['F',0],['A',1]].forEach(([k,u])=>gl.uniform1i(gl.getUniformLocation(pr,k),u));const sl=t<5.05?0:(u=>u<.8?Math.pow(u/.8,1.6)*.93:.93+.07*s(.8,1,u))(c01((t-5.05)/1.5));
 if(pre)window.SL=.03+.40*Math.pow(t/.5,1.2);U('T',t);U('cam',X,Y,z);U('wet',.25*s(-.4,.8,t)+.75*s(.8,4.8,t));U('flow',s(-.6,.25,t)*(1-s(7.2,7.9,t)));U('crk',.38*s(-.05,.5,t)+.62*s(3.3,5.0,t));U('sl',pre?window.SL:sl);U('wipe',wipe);U('reg',s(8.35,9.3,t));U('gr',s(9.5,11.1,t));gl.drawArrays(gl.TRIANGLES,0,3);
 x.clearRect(0,0,W,H);x.save();x.beginPath();x.rect(0,0,W,S(0,1340)[1]);x.clip();x.lineCap='butt';x.lineJoin='round';const tra=(P,w,c)=>{x.strokeStyle=c;x.lineWidth=w*z;x.beginPath();P.forEach((p,i)=>{const q=S(...p);i?x.lineTo(...q):x.moveTo(...q)});x.stroke()};
 const a2=s(10.4,10.9,t);for(const [P,w,t0,d] of OBR){const k=s(t0,t0+d,t);if(k<=0)continue;const C=corta(P,k);if(P===OBR[1][0]){const F=C.map(q=>[q[0],q[1]+17]);tra(F.map(q=>[q[0],q[1]+34]),30,'rgba(40,28,18,.28)');tra(F,56,'rgba(206,180,156,.92)');tra(F.map(q=>[q[0],q[1]+26]),5,'rgba(245,228,208,.6)')}x.save();x.translate(3*z,5*z);tra(C,w+5,'rgba(20,14,8,.38)');x.restore();tra(C,w,'#b9b3a6');tra(C,w-2.5,'#d2ccbf');tra(C,w-8,'#6f6a60');x.save();x.translate(-1.6*z,-1.2*z);tra(C,w-11,'#85806f');x.restore();
  if(P===DE){const n_=Math.floor(k*34);for(let i=0;i<n_;i++){const y=340+i*19.4;x.fillStyle='#c9c3b6';const q=S(905-11,y);x.fillRect(q[0],q[1],22*z,5*z);x.fillStyle='rgba(30,22,14,.45)';x.fillRect(q[0],q[1]+5*z,22*z,3*z)}}
  if(a2>0){tra(C,w-10,`rgba(125,170,182,${.85*a2})`);x.save();x.setLineDash([26*z,20*z]);x.lineDashOffset=-t*420*z*(P===OBR[3][0]?1:1);tra(C,(w-10)*.42,`rgba(225,240,244,${.32*a2})`);x.restore()}}
 {const k=s(9.6,9.9,t);if(k>0){const [a,b]=S(905,992),q=26*z*k;x.fillStyle='rgba(20,14,8,.4)';x.fillRect(a-q+4,b-q+7,2*q,2*q);x.fillStyle='#d2ccbf';x.fillRect(a-q,b-q,2*q,2*q);x.fillStyle=a2>.3?'#7daab6':'#5d584e';x.fillRect(a-q*.68,b-q*.68,1.36*q,1.36*q)}}x.restore();
 const rn=.75*s(-.5,.1,t)*(1-s(6.4,7.2,t))+.6*s(10.3,10.8,t)*(1-s(12.7,13.3,t));if(rn>.01){x.strokeStyle=`rgba(236,244,247,${.62*rn})`;x.lineWidth=2.2;x.beginPath();for(const [a,b,v] of CH){const y=(b+t*2500*v)%(H+120)-60,q=a-y*.10;x.moveTo(q,y);x.lineTo(q-6*v,y+62*v)}x.stroke()}
 pins.forEach((d,i)=>{const [a,b]=S(...LOC[i]),pas=t>PQ[i],ult=i==2,pu=1+.28*Math.sin(Math.PI*c01((t-.25-i*.28)/.4))+.28*Math.sin(Math.PI*c01((t-1.9-i*.25)/.4))+.3*Math.sin(Math.PI*c01((t-4.3-i*.2)/.4))+(ult?.5*Math.sin(Math.PI*c01((t-6.48)/.45)):0);d.style.left=a+'px';d.style.top=b-10+'px';d.style.transform=`translate(-50%,-100%) scale(${pu*(pas&&ult?1.35:1)})`;d.style.background=pas?(ult?'#9E703C':'#6d6a62'):'#214215';d.style.opacity=(pas&&!ult?.0+1-s(PQ[i],PQ[i]+.35,t):1)*(1-s(7.8,8.0,t))});
 LB.forEach(([d,a,b,t0,t1])=>{const q=S(a,b),k=s(t0,t0+.2,t)*(1-s(t1-.02,t1+.12,t));d.style.left=q[0]+'px';d.style.top=q[1]+'px';d.style.fontSize='40px';d.style.opacity=k;d.style.transform=`translate(-50%,-100%) scale(${.85+.15*k})`});
 $('flash').style.background='#F3EFE6';$('flash').style.opacity=.85*Math.max(0,1-Math.abs(t-.52)/.13);
 const tg=$('tag'),TG=t<3.25?['1 acostamento &nbsp; 2 meia pista &nbsp; 3 pista inteira',-1,3.2]:t<5.4?['A chuva infiltra e o solo encharca',3.35,5.3]:t<8.0?['Nesta simulação: 3, pista inteira',6.45,7.95]:['Na sua estrada, onde pararia: 1, 2 ou 3?',11.3,99];tg.innerHTML=TG[0];tg.style.top=t<3.25?'560px':'498px';tg.style.fontSize=t<3.25?'36px':'42px';tg.style.opacity=s(TG[1],TG[1]+.2,t)*(1-s(TG[2]-.15,TG[2],t));
 $('nbr').style.opacity=s(8.5,8.8,t);$('mod').textContent=t<8.2?'Simulação sobre foto real':'Solução ilustrativa sobre foto real';$('mod').style.top=t<8.2?'1440px':'1380px';$('logo').style.top=t<8.2?'1494px':'1434px';$('nbr').style.top='1428px';
 const c=TEMPO.leg.find(q=>t>=q[0]&&t<q[1]),el=$('cap');if(c){const k=c[0]==0?1:s(c[0],c[0]+.2,t)*(1-s(c[1]-.12,c[1],t));let h='',de=0;c[2].forEach(([w,d,q])=>{const on=s(q-.06,q+.08,t),v=c[0]==0?1:.8+.2*on;if(d&&!de){h+='<b>';de=1}if(!d&&de){h=h.trimEnd()+'</b> ';de=0}h+=`<i style="opacity:${v}">${w}</i> `});if(de)h=h.trimEnd()+'</b>';el.innerHTML=h;el.style.opacity=k;el.style.transform=`translateY(${(1-k)*22}px)`}else el.style.opacity=0};
(async()=>{const im=new Image();im.src='foto.jpg';await im.decode();tex(0,im);tex(1,TA);window.pronto=1})();
