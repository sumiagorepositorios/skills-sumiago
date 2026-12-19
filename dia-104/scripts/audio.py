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
# música: 96 bpm, Am-F-C-G; menor y apagada hasta la solución, luego brillante
b=60/96;A=[[57,60,64],[53,57,60],[55,60,64],[55,59,62]];hz=lambda m:440*2**((m-69)/12);sol=L['sol']['a']
n=int(D/b)+1
for i in range(n):
    t=i*b;ch=A[(i//4)%4];up=t>sol
    if i%4==0:
        for m in ch:x=tt(b*4.2);e=np.minimum(1,x/.25)*np.minimum(1,(b*4.2-x)/.4);put(M,fil(np.sin(2*np.pi*hz(m)*x)+.4*np.sin(2*np.pi*hz(m)*1.004*x)+.2*np.sin(4*np.pi*hz(m)*x),1600)*e,t,.07)
    if i%2==0:x=tt(.4);put(M,np.sin(2*np.pi*hz(ch[0]-24)*x)*np.exp(-4*x),t,.3);put(M,np.sin(2*np.pi*(50*x+18*(1-np.exp(-30*x))))*np.exp(-11*x),t,.32)
    else:x=tt(.12);put(M,fil(rng.normal(size=len(x)),1800,'high')*np.exp(-40*x),t,.06 if up else .035)
    for h in(0,.5):x=tt(.05);put(M,fil(rng.normal(size=len(x)),7000,'high')*np.exp(-90*x),t+h*b,.05)
    for h,k in((0,0),(.5,2),(.75,1)) if up else ((.5,1),):put(M,tono(hz(ch[k]+(24 if up else 12)),.5,9),t+h*b,.055)
def whoosh(d=.6):t=tt(d);x=rng.normal(size=len(t));k=np.linspace(0,1,len(t));return (fil(x,900)*(1-k)+fil(x,3500,'high')*k*.5)*np.sin(np.pi*k)**2
pop=lambda:np.sin(2*np.pi*(500*tt(.12)+2600*tt(.12)**2))*np.exp(-28*tt(.12))
tic=lambda f=2400:fil(rng.normal(size=int(.03*SR)),f,'high')*np.exp(-160*tt(.03))
def ding(f=1318):return tono(f,1.1,4.5,(1,.4,.25))+np.pad(tono(f*1.5,1.1,5),(int(.09*SR),0))[:int(1.1*SR)]
vib=lambda d=.5:np.sign(np.sin(2*np.pi*150*tt(d)))*.5*np.sin(np.pi*tt(d)/d)**.3*(.7+.3*np.sin(2*np.pi*27*tt(d)))
mal=lambda:np.concatenate([fil(np.sign(np.sin(2*np.pi*f*tt(.17))),1200)*np.linspace(1,.5,int(.17*SR)) for f in(230,174)])
paso=lambda:fil(rng.normal(size=int(.07*SR)),700)*np.exp(-50*tt(.07))
for c,o in(('p1',.42),('p2',.42),('p3',.42),('sol',.55),('cta',.4)):put(F,whoosh(.85),L[c]['a']-o,.5);put(F,pop(),L[c]['a']-o+.2,.25)
t=0
while t<L['gancho']['b']:put(F,tic(),t,.2);t+=.5
t=L['p1']['a']+.3;h=.32
while t<L['p1']['b']:put(F,tic(),t,.16);t+=h;h=max(.07,h*.88)
t=L['p1b']['a']
while t<L['p1b']['b']:put(F,tic(),t,.13);t+=.075
put(F,ding(1568),L['facil']['a']+.1,.16)
put(F,pop(),L['p1v']['a']+.45,.4);put(F,ding(1175),L['p1v']['a']+.5,.12);put(F,mal(),L['p1b']['a']+.15,.11)
for t in(L['p2']['a']+.5,L['p2']['a']+1.3,W('p2',8)-.05):
    for k in(0,.2):put(F,tono(880,.16,8)+tono(1108,.16,8),t+k,.09)
    put(F,vib(.4),t,.07)
put(F,mal(),W('p2',9)+.3,.2)
a,z=W('p3',6),W('p3',13)
for k in np.arange(a,z,.28):put(F,fil(rng.normal(size=int(.2*SR)),2500,'high')*np.sin(np.pi*tt(.2)/.2)**2,k,.05)
for k in range(10):put(F,tic(1500),a+.3+k*(z-a-.5)/10,.12)
put(F,mal(),W('p3',17),.14);put(F,mal(),W('p3b',3),.14)
for k in np.arange(L['p3b']['b']-1.0,L['riv']['a']+.4,.37):put(F,paso(),k,.45)
put(F,ding(1318),L['riv']['a']-.15,.2)
for k in range(6):put(F,tono(hz(84+[0,4,7,12,7,16][k]),.5,8),L['feli2']['a']+k*.09,.05)
x=tt(1.6);put(F,np.sin(2*np.pi*(190*x-42*x*x))*np.exp(-1.6*x)*np.minimum(1,x/.05),W('precio',6),.12)
put(F,pop(),L['sol']['a']+.75,.3);put(F,tic(1200),W('sol',7),.4);put(F,ding(1568),W('sol',7)+.55,.18)
ts=W('sol',12)+.05;tf=W('premio',2);tf=L['premio']['w'][2][1]+.2
for i in range(5):k=tf if i==4 else ts+i*(tf-ts)/4.4+.1;put(F,np.sin(2*np.pi*95*tt(.15))*np.exp(-25*tt(.15)),k,.5);put(F,tono(hz(76+i*2),.4,9),k,.1)
for k,m in enumerate((72,76,79,84,88)):put(F,tono(hz(m),.8,5),W('premio',5)-.2+k*.07,.1)
for k in range(8):put(F,tono(hz(91+(k*5)%12),.4,9),L['vfin']['a']+k*.07,.035)
u=L['cta']['a']-.1
for k in range(4):
    c=u+(np.pi/2+2*np.pi*k)/5.2
    if c<D-.3:put(F,fil(rng.normal(size=int(.09*SR)),1100,'high')*np.exp(-55*tt(.09)),c,.28)
put(F,ding(1046),u+.15,.16)
V=wavfile.read('voz.wav')[1].astype(float);V=np.pad(V,(0,max(0,N-len(V))))[:N]
env=np.convolve(np.abs(V),np.ones(8820)/8820,'same');duck=1-.55*np.minimum(1,env/.035)
M=fil(M,6500);fin=np.minimum(1,(D-np.arange(N)/SR)/.9);X=V*1.0+M/np.abs(M).max()*.17*duck*fin+F*.42*fin
X=np.tanh(X*1.5)/1.5;wavfile.write('mix.wav',SR,(X/np.abs(X).max()*.92*32767).astype(np.int16))
r=lambda y:20*np.log10(np.sqrt((y**2).mean())+1e-9);print('voz',r(V),'música',r(M/np.abs(M).max()*.17*duck),'efectos',r(F*.42))
