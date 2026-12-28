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
s1=r2(A('escalera'));s2=r2(A('venta'))
ritmo(0,s1,CON,24);ritmo(s1,s2,ALE,24);ritmo(s2,D,CON,24)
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
for c in('error','partes','escalera','cochera','techo','like','arriba','dudas','suma','venta','drop','uno','cta','comparte'):put(F,whoosh(.5),A(c)-.42,.4)
sube=lambda t,n=14,d=.055:[put(F,tono(hz(60+k),.18,14),t+k*d,.07) or put(F,tic(1300),t+k*d,.5) for k in range(n)]
put(F,golpe(.9),.05,.5);put(F,ding(1318),.1,.16)
for p in('diez','veinte'):
    for k in range(5):put(F,tic(2200),w('gancho',p)+k*.06,.3)
for k in range(3):put(F,pop(),w('gancho','tres')+k*.14,.5)
for k in range(10):put(F,moneda(),w('gancho','pagan')+k*.11,.1)
put(F,golpe(1),A('error')+.27,.9);put(F,mal(),w('error','nadie'),.08)
put(F,whoosh(.4),w('error','arriendas')-.6,.6)
for k in np.arange(w('error','inquilina')-.2,A('partes')-.3,.2):put(F,paso(),k,.6)
put(F,mu(.7),w('error','toalla')-.1,.16);put(F,boc(.12)*.6,w('error','sala')-.1,.12);put(F,boc(.12)*.6,w('error','sala')+.08,.12);put(F,pop(),w('error','toalla')-.3,.6)
for i,(p,n) in enumerate((('cinco',0),('diez',0),('cinco',1))):put(F,whoosh(.4),w('partes',p,n)-.25,.5);put(F,ding([1046,1318,1568][i]),w('partes',p,n),.2)
put(F,ding(1568),w('escalera','aquí'),.2);sube(w('escalera','una')-.1,16)
q=w('escalera','pancha');put(F,golpe(.7),q+.1,.6);put(F,pop(),q+.2,.5);camp(q+.35,.05)
for k in np.arange(q+.1,q+1.5,.17):put(F,paso(),k,.6)
put(F,mu(.5),q+1.7,.1)
for p in('dos','carros'):put(F,motor(.9),w('cochera',p)-.5,.4);put(F,golpe(.3),w('cochera',p)+.28,.3)
camp(w('cochera','derecha'),.07);put(F,pop(),w('cochera','jardín'),.4)
q=w('techo','quitemos');put(F,whoosh(.9),q-.1,1);put(F,whoosh(.9),q+.25,.9);put(F,golpe(.6),q,.4)
for i,p in enumerate(('sala','comedor','cocina','dos','baño','terraza','asador','huerto')):put(F,pop(),w('techo',p)-.1,.55);put(F,pop(),w('techo',p),.35);put(F,tono(hz(72+[0,2,4,5,7,9,11,12][i]),.4,8),w('techo',p)-.05,.09)
put(F,whoosh(.7),w('techo','fondo')-.6,.7);put(F,fil(rng.normal(size=int(.9*SR)),3500,'high')*np.exp(-3*tt(.9)),w('techo','asador')+.05,.1)
k0=w('like','like');put(F,tic(1200),k0-.12,.7);put(F,ding(1568),k0-.08,.3)
for k in range(12):put(F,pop(),k0+k*.08,.18)
put(F,whoosh(.8),A('arriba')+.15,.9)
for k in(0,.15):put(F,pop(),A('arriba')+.55+k,.5)
put(F,ding(1318),w('arriba','cuarenta'),.18)
for i,p in enumerate(('sala','baño','lavadero','cuarto')):put(F,pop(),w('arriba',p)-.08,.55);put(F,tono(hz(72+[0,4,7,12][i]),.4,8),w('arriba',p)-.05,.09)
put(F,whoosh(.7),A('dudas'),.7);put(F,ding(1046),w('dudas','cuartos'),.16);put(F,ding(1318),w('dudas','tuyos')-.2,.18)
put(F,golpe(.4),w('dudas','luz')-.1,.4);camp(w('dudas','ventanas')-.1,.1);camp(w('dudas','patio')-.1,.08)
for k in range(3):put(F,ding([1046,1318,1568][k]),w('suma','tres')+k*.14,.16)
put(F,golpe(.6),w('suma','uno'),.4);camp(w('suma','uno'),.12)
for i,p in enumerate(('vender','apartamento','terreno','finca','parcela','townhouse','moto','carro','artículos')):put(F,pop(),w('venta',p)-.1,.55);put(F,golpe(.3),w('venta',p)-.05,.35);put(F,tono(hz(72+[0,2,4,5,7,9,11,12,16][i]),.4,8),w('venta',p)-.05,.09)
for c,p in(('venta','clic'),('drop','dropshipping'),('cta','perfil')):put(F,tic(1200),w(c,p),.9);put(F,ding(1568),w(c,p)+.04,.28)
for k in range(4):put(F,pop(),w('venta','para')+.15+k*.12,.4)
q=w('drop','todo')-.15
for k in range(26):put(F,pop(),q+k*.045,.2)
for k in np.arange(q,A('uno')-.4,.25):put(F,paso(),k,.7)
n=int(3.4*SR);x=np.arange(n)/SR;jl=fil(fil(rng.normal(size=n),1500),500,'high')*(.6+.4*np.sin(2*np.pi*5.5*x)*np.sin(2*np.pi*3.1*x))*np.minimum(1,np.minimum(x/.3,x[::-1]/1.2))
put(F,jl,q+.2,.22);put(F,jl,A('uno')+.6,.3);q=w('uno','número');put(F,golpe(),q,.6);camp(q,.12);camp(q+.4,.08)
for p in('pases','no'):put(F,whoosh(.4),w('cta',p)-.1,.7)
put(F,mu(.6),w('cta','pases')+.3,.12)
for k in range(5):put(F,pop(),w('comparte','con')+k*.2,.5);put(F,ding(1046*2**(k/6)),w('comparte','con')+k*.2+.03,.1)
q=w('comparte','gratis');put(F,golpe(.8),q-.05,.5);camp(q,.12)
put(F,whoosh(.7),A('loop')-.45,.9);camp(A('loop')-.1,.08)
V=wavfile.read('voz.wav')[1].astype(float);V=np.pad(V,(0,max(0,N-len(V))))[:N]
env=np.convolve(np.abs(V),np.ones(8820)/8820,'same');duck=1-.5*np.minimum(1,env/.035)
M=fil(M,6500);fin=1;m=M/np.percentile(np.abs(M),99.9)*.15;X=V+m*duck*fin+F*.4*fin
X=np.tanh(X*1.5)/1.5;wavfile.write('mix.wav',SR,(X/np.abs(X).max()*.92*32767).astype(np.int16))
r=lambda y:round(20*np.log10(np.sqrt((y**2).mean())+1e-9),1);print('voz',r(V),'música',r(m*duck),'efectos',r(F*.4))
