import numpy as np,json,wave,subprocess
SR=44100;TL=json.load(open('tl.json'));TOT=TL['tot'];N=int(SR*TOT);rng=np.random.default_rng(3)
def rd(f):
    w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
vo=np.zeros(N)
for i,l in enumerate(TL['l']):
    x=rd(f'l{i}.wav');a=int(l['s']*SR);x=x[:N-a];vo[a:a+len(x)]+=x
mu=np.zeros((N,2));fx=np.zeros((N,2))
def put(b,t,x,g=1,pan=0):
    a=int(t*SR)
    if a<0 or a>=N:return
    x=x[:N-a]*g;b[a:a+len(x),0]+=x*(1-max(0,pan));b[a:a+len(x),1]+=x*(1+min(0,pan))
T=lambda d:np.arange(int(d*SR))/SR
f=lambda m:440*2**((m-69)/12)
def mar(m,d=.5):
    t=T(d);w=f(m)*2*np.pi*t;return (np.sin(w)+.35*np.sin(4*w)*np.exp(-t*18))*np.exp(-t*7)*np.minimum(1,t*600)
def uke(m,d=.55):
    t=T(d);s=sum(np.sin(2*np.pi*f(m)*k*t)/k**1.4*np.exp(-t*(4+k*1.8)) for k in range(1,8));return s*np.minimum(1,t*500)
def bass(m,d=.42):
    t=T(d);w=2*np.pi*f(m)*t;return (np.sin(w)+.25*np.sin(2*w))*np.exp(-t*4)*np.minimum(1,t*200)
def kick():
    t=T(.25);return np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*30))))*np.exp(-t*14)
def nz(d,dec,hp=True):
    x=rng.standard_normal(int(d*SR));x=np.diff(x,prepend=0) if hp else x;return x*np.exp(-T(d)[:len(x)]*dec)*.5
B=60/116;ch=[(60,64,67),(55,59,62),(57,60,64),(53,57,60)]
mel=[72,None,76,79,None,76,74,None, 74,None,71,74,79,None,74,None, 72,None,76,81,None,79,76,None, 77,76,74,72,None,69,72,None]
bar=0;t0=0.0
while t0<TOT:
    c=ch[bar%4];up=0
    q=t0
    for e in range(8):
        t=q+e*B/2+(0.02 if e%2 else 0)
        if e in(0,3,4,6,7):
            for k,n in enumerate(c+(c[0]+12,)):put(mu,t+k*.008,uke(n),.05,.25)
        m=mel[(bar%4)*8+e]
        if m and (bar>=4 or bar%2==0):put(mu,t,mar(m),.10,-.25)
        put(mu,t,nz(.06,70),.035 if e%2 else .02,.3)
    for e in(0,1.5,2,3):put(mu,q+e*B,bass(c[0]-24 if c[0]>56 else c[0]-12),.17)
    for e in(0,2):put(mu,q+e*B,kick(),.22)
    for e in(1,3):put(mu,q+e*B,nz(.14,30),.13)
    t0+=4*B;bar+=1
def whoosh():
    d=.45;x=np.cumsum(rng.standard_normal(int(d*SR)));x-=np.convolve(x,np.ones(400)/400,'same');x/=abs(x).max();return x*np.sin(np.pi*T(d)/d)**2
def popx(a=420):
    t=T(.13);return np.sin(2*np.pi*(a*t+a*3*t*t))*np.exp(-t*24)
def thud():
    t=T(.35);return np.sin(2*np.pi*(95*t-90*t*t))*np.exp(-t*13)+.35*nz(.35,40,False)[:len(t)]
def boing(a=260):
    t=T(.5);return np.sin(2*np.pi*(a*t+a*.9*t*t)+3*np.sin(2*np.pi*11*t))*np.exp(-t*6)
def ding(m=88,d=.9):
    t=T(d);return (np.sin(2*np.pi*f(m)*t)+.5*np.sin(2*np.pi*f(m+7)*t))*np.exp(-t*5)
def arp(ns,g=.08):
    x=np.zeros(int(1.4*SR))
    for i,n in enumerate(ns):
        y=ding(n,.9);a=int(i*.07*SR);x[a:a+len(y)]+=y
    return x
def click():return nz(.03,150)
def whistle(up):
    t=T(.4);return np.sin(2*np.pi*((900*t+up*900*t*t)))*np.sin(np.pi*t/.4)
