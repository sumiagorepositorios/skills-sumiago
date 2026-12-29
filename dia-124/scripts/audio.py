# Música + efectos + voz -> mix.wav. La cola del final se suma al principio para que el bucle no se note.
import re,json,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
SR=44100;T=json.load(open('tl.json'));D=T['dur'];N=int(D*SR);L={l['c']:l for l in T['L']};W=lambda c,i:L[c]['w'][i][1];A=lambda c:L[c]['a'];Z=lambda c:L[c]['b']
rng=np.random.default_rng(9);M=np.zeros(N);F=np.zeros(N)
def put(B,x,t,v=1):
    i=int(t*SR)
    i%=N;x=x*v;k=N-i;B[i:i+len(x[:k])]+=x[:k]
    if len(x)>k:B[:len(x)-k]+=x[k:]
tt=lambda d:np.arange(int(d*SR))/SR
fil=lambda x,f,k='low':sosfilt(butter(2,f,k,fs=SR,output='sos'),x)
hz=lambda m:440*2**((m-69)/12)
def tono(f,d,dec=6,ar=(1,.35,.12)):t=tt(d);return sum(a*np.sin(2*np.pi*f*(i+1)*t) for i,a in enumerate(ar))*np.exp(-dec*t)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.02)
def pad(ch,d,v):
    x=tt(d);e=np.minimum(1,x/.3)*np.minimum(1,(d-x)/.4);return sum(fil(np.sin(2*np.pi*hz(m)*x)+.4*np.sin(2*np.pi*hz(m)*1.004*x)+.2*np.sin(4*np.pi*hz(m)*x),1600) for m in ch)*e*v
