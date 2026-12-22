import json,re,subprocess,wave,unicodedata,difflib
L=json.load(open('guion.json'))
n=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
def dur(i):
    w=wave.open(f'l{i}.wav');return w.getnframes()/w.getframerate()
D=[dur(i) for i in range(11)]
TOT=64.0;TAIL=1.75
gap=(TOT-TAIL-.12-sum(D))/10
t=.12;out=[]
for i,x in enumerate(L):
    W=x.split();A=json.load(open(f'a{i}.json'))['segments']
    if i==6: pass
    st=[None]*len(W)
    a=[n(s['text']) for s in A];b=[{'tres':'3','diez':'10'}.get(n(w),n(w)) for w in W]
    if i==6: b=['3' if q=='3' else q for q in b]
    for o,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if o=='equal':
            for k in range(i2-i1):st[j1+k]=A[i1+k]['start']
        elif j2>j1:
            s0=A[i1]['start'] if i1<len(A) else D[i]; e0=A[i2]['start'] if i2<len(A) else D[i]
            for k in range(j2-j1):st[j1+k]=s0+(e0-s0)*k/(j2-j1)
    ws=[{'t':w,'s':round(t+s,3)} for w,s in zip(W,st)]
    if i==9: ws[6]['s']=round(t+2.08,3)
    if i==6: ws[14]['s']=round(t+3.72,3);ws[15]['s']=round(t+3.86,3)
    out.append({'s':round(t,3),'e':round(t+D[i],3),'w':ws});t+=D[i]+gap
print('gap',gap);json.dump({'tot':TOT,'l':out},open('tl.json','w'),ensure_ascii=False)
for l in out:print(l['s'],[(w['t'],round(w['s']-l['s'],2)) for w in l['w']])