import re,unicodedata
n=lambda s:re.sub('[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
def at(i,w,k=0):return [x for x in TL['l'][i]['w'] if n(x['t'])==w][k]['s']
S=lambda i:TL['l'][i]['s']-.05 if i else 0
for i in range(1,11):put(fx,S(i)-.05,whoosh(),.5)
V=250/330
for a,b in[(0.2,S(3)+.9)]: # escobazos suaves
    t=.3
    while t<b:put(fx,t,nz(.16,18),.035,.3);t+=.66
def fall(t):put(fx,t,whistle(-1),.05);put(fx,t+.18,thud(),.55)
fall(at(0,'tropezar')+.05);put(fx,at(0,'cual'),popx(),.25);put(fx,at(0,'cual')+.15,popx(520),.25)
put(fx,at(1,'tranquilo'),popx(),.2);fall(at(1,'quito')+.35);put(fx,at(1,'arriba',1),popx(520),.25);put(fx,at(1,'tu'),boing(300),.09)
fall(S(2)+2.55);fall(at(2,'seis')-.12);put(fx,at(2,'vez')-.1,boing(360),.11);put(fx,at(2,'mas'),arp([79,83,86]),.07)
fall(at(3,'tropieza')+.12);put(fx,at(3,'papa'),popx(330),.25)
t=T(.9);put(fx,at(3,'queda'),np.sin(2*np.pi*(300*t-110*t*t))*np.exp(-t*2.5),.09)
put(fx,at(4,'salta'),boing(300),.14);put(fx,at(4,'salta')+.95,thud(),.25);put(fx,at(4,'mirame'),arp([76,79,84,88]),.09)
put(fx,at(5,'solucion'),ding(91),.13);put(fx,at(5,'sumiago')-.12,arp([72,76,79,84,88]),.12);put(fx,at(5,'red'),popx(),.2)
for k in range(5):put(fx,at(6,'marketing')+k*.1,popx(330+k*70),.16)
put(fx,at(6,'inteligencia'),arp([84,88,91]),.07);put(fx,at(6,'juntos'),boing(340),.09)
put(fx,at(7,'foto')+.08,click(),1.3);put(fx,at(7,'foto')+.15,click(),1);put(fx,at(7,'anuncio')-.25,popx(),.25)
for k in range(6):put(fx,at(7,'venden')+.15+k*.08,popx(380+40*k),.1)
put(fx,at(7,'usan'),ding(95),.12);put(fx,at(7,'usan')+.1,ding(100),.12);put(fx,at(7,'hacen'),popx(480),.2)
put(fx,S(8)+.1,popx(),.2)
for k in range(12):put(fx,at(8,'crea')+.3+k*.06,click(),.3)
put(fx,at(8,'firma'),popx(),.2);put(fx,at(8,'firma')+.5,nz(.7,3),.05);put(fx,at(8,'subanlo'),popx(),.2);put(fx,at(8,'con'),whistle(1),.03);put(fx,at(8,'listo')-.1,arp([79,84,88,91]),.13)
put(fx,at(9,'negocio'),popx(480),.2);put(fx,at(9,'familia'),arp([76,79,84,88,91]),.1)
for k in range(7):put(fx,at(10,'sumiago')-.1+k*.08,click(),.45)
put(fx,at(10,'enlace')-.25,popx(),.25);put(fx,at(10,'enlace')+.25,click(),.8);put(fx,at(10,'comiencen'),arp([72,76,79,84,88,91]),.14)
# aplausos y alegria final
for k in range(170):
    q=at(10,'comiencen')+rng.random()*2.8;put(fx,q,nz(.05,90),.05+.04*rng.random(),rng.random()*1.2-.6)
env=np.convolve(np.abs(vo),np.ones(6000)/6000,'same');duck=1-.45*np.clip(env/.05,0,1)
mix=mu*duck[:,None]*.8+fx*.75+vo[:,None]*1.0
fo=int(.45*SR);mix[-fo:]*=np.linspace(1,0,fo)[:,None]
mix/=max(1,abs(mix).max()/.98)
w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes());w.close()
print('voz/musica dB',20*np.log10(np.sqrt((vo[vo!=0]**2).mean())/np.sqrt(((mu*duck[:,None]*.8)**2).mean())))
