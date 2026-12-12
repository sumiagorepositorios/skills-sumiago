import sys, numpy as np, wave, math
sys.argv=['x','info']
sys.path.insert(0,'.')
import render as R
SR=44100; N=int(R.TOTAL*SR)+SR
out=np.zeros(N); rng=np.random.default_rng(1)
def add(sig,t,g=1.0):
    i=int(t*SR); j=min(N,i+len(sig)); 
    if i<0 or i>=N: return
    out[i:j]+=sig[:j-i]*g
def env(n,a=0.005,d=None):
    t=np.arange(n)/SR; e=np.minimum(1,t/a); 
    return e*np.exp(-t/(d or 0.1))
def pop(f0=500,f1=1100,dur=0.12):
    n=int(dur*SR); t=np.arange(n)/SR; f=np.linspace(f0,f1,n); ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*env(n,0.002,0.04)*0.5
def click(dur=0.02,g=0.4):
    n=int(dur*SR); return rng.standard_normal(n)*env(n,0.0005,0.004)*g
def ding(f=1320):
    n=int(0.9*SR); t=np.arange(n)/SR
    return (np.sin(2*np.pi*f*t)+0.5*np.sin(2*np.pi*f*1.5*t))*env(n,0.002,0.25)*0.25
def whoosh(dur=0.45):
    n=int(dur*SR); x=rng.standard_normal(n)
    y=np.zeros(n); a=0.0
    for k in range(n):
        c=0.02+0.25*math.sin(math.pi*k/n); a+= c*(x[k]-a); y[k]=a
    return y*np.sin(np.linspace(0,np.pi,n))**2*0.5
def cheer(dur=1.5):
    n=int(dur*SR); x=rng.standard_normal(n)
    from numpy import convolve
    y=convolve(x,np.ones(20)/20,'same')
    return y*np.sin(np.linspace(0,np.pi,n))*0.35
WH=whoosh()
S,E,wt=R.S,R.E,R.wt
for t in [S[1],S[3],S[4],S[5],S[6],S[7],S[8],S[9],S[10],S[11],S[12],E[14]+0.6]: add(WH,t-0.1,0.7)
cut=wt(0,'barb'); add(pop(400,900),0.35); add(click(0.03,0.5),cut); add(click(0.03,0.5),cut+0.07)
add(pop(700,1300),wt(0,'nadie'))
add(click(0.05,0.8),S[1]+1.15); add(pop(600,1400),S[1]+1.25)
for k in range(3): add(pop(800,1200),S[2]+0.5+k*0.3)
for j in range(10): add(pop(700+j*30,1200+j*30,0.09),S[3]+0.3+j*0.38,0.8)
t1=wt(4,'donde'); t2=wt(4,'eligen'); t3=wt(4,'reservan')
for tt in (t1,t2,t3): add(click(0.02,0.6),tt-0.25)
add(pop(500,1000),wt(4,'link')); add(ding(1320),t3+0.15)
add(pop(1200,400,0.25),S[5]+0.6); add(pop(300,700),wt(5,'no'))
ts=wt(6,'reseña'); tc=wt(6,'comentario'); tv=wt(6,'otros')
for j in range(5): add(pop(800+j*120,1400+j*120,0.1),ts+0.2+j*0.18)
for k in range(18): add(click(0.012,0.25),tc-0.2+k*0.067)
add(click(0.02,0.6),tv-0.3); add(ding(1568),tv)
add(pop(600,1200),wt(7,'apareces'))
for k in range(5): add(pop(900+k*100,1500+k*100,0.08),wt(7,'estrellas')+k*0.1,0.7)
add(WH,wt(7,'portada')-0.6,0.5)
add(pop(700,1300),wt(8,'vino'))
tl=wt(9,'like'); add(click(0.03,0.7),tl-0.05); add(ding(1760),tl); add(WH,wt(9,'sigamos')+0.2,0.6)
t5=wt(10,'50%'); t10=wt(10,'gratis')
times=[R.lerp(S[10]+0.6,t5-0.1,j/4) for j in range(5)]+[R.lerp(t5+0.6,t10-0.1,j/4) for j in range(5)]
for tt in times: add(pop(500,900,0.1),tt)
add(ding(1320),t5); add(ding(1760),t10); add(cheer(1.2),t10,0.6)
tm=wt(11,'llega')-0.1
for k in range(12): add(click(0.01,0.3),S[11]+0.3+k*0.15)
add(ding(1175),tm+0.45); add(ding(1568),tm+0.6)
add(pop(600,1300),wt(12,'opinan')); add(cheer(1.8),S[13],0.8)
for k in range(5): add(pop(900+k*100,1500+k*100,0.08),wt(12,'opinan')+0.1+k*0.1,0.6)
add(pop(400,900),S[14]); add(click(0.03,0.7),wt(14,'clic')); add(ding(1320),E[14]+0.8)
sfx=out.copy(); out[:]=0
# music
bpm=100; beat=60/bpm; t=np.arange(N)/SR
chords=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]
mus=np.zeros(N)
for b in range(int(R.TOTAL/beat)+2):
    t0=b*beat; ch=chords[(b//4)%4]
    if b%4==0:
        n=int(4*beat*SR); tt=np.arange(n)/SR
        pad=sum(np.sin(2*np.pi*440*2**((m-69)/12)*tt)+0.3*np.sin(2*np.pi*880*2**((m-69)/12)*tt) for m in ch)
        e=np.minimum(1,tt/0.3)*np.minimum(1,(4*beat-tt)/0.3)
        i=int(t0*SR); j=min(N,i+n); mus[i:j]+=(pad*e*0.05)[:j-i]
        bn=int(beat*SR); tb=np.arange(bn)/SR
        bass=np.sin(2*np.pi*440*2**((ch[0]-12-69)/12)*tb)*np.exp(-tb/0.4)*0.18
        for q in (0,2):
            i=int((t0+q*beat)*SR); j=min(N,i+bn); mus[i:j]+=bass[:j-i]
    kn=int(0.25*SR); tk=np.arange(kn)/SR
    kick=np.sin(2*np.pi*np.cumsum(np.linspace(120,45,kn))/SR)*np.exp(-tk/0.08)*0.35
    i=int(t0*SR); j=min(N,i+kn); mus[i:j]+=kick[:j-i]
    hn=int(0.05*SR); hat=rng.standard_normal(hn)*np.exp(-np.arange(hn)/SR/0.012)*0.06
    hat=np.diff(np.concatenate([[0],hat]))
    i=int((t0+beat/2)*SR); j=min(N,i+hn); mus[i:j]+=hat[:j-i]
voice=np.zeros(N)
for i in range(len(R.L)):
    w=wave.open(f'{R.VOZ}/l{i:02d}.wav'); d=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16)/32768.0
    add_i=int(S[i]*SR); voice[add_i:add_i+len(d)]+=d[:N-add_i]
venv=np.convolve(np.abs(voice),np.ones(4410)/4410,'same'); duck=1-0.45*np.clip(venv*12,0,1)
mus*=duck
fade=np.ones(N); fe=int((R.TOTAL-1.2)*SR); fade[fe:]=np.linspace(1,0,N-fe).clip(0)
mix=voice*1.0+sfx*0.55+mus*0.55*fade
mix=mix[:int(R.TOTAL*SR)]
mix=mix/max(1e-6,np.abs(mix).max())*0.95
w=wave.open('./mix.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close(); print('ok', R.TOTAL)
