import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
import json
from scipy.interpolate import PchipInterpolator
TP=json.load(open('tempo.json'));KK=np.array(TP['K']);INV=PchipInterpolator(KK[:,0],KK[:,1]);iv=lambda t:float(INV(min(t,19.7)))+max(0,t-19.7)
sr=48000;D=TP['TOT'];n=int(D*sr);R=np.random.default_rng(11);M=np.zeros((n,2))
nz=lambda d:R.standard_normal(int(d*sr))
def bp(x,a,b,o=2):return sosfilt(butter(o,[a,b],'band',fs=sr,output='sos'),x)
def lp(x,a,o=3):return sosfilt(butter(o,a,fs=sr,output='sos'),x)
def hp(x,a,o=2):return sosfilt(butter(o,a,'high',fs=sr,output='sos'),x)
U=lambda d:np.arange(int(d*sr))/sr
def put(at,x,g,p=0,p2=None):
    x=x/(np.abs(x).max()+1e-9)*g;k=int(iv(at)*sr);x=x[:max(0,n-k)];q=np.linspace(p,p if p2 is None else p2,len(x))
    M[k:k+len(x),0]+=x*np.sqrt((1-q)/2)*1.2;M[k:k+len(x),1]+=x*np.sqrt((1+q)/2)*1.2
def env(d,a,r):u=U(d);return np.minimum(1,u/a)*np.minimum(1,(d-u)/r)
def varre(x,f0,f1,pico=.5):  # ruído com filtro que varre, acompanha o movimento
    o=np.zeros_like(x);B=1024;w=np.hanning(2*B);x=np.pad(x,(B,2*B));out=np.zeros_like(x);fr=np.fft.rfftfreq(2*B,1/sr)
    for i in range(0,len(x)-2*B,B):
        u=min(1,i/len(o));v=np.sin(np.pi*min(1,u/pico if u<pico else 1)/2) if u<pico else np.cos(np.pi*(u-pico)/(1-pico)/2)
        c=f0*(f1/f0)**v;out[i:i+2*B]+=np.fft.irfft(np.fft.rfft(x[i:i+2*B]*w)*np.exp(-(np.log2((fr+1)/c))**2*1.1))*v**1.5
    return out[B:B+len(o)]
def whoosh(at,d,g,f0=250,f1=1800,pico=.6,p=-.6,p2=.6):
    d=min(2.6,max(d*.8,iv(at+d)-iv(at)));put(at,varre(nz(d),f0,f1,pico),g,p,p2)
def boom(at,g,f=62,d=.9):u=U(d);put(at,np.sin(2*np.pi*(f*u+f*.5*(1-np.exp(-u*14))/14*2))*np.exp(-u*5.5)+.35*lp(nz(d),220)*np.exp(-u*22)*6,g)
def carimbo(at,g=.42):u=U(.28);put(at,np.sin(2*np.pi*(95*u+60*(1-np.exp(-u*40))/40))*np.exp(-u*17)+.5*bp(nz(.28),700,3200)*np.exp(-u*70),g)
def mapa(at,g=.16):  # mapa cobrindo o terreno: papel + brilho
    whoosh(at,.75,g*1.3,900,5200,.55);[put(at+.12+i*.07,np.sin(2*np.pi*f*U(.5))*np.exp(-U(.5)*9)*np.minimum(1,U(.5)*300),g*.4,-.3+i*.2) for i,f in enumerate((784,988,1175,1568))]
def pedras(at,d,k,g,dens=None):
    for _ in range(k):
        t=at+d*R.random()**(dens or 1);f=R.uniform(180,900);u=U(.12);put(t,(np.sin(2*np.pi*f*u)*.6+bp(nz(.12),f,f*3))*np.exp(-u*R.uniform(35,80)),g*R.uniform(.25,1),R.uniform(-.7,.7))
def estalo(at,g):u=U(.22);put(at,hp(nz(.22),1100)*np.exp(-u*60)+.8*bp(nz(.22),250,900)*np.exp(-u*32),g,R.uniform(-.3,.3))
# 0 abertura: pancada e água subindo
boom(0,.6,50,1.3)
v=U(.95);put(0,lp(nz(.95),150)*env(.95,.03,.3)*(1+.4*np.sin(2*np.pi*7*v)),.6);put(0,bp(nz(.95),120,650)*env(.95,.03,.3),.28)
for k in range(30):
    v=U(.12);f=R.uniform(180,900);M_=int(R.random()*.8*sr);x=(np.sin(2*np.pi*f*v)*.6)*np.exp(-v*50)*.13;M[M_:M_+len(x),0]+=x;M[M_:M_+len(x),1]+=x
whoosh(1.0,.9,.26,2400,240,.35)
for i in range(4):v=U(.16);put(.5+i*.42,(np.sin(2*np.pi*(520+70*i)*v)+.4*bp(nz(.16),1500,4000))*np.exp(-v*32),.24,-.4+i*.27)
for t in (3.15,6.85,10.35,13.0):
    v=U(.35)
    for j,f in enumerate((440,660)):put(t+.09*j,np.sin(2*np.pi*f*v)*np.exp(-v*13)*np.minimum(1,v*300),.13)
