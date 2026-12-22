import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;N=60*SR;rng=np.random.default_rng(3)
mus=np.zeros((N,2));fx=np.zeros((N,2))
def put(b,x,t,g=1,pan=0):
    i=(int(round(t*SR))+np.arange(len(x)))%N
    np.add.at(b[:,0],i,x*g*(1-max(0,pan)));np.add.at(b[:,1],i,x*g*(1+min(0,pan)))
T=lambda d:np.arange(int(d*SR))/SR
def flt(x,lo=None,hi=None):
    if lo:x=sosfilt(butter(2,lo,'hp',fs=SR,output='sos'),x)
    if hi:x=sosfilt(butter(2,hi,'lp',fs=SR,output='sos'),x)
    return x
nz=lambda d:rng.standard_normal(int(d*SR))
mf=lambda m:440*2**((m-69)/12)
def pluck(m,d=.7):
    t=T(d);f=mf(m);x=sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(5+3.5*k))/k**1.1 for k in(1,2,3,4,5));return x*np.minimum(1,t/.003)
def bell(m,d=1.2):
    t=T(d);f=mf(m);return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*6)+.25*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*12))*np.exp(-t*4)
def bass(m,d=.45):
    t=T(d);f=mf(m);return np.tanh(1.6*(np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)))*np.exp(-t*3)*np.minimum(1,t/.005)*np.minimum(1,(d-t)/.03)
def kick():
    t=T(.28);return np.sin(2*np.pi*(48*t+ 95/28*(1-np.exp(-28*t))))*np.exp(-t*13)
def clap():
    x=flt(nz(.2),900,7000);t=T(.2);return x*(np.exp(-t*28)+.6*(np.abs(t-.012)<.004)+.6*(np.abs(t-.024)<.004))*.5
def shk(): 
    x=flt(nz(.06),6500);t=T(.06);return x*np.exp(-t*70)
def pad(ns,d):
    t=T(d);x=sum(np.sin(2*np.pi*mf(n)*(1+dt)*t+rng.random()*6)for n in ns for dt in(-.003,.003));x+=.3*sum(np.sin(4*np.pi*mf(n)*t)for n in ns);return x*np.minimum(1,t/.25)*np.minimum(1,(d-t)/.3)
