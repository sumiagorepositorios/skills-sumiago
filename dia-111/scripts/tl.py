import json,re,wave,unicodedata,difflib
from tts import L
n=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
def dur(i):
    w=wave.open(f'l{i}.wav');return w.getnframes()/w.getframerate()
D=[dur(i) for i in range(len(L))];TOT=64.0;TAIL=1.2
gap=(TOT-TAIL-.12-sum(D))/(len(L)-1);t=.12;out=[]
num={'doce':'12','dieciocho':'18','diecisiete':'17'}
for i,x in enumerate(L):
    W=x.split();A=json.load(open(f'a{i}.json'))['segments'];st=[None]*len(W)
    a=[n(s['text']) for s in A];b=[num.get(n(w),n(w)) for w in W]
    for o,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if o=='equal':
            for k in range(i2-i1):st[j1+k]=A[i1+k]['start']
        elif j2>j1:
            s0=A[i1]['start'] if i1<len(A) else D[i]-.3; e0=A[i2]['start'] if i2<len(A) else D[i]
            for k in range(j2-j1):st[j1+k]=s0+(e0-s0)*k/(j2-j1)
    out.append({'s':round(t,3),'e':round(t+D[i],3),'w':[{'t':w,'s':round(t+s,3)} for w,s in zip(W,st)]});t+=D[i]+gap
print('gap',gap);json.dump({'tot':TOT,'l':out},open('tl.json','w'),ensure_ascii=False)
for l in out:print(l['s'],' '.join(f"{w['t']}@{w['s']-l['s']:.2f}" for w in l['w']))
