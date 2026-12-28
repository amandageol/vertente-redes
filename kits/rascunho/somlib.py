import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
import json
sr=48000;D=json.load(open('tempo.json'))['TOT'];iv=lambda t:t;n=int(D*sr);R=np.random.default_rng(11);M=np.zeros((n,2))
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
def nota(at,fs,g,r=6,dt=.06,p=0):
    for i,f in enumerate(fs):v=U(.9);put(at+i*dt,np.sin(2*np.pi*f*v)*np.exp(-v*r)*np.minimum(1,v*300),g,p)
def gotas(at,d,k,g,a=320,b=900):
    for _ in range(k):v=U(.09);f=R.uniform(a,b);put(at+d*R.random(),np.sin(2*np.pi*(f*v+f*3*v*v))*np.exp(-v*38),g*R.uniform(.4,1),R.uniform(-.6,.6))
def chuva(at,d,g,a=.5,r=.6):
    for p in (-.9,.9):put(at,(hp(nz(d),1300)*.6+bp(nz(d),400,1300)*.5)*env(d,a,r),g,p)
def terra(at,d,g,a=.5,r=.5):
    v=U(d);put(at,lp(nz(d),130)*env(d,a,r)*(1+.4*np.sin(2*np.pi*7*v)),g);put(at,bp(nz(d),120,650)*env(d,a,r),g*.5,-.3,.2)
def fecha():
    global M
    M=np.tanh(M*1.05)*.92;k=int(.3*sr);M[-k:]*=np.linspace(1,0,k)[:,None];wavfile.write('sfx3.wav',sr,(M*32767).astype(np.int16))
