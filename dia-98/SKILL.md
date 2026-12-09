---
name: dia-98
description: Crea el video del Día 98 de Tareas Diarias de Sumiago, "Turismo y viajes", que también se usa en la landing de turismo. Es un video explicativo y cerrador para agencias de viajes de unos 87 s, en móvil 9:16 y PC 16:9. Úsala cuando pidan hacer, rehacer o adaptar este video o uno parecido para otra categoría del Marketplace.
---

# Día 98 — Turismo y viajes en Sumiago

Video para agencias, operadores y emprendedores de turismo. Les vende la categoría Turismo y viajes del Marketplace: publicar gratis, la ficha del viaje, las Salidas próximas, la reserva por WhatsApp, el dropshipping con enlace personalizado, el aviso de quién recomendó y el sello de agencia verificada. Cierra con "CREAR CUENTA GRATIS".

Cada escena tiene un fondo de color distinto que va con lo que dice (nada de fondo oscuro). Los subtítulos salen abajo y las palabras clave en amarillo.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+, FFmpeg y Playwright:
  - `pip install playwright numpy pillow`
  - luego `playwright install chromium`, o usa tu Chrome con `CHROME=ruta`.
- Tu clave de Fish Audio en `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.**

## Archivos

- `guion.txt`: 13 líneas de subtítulos, una por escena.
- `guion_tts.txt`: el mismo texto como se pronuncia.
- `scripts/escenas.js`:
  - las 13 escenas;
  - `THEME.bgs`: los colores de fondo de cada escena;
  - `KEY`: las palabras que salen en amarillo;
  - `THEME.final: true`: la última escena es el cierre propio "CREAR CUENTA GRATIS", no el cierre de "videos como este".
- `scripts/base.js`: el motor (fondo de color con rayos y burbujas, etiquetas, tarjetas, botón de WhatsApp y subtítulos).
- `scripts/voz.py`: la voz de la mascota Sumiago (`FISH_VOICE_ID=bd35c17b29c54d3e9d2663863a28d212`).
- `scripts/timing.py`, `scripts/export.py`, `scripts/mix.py`, `scripts/page.py`, `scripts/shot.py`, `scripts/rend.py` y `scripts/armar.py`: los mismos pasos que los videos de socios.
- `assets/panel.png`: el panel de la derecha de la versión de PC.

## Pasos

```
mkdir trabajo && cp guion.txt guion_tts.txt assets/* fonts/* scripts/* trabajo/ && cd trabajo
export FISH_API_KEY=tu_clave
export FISH_VOICE_ID=bd35c17b29c54d3e9d2663863a28d212
python voz.py
python armar.py turismo
```

Esto crea `turismo.mp4`, la versión de móvil (1080x1920).

La versión de PC (1920x1080) va con el video en el centro izquierda, el fondo desenfocado y el panel de beneficios a la derecha:

```
ffmpeg -i turismo.mp4 -i panel.png -filter_complex "[0:v]scale=1920:-2,crop=1920:1080,boxblur=30:3,eq=brightness=-0.25[bg];[0:v]scale=608:1080[fg];[bg][fg]overlay=170:0[a];[a][1:v]overlay=0:0,format=yuv420p" -c:v libx264 -crf 20 -c:a copy turismo-pc.mp4
```

Para subirlo:

- **Tareas Diarias:** `assets/tareas/videos-{movil,pc}/dia-98.mp4`, más `dia-98.lite.mp4` (540x960 o 960x540, crf 30) y `dia-98.jpg` (un cuadro del segundo 79,5).
- **Landing:** `assets/video/turismo.mp4` (PC 720p) y `assets/video/turismo-movil.mp4` (móvil 720p), con sus `.jpg`.

**Escúchalo completo** antes de publicarlo.
