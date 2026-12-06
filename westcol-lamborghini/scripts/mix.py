import numpy as np, soundfile as sf, json
SR=44100
v,_=sf.read('voz_full.wav',dtype='float32'); T=json.load(open('timing.json')); Wd=json.load(open('words.json'))
N=int(69.867*SR); v=np.pad(v,(0,max(0,N-len(v))))[:N]
t=np.arange(N)/SR
# música: acordes Am F C G, 92 bpm
bpm=92; beat=60/bpm; bar=beat*4
chords=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]
f=lambda m:440*2**((m-69)/12)
mus=np.zeros(N,dtype=np.float32)
nb=int(len(t)/SR/bar)+1
for b in range(nb):
    c=chords[b%4]; s=int(b*bar*SR); e=min(N,int((b+1)*bar*SR)); tt=np.arange(e-s)/SR
    env=np.minimum(1,tt/0.3)*np.exp(-tt*0.35)
    for m in c: mus[s:e]+=0.05*np.sin(2*np.pi*f(m)*tt)*env+0.02*np.sin(2*np.pi*f(m+12)*tt)*env
    for k in range(4):  # bajo y kick
        ks=s+int(k*beat*SR); kt=np.arange(int(0.25*SR))/SR; ke=min(N,ks+len(kt))
        if ks>=N: break
        mus[ks:ke]+=(0.25*np.sin(2*np.pi*(50+80*np.exp(-kt*30))*kt)*np.exp(-kt*12))[:ke-ks]
        mus[ks:ke]+=(0.07*np.sin(2*np.pi*f(c[0]-24)*kt)*np.exp(-kt*4))[:ke-ks]
        hs=ks+int(beat/2*SR); ht=np.arange(int(0.05*SR))/SR; he=min(N,hs+len(ht))
        if hs<N: mus[hs:he]+=(0.03*np.random.randn(len(ht))*np.exp(-ht*80))[:he-hs]
mus*=0.35
# efectos
fx=np.zeros(N,dtype=np.float32)
def add(at,sig):
    s=int(at*SR); e=min(N,s+len(sig)); 
    if 0<=s<N: fx[s:e]+=sig[:e-s]
def whoosh(d=0.35):
    tt=np.arange(int(d*SR))/SR; n=np.random.randn(len(tt)); 
    from numpy import convolve
    k=np.ones(30)/30; n=convolve(n,k,'same'); env=np.sin(np.pi*tt/d)**2
    return (0.25*n*env).astype(np.float32)
def pop_():
    tt=np.arange(int(0.12*SR))/SR; return (0.22*np.sin(2*np.pi*(900-500*tt/0.12)*tt)*np.exp(-tt*35)).astype(np.float32)
def ding():
    tt=np.arange(int(0.9*SR))/SR; return (0.18*(np.sin(2*np.pi*1568*tt)+0.6*np.sin(2*np.pi*2093*tt))*np.exp(-tt*4)).astype(np.float32)
bounds=[s['start'] for s in T['segs'][1:]]
def at(w,n=1):
    c=0
    for x in Wd:
        if ''.join(ch for ch in x['w'].lower() if ch.isalnum())==w:
            c+=1
            if c==n: return x['t0']
for b in bounds+[at('convertirse'),at('trabajaba')]: add(b-0.18,whoosh())
for w in ['lamborghini','25','mamá','abuela','minecraft','2020','trabajo','empleo','90','kick','boxeo','música','ropa','negocios','producto','servicio','quién','sumiago','perfil']:
    x=at(w); 
    if x: add(x,pop_())
add(T['segs'][7]['start']+2.6,ding()); add(at('sumiago'),ding())
# ducking de la música bajo la voz
envv=np.convolve(np.abs(v),np.ones(4410)/4410,'same'); duck=1-0.45*np.clip(envv/0.05,0,1)
out=v*1.0+mus*duck+fx*0.8
out=out/max(1e-6,np.max(np.abs(out)))*0.95
sf.write('mix.wav',out.astype(np.float32),SR)