# rio
whoosh(2.55,1.25,.34);mapa(3.15);boom(3.75,.22,70,.5)
dA=iv(6.5)-iv(4.25);u=U(dA);ag=bp(nz(dA),180,1100)*(.55+.45*np.sin(2*np.pi*1.7*u)**2)*env(dA,.6,.6);put(4.25,ag,.27,-.4,.3)
for _ in range(34):
    t=4.4+1.8*R.random();v=U(.09);f=R.uniform(320,900);put(t,np.sin(2*np.pi*(f*v+f*3*v*v))*np.exp(-v*38),.09,R.uniform(-.6,.6))
carimbo(4.92);put(5.0,bp(nz(.7),500,3500)*np.exp(-U(.7)*7),.22)
# encosta: trovão, chuva só aqui, solo descendo
whoosh(6.4,1.1,.34,250,1800,.6,.6,-.6);mapa(7.0)
v=U(2.6);put(7.75,lp(nz(2.6),190)*(np.exp(-v*1.7)+.7*np.exp(-((v-.55)/.18)**2))*np.minimum(1,v*18),.5,.3,-.2)
cd=iv(10.1)-iv(7.7);c=(hp(nz(cd),1300)*.6+bp(nz(cd),400,1300)*.5)*env(cd,.55,.75);c2=(hp(nz(cd),1500)*.6+bp(nz(cd),400,1300)*.5)*env(cd,.55,.75);put(7.7,c,.17,-.9);put(7.7,c2,.17,.9)
d=iv(10.1)-iv(8.45);v=U(d);put(8.45,lp(nz(d),130)*env(d,.5,.5)*(1+.4*np.sin(2*np.pi*7*v)),.62);put(8.5,bp(nz(d),120,650)*env(d,.4,.4),.3,-.3,.2)
for t in (8.55,8.8,9.12):estalo(t,.26)
pedras(8.6,1.4,46,.17,.7);carimbo(9.02,.45);boom(9.68,.6,48,1.1);pedras(9.72,.7,16,.12,1.6)
# borda: trinca, terra cai
whoosh(10.05,1.05,.34);mapa(10.72,.13)
for i,t in enumerate((11.05,11.17,11.24,11.42)):estalo(t,.4-.05*i)
carimbo(11.23,.4);dB=iv(12.2)-iv(11.15);v=U(dB);put(11.15,lp(nz(dB),240)*env(dB,.25,.6),.42);pedras(11.2,1.1,60,.22,.8);boom(12.0,.42,52,.8)
# corte e aterro: ambiente limpa, terra sendo nivelada, casa assenta
whoosh(12.3,.8,.2,300,2600,.6,.5,-.5);mapa(13.4,.09)
v=U(1.35);put(13.5,bp(nz(1.35),160,900)*env(1.35,.2,.3)*(.6+.4*np.sign(np.sin(2*np.pi*3*v))*.5),.26,.5,-.5);pedras(13.55,1.1,22,.08)
whoosh(13.95,1.0,.24,300,3200,.92);boom(15.45,.3,60,.7)
for i,f in enumerate((440,466,554)):v=U(.9);put(15.47+i*.075,np.sin(2*np.pi*f*v)*np.exp(-v*6)*np.minimum(1,v*300),.13)
for t in (14.35,14.67,14.99,15.31):
    v=U(.45);put(t,np.sin(2*np.pi*1180*v)*np.exp(-v*16)*.5+np.sin(2*np.pi*2730*v)*np.exp(-v*24)*.3+np.sin(2*np.pi*120*v)*np.exp(-v*22),.34,.35)
# mapas se separam: quatro folhas subindo de tom
whoosh(15.75,1.2,.26,200,1500,.7)
for i in range(4):
    t=16.0+i*.13;whoosh(t,.55,.24,500*1.25**i,2400*1.25**i,.5,-.7+i*.4,-.2+i*.3);v=U(.8);f=[392,494,587,784][i]
    put(16.38+i*.12,(np.sin(2*np.pi*f*v)+.4*np.sin(4*np.pi*f*v))*np.exp(-v*6)*np.minimum(1,v*300),.13,-.4+i*.27)
whoosh(17.6,1.15,.32,2200,260,.4,.6,-.3)
for i in range(4):v=U(.1);put(18.25+i*.08,lp(nz(.1),700)*np.exp(-v*45),.2)
boom(18.72,.36,64,.7)
whoosh(18.0,.45,.17,900,4200,.75,-.5,.9)
for i,f in enumerate((523,784,1047)):v=U(1.3);put(19.45+i*.06,np.sin(2*np.pi*f*v)*np.exp(-v*3.2)*np.minimum(1,v*200),.09)
M=np.tanh(M*1.05)*.92;M[-int(.3*sr):]*=np.linspace(1,0,int(.3*sr))[:,None]
wavfile.write('sfx3.wav',sr,(M*32767).astype(np.int16))
e=lambda a,b:20*np.log10(np.sqrt((M[int(a*sr):int(b*sr)]**2).mean())+1e-9)
for i in range(int(D)):print(i,round(e(i,i+1),1),end=' | ')
