# Música + efectos + voz -> mix.wav. Alegre al inicio, triste tras la caída, esperanza desde Sumiago.
import json,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
SR=44100;T=json.load(open('tl.json'));D=T['dur'];N=int(D*SR);L={l['c']:l for l in T['L']};W=lambda c,i:L[c]['w'][i][1];A=lambda c:L[c]['a'];Z=lambda c:L[c]['b']
rng=np.random.default_rng(9);M=np.zeros(N);F=np.zeros(N)
def put(B,x,t,v=1):
    i=int(t*SR)
    if i<0 or i>=N:return
    x=x[:N-i];B[i:i+len(x)]+=x*v
tt=lambda d:np.arange(int(d*SR))/SR
fil=lambda x,f,k='low':sosfilt(butter(2,f,k,fs=SR,output='sos'),x)
hz=lambda m:440*2**((m-69)/12)
def tono(f,d,dec=6,ar=(1,.35,.12)):t=tt(d);return sum(a*np.sin(2*np.pi*f*(i+1)*t) for i,a in enumerate(ar))*np.exp(-dec*t)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.02)
def pad(ch,d,v):
    x=tt(d);e=np.minimum(1,x/.3)*np.minimum(1,(d-x)/.4);return sum(fil(np.sin(2*np.pi*hz(m)*x)+.4*np.sin(2*np.pi*hz(m)*1.004*x)+.2*np.sin(4*np.pi*hz(m)*x),1600) for m in ch)*e*v
