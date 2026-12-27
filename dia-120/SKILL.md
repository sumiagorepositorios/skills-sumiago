---
name: dia-120
description: Crea el video del Día 120 de Tareas Diarias de Sumiago, el termómetro de Más Referidos, con tres simulacros (carro, casa y celular), un presentador caricatura que mueve la boca y las manos, voz de Fish Audio, música y efectos, 66 s en bucle, en móvil 9:16 y PC 16:9. Úsala para hacerlo, rehacerlo o explicar otro sistema de metas con un termómetro animado.
---

# Día 120 — Este termómetro te puede regalar referidos

Leo, presentador caricatura dibujado con código, explica el termómetro de Más Referidos. No sale la mascota.

Escenas (una por frase de `guion.json`): gancho · meta del día · simulacro 1, carro · venta y comisión · dale like · simulacro 2, casa · simulacro 3, celular · meta cumplida · efecto exponencial · otro marketplace así · perfil, registro, membresía y logo. La última frase ("…y empieza a llenar") pega con la primera ("este termómetro…").

Reglas: el termómetro **puede** regalar referidos, no los garantiza; es para socios con membresía activa; la comisión la ofrece y la paga el vendedor. Fondos de colores, nunca negros.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio). Las tipografías tienen licencia OFL.

## Pasos

Requiere Python 3.10+, FFmpeg, `pip install playwright numpy scipy pillow requests` y `playwright install chromium`. Si ya tienes Chrome: `export CHROME=/ruta/a/chrome`.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo && mkdir out
export FISH_API_KEY=tu_clave
python3 voz.py                           # voz/: audio + tiempo de cada palabra
python3 tl.py                            # tl.json y voz.wav (66 s)
python3 env.py                           # env.json: volumen para la boca
python3 render.py still movil 2 15 35 60 # cuadros de prueba en salida/ (también: still pc)
python3 audio.py                         # mix.wav: voz + música + efectos
for f in movil pc; do python3 render.py video $f 0 1980 out/$f.mp4; ffmpeg -y -i out/$f.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af "volume=2.4dB,aresample=176400,alimiter=limit=.58:level=0,aresample=44100" -t 66 -movflags +faststart out/dia-120-$f.mp4; done
python3 portada.py                       # portadas y miniaturas
```

**Nunca subas la clave a GitHub.**

## Para cambiarlo

- **Guion y voz:** `guion.json`. Si cambias palabras, revisa los `w('...','palabra')` de `main.js` y `audio.py`.
- **Artículos de los simulacros:** `TO` (textos) y `ART` (dibujos) en `main.js`.
- **Termómetro:** `termo()`; cuándo suma cada punto, `PT`. **Personaje:** `leo.js`; sus gestos, `PO` y `GE`.
