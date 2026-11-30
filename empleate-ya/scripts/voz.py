import json, os, subprocess, sys, time, urllib.request
KEY = os.environ['FISH_API_KEY']; MODEL = os.environ.get('FISH_MODEL', 's2.1-pro-free')
VOCES = {'ella': '054162b8fe8f492a95ea7f0f8d4514b6', 'el': 'ac3a6d071a1e402eb0455c69aa931d3b'}
g = json.load(open('dialogo.json', encoding='utf-8'))
os.makedirs('voz', exist_ok=True); os.makedirs('vt', exist_ok=True)
only = [int(x) for x in sys.argv[1:]] or range(len(g))
for i in only:
    who, t = g[i]
    for a in range(4):
        try:
            r = urllib.request.Request('https://api.fish.audio/v1/tts', json.dumps({'text': t, 'reference_id': VOCES[who], 'format': 'wav'}).encode(),
                {'Authorization': 'Bearer ' + KEY, 'Content-Type': 'application/json', 'model': MODEL})
            open(f'voz/{i:02d}.wav', 'wb').write(urllib.request.urlopen(r, timeout=120).read()); print(i, 'ok', flush=True); break
        except Exception as e: print(i, 'error', e); time.sleep(3)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'voz/{i:02d}.wav','-af',
        'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,aresample=44100','-ac','1',f'vt/{i:02d}.wav'], check=True)
