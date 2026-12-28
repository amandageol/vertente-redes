import numpy as np, subprocess, json
sr=48000; A,B='../voz-agua.m4a','../voz-agua2.m4a'
C=[(A,2.74,4.50,1.2,.15),(A,4.70,5.92,1.2,.22),(A,6.40,7.62,1.2,.25),(A,8.12,8.72,1.2,.22),(A,9.30,12.36,1.2,.15),(A,12.72,16.28,1.2,.12),(B,1.25,5.32,1.25,0),(B,5.32,7.20,1.25,0)]
TX=['Você *beberia* essa água?','Olha bem de perto.','Viu algum *problema?*','Nem eu.','A bactéria *E. coli* não aparece a olho nu.','E somente a *análise de potabilidade* mostra se dá para beber.','Ela é *obrigatória* para regularizar poços artesianos','em caso de *abastecimento humano.*']; TM=[112,92,92,104,84,76,78,88]
D=17.03; out=np.zeros(int((D+2.2)*sr),np.float32); t=.08; L=[]
rms=lambda y:np.sqrt((y[np.abs(y)>.02]**2).mean())
for (f,a,b,v,g),x,m in zip(C,TX,TM):
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',f'atrim={a}:{b},asetpts=PTS-STARTPTS,highpass=f=70,rubberband=tempo={v}:formant=preserved','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
    y=y[:int((b-a)/v*sr)]; n=int(.012*sr); y[:n]*=np.linspace(0,1,n); y[-n:]*=np.linspace(1,0,n)
    if f==B: y*=1.19
    k=int(t*sr); out[k:k+len(y)]+=y; L.append(dict(t=x,ini=round(t+.05,3),fim=round(t+len(y)/sr-.05,3),tam=m,r=round(float(rms(y)),3))); t+=len(y)/sr+g
L.append(dict(t='Envie para quem usa *água de poço.*',ini=round(t+.12,3),fim=round(t+.7,3),tam=88)); print('fala termina',round(t,2)); [print(l) for l in L]
out*=10**(-16/20)/rms(out); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af','alimiter=limit=0.8:level=0','voz.wav'],input=out.tobytes(),check=True); json.dump(L,open('fala.json','w'),ensure_ascii=False)
