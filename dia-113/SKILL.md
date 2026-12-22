---
name: dia-113
description: Crea el video del Día 113 de Tareas Diarias de Sumiago, "1 toque y ven tu negocio", que presenta la Tarjeta NFC de Sumiago con tres historias de ejemplo (restaurante, barbería y salón de uñas y spa), el "dale like" en el medio y el cierre "ve al link de mi biografía y regístrate". Animación 3D colorida, voz de Fish Audio, 64 s, en móvil 9:16 y PC 16:9. Úsala para hacerlo, rehacerlo o crear otro video de un servicio contado con historias de negocios.
---

# Día 113 — Tarjeta NFC de Sumiago

Animación 3D hecha con código (three.js). Cada línea de `guion.json` es una escena con su color de fondo. Las tarjetas las dibuja `tarjeta.js`, el mismo código de Mi Tarjeta NFC en la plataforma.

Reglas: fondos vivos, nunca negros; no se muestra el número del día; las historias llevan el letrero "Historias de ejemplo"; no se prometen ingresos ni ventas.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio). Poppins tiene licencia OFL; three.js y qrcodejs, MIT.

## Pasos

Requiere Python 3.10+, Node 18+, FFmpeg, la fuente Noto Color Emoji, `pip install playwright numpy scipy pillow` y `playwright install chromium`.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo
npm init -y && npm i three@0.170 esbuild
export FISH_API_KEY=tu_clave
python3 voz.py                                  # voz y tiempo de cada palabra
python3 tl.py                                   # reparte las pausas para llegar a 64 s
bash armar.sh                                   # i.html
python3 render.py movil 1 still 4.2,25,49.3,60.6 # cuadros de prueba (también: pc)
python3 audio.py                                # mix.wav
for f in movil pc; do python3 render.py $f 1 full 0 1920; ffmpeg -y -i seg_${f}_00000.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.2 -ar 44100 -c:a aac -b:a 192k -t 64 -movflags +faststart dia-113-$f.mp4; done
SIN_TEXTO=1 python3 render.py movil 1 still 60.9 && SIN_TEXTO=1 python3 render.py pc 1 still 60.9 && python3 portada.py   # v.jpg y h.jpg
```

**Nunca subas la clave a GitHub.**

## Para cambiarlo

- **Guion:** `guion.json`. Si cambias palabras, revisa los `at(línea, 'palabra')` de `escena.js` y `audio.py`.
- **Negocios de ejemplo:** `NEG` (nombre, color, modelo de tarjeta e ícono), `PLAT` (platos) y `local(...)` (fachadas).
- **Voz:** `reference_id` en `voz.py`; el modelo, en `FISH_MODEL` (por defecto `s1`). **Fondos:** `BG`. **Rótulos rojos:** `LB`. **Cámara:** `K`.
- **Miniaturas:** textos en `portada.py`.
