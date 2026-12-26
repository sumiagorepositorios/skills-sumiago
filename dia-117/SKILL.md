---
name: dia-117
description: Crea el video del Día 117 de Tareas Diarias de Sumiago, "Misma torta, misma calle, ¿por qué una cerró?" (siete ideas para emprender, contadas con la historia de Rosa y Carmen). Animación 2D tipo recorte con 54 escenas, voz de Fish Audio, 5 min 12 s en bucle, en móvil 9:16 y PC 16:9. Úsala para hacerlo, rehacerlo o crear otro video largo de ideas numeradas con historia.
---

# Día 117 — Siete ideas y una torta

Animación 2D hecha con código (canvas): una escena por cada frase de `guion.json`. Personajes: Rosa, Carmen, Teo, la tía y vecinos. No sale la mascota.

Ideas: 1 que te encuentren (Portada de Negocio) · 2 la gente compra con los ojos · 3 vende donde ya compran (Marketplace) · 4 deja que otros vendan contigo (Dropshipping) · 5 aprende antes de gastar · 6 un poquito cada día (Tareas Diarias) · 7 no emprendas solo (comunidad). Luego repaso, cierre de la historia, comenta SUMIAGO y logo, que se abre hacia el primer cuadro.

Reglas: fondos de colores, nunca negros; sale "Historia ilustrativa"; no se prometen ventas ni ingresos ("ninguna idea te garantiza que te irá bien"); no aparece el número del día.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio). Bebas Neue, Lilita One y Baloo 2 tienen licencia OFL.

## Pasos

Requiere Python 3.10+, FFmpeg, `pip install playwright numpy scipy pillow requests` y `playwright install chromium`. Si ya tienes Chrome: `export CHROME=/ruta/a/chrome`.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo && mkdir out
export FISH_API_KEY=tu_clave
python3 voz.py                        # voz/: 4 tomas unidas + tiempo de cada palabra
python3 tl.py                         # tl.json y voz.wav; ajusta la velocidad para durar 312 s
python3 render.py still movil         # un cuadro por escena en salida/ (también: still pc, o con segundos)
python3 audio.py                      # mix.wav: voz + música + efectos
for f in movil pc; do python3 render.py video $f 0 9360 out/$f.mp4; ffmpeg -y -i out/$f.mp4 -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset fast -crf 23 -maxrate 1700k -bufsize 3400k -pix_fmt yuv420p -c:a aac -b:a 160k -af "volume=2.5dB,aresample=176400,alimiter=limit=.68:level=0,aresample=44100" -t 312 -movflags +faststart out/dia-117-$f.mp4; done
python3 portada.py                    # portadas y miniatura
```

GitHub no acepta archivos de más de 100 MB: por eso el video final se comprime. **Nunca subas la clave a GitHub.**

## Para cambiarlo

- **Guion y voz:** `guion.json`. Si cambias palabras, revisa los `w('palabra')` de esa escena en `main.js` y los `w('frase','palabra')` de `audio.py`.
- **Escenas:** cada `sc('frase', …)` de `main.js`. `X(...)` separa los elementos a lo ancho en PC.
- **Personajes:** `ROSA`, `CARMEN`, `TEO`, `TIA` y `gen(i)` en `base.js`. **Objetos:** `sprites.js`. **Fondos:** `P`. **Tarjetas de ideas:** `TAR`.
- **Música por tramos:** lista `TR` de `audio.py`. **Portada:** `portada.py`.
