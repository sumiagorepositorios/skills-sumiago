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
def suave(a,z):
    t=a;i=0
    while t<z-.2:
        ch=ALE[(i//2)%4];d=min(2,z-t);put(M,pad(ch,d+.1,.08),t)
        for h in range(4):
            if t+h*.5<z:put(M,tono(hz(ch[h%3]+24),.7,6),t+h*.5,.06);put(M,hat(),t+h*.5,.035)
        put(M,bombo(),t,.2);t+=2;i+=1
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

aa=lambda c,d=0:A(c)+d
EPI=[[57,60,64],[53,57,60],[60,64,67],[55,59,62]]
B=['semana','mes','anio','giro','mes2','fin'];cor={c:A(c)-.35 for c in B}
tB=w('cta','y')-.12
# música: mina (épica) · caída (triste) · Sumiago (alegre). El final vuelve a la mina para pegar con el inicio
ritmo(0,cor['anio'],EPI,12);triste(cor['anio'],w('anio','el')-.2);ritmo(w('anio','el')-.2,cor['giro'],CON,12)
suave(cor['giro'],A('izq')-.25);triste(A('izq')-.25,A('der')-.25);ritmo(A('der')-.25,cor['mes2'],CON,24)
triste(cor['mes2'],w('mes2','el')-.15);ritmo(w('mes2','el')-.15,cor['fin'],CON,24);triste(cor['fin'],w('fin','el')-.15);ritmo(w('fin','el')-.15,tB,ALE,24)
pp=[]
t=tB
while t<D-.05:pp.append(t);t+=b
for q,t in enumerate(pp):
    ch=EPI[(q//4)%4]
    if q%4==0:put(M,pad(ch,min(b*4.2,D-t+.1),.07),t)
    put(M,bombo() if q%2==0 else clap(),t,.34 if q%2==0 else .06);put(M,hat(),t,.05);put(M,tono(hz(ch[q%3]+12),.5,9),t,.055)
for c in B:put(F,whoosh(.6),cor[c]-.35,.8);put(F,golpe(.9),cor[c],.55)
for x in(w('semana','el'),w('mes','el'),w('anio','el'),A('izq'),A('der'),w('mes2','uno'),w('mes2','el'),w('fin','el'),A('cta')):put(F,whoosh(.45),x-.35,.45)
def picar(v=.5):
    x=tono(1850,.35,16,(1,.6,.5));y=fil(rng.normal(size=int(.35*SR)),2500,'high')*np.exp(-45*tt(.35))+fil(rng.normal(size=int(.35*SR)),500)*np.exp(-22*tt(.35))*2
    return(x*.35+y)*v
P0=1/.75
for of in(0,.42):
    for n_ in range(-4,8):
        t=(n_+.70-of)*P0;T_=t if t>=0 else t+D
        if(0<=t<cor['semana'])or(t<0 and T_>=tB):put(F,picar(.5 if of==0 else .42),T_)
def maquina(a,z,v=.1,f=46):
    n=int((z-a)*SR);x=np.arange(n)/SR;put(F,(fil(np.sign(np.sin(2*np.pi*f*x)),260)+fil(rng.normal(size=n),700)*(.5+.5*np.sin(2*np.pi*3.4*x)))*np.minimum(1,np.minimum(x/.2,x[::-1]/.25)),a,v)
maquina(w('semana','el')-.2,cor['mes'],.13);maquina(w('mes','el')-.2,cor['anio'],.16,52);maquina(w('anio','el')-.2,cor['giro'],.2,40)
def cris(a,z,p,v):
    t=a
    while t<z:put(F,tono(hz(rng.choice([84,88,91,96,100])),.5,11),t,v);t+=p*(.6+.8*rng.random())
cris(w('semana','el'),cor['mes'],.16,.05);cris(w('mes','el'),cor['anio'],.11,.055);cris(w('anio','el'),cor['giro'],.07,.055)
for t in(aa('semana',.9),aa('semana',2.0),aa('mes',.7),aa('mes',1.5)):put(F,ding(2093),t,.09)
put(F,mal(),w('anio','cero'),.1);camp(w('semana','primera'),.1);camp(w('mes','doble'),.11);camp(w('anio','mina'),.14)
camp(w('giro','sumiago')-.15,.13)
put(F,pop(),A('like')-.1,.5);put(F,tic(1200),w('like','dale')+.08,1);put(F,ding(1568),w('like','dale')+.12,.24)
for k in range(8):put(F,pop(),w('like','dale')+.2+k*.09,.28)
def teclas(a,z,v=.3):
    t=a
    while t<z:put(F,tic(1700),t,v*(.6+.6*rng.random()));t+=.07+.12*rng.random()
teclas(cor['giro']+.3,w('giro','comienzan')-.1);teclas(w('der','publica'),cor['mes2']-.1,.34);teclas(w('mes2','el'),cor['fin']-.2,.38)
put(F,pop(),w('izq','una')-.1,.5);put(F,tic(700),w('izq','y')+.1,1.1)
def redes(a,z):
    t=a
    while t<z:put(F,whoosh(.22),t,.32);put(F,pop(),t+.15,.26);put(F,tono(hz(rng.choice([79,83,86])),.2,14),t+.2,.05);t+=.62
redes(w('izq','queda'),A('der')-.4);redes(cor['mes2']+.2,w('mes2','el')-.3)
put(F,vib(),w('izq','redes')-.3,.09);put(F,mal(),w('izq','perdiendo')-.05,.1)
camp(w('der','dónde')-.1,.1)
for q in('publica','aprende','responde'):put(F,pop(),w('der',q)-.05,.55);put(F,ding(1318),w('der',q)+.03,.16)
for q in('enfoque','disciplina','constancia'):put(F,golpe(.4),w('der',q)-.06,.6)
for k in range(30):put(F,tic(2200),w('mes2','el')+.1+k*2.5/30,.45)
put(F,mal(),w('fin','perdió'),.1);camp(w('fin','resultados')-.35,.16);put(F,ding(1568),w('fin','resultados')-.2,.2)
put(F,pop(),w('cta','red')-.05,.5);put(F,ding(1318),w('cta','ve')-.05,.2);put(F,tic(1200),w('cta','perfil'),.9)
put(F,whoosh(.6),tB-.35,.8);put(F,golpe(.9),tB,.5)
V=wavfile.read('voz.wav')[1].astype(float);V=np.pad(V,(0,max(0,N-len(V))))[:N]
env=np.convolve(np.abs(V),np.ones(8820)/8820,'same');duck=1-.5*np.minimum(1,env/.035)
M=fil(M,6500);fin=1;m=M/np.percentile(np.abs(M),99.9)*.15;X=V+m*duck*fin+F*.4*fin
X=np.tanh(X*1.5)/1.5;wavfile.write('mix.wav',SR,(X/np.abs(X).max()*.92*32767).astype(np.int16))
r=lambda y:round(20*np.log10(np.sqrt((y**2).mean())+1e-9),1);print('voz',r(V),'música',r(m*duck),'efectos',r(F*.4))