def bombo():x=tt(.4);return np.sin(2*np.pi*(50*x+18*(1-np.exp(-30*x))))*np.exp(-11*x)
hat=lambda:fil(rng.normal(size=int(.05*SR)),7000,'high')*np.exp(-90*tt(.05))
clap=lambda:fil(rng.normal(size=int(.12*SR)),1800,'high')*np.exp(-40*tt(.12))
b=.6;corte=W('cae',6);sumi=W('noche',10)
def ritmo(a,z,AC,oct):
    t=a;i=0
    while t<z-.1:
        ch=AC[(i//4)%len(AC)]
        if i%4==0:put(M,pad(ch,min(b*4.2,z-t),.07),t);
        if i%2==0:put(M,bombo(),t,.34);put(M,tono(hz(ch[0]-24),.5,4),t,.24)
        else:put(M,clap(),t,.06)
        for h in(0,.5):put(M,hat(),t+h*b,.05)
        for h,k in((0,0),(.5,2),(.75,1)):put(M,tono(hz(ch[k]+oct),.5,9),t+h*b,.055)
        t+=b;i+=1
ritmo(A('ped1')-.25,corte,[[57,60,64],[53,57,60],[60,64,67],[55,59,62]],12)
# tramo triste: piano lento y acordes menores
def triste(a,z):
    t=a;i=0;AC=[[57,60,64],[53,57,60],[50,53,57],[52,56,59]]
    while t<z-.2:
        ch=AC[i%4];d=min(2.4,z-t);put(M,pad(ch,d+.15,.075),t)
        for j,k in enumerate((0,1,2,1)):
            if t+j*.6<z:put(M,tono(hz(ch[k]+12),1.6,2.4),t+j*.6,.1)
        t+=2.4;i+=1
triste(A('jua2')-.2,A('peor')-.1);triste(A('otra')-.1,sumi)
ritmo(sumi,D,[[60,64,67],[55,59,62],[57,60,64],[53,57,60]],24)
def whoosh(d=.6):t=tt(d);x=rng.normal(size=len(t));k=np.linspace(0,1,len(t));return (fil(x,900)*(1-k)+fil(x,3500,'high')*k*.5)*np.sin(np.pi*k)**2
pop=lambda:np.sin(2*np.pi*(500*tt(.12)+2600*tt(.12)**2))*np.exp(-28*tt(.12))
tic=lambda f=2400:fil(rng.normal(size=int(.03*SR)),f,'high')*np.exp(-160*tt(.03))
def ding(f=1318):return tono(f,1.1,4.5,(1,.4,.25))+np.pad(tono(f*1.5,1.1,5),(int(.09*SR),0))[:int(1.1*SR)]
vib=lambda d=.4:np.sign(np.sin(2*np.pi*150*tt(d)))*.5*np.sin(np.pi*tt(d)/d)**.3*(.7+.3*np.sin(2*np.pi*27*tt(d)))
mal=lambda:np.concatenate([fil(np.sign(np.sin(2*np.pi*f*tt(.17))),1200)*np.linspace(1,.5,int(.17*SR)) for f in(230,174)])
paso=lambda:fil(rng.normal(size=int(.07*SR)),700)*np.exp(-50*tt(.07))
def golpe(d=1.3):t=tt(d);return np.sin(2*np.pi*(38*t+30*(1-np.exp(-9*t))))*np.exp(-3.5*t)+fil(rng.normal(size=len(t)),500)*np.exp(-6*t)*.5
def vidrio():
    x=fil(rng.normal(size=int(.5*SR)),3000,'high')*np.exp(-14*tt(.5))*.6
    for f in(2100,2900,3700,4600,5300):x+=np.pad(tono(f,.4,12),(int(rng.uniform(0,.09)*SR),0))[:0+len(x)] if 0 else 0
    return x
def timbre(t):
    for k in(0,.17):put(F,tono(988,.15,7)+tono(1319,.15,7),t+k,.09)
    put(F,vib(),t,.05)
moneda=lambda:tono(hz(95),.35,10)+np.pad(tono(hz(100),.35,8),(int(.06*SR),0))[:int(.35*SR)]
# efectos
x=W('gancho',2)+.05;put(F,vidrio(),x,.5);put(F,golpe(),x,.7);timbre(Z('gancho')-.1)
put(F,pop(),W('ped1',8),.35);put(F,moneda(),W('ped1',8),.12)
for k in range(5):put(F,moneda(),W('ped1',12)-.05+k*.08,.1)
put(F,ding(1568),W('jua1',2),.1)
for t0 in(A('inv')-.44,A('ponzi')-.52,A('noche')-.6,A('reg')-.44,A('cta')-.42):put(F,whoosh(.8),t0,.55)
put(F,tic(1200),W('inv',1)+.18,.5);put(F,moneda(),W('inv',1)+.22,.12);put(F,golpe(.6),W('inv',5),.45)
put(F,mal(),W('cae',5),.2);x=tt(1.5);put(F,np.sin(2*np.pi*(320*x-85*x*x))*np.exp(-1.4*x),W('cae',5)+.15,.12)
for k in range(10):put(F,tic(1500),W('cae',5)+.15+k*.075,.12)
for k in np.arange(A('jua2')-.05,A('ponzi')-.4,.85):put(F,np.sin(2*np.pi*52*tt(.18))*np.exp(-18*tt(.18)),k,.5);put(F,np.sin(2*np.pi*46*tt(.18))*np.exp(-20*tt(.18)),k+.22,.35)
for k in range(5):put(F,pop(),A('ponzi')-.05+k*.13,.2)
x=W('ponzi',4)+.12;put(F,golpe(1.6),x,.9)
for k in range(16):put(F,paso(),x+.1+rng.uniform(0,.8),.5)
for k in range(9):put(F,moneda(),x+.25+rng.uniform(0,.7),.05)
put(F,golpe(.8),A('jua3')-.1,.55)
a,z=A('roto')-.2,A('peor')-.12;r=fil(rng.normal(size=int((z-a)*SR)),2500)-fil(rng.normal(size=int((z-a)*SR)),300);put(F,r*np.minimum(1,np.minimum(tt(z-a)[:len(r)]/.3,(z-a-tt(z-a)[:len(r)])/.3)),a,.05)
for k in np.arange(a,z,np.pi/5.6):put(F,paso(),k,.3)
timbre(A('peor')-.02);timbre(A('peor')+.42)
put(F,mal(),A('otra')+.35,.2);put(F,golpe(.7),A('otra')+.4,.5)
t0=W('noche',4)-.3;t1=W('noche',8)
for k in range(4):put(F,whoosh(.25),t0+(k+.45)*(t1-t0)/4,.3)
put(F,ding(1046),t1,.18)
for k in range(5):put(F,tono(hz(84+[0,4,7,12,16][k]),.6,7),t1+.1+k*.08,.06)
for k in np.arange(A('reg')+.05,A('reg')+.6,.08):put(F,tic(),k,.16)
put(F,tic(1200),W('reg',2),.45);put(F,ding(1568),W('reg',2)+.03,.14)
for k in range(6):put(F,pop(),W('reg',3)-.1+k*.09,.22)
put(F,tic(1200),W('reg',13)+.1,.45);put(F,pop(),W('reg',10),.3)
for k,m in enumerate((72,76,79,84,88,91)):put(F,tono(hz(m),.8,5),A('jua4')-.05+k*.06,.1)
for k in range(4):put(F,moneda(),A('jua4')+.35+k*.09,.1)
put(F,pop(),W('real',1),.3);put(F,pop(),W('real',5),.3);put(F,ding(1568),W('real',8)+.05,.16);timbre(W('real',12)-.1)
put(F,ding(1175),W('jua5',7),.12);put(F,pop(),W('fam',2),.35);put(F,pop(),W('fam',9),.3);put(F,pop(),W('fam',12),.3)
put(F,ding(1046),W('cta',4)-.05,.16);put(F,pop(),W('cta',12),.35)
V=wavfile.read('voz.wav')[1].astype(float);V=np.pad(V,(0,max(0,N-len(V))))[:N]
env=np.convolve(np.abs(V),np.ones(8820)/8820,'same');duck=1-.5*np.minimum(1,env/.035)
M=fil(M,6500);fin=np.minimum(1,(D-np.arange(N)/SR)/.9);m=M/np.percentile(np.abs(M),99.9)*.15;X=V+m*duck*fin+F*.4*fin
X=np.tanh(X*1.5)/1.5;wavfile.write('mix.wav',SR,(X/np.abs(X).max()*.92*32767).astype(np.int16))
r=lambda y:round(20*np.log10(np.sqrt((y**2).mean())+1e-9),1);print('voz',r(V),'música',r(m*duck),'efectos',r(F*.4))
