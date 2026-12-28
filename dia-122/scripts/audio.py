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
s1=r2(A('ojo'));s2=r2(w('ojo','y',1));ritmo(0,s1,CON,24);triste(s1,s2);ritmo(s2,r2(A('empleo')),CON,24);ritmo(r2(A('empleo')),D,ALE,24)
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
def chis(d=.9):x=tt(d);return fil(rng.normal(size=len(x)),3200,'high')*(.6+.4*rng.random(len(x)))*np.sin(np.pi*x/d)**.4
def multitud(t0,d,v):n=int(d*SR);x=np.arange(n)/SR;put(F,fil(fil(rng.normal(size=n),1300),300,'high')*(.6+.4*np.sin(2*np.pi*4.3*x)*np.sin(2*np.pi*2.7*x))*np.minimum(1,np.minimum(x/.3,x[::-1]/.5)),t0,v)
for c in('lote','ocho','venden','like','cuenta','ojo','empleo','alquila'):put(F,whoosh(.5),A(c)-.42,.4)
for k in np.arange(.1,3.7,.21):put(F,moneda(),k,.07)
multitud(0,3.8,.25);camp(.05,.07);put(F,whoosh(.4),w('gancho','sin')-.25,.5);put(F,mu(.6),w('gancho','nada')+.35,.13)
for i in(0,1):
    q=w('lote','veinte',i)
    for k in range(6):put(F,tic(2200),q-.1+k*.07,.35)
    put(F,pop(),q+.3,.45)
q=w('lote','avenida')
for k in(0,.7,1.4):put(F,motor(1.3),q-.3+k,.3)
put(F,boc(.18),q+.75,.2);put(F,boc(.25),q+1.0,.2)
q=w('lote','novecientos');put(F,golpe(.6),q-.08,.5);put(F,ding(1046),q,.2)
q=w('ocho','restaurante');put(F,whoosh(.4),q-.4,.7);put(F,golpe(1),q+.03,1)
q=w('ocho','no');put(F,mal(),q,.16);put(F,whoosh(.7),q+.1,.9)
a=w('ocho','colocas')-.12+.12;h=(w('ocho','alrededor')+.35-w('ocho','colocas')+.12)/8
for k in range(8):put(F,golpe(.3),a+k*h+.1,.35);put(F,pop(),a+k*h+.05,.5);put(F,tono(hz(72+[0,2,4,5,7,9,11,12][k]),.4,8),a+k*h+.05,.1)
for k in range(8):put(F,pop(),w('ocho','mesas')-.12+k*.05,.28)
for k in range(4):put(F,pop(),w('ocho','plantas')-.1+k*.07,.35)
q=w('ocho','llena')-.25
for k in range(5):put(F,tic(1800),q+k*.13,.7);put(F,tono(hz(79+k*2),.5,7),q+k*.13,.07)
camp(q+.7,.12)
PL=('hamburguesas','pizzas','tacos','alitas','postres','café')
for k,p in enumerate(PL):put(F,whoosh(.25),w('venden',p)-.22,.35);put(F,pop(),w('venden',p)-.08,.55);put(F,tono(hz(72+[0,4,7,9,12,16][k]),.4,8),w('venden',p)-.06,.1)
put(F,mu(.55),w('venden','hamburguesas')+.24,.32)
q=w('venden','ellos');put(F,chis(1.3),q-.05,.28)
for k in np.arange(q,q+1.1,.18):put(F,tic(2600),k,.35)
q=w('venden','tú');put(F,whoosh(.5),q+.55,.5);put(F,ding(1568),q+1.05,.25);put(F,tic(3000),q+1.1,.8)
k0=w('like','like');put(F,tic(1200),k0-.12,.7);put(F,ding(1568),k0-.08,.3)
for k in range(12):put(F,pop(),k0+k*.08,.18)
b0=w('cuenta','trescientos')-.1
for k in range(8):put(F,pop(),b0+k*.05,.2)
b0=w('cuenta','ocupados')-.5
for k in range(8):put(F,moneda(),b0+k*.16,.16);put(F,tono(hz(72+[0,2,4,5,7,9,11,12][k]),.35,9),b0+k*.16,.08)
q=w('cuenta','dos')-.1;put(F,golpe(.6),q,.45);camp(q,.12)
for k in range(14):put(F,moneda(),q+.1+k*.09,.08)
multitud(w('cuenta','todos')-.2,3.2,.35)
for p in('mesas','zonas'):put(F,pop(),w('cuenta',p),.4)
q=w('cuenta','baños');put(F,tic(900),q-.05,.8);put(F,mu(.35),q+.12,.16)
put(F,golpe(.6),A('ojo')+.1,.5);put(F,mal(),A('ojo')+.15,.08)
for k,p in enumerate(('obra','instalaciones','permisos','mantenimiento','clientes')):put(F,tic(1400),w('ojo',p)-.05,.8);put(F,ding([1046,1174,1318,1568,1760][k]),w('ojo',p)-.02,.17)
q=w('ojo','clientes')-.7
for k in range(16):put(F,pop(),q+k*.05,.2)
multitud(q+.1,1.7,.4)
q=w('empleo','sube');put(F,whoosh(.6),q,.8);put(F,tic(1200),q+.6,.6)
for k in range(8):put(F,tic(2400),w('empleo','hoja')+.05+k*.09,.3)
put(F,ding(1568),w('empleo','hoja')+.85,.3);camp(w('empleo','hoja')+.9,.06)
for c,p in(('empleo','clic'),('empleo','regístrate'),('alquila','alquiler')):put(F,tic(1200),w(c,p)+.05,.9);put(F,ding(1568),w(c,p)+.1,.25)
for k in range(4):put(F,pop(),w('empleo','dale')+.05+k*.1,.3)
for k in range(3):put(F,golpe(.35),A('alquila')+.05+k*.22,.4);put(F,pop(),A('alquila')+k*.22,.45)
for k in range(8):put(F,pop(),w('alquila','publícalos')+.05+k*.07,.22)
camp(w('alquila','alquiler')+.35,.09)
q=w('alquila','tu')-.1;put(F,golpe(),q,.55);camp(q,.12);camp(q+.4,.08);multitud(q,1.9,.4)
put(F,whoosh(.7),A('loop')-.45,.9);camp(A('loop')-.1,.08)
V=wavfile.read('voz.wav')[1].astype(float);V=np.pad(V,(0,max(0,N-len(V))))[:N]
env=np.convolve(np.abs(V),np.ones(8820)/8820,'same');duck=1-.5*np.minimum(1,env/.035)
M=fil(M,6500);fin=1;m=M/np.percentile(np.abs(M),99.9)*.15;X=V+m*duck*fin+F*.4*fin
X=np.tanh(X*1.5)/1.5;wavfile.write('mix.wav',SR,(X/np.abs(X).max()*.92*32767).astype(np.int16))
r=lambda y:round(20*np.log10(np.sqrt((y**2).mean())+1e-9),1);print('voz',r(V),'música',r(m*duck),'efectos',r(F*.4))
