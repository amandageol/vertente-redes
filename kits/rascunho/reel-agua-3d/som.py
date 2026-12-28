import sys;sys.path.insert(0,'..')
from somlib import *
import somlib
d=1.55;u=U(d)
for p in (-.6,.6):put(0,bp(nz(d),450,4200)*env(d,.02,.35)*(.8+.2*np.sin(2*np.pi*9*u)),.3,p)
gotas(.05,1.5,46,.16,420,1300);boom(0,.32,60,.8)
for i in range(3):nota(.45+i*.3,(523*1.122**(2*i),),.12,12,0,-.5+i*.5)
whoosh(1.55,.8,.28);whoosh(2.35,.6,.18,300,1500,.6,-.7,0);whoosh(3.0,.65,.18,300,1700,.6,0,.7)   # câmera passa pelos copos
whoosh(3.7,.7,.2,1500,300,.4);nota(4.3,(196,185),.16,4,.18)
whoosh(4.5,.6,.45,200,2600,.85);boom(4.98,.5,45,1.3)                    # mergulho na água
d=2.5;u=U(d);put(5.0,lp(nz(d),320)*env(d,.3,.35)*(1+.5*np.sin(2*np.pi*1.3*u)),.36);put(5.05,np.sin(2*np.pi*(58*u))*env(d,.4,.4)*(1+.6*np.sin(2*np.pi*5*u)),.22)
for _ in range(26):v=U(.13);put(5.1+2.2*R.random(),bp(nz(.13),200,700)*np.exp(-v*26)*np.sin(2*np.pi*31*v),.1,R.uniform(-.8,.8))
gotas(5.2,2.1,18,.07,160,420);whoosh(7.35,.5,.4,2600,300,.3)
for i in range(3):gotas(8.02+i*.3,.01,1,.6,620+90*i,640+90*i)          # três gotas
for i in range(6):v=U(.05);put(8.75+i*.07,hp(nz(.05),2500)*np.exp(-v*90),.12)   # relógio
estalo(8.95,.4);boom(8.97,.35,60,.6);d=4.8;u=U(2.7);put(9.05,(np.sin(2*np.pi*120*u)+.5*np.sin(2*np.pi*240*u)+.25*np.sin(2*np.pi*360*u))*env(2.7,.1,.2),.13)   # luz apaga, lâmpada
for t in (9.1,9.16,9.27):estalo(t,.16)
whoosh(9.5,.6,.24,300,3200,.8,-.3,.7);boom(9.95,.6,50,1.2);nota(9.95,(370,440,622),.14,3.5,.02,.5);carimbo(10.2,.35)
whoosh(11.55,.4,.3,2200,400,.4);d=2.1;put(11.75,bp(nz(d),500,3800)*env(d,.15,.3),.13);gotas(11.8,1.9,26,.08,420,1200)
nota(10.9,(330,494),.12,6,.08);whoosh(13.75,.4,.25,400,2400,.6)
d=.75;put(14.1,bp(nz(d),250,1500)*env(d,.1,.2),.26,.2,.9)               # copo 3 é retirado
nota(15.65,(523,659),.1,8,.1);nota(16.6,(523,784,1047),.09,3.5)
fecha()
