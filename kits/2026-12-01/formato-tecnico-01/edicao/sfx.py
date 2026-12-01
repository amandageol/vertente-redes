import numpy as np, wave
SR=48000; rng=np.random.default_rng(7)
def env(n,a,d): t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/d)
def lp(x,k): # média móvel simples
    return np.convolve(x,np.ones(k)/k,'same')
def whoosh(d=.45):
    n=int(d*SR); t=np.arange(n)/SR; x=rng.standard_normal(n)
    sh=np.sin(np.pi*t/d)**2
    a=lp(x,int(40-30*t[-1]/d)) ; b=lp(x,6)
    mix=(1-t/d)[:,None]*0
    return (a*0.6+b*0.25*np.sin(np.pi*t/d))*sh*0.9
def pop(f=520,d=.12):
    n=int(d*SR); t=np.arange(n)/SR; ff=f*(1.6-0.6*np.minimum(1,t/0.03))
    return np.sin(2*np.pi*np.cumsum(ff)/SR)*env(n,.002,.035)*0.9
def tick(): n=int(.03*SR); return rng.standard_normal(n)*env(n,.0005,.004)*0.5+np.sin(2*np.pi*2400*np.arange(n)/SR)*env(n,.0005,.006)*0.4
def key(): n=int(.04*SR); x=lp(rng.standard_normal(n),3); return x*env(n,.0005,.007)*0.9
def impact(d=.9):
    n=int(d*SR); t=np.arange(n)/SR; f=70*np.exp(-t*3)+45
    b=np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.003,.25)
    nz=lp(rng.standard_normal(n),4)*env(n,.001,.05)
    return np.tanh(1.8*(b*1.0+nz*0.7))*0.85
def ding(f=1320,d=1.2):
    n=int(d*SR); t=np.arange(n)/SR
    return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*2*f*t)+.2*np.sin(2*np.pi*3.01*f*t))*env(n,.002,.28)*0.35
def chime():
    return sum(np.pad(ding(f,1.8)*.8,(int(i*.09*SR),int(1.9*SR)))[:int(1.9*SR)] for i,f in enumerate([784,988,1175,1568]))
def scratch(d=.35):
    n=int(d*SR); t=np.arange(n)/SR; x=rng.standard_normal(n); return lp(x,3)*np.sin(np.pi*t/d)*(0.6+0.4*np.sin(2*np.pi*28*t))*0.45
def rise(d=1.0):
    n=int(d*SR); t=np.arange(n)/SR; x=rng.standard_normal(n); k=(t/d)**2
    return (lp(x,30)*(1-k)+lp(x,5)*k)*k*0.9
TOT=58.3; out=np.zeros(int(TOT*SR))
def add(t,s,g=1.0):
    i=int(t*SR); s=s[:len(out)-i]; out[i:i+len(s)]+=s*g
O=4.22
# gancho
add(0.0,whoosh(.5),.5); add(0.0,impact(.5),.5); add(0.15,pop(900),.6); add(0.75,pop(900),.6); add(2.85,whoosh(.35),.45)
for tw in [0.10,0.35,0.85,1.05,1.20]: add(tw,pop(700,.08),.25)
add(1.45,pop(520),.55); add(1.5,ding(1568,.9),.35)
add(O-.25,whoosh(.55),.7)
N=lambda n:O+n
add(N(0),impact(),.8); add(N(.3),whoosh(.4),.4)
for k in range(12): add(N(2.0+k*.22),tick(),.6)
add(N(5.0),whoosh(.4),.5); add(N(6.1),impact(.6),.65)
add(N(7.3),impact(),.6); add(N(7.35),ding(1175),.6); add(N(7.9),whoosh(.35),.35)
tt=8.2
while tt<10.2: add(N(tt),key(),.55); tt+=0.055+rng.random()*0.05
add(N(10.4),whoosh(.5),.4); add(N(12.7),whoosh(.4),.55); add(N(15.0),whoosh(.4),.55)
add(N(16.6),pop(600),.4)
for t0 in [18.0,19.0,20.0,20.8]: add(N(t0),pop(680),.5); add(N(t0+.12),ding(1760,.4),.25)
add(N(21.75),impact(1.1),1.0); add(N(21.8),scratch(.25),.4)
add(N(23.0),whoosh(.4),.5); add(N(25.0),scratch(.3),.5); add(N(26.6),scratch(.5),.5)
add(N(29.0),whoosh(.5),.45); add(N(31.8),pop(560),.5)
for k in range(14): add(N(34.0+k*.1),tick(),.45)
add(N(35.45),ding(1320),.55)
add(N(37.4),whoosh(.6),.6); add(N(38.2),scratch(1.2),.18); add(N(42.3),scratch(.9),.18)
add(N(45.0),whoosh(.4),.45); add(N(46.0),pop(760),.6); add(N(47.6),impact(.6),.45); add(N(47.65),ding(1568),.5)
U=O+50.53
add(U,whoosh(.6),.7); add(U+.6,rise(.5),.5); add(U+1.05,impact(.7),.45); add(U+1.1,chime(),.7)
out=out/np.max(np.abs(out))*0.9
w=wave.open("sfx.wav","w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
print("ok", len(out)/SR)
