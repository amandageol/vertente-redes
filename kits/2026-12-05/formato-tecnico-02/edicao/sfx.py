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
TOT=float(__import__("os").environ.get("TOT","67")); out=np.zeros(int(TOT*SR))
def add(t,s,g=1.0):
    i=int(t*SR)
    if i>=len(out): return
    s=s[:len(out)-i]; out[i:i+len(s)]+=s*g
O=float(__import__("os").environ.get("HOOK","5"))
add(0.0,whoosh(.5),.5); add(0.0,impact(.5),.5)
for tw in [0.10,0.40,0.85,1.05,1.25]: add(tw,pop(700,.08),.25)
add(1.55,pop(520),.55); add(1.6,ding(1568,.9),.35)
add(O-.25,whoosh(.55),.7)
N=lambda n:O+n
for t0 in [0,17.2,35.8]: add(N(t0),impact(),.75); add(N(t0+.05),scratch(.25),.35)
for t0 in [2.3,18.9,36.4]: add(N(t0),whoosh(.4),.45)
for t0 in [6.0,22.5]: add(N(t0),impact(.6),.6); add(N(t0+.05),ding(1175),.55)
add(N(6.2),whoosh(.45),.45)
for t0 in [7.0,8.4,9.6,12.6,14.3,15.0,15.8]: add(N(t0),pop(680),.45)
add(N(11.0),rise(1.0),.25)
add(N(22.8),whoosh(.45),.45); add(N(25.0),scratch(1.0),.3); add(N(25.3),pop(560),.5)
for t0 in [28.2,31.5,33.2]: add(N(t0),pop(680),.5); add(N(t0+.12),ding(1760,.4),.25)
add(N(39.2),whoosh(.4),.45); add(N(39.3),impact(.9),.9); add(N(39.4),scratch(.4),.45)
for t0 in [41.7,45.0,47.0]: add(N(t0),pop(640),.5); add(N(t0+.12),ding(1568,.4),.25)
add(N(49.0),whoosh(.4),.45)
tt=49.4
while tt<50.3: add(N(tt),key(),.55); tt+=0.15
add(N(51.0),pop(760),.6); add(N(51.05),ding(1320),.45); add(N(54.5),impact(.6),.45); add(N(54.55),ding(1568),.5)
U=O+57.5
add(U,whoosh(.6),.7); add(U+.6,rise(.5),.5); add(U+1.05,impact(.7),.45); add(U+1.1,chime(),.7)
out=out/np.max(np.abs(out))*0.9
w=wave.open("sfx.wav","w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
print("ok")
