import json, os, subprocess, requests
G = json.load(open('guion.json')); K = os.environ['FISH_API_KEY']
os.makedirs('voz', exist_ok=True)
for i, e in enumerate(G['escenas']):
    w = f'voz/v{i:02d}.wav'
    if os.path.exists(w): continue
    for _ in range(3):
        r = requests.post('https://api.fish.audio/v1/tts', headers={'Authorization': 'Bearer ' + K, 'model': 's2.1-pro-free', 'Content-Type': 'application/json'},
                          json={'text': e['voz'], 'reference_id': G['voz'], 'format': 'mp3'}, timeout=180)
        if r.ok and len(r.content) > 4000: break
        print('reintento', i, r.status_code, r.text[:150])
    open(f'voz/v{i:02d}.mp3', 'wb').write(r.content)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'voz/v{i:02d}.mp3', '-af', 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,atempo=1.06', '-ac', '1', '-ar', '44100', w], check=True)
    print('ok', i, flush=True)
