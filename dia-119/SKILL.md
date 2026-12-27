---
name: dia-119
description: Crea el video del Día 119 de Tareas Diarias de Sumiago, tutorial de anuncios en Facebook e Instagram (Meta Ads) en 13 pasos, con un presentador caricatura que mueve la boca y las manos y la grabación del navegador sincronizada con la voz de Fish Audio, 75 s en bucle, en móvil 9:16 y PC 16:9. Úsala para hacerlo, rehacerlo o convertir cualquier grabación de pantalla en un tutorial con personaje animado.
---

# Día 119 — Anuncios en Facebook, paso a paso

Un presentador caricatura (Leo, dibujado con código en `leo.js`) explica arriba y el navegador va abajo; en PC van lado a lado. No sale la mascota.

Escenas (una por frase de `guion.json`): gancho · Google · administrador · configuración del negocio · Instagram · campaña · alcance · presupuesto · dale like · frecuencia y entrega · 24 horas · ubicaciones · publicación existente · sin botón · publicar · enlace de mi perfil y registro · logo.

Reglas: fondos de colores, nunca negros; el alcance se dice como estimado, no como promesa; se tapan teléfonos, usuarios, correos y fotos de la grabación.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio). Las tipografías tienen licencia OFL.

## Pasos

Requiere Python 3.10+, FFmpeg, `pip install playwright numpy scipy pillow requests opencv-python-headless` y `playwright install chromium`. Si ya tienes Chrome: `export CHROME=/ruta/a/chrome`.

**La grabación de pantalla no viene en la skill:** graba la tuya, guárdala como `in.mp4` y ajusta en `panel.py` los tramos (`C`), los recortes (`rec`) y las zonas tapadas (`tapar`).

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cp mi-grabacion.mp4 trabajo/in.mp4 && cd trabajo && mkdir out
export FISH_API_KEY=tu_clave
python3 voz.py                           # voz/: audio + tiempo de cada palabra
python3 tl.py                            # tl.json y voz.wav (75 s)
python3 env.py                           # env.json: volumen para la boca
python3 panel.py                         # pan/: el navegador, a tiempo con la voz
python3 render.py still movil 2 15 35 70 # cuadros de prueba en salida/ (también: still pc)
python3 audio.py                         # mix.wav: voz + música + efectos
for f in movil pc; do python3 render.py video $f 0 2250 out/$f.mp4; ffmpeg -y -i out/$f.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af "volume=2.4dB,aresample=176400,alimiter=limit=.58:level=0,aresample=44100" -t 75 -movflags +faststart out/dia-119-$f.mp4; done
python3 portada.py                       # portadas y miniaturas
```

Mira el navegador cuadro por cuadro antes de publicar: al bajar la página, los datos se mueven y se salen de la zona tapada. **Nunca subas la clave a GitHub.**

## Para cambiarlo

- **Guion y voz:** `guion.json`. Si cambias palabras, revisa los `w('...','palabra')` de `main.js`, `panel.py` y `audio.py`.
- **Personaje:** colores, pelo y ropa en `leo.js`; gestos en `PO` y `GE` de `main.js`.
- **Títulos de los pasos:** `PA`. **Acercamientos:** `FO`. **Colores de fondo:** `CO`.
