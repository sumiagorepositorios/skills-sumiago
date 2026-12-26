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
s1=round(A('tiempo')/.5)*.5;s2=round(A('d1')/.5)*.5
ritmo(0,s1,ALE,24);triste(s1,s2);ritmo(s2,D,ALE,24)   # 72 s = 9 vueltas de 8 s: la música también empalma al repetir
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
for c in L:
    if c!='gancho':put(F,whoosh(.5),A(c)-.45,.55)
put(F,whoosh(.6),D-.5,.6)
for p,m in(('tres',1046),('decisiones',1318),('cambien',1568)):put(F,golpe(.5),w('gancho',p),.3);put(F,ding(m),w('gancho',p)+.05,.2)
for p in('local','oficina','genio'):put(F,pop(),w('no',p)-.3,.4);borra(w('no',p)+.12)
r=w('tiempo','regalas')
for k in range(14):put(F,pop(),r+.05+k*.127,.2)
for k in np.arange(A('tiempo'),w('tiempo','tu')-.3,.25):put(F,tic(1800),k,.3)
put(F,golpe(),w('tiempo','tu')-.15,.6);camp(w('tiempo','tu'))
for c in('d1','d2','d3'):put(F,golpe(.7),A(c),.45);put(F,ding(1318),A(c)+.05,.18)
put(F,ding(1760),w('d1','habilidad'),.22);put(F,pop(),w('d1','hora'),.4);put(F,whoosh(.7),w('d1','videos')+.25,.6);borra(w('d1','creando')-.25);camp(w('d1','creando'),.08)
for k in range(5):put(F,pop(),w('d1','creando')+k*.14,.25)
n=int((L['d2']['b']-A('d2')+.5)*SR);ll=fil(rng.normal(size=n),2500,'high')*np.minimum(1,np.minimum(np.arange(n),np.arange(n)[::-1])/(.4*SR));put(F,ll,A('d2')-.2,.035)
v=w('d2','vender',1);put(F,mal(),v,.18);put(F,mal(),v+.4,.18);borra(w('d2','insistir'));e=w('d2','es',1);put(F,whoosh(.6),e-.1,.6);put(F,pop(),e+.55,.5);camp(w('d2','problema'))
k0=w('like','like');put(F,tic(1200),k0-.02,.6);put(F,ding(1568),k0+.02,.3)
for k in range(12):put(F,pop(),k0+.1+k*.1,.2)
put(F,pop(),w('like','seguimos'),.5);put(F,ding(1318),w('like','seguimos'),.18)
h=w('d3','hazlo')
for k in np.arange(A('d3')+.8,h-.4,.62):put(F,fil(rng.normal(size=int(.25*SR)),350)*np.sin(np.pi*np.arange(int(.25*SR))/(.25*SR)),k,.9)
for k in np.arange(h-.3,h+2,.17):put(F,paso(),k,.45)
camp(h,.08);camp(h+1.9)
put(F,ding(1046),w('sumi','sumiago')-.1,.28);put(F,whoosh(.4),w('sumi','autorización')-.5,.5)
for k in range(4):put(F,fil(rng.normal(size=int(.14*SR)),3500,'high')*np.sin(np.pi*np.arange(int(.14*SR))/(.14*SR)),w('sumi','padres')-.05+k*.19,.1)
put(F,golpe(.6),w('sumi','representantes')+.12,.8);put(F,ding(1568),w('sumi','representantes')+.18,.22)
for k in range(5):put(F,pop(),w('sumi','marketing')+k*.12,.3)
for k in range(6):put(F,tono(hz(84+[0,7,4,12,7,16][k]),.18,12),w('sumi','inteligencia')-.1+k*.07,.1)
f=w('port','foto');put(F,tic(1200),f-.02,.8);put(F,tic(2600),f+.07,.6);put(F,ding(1568),f+.1,.12)
for p in('productos','enlaces'):
    for k in range(3):put(F,pop(),w('port',p)-.05+k*.14,.38)
put(F,pop(),w('drop','dropshipping')-.2,.5);put(F,ding(1318),w('drop','eligen')+.15,.22);co=w('drop','comparten');put(F,whoosh(.6),co-.3,.5);put(F,tic(1200),co,.6)
for k in range(4):put(F,pop(),co+.1+k*.09,.35);put(F,tono(hz(84+k*4),.4,8),co+.15+k*.09,.08)
en=w('drop','vendedor');mo=np.sign(np.sin(2*np.pi*62*tt(1.1)))*np.sin(np.pi*tt(1.1)/1.1);put(F,fil(mo,420),en-.35,.22)
for k in(0,.2):put(F,tono(520,.13,4)+tono(655,.13,4),en+.35+k,.09)
camp(w('drop','entrega'),.08)
x=w('verdad','rico');borra(x-.1);put(F,golpe(),x+.15,.4);put(F,whoosh(.7),w('verdad','pero')-.2,.5)
for k in range(6):put(F,pop(),w('verdad','hoy')-.45+k*.09,.3)
put(F,golpe(.8),w('verdad','nadie',1),.5);camp(w('verdad','nadie',1))
s=w('cta','sumiago');put(F,pop(),w('cta','comenta')-.2,.45)
for k in range(7):put(F,tic(),s-.25+k*.08,.45)
put(F,tic(1200),s+.45,.7);put(F,ding(1568),s+.48,.25);put(F,pop(),w('cta','información')-.3,.45);put(F,pop(),w('cta','visita')-.1,.45)
for k in np.arange(w('cta','visita')+.2,A('loop')-.4,.45):put(F,tic(1600),k,.35)
put(F,golpe(),A('loop')-.1,.6);camp(A('loop')-.1,.12)
V=wavfile.read('voz.wav')[1].astype(float);V=np.pad(V,(0,max(0,N-len(V))))[:N]
env=np.convolve(np.abs(V),np.ones(8820)/8820,'same');duck=1-.5*np.minimum(1,env/.035)
M=fil(M,6500);fin=1;m=M/np.percentile(np.abs(M),99.9)*.15;X=V+m*duck*fin+F*.4*fin
X=np.tanh(X*1.5)/1.5;wavfile.write('mix.wav',SR,(X/np.abs(X).max()*.92*32767).astype(np.int16))
r=lambda y:round(20*np.log10(np.sqrt((y**2).mean())+1e-9),1);print('voz',r(V),'música',r(m*duck),'efectos',r(F*.4))
