---
name: dia-121
description: Crea el video del Día 121 de Tareas Diarias de Sumiago, "Este terreno no es para una sola casa" (cómo aprovechar un lote de 12 x 25 m con local, casa, estacionamiento y tres casitas), con la vaca Pancha, maqueta 3D con contorno de caricatura, voz de Fish Audio, 1:30 en bucle, en móvil 9:16 y PC 16:9. Cierra invitando a vender con Dropshipping en Sumiago. Úsala para hacerlo, rehacerlo o crear otro video 3D de terrenos, casas o distribución de espacios.
---

# Día 121 — Este terreno no es para una sola casa

Animación 3D hecha con código (three.js). Personajes propios: la vaca Pancha y Beto. No sale la mascota.

Escenas (una por frase de `guion.json`): lote terminado y medidas · casa enorme en el medio · Pancha se atasca · tres partes · local y casa con terraza · entrada lateral de 3 m · estacionamiento (2,5 x 5 m y 6 m para girar) · dale like · casitas y patio de luz de 3 m · resultado · qué puedes vender · Dropshipping · red social · enlace del perfil · "Y no lo olvides…", que pega con la primera frase.

Medidas desde la calle: local 0–6 m, patio de carros 6–17 m, casitas 17–22 m, patio de luz 22–25 m; entrada de 3 m a la derecha. Es una idea ilustrativa: retiros, altura y usos dependen de la norma de cada ciudad.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio). Poppins y Archivo Black tienen licencia OFL; three.js, MIT.

## Pasos

Requiere Python 3.10+, Node 18+, FFmpeg, `pip install playwright numpy scipy pillow requests` y `playwright install chromium`. Si ya tienes Chrome: `export CHROME=/ruta/a/chrome`.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo && mkdir st out
npm init -y && npm i three@0.170 esbuild
export FISH_API_KEY=tu_clave
python3 voz.py                               # voz/: audio + tiempo de cada palabra
python3 tl.py                                # tl.json y voz.wav (90 s)
bash armar.sh                                # i.html
python3 render.py movil still 0,3,15,36,49   # cuadros de prueba en st/ (también: pc)
python3 audio.py                             # mix.wav: voz + música + efectos
for f in movil pc; do python3 render.py $f video 0 2700; ffmpeg -y -i seg_${f}_00000.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af "volume=1.8dB,aresample=176400,alimiter=limit=.8:level=0,aresample=44100" -t 90 -movflags +faststart out/dia-121-$f.mp4; done
python3 portada.py                           # portadas y miniatura
```

**Nunca subas la clave a GitHub.**

## Para cambiarlo

- **Guion y voz:** `guion.json`. Si cambias palabras, revisa los `w('frase','palabra')` de `escena.js` y `audio.py`.
- **Edificios, barrio y vaca:** `mundo.js`. **Gestos de Pancha:** `vPose` (0 feliz, 1 susto, 2 triste, 3 guiño).
- **Cámara:** lista `TOM`. **Rótulos:** `ROT`. **Medidas en pantalla:** `hud()`. **Lo que se vende:** `ITEM`.
