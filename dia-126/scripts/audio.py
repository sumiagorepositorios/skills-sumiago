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
# música propia: dance a 120 bpm, 34 compases exactos (68 s) para que el bucle pegue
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
PRG=[[60,64,67],[55,59,62],[57,60,64],[53,57,60]];MEL=[0,2,1,2,0,2,1,3,0,2,1,2,3,2,1,2]
for c in range(34):
    ch=PRG[c%4];t0=c*2;alto=c not in(3,24,29);br=1500+900*(c%8)/7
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
def cohete(t,v=.5):put(F,np.sin(2*np.pi*(500*tt(.5)+900*tt(.5)**2))*np.sin(np.pi*tt(.5)/.5)*.12,t-.5);put(F,sub(.6),t,.6*v);x=tt(1.1);put(F,fil(rng.normal(size=len(x)),2500,'high')*np.exp(-4*x)*(rng.random(len(x))>.55),t+.05,.35*v)
def error(t):
    put(F,mal(),t,.16);put(F,golpe(.4),t,.8);put(F,clap(),t,.4)
for c in('no','n1','n2','n3','n4','n5','cerr','cta','rohn','loop'):
    a=(A(c)-.14)%D;put(F,whoosh(.55),a-.38,.85);put(F,riser(.8),a-.8,.13)
    if c[0]=='n' and c!='no':impacto(a+.15,1);put(F,ding(1046),a+.2,.22);put(F,whoosh(.35),a+.5,.6)
    else:impacto(a,.6)
for k in(.4,1.1,1.8):cohete(k,.8)
cohete(D-.3,.6);q=w('gancho','cinco')-.35;impacto(q+.25,1);magia(q+.3);put(F,golpe(.5),w('gancho','cosas')-.1,.8)
for k in range(5):put(F,tono(880 if k%2 else 660,.2,3),w('gancho','presta')-.15+k*.22,.2)
impacto(w('gancho','atención')-.15,.7)
for k in range(4):put(F,pop(),A('no')+k*.07,.5)
for k in np.arange(A('no')+.4,w('no','cantar')-.6,.33):put(F,pop(),k,.14)
for p in('cantar','vivo','clases'):put(F,whoosh(.35),w('no',p)-.4,.7);error(w('no',p)+.14)
for i,p in enumerate(('abre','cuenta','sumiago','red')):put(F,tic(1500),w('n1',p),.9);put(F,ding([1046,1175,1318,1568][i]),w('n1',p)+.03,.13)
q=w('n1','negocios');magia(q);aplauso(q,.8,.09)
for k in range(4):q=w('n2','actívate')-.25+k*.16;put(F,whoosh(.3),q,.6);put(F,golpe(.3),q+.35,.45)
for k in range(5):put(F,tic(2200),w('n2','cualquiera')+k*.24-.05,.7)
q=w('n2','comenzar')-.05;put(F,riser(.9),q-.4,.25);impacto(q,.7);cohete(q+.6,.7)
for k in range(4):q=w('n3','cuatro')-.15+k*.17;put(F,whoosh(.3),q,.5);put(F,pop(),q+.35,.7);put(F,ding([1046,1175,1318,1568][k]),q+.6,.14)
for i,p in enumerate(('tareas','diarias','y')):put(F,tic(1300),w('n3',p),.9);put(F,ding(1318),w('n3',p)+.02,.13)
q=w('n3','regalarte')-.15;put(F,golpe(.6),q,.8);impacto(q+.2,.8);magia(q+.2);aplauso(q+.3,1,.1)
for k in range(4):put(F,pop(),w('n4','dropshipping')-.1+k*.12,.6)
put(F,ding(1318),w('n4','marketplace'),.15);q=w('n4','gana')-.15;impacto(q,.7)
for k in range(26):put(F,moneda(),q+.15+k*.16+rng.uniform(0,.05),.1)
impacto(w('n4','comisiones')-.15,.7);magia(w('n4','comisiones')-.1)
for k in range(8):put(F,pop(),w('n5','herramientas')-.1+k*.13,.5);put(F,tono(hz(72+[0,2,4,5,7,9,11,12][k]),.3,9),w('n5','herramientas')-.1+k*.13,.1)
put(F,whoosh(.5),w('n5','portada')-.4,.7);put(F,laser(),w('n5','portada')-.1,.12)
for k in range(3):sello(w('n5','tarjeta')-.2+k*.13+.36)
q=w('n5','vean')-.2;nfc(q);nfc(q+.45);impacto(q+.1,.7);magia(q+.1)
q=w('cerr','cerrado')-.12;impacto(q,1.1);put(F,mal(),q,.14)
q=w('cerr','barbería')-.2;x=tt(.5);put(F,fil(rng.normal(size=len(x)),1200)*(np.sin(2*np.pi*22*x)>0)*.8,q,.5);impacto(q+.1,.8);magia(q+.15);aplauso(q+.2,1.4,.11)
for p in('restaurante','spa','uñas'):put(F,pop(),w('cerr',p)-.1,.8);put(F,ding(1568),w('cerr',p)-.08,.16)
for k in range(3):put(F,tic(1200),w('cta','clic')+k*.63,1);put(F,ding(1318),w('cta','clic')+k*.63,.12)
q0=w('rohn','disciplina')-.3;q1=w('rohn','metas')
for k in range(9):put(F,paso(),q0+(q1-q0)*k/8+.25,1);put(F,golpe(.15),q0+(q1-q0)*k/8+.25,.4)
for k in np.arange(q1,w('rohn','logros')+.35,.2):put(F,paso(),k,.7)
q=w('rohn','logros')+.1;magia(q);put(F,ding(2093),q,.2);q=w('rohn','haz')-.35;impacto(q,1);magia(q+.1);aplauso(q+.2,1.8,.13)
for k in(.4,1,1.6):cohete(q+k,.8)
# mezcla: la música y los efectos bajan un poco cuando habla la locutora
V=wavfile.read('voz.wav')[1].astype(float);en=np.sqrt(fil(V**2,4).clip(0));du=1-.42*np.clip(en/.06,0,1);dn=1-.2*np.clip(en/.06,0,1)
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);niv=lambda x,d:x*10**((d-rms(x))/20)
V=niv(V,-19);M=np.tanh(niv(M,-24)*1.1);F=np.tanh(niv(F,-25)*1.2)
E=tt(D)
izq=np.roll(M,int(.011*SR))*.35+M*.75;der=np.roll(M,-int(.013*SR))*.35+M*.75;eco=np.roll(F,int(.19*SR))*.16
X=np.stack([V+izq*du+F*dn+eco,V+der*du+F*dn+np.roll(eco,int(.09*SR))],1);print('pico',abs(X).max(),'voz',rms(V),'música',rms(M*du),'efectos',rms(F*dn))
X=np.tanh(X/abs(X).max()*1.35)*.92;wavfile.write('mix.wav',SR,(X*32767).astype(np.int16))
