"""Genera la voz con Fish Audio: una línea de guion.txt por archivo (l1.mp3, l2.mp3...).
Uso:  python voz.py      (en la carpeta de trabajo)
Requiere FISH_API_KEY. Nunca escribas la clave en este archivo ni la subas a GitHub.
"""
import json, os, sys, time, urllib.request, urllib.error
KEY = os.environ.get('FISH_API_KEY')
VOZ = os.environ.get('FISH_VOICE_ID', 'f186d3dafbd244eca689a212b5ba0269')
MODELO = os.environ.get('FISH_MODEL', 's2.1-pro-free')
if not KEY:
    sys.exit('Falta FISH_API_KEY. En Windows: set FISH_API_KEY=tu_clave')
lineas = [l.strip() for l in open('guion.txt', encoding='utf-8') if l.strip()]
for i, l in enumerate(lineas, 1):
    f = f'l{i}.mp3'
    if os.path.isfile(f) and os.path.getsize(f) > 1000:
        continue
    for intento in range(8):
        try:
            req = urllib.request.Request('https://api.fish.audio/v1/tts',
                data=json.dumps({'text': l, 'reference_id': VOZ, 'format': 'mp3', 'latency': 'normal'}).encode(),
                headers={'Authorization': 'Bearer ' + KEY, 'Content-Type': 'application/json', 'model': MODELO})
            open(f, 'wb').write(urllib.request.urlopen(req, timeout=120).read()); break
        except urllib.error.HTTPError as e:
            print(f'  línea {i}: error {e.code}, reintento en 5 s'); time.sleep(5)
    else:
        sys.exit(f'No se pudo generar la línea {i}. Vuelve a correr voz.py (las listas no se repiten).')
    print(f'{i}/{len(lineas)}  {l[:60]}')
print('Listo: voz generada')
