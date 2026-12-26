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
# un color de acordes por idea, para que cinco minutos no suenen iguales
AC=dict(ale=[[60,64,67],[55,59,62],[57,60,64],[53,57,60]],sol=[[55,59,62],[62,66,69],[52,55,59],[60,64,67]],fa=[[53,57,60],[60,64,67],[62,65,69],[58,62,65]],men=[[57,60,64],[53,57,60],[60,64,67],[55,59,62]])
r2=lambda x:round(x/2)*2
TR=[('gancho','men'),('toca','ale'),('rest','sol'),('qr','ale'),('like','fa'),('perso','ale'),('promo','sol'),('cta','ale')]
for n_,(c,q) in enumerate(TR):
    x=0 if n_==0 else r2(A(c));y=D if n_==len(TR)-1 else r2(A(TR[n_+1][0]))
    if y>x:triste(x,y) if q=='T' else ritmo(x,y,AC[q],24 if n_%3 else 12)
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
for q,c in enumerate(L):
    if q:put(F,whoosh(.45),A(c)-.4,.36)
put(F,whoosh(.6),D-.5,.6)
PO=lambda c,ps,v=.42:[put(F,pop(),w(c,p)-.18,v) for p in ps]
MO=lambda t,n=8:[put(F,moneda(),t+k*.09,.09) for k in range(n)]
TE=lambda t,n,d=.07:[put(F,tic(),t+k*d,.32) for k in range(n)]
CL=lambda t:(put(F,tic(1200),t,.8),put(F,ding(1568),t+.03,.18))
NF=lambda t:(put(F,tono(1318,.12,14),t,.22),put(F,tono(1760,.2,10),t+.11,.24))
for k in range(4):put(F,pop(),.05+k*.12,.25)
for k in range(6):put(F,pop(),w('gancho','y')+.1+k*.13,.3)
borra(w('gancho','busque')-.2)
NF(w('toca','acerca')+.12);camp(w('toca','acerca')+.25,.08);PO('toca',['instagram','tiktok','whatsapp'])
put(F,mal(),w('qr','lee'),.12);put(F,whoosh(.4),w('qr','escanea')-.2,.5)
for k in(.35,.75,1.15):put(F,tono(2100,.07,30),w('qr','escanea')+k,.13)
NF(w('qr','qr')+.45)
for c in('salon','gym','maps'):put(F,golpe(.4),A(c),.35);NF(A(c)+.62);[put(F,pop(),A(c)+1.05+k*.13,.28) for k in range(4)]
CL(A('salon')+1.9);CL(A('salon')+2.55)
[put(F,ding(1175+k*120),w('maps','reseña')-.15+k*.13,.12) for k in range(5)]
NF(w('rest','acerca')+.18);put(F,whoosh(.8),w('rest','portada')-.55,.8);put(F,fil(rng.normal(size=int(.6*SR)),500)*np.sin(np.pi*tt(.6)/.6),w('rest','portada')-.5,.6);camp(w('rest','portada')-.1,.08)
PO('rest',['mesa','menú']);CL(w('rest','mesa'));CL(w('rest','elige')-.2);CL(w('rest','elige')+.08);put(F,tic(1200),w('rest','envía')-.05,.9);put(F,whoosh(.7),w('rest','envía'),.8)
t0=w('rest','pedido')-.35;[put(F,tono(f,.35,7),t0+.35+k*.16,.26) for k,f in enumerate((1568,2093,1568,2093))];put(F,golpe(.5),t0,.4);[put(F,pop(),t0+.6+k*.18,.35) for k in range(3)]
k0=w('like','like');put(F,tic(1200),k0-.02,.6);put(F,ding(1568),k0+.02,.3);[put(F,pop(),k0+.1+k*.1,.2) for k in range(12)];put(F,pop(),w('like','seguimos')-.05,.5)
PO('perso',['logo']);[put(F,pop(),w('perso','colores')-.15+k*.28,.4) for k in range(4)];TE(w('perso','software')-.1,14,.055);put(F,ding(1760),w('perso','software')+1.8,.25);PO('perso',['tú','sabes'])
[put(F,pop(),w('promo','seis')-.5+k*.1,.38) for k in range(6)];put(F,golpe(),w('promo','una')-.35,.6);camp(w('promo','una')-.3,.13);put(F,whoosh(.5),w('promo','portada')-.9,.5);camp(w('promo','portada')-.4,.1)
for p in('restaurante','salón','uñas','gimnasio','cualquier'):put(F,whoosh(.25),w('cta',p)-.45,.45);put(F,pop(),w('cta',p)-.22,.5);put(F,ding(1318),w('cta',p)-.1,.1)
put(F,pop(),w('cta','contacta')-.3,.5);TE(w('cta','usuario')-.1,16,.06);put(F,ding(1568),w('cta','usuario')+1.1,.2)
put(F,golpe(.5),w('cta','dale')-.3,.45);[put(F,tic(1600),k,.35) for k in np.arange(w('cta','clic'),w('cta','crea')-.4,.45)]
put(F,golpe(),w('cta','crea')-.3,.6);camp(w('cta','crea')-.25,.13)
t0=A('loop')-.7;put(F,golpe(),t0,.6);camp(t0,.12)
V=wavfile.read('voz.wav')[1].astype(float);V=np.pad(V,(0,max(0,N-len(V))))[:N]
env=np.convolve(np.abs(V),np.ones(8820)/8820,'same');duck=1-.5*np.minimum(1,env/.035)
M=fil(M,6500);fin=1;m=M/np.percentile(np.abs(M),99.9)*.15;X=V+m*duck*fin+F*.4*fin
X=np.tanh(X*1.5)/1.5;wavfile.write('mix.wav',SR,(X/np.abs(X).max()*.92*32767).astype(np.int16))
r=lambda y:round(20*np.log10(np.sqrt((y**2).mean())+1e-9),1);print('voz',r(V),'música',r(m*duck),'efectos',r(F*.4))
