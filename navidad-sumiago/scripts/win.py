import sherpa_onnx as so, numpy as np, wave, json
m='modelos/sherpa-onnx-whisper-small/'
r=so.OfflineRecognizer.from_whisper(encoder=m+'small-encoder.int8.onnx',decoder=m+'small-decoder.int8.onnx',tokens=m+'small-tokens.txt',language='es',task='transcribe',num_threads=2)
w=wave.open('v16.wav'); x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
out=[]
for t in np.arange(0,170,1.0):
    s=r.create_stream(); s.accept_waveform(16000,x[int(t*16000):int((t+4)*16000)]); r.decode_stream(s)
    out.append([float(t),s.result.text]); json.dump(out,open('win.json','w'),ensure_ascii=False)
print('fin')
