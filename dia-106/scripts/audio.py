# Música suave + efectos + voz -> mix.wav
import json,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
SR=44100;T=json.load(open('tl.json'));D=T['dur'];N=int(D*SR);L={l['c']:l for l in T['L']};W=lambda c,i:L[c]['w'][i][1]
rng=np.random.default_rng(4);M=np.zeros(N);F=np.zeros(N)
def put(B,x,t,v=1):
    i=int(t*SR)
    if i<0 or i>=N:return
    x=x[:N-i];B[i:i+len(x)]+=x*v
tt=lambda d:np.arange(int(d*SR))/SR
fil=lambda x,f,k='low':sosfilt(butter(2,f,k,fs=SR,output='sos'),x)
def tono(f,d,dec=6,ar=(1,.35,.12)):t=tt(d);return sum(a*np.sin(2*np.pi*f*(i+1)*t) for i,a in enumerate(ar))*np.exp(-dec*t)*np.minimum(1,t/.004)
# música alegre estilo videojuego, 128 bpm, en bucle
b=60/128;hz=lambda m:440*2**((m-69)/12);A=[[60,64,67],[57,60,64],[65,69,72],[55,59,62]];n=int(D/b)+1
cua=lambda f,d,k=8:np.sign(np.sin(2*np.pi*f*tt(d)))*np.exp(-k*tt(d))*np.minimum(1,tt(d)/.004)
for i in range(n):
    t=i*b;ch=A[(i//4)%4];x=tt(.3);put(M,np.sin(2*np.pi*(52*x+20*(1-np.exp(-32*x))))*np.exp(-12*x),t,.5)
    if i%2:x=tt(.12);put(M,fil(rng.normal(size=len(x)),1800,'high')*np.exp(-38*x),t,.12)
    for h in(0,.5):
        x=tt(.04);put(M,fil(rng.normal(size=len(x)),7000,'high')*np.exp(-100*x),t+h*b,.06);put(M,cua(hz(ch[0]-24),.2,9),t+h*b,.12)
    for q in range(4):put(M,cua(hz(ch[[0,1,2,1][(q+i)%4]]+12),.14,16),t+q*b/4,.05)
def whoosh(d=.6):t=tt(d);x=rng.normal(size=len(t));k=np.linspace(0,1,len(t));return (fil(x,900)*(1-k)+fil(x,3500,'high')*k*.5)*np.sin(np.pi*k)**2
pop=lambda:np.sin(2*np.pi*(500*tt(.12)+2600*tt(.12)**2))*np.exp(-28*tt(.12))
tic=lambda f=2400:fil(rng.normal(size=int(.03*SR)),f,'high')*np.exp(-160*tt(.03))
def ding(f=1318):return tono(f,1.1,4.5,(1,.4,.25))+np.pad(tono(f*1.5,1.1,5),(int(.09*SR),0))[:int(1.1*SR)]
vib=lambda d=.5:np.sign(np.sin(2*np.pi*150*tt(d)))*.5*np.sin(np.pi*tt(d)/d)**.3*(.7+.3*np.sin(2*np.pi*27*tt(d)))
mal=lambda:np.concatenate([fil(np.sign(np.sin(2*np.pi*f*tt(.17))),1200)*np.linspace(1,.5,int(.17*SR)) for f in(230,174)])
paso=lambda:fil(rng.normal(size=int(.07*SR)),700)*np.exp(-50*tt(.07))
def foto(t):
    for k in(0,.07):x=tt(.05);put(F,fil(rng.normal(size=len(x)),2500,'high')*np.exp(-90*x),t+k,.5)
    for k,m in enumerate((84,88,91,96)):put(F,tono(hz(m),.5,7),t+.02+k*.045,.14)
for t,w in ((2.9,1),(6.8,1),(12.3,1),(17.3,0),(22.2,1),(26.9,1),(30.1,1),(36.4,1),(41.4,0),(46.2,1),(48.7,1)):
    d=1.2;x=tt(d);e=(x/d)**2.5
    put(F,fil(rng.normal(size=len(x)),900)*e*(.7+.3*np.sin(2*np.pi*31*x)),t-d,1.0)
    put(F,np.sin(2*np.pi*(260*x+260*x*x))*e*.5,t-d,.07);put(F,whoosh(.4),t-.05,.5)
    if w:foto(t)
    else:put(F,mal(),t+.05,.3)
    for k in(.9,.6,.3):put(F,tic(1700),t-k,.3)
for t in(13.0,24.4,33.2):put(F,whoosh(.6),t-.3,.6)
for c,i in(('regalo',2),('gratis',2)):
    for k,m in enumerate((72,76,79,84)):put(F,tono(hz(m),.6,6),W(c,i)+.2+k*.06,.12)
V=wavfile.read('voz.wav')[1].astype(float);V=np.pad(V,(0,max(0,N-len(V))))[:N]
env=np.convolve(np.abs(V),np.ones(8820)/8820,'same');duck=1-.55*np.minimum(1,env/.035)
M=fil(M,6500);fin=np.minimum(1,(D-np.arange(N)/SR)/.9);X=V*1.0+M/np.abs(M).max()*.22*duck+F*.42
X=np.tanh(X*1.5)/1.5;wavfile.write('mix.wav',SR,(X/np.abs(X).max()*.92*32767).astype(np.int16))
r=lambda y:20*np.log10(np.sqrt((y**2).mean())+1e-9);print('voz',r(V),'música',r(M/np.abs(M).max()*.17*duck),'efectos',r(F*.42))
