# Música y efectos hechos con código + voz -> mix.wav
import json,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
SR=44100;T=json.load(open('tl.json'));G=json.load(open('guion.json'));N=int(T['dur']*SR);r=np.random.default_rng(3);M=np.zeros(N);F=np.zeros(N)
tt=lambda d:np.arange(int(d*SR))/SR;hz=lambda m:440*2**((m-69)/12);fil=lambda x,f,k='low':sosfilt(butter(2,f,k,fs=SR,output='sos'),x)
def put(B,x,t,v=1):
    i=max(0,int(t*SR));x=x[:max(0,N-i)];B[i:i+len(x)]+=x*v
AC=[[57,60,64],[53,57,60],[60,64,67],[55,59,62]] if G['tema']!='claro' else [[60,64,67],[55,59,62],[57,60,64],[53,57,60]]
for i in range(int(T['dur']/.5)):
    t=i*.5;c=AC[(i//4)%4]
    if i%4==0:x=tt(2.1);put(M,sum(np.sin(2*np.pi*hz(m)*x) for m in c)*np.minimum(1,x/.3)*np.minimum(1,(2.1-x)/.4),t,.05)
    x=tt(.35)
    if i%2==0:put(M,np.sin(2*np.pi*(50*x+18*(1-np.exp(-30*x))))*np.exp(-11*x),t,.32)
    else:put(M,fil(r.normal(size=len(x)),1800,'high')*np.exp(-40*x),t,.05)
    put(M,np.sin(2*np.pi*hz(c[i%3]+12)*x)*np.exp(-9*x),t+.25,.06)
pop=lambda:np.sin(2*np.pi*(500*tt(.12)+2600*tt(.12)**2))*np.exp(-28*tt(.12))
def who():x=tt(.45);k=x/.45;return fil(r.normal(size=len(x)),1600)*np.sin(np.pi*k)**2
for l in T['L']:
    put(F,who(),l['a']-.35,.35);put(F,pop(),l['a'],.35)
    for j in range(1,min(5,len(G['escenas'][l['c']]['piezas'])+2)):put(F,pop(),l['a']+j*.2,.2)
x=tt(1.2)
for m in(72,76,79,84):put(F,np.sin(2*np.pi*hz(m)*x)*np.exp(-4*x),T['L'][-1]['b']+.2+(m-72)*.012,.12)
V=wavfile.read('voz.wav')[1].astype(float)[:N];V=np.pad(V,(0,N-len(V)));V*=.16/np.sqrt((V[np.abs(V)>.01]**2).mean());e=fil(np.abs(V),4);M*=.55/(1+9*np.clip(e,0,1))
y=np.tanh(V+M+F*.5);wavfile.write('mix.wav',SR,(y/max(1,np.abs(y).max()/.9)*32767).astype(np.int16));print('mix.wav')
