# Música de fondo propia (sin derechos), 112 bpm, mono 44.1 kHz float32 → musica.f32
import numpy as np
SR=44100; D=90; t=np.arange(SR*D)/SR; b=60/112; y=np.zeros_like(t)
def env(n,a=.005,r=.25): x=np.arange(n)/SR; return np.minimum(x/a,1)*np.exp(-x/r)
ch=[[220,277.2,329.6],[196,246.9,293.7],[174.6,220,261.6],[196,246.9,293.7]]
for i in range(int(D/b)):
    s=int(i*b*SR); c=ch[(i//8)%4]; n=int(b*SR)
    k=env(int(.25*SR),.002,.08)*np.sin(2*np.pi*np.cumsum(np.linspace(120,45,int(.25*SR)))/SR); y[s:s+len(k)]+=.9*k[:len(y)-s]
    h=env(int(.06*SR),.001,.015)*np.random.randn(int(.06*SR)); o=s+n//2; y[o:o+len(h)]+=.25*h[:len(y)-o]
    for j,f in enumerate(c):
        x=np.arange(n)/SR; y[s:s+n]+=.07*np.sin(2*np.pi*f*x)*env(n,.02,.6)[:n]
    a=int(s+(i%2)*n/2); f=c[i%3]*2; x=np.arange(int(.2*SR))/SR; p=.12*np.sin(2*np.pi*f*x)*env(len(x),.002,.07); y[a:a+len(p)]+=p[:len(y)-a]
y=np.tanh(y*1.2); y/=np.abs(y).max()/0.8; y.astype('<f4').tofile('musica.f32'); print('musica.f32')
