import numpy as np,json,wave,re,unicodedata
from scipy.signal import butter,sosfilt
SR=44100;TL=json.load(open('tl.json'));T=TL['tot'];N=int(T*SR);L=TL['l'];rng=np.random.default_rng(3)
nz=lambda s:re.sub('[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
at=lambda i,w,k=0:[x['s'] for x in L[i]['w'] if nz(x['t'])==w][k]
voz=np.zeros(N);mus=np.zeros((N,2));fx=np.zeros((N,2))
for i,l in enumerate(L):
    w=wave.open(f'l{i}.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
    s=int(l['s']*SR);a=a[:N-s];voz[s:s+len(a)]+=a
def put(b,x,t,g=1,pan=0):
    s=int(t*SR)
    if s<0 or s>=N:return
    x=x[:N-s]*g;b[s:s+len(x),0]+=x*(1-max(0,pan));b[s:s+len(x),1]+=x*(1+min(0,pan))
t_=lambda d:np.arange(int(d*SR))/SR
f=lambda m:440*2**((m-69)/12)
lp=lambda x,c:sosfilt(butter(2,c,fs=SR,output='sos'),x);bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x);hp=lambda x,c:sosfilt(butter(2,c,'high',fs=SR,output='sos'),x)
# musica 112 bpm
B=60/112;q=t_(.5);kick=np.sin(2*np.pi*(48*q+22*(1-np.exp(-q*28))/2.8))*np.exp(-q*9);h=t_(.07);hat=hp(rng.normal(size=len(h)),7000)*np.exp(-h*70);c=t_(.2);clap=bp(rng.normal(size=len(c)),900,4200)*np.exp(-c*22)
def pluck(m,d=.5):
    t=t_(d);return sum(np.sin(2*np.pi*f(m)*k*t)/k**1.6 for k in(1,2,3))*np.exp(-t*7)
def pad(ms,d):
    t=t_(d);e=np.minimum(1,t/.25)*np.minimum(1,(d-t)/.3);x=sum(np.sin(2*np.pi*f(m)*t*r+i)+.3*np.sin(4*np.pi*f(m)*t*r) for i,m in enumerate(ms) for r in(1,1.004));return lp(x,1600)*e
MAJ=[(57,60,64),(53,57,60),(60,64,67),(55,59,62)];SAD=[(57,60,64),(52,55,59),(53,57,60),(52,56,59)]
sad=[(at(0,'es',1)-.1,L[0]['e']+.1),(at(4,'pasan'),L[4]['e']+.1)]
quiet=lambda t:any(a<=t<b for a,b in sad)
i=0
while i*B<T:
    t=i*B;bar=i//4;ch=(SAD if L[4]['s']<=t<L[6]['s'] else MAJ)[bar%4]
    if i%4==0:put(mus,pad(ch,4*B+.25),t,.07)
    if not quiet(t):
        put(mus,kick,t,.55)
        if i%2:put(mus,clap,t,.22)
        for k in(0,.5):put(mus,hat,t+k*B,.09 if k else .05,.2)
        b=pluck(ch[0]-24,.42);put(mus,b,t,.32);put(mus,b,t+.5*B,.2)
        for k,m in enumerate((ch[0],ch[1],ch[2],ch[1])):put(mus,pluck(m+12,.35),t+k*B/4,.075,(-.35,.35)[k%2])
    i+=1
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
put(fx,thud(),0,.6);
for k in range(1,5):put(fx,tick(),.25+1.5*k/4.99,.5);put(fx,pop(66+k),.25+1.5*k/4.99,.25)
put(fx,whoosh(),at(0,'precio')-.3,.45);put(fx,buzz(),at(0,'precio')+.02,.35);t=t_(1);put(fx,np.sin(2*np.pi*45*t)*np.exp(-t*3),at(0,'estas'),.6)
for k,w in enumerate(['casa','apartamento','terreno','finca','penthouse','granja']):
    put(fx,whoosh(.28),at(1,w)-.25,.35);put(fx,thud(),at(1,w)+.05,.6);put(fx,pop(70+2*k),at(1,w)+.05,.35)
for k in range(4):put(fx,pop(74+3*k),at(1,'llegas')+k*.13,.35)
e=at(2,'ejercito');put(fx,riser(1.3),e-.6,.5)
for k in range(70):put(fx,pop(66+rng.integers(0,20)),e-.3+k*.024,.1,rng.uniform(-.7,.7))
put(fx,thud(),at(2,'compartiendo'),.8)
for k in range(14):put(fx,ding(80+rng.integers(0,5)*2,.3),at(2,'compartiendo')+k*.17,.06,rng.uniform(-.7,.7))
put(fx,ding(88),at(2,'quedate'),.2)
for i in(3,4,5,6,7,8,9,10):put(fx,whoosh(.5),L[i]['s']-.32,.5);put(fx,thud(),L[i]['s']+.2,.4)
for k in range(4):put(fx,pop(70+4*k),at(3,'muy')+.1+k*.12,.35)
for k,m in enumerate((72,76,79,84)):put(fx,ding(m,.8),at(3,'quiere')+k*.07,.12)
put(fx,thud(),at(4,'azul')-.45,.5);put(fx,thud(),at(4,'amarillo')-.45,.5)
for k in range(16):put(fx,tick(),at(4,'pasan')+k*.07,.4)
put(fx,buzz(),at(4,'nadie'),.3)
for k in range(5):
    t=t_(.05);cr=np.sin(2*np.pi*4300*t)*np.sin(np.pi*t/.05);[put(fx,cr,at(5,'noche')+k*.55+j*.06,.045,.5) for j in range(3)]
for k in range(4):put(fx,whoosh(.18,6000),at(5,'bajando')+k*.24,.3)
put(fx,ding(86),at(5,'este'),.18);put(fx,tick(),at(5,'publica')+.45,.7);put(fx,ding(79),at(5,'publica')+.45,.16);put(fx,ding(84),at(5,'publica')+.56,.16)
put(fx,tick(),at(6,'activa')+.2,1);put(fx,pop(84),at(6,'activa')+.22,.5);put(fx,riser(.75),at(6,'tres')+.1,.35)
for k in range(12):put(fx,coin(),at(6,'diez')+.45+k*.13,.1,rng.uniform(-.6,.6))
for k in range(12):put(fx,pop(72+k),at(7,'comparten')+.4+k*.07,.2,np.sin(k));put(fx,ding(76+(k%5)*2,.3),at(7,'celular')+.2+k*.07,.09,np.sin(k))
for k in range(9):put(fx,tick(),at(8,'en')+k*.08,.4)
v=at(8,'vendida')
for k,m in enumerate((72,76,79,84,88)):put(fx,ding(m,1.2),v+k*.055,.15)
put(fx,thud(),v,.9);put(fx,coin(),v+.3,.25)
n=t_(1.9);ap=np.zeros(len(n))
for k in range(170):
    s=int(rng.uniform(0,1.6)*SR);x=clap[:3500]*rng.uniform(.1,.3);z=min(len(x),len(ap)-s);ap[s:s+z]+=x[:z]
put(fx,ap*np.minimum(1,(1.9-n)*1.4),v+.1,.5);put(fx,thud(),at(8,'estrena')+.25,.8)
for k in range(7):put(fx,tick(),at(9,'sumiago')-.2+k*.071,.7)
put(fx,ding(84),at(9,'sumiago')+.35,.18);put(fx,whoosh(.45),at(9,'entra')-.2,.4);put(fx,ding(88),at(9,'gratis')-.1,.2)
for w in('carro','moto','nevera'):put(fx,thud(),at(10,w)+.08,.75)
put(fx,whoosh(.4,7000),at(10,'mandale'),.45)
for k in range(9):put(fx,pop(74+2*k),at(10,'dale')+k*.09,.25,np.sin(k*2))
for k,m in enumerate((72,79,84,91)):put(fx,ding(m,1.6),at(10,'like')+.1+k*.06,.16)
env=lp(np.abs(voz),6);env=env/env.max();duck=(1-.55*np.clip(env*2.2,0,1))[:,None]
end=np.ones(N);k=int(.7*SR);end[-k:]=np.linspace(1,0,k)
mus/=np.abs(mus).max();fx=np.tanh(fx*.9)
mix=voz[:,None]*1.0+mus*.2*duck*end[:,None]+fx*.3*end[:,None]
mix=np.tanh(mix*1.05);mix/=np.abs(mix).max()/.95
w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes());w.close()
r=lambda x:20*np.log10(np.sqrt((x**2).mean()));print('voz',r(voz),'mus',r(mus*.2*duck),'fx',r(fx*.3))
