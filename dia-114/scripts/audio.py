# Música + efectos + voz -> mix.wav. Tensa en la hora pico, triste cuando Luis se rinde, alegre desde que aparece Sumiago.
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
b=.5;sumi=W('noche',8)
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
# tramo triste: piano lento y acordes menores
def triste(a,z):
    t=a;i=0;AC=[[57,60,64],[53,57,60],[50,53,57],[52,56,59]]
    while t<z-.2:
        ch=AC[i%4];d=min(2.4,z-t);put(M,pad(ch,d+.15,.075),t)
        for j,k in enumerate((0,1,2,1)):
            if t+j*.6<z:put(M,tono(hz(ch[k]+12),1.6,2.4),t+j*.6,.1)
        t+=2.4;i+=1
ritmo(.0,A('cli')-.1,[[57,60,64],[57,60,64],[53,57,60],[52,56,59]],12)          # tensión
triste(A('cli')-.1,A('like')-.15);ritmo(A('like')-.15,A('pre')-.2,[[60,64,67],[53,57,60]],24)
triste(A('pre')-.2,sumi);ritmo(sumi,D,[[60,64,67],[55,59,62],[57,60,64],[53,57,60]],24)   # alegría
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
def murmullo(a,z,v):
    d=z-a;x=fil(fil(rng.normal(size=int(d*SR)),900),250,'high');t=tt(d)[:len(x)];put(F,x*(.6+.4*np.sin(2*np.pi*2.3*t)*np.sin(2*np.pi*3.7*t))*np.minimum(1,np.minimum(t/.2,(d-t)/.2)),a,v)
plato=lambda:tono(rng.uniform(1900,3400),.35,14,(1,.5,.4))
murmullo(0,A('luis')-.2,.5);murmullo(A('pico'),A('like')-.2,.45);murmullo(A('ahora'),A('coc')-.2,.16)
for i,k in enumerate((.15,.45,.8,1.1)):put(F,pop(),k,.3)
for k in np.arange(.1,2.3,.16):put(F,paso(),k,.25);put(F,plato(),k+.05,.035)
x=W('gancho',7)+.2;put(F,vidrio(),x,.6);put(F,golpe(),x,.7)
for k in range(16):put(F,plato(),x+rng.uniform(0,.75),.13)
for k in range(6):put(F,tono(1568,.3,9),A('chef')+k*.2,.05)
for k in np.arange(A('chef')-.1,Z('chef'),.13):put(F,tic(900),k,.12)
for i in range(5):put(F,pop(),A('mes')+.2+i*.42,.28)
for t0 in(A('luis')-.5,A('like')-.44,A('noche')-.58,A('ahora')-.5,A('costo')-.46,A('cta')-.44):put(F,whoosh(.8),t0,.5)
put(F,pop(),W('luis',2),.35);put(F,pop(),W('luis',7)-.1,.35);put(F,pop(),W('luis',11)-.1,.35);put(F,mal(),W('luis',16),.2)
for k in np.arange(A('pico')-.1,A('pico')+1.3,.12):put(F,tic(2600),k,.2)
put(F,ding(1175),W('pico',2),.18);put(F,ding(1175),W('pico',2)+.25,.16)
for k in np.arange(A('pico'),Z('pico'),.15):put(F,paso(),k,.22)
for n_ in(15,17,19):put(F,pop(),W('pico',n_)-.05,.35)
for n_ in(17,19):put(F,whoosh(.35),W('pico',n_)-.1,.45)
for n_ in(0,2,5):put(F,mal(),W('cli',n_),.17)
put(F,ding(1568),W('like',8),.22)
for k in range(8):put(F,pop(),W('like',8)+.08+k*.1,.16)
for k in np.arange(A('pre'),Z('pre'),.85):put(F,np.sin(2*np.pi*52*tt(.18))*np.exp(-18*tt(.18)),k,.5);put(F,np.sin(2*np.pi*46*tt(.18))*np.exp(-20*tt(.18)),k+.22,.35)
t0=W('noche',4)-.2;t1=W('noche',8)+.05
for k in range(4):put(F,whoosh(.25),t0+(k+.45)*(t1-t0)/4,.3)
put(F,ding(1046),t1,.18)
for k in range(5):put(F,tono(hz(84+[0,4,7,12,16][k]),.6,7),t1+.1+k*.08,.06)
for k in range(3):put(F,pop(),W('ad',3)-.1+k*.35,.3)
put(F,ding(1318),W('ad',10),.14)
for k in np.arange(A('reg')+.1,A('reg')+1.2,.08):put(F,tic(),k,.16)
put(F,tic(1200),W('reg',10),.45);put(F,ding(1568),W('reg',10)+.03,.14)
for n_ in(13,17):put(F,tic(1200),W('reg',n_)+.05,.5)
for k in range(4):put(F,pop(),W('reg',21)-.1+k*.13,.25)
put(F,ding(1318),W('reg',27),.2)
for k in range(3):put(F,pop(),W('reg',29)+k*.32,.4);put(F,tono(hz(84+k*4),.5,7),W('reg',29)+k*.32,.08)
put(F,ding(1760),W('ahora',12),.24);put(F,vib(.25),W('ahora',12),.06)
for d_ in(0,.25):put(F,tic(1200),W('ahora',21)-.1+d_,.45)
put(F,tic(1200),W('ahora',27)-.1,.5);put(F,whoosh(.45),W('ahora',30)-.05,.5);put(F,ding(1568),W('ahora',30)+.1,.18)
timbre(A('coc')+.05)
for k in range(5):put(F,pop(),A('coc')+.2+k*.22,.22)
for d_ in(0,.22):put(F,tono(2093,.9,5),A('chef2')-.1+d_,.13)
put(F,pop(),W('chef2',5),.35);put(F,ding(1175),A('mes2'),.12)
for k in range(9):put(F,moneda(),W('costo',4)-.2+k*.08,.07)
put(F,mal(),W('costo',8)-.6,.16)
put(F,pop(),W('costo',16),.35);put(F,pop(),W('costo',16)+.25,.35);put(F,ding(1568),W('costo',17)+.05,.18)
for k,m in enumerate((72,76,79,84,88,91)):put(F,tono(hz(m),.8,5),A('cta')-.05+k*.06,.1)
put(F,ding(1046),W('cta',7)-.05,.18)
V=wavfile.read('voz.wav')[1].astype(float);V=np.pad(V,(0,max(0,N-len(V))))[:N]
env=np.convolve(np.abs(V),np.ones(8820)/8820,'same');duck=1-.5*np.minimum(1,env/.035)
M=fil(M,6500);fin=np.minimum(1,(D-np.arange(N)/SR)/.9);m=M/np.percentile(np.abs(M),99.9)*.15;X=V+m*duck*fin+F*.4*fin
X=np.tanh(X*1.5)/1.5;wavfile.write('mix.wav',SR,(X/np.abs(X).max()*.92*32767).astype(np.int16))
r=lambda y:round(20*np.log10(np.sqrt((y**2).mean())+1e-9),1);print('voz',r(V),'música',r(m*duck),'efectos',r(F*.4))
