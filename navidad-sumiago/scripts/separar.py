"""Separa la voz de la música (Spleeter de sherpa-onnx). Uso: python separar.py cancion.mp3  -> v16.wav (voz, 16 kHz)"""
import sys, subprocess, wave, numpy as np, sherpa_onnx as so
M = 'modelos/sherpa-onnx-spleeter-2stems-fp16/'
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', sys.argv[1], '-ar', '44100', '-ac', '2', 's44.wav'], check=True)
sep = so.OfflineSourceSeparation(so.OfflineSourceSeparationConfig(model=so.OfflineSourceSeparationModelConfig(
    spleeter=so.OfflineSourceSeparationSpleeterModelConfig(vocals=M + 'vocals.fp16.onnx', accompaniment=M + 'accompaniment.fp16.onnx'), num_threads=2)))
w = wave.open('s44.wav'); d = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).reshape(-1, 2).T.astype(np.float32) / 32768
out = sep.process(sample_rate=44100, samples=np.ascontiguousarray(d))
v = np.array(out.stems[0].data).mean(0)
o = wave.open('voc.wav', 'wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(out.sample_rate); o.writeframes((np.clip(v, -1, 1) * 32767).astype(np.int16).tobytes()); o.close()
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', 'voc.wav', '-ar', '16000', '-ac', '1', 'v16.wav'], check=True)
print('listo: v16.wav')
