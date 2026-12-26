---
name: dia-116
description: Crea el video del Día 116 de Tareas Diarias de Sumiago, "¿Vendes tu casa? No publiques solo la fachada" (cómo publicar un inmueble en el Marketplace y activar Dropshipping). Maqueta 3D con una casa que se abre, celular gigante y globo terráqueo, voz de Fish Audio, 66 s en bucle, en móvil 9:16 y PC 16:9. Úsala para hacerlo, rehacerlo o crear otro video 3D de inmuebles o de pasos del Marketplace.
---

# Día 116 — No publiques solo la fachada

Animación 3D hecha con código (three.js): una casa con muebles a la que se le quita el techo, medidas en metros, otros inmuebles, el celular con los pasos para publicar y un globo con la comunidad. No sale la mascota.

Escenas (una por frase de `guion.json`): fachada · lo de adentro · sin techo · medidas · otros inmuebles · dale like · publicar en el Marketplace · activar Dropshipping · comunidad en el mundo · antes y ahora · comenta SUMIAGO · logo. El logo se abre hacia el primer cuadro y la música empalma.

Reglas: fondos de colores, nunca negros; no aparece el número del día; no se promete que el inmueble se venda ni en cuánto tiempo; la comisión de Dropshipping va del 3 % al 50 % y la elige el vendedor.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio). Poppins tiene licencia OFL; three.js, MIT; world-atlas, ISC.

## Pasos

Requiere Python 3.10+, Node 18+, FFmpeg, `pip install playwright numpy scipy pillow requests` y `playwright install chromium`.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo && mkdir st out
npm init -y && npm i three@0.170 esbuild world-atlas topojson-client
export FISH_API_KEY=tu_clave
python3 voz.py                               # voz/: audio + tiempo de cada palabra
python3 tl.py                                # tl.json y voz.wav; ajusta la velocidad para durar 66 s
bash armar.sh                                # i.html
python3 render.py movil still 0,3.3,14,33    # cuadros de prueba en st/ (también: pc)
python3 audio.py                             # mix.wav: voz + música + efectos
for f in movil pc; do python3 render.py $f video 0 1980; ffmpeg -y -i seg_${f}_00000.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af "volume=1.8dB,aresample=176400,alimiter=limit=.8:level=0,aresample=44100" -t 66 -movflags +faststart out/dia-116-$f.mp4; done
python3 portada.py                           # portadas y miniatura
```

**Nunca subas la clave a GitHub.**

## Para cambiarlo

- **Guion y voz:** `guion.json`. Si cambias palabras, revisa los `w('frase','palabra')` de `escena.js` y `audio.py`.
- **Casa y muebles:** bloque "casa por dentro". **Otros inmuebles:** `props.js` y la lista `TIP`.
- **Pantallas del celular:** `phoneB(...)`. **Personas en el globo:** `LUG` (latitud y longitud).
- **Cámara:** lista `K`. **Rótulos:** `ROT`. **Fondos:** `FON`. **Portada:** `portada.py`.
