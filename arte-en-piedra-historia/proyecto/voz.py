import json,subprocess,sys,os
K=os.environ['FISH_API_KEY']
A="""Hay casas por las que pasas de largo… y casas que te hacen frenar.
Esta lo tenía todo: techo, puertas, ventanas. Pero le faltaba algo. ¡Carácter!
Entonces llegó la primera piedra. Y la segunda. ¡Y todas las demás!
Y la casa de siempre… dejó de ser la de siempre.
Aquí no hay magia. Hay manos que moldean cada pieza, una por una.
¿El color? Lo eliges tú. Negro, dorado, café. Una pared que no existe en ningún catálogo.
Y si cambió la pared… ¿por qué no el camino? ¿Por qué no el piso?
Porque la pintura se mira. La piedra se toca, se siente, y se queda contigo.
Hasta que un día, alguien frena frente a tu casa y pregunta: ¿quién te hizo eso?
Arte en Piedra."""
B="""Y si deseas dar a conocer tu negocio, visita el enlace de mi perfil, que en Sumiago tienes productos y herramientas para llevar tu emprendimiento o negocio a otro nivel."""
def tts(txt,v,out,model='s1'):
    r=subprocess.run(['curl','-sS','-m','120','-o',out,'-w','%{http_code}','https://api.fish.audio/v1/tts','-H','Authorization: Bearer '+K,'-H','Content-Type: application/json','-H','model: '+model,'-d',json.dumps(dict(text=txt,reference_id=v,format='wav',normalize=True,temperature=0.8,top_p=0.8))],capture_output=True,text=True);print(out,r.stdout,r.stderr)
import numpy as np,re
A=A.replace("Aquí no hay magia","Una clienta la vio y dijo: quiero eso, pero a mi manera. Con mis colores. Con mi estilo.\nAquí no hay magia")
V='3f45a7fd7a614655a61eb7027b955783'
tts(A,V,'n_a.wav');tts(B,V,'v_loc_b.wav')
SR=44100
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
def tight(x,mx):
    h=441;n=len(x)//h;r=np.sqrt((x[:n*h].reshape(n,h)**2).mean(1));q=r<0.012
    keep=np.ones(n,bool);i=0
    while i<n:
        if q[i]:
            j=i
            while j<n and q[j]: j+=1
            m=int(mx*100)
            if i==0: keep[:max(0,j-5)]=0
            elif j==n: keep[i+12:]=0
            elif j-i>m: keep[i+m//2:j-(m-m//2)]=0
            i=j
        else: i+=1
    segs=[];i=0;out=np.zeros(0,np.float32)
    while i<n:
        if keep[i]:
            j=i
            while j<n and keep[j]: j+=1
            s=x[i*h:j*h].copy();f=min(200,len(s)//2);s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f);out=np.concatenate([out,s]);i=j
        else: i+=1
    return out
a=tight(load('n_a.wav'),.34);b=tight(load('v_loc_b.wav'),.3)
gap=np.zeros(int(.45*SR),np.float32)
x=np.concatenate([a,gap,b]);print(len(a)/SR,len(b)/SR)
x.tofile('n.f32')
T=59.0-0.15; sp=len(x)/SR/T; print('speed',sp)
subprocess.run(f'ffmpeg -v error -y -f f32le -ar {SR} -ac 1 -i n.f32 -af "atempo={sp:.5f},highpass=f=70,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1:g=3,treble=g=2:f=9000,acompressor=threshold=-20dB:ratio=3.5:attack=6:release=90:makeup=4,adelay=150,alimiter=limit=0.9" voice.flac',shell=True,check=True)
subprocess.run('ffmpeg -v error -y -i voice.flac -ar 16000 voice.mp3',shell=True)
r=subprocess.run(['curl','-sS','https://api.fish.audio/v1/asr','-H','Authorization: Bearer '+K,'-F','audio=@voice.mp3','-F','language=es','-F','ignore_timestamps=false'],capture_output=True,text=True).stdout
S=json.loads(r)['segments']
lines=A.split('\n')+[B];W=[(w,i) for i,l in enumerate(lines) for w in l.split()]
norm=lambda s:re.sub(r'\W','',s.lower())
import difflib
sm=difflib.SequenceMatcher(None,[norm(w) for w,_ in W],[norm(s['text']) for s in S],autojunk=False)
t=[None]*len(W)
for a0,b0,n in sm.get_matching_blocks():
    for k in range(n): t[a0+k]=(S[b0+k]['start'],S[b0+k]['end'])
print('missing',[W[i] for i in range(len(W)) if t[i] is None], len(S),len(W))
for i in range(len(W)):
    if t[i] is None:
        p=t[i-1][1];nx=next((t[j][0] for j in range(i+1,len(W)) if t[j]),p+.3);t[i]=(p,max(p+.1,nx))
out=[dict(w=w,l=l,s=t[i][0],e=t[i][1]) for i,(w,l) in enumerate(W)]
json.dump(out,open('words.json','w'),ensure_ascii=False)
for i in range(len(lines)):
    q=[o for o in out if o['l']==i];print(i,' '.join(f"{o['w']}@{o['s']:.2f}" for o in q),q[-1]['e'])
