import numpy as np,subprocess,json
from scipy.io import wavfile
F='../voz-rodovia.m4a';sr=48000;v=1.2
C=[(3.1,5.3),(5.62,6.8),(9.17,11.52),(7.33,8.68),(11.67,13.02),(13.26,15.9)];ST=[.03,1.98,3.35,5.75,7.7,9.0]
P=[];FIM=13.4;TOT=14.55;o=np.zeros(int(TOT*sr),np.float32)
for (a,b),t in zip(C,ST):
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',F,'-af',f'atrim={a}:{b},asetpts=PTS-STARTPTS,highpass=f=75,rubberband=tempo={v}:formant=preserved','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True,stdin=subprocess.DEVNULL).stdout,np.float32).copy()[:int((b-a)/v*sr)]
    n=int(.018*sr);y[:n]*=np.linspace(0,1,n);y[-n:]*=np.linspace(1,0,n);m=np.where(np.abs(y)>.03)[0];P.append((round(t+m[0]/sr,2),round(t+m[-1]/sr,2)));k=int(t*sr);o[k:k+len(y)]+=y
o*=10**(-17/20)/np.sqrt((o[np.abs(o)>.02]**2).mean());wavfile.write('voz.wav',sr,(np.tanh(o)*32767).astype(np.int16))
TX=[((0,1),'Se esta encosta romper de novo, | *onde* *a* *terra* *para?*'),((2,),'A água já abriu *sulco* na encosta.'),((3,),'Pode parar *na* *rodovia.*'),((4,),'O que *protege* a via?'),((5,),'*Conduzir* *a* *água* e proteger o solo.')];L=[]
for i,(ph,tx) in enumerate(TX):
    W=[]
    for f,p in zip(ph,tx.split('|')):
        w=p.split();c=np.cumsum([0]+[len(q.replace('*',''))+1.2 for q in w]);c=c/c[-1];W+=[(q.replace('*',''),q[0]=='*',round(P[f][0]+(P[f][1]-P[f][0])*c[j],3)) for j,q in enumerate(w)]
    a=0 if i==0 else P[ph[0]][0]-.1;b=P[TX[i+1][0][0]][0]-.12 if i<len(TX)-1 else P[-1][1]+.25;L.append([a,b,W])
a=P[-1][1]+.3;L.append([a,TOT,[(w,d,a+.1+.13*j) for j,(w,d) in enumerate([('Envie',0),('para',0),('quem',0),('cuida',0),('de',0),('estrada',1),('ou',1),('loteamento.',1)])]])
json.dump({'FIM':FIM,'TOT':TOT,'P':P},open('tempo.json','w'));open('tempo.js','w').write('window.TEMPO='+json.dumps({'leg':L},ensure_ascii=False)+';');print(P)
