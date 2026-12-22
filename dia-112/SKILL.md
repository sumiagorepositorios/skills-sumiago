---
name: dia-112
description: Crea el video del Día 112 de Tareas Diarias de Sumiago, "Le dijeron que no… y le compraron su empresa" (Brian Acton y WhatsApp, y los 15 años de David Torres para crear Sumiago). Animación 3D colorida con puertas, voz de Fish Audio, 64 s en bucle perfecto, en móvil 9:16 y PC 16:9. Úsala para hacerlo, rehacerlo o crear otro video de historia real de superación que se repita sin que se note.
---

# Día 112 — No te rindas

Animación 3D hecha con código (three.js). Cada línea de `guion.json` es una escena con su color de fondo.

El bucle: la última frase ("la próxima vez que te cierren una puerta:") continúa en la primera ("Facebook no quiso contratar a este hombre"). El último cuadro es igual al primero y la música dura 120 golpes exactos en 64 s.

Reglas: fondos vivos, nunca negros; no se muestra el número del día; las marcas ajenas van solo como texto, sin logos; no se prometen ingresos.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio). Poppins tiene licencia OFL; three.js, MIT.

## Pasos

Requiere Python 3.10+, Node 18+, FFmpeg, `pip install playwright numpy scipy pillow` y `playwright install chromium`. Pon en la carpeta una foto cuadrada de 800×800 llamada `david.jpg`.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo
npm init -y && npm i three@0.170 esbuild
export FISH_API_KEY=tu_clave
python3 voz.py                                  # voz y tiempo de cada palabra
python3 tl.py                                   # reparte las pausas para llegar a 64 s
bash armar.sh                                   # i.html
python3 render.py movil 1 still 0,5.8,32,63.99  # cuadros de prueba (también: pc)
python3 audio.py                                # mix.wav
for f in movil pc; do python3 render.py $f 1 full 0 1920; ffmpeg -y -i seg_${f}_00000.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.2 -ar 44100 -c:a aac -b:a 192k -t 64 -movflags +faststart dia-112-$f.mp4; done
SIN_TEXTO=1 python3 render.py movil 1 still 5.6 && SIN_TEXTO=1 python3 render.py pc 1 still 5.6 && python3 portada.py   # v.jpg y h.jpg
```

**Nunca subas la clave a GitHub.**

## Para cambiarlo

- **Guion:** `guion.json`. Si cambias palabras, revisa los `at(frase, 'palabra')` de `escena.js` y `audio.py`.
- **Voz:** `reference_id` en `voz.py`. **Fondos:** `BG`. **Rótulos rojos:** `LB`. **Números grandes:** `BN`. **Cámara:** `K` (la última toma debe ser igual a la primera, `C0`).
- **Portadas:** textos en `portada.py`.
