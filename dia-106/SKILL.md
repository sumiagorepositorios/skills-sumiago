---
name: dia-106
description: Crea el video del Día 106 de Tareas Diarias de Sumiago, "¿Puedes pausar justo a tiempo?". Reto de pausa viral donde la mascota en patineta encaja en una silueta solo 2 cuadros y ahí sale una herramienta escondida y el regalo para los primeros 5. 50 s, móvil 9:16 y PC 16:9. Úsala para hacerlo, rehacerlo o crear otro reto de pausa.
---

# Día 106 — ¿Puedes pausar justo a tiempo?

Mundo de bloques en 3D (three.js) con una silueta roja fija. La mascota pasa 11 veces: en 9 encaja exacta durante **2 cuadros** y en 2 es una trampa. Quien pausa en el cuadro exacto ve "¡LO LOGRASTE!" con una herramienta; quien falla por poco ve "¡CASI! Te faltó 1 cuadro". Eso hace que la gente repita el video. Pide enviar la captura al privado y comentar SUMIAGO.

- **Regalo:** a los primeros 5 que envíen la captura se les enseña personalmente cómo ganar en Sumiago. El registro es gratis para todos, así que **no se anuncia como premio exclusivo**.
- **Herramientas (todas disponibles con cuenta gratis):** Portada de negocio, Marketplace, Funnels, Empléate Ya, Mis Prospectos y Clasificados. No pongas herramientas de pago mientras el video hable del registro gratis.
- No se dan cifras ni promesas de ganancias.
- **Mundos:** día, atardecer, noche y nieve.
- **Voz:** Fish "Mujer" `5e816f5a0658460b960881a24733c418`, modelo `s2.1-pro-free`.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio). `three.module.js` es de three.js (licencia MIT).

## Pasos

Requiere Python 3.10+, FFmpeg, `pip install playwright numpy scipy pillow requests`, `playwright install chromium` y las fuentes **Inter** y **Poppins Bold** instaladas.

```
mkdir trabajo && cp scripts/* trabajo/ && cp -r assets trabajo/ && cd trabajo
export FISH_API_KEY=tu_clave
python3 voz.py && python3 tl.py && python3 audio.py     # voz, tiempos y mix.wav
python3 render.py still movil 2.9 17.3 30.1 46.2        # cuadros de prueba en salida/
mkdir -p out
python3 render.py video movil 0 1500 out/movil.mp4
python3 render.py video pc 0 1500 out/pc.mp4
KF=2.9,6.8,12.3,22.2,26.9,30.1,36.4,46.2,48.7
for f in movil pc; do ffmpeg -y -i out/$f.mp4 -i mix.wav -map 0:v -map 1:a -c:v libx264 -crf 20 -pix_fmt yuv420p -r 30 -force_key_frames $KF -c:a aac -b:a 160k -af loudnorm=I=-15:TP=-1.5 -ar 44100 -shortest -movflags +faststart out/dia-106-$f.mp4; done
for f in movil pc; do SIN_SUB=1 python3 render.py still $f 2.7; done && python3 portada.py   # portadas
```

`-force_key_frames` pone los cuadros ganadores como cuadros clave para que se vean nítidos al pausar. No cambies los 30 cuadros por segundo. **Nunca subas la clave a GitHub.**

## Para cambiarlo

- **Pasadas:** lista `PA` de `escena.js`: `[segundo exacto, herramienta, trayectoria]`; herramienta `-1` es trampa. Si cambias los segundos, cámbialos también en `audio.py` y en `KF`.
- **Dificultad:** los cuadros ganadores son `n===0||n===1` en `frame()`.
- **Herramientas:** lista `HE` (icono, nombre, frase) e iconos en `ICO`.
- **Mundos:** `MU` (colores) y `CM` (segundo en que empieza cada uno).
- **Regalo:** textos de `pastilla(...)` y las líneas `regalo` y `gratis` de `guion.json`.
