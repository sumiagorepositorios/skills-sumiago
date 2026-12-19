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
b=60/96;A=[[57,60,64],[53,57,60],[55,60,64],[55,59,62]];hz=lambda m:440*2**((m-69)/12);sol=L['sumi']['a']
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
papel=lambda d=.18:fil(rng.normal(size=int(d*SR)),2600,'high')*np.sin(np.pi*tt(d)/d)**2
toque=lambda:fil(rng.normal(size=int(.05*SR)),1400)*np.exp(-70*tt(.05))*3
def cajon(t,v=.3):
    d=.5;x=fil(rng.normal(size=int(d*SR)),420)*np.sin(np.pi*tt(d)/d)*(.6+.4*np.sin(2*np.pi*23*tt(d)));put(F,x,t,v*3);put(F,np.sin(2*np.pi*80*tt(.18))*np.exp(-22*tt(.18)),t+d-.05,v*1.6)
for c,o in(('medias',.1),('duena',.12),('papel',.12),('sumi',.15),('like',.15),('uno',.12),('dos',.12),('tres',.12),('caro',.1),('premio',.1),('vacio',.15),('cta',.12)):put(F,whoosh(.45),L[c]['a']-o,.3);put(F,pop(),L[c]['a']-o+.22,.22)
tAb=W('cajon',6)-.15;cajon(tAb)
for i in range(8):put(F,papel(),tAb+.2+i*.06,.1);put(F,papel(.1),tAb+1.3+i*.05,.12)
for k in(W('medias',2),W('medias',5)):put(F,whoosh(.35),k-.1,.25);put(F,papel(),k,.12)
x=tt(.6);put(F,np.sin(2*np.pi*(330*x-120*x*x))*np.exp(-4*x),W('papel',3),.1)
for i in range(3):put(F,pop(),W('papel',10)+.1+i*.38,.28)
put(F,ding(1175),L['sumi']['a']+.75,.16);t=W('sumi',11)-.1
put(F,whoosh(.2),t+.4,.5);put(F,whoosh(.2),t+.62,.5);put(F,mal(),t+.45,.08)
t=W('like',10);put(F,toque(),t,.35);put(F,ding(1568),t+.02,.2)
for k in range(8):put(F,tono(hz(84+[0,4,7,12,16,12,19,24][k]),.4,9),t+.1+k*.07,.05)
def bip(t):put(F,tono(1760,.12,14),t,.16);put(F,tono(2217,.14,14),t+.09,.14)
bip(W('uno',4)+.75);bip(W('dos',4)+.5)
t=W('uno',9)
for k in range(9):put(F,tic(1800),t+.1+k*.07,.1)
put(F,toque(),W('uno',12),.3);put(F,ding(1318),W('uno',12),.15)
sello=lambda t:(put(F,np.sin(2*np.pi*95*tt(.15))*np.exp(-25*tt(.15)),t,.6),put(F,tono(hz(88),.5,8),t,.12))
sello(W('dos',11)-.1);t=W('tres',4)-.1;put(F,vib(.4),t,.07);put(F,ding(1760),t,.17)
for k in range(5):put(F,tono(hz(88+[0,4,7,12,16][k]),.4,9),L['caro']['a']+.1+k*.08,.05)
sello(W('premio',2)+.15);t=W('premio',5)-.1
for k,m in enumerate((72,76,79,84,88)):put(F,tono(hz(m),.8,5),t+.3+k*.07,.11)
put(F,fil(rng.normal(size=int(.5*SR)),3000,'high')*np.exp(-9*tt(.5)),t+.4,.1)
for k in range(5):put(F,tono(hz(96+[0,7,4,12,7][k]),.4,9),L['vacio']['a']+.2+k*.13,.035)
cajon(W('vacio',3)+.4)
t=W('cta',12);put(F,toque(),t,.35);put(F,ding(1568),t+.02,.2)
V=wavfile.read('voz.wav')[1].astype(float);V=np.pad(V,(0,max(0,N-len(V))))[:N]
env=np.convolve(np.abs(V),np.ones(8820)/8820,'same');duck=1-.55*np.minimum(1,env/.035)
M=fil(M,6500);fin=np.minimum(1,(D-np.arange(N)/SR)/.9);X=V*1.0+M/np.abs(M).max()*.17*duck*fin+F*.42*fin
X=np.tanh(X*1.5)/1.5;wavfile.write('mix.wav',SR,(X/np.abs(X).max()*.92*32767).astype(np.int16))
r=lambda y:20*np.log10(np.sqrt((y**2).mean())+1e-9);print('voz',r(V),'música',r(M/np.abs(M).max()*.17*duck),'efectos',r(F*.42))
