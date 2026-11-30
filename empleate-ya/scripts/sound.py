"""Música (sintetizada, sin copyright), efectos y las dos voces -> fx.wav. Requiere vt/*.wav y tl.json."""
import numpy as np, wave, json
TL=json.load(open('tl.json')); SR=44100; T=TL['total']+.3; N=int(SR*T)
rng=np.random.default_rng(5); mus=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
f=lambda m:440*2**((m-69)/12)
def add(b,t,x,g=1.0):
    i=int(t*SR); j=min(N,i+len(x));
    if j>i: b[i:j]+=x[:j-i]*g
def note(m,d,g=.12,dec=1.4):
    t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f(m)*t)+.35*np.sin(2*np.pi*f(m)*2*t)+.1*np.sin(2*np.pi*f(m)*3*t))*np.exp(-t/dec)*np.minimum(1,t/.01)*g
# piano triste (Am F C G) hasta 'meses'; luego alegre (C G Am F) más rápido
sad=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]; hap=[[60,64,67],[55,59,62],[57,60,64],[53,57,60]]
t=0;b=0
while t<0:
    ch=sad[b%4]
    for k,m in enumerate([ch[0],ch[1],ch[2],ch[1]]): add(mus,t+k*.75,note(m+12,2.2,.09))
    add(mus,t,note(ch[0]-12,3.2,.12,2.2)); t+=3.0; b+=1
t=0.2;b=0
while t<T:
    ch=hap[b%4]
    for k,m in enumerate([ch[0],ch[1],ch[2],ch[1]+12]): add(mus,t+k*.5,note(m+12,1.5,.1,.9))
    add(mus,t,note(ch[0]-12,2.2,.13,1.5))
    for k in range(4):
        tt=np.arange(int(.3*SR))/SR; add(mus,t+k*.5,np.sin(2*np.pi*(50+80*np.exp(-tt*30))*tt)*np.exp(-tt/.12)*.25)
    t+=2.0; b+=1
def env(n,a,r): t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/r)
def ding(fr=(1318,1976)): n=int(SR); t=np.arange(n)/SR; return sum(np.sin(2*np.pi*x*t)*np.exp(-t/.35) for x in fr)*.16
def tick(): n=int(.03*SR); t=np.arange(n)/SR; return (np.sin(2*np.pi*2600*t)+rng.standard_normal(n)*.5)*env(n,.0005,.005)*.18
def whoosh(d=.5): n=int(d*SR); t=np.arange(n)/SR; return np.convolve(rng.standard_normal(n),np.ones(30)/30,'same')*np.sin(np.pi*t/d)**2*.6
def hit(): n=int(1.2*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*(45+60*np.exp(-t*8))*t)*np.exp(-t/.5)*.8+rng.standard_normal(n)*np.exp(-t/.08)*.2
def static(d): n=int(d*SR); return rng.standard_normal(n)*.18*np.minimum(1,np.arange(n)/SR/.02)*np.exp(-np.arange(n)/SR/(d*.6))
def click(): n=int(.04*SR); return rng.standard_normal(n)*env(n,.0005,.006)*.5
def at(i,f): e=TL['ev'][i]; return e['s']+e['d']*f
add(sfx,.15,ding((988,1318)),.8)                        # llamada conectada
# tráfico de la calle (ruido suave con bocinas) mientras ella camina
n=int(TL['app']*SR); tr=np.convolve(rng.standard_normal(n),np.ones(200)/200,'same')*.5
tr*=np.clip(1-(np.arange(n)/SR-TL['ev'][14]['s'])/1.5,0.35,1); add(sfx,0,tr,.5)
for tt in (3.2,21.5,47.0): add(sfx,tt,np.sin(2*np.pi*415*np.arange(int(.35*SR))/SR)*np.exp(-np.arange(int(.35*SR))/SR/.3)*.12)
add(sfx,at(4,.6),ding((660,990)),.5)                    # café
for i,f in ((7,.05),(7,.4),(7,.85),(13,.15),(13,.35),(13,.7)): add(sfx,at(i,f),whoosh(.35),.5)
for f in (.12,.22,.32,.42,.52): add(sfx,at(9,f),ding((1318,1760)),.35)
for f in (.62,.85): add(sfx,at(11,f),ding((988,1480)),.4)
add(sfx,at(15,.45),whoosh(.4),.6)
add(sfx,TL['ev'][17]['s'],whoosh(1.2),1.2)               # hojas al viento
for q in range(10): add(sfx,TL['ev'][17]['s']+.1+q*.08,whoosh(.15),.4)
for q in range(40): add(sfx,TL['app']+.6+q*.06,tick(),.6) # escribe la inscripción
add(sfx,TL['app']+2.75,click()); add(sfx,TL['pub'],ding(),1.0); add(sfx,TL['pub']+.5,hit(),.6)
add(sfx,TL['cierre'],whoosh(),.8); add(sfx,TL['cierre']+.1,hit(),.8)

add(sfx,TL['meses'],whoosh(),.8); add(sfx,TL['meses']+.1,hit(),.7)
for i in range(2): add(sfx,TL['meses']+.8+i*.35,ding((1046,1568)),.4)
add(sfx,TL['meses']+2.6,ding((988,1318)),.8)               # llamada otra vez
e18=TL['ev'][18]; add(sfx,e18['s']+e18['d']*.48,hit(),.5)
for q in range(12): add(sfx,e18['s']+e18['d']*.48+q*.05,tick(),.5)
for i in range(4): add(sfx,e18['s']+e18['d']*(.7)+i*.15,ding((1318,1760)),.3)
e19=TL['ev'][19]
for q in range(7): add(sfx,e19['s']+.3+q/9,tick(),.8)
c=TL['cierre']; add(sfx,c,whoosh(),.9); add(sfx,c+.25,hit(),1.0); add(sfx,c+1.1,whoosh(.8),.5)
for q in range(11): add(sfx,c+1.3+q/14,tick(),.6)
add(sfx,c+2.3,ding(),.7)
for e in TL['ev']:
    with wave.open(f"vt/{e['i']:02d}.wav") as w: x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768
    x=x/(np.abs(x).max()+1e-9)*.9; add(vo,e['s'],x)
envv=np.convolve(np.abs(vo),np.ones(4410)/4410,'same'); mus*=1-.5*np.clip(envv*12,0,1)
# la música se corta un instante en la desconexión
mus*=0.7
out=np.tanh((mus*.5+sfx*.6+vo)*1.15)*.85
with wave.open('fx.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.stack([out,out],1)*32767).astype('<i2').tobytes())
print('ok')
