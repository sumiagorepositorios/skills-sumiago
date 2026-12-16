"""Genera la voz del video con Fish Audio: una frase por escena y la del cierre.
Uso:  python scripts/voz.py            (desde tu carpeta de trabajo)
Requiere la variable FISH_API_KEY. Nunca escribas la clave en los archivos ni la subas a GitHub.
Opcional: FISH_MODEL (por defecto s2.1-pro-free, el modelo gratis).
Salida: vo/00.wav, vo/01.wav... sin silencios al inicio ni al final.
"""
import json, os, subprocess, sys, time, urllib.request

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = json.load(open(os.path.join(RAIZ, "config.json"), encoding="utf-8"))
KEY = os.environ.get("FISH_API_KEY")
MODELO = os.environ.get("FISH_MODEL", "s2.1-pro-free")
if not KEY:
    sys.exit("Falta FISH_API_KEY. En Windows: set FISH_API_KEY=tu_clave")
FILTRO = ("silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
          "silenceremove=start_periods=1:start_threshold=-45dB,areverse")
lineas = [e["voz"] for e in CFG["escenas"]] + [CFG["cierre"]]
os.makedirs("vo", exist_ok=True)
for i, texto in enumerate(lineas):
    wav = f"vo/{i:02d}.wav"
    if os.path.isfile(wav) and os.path.getsize(wav) > 2000:
        continue
    req = urllib.request.Request("https://api.fish.audio/v1/tts",
        data=json.dumps({"text": texto, "reference_id": CFG["voz_id"], "format": "wav", "normalize": True}).encode(),
        headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json", "model": MODELO})
    for intento in range(3):
        try:
            open("vo/crudo.wav", "wb").write(urllib.request.urlopen(req, timeout=120).read()); break
        except Exception as e:
            if intento == 2: sys.exit(f"Falló la frase {i + 1}: {e}")
            time.sleep(4)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", "vo/crudo.wav", "-af", FILTRO, "-ar", "44100", "-ac", "2", wav], check=True)
    print(f"{i + 1}/{len(lineas)}  {texto[:60]}")
os.remove("vo/crudo.wav") if os.path.exists("vo/crudo.wav") else None
