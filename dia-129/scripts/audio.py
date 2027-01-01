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
# música propia a 120 bpm: 35 compases (70 s). En los silencios se quita la batería para que el golpe siguiente pegue más
TIG=A('igual')-.12;TCA=A('cambia')-.12;TDC=A('decreto')-.15;TNA=w('decreto','nueva')-.05;TLP=A('loop')-.12;THO=w('loop','hoy')-.08;TMI=A('miedo')-.12;TPU=w('miedo','miedos')+.12
callado=lambda t:TIG<=t<TCA or TDC<=t<TNA or TLP<=t<THO or TMI<=t<TPU
PRG=[[57,60,64],[53,57,60],[60,64,67],[55,59,62]];MEL=[0,2,1,2,3,2,1,2,0,2,3,2,1,2,3,1]
for s in range(int(D*8)):
    t=s*.125;c=s//16;q=s%16;ch=PRG[c%4];cal=callado(t);alto=TNA<=t<TLP
    if q%8==0:put(M,acorde([n+(12 if alto and c%2 else 0) for n in ch],1,.011 if cal else .021,700 if cal else 2300 if alto else 1700),t)
    if not cal:
        if q%4==0:put(M,kick(),t,.68)
        if q%8==4:put(M,snare(),t,.24);put(M,clap(),t,.1)
        if q%4==2 or q in(7,15):put(M,bajo(ch[0]-24),t,.36)
        put(M,shk(),t,.13 if q%4==2 else .055);put(M,pluck((ch+[ch[0]+12])[MEL[q]]+12),t,.075 if alto else .055)
    elif q%4==0:put(M,bajo(ch[0]-24,.4),t,.2)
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
def latido(t):put(F,np.sin(2*np.pi*(44*tt(.25)))*np.exp(-14*tt(.25)),t,1.1);put(F,np.sin(2*np.pi*(40*tt(.25)))*np.exp(-14*tt(.25)),t+.22,.8)
def bajada(t,d=.9):x=tt(d);put(F,np.sin(2*np.pi*(520*x-230*x*x))*np.exp(-2.2*x),t,.16)
def caida(t,d=.5):x=tt(d);put(F,np.sin(2*np.pi*(1500*x-1100*x*x/d))*np.minimum(1,x/.05)*np.minimum(1,(d-x)/.05),t-d,.07)
def munch():x=tt(.11);return fil(rng.normal(size=len(x)),1500)*np.exp(-35*x)
def campana(t,v=.2):x=tt(1.8);put(F,sum(a*np.sin(2*np.pi*392*k*x)*np.exp(-e*x) for k,a,e in((1,1,2),(2.01,.6,3),(2.76,.5,4),(5.4,.2,7))),t,v)
def gruñido(t,d=.7):x=tt(d);put(F,fil(np.tanh(4*np.sin(2*np.pi*(62*x+6*np.sin(2*np.pi*13*x)/13))),700)*np.sin(np.pi*x/d),t,.32)
def cohete(t):caida(t+.0,.35);put(F,fil(rng.normal(size=int(.6*SR)),1400)*np.exp(-9*tt(.6)),t,.45);put(F,fil(rng.normal(size=int(.9*SR)),5000,'high')*np.exp(-4*tt(.9))*(rng.random(int(.9*SR))>.93),t+.1,.6)
CORT=[A('maleta')-.1,TCA,A('metas')-.1,w('metas','ponte')-.1,A('gente')-.1,A('dentro')-.1,w('miedo','y')-.1,w('decreto','la')-.1,A('comenta')-.12,A('tips')-.12,w('tips','uno')-.1,w('tips','dos')-.1,w('tips','y')-.05,A('sumiago')-.12,A('cta')-.12,w('cta','comienza')-.1]
for k,t in enumerate(CORT):put(F,whoosh(.5),t-.34,.85);put(F,riser(.45),t-.45,.09);impacto(t,.42);put(F,ding([1318,1568,1175,1397][k%4]),t+.06,.09)
# 2027 y fuegos
put(F,riser(.9),.14-.9,.3);caida(.14,.8);impacto(.14,1.5);aplauso(.3,2.2,.13);q=w('gancho','2027!')-.05;impacto(q,.9);magia(q,.1)
for t in(.7,1.6,2.1,2.6,3.3,4.2):cohete(t)
# reloj y uvas
q=w('gancho','seguro')-.35;put(F,whoosh(.5),q-.2,.8)
for k in range(8):put(F,tic(2600 if k%2 else 1900),q+.1+k*.22,.8)
campana(w('gancho','diciembre')-.05);n0=w('gancho','comiste')-1.1
for k in range(12):put(F,pop(),n0+k*.15,.6);put(F,munch(),n0+k*.15+.2,.9);put(F,tono(hz(72+k),.14,14),n0+k*.15,.11)
# maleta
TES=w('maleta','esquina')-.25
for t in np.arange(A('maleta')-.1,TES,.21):put(F,paso(),t,1)
x=tt(TES-A('maleta')+.2);put(F,fil(rng.normal(size=len(x)),500)*(.6+.4*np.sign(np.sin(2*np.pi*11*x)))*np.minimum(1,(x[-1]-x)/.1),A('maleta')-.1,.14)
x=tt(.45);put(F,np.sin(2*np.pi*(1900*x-700*x*x)+2*np.sin(2*np.pi*70*x))*np.sin(np.pi*x/.45),TES,.07);put(F,mal(),w('maleta','casa')+.05,.16)
# rueda
bajada(TIG,1.1)
for t in np.arange(TIG+.1,TCA-.1,.24):put(F,paso(),t,.8);x=tt(.12);put(F,np.sin(2*np.pi*(950+250*np.sin(2*np.pi*4*x))*x)*np.sin(np.pi*x/.12),t+.05,.035)
put(F,mal(),w('igual','2026')+.25,.15)
q=w('cambia','no')-.1;sello(q);put(F,mal(),q,.16);q=w('cambia','tú')-.05;put(F,riser(.5),q-.5,.25);impacto(q,1.2);magia(q,.12);aplauso(q,.7,.1)
for k in range(4):put(F,tic(1300),A('cambia')+3.2+k*.08,.8)
q=w('cambia','mentalidad')-.12;put(F,ding(1760),q,.3);put(F,ding(2093),q+.1,.2)
for k in range(12):put(F,pop(),A('metas')-.1+k*.05,.35)
for k,p in enumerate(('corto','mediano','largo')):q=w('metas',p)-.05;put(F,whoosh(.25),q-.25,.5);put(F,golpe(.3),q,.6);put(F,ding([1046,1318,1568][k]),q,.28)
magia(w('metas','largo')+.1);aplauso(w('metas','largo')+.1,.6,.1)
for k in range(4):put(F,golpe(.3),w('gente','personas')+.2+k*.16,.6);put(F,pop(),w('gente','personas')+.2+k*.16,.5)
put(F,ding(1568),w('gente','sumen')-.25,.28)
for k in range(18):put(F,pop(),w('gente','multipliquen')-.1+k*.035,.45)
aplauso(w('gente','multipliquen'),.9,.12)
put(F,ding(1760),w('dentro','pensar')-.1,.2)
for t in np.arange(w('dentro','caminar')-.3,w('dentro','vestirte')-.3,.33):put(F,golpe(.16),t,.55);put(F,tic(1500),t,.8)
for k in range(3):q=w('dentro','vestirte')-.25+k*.3;put(F,whoosh(.28),q-.06,.9);put(F,laser(),q,.06)
q=w('dentro','vestirte')+.4;magia(q,.09)
for k in range(3):put(F,tic(3000),q+k*.14,1)
gruñido(TMI-.05,1);latido(TMI+.1);latido(TMI+.6);put(F,whoosh(.3),TPU-.3,1);impacto(TPU,1.5);put(F,clap(),TPU,.8);magia(TPU+.1,.08);aplauso(TPU+.1,.6,.1)
q=w('miedo','soluciones')-.15;put(F,whoosh(.4),q-.05,1);put(F,ding(1318),q+.3,.28);put(F,ding(1760),q+.42,.22);q=w('miedo','no')+.15;put(F,golpe(.4),q,1);caida(q+.6,.6)
bajada(TDC,.8);latido(TDC+.1);latido(TDC+.75);put(F,riser(TNA-TDC),TDC,.5);impacto(TNA,1.6);magia(TNA,.14);magia(TNA+.35,.1);aplauso(TNA+.2,1.8,.1)
x=tt(3);put(F,sum(np.sin(2*np.pi*hz(n)*x) for n in(69,72,76,81))*np.sin(np.pi*x/3),TNA,.03)
q=w('decreto','deseas')+.25;put(F,ding(2093),q,.35);magia(q,.1);put(F,golpe(.3),q,.5)
q=w('comenta','like')-.15;sello(q);put(F,ding(1568),q,.25)
for k in range(8):put(F,pop(),q+.15+k*.13,.35)
q=w('comenta','lo')-.25
for k in range(11):put(F,tic(2200+300*(k%3)),q+k*.085,.9)
put(F,ding(1760),q+1.1,.35);put(F,whoosh(.25),q+.95,.6);aplauso(q+1.1,.5,.1)
for k in range(3):put(F,golpe(.3),w('tips','tips')+.15+k*.12,.7);put(F,ding([1046,1318,1568][k]),w('tips','tips')+.15+k*.12,.16)
q=w('tips','millonarios')-.1
for k in range(16):put(F,moneda(),q+k*.08+rng.uniform(0,.03),.1)
q=w('tips','grande')-.25;x=tt(.6);put(F,np.sin(2*np.pi*(180*x+420*x*x))*np.sin(np.pi*x/.6),q,.16);put(F,golpe(.9),q+.5,1)
q=w('tips','dos');put(F,fil(rng.normal(size=int(.8*SR)),220)*np.exp(-4*tt(.8)),q-.05,1);q=w('tips','positivo')-.2;magia(q,.12);put(F,ding(1568),q,.2)
bajada(w('tips','resuelve'),.6);q=w('tips','producto')-.15;put(F,whoosh(.4),q,.8);put(F,ding(1568),q+.4,.28)
for k in range(12):put(F,moneda(),q+.45+k*.1,.1)
put(F,pop(),w('tips','servicio')-.15,.8);aplauso(q+.5,.8,.08)
q=w('sumiago','sumiago')-.14;put(F,riser(.5),q-.5,.3);impacto(q,1.1);q=w('sumiago','nuestra')-.08;impacto(q,.7);magia(q,.13);aplauso(q,1.1,.11);put(F,whoosh(.6),w('sumiago','negocios')-.2,.9)
for k in range(10):put(F,pop(),w('sumiago','negocios')+.05+k*.05,.4)
q=w('sumiago','número')-.1;put(F,golpe(.5),q+.2,1);q=w('sumiago','uno');impacto(q,1.2);put(F,sum(tono(hz(n),.9,3,(1,.6,.45,.3)) for n in(72,76,79,84)),q,.13);aplauso(q,1,.14)
for k in range(3):q=w('cta','enlace')+k*.63;put(F,tic(1200),q,1);put(F,ding(1318),q,.1)
q=w('cta','regístrate')+.25;put(F,tic(1200),q,1);put(F,ding(1568),q+.05,.3);put(F,ding(2093),q+.17,.25)
for k in range(4):q=w('cta','comienza')-.05+k*.13;put(F,whoosh(.2),q,.6);put(F,tono(hz([72,76,79,84][k]),.5,6),q+.1,.16)
magia(w('cta','membresías')-.1,.08)
for k in range(9):put(F,tic(2600 if k%2 else 1900),TLP+k*.25,.8)
q=w('loop','mañana')+.35;put(F,fil(rng.normal(size=int(.3*SR)),2500,'high')*np.exp(-9*tt(.3)),q,.45);put(F,whoosh(.5),q,.9);put(F,riser(.6),THO-.6,.3);impacto(THO,1.5);put(F,tic(900),THO,1);aplauso(THO,.5,.1);cohete(w('loop','porque')+.15)
# mezcla: la música y los efectos bajan un poco cuando habla la locutora
V=wavfile.read('voz.wav')[1].astype(float);en=np.sqrt(fil(V**2,4).clip(0));du=1-.42*np.clip(en/.06,0,1);dn=1-.2*np.clip(en/.06,0,1)
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);niv=lambda x,d:x*10**((d-rms(x))/20)
# el nombre de la marca se oye limpio: todo baja mientras lo dice
x=E0=np.arange(N)/SR;a0=w('sumiago','sumiago');z0=[q for q in L['sumiago']['w'] if NN(q[0])=='sumiago'][0][2];lim=1-.8*np.clip(np.minimum((x-a0+.12)/.08,(z0+.05-x)/.12),0,1);du=du*lim;dn=dn*lim
V=niv(V,-19);M=np.tanh(niv(M,-24)*1.1);F=np.tanh(niv(F,-25)*1.2)
E=tt(D)
izq=np.roll(M,int(.011*SR))*.35+M*.75;der=np.roll(M,-int(.013*SR))*.35+M*.75;eco=np.roll(F,int(.19*SR))*.16
X=np.stack([V+izq*du+F*dn+eco,V+der*du+F*dn+np.roll(eco,int(.09*SR))],1);print('pico',abs(X).max(),'voz',rms(V),'música',rms(M*du),'efectos',rms(F*dn))
X=np.tanh(X/abs(X).max()*1.35)*.92;wavfile.write('mix.wav',SR,(X*32767).astype(np.int16))
