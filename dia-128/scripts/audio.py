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
# música propia: dance a 120 bpm, 32 compases exactos (64 s) para que el bucle pegue
saw=lambda f,d:sum(np.sin(2*np.pi*f*n*tt(d))/n for n in range(1,9))
def acorde(ch,d,v,br):
    x=tt(d);e=np.minimum(1,x/.01)*np.minimum(1,(d-x)/.03);s=sum(saw(hz(m)*q,d) for m in ch for q in(1,1.006))
    return fil(s,br)*e*(.35+.65*np.minimum(1,(x%.5)/.28))*v
def bajo(m,d=.22):x=tt(d);return np.tanh(2.2*fil(saw(hz(m),d),420))*np.exp(-5*x)*np.minimum(1,(d-x)/.02)
def kick():x=tt(.34);return np.sin(2*np.pi*(47*x+26*(1-np.exp(-34*x))))*np.exp(-9*x)+.25*fil(rng.normal(size=len(x)),3000,'high')*np.exp(-260*x)
def pluck(m):x=tt(.4);return (np.sin(2*np.pi*hz(m)*x)+.5*np.sign(np.sin(2*np.pi*hz(m)*x))*.5)*np.exp(-13*x)*np.minimum(1,x/.003)
def snare():x=tt(.2);return fil(rng.normal(size=len(x)),1500,'high')*np.exp(-22*x)+.5*np.sin(2*np.pi*190*x)*np.exp(-30*x)
def shk():x=tt(.05);return fil(rng.normal(size=len(x)),8000,'high')*np.exp(-75*x)
def riser(d):x=tt(d);u=x/d;return fil(rng.normal(size=len(x)),2500,'high')*u**2*.8+np.sin(2*np.pi*(220*x+330*x*x/d))*u**2*.25
PRG=[[57,60,64],[53,57,60],[60,64,67],[55,59,62]];MEL=[0,2,1,2,0,2,1,3,0,2,1,2,3,2,1,2]
for c in range(32):
    ch=PRG[c%4];t0=c*2;alto=c not in(0,14,27);br=1500+900*(c%8)/7
    put(M,acorde([m+(12 if c%8>3 else 0) for m in ch],2,.02 if alto else .013,br),t0)
    for q in range(4):
        if alto or q==0:put(M,kick(),t0+q*.5,.62)
        if q%2:put(M,snare(),t0+q*.5,.2)
        put(M,bajo(ch[0]-24),t0+q*.5+.25,.34)
        if q%2:put(M,bajo(ch[0]-24,.12),t0+q*.5+.375,.22)
    for q in range(16):
        put(M,shk(),t0+q*.125,.12 if q%4==2 else .05);n=MEL[(q+c)%16];put(M,pluck((ch+[ch[0]+12])[n]+12),t0+q*.125,.05 if c%4<2 else .065)
    if c%8==7:
        for q in range(8):put(M,snare(),t0+1+q*.125,.05+.02*q)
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
sub=lambda d=.9:np.sin(2*np.pi*(34*tt(d)+40*(1-np.exp(-6*tt(d)))))*np.exp(-3.2*tt(d))
def laser():t=tt(.3);return np.sin(2*np.pi*(2400*t-3400*t*t))*np.exp(-11*t)
def magia(t,v=.09,n=9):
    for k in range(n):put(F,tono(hz(84+[0,4,7,12,16,19,24,28,31][k%9]),.5,7),t+k*.045,v)
def aplauso(t,d=1.3,v=.12):
    for _ in range(int(d*55)):put(F,clap(),t+rng.uniform(0,d),v*rng.uniform(.4,1))
def sello(t):put(F,golpe(.25),t,.7);put(F,clap(),t+.01,.35);put(F,pop(),t+.03,.3)
def nfc(t):put(F,tono(1568,.12,9),t,.22);put(F,tono(2093,.3,7),t+.1,.24);put(F,vib(.22),t,.07)
def impacto(t,v=1):put(F,sub(),t,1.1*v);put(F,golpe(.8),t,.7*v);put(F,fil(rng.normal(size=int(1.4*SR)),4500,'high')*np.exp(-3.2*tt(1.4)),t,.22*v)
for c in('que','resto','barber','salon','mas','portada','paises','cta'):
    a=A(c)-.12;put(F,whoosh(.55),a-.38,.85);put(F,riser(.8),a-.8,.13);impacto(a+(.36 if c in('que','resto','barber','salon') else 0),.75)
