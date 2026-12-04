"""Genera la voz del guion con Fish Audio, línea por línea (una o varias voces).
Uso:  python scripts/voz.py
Requiere la variable de entorno FISH_API_KEY (tu clave de Fish Audio). Nunca escribas la clave en este archivo.
Salida: voice.wav (voz completa) y durs.json (duración de cada línea), en la carpeta actual.
Líneas "X| texto" usan la voz X de VOCES; "#PAUSA s" deja s segundos de silencio.
"""
import json, os, re, subprocess, sys, urllib.request

# voz -> (id de Fish Audio, filtro extra de ffmpeg o '')
VOCES = {'N': ('6d13d023d0f44401a6070bdfde9ef620', ''),                                      # narrador ("Presentador")
         'A': ('ac3a6d071a1e402eb0455c69aa931d3b', 'asetrate=44100*0.94,aresample=44100,atempo=1.06'),  # Alfonzo (voz de hombre, un poco más grave)
         'P': ('65c2169f8afc4766a1dae5c6400e379e', 'asetrate=44100*1.12,aresample=44100,atempo=0.93'),  # Pedrito (voz aguda, de niño)
         'V': ('bd35c17b29c54d3e9d2663863a28d212', '')}                                      # el video de Sumiago (voz oficial)

KEY = os.environ.get('FISH_API_KEY')
if not KEY:
    sys.exit('Falta FISH_API_KEY. En Windows: set FISH_API_KEY=tu_clave')

# Quita silencios al inicio y al final, sube un poco el tono, la acelera un poco y deja 0,25 s de pausa.
BASE = ('silenceremove=start_periods=1:start_threshold=-45dB,areverse,'
        'silenceremove=start_periods=1:start_threshold=-45dB,areverse,'
        'aresample=44100,asetrate=44100*1.0905,aresample=44100,atempo=0.98')

guion = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'guion.txt')
lineas = [l.strip() for l in open(guion, encoding='utf-8').read().strip().split('\n') if l.strip()]
os.makedirs('vo', exist_ok=True)
durs = []
for i, l in enumerate(lineas):
    wav = f'vo/{i:02d}.wav'
    if l.upper().startswith('#PAUSA'):
        d = float(l.split()[1])
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono', '-t', str(d), wav], check=True)
    else:
        m = re.match(r'^([A-Za-z0-9_]{1,12})\|\s*(.*)$', l)
        v, txt = (m.group(1), m.group(2)) if m else ('N', l)
        vid, extra = VOCES[v]
        req = urllib.request.Request('https://api.fish.audio/v1/tts',
            data=json.dumps({'text': txt, 'reference_id': vid, 'format': 'mp3', 'normalize': True}).encode(),
            headers={'Authorization': 'Bearer ' + KEY, 'Content-Type': 'application/json', 'model': os.environ.get('FISH_MODEL', 's2.1-pro-free')})
        mp3 = f'vo/{i:02d}.mp3'
        open(mp3, 'wb').write(urllib.request.urlopen(req, timeout=120).read())
        filtro = BASE + (',' + extra if extra else '') + ',apad=pad_dur=0.25'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mp3, '-af', filtro, '-ac', '1', '-ar', '44100', wav], check=True)
    durs.append(float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wav])))
    print(f'{i + 1}/{len(lineas)}  {durs[-1]:.2f}s  {l[:50]}')
json.dump(durs, open('durs.json', 'w'))
open('lst.txt', 'w').write(''.join(f"file 'vo/{i:02d}.wav'\n" for i in range(len(durs))))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'lst.txt', '-c', 'copy', 'voice.wav'], check=True)
print(f'Listo: voice.wav ({sum(durs):.1f} s)')