def bombo():x=tt(.4);return np.sin(2*np.pi*(50*x+18*(1-np.exp(-30*x))))*np.exp(-11*x)
hat=lambda:fil(rng.normal(size=int(.05*SR)),7000,'high')*np.exp(-90*tt(.05))
clap=lambda:fil(rng.normal(size=int(.12*SR)),1800,'high')*np.exp(-40*tt(.12))
b=.5;NN=lambda x:re.sub(r'\W','',x).lower();w=lambda c,p,n=0:[x[1] for x in L[c]['w'] if NN(x[0])==NN(p)][n]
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
ALE=[[60,64,67],[55,59,62],[57,60,64],[53,57,60]]
CON=[[60,64,67],[57,60,64],[53,57,60],[55,59,62]]
r2=lambda x:round(x/2)*2
s1=A('scroll')-.2;s2=A('pasos')-.2;s3=A('uso')-.2
triste(0,A('servicios')-.1);ritmo(A('servicios')-.1,A('unavez')-.2,CON,12);triste(A('unavez')-.2,A('falta')+2)
def suave(a,z):
    t=a;i=0
    while t<z-.2:
        ch=ALE[(i//2)%4];d=min(2,z-t);put(M,pad(ch,d+.1,.08),t)
        for h in range(4):
            if t+h*.5<z:put(M,tono(hz(ch[h%3]+24),.7,6),t+h*.5,.06);put(M,hat(),t+h*.5,.035)
        put(M,bombo(),t,.2);t+=2;i+=1
suave(A('falta')+2,s2);ritmo(s2,A('uso')-.2,CON,24);ritmo(A('uso')-.2,D-.6,ALE,24)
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
camp=lambda t,v=.09:[put(F,tono(hz(m),.8,5),t+k*.06,v) for k,m in enumerate((72,76,79,84,88))]
def mu(d=1.0):
    t=tt(d);f=150+55*np.sin(np.pi*t/d)-25*t/d;ph=2*np.pi*np.cumsum(f)/SR;x=np.sign(np.sin(ph))*.5+np.sin(ph)+.5*np.sin(3*ph)
    return fil(fil(x,900),220,'high')*np.sin(np.pi*np.minimum(1,t/d))**.5*(1+.15*np.sin(2*np.pi*9*t))
def boc(d=.3):t=tt(d);return fil(np.sign(np.sin(2*np.pi*430*t))+np.sign(np.sin(2*np.pi*540*t)),2600)*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.03)*.4
def motor(d):t=tt(d);return fil(np.sign(np.sin(2*np.pi*np.cumsum(58+22*np.sin(np.pi*t/d))/SR))+rng.normal(size=len(t))*.5,420)*np.sin(np.pi*t/d)**.5*.5
for c in('servicios','unavez','falta','scroll','oferta','pasos','uso','premio','crece','lleno','razon','cta'):put(F,whoosh(.5),A(c)-.42,.4)
# lluvia en las partes tristes, timbre de puerta, secadora, tijeras, celular, sellos
def lluvia(a,z,v=.16):
    n=int((z-a)*SR);x=np.arange(n)/SR;put(F,fil(fil(rng.normal(size=n),5200),700,'high')*np.minimum(1,np.minimum(x/.3,x[::-1]/.4)),a,v)
lluvia(0,w('servicios','hacía')-.1);lluvia(A('unavez')-.15,A('scroll'),.13);lluvia(A('scroll'),A('pasos')-.2,.07);lluvia(w('razon','porque')-.15,A('cta')-.2,.12)
def aire(a,d,v=.2):
    n=int(d*SR);x=np.arange(n)/SR;put(F,(fil(fil(rng.normal(size=n),2600),500,'high')+.25*np.sin(2*np.pi*210*x))*np.minimum(1,np.minimum(x/.12,x[::-1]/.12)),a,v)
aire(w('servicios','hacía')-.05,.6);aire(w('uso','secado')-.15,1.6,.16);aire(A('lleno')+.2,3.4,.05)
for k in range(6):put(F,tic(3000),w('servicios','cortes')+k*.1,.6)
for k in range(3):put(F,pop(),w('servicios','uñas')+k*.12,.35)
campana=lambda t,v=.12:[put(F,tono(f,1.2,4),t+k*.1,v) for k,f in enumerate((2093,2637))]
campana(A('unavez')+.05)
for k in np.arange(A('unavez')+.1,A('unavez')+4,.39):put(F,paso(),k,.5)
put(F,mal(),w('unavez','nada'),.08);put(F,golpe(.8),w('unavez','nada')-.05,.5);put(F,golpe(.9),.05,.4)
put(F,ding(1046),w('falta','tarjeta')-.2,.2);camp(w('falta','tarjeta')-.05,.08)
q=w('scroll','redes')-.15
for k in(.45,.8,1.15,1.5):put(F,whoosh(.28),q+k-.02,.55);put(F,tic(1500),q+k,.4)
put(F,ding(1318),w('oferta','sumiago')-.05,.18);put(F,pop(),w('oferta','si')-.1,.5);put(F,pop(),w('oferta','haz')-.1,.5)
put(F,tic(1200),w('pasos','regístrate')+.05,.9);put(F,ding(1568),w('pasos','regístrate')+.25,.2)
put(F,whoosh(.4),w('pasos','crea')-.2,.5)
for k in range(3):put(F,pop(),w('pasos','crea')+.42+k*.27,.45)
put(F,whoosh(.4),w('pasos','activa')-.2,.5);put(F,tic(1200),w('pasos','fidelidad')-.35,1);put(F,ding(1568),w('pasos','fidelidad')-.3,.2)
n=int(1.0*SR);x=np.arange(n)/SR;put(F,fil(np.sign(np.sin(2*np.pi*95*x))*(.5+.5*np.sign(np.sin(2*np.pi*11*x)))+rng.normal(size=n)*.3,1600)*np.minimum(1,x[::-1]/.1),w('pasos','imprime')-.1,.16)
put(F,tic(900),w('uso','qr')+.2,.8);put(F,tono(1760,.25,9),w('uso','qr')+.25,.2)
def sello(t):put(F,golpe(.35),t,.9);put(F,tic(700),t,.8);put(F,ding(1568),t+.06,.16)
sello(w('uso','sello')+.02)
for k in range(4):put(F,golpe(.25),A('premio')+.05+k*.24,.45);put(F,tono(hz(76+k*3),.35,8),A('premio')+.05+k*.24,.12)
camp(w('premio','secado')-.2,.14);put(F,pop(),w('premio','secado')-.05,.6);put(F,pop(),w('premio','pintada')-.05,.6)
campana(w('premio','trae')-.1);sello(w('premio','otro')+.1)
for k in range(5):put(F,pop(),A('crece')+.1+k*.2,.45)
for p,n in(('juanita',2),('claudia',1),('maría',1)):
    for k in range(n):put(F,pop(),w('crece',p)+.45+k*.25,.55);put(F,ding(1318),w('crece',p)+.5+k*.25,.12)
n=int(4.2*SR);x=np.arange(n)/SR;put(F,fil(fil(rng.normal(size=n),900),300,'high')*(.6+.4*np.sin(2*np.pi*4.1*x)*np.sin(2*np.pi*2.3*x))*np.minimum(1,np.minimum(x/.4,x[::-1]/.6)),A('lleno'),.28)
camp(A('lleno')+.3,.12);camp(w('razon','regales'),.12);put(F,pop(),w('razon','ponerse')-.2,.6);put(F,ding(1318),w('razon','piensan',1),.18)
campana(w('razon','porque')-.1,.09);put(F,mal(),w('razon','perderán'),.09)
put(F,ding(1318),w('cta','ve')-.05,.2);put(F,tic(1200),w('cta','perfil'),.9);put(F,pop(),w('cta','regístrate')-.1,.5);camp(w('cta','haz'),.14)
V=wavfile.read('voz.wav')[1].astype(float);V=np.pad(V,(0,max(0,N-len(V))))[:N]
env=np.convolve(np.abs(V),np.ones(8820)/8820,'same');duck=1-.5*np.minimum(1,env/.035)
M=fil(M,6500);fin=1;m=M/np.percentile(np.abs(M),99.9)*.15;X=V+m*duck*fin+F*.4*fin
X=np.tanh(X*1.5)/1.5;wavfile.write('mix.wav',SR,(X/np.abs(X).max()*.92*32767).astype(np.int16))
r=lambda y:round(20*np.log10(np.sqrt((y**2).mean())+1e-9),1);print('voz',r(V),'música',r(m*duck),'efectos',r(F*.4))