put(F,whoosh(.4),D-.35,.5);nfc(.35);nfc(1.0);put(F,whoosh(.5),1.2,.6);q=w('gancho','mira')-.1;impacto(q,.9);magia(q+.05,.1)
for k in(.28,.42):put(F,golpe(.4),A('que')-.12+k+.36,.6)
magia(w('que','inteligente'),.07,6);put(F,laser(),w('que','tecnología')-.1,.12)
for p in('android','iphone'):put(F,whoosh(.4),w('que',p)-.3,.7);put(F,pop(),w('que',p),.6)
q=w('que','abre')-.15;nfc(q);impacto(q+.1,.8);magia(q+.2)
put(F,laser(),w('que','sin')-.1,.14);put(F,golpe(.6),w('que','nada')-.1,.8);aplauso(w('que','nada'),.8,.07)
for k in range(8):put(F,pop(),A('resto')+.25+k*.05,.35)
for i,p in enumerate(('elige','mira','pide')):put(F,whoosh(.35),w('resto',p)-.3,.6);put(F,ding([1046,1318,1568][i]),w('resto',p)-.05,.2)
q=w('resto','elige')
for k in(.35,.75):put(F,tic(1500),q+k,.8)
timbre(w('resto','pedido')-.1);timbre(w('resto','pedido')+.35);q=w('resto','directo')-.2;put(F,whoosh(.6),q,.8);sello(q+.5);put(F,ding(2093),q+.55,.3);put(F,ding(2093),q+.8,.25);put(F,ding(2637),q+1.05,.2)
c0=w('barber','corte')-.05;c1=w('barber','tú')+.1
tij=lambda t:(put(F,tic(4200),t,.7),put(F,tic(3000),t+.07,.9))
for i in range(5):t=c0+(c1-c0)*i/4;sello(t+.12);tij(t-.05)
for k in np.arange(A('barber')+.6,w('barber','cada'),.22):tij(k)
q=w('barber','cincuenta')-.1;impacto(q,1);magia(q);aplauso(q+.1,1,.09)
a0=w('barber','diez')-.15;a1=w('barber','totalmente')-.25
for i in range(5):sello(a0+(a1-a0)*i/4+.12)
q=w('barber','totalmente')-.1;impacto(q,1.1);magia(q);magia(q+.35,.08);aplauso(q+.1,1.2,.12)
for p in('cortes','peinados','uñas'):put(F,whoosh(.35),w('salon',p)-.3,.6);put(F,pop(),w('salon',p)-.05,.7);put(F,tono(hz(84),.4,8),w('salon',p),.08)
q=w('salon','con')
for i in range(5):sello(q+.08+i*.16)
q=w('salon','regálales')-.15;put(F,golpe(.6),q+.3,.8);q=w('salon','pintada')-.1;put(F,riser(.4),q-.4,.15);impacto(q,.9);magia(q);magia(q+.3,.08);aplauso(q,1.2,.1)
for p in('spas','tiendas','mucho'):put(F,whoosh(.4),w('mas',p)-.25,.8);put(F,golpe(.35),w('mas',p)+.12,.5)
put(F,laser(),A('portada')+.2,.1)
for i,p in enumerate(('menú','citas','promociones','ubicación')):put(F,whoosh(.3),w('portada',p)-.25,.5);put(F,pop(),w('portada',p)-.05,.7);put(F,tono(hz([79,83,86,91][i]),.5,7),w('portada',p),.12)
for i,p in enumerate(('venezuela','colombia','perú','ecuador','méxico','estados','españa','argentina','bolivia')):put(F,pop(),w('paises',p)-.05,.7);put(F,golpe(.3),w('paises',p),.45);put(F,tono(hz(72+[0,2,4,5,7,9,11,12,14][i]),.4,8),w('paises',p),.13)
q=w('paises','y')-.05;impacto(q,.8);magia(q)
for k in range(3):put(F,golpe(.4),A('cta')+k*.1+.26,.6)
q=w('cta','presupuesto')-.1;impacto(q,1);q=w('cta','hoy')-.1;sello(q);magia(q)
for p in('escríbele','asesor','envió'):put(F,pop(),w('cta',p)-.05,.7);put(F,ding(1568),w('cta',p),.13)
put(F,whoosh(.5),w('cta','dale')-.6,.8);q=w('cta','clic')
for k in range(3):put(F,tic(1200),q+k*.63,1);put(F,ding(1318),q+k*.63,.1)
# mezcla: la música y los efectos bajan un poco cuando habla la locutora
V=wavfile.read('voz.wav')[1].astype(float);en=np.sqrt(fil(V**2,4).clip(0));du=1-.42*np.clip(en/.06,0,1);dn=1-.2*np.clip(en/.06,0,1)
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);niv=lambda x,d:x*10**((d-rms(x))/20)
V=niv(V,-19);M=np.tanh(niv(M,-24)*1.1);F=np.tanh(niv(F,-25)*1.2)
E=tt(D)
izq=np.roll(M,int(.011*SR))*.35+M*.75;der=np.roll(M,-int(.013*SR))*.35+M*.75;eco=np.roll(F,int(.19*SR))*.16
X=np.stack([V+izq*du+F*dn+eco,V+der*du+F*dn+np.roll(eco,int(.09*SR))],1);print('pico',abs(X).max(),'voz',rms(V),'música',rms(M*du),'efectos',rms(F*dn))
X=np.tanh(X/abs(X).max()*1.35)*.92;wavfile.write('mix.wav',SR,(X*32767).astype(np.int16))
