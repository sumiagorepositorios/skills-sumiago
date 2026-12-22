# Corta la toma única de cada personaje por frases, las coloca en orden y guarda tl.json + voz.wav
import json,subprocess,numpy as np,re
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
SR=44100;G=json.load(open('guion.json'));P=G['pausas'];DUR=G['dur'];COLA=1.1
V={'N':1.14,'J':1.14,'P':1.14,'K':1.08}   # velocidad de cada voz; la del narrador se ajusta sola para llegar a DUR
FONO={'ped1','kik'}                      # frases que suenan "por teléfono"
norm=lambda x:re.sub(r'\W','',x).lower()
def au(f,v=1):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',f'atempo={v}','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
def armar():
    A={q:au(f'voz/{q}.mp3',V[q]) for q in V};S={q:[dict(w=x['w'],a=x['a']/V[q],b=x['b']/V[q]) for x in json.load(open(f'voz/{q}.json'))] for q in V};k=dict.fromkeys(V,0);L=[]
    for c,q,t in G['lineas']:
        tok=re.sub(r'\[.*?\]','',t).split();s=S[q][k[q]:k[q]+len(tok)]
        assert [norm(x['w']) for x in s]==[norm(x) for x in tok],(c,tok,[x['w'] for x in s])
        i=k[q];pre=S[q][i-1]['b'] if i else 0;a=max(0,(pre+s[0]['a'])/2,s[0]['a']-.12);i=k[q]=i+len(tok)
        b=s[-1]['b']+.2
        b=min(b,(s[-1]['b']+S[q][i]['a'])/2) if i<len(S[q]) else len(A[q])/SR
        x=A[q][int(a*SR):int(b*SR)].copy();x=x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.12
        if c in FONO:y=sosfilt(butter(3,(320,3300),'band',fs=SR,output='sos'),x);x=(y*1.5+x*.25).astype(np.float32)
        L.append([c,q,tok,s,a,x])
    return L
for _ in range(4):
    L=armar();tot=.2+sum(P.values())+sum(len(l[5]) for l in L)/SR;nar=sum(len(l[5]) for l in L if l[1]=='N')/SR;V['N']=round(V['N']*nar/(nar-(tot-(DUR-COLA))),4)
L=armar();print('velocidad',V)
out=np.zeros(int((DUR+20)*SR),np.float32);t=.2;R=[]
for c,q,tok,s,a,x in L:
    t+=P.get(c,0);f=int(.012*SR);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f)
    i=int(t*SR);out[i:i+len(x)]+=x[:len(out)-i]
    e=x[:len(x)//800*800].reshape(-1,800);p=[]
    for j in range(0,len(x)-2048,1024):
        z=x[j:j+2048]-x[j:j+2048].mean()
        if np.sqrt((z**2).mean())<.04:continue
        r=np.correlate(z,z,'full')[2047:];m=np.argmax(r[100:630])+100
        if r[m]>.55*r[0]:p.append(SR/m)
    print(f'{c:7}{q} {t:6.2f} {t+len(x)/SR:6.2f}  tono {np.median(p) if p else 0:.0f}')
    R.append(dict(c=c,q=q,a=round(t,3),b=round(t+len(x)/SR,3),w=[[w,round(t+y['a']-a,3),round(t+y['b']-a,3)] for w,y in zip(tok,s)]));t+=len(x)/SR
print('fin de la voz',round(t,2),'de',DUR)
v=out[:int(DUR*SR)];n=SR//30;env=np.sqrt((v[:len(v)//n*n].reshape(-1,n)**2).mean(1));env=np.convolve(env,[.25,.5,.25],'same');env=[round(float(x),2) for x in np.clip(env/.17,0,1)]
json.dump(dict(env=env,dur=DUR,clave=G['clave'],L=R),open('tl.json','w'),ensure_ascii=False)
wavfile.write('voz.wav',SR,np.clip(out[:int(DUR*SR)],-1,1))
