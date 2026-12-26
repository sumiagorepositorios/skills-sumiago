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
TR=[('g1','sol'),('g2','T'),('g3','men'),('h1','T'),('h3','ale'),('i1','men'),('i1d','ale'),('i2','fa'),('i3','sol'),('i4','men'),('i4d','ale'),('i5','fa'),('i6','sol'),('i7','ale'),('i7b','T'),('i7c','ale'),('r1','sol'),('f1','T'),('f2','ale'),('cta','sol')]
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
for c in('i1','i2','i3','i4','i5','i6','i7'):put(F,golpe(.8),A(c)-.05,.5);put(F,ding(1318),A(c),.2);put(F,ding(1568),A(c)+.18,.14)
put(F,whoosh(.6),D-.5,.6)
PO=lambda c,ps,v=.42:[put(F,pop(),w(c,p)-.18,v) for p in ps]
MO=lambda t,n=8:[put(F,moneda(),t+k*.09,.09) for k in range(n)]
TE=lambda t,n,d=.07:[put(F,tic(),t+k*d,.32) for k in range(n)]
CL=lambda t:(put(F,tic(1200),t,.8),put(F,ding(1568),t+.03,.18))
PO('g1',['misma','precio']);put(F,mal(),w('g2','cerró'),.2)
for k in range(5):put(F,ding(1568),w('g2','otra')+.2+k*.42,.1)
borra(w('g3','suerte')+.05);borra(w('g3','dinero')+.05);put(F,golpe(),w('g3','siete')-.1,.7);camp(w('g3','siete'),.12)
for k in range(7):put(F,pop(),A('g4')+k*.06,.28)
put(F,ding(1175),w('g4','cuatro'),.2);put(F,ding(1568),w('g4','siete'),.25)
for k in range(8):put(F,tono(1800,.09,20),w('h1','cinco')-.35+k*.1,.1)
for k in np.arange(w('h1','espera'),Z('h1'),.5):put(F,tic(1500),k,.4)
PO('h2',['pase','pregunte','compre'])
for k in np.arange(A('h2'),Z('h2'),.5):put(F,tic(1500),k,.35)
camp(w('h3','rosa'),.08)
for k in range(6):put(F,pop(),w('h3','sale')+.05+k*.22,.3)
borra(w('i1','existes'));TE(w('i1b','buscaste')-.2,16);PO('i1c',['busca','apareces']);CL(w('i1c','compra'))
PO('i1d',['foto','menú','whatsapp','ubicación']);camp(w('i1d','enlace'))
PO('i1e',['noche','domingos']);[put(F,tono(hz(m),.5,6),w('i1e','navidad')+k*.14,.1) for k,m in enumerate((88,88,88,88,88,88,88,91,84,86,88))]
PO('i2',['compra','ojos']);PO('i2b',['papel','tajada','chocolate']);put(F,whoosh(.8),w('i2b','velas')+.1,.7);camp(w('i2b','velas')+.4,.07)
put(F,mal(),w('i2c','lee'),.14);camp(w('i2c','antoja')-.2);borra(w('i2d','cara')+.05);PO('i2d',['luz','fondo'])
for c,p in(('i2d','teléfono'),('i6c','foto')):put(F,tic(1200),w(c,p)+.2,.9);put(F,tic(2600),w(c,p)+.28,.7)
PO('i2e',['tamaño','sabor','precio']);put(F,ding(1046),w('i2e','duda'),.15);camp(w('i2e','cliente'),.08)
put(F,fil(rng.normal(size=int(2.6*SR)),700)*np.sin(np.pi*tt(2.6)/2.6),w('i3b','desierto')-1.4,.5);put(F,mal(),w('i3b','rinden'),.18);PO('i3b',['tres'])
for a_,b_ in((A('i3'),Z('i3')),(A('i3c'),Z('i3c')),(A('i4')+1.5,Z('i4'))):
    n=int((b_-a_)*SR);put(F,fil(fil(rng.normal(size=n),900),250,'high')*(.6+.4*np.sin(2*np.pi*2.3*np.arange(n)/SR))*np.minimum(1,np.minimum(np.arange(n),np.arange(n)[::-1])/(.3*SR)),a_,.45)
