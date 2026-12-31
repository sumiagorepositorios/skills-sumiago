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
GV=A('giro')-.15;DS=w('giro','despierta')-.12;CI=A('cierre')-.18;PU=w('cierre','puede')-.15;LO=A('loop')-.18
# parte triste: piano suave y colchón en la menor; da la vuelta para que el bucle no se corte
def piano(n,d=2.6):x=tt(d);f=hz(n);return (np.sin(2*np.pi*f*x)+.45*np.sin(4*np.pi*f*x)*np.exp(-2*x)+.2*np.sin(6*np.pi*f*x)*np.exp(-4*x))*np.exp(-1.7*x)*np.minimum(1,x/.004)*np.minimum(1,(d-x)/.2)
def colchon(ch,d,v):x=tt(d);e=np.sin(np.pi*np.clip(x/d,0,1))**.6;return fil(sum(saw(hz(n)*q,d) for n in ch for q in(1,1.005)),900)*e*v
TRI=[[57,60,64],[53,57,60],[48,55,64],[55,59,62]]
def triste(a,b,des=0):
    t=a;c=des
    while t<b-.6:
        ch=TRI[c%4];d=min(3.4,b-t+.7);put(M,colchon([n for n in ch],d,.03),t)
        for q,n in enumerate((ch[0]-12,ch[0]+12,ch[1]+12,ch[2]+12,ch[1]+12,ch[2]+12)):
            if t+q*.5<b-.15:put(M,piano(n),t+q*.5,.3 if q==0 else .17)
        t+=3;c+=1
def baile(a,b,des=0):
    PRG=[[60,64,67],[55,59,62],[57,60,64],[53,57,60]];MEL=[0,2,1,2,0,2,1,3,0,2,1,2,3,2,1,2];n16=int((b-a)/.125)
    for s in range(n16):
        t=a+s*.125;c=s//16+des;q=s%16;ch=PRG[c%4]
        if q==0:put(M,acorde([m+(12 if c%8>3 else 0) for m in ch],min(2,b-t),.02,1500+900*(c%8)/7),t)
        if q%4==0:put(M,kick(),t,.62)
        if q%8==4:put(M,snare(),t,.2)
        if q%4==2:put(M,bajo(ch[0]-24),t,.34)
        put(M,shk(),t,.12 if q%4==2 else .05);put(M,pluck((ch+[ch[0]+12])[MEL[(q+c)%16]]+12),t,.06)
triste(0,DS,0);baile(DS,CI);triste(CI,PU,1);baile(PU,LO,2);triste(LO,D,3)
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
def tictac(a,b):
    for q,t in enumerate(np.arange(np.ceil(a*2)/2,b,.5)):put(F,tic(2600 if q%2 else 1900),t,.55)
def bajada(t,d=.9):x=tt(d);put(F,np.sin(2*np.pi*(520*x-230*x*x))*np.exp(-2.2*x),t,.16)
tictac(0,A('dolor')+2);tictac(A('vida'),DS-.6);tictac(CI,PU);tictac(LO,D)
for k in np.arange(A('dolor'),A('vida')+4,1.0):latido(k)
put(F,whoosh(.6),1.2,.5);x=tt(.7);put(F,fil(rng.normal(size=len(x)),1800,'high')*np.exp(-5*x),1.25,.25)
for p in('una','dos'):put(F,golpe(.5),w('dolor',p)-.05,.5)
for k in range(9):put(F,whoosh(.18),w('dolor','deslizas')-.05+k*.22,.35);put(F,pop(),w('dolor','deslizas')+k*.22,.25)
put(F,whoosh(.5),w('dolor','levantas')-.1,.7);bajada(w('dolor','cabeza')-.1)
for k in(0,.29,.57):put(F,ding(1046 if k<.2 else 880 if k<.4 else 698),w('dolor','tus')-.12+k,.22)
bajada(w('dolor','sueños')-.3,1.2);bajada(w('vida','no')-.15,1.3);put(F,golpe(.9),w('vida','no')-.05,.9)
x=tt(3.4);put(F,fil(rng.normal(size=len(x)),5200,'high')*.5*np.minimum(1,(3.4-x)/.3),A('vida'),.09)
put(F,riser(DS-GV),GV,.4);put(F,riser(.7),DS-.7,.3)
impacto(DS,1.4);magia(DS+.05,.12,9);aplauso(DS+.3,2.2,.12);put(F,whoosh(.9),DS,1)
for k in range(24):put(F,pop(),DS+.15+k*.05,.35)
q=w('giro','sumiago')-.15;impacto(q,.9);magia(q);put(F,whoosh(.6),w('giro','llegó')-.4,.8);aplauso(w('giro','llegó'),1.5,.09)
for c in('t1','t2','t3','like','t4','t5','t6','t7','t8','cta'):t=A(c)-.12;put(F,whoosh(.5),t-.36,.85);put(F,riser(.5),t-.5,.1);impacto(t,.55);put(F,ding(1318),t+.1,.12)
for c,ps in(('t1',('menú','citas','whatsapp')),('t2',('vende','marketplace','clasificados')),('t4',('tareas','diarias','videos','publicar'))):
    for i,p in enumerate(ps):put(F,pop(),w(c,p)-.08,.7);put(F,tono(hz([79,83,86,91][i]),.45,7),w(c,p)-.03,.13)
