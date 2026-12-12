import sys, numpy as np, wave, math
sys.argv=['x','info']; sys.path.insert(0,'.')
import juan as J
SR=44100; N=int(J.TOTAL*SR)+SR
rng=np.random.default_rng(3); sfx=np.zeros(N)
def add(sig,t,g=1.0):
    i=int(t*SR)
    if i<0 or i>=N: return
    j=min(N,i+len(sig)); sfx[i:j]+=sig[:j-i]*g
def env(n,a,d): t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/d)
def pop(f0=500,f1=1100,dur=0.12):
    n=int(dur*SR); f=np.linspace(f0,f1,n); return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,0.002,0.04)*0.5
def click(dur=0.02,g=0.4): n=int(dur*SR); return rng.standard_normal(n)*env(n,0.0005,0.004)*g
def ding(f=1320):
    n=int(0.9*SR); t=np.arange(n)/SR; return (np.sin(2*np.pi*f*t)+0.5*np.sin(2*np.pi*f*1.5*t))*env(n,0.002,0.25)*0.25
def coin():
    n=int(0.35*SR); t=np.arange(n)/SR; f=np.where(t<0.07,988,1319)
    return np.sign(np.sin(2*np.pi*f*t))*0.12*env(n,0.001,0.12)
def whoosh(dur=0.45):
    n=int(dur*SR); x=rng.standard_normal(n); y=np.zeros(n); a=0.0
    for k in range(n):
        c=0.02+0.25*math.sin(math.pi*k/n); a+=c*(x[k]-a); y[k]=a
    return y*np.sin(np.linspace(0,np.pi,n))**2*0.5
WH=whoosh(); S,E,wt=J.S,J.E,J.wt
for i in range(1,22): add(WH,S[i]-0.12,0.6)
add(pop(400,900),wt(0,'vendía')); add(pop(300,200,0.3),wt(0,'nadie'))
add(click(0.04,0.4),wt(1,'nada'))
add(ding(1320),wt(2,'sumiago'))
for j in range(6): add(pop(700+j*60,1200+j*60,0.08),wt(2,'red')+0.2+j*0.12,0.7)
for j in range(3): add(pop(800,1300),wt(3,'uno')+j*0.45)
add(coin(),wt(3,'compró')); add(ding(1568),wt(3,'compró'))
add(pop(600,1400),S[4]); 
for j in range(7): add(pop(600+j*50,1000+j*50,0.08),wt(4,'plan')+0.15+j*0.13,0.6)
add(ding(1175),wt(5,'start')); add(click(0.03,0.6),wt(5,'dropshipping')-0.05)
for j in range(8): add(pop(900,1300,0.07),wt(5,'impulsar')+0.4+j*0.12,0.5)
tl=wt(6,'like'); add(click(0.03,0.7),tl-0.05); add(ding(1760),tl)
add(pop(500,1000),wt(7,'pedro')+0.1); add(coin(),wt(7,'bono')+0.35)
add(pop(500,1000),wt(8,'laura')+0.1); add(coin(),wt(8,'cobró')+0.5); add(coin(),wt(8,'cobró')+0.65)
add(ding(1568),wt(9,'max')); add(pop(500,1000),wt(9,'diferencia'))
for l in range(10): add(coin(),S[10]+0.2+(wt(10,'gana')-S[10]-0.2)*l/10,0.5)
for k in range(8): add(coin(),S[11]+0.6+k*0.35,0.3)
add(pop(400,900),wt(11,'ganancia')); add(coin(),wt(11,'mitad')+0.4)
for g in range(6): add(pop(600+g*80,1100+g*80,0.09),wt(12,'seis')-0.3+g*0.15,0.7)
for m in range(12): add(coin(),S[13]+0.2+(E[13]-S[13]-0.2)*m/12,0.35)
for j in range(5): add(coin(),wt(14,'retiran')+j*0.12+0.5,0.35)
add(ding(1320),wt(14,'5%'))
add(ding(1568),wt(15,'10%'))
for j in range(5): add(pop(700,1200),wt(15,'directos')-0.3+j*0.12,0.6)
add(pop(500,1000),wt(16,'5')); add(pop(600,1100),wt(16,'20')); add(click(0.03,0.6),wt(16,'billetera')); add(ding(1568),wt(16,'billetera')+0.3)
add(WH,S[17],0.8); add(ding(1760),wt(17,'marketplace'))
for j in range(4): add(click(0.02,0.5),S[18]+0.4+j*0.35); 
add(pop(300,800,0.3),wt(18,'regala')); 
for j in range(5): add(pop(800,1400,0.08),wt(18,'regala')+0.2+j*0.12,0.6)
for j in range(5): add(pop(700,1200,0.09),S[19]+0.3+j*0.3,0.6)
add(ding(1320),wt(20,'sumiago')); add(ding(1760),wt(20,'usuario'))
for k in range(7): add(click(0.012,0.3),wt(21,'comenta')+k*0.085)
add(click(0.03,0.7),wt(21,'comenta')+0.75); add(ding(1320),E[21]+0.7)
# music
bpm=96; beat=60/bpm; mus=np.zeros(N)
chords=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]
for b in range(int(J.TOTAL/beat)+2):
    t0=b*beat; ch=chords[(b//4)%4]
    if b%4==0:
        n=int(4*beat*SR); tt=np.arange(n)/SR
        pad=sum(np.sin(2*np.pi*440*2**((m-69)/12)*tt)+0.3*np.sin(2*np.pi*880*2**((m-69)/12)*tt) for m in ch)
        e=np.minimum(1,tt/0.3)*np.minimum(1,(4*beat-tt)/0.3)
        i=int(t0*SR); j=min(N,i+n)
        if j>i: mus[i:j]+=(pad*e*0.05)[:j-i]
        bn=int(beat*SR); tb=np.arange(bn)/SR
        bass=np.sin(2*np.pi*440*2**((ch[0]-12-69)/12)*tb)*np.exp(-tb/0.4)*0.18
        for q in (0,2):
            i=int((t0+q*beat)*SR); j=min(N,i+bn)
            if j>i: mus[i:j]+=bass[:j-i]
    kn=int(0.25*SR); tk=np.arange(kn)/SR
    kick=np.sin(2*np.pi*np.cumsum(np.linspace(120,45,kn))/SR)*np.exp(-tk/0.08)*0.35
    i=int(t0*SR); j=min(N,i+kn)
    if j>i: mus[i:j]+=kick[:j-i]
    hn=int(0.05*SR); hat=np.diff(np.concatenate([[0],rng.standard_normal(hn)*np.exp(-np.arange(hn)/SR/0.012)*0.06]))
    i=int((t0+beat/2)*SR); j=min(N,i+hn)
    if j>i: mus[i:j]+=hat[:j-i]
voice=np.zeros(N)
for i in range(len(J.L)):
    w=wave.open(f'{J.VOZ}/l{i:02d}.wav'); d=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16)/32768.0
    a=int(S[i]*SR); voice[a:a+len(d)]+=d[:N-a]
venv=np.convolve(np.abs(voice),np.ones(4410)/4410,'same'); mus*=1-0.45*np.clip(venv*12,0,1)
fade=np.ones(N); fe=int((J.TOTAL-1.2)*SR); fade[fe:]=np.linspace(1,0,N-fe).clip(0)
mix=(voice+sfx*0.55+mus*0.55*fade)[:int(J.TOTAL*SR)]
mix=mix/max(1e-6,np.abs(mix).max())*0.95
w=wave.open('mix.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close(); print('ok')
