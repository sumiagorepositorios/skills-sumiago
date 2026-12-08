# Genera la narración con Fish Audio (voz Presentador), una frase por archivo: s1.wav … s14.wav
# Uso: FISH_AUDIO_API_KEY=tu_clave python voz.py
import json, os, subprocess, urllib.request
K = os.environ['FISH_AUDIO_API_KEY']; VOZ = os.environ.get('FISH_VOICE', '6d13d023d0f44401a6070bdfde9ef620')
for i, t in enumerate(json.load(open('seg.json')), 1):
    r = urllib.request.Request('https://api.fish.audio/v1/tts', data=json.dumps({'text': t, 'reference_id': VOZ, 'format': 'mp3'}).encode(),
                               headers={'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'model': 's1'})
    open(f's{i}.mp3', 'wb').write(urllib.request.urlopen(r, timeout=120).read())
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', f's{i}.mp3', '-af', 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse', '-ar', '44100', '-ac', '1', f's{i}.wav'])
    print(f's{i} listo')