PO('i3d',['gratis','torta','carro','casa','servicio']);PO('i3e',['categoría','fotos','precio']);camp(w('i3e','listo'),.12)
PO('i4b',['manos','teléfono','veinticuatro'])
for k in range(20):put(F,pop(),w('i4c','veinte')-.2+k*.05,.2)
put(F,golpe(),w('i4c','dropshipping')-.2,.6);camp(w('i4c','dropshipping')-.1);CL(w('i4d','casilla')-.3);MO(w('i4d','comisión')-.2);PO('i4d',['comprador'])
borra(w('i4e','hornear')-.1);put(F,whoosh(.7),w('i4e','compartió'),.5);PO('i4e',['tía']);CL(w('i4e','compró'));MO(w('i4e','vendió'));MO(w('i4e','ganó'),10)
put(F,golpe(.4),A('i4f')+w('i4f','él')*0+w('i4f','él')-A('i4f')+.5,.5);camp(w('i4f','él')+.55)
k0=w('like','like');put(F,tic(1200),k0-.02,.6);put(F,ding(1568),k0+.02,.3);[put(F,pop(),k0+.1+k*.1,.2) for k in range(12)];put(F,pop(),w('like','seguimos')-.05,.5)
MO(w('i5b','pagó'),5);put(F,mal(),w('i5b','vacía'),.18)
for k in range(8):put(F,pop(),w('i5c','solo')+k*.13,.26)
PO('i5d',['quién','problema','elegiría']);TE(w('i5e','escribir')-.3,20,.075);PO('i5e',['diseñar']);[put(F,pop(),w('i5e','planear')-.3+k*.08,.25) for k in range(7)]
put(F,mal(),w('i5f','ojo'),.2);camp(w('i5f','horno'),.07);borra(w('i5f','mala')+.1);[put(F,tono(hz(72+k*3),.5,7),w('i5g','cursos')-.25+k*.16,.12) for k in range(5)];camp(w('i5g','paso'),.09)
for k in range(14):put(F,tic(1900),A('i6')+.45+k*.17,.35)
borra(w('i6b','balde')+.2)
for k in np.arange(A('i6b')+.2,Z('i6b'),.36):put(F,tono(900+rng.uniform(-90,90),.12,30),k,.14)
PO('i6c',['lunes','martes','miércoles','jueves']);[put(F,pop(),w('i6d','diez')-.35+k*.09,.25) for k in range(10)];put(F,mal(),w('i6d','desapareció'),.18)
for k in range(24):put(F,tic(1900),w('i6d','rosa')+.1+k*.128,.28)
camp(w('i6d','seis',1) if 0 else w('i6d','durante')+.4,.08);put(F,mal(),w('i6e','venta'),.14);camp(w('i6e','siguiente'),.08);CL(w('i6e','publicar'))
for p in('abres','descargas','publicas'):CL(w('i6f',p))
[put(F,pop(),w('i7','solo')-1.2+k*.22,.35) for k in range(4)];[put(F,golpe(.3),w('i7b','error')-.05+k*.16,.45) for k in range(4)];[put(F,pop(),w('i7b','duda')+k*.13,.25) for k in range(7)]
for k in np.arange(A('i7c'),A('i7c')+1.8,.28):put(F,paso(),k,.5)
put(F,ding(1760),w('i7c','avisa')-.1,.3);PO('i7d',['fotógrafo','repartidor','señora']);camp(w('i7d','hoy'),.09)
put(F,golpe(),w('i7e','sumiago')-.1,.6);camp(w('i7e','sumiago'),.12);PO('i7e',['aprendemos','ayudamos','crecemos'])
for c,ps in(('r1',['uno','dos','tres']),('r2',['cuatro','cinco','seis','siete'])):
    for p in ps:put(F,whoosh(.25),w(c,p)-.15,.5);put(F,ding(1318),w(c,p)+.05,.16)
borra(w('f1','garantiza')+.2)
for k in np.arange(w('f1','quedarte'),Z('f1'),.5):put(F,tic(1500),k,.4)
for k in range(3):put(F,golpe(.25),w('f2','tocó')-.05+k*.18,.9)
[put(F,pop(),w('f2','enseñó')-.2+k*.1,.3) for k in range(7)];put(F,golpe(),w('f2','abrir')-.1,.6);camp(w('f2','abrir')-.05,.13)
s=w('cta','sumiago');TE(s-.25,7,.08);CL(s+.45);PO('cta',['información','visita']);[put(F,tic(1600),k,.35) for k in np.arange(w('cta','visita')+.2,Z('cta'),.45)]
PO('cta2',['cocina','vende','crea']);put(F,whoosh(.8),A('cta2')+.2,.5)
t0=A('loop')-.45;put(F,golpe(),t0,.6);camp(t0,.13)
V=wavfile.read('voz.wav')[1].astype(float);V=np.pad(V,(0,max(0,N-len(V))))[:N]
env=np.convolve(np.abs(V),np.ones(8820)/8820,'same');duck=1-.5*np.minimum(1,env/.035)
M=fil(M,6500);fin=1;m=M/np.percentile(np.abs(M),99.9)*.15;X=V+m*duck*fin+F*.4*fin
X=np.tanh(X*1.5)/1.5;wavfile.write('mix.wav',SR,(X/np.abs(X).max()*.92*32767).astype(np.int16))
r=lambda y:round(20*np.log10(np.sqrt((y**2).mean())+1e-9),1);print('voz',r(V),'música',r(m*duck),'efectos',r(F*.4))
