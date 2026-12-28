import numpy as np,subprocess,json
from scipy.interpolate import PchipInterpolator
from scipy.io import wavfile
F='/root/.claude/uploads/248d058b-69c1-5b48-b7d9-e9de249e01c8/051702f0-segunda-feira__18h45min.m4a';v=1.25;sr=48000
C=[(1.07,3.80),(4.27,5.44),(5.77,7.01),(7.27,7.95),(8.28,10.11),(10.78,13.47),(13.75,14.91),(15.36,16.52),(16.71,17.41),(17.63,18.5),(18.86,20.28),(20.67,21.9),(22.23,22.99),(23.2,23.84),(24.05,25.64),(25.87,27.0),(27.38,28.78),(29.2,30.85)]
G=[.05,.07,.24,.07,.10,.28,.10,.26,.03,.12,.07,.22,.07,.13,.06,.24,.08,.18]
t=0;P=[];ys=[]
for (a,b),g in zip(C,G):
    t+=g;a-=.07;b+=.1
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',F,'-af',f'atrim={a}:{b},asetpts=PTS-STARTPTS,highpass=f=75,rubberband=tempo={v}:formant=preserved','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True,stdin=subprocess.DEVNULL).stdout,np.float32).copy()[:int((b-a)/v*sr)]
    n=int(.018*sr);y[:n]*=np.linspace(0,1,n);y[-n:]*=np.linspace(1,0,n);m=np.where(np.abs(y)>.03)[0];P.append((t+m[0]/sr,t+m[-1]/sr));ys.append((t,y));t+=len(y)/sr
FIM=round((P[-1][1]+.42)*30)/30;TOT=FIM+1.15;o=np.zeros(int(TOT*sr),np.float32)
for q,y in ys:k=int(q*sr);o[k:k+len(y)]+=y
o*=10**(-17/20)/np.sqrt((o[np.abs(o)>.02]**2).mean());wavfile.write('voz.wav',sr,(np.tanh(o)*32767).astype(np.int16))
s=lambda i:P[i-1][0];e=lambda i:P[i-1][1]
K=[(0,0),(2.55,s(3)-.12),(3.75,s(3)+.75),(4.92,e(4)-.05),(6.0,e(5)-.25),(6.45,e(5)+.06),(7.45,s(6)+.85),(7.9,s(6)+1.3),(8.5,s(7)-.05),(9.02,s(7)+.4),(9.68,e(7)-.02),(10.05,e(7)+.14),(11.0,e(9)-.05),(11.2,s(10)+.18),(12.0,e(11)-.3),(12.4,e(11)+.06),(13.35,e(12)),(14.0,e(13)),(14.35,s(15)+.1),(15.31,e(15)-.25),(15.45,e(15)-.05),(15.8,e(15)+.18),(16.9,s(17)+.25),(17.55,e(17)),(18.3,s(18)+.55),(19.7,FIM)]
x=np.array(K);assert (np.diff(x[:,1])>0).all(),x;T2t=PchipInterpolator(x[:,1],x[:,0]);inv=PchipInterpolator(x[:,0],x[:,1])
TX=[((1,2),'Só *uma* dessas quatro casas está no melhor lugar. | *Qual* *você* *escolheria?*'),((3,4),'A do rio? | Está na *APP.*'),((5,),'E olha o que acontece na *cheia.*'),((6,),'A da encosta? Espera a *chuva* *forte…*'),((7,),'O solo *pode* *descer.*'),((8,9),'Então é a de cima, | com *vista…*'),((10,11),'Mas *quase.* | Está perto demais da borda.'),((12,13),'Sobrou a quarta. | *Está* *liberada?*'),((14,15),'*Ainda* *não.* | Falta investigar o solo.'),((16,17),'E por onde começar? | Pelos *mapas* *do* *terreno.*'),((18,),'Mande para quem vai *comprar* *um* *terreno.*')]
L=[]
for i,(ph,tx) in enumerate(TX):
    W=[]
    for f,part in zip(ph,tx.split('|')):
        w=part.split();c=np.cumsum([0]+[len(q.replace('*',''))+1.2 for q in w]);c=c/c[-1]
        W+=[(q.replace('*',''),q[0]=='*',round(s(f)+(e(f)-s(f))*c[j],3)) for j,q in enumerate(w)]
    a=0 if i==0 else s(ph[0])-.1;b=s(TX[i+1][0][0])-.12 if i<len(TX)-1 else TOT;L.append([round(a,3),round(b,3),W])
fr=np.arange(int(round(FIM*30))+1)/30
json.dump({'FIM':FIM,'TOT':TOT,'mapa':[round(float(q),4) for q in T2t(np.minimum(fr,FIM))],'leg':L,'K':K},open('tempo.json','w'),ensure_ascii=False)
open('tempo.js','w').write('window.TEMPO='+json.dumps({'mapa':[round(float(q),4) for q in T2t(np.minimum(fr,FIM))],'leg':L},ensure_ascii=False)+';')
print('FIM',FIM,'TOT',round(TOT,2));print([(round(a,2),round(b,2)) for a,b in P])
