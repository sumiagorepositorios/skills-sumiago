# Corta la toma única de la narradora por frases, coloca los diálogos y guarda tl.json + voz.wav
import json,subprocess,numpy as np,re
from scipy.io import wavfile
SR=44100;G=json.load(open('guion.json'));P=G['pausas'];DUR=G['dur']
V=1.05  # velocidad de la narradora
def au(f,v=1):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',f'atempo={v}','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
N=au('voz/N.mp3',V);S=[dict(w=x['w'],a=x['a']/V,b=x['b']/V) for x in json.load(open('voz/N.json'))];k=0;L=[]
for c,q,t in G['lineas']:
    tok=t.split()
    if q=='N':
        s=S[k:k+len(tok)];norm=lambda x:re.sub(r'\W','',x).lower()
        assert [norm(x['w']) for x in s]==[norm(x) for x in tok],(c,tok,[x['w'] for x in s])
        a=max(0,(S[k-1]['b']+s[0]['a'])/2 if k else 0);a=max(a,s[0]['a']-.12);k+=len(tok)
        b=s[-1]['b']+.16;b=min(b,(s[-1]['b']+S[k]['a'])/2) if k<len(S) else len(N)/SR;x=N[int(a*SR):int(b*SR)]
    else:
        x=au(f'voz/{c}.mp3');s=json.load(open(f'voz/{c}.json'));a=0
        assert len(s)==len(tok),(c,[y['w'] for y in s])
    x=x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.12
    L.append([c,q,tok,s,a,x])
out=np.zeros(int((DUR+20)*SR),np.float32);t=.25;R=[]
for c,q,tok,s,a,x in L:
    t+=P.get(c,0);f=int(.012*SR);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f)
    i=int(t*SR);out[i:i+len(x)]+=x[:len(out)-i]
    R.append(dict(c=c,q=q,a=round(t,3),b=round(t+len(x)/SR,3),w=[[w,round(t+y['a']-a,3),round(t+y['b']-a,3)] for w,y in zip(tok,s)]));t+=len(x)/SR
print('fin de la voz',round(t,2),'de',DUR)
for r in R:print(r['c'],r['a'],r['b'])
json.dump(dict(dur=DUR,clave=G['clave'],L=R),open('tl.json','w'),ensure_ascii=False)
wavfile.write('voz.wav',SR,np.clip(out[:int(DUR*SR)],-1,1))
