import json,re,subprocess
T=json.load(open('timing.json')); P=json.load(open('frases.json'))
out=[]
for s,txt in zip(T['segs'],P):
    i=s['i']; dur=s['end']-s['start']
    r=subprocess.run(['ffmpeg','-i',f'voz/t{i:02d}.wav','-af','silencedetect=noise=-38dB:d=0.09','-f','null','-'],capture_output=True,text=True).stderr
    st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',r)]; en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',r)]
    sil=[(a,b) for a,b in zip(st,en) if a>0.05 and b<dur-0.05]
    clauses=[c.strip() for c in re.split(r'(?<=[,;:.?])\s+',txt) if c.strip()]
    k=len(clauses)-1
    cut=sorted(sorted(sil,key=lambda x:-(x[1]-x[0]))[:k])
    bounds=[]
    if len(cut)==k:
        prev=0
        for c in cut: bounds.append((prev,c[0])); prev=c[1]
        bounds.append((prev,dur))
    else:
        L=sum(len(c) for c in clauses); prev=0
        for c in clauses: d=dur*len(c)/L; bounds.append((prev,prev+d)); prev+=d
    for c,(a,b) in zip(clauses,bounds):
        ws=c.split(); W=[len(w)+2 for w in ws]; tot=sum(W); x=a
        for w,l in zip(ws,W):
            d=(b-a)*l/tot; out.append({'w':w,'t0':round(s['start']+x,3),'t1':round(s['start']+x+d,3),'p':i}); x+=d
json.dump(out,open('words.json','w'),ensure_ascii=False)
print(len(out)); print([ (o['w'],o['t0']) for o in out[:30]])
