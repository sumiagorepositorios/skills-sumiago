# Une la voz sin silencios largos -> voz.wav y tl.json (tiempo de cada palabra). Deja 3 s al final para el logo.
import json,re,subprocess,numpy as np
from scipy.io import wavfile
SR=44100;G=json.load(open('guion.json'));V=1.05;PAUSA=.14;FIN=3.0;n=lambda x:re.sub(r'\W','',x).lower()
A=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voz/N.mp3','-af',f'atempo={V}','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
S=[dict(w=x['w'],a=x['a']/V,b=x['b']/V) for x in json.load(open('voz/N.json'))];k=0;t=.15;out=np.zeros(int(400*SR),np.float32);R=[]
for c,_,txt in G['lineas']:
    tok=re.sub(r'\[.*?\]','',txt).split();s=[]
    for i,w in enumerate(tok):  # Fish a veces no devuelve el tiempo de una palabra (p. ej. «punto» com)
        if k<len(S) and n(S[k]['w'])==n(w):s.append(S[k]);k+=1
        elif s and i+1<len(tok) and k<len(S) and n(S[k]['w'])==n(tok[i+1]):s.append(dict(w=w,a=s[-1]['b'],b=s[-1]['b']+.02))
        else:raise SystemExit(f'No coincide la voz con el guion en {c}: {w}')
    a=max(0,s[0]['a']-.08,(ant+s[0]['a'])/2 if R else 0);ant=s[-1]['b'];b=min(s[-1]['b']+.6,S[k]['a']-.06) if k<len(S) else min(len(A)/SR,s[-1]['b']+.3);b=max(b,s[-1]['b']+.04)
    x=A[int(a*SR):int(b*SR)].copy();f=int(.012*SR);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);i=int(t*SR);out[i:i+len(x)]+=x
    R.append(dict(c=c,a=round(t,3),b=round(t+len(x)/SR,3),w=[[w,round(t+y['a']-a,3),round(t+y['b']-a,3)] for w,y in zip(tok,s)]));t+=len(x)/SR+PAUSA
D=round(t+FIN,2);json.dump(dict(dur=D,L=R),open('tl.json','w'),ensure_ascii=False);wavfile.write('voz.wav',SR,out[:int(D*SR)]);print('duración',D)
