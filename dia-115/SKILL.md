---
name: dia-115
description: Crea el video del Día 115 de Tareas Diarias de Sumiago, "3 decisiones antes de los 18" (jóvenes de 12 a 17 años que aprenden marketing digital con IA y practican dropshipping junto a sus padres). Animación 2D a todo color con personajes propios, voz de Fish Audio, 72 s en bucle, en móvil 9:16 y PC 16:9. Úsala para hacerlo, rehacerlo o crear otro video de "tres decisiones" o de consejos numerados.
---

# Día 115 — 3 decisiones antes de los 18

Animación 2D hecha con código (canvas): cuatro personajes (Leo, Mía, papá y mamá), objetos con textura de acuarela, un color por escena y subtítulos palabra por palabra. No sale la mascota.

Escenas (una por frase de `guion.json`): tres puertas · lo que no necesitas · tu tiempo · 1 aprende una habilidad · 2 aprende a vender · dale like · 3 hazlo con tus padres · autorización y clase con IA · portada de negocio · dropshipping · lo que aprendes es tuyo · comenta SUMIAGO · logo. El logo se abre hacia el primer cuadro y la música empalma, así el video se repite sin corte.

Reglas: no aparece el número del día; siempre con autorización de los padres o representantes; no se prometen ingresos ni se dice que los menores ganan por referidos.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio). Bebas Neue, Lilita One y Baloo 2 tienen licencia OFL.

## Pasos

Requiere Python 3.10+, FFmpeg, `pip install playwright numpy scipy pillow requests` y `playwright install chromium`. Si ya tienes Chrome: `export CHROME=/ruta/a/chrome`.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo && mkdir out
export FISH_API_KEY=tu_clave
python3 voz.py                               # voz/: audio + tiempo de cada palabra
python3 tl.py                                # tl.json y voz.wav; ajusta la velocidad para durar 72 s
python3 render.py still movil 0 8.9 45.6     # cuadros de prueba en salida/ (también: still pc)
python3 audio.py                             # mix.wav: voz + música + efectos
for f in movil pc; do python3 render.py video $f 0 2160 out/$f.mp4; ffmpeg -y -i out/$f.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af "volume=1.8dB,aresample=176400,alimiter=limit=.8:level=0,aresample=44100" -t 72 -movflags +faststart out/dia-115-$f.mp4; done
python3 portada.py                           # portadas y miniatura
```

**Nunca subas la clave a GitHub.**

## Para cambiarlo

- **Guion y voz:** `guion.json`. Si cambias palabras, revisa los `w('frase','palabra')` de `main.js` y `audio.py`: disparan las animaciones y los efectos.
- **Duración y pausas:** `DUR` y `P` en `tl.py`. Usa múltiplos de 8 s para que la música empalme.
- **Personajes:** `LEO`, `MIA`, `PAPA`, `MAMA` en `base.js`. **Objetos:** `sprites.js`. **Escenas:** cada `sc('frase', …)` de `main.js`.
- **Título fijo:** `titulo()`. **Palabras resaltadas:** `CLAVE`. **Portada:** `portada.py`.
