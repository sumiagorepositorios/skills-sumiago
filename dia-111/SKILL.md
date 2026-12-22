---
name: dia-111
description: Crea el video del Día 111 de Tareas Diarias de Sumiago, "Dos papás, dos hijos" (uno le limpia el camino al hijo, el otro lo deja tropezar; la solución es emprender en familia). Animación 2D de día y a todo color, voz de Fish Audio, 64 s, en móvil 9:16 y PC 16:9. Úsala para hacerlo, rehacerlo o crear otro video de historia comparada con dos personajes caminando.
---

# Día 111 — Dos papás, dos hijos

Animación 2D hecha con código (canvas): dos franjas con personajes que caminan, piedras, contador de caídas y edad. Cada frase cambia de paisaje. Subtítulos palabra por palabra.

Escenas (una por frase de `L` en `tts.py`): prado (5 años) · parque (5) · barrio (12) · playa (18) · girasoles con arcoíris · bombillo y logo · clase de marketing con IA · Marketplace · permiso de 12 a 17 años en 3 pasos · puesto familiar · cierre con todos celebrando.

Reglas: siempre de día y con colores vivos; no se muestra el número del día; la cuenta principal es la del papá o la mamá; el permiso es para edades de 12 a 17 años y Sumiago lo revisa; no se dice que los menores ganan por referidos ni se prometen ingresos.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio). Baloo 2 tiene licencia OFL.

## Pasos

Requiere Python 3.10+, FFmpeg, la fuente Noto Color Emoji, `pip install playwright numpy` y `playwright install chromium`.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo
export FISH_API_KEY=tu_clave
python3 tts.py                                  # voz y tiempo de cada palabra
python3 tl.py                                   # tl.json: reparte las pausas para llegar a 64 s
python3 run.py stills movil 3.4,25,40           # cuadros de prueba en st/ (también: pc)
python3 audio.py                                # mix.wav: voz + música + efectos
for f in movil pc; do python3 run.py r $f 0 1920; ffmpeg -y -i ${f}_0000.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.2 -ar 44100 -c:a aac -b:a 192k -t 64 -movflags +faststart dia-111-$f.mp4; done
python3 run.py portada                          # portada_movil.jpg y portada_pc.jpg
```

**Nunca subas la clave a GitHub.**

## Para cambiarlo

- **Guion:** lista `L` de `tts.py`. Si cambias palabras, revisa los `at(frase, 'palabra')` de `main.js` y `audio.py`: disparan las animaciones y los efectos.
- **Voz:** `reference_id` en `tts.py`.
- **Paisajes:** `TH` y `bg()` en `main.js`. **Personajes:** `D1`, `D2`, `H1`, `H2`, `MA`, `NA`. **Escenas:** `SC[0]` a `SC[10]`.
- **Palabras resaltadas:** `KEY`. **Portada:** `portada()`.
