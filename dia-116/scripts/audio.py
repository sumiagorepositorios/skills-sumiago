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
r2=lambda x:round(x/2)*2
s1=r2(A('error'));s2=r2(w('dentro','quítale'));s3=r2(A('antes'));s4=r2(w('antes','ahora'))
ritmo(0,s1,ALE,24);triste(s1,s2);ritmo(s2,s3,ALE,24);triste(s3,s4);ritmo(s4,D,ALE,24)   # compases de 2 s: 66 s empalma al repetir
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
borra=lambda t:(put(F,whoosh(.2),t,.8),put(F,golpe(.4),t+.12,.35),put(F,mal(),t+.1,.12))
cam=lambda t:(put(F,tic(1200),t,.9),put(F,tic(2600),t+.08,.7),put(F,fil(rng.normal(size=int(.2*SR)),4000,'high')*np.exp(-18*tt(.2)),t+.02,.25))
for c in('dentro','medidas','tipos','like','pub','drop','com','antes','cta'):put(F,whoosh(.55),A(c)-.45,.5)
put(F,whoosh(.6),D-.5,.6)
cam(w('gancho','foto')+.12);borra(w('gancho','fachada')+.1)
for k in(0,.2):put(F,pop(),w('error','enamora')-.2+k,.4)
for k in np.arange(w('error','comprador')-1.5,Z('error'),.33):put(F,paso(),k,.5)
put(F,mal(),w('error','largo'),.16)
q=w('dentro','quítale');put(F,golpe(.7),q,.6);put(F,whoosh(1.1),q+.05,1);camp(q+.6,.08)
for p in('sala','cocina','cuartos','patio'):put(F,whoosh(.4),w('dentro',p)-.3,.35);put(F,ding(1318),w('dentro',p),.16)
for p in('ocho','doce'):
    for k in range(6):put(F,tic(2200),w('medidas',p)-.2+k*.08,.35)
    put(F,pop(),w('medidas',p)+.15,.45)
put(F,ding(1568),w('medidas','metros')+.08,.25)
for p in('apartamento','terreno','finca','granja','penthouse'):put(F,pop(),w('tipos',p)-.22,.55);put(F,golpe(.35),w('tipos',p)-.12,.3)
k0=w('like','like');put(F,pop(),w('like','dale')-.15,.5);put(F,tic(1200),k0-.02,.6);put(F,ding(1568),k0+.02,.3)
for k in range(12):put(F,pop(),k0+.1+k*.1,.18)
put(F,ding(1046),w('pub','sumiago')-.1,.2);t0=w('pub','inmuebles');put(F,tic(1200),t0,.8);put(F,ding(1318),t0+.03,.16)
for k in range(6):cam(w('pub','sube')+.17*(k+1)) if k%2==0 else put(F,pop(),w('pub','sube')+.17*(k+1),.35)
for p in('precio','ubicación'):put(F,pop(),w('pub',p),.45);put(F,ding(1175),w('pub',p)+.03,.13)
t0=w('pub','gratis')-.1;put(F,tic(1200),t0,.8);camp(t0+.05,.1)
t0=w('drop','activa')+.17;put(F,tic(1200),t0,.9);put(F,ding(1568),t0+.03,.3);camp(t0+.05,.07)
for k in np.arange(w('drop','elige'),w('drop','desde'),.25):put(F,tic(1800),k,.45)
for k in range(12):put(F,moneda(),w('drop','comisión')+k*.086,.09)
put(F,golpe(.6),w('drop','tres'),.5);put(F,ding(1760),w('drop','tres')+.03,.25)
for k in range(12):put(F,pop(),w('com','miembros')-.45+k*.1,.24)
for k in range(12):put(F,whoosh(.35),w('com','comparten')-.1+k*.09,.14);put(F,tono(hz(84+[0,4,7,12][k%4]),.4,8),w('com','comparten')+.5+k*.09,.05)
camp(w('com','país'),.1)
for k in range(10):put(F,moneda(),w('com','gana')+k*.08,.1)
put(F,mal(),w('antes','solo'),.14);t0=w('antes','ahora');put(F,golpe(),t0,.7);camp(t0,.13)
for k in range(18):put(F,pop(),t0+.05+k*.055,.2)
n=int(3.6*SR);jl=fil(fil(rng.normal(size=n),1500),500,'high')*(.6+.4*np.sin(2*np.pi*5.5*np.arange(n)/SR)*np.sin(2*np.pi*3.1*np.arange(n)/SR))*np.minimum(1,np.minimum(np.arange(n)/(.3*SR),np.arange(n)[::-1]/(1.2*SR)));put(F,jl,t0+.1,.3)
for k in range(70):put(F,fil(rng.normal(size=int(.05*SR)),1400,'high')*np.exp(-70*tt(.05)),t0+.3+rng.uniform(0,2.8),.16)
s=w('cta','sumiago')
for k in range(7):put(F,tic(),s-.3+k*.07,.45)
put(F,tic(1200),s+.45,.7);put(F,ding(1568),s+.48,.25);put(F,pop(),w('cta','visita')-.1,.45)
for k in np.arange(w('cta','visita')+.2,A('loop')-.7,.45):put(F,tic(1600),k,.35)
t0=A('loop')-.5;put(F,golpe(),t0,.6);camp(t0,.13)
V=wavfile.read('voz.wav')[1].astype(float);V=np.pad(V,(0,max(0,N-len(V))))[:N]
env=np.convolve(np.abs(V),np.ones(8820)/8820,'same');duck=1-.5*np.minimum(1,env/.035)
M=fil(M,6500);fin=1;m=M/np.percentile(np.abs(M),99.9)*.15;X=V+m*duck*fin+F*.4*fin
X=np.tanh(X*1.5)/1.5;wavfile.write('mix.wav',SR,(X/np.abs(X).max()*.92*32767).astype(np.int16))
r=lambda y:round(20*np.log10(np.sqrt((y**2).mean())+1e-9),1);print('voz',r(V),'música',r(m*duck),'efectos',r(F*.4))