for k in range(5):put(F,pop(),A('t3')+k*.3,.35)
q=w('t3','gana')-.1;magia(q,.07,6)
for k in range(18):put(F,moneda(),q+.1+k*.11+rng.uniform(0,.04),.1)
q=w('like','dale')-.1;sello(q);put(F,ding(1568),q,.25);q=w('like','like');magia(q);aplauso(q,.8,.1)
for k in range(3):sello(A('t5')+.2+k*.13)
q=w('t5','tarjeta')-.1;nfc(q);nfc(q+.45);magia(q+.35,.08)
q=w('t6','empléate')-.15;put(F,tic(1300),q,1);put(F,ding(1568),q+.03,.22);aplauso(q+.1,.9,.09)
for k in range(8):put(F,laser(),A('t7')+k*.18,.05)
q=w('t7','audios')-.3;put(F,whoosh(.4),q-.2,.8)
for k in range(9):put(F,tono(hz(72+[0,4,7,12,7,4,0,4,7][k]),.2,12),q+.15+k*.11,.1)
magia(A('t8')+.1);aplauso(w('t8','marketing')-.2,.9,.1)
bajada(CI,1);put(F,riser(.6),PU-.6,.25);impacto(PU,1)
q0=PU+.15;q1=w('cierre','futuro')+.15
for k in range(6):put(F,paso(),q0+(q1-q0)*k/5.2+.2,1);put(F,tono(hz([72,74,76,79,81,84][k]),.4,8),q0+(q1-q0)*k/5.2+.2,.14)
q=w('cierre','futuro');impacto(q,.9);magia(q+.1);aplauso(q+.1,1,.12)
for k in range(3):put(F,tic(1200),w('cta','clic')+k*.63,1);put(F,ding(1318),w('cta','clic')+k*.63,.12)
magia(w('cta','comenzar')-.15,.08)
bajada(LO,1.1);x=tt(.9);put(F,np.sin(2*np.pi*70*x)*np.minimum(1,x/.1)*np.minimum(1,(.9-x)/.1)*(1+.4*np.sin(2*np.pi*23*x)),LO,.2);put(F,golpe(.8),LO+.93,1);put(F,whoosh(.5),D-.75,.5)
# mezcla: la música y los efectos bajan un poco cuando habla la locutora
V=wavfile.read('voz.wav')[1].astype(float);en=np.sqrt(fil(V**2,4).clip(0));du=1-.42*np.clip(en/.06,0,1);dn=1-.2*np.clip(en/.06,0,1)
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);niv=lambda x,d:x*10**((d-rms(x))/20)
V=niv(V,-19);M=np.tanh(niv(M,-24)*1.1);F=np.tanh(niv(F,-25)*1.2)
E=tt(D)
izq=np.roll(M,int(.011*SR))*.35+M*.75;der=np.roll(M,-int(.013*SR))*.35+M*.75;eco=np.roll(F,int(.19*SR))*.16
X=np.stack([V+izq*du+F*dn+eco,V+der*du+F*dn+np.roll(eco,int(.09*SR))],1);print('pico',abs(X).max(),'voz',rms(V),'música',rms(M*du),'efectos',rms(F*dn))
X=np.tanh(X/abs(X).max()*1.35)*.92;wavfile.write('mix.wav',SR,(X*32767).astype(np.int16))
