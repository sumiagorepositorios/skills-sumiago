import json, re, unicodedata, difflib
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    s=s.replace('.com',' com'); return re.findall(r'[a-z0-9]+',s)
st=[];lines=[]
for blk,b in enumerate(open('letra.txt').read().strip().split('\n\n')):
    for ln in b.split('\n'): lines.append((blk,ln))
tok=[];own=[]
for li,(b,ln) in enumerate(lines):
    for w in norm(ln): tok.append(w); own.append(li)
win=json.load(open('win.json'))
def sim(a,b): return difflib.SequenceMatcher(None,a,b).ratio()
occ={i:[] for i in range(len(tok))}
pos=0
for t,txt in win:
    ws=norm(txt)
    if not ws or 'musica' in ws or 'silencio' in ws: continue
    # local alignment in lyric range [pos-15, pos+40]
    lo=max(0,pos-15); hi=min(len(tok),pos+45)
    best=(0,None)
    for s in range(lo,hi):
        sc=0;m=[];j=s
        for k,w in enumerate(ws):
            # greedy: match w to tok[j] or tok[j+1]
            for d in (0,1):
                if j+d<len(tok) and sim(w,tok[j+d])>=.6: m.append(j+d); j=j+d+1; sc+=1; break
        if sc>best[0]: best=(sc,m)
    if best[0]>=2:
        for i in best[1]: occ[i].append(t)
        pos=max(pos,best[1][0])
est={}
for i,ts in occ.items():
    if len(ts)>=1: est[i]=min(max(ts)+0.3, min(ts)+3.9)
# isotonic (non-decreasing) fill
import numpy as np
idx=sorted(est); vals=[est[i] for i in idx]
# PAV
blocks=[[v,1] for v in vals]; out=[]
for v in vals:
    out.append([v,1])
    while len(out)>1 and out[-2][0]>out[-1][0]:
        a=out.pop(); b=out.pop(); out.append([(a[0]*a[1]+b[0]*b[1])/(a[1]+b[1]),a[1]+b[1]])
iso=[]
for v,n in out: iso+= [v]*n
T=np.interp(range(len(tok)),idx,iso)
res=[]
for li,(b,ln) in enumerate(lines):
    ws=[T[i] for i in range(len(tok)) if own[i]==li]
    res.append({'b':b,'txt':ln,'t0':round(float(ws[0]),2),'tw':[round(float(x),2) for x in ws]})
for r in res: print(r['t0'], r['txt'])
json.dump(res,open('lineas.json','w'),ensure_ascii=False)
print(len(est),len(tok))
