import wave,numpy as np,json,sys
def f0(p):
    with wave.open(p) as w: x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float); sr=w.getframerate()
    fr=int(.04*sr); out=[]
    for i in range(0,len(x)-fr,fr//2):
        s=x[i:i+fr]; 
        if np.sqrt(np.mean(s**2))<800: continue
        s=s-s.mean(); c=np.correlate(s,s,'full')[fr-1:]; lo,hi=int(sr/400),int(sr/70)
        k=lo+np.argmax(c[lo:hi]); 
        if c[k]>.3*c[0]: out.append(sr/k)
    return np.median(out) if out else 0
g=json.load(open('dialogo.json'))
for i in (map(int,sys.argv[1:]) if len(sys.argv)>1 else range(len(g))): print(i,g[i][0],round(f0(f'vt/{i:02d}.wav')))
