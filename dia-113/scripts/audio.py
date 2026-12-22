import numpy as np,json,wave,re,unicodedata
from scipy.signal import butter,sosfilt
SR=44100;TL=json.load(open('tl.json'));T=TL['tot'];N=int(T*SR);L=TL['l'];rng=np.random.default_rng(3)
nz=lambda s:re.sub('[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
at=lambda i,w,k=0:[x['s'] for x in L[i]['w'] if nz(x['t'])==w][k]
voz=np.zeros(N);mus=np.zeros((N,2));fx=np.zeros((N,2))
for i,l in enumerate(L):
    w=wave.open(f'l{i}.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
    s=int(l['s']*SR);a=a[:N-s];voz[s:s+len(a)]+=a
def put(b,x,t,g=1,pan=0): # lo que pasa del final vuelve al inicio: asi el bucle no se corta
    s=int(round(t*SR))%N;x=x*g;c=np.stack([x*(1-max(0,pan)),x*(1+min(0,pan))],1)
    while len(c):
        z=min(len(c),N-s);b[s:s+z]+=c[:z];c=c[z:];s=0
t_=lambda d:np.arange(int(d*SR))/SR
f=lambda m:440*2**((m-69)/12)
lp=lambda x,c:sosfilt(butter(2,c,fs=SR,output='sos'),x);bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x);hp=lambda x,c:sosfilt(butter(2,c,'high',fs=SR,output='sos'),x)
# musica: 120 golpes exactos en 64 s (112.5 bpm)
B=60/112.5;q=t_(.5);kick=np.sin(2*np.pi*(48*q+22*(1-np.exp(-q*28))/2.8))*np.exp(-q*9);h=t_(.07);hat=hp(rng.normal(size=len(h)),7000)*np.exp(-h*70);c=t_(.2);clap=bp(rng.normal(size=len(c)),900,4200)*np.exp(-c*22)
def pluck(m,d=.5):
    t=t_(d);return sum(np.sin(2*np.pi*f(m)*k*t)/k**1.6 for k in(1,2,3))*np.exp(-t*7)
def pad(ms,d):
    t=t_(d);e=np.minimum(1,t/.25)*np.minimum(1,(d-t)/.3);x=sum(np.sin(2*np.pi*f(m)*t*r+i)+.3*np.sin(4*np.pi*f(m)*t*r) for i,m in enumerate(ms) for r in(1,1.004));return lp(x,1600)*e
MAJ=[(57,60,64),(53,57,60),(60,64,67),(55,59,62)]
quiet=lambda t:at(0,'terminaron')<=t<at(1,'cambio') or at(3,'pero')<=t<at(4,'ahora') or at(9,'y')<=t<at(9,'escanea')
for i in range(120):
    t=i*B;bar=i//4;ch=MAJ[bar%4] if bar<28 else MAJ[bar%4+2]
    if i%4==0:put(mus,pad(ch,4*B+.25),t,.07)
    b=pluck(ch[0]-24,.42)
    if not quiet(t):
        put(mus,kick,t,.55)
        if i%2:put(mus,clap,t,.22)
        for k in(0,.5):put(mus,hat,t+k*B,.09 if k else .05,.2)
        put(mus,b,t,.32);put(mus,b,t+.5*B,.2)
        for k,m in enumerate((ch[0],ch[1],ch[2],ch[1])):put(mus,pluck(m+12,.35),t+k*B/4,.075,(-.35,.35)[k%2])
    elif i%2==0:put(mus,b,t,.25)
# efectos
def whoosh(d=.45,hi=4200):
    n=int(d*SR);x=rng.normal(size=n);e=np.sin(np.linspace(0,np.pi,n))**2;return (bp(x,350,hi)*.5+bp(x,1500,7000)*np.linspace(0,1,n)*.4)*e
def pop(m=76):
    t=t_(.13);return np.sin(2*np.pi*(f(m)*t+90*t*t*10))*np.exp(-t*32)
def thud():
    t=t_(.35);return np.sin(2*np.pi*(62*t+9*(1-np.exp(-t*25))))*np.exp(-t*13)+lp(rng.normal(size=len(t)),500)*np.exp(-t*30)*.6
def ding(m=84,d=.9):
    t=t_(d);return (np.sin(2*np.pi*f(m)*t)+.45*np.sin(2*np.pi*f(m)*2.76*t)*np.exp(-t*6))*np.exp(-t*5)
def coin():return np.concatenate([ding(83,.07),ding(88,.45)])
def buzz():
    t=t_(.38);return lp(np.sign(np.sin(2*np.pi*140*t))+np.sign(np.sin(2*np.pi*147*t)),900)*np.exp(-t*3)*.4
def tick():
    t=t_(.03);return hp(rng.normal(size=len(t)),2500)*np.exp(-t*150)
def riser(d):
    t=t_(d);return bp(rng.normal(size=len(t)),500,6000)*(t/d)**2.5*.6+np.sin(2*np.pi*(160*t+240*t*t/d))*(t/d)**2*.25
def knock(t0,n=3,g=.8,d=.17):
    for k in range(n):
        t=t_(.12);put(fx,(np.sin(2*np.pi*190*t)+.6*np.sin(2*np.pi*310*t)+.4*rng.normal(size=len(t))*np.exp(-t*90))*np.exp(-t*45),t0+k*d,g)
def stamp(t0):put(fx,whoosh(.2),t0-.16,.4);put(fx,thud(),t0+.12,1);put(fx,buzz(),t0+.14,.3)
def creak(t0):
    t=t_(.4);put(fx,lp(np.sign(np.sin(2*np.pi*(90*t+140*t*t))),1200)*np.sin(np.pi*t/.4)**2*.3,t0,.35);put(fx,whoosh(.4),t0,.4)
def slam(t0):put(fx,thud(),t0,1.2);t=t_(.25);put(fx,lp(rng.normal(size=len(t)),1800)*np.exp(-t*22),t0,.8)
def win(t0,g=.15):
    for k,m in enumerate((72,76,79,84,88)):put(fx,ding(m,1.1),t0+k*.055,g)
def tap(t0): # toque NFC
    put(fx,tick(),t0,1.2);put(fx,ding(88,.5),t0+.03,.2);put(fx,ding(93,.7),t0+.15,.2)
def aire(t0,n,d,g=.2):
    for k in range(n):put(fx,whoosh(.22,6500),t0+k*d,g,rng.uniform(-.7,.7))
aire(.5,9,.16,.28);put(fx,riser(.8),at(0,'terminaron')-.1,.4);aire(at(0,'terminaron')-.1,8,.1,.22);slam(at(0,'basura')+.05);put(fx,buzz(),at(0,'basura')+.08,.4)
for i in range(1,12):put(fx,whoosh(.5),L[i]['s']-.4,.45);put(fx,thud(),L[i]['s']-.02,.3)
win(at(1,'cambio'),.09)
for k in range(3):put(fx,pop(72+4*k),at(1,'sola')+k*.22,.5);put(fx,thud(),at(1,'sola')+k*.22+.1,.35)
tap(at(1,'telefono'));win(at(1,'aparece'),.13)
for k in range(4):put(fx,pop(74+3*k),at(1,'aparece')+.05+k*.12,.35)
for k in range(5):put(fx,tick(),at(2,'mira')+.1+k*.28,.6)
put(fx,tick(),at(2,'whatsapp')+.1,1.2);put(fx,ding(84,.6),at(2,'whatsapp')+.18,.22);put(fx,riser(.75),at(2,'restaurante')-.05,.4);put(fx,pop(80),at(2,'celular')-.1,.7);win(at(2,'celular')-.05)
win(at(3,'felices')-.2,.1)
for k in range(7):put(fx,tick(),at(3,'pero')-.05+k*.11,.8);put(fx,pop(66-k),at(3,'pero')-.05+k*.11,.2)
stamp(at(3,'nadie'));put(fx,pop(60),at(3,'numero'),.5)
for k in range(6):put(fx,tick(),at(4,'ahora')+k*.17,.6)
put(fx,whoosh(.7),at(4,'entrega'),.6);put(fx,pop(78),at(4,'tarjeta')+.1,.5);tap(at(4,'toque'));put(fx,pop(74),at(4,'cliente')-.1,.5);put(fx,tick(),at(4,'agendar'),1.1);put(fx,tick(),at(4,'cita')-.12,1.2);win(at(4,'cita')-.08)
put(fx,thud(),L[5]['s'],.4);put(fx,riser(.7),at(5,'dale')-.7,.35)
for k in range(10):put(fx,pop(74+2*k),at(5,'dale')+k*.08,.25,np.sin(k*2))
win(at(5,'like'));put(fx,riser(.9),at(5,'porque'),.35)
for k in range(6):put(fx,ding(78+2*k,.4),at(6,'carla')+.1+k*.08,.08)
for k in range(5):put(fx,ding(81,.18),at(6,'pedian')-.1+k*.33,.17);put(fx,pop(70+k),at(6,'pedian')-.1+k*.33,.35)
aire(at(6,'mandaba')-.1,6,.22,.45)
tap(at(7,'acerca')+.3);put(fx,pop(76),at(7,'clienta')-.1,.5)
for k in range(6):put(fx,pop(72+2*k),at(7,'ve')-.1+k*.09,.3)
put(fx,tick(),at(7,'comparte')-.12,1.2);aire(at(7,'comparte')-.05,4,.12,.4);win(at(7,'amigas')-.05,.13)
for k in range(4):put(fx,whoosh(.2,6000),at(8,'se')+k*.62,.3)
win(at(8,'sumiago'),.12)
for w,n in(('logo',72),('datos',84)):put(fx,pop(n),at(8,w)-.05,.7);put(fx,ding(n+4,.6),at(8,w),.16)
for k in range(4):put(fx,pop(74+3*k),at(8,'color')-.05+k*.17,.55)
n=int(.8*SR);t=np.arange(n)/SR;put(fx,lp(np.sign(np.sin(2*np.pi*(210+60*np.sign(np.sin(2*np.pi*9*t)))*t)),1500)*np.minimum(1,t/.05)*np.minimum(1,(.8-t)/.1)*.25+hp(rng.normal(size=n),3000)*.06,at(8,'imprimes')-.05,.6)
put(fx,whoosh(.4),at(8,'pegas')-.05,.5);put(fx,thud(),at(8,'pegas')+.38,1.1);put(fx,tick(),at(8,'pegas')+.38,1.2);put(fx,whoosh(.4),at(8,'chip')+.36,.5);win(at(8,'listo')-.05,.18);tap(at(8,'listo')+.1)
stamp(at(9,'no'));put(fx,whoosh(.4),at(9,'escanea')-.2,.5)
for k in range(5):put(fx,ding(76,.1),at(9,'escanea')+.1+k*.2,.08)
put(fx,ding(91,.3),at(9,'qr')+.1,.3);put(fx,ding(91,.5),at(9,'qr')+.22,.25)
for w in('portada','negocio'):put(fx,tick(),at(10,w),1.2);put(fx,ding(86,.5),at(10,w)+.03,.2)
for k in range(3):put(fx,pop(72+4*k),at(11,'estas')-.05+k*.13,.45)
put(fx,tick(),at(11,'link'),1.2);put(fx,ding(86),at(11,'link')+.05,.2);put(fx,riser(.8),at(11,'registrate')-.8,.35);win(at(11,'registrate')-.03,.2);put(fx,thud(),at(11,'registrate')-.03,.7)
env=lp(np.abs(voz),6);env=env/env.max();duck=(1-.55*np.clip(env*2.2,0,1))[:,None]
end=np.minimum(1,(T-np.arange(N)/SR)/.6)
mus/=np.abs(mus).max();fx=np.tanh(fx*.9)
mix=voz[:,None]*1.0+mus*.2*duck*end[:,None]+fx*.3*end[:,None]
mix=np.tanh(mix*1.05);mix/=np.abs(mix).max()/.95
w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes());w.close()
r=lambda x:20*np.log10(np.sqrt((x**2).mean()));print('voz',r(voz),'mus',r(mus*.2*duck),'fx',r(fx*.3))