CH=[(48,[60,64,67,72]),(43,[59,62,67,71]),(45,[60,64,69,72]),(41,[60,65,69,72])]
PAT=[0,2,1,3,2,3,1,2]
for bar in range(30):
    t0=bar*2;r,c=CH[bar%4]
    lvl='full'
    if bar in(2,3,4):lvl='thin'
    if bar in(5,6):lvl='build'
    if bar in(21,22,23):lvl='soft'
    put(mus,pad([n-12 for n in c[:3]],2.3),t0,.022 if lvl!='thin' else .035)
    if lvl!='thin':
        for i in range(8): put(mus,pluck(c[PAT[(i+bar)%8]]+12*(i%4==3)),t0+i*.25+(.018 if i%2 else 0),.085 if lvl=='full' else .06,(-.35,.35)[i%2])
    else:
        for i in(0,3,6): put(mus,pluck(c[i//3]-0,1),t0+i*.25,.06)
    if lvl in('full','build'):
        for b in(0,.75,1,1.5): put(mus,bass(r-12+(7 if b==1.5 else 0)),t0+b,.17)
        for b in(0,.5,1,1.5): put(mus,kick(),t0+b,.33)
        for i in range(8): put(mus,shk(),t0+i*.25,.10 if i%2 else .05,.3)
    if lvl=='full':
        for b in(.5,1.5): put(mus,clap(),t0+b,.2)
        if bar%2==1:
            for j,n in enumerate([c[3],c[2]+0,c[3]]): put(mus,bell(n+12),t0+1+j*.25,.035,-.2)
    if lvl=='soft':
        put(mus,bass(r-12,1.6),t0,.14)
        for i in range(4): put(mus,bell(c[i]+12,1.5),t0+i*.5,.04)
for i in range(16): put(mus,clap(),12.7+i*.115,.03+.009*i)
# --- efectos
def whoosh(d=.45,lo=300,hi=5000):
    x=nz(d);t=np.linspace(0,1,len(x));a=flt(x,lo,hi*.4);b=flt(x,lo*2,hi);return (a*(1-t)+b*t)*np.sin(np.pi*t)**2*.5
def skid(d=.75):
    t=T(d);f=950+90*np.sin(2*np.pi*13*t)-250*t/d;ph=2*np.pi*np.cumsum(f)/SR;x=np.sign(np.sin(ph))*.25+.3*np.sin(1.51*ph);return (flt(x,600,4500)+.35*flt(nz(d),900,5000))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.15)
def pop(f=500):
    t=T(.12);return np.sin(2*np.pi*(f*t+f*4*t*t))*np.exp(-t*30)
def clack(k=1):
    t=T(.14);f=rng.uniform(700,1500)*k;return (np.sin(2*np.pi*f*t)*np.exp(-t*65)+.7*np.sin(2*np.pi*f*1.73*t)*np.exp(-t*90)+.5*flt(nz(.14),1200,8000)*np.exp(-t*110)+.8*np.sin(2*np.pi*150*t)*np.exp(-t*45))
def thud():
    t=T(.6);return (np.sin(2*np.pi*(42*t+4*(1-np.exp(-20*t))))*np.exp(-t*7)+.35*flt(nz(.6),60,900)*np.exp(-t*12))
def boing(f=260):
    t=T(.4);return np.sin(2*np.pi*f*t+5*np.sin(2*np.pi*9*t)*np.exp(-t*5)+2*np.pi*200*t*t)*np.exp(-t*8)
def ding(m=84): return bell(m,1)
def P(x,t,g,p=0): put(fx,x,t,g,p)
def eng(d):
    t=T(d);f=62+8*np.sin(2*np.pi*.7*t);ph=2*np.pi*np.cumsum(f)/SR;return flt(np.tanh(2*np.sin(ph)+np.sin(2*ph)+.4*nz(d)*.4),50,700)
e=eng(3.7);tt=T(3.7);P(e*np.minimum(1,tt/.6)*np.minimum(1,np.maximum(0,(3.7-tt)/.7)),59.4,.05)
P(whoosh(.8),59.15,.6);P(skid(),2.95,.12);P(ding(88),3.72,.12);P(ding(91),3.82,.1)
P(whoosh(),4.05,.4)
for a,f in((5.7,240),(6.42,300),(6.9,360)):P(boing(f),a,.13);P(ding(79+int((f-240)/20)),a+.1,.05)
t=T(.9);P(np.tanh(1.5*np.sin(2*np.pi*np.cumsum(233*2**(-t/.9*7/12)*(1+.012*np.sin(2*np.pi*6*t)))/SR))*np.exp(-t*1.2)*np.minimum(1,(.9-t)/.1),7.95,.06)
P(thud(),9.36,.6);P(whoosh(.35),9.1,.5)
for a in(11.0,12.3):P(whoosh(.5),a-.2,.3)
for a in(11.5,12.75):P(clack(.8),a,.55);P(thud(),a,.25)
for i in range(46):P(clack(rng.uniform(.8,1.5)),13.25+i*.026+rng.random()*.03,.13,rng.uniform(-.6,.6))
P(thud(),14.5,.55);P(whoosh(.5),14.35,.5)
for a in(19.5,21.3,22.5,23.45,25.6,27.75,31.4,32.7,33.95,36.75,38.0,39.6,41.0,41.75,43.05,47.9,49.35):P(whoosh(.36),a-.18,.42,rng.uniform(-.4,.4))
for a in(24.4,25.0,26.0,26.9):P(clack(.6),a,.16)
for i,a in enumerate((29.75,30.2,30.75)):
    for j in range(7):P(clack(1.1+.1*j),a+j*.035,.12,-.6+j*.2)
    P(ding(76+4*i),a,.09)
for i in range(10):P(clack(.55),35.22+i*.075,.28,-.2)
for i in range(20):P(clack(.6),35.98+i*.03,.1,.3)
P(skid(.6),44.3,.09);P(pop(420),45.2,.2);P(pop(600),46.5,.35)
for j,n in enumerate((84,88,91,96)):P(ding(n),46.65+j*.09,.06)
for i in range(9):P(clack(.8+.05*i),47.98+i*.055,.22)
P(thud(),48.55,.5);P(ding(84),48.6,.08)
P(boing(240),49.5,.12);P(pop(450),51.75,.35);P(clack(2),52.68,.35);P(ding(91),52.72,.08);P(pop(380),53.85,.4);P(ding(88),53.95,.1)
for i in range(4):P(pop(520+90*i),54.75+i*.22,.28,(-.3,.3)[i%2])
P(thud(),56.6,.5);P(whoosh(.4),56.35,.4);P(thud(),57.65,.55);P(whoosh(.4),57.35,.4)
for j,n in enumerate((79,84,88,91,96)):P(ding(n),58.05+j*.07,.07)
# reverb corta circular
ir=nz(.7)*np.exp(-T(.7)*8);ir=flt(ir,300,6000);ir/=np.sqrt((ir**2).sum())
for b,w in((mus,.12),(fx,.14)):
    for c in(0,1):
        y=fftconvolve(b[:,c],ir);w2=y[:N].copy();w2[:len(y)-N]+=y[N:];b[:,c]+=w*w2
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voice.flac','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
vo=np.zeros(N);n=min(N,len(v));vo[:n]=v[:n];vo*=.13/np.sqrt((vo[np.abs(vo)>.02]**2).mean())
env=np.abs(vo);k=np.ones(int(.25*SR))/int(.25*SR);env=fftconvolve(np.concatenate([env[-SR:],env,env[:SR]]),k,'same')[SR:-SR]
duck=1-.55*np.clip(env/.05,0,1)
m=mus/np.sqrt((mus**2).mean())*.07
mix=vo[:,None]*1.0+m*duck[:,None]+fx*.62*(1-.25*np.clip(env/.05,0,1))[:,None]
mix=np.tanh(mix*1.25)/1.25
print('rms voz/mus/fx',np.sqrt((vo**2).mean()),np.sqrt(((m*duck[:,None])**2).mean()),np.sqrt((fx**2).mean()),np.abs(mix).max())
(mix*.98).astype(np.float32).tofile('mix.f32')
def lufs(g):
    r=subprocess.run(f'ffmpeg -hide_banner -y -f f32le -ar {SR} -ac 2 -i mix.f32 -af "volume={g}dB,alimiter=limit=0.89:level=false:latency=true,ebur128=peak=true" -t 60 mix.wav',shell=True,capture_output=True,text=True).stderr
    s=r[r.rindex('Summary'):];return float(s.split('I:')[1].split()[0]),s.split('Peak:')[1].split()[0]
a=lufs(0);print(a);g=-14-a[0];print(lufs(round(g,2)))
