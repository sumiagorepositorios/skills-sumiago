# Coloca cada frase de la toma de voz en su sitio y guarda tl.json + voz.wav (dura justo DUR para que el bucle pegue)
import json,subprocess,numpy as np,re
from scipy.io import wavfile
SR=44100;G=json.load(open('guion.json'));DUR=75.0;INI=.15;COLA=2.0
P=dict(gancho=0,google=.18,admin=.1,herr=.1,insta=.1,camp=.1,meta=.08,pres=.1,like=.2,frec=.2,prog=.1,ubic=.1,pub=.1,boton=.1,fin=.1,cta=.2)
norm=lambda x:re.sub(r'\W','',x).lower();v=1.06
def au(v):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voz/N.mp3','-af',f'atempo={v}','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
def armar(v):
    A=au(v);S=[dict(w=x['w'],a=x['a']/v,b=x['b']/v) for x in json.load(open('voz/N.json'))];k=0;L=[]
    for c,_,t in G['lineas']:
        tok=re.sub(r'\[.*?\]','',t).split();s=S[k:k+len(tok)]
        assert [norm(x['w']) for x in s]==[norm(x) for x in tok],(c,tok,s)
        pre=S[k-1]['b'] if k else 0;a=max(0,(pre+s[0]['a'])/2,s[0]['a']-.1);k+=len(tok)
        b=max(s[-1]['b']+.05,min(s[-1]['b']+.75,S[k]['a']-.1)) if k<len(S) else min(len(A)/SR,s[-1]['b']+.2)
        L.append((c,tok,s,a,A[int(a*SR):int(b*SR)].copy()))
    return L
for _ in range(4):
    L=armar(v);n=sum(len(l[4]) for l in L)/SR;v=round(v*n/(DUR-INI-COLA-sum(P.values())),4)
L=armar(v);print('velocidad',v);out=np.zeros(int(DUR*SR),np.float32);t=INI;R=[]
for c,tok,s,a,x in L:
    t+=P[c];f=int(.012*SR);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);i=int(t*SR);x=x[:len(out)-i];out[i:i+len(x)]+=x
    R.append(dict(c=c,a=round(t,3),b=round(t+len(x)/SR,3),w=[[w,round(t+y['a']-a,3),round(t+y['b']-a,3)] for w,y in zip(tok,s)]));print(f'{c:8}{t:6.2f}{t+len(x)/SR:7.2f}');t+=len(x)/SR
json.dump(dict(dur=DUR,L=R),open('tl.json','w'),ensure_ascii=False);wavfile.write('voz.wav',SR,np.clip(out,-1,1))
