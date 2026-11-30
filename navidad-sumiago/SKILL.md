---
name: navidad-sumiago
description: Crea el video musical de Navidad de Sumiago "Esta Navidad, mejor Sumiago.com" (Día 1 de Tareas Diarias): video con letra sincronizada a una canción MP3, donde cada palabra sube desde una máscara cuando se canta, la cámara sigue un avión de papel y un cohete, y un mismo objeto se transforma de escena en escena (estrella → celular → regalo → campana → calendario → anuncio → escalera de rangos → membresía → cohete → fuegos → logo). Sale en móvil 9:16 y PC 16:9. Úsala cuando pidan un video con letra (lyric video) de una canción de Sumiago o rehacer este video.
---

# Navidad Sumiago — video con letra

Video vertical de 2:51 (1080x1920, 30 fps) hecho con la canción "Mejor Sumiago" (MP3 aparte) y su letra. Muestra los beneficios de Sumiago: aprender marketing y videos con IA, Tareas Diarias, Clasificados con botón de WhatsApp, página propia, comunidad y rangos, membresía mensual y anual (12 anuncios, todo el año). Sin precios ni promesas de ganancias.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+, FFmpeg y Google Chrome. Paquetes: `pip install playwright numpy pillow sherpa-onnx`
- Fuentes Inter Display (Black, ExtraBold), Inter (Medium, Black) y una fuente de emojis a color.
- La canción en MP3 y su letra exacta en `letra.txt` (estrofas separadas por una línea en blanco; cada estrofa es un bloque de escena: son 13).
- Modelos gratuitos de sherpa-onnx (GitHub, carpeta `modelos/`):
  - `https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2`
  - `https://github.com/k2-fsa/sherpa-onnx/releases/download/source-separation-models/sherpa-onnx-spleeter-2stems-fp16.tar.bz2`

## Pasos

Desde una carpeta con `cancion.mp3`, `letra.txt` y `modelos/`:

```
python ruta/scripts/separar.py cancion.mp3        # voz sola -> v16.wav
python ruta/scripts/win.py                        # transcribe ventanas de 4 s cada 1 s -> win.json
python ruta/scripts/align.py                      # tiempos aproximados por línea -> lineas.json
python ruta/scripts/refine.py                     # afina el inicio de cada línea (campo "ref")
```

Revisa `lineas.json`: las líneas sin `ref` se corrigen a mano mirando `win.json`. Luego crea `lineas.js` como en `scripts/lineas.ejemplo.js` (`window.LINES=[{b,txt,t}]`, `t` = segundo en que se empieza a cantar) y copia `anim.html` y `assets/logo-sumiago.png` a la misma carpeta.

```
export CHROME=/ruta/a/chrome
python ruta/scripts/rshoot.py 0 1800 seg_0.mp4        # por tramos de 1800 cuadros
python ruta/scripts/rshoot.py 1800 3600 seg_1800.mp4
python ruta/scripts/rshoot.py 3600 5136 seg_3600.mp4
ffmpeg -f concat -i lista.txt -c copy v.mp4
ffmpeg -i v.mp4 -i cancion.mp3 -map 0:v -map 1:a -c:v libx264 -preset slow -b:v 1500k -c:a aac -b:a 160k -shortest -movflags +faststart navidad-sumiago.mp4
python ruta/scripts/pc.py navidad-sumiago.mp4 navidad-sumiago-pc.mp4
```

`END` en `anim.html` es la duración de la canción en segundos (cuadros = END × 30).

## Técnicas

- **Texto desde una máscara:** cada palabra de la línea sube desde su máscara en el momento en que se canta; las palabras clave se ponen rojas.
- **Movimientos encadenados:** luces del árbol, días de Tareas, chips Comparte/Publica/Aprende/Crece (uno por palabra), escalones de rangos.
- **Cámara que sigue algo:** el avión de papel del botón Contáctame al WhatsApp (bloque 5) y el cohete al "despegar" (bloque 9).
- **Objeto que se transforma:** `hero()` interpola posición, tamaño, radio y color del objeto del bloque anterior al siguiente.
- **Sincronía con la voz:** golpe de cámara al inicio de cada línea y animaciones atadas a `lt(b,k)` (inicio de línea) y `wt(b,k,j)` (palabra).

Colores: rojo `#E10600`, negro, blanco, gris y dorado navideño. No escribir el nombre de la plataforma madre.
