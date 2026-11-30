"""Voz del narrador por frase con Fish Audio -> vt/NN.wav. Clave en la variable FISH_API_KEY (nunca en archivos)."""
import json, os, sys, urllib.request, wave
import numpy as np

G = json.load(open('guion.json', encoding='utf-8'))
KEY = os.environ['FISH_API_KEY']
MODELO = os.environ.get('FISH_MODEL', 's2.1-pro-free')
os.makedirs('vt', exist_ok=True)
solo = [int(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else None
for i, e in enumerate(G['escenas']):
    if solo is not None and i not in solo: continue
    body = json.dumps({'text': e['voz'], 'reference_id': G['voz'], 'format': 'wav', 'latency': 'normal'}).encode()
    rq = urllib.request.Request('https://api.fish.audio/v1/tts', data=body, headers={
        'Authorization': 'Bearer ' + KEY, 'Content-Type': 'application/json', 'model': MODELO})
    with urllib.request.urlopen(rq, timeout=180) as r:
        b = r.read()
    # Fish manda el WAV en streaming (cabecera con tamaño falso): se reescribe y se quitan silencios
    k = b.find(b'data') + 8
    a = np.frombuffer(b[k:k + ((len(b) - k) // 2) * 2], np.int16)
    idx = np.where(np.abs(a.astype(float)) > 600)[0]
    a = a[max(0, idx[0] - 1500):min(len(a), idx[-1] + 3000)]
    with wave.open(f'vt/{i:02d}.wav', 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100); w.writeframes(a.tobytes())
    print(i, e['id'], 'ok', flush=True)
