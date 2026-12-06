import numpy as np, soundfile as sf, subprocess, json
SR=44100; TEMPO=1.07; GAP=0.22; LEAD=0.3
segs=[]; t=LEAD; parts=[]
for i in range(13):
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'voz/{i:02d}.mp3','-af',f'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,atempo={TEMPO}','-ac','1','-ar',str(SR),f'voz/t{i:02d}.wav'])
    a,_=sf.read(f'voz/t{i:02d}.wav',dtype='float32')
    segs.append({'i':i,'start':round(t,3),'end':round(t+len(a)/SR,3)})
    parts.append((t,a)); t+=len(a)/SR+GAP
total=t+1.2
v=np.zeros(int(total*SR),dtype=np.float32)
for s,a in parts: v[int(s*SR):int(s*SR)+len(a)]+=a
sf.write('voz_full.wav',v,SR)
json.dump({'segs':segs,'total':round(total,3)},open('timing.json','w'),indent=1)
print(total); [print(s) for s in segs]
