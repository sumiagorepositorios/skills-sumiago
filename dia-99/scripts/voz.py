"""Genera la voz con Fish Audio, una línea por archivo, y la une.
Uso:  python voz.py      (en la carpeta de trabajo, con guion_tts.txt)
Requiere FISH_API_KEY. Nunca escribas la clave en este archivo ni la subas a GitHub.
Salida: voice.wav y durs.json.
"""
import json, os, subprocess, sys, time, urllib.request, urllib.error

KEY = os.environ.get('FISH_API_KEY')
VOZ = os.environ.get('FISH_VOICE_ID', '8730dce743254904a745d6e134e18c6b')
MODELO = os.environ.get('FISH_MODEL', 's2.1-pro-free')
if not KEY:
    sys.exit('Falta FISH_API_KEY. En Windows: set FISH_API_KEY=tu_clave')
FILTRO = ('silenceremove=start_periods=1:start_threshold=-45dB,areverse,'
          'silenceremove=start_periods=1:start_threshold=-45dB,areverse,apad=pad_dur=0.35')
lineas = [l.strip() for l in open('guion_tts.txt', encoding='utf-8') if l.strip()]
os.makedirs('vo', exist_ok=True)
durs = []
for i, l in enumerate(lineas):
    mp3, wav = f'vo/{i:02d}.mp3', f'vo/{i:02d}.wav'
    if not os.path.isfile(wav):
        for intento in range(8):
            try:
                req = urllib.request.Request('https://api.fish.audio/v1/tts',
                    data=json.dumps({'text': l, 'reference_id': VOZ, 'format': 'mp3', 'normalize': True}).encode(),
                    headers={'Authorization': 'Bearer ' + KEY, 'Content-Type': 'application/json', 'model': MODELO})
                open(mp3, 'wb').write(urllib.request.urlopen(req, timeout=120).read()); break
            except urllib.error.HTTPError as e:
                print(f'  línea {i + 1}: error {e.code}, reintento en 5 s'); time.sleep(5)
        else:
            sys.exit(f'No se pudo generar la línea {i + 1}. Vuelve a correr voz.py (las listas no se repiten).')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mp3, '-af', FILTRO, '-ac', '1', '-ar', '44100', wav], check=True)
    durs.append(float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wav])))
    print(f'{i + 1}/{len(lineas)}  {durs[-1]:.2f}s  {l[:55]}')
json.dump(durs, open('durs.json', 'w'))
open('lst.txt', 'w').write(''.join(f"file 'vo/{i:02d}.wav'\n" for i in range(len(durs))))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'lst.txt', '-c', 'copy', 'voice.wav'], check=True)
print(f'Listo: voice.wav ({sum(durs):.1f} s)')
