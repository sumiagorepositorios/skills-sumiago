---
name: dia-99
description: Crea el video del Día 99 de Tareas Diarias de Sumiago, "Gana compartiendo viajes". Es la historia de ejemplo de Laura, una usuaria sin negocio que comparte paquetes de turismo con su enlace de dropshipping, cierra su primera reserva, comparte todos los días y hoy cierra dos clientes diarios. Dura unos 78 s y va en móvil 9:16 y PC 16:9. Úsala cuando pidan hacer, rehacer o adaptar este video o una historia parecida.
---

# Día 99 — Gana compartiendo viajes (historia de ejemplo)

Narra en primera persona, con la voz femenina de Fish `bfed5c0810a347dbb62e8ccce7f59c48`:

1. "Hace tres meses yo no tenía negocio…"
2. Encuentra en Turismo y viajes un paquete con 10 % de comisión por reserva.
3. Comparte su enlace `?r=laura` en el grupo de su familia.
4. Le llega "¡Tu enlace funcionó!": su prima reservó para 4.
5. La agencia ve "Me lo recomendó: @laura" en el mensaje y le paga la comisión.
6. Entiende que su enlace trabaja 24/7 y empieza a compartir todos los días en estados, Facebook, grupos, TikTok y Telegram.
7. Elige paquetes con salidas próximas.
8. Hoy cierra 2 clientes diarios, sin inventario y sin oficina.
9. Cierra con "CREAR CUENTA GRATIS".

Al inicio sale la etiqueta **"Historia de ejemplo"**, porque es una dramatización y no un testimonio real. Déjala siempre.

Cada escena tiene un fondo de color distinto que va con lo que dice (`THEME.bgs` en `escenas.js`). Los subtítulos salen abajo y las palabras clave en amarillo.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Pasos

Requiere Python 3.10+, FFmpeg y Playwright (`pip install playwright numpy pillow`, luego `playwright install chromium`, o usa tu Chrome con `CHROME=ruta`).

```
mkdir trabajo && cp guion.txt guion_tts.txt assets/* fonts/* scripts/* trabajo/ && cd trabajo
export FISH_API_KEY=tu_clave
export FISH_VOICE_ID=bfed5c0810a347dbb62e8ccce7f59c48
python voz.py
python armar.py dia99
```

**Nunca subas la clave a GitHub.**

Esto crea `dia99.mp4`, la versión de móvil. La de PC lleva el video a la izquierda y el panel `assets/panel.png` a la derecha:

```
ffmpeg -i dia99.mp4 -i panel.png -filter_complex "[0:v]scale=1920:-2,crop=1920:1080,boxblur=30:3,eq=brightness=-0.25[bg];[0:v]scale=608:1080[fg];[bg][fg]overlay=170:0[a];[a][1:v]overlay=0:0,format=yuv420p" -c:v libx264 -crf 20 -c:a copy dia99-pc.mp4
```

Para Tareas Diarias se suben a `assets/tareas/videos-{movil,pc}/`:

- `dia-99.mp4`
- `dia-99.lite.mp4`: 540x960 o 960x540, crf 30.
- `dia-99.jpg`: un cuadro del segundo 58,5.

**Escúchalo completo** antes de publicarlo.
