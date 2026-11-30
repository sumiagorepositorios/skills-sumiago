import sherpa_onnx as so, numpy as np, wave, json, difflib, re, unicodedata
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    s=s.replace('.com',' com'); return re.findall(r'[a-z0-9]+',s)
m='modelos/sherpa-onnx-whisper-small/'
r=so.OfflineRecognizer.from_whisper(encoder=m+'small-encoder.int8.onnx',decoder=m+'small-decoder.int8.onnx',tokens=m+'small-tokens.txt',language='es',task='transcribe',num_threads=2)
w=wave.open('v16.wav'); x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
L=json.load(open('lineas.json'))
def tx(c):
    s=r.create_stream(); s.accept_waveform(16000,x[int(c*16000):int((c+2.2)*16000)]); r.decode_stream(s); return norm(s.result.text)
sim=lambda a,b: difflib.SequenceMatcher(None,a,b).ratio()
for li,l in enumerate(L):
    if 'ref' in l: continue
    lw=norm(l['txt'])[:2]; found=None; log=[]
    for c in np.arange(l['t0']-1.0,l['t0']+0.76,0.25):
        ws=tx(c); log.append((round(c,2),' '.join(ws[:3])))
        if ws and sim(ws[0],lw[0])>=.6 and (len(ws)<2 or len(lw)<2 or sim(ws[1],lw[1])>=.5):
            found=round(float(c),2); break
    l['ref']=found; print(li,l['t0'],found,l['txt'][:30],log[-2:] if found else log,flush=True)
    json.dump(L,open('lineas.json','w'),ensure_ascii=False)
