---
name: dia-85
description: Crea el video del Día 85 de Tareas Diarias de Sumiago, "Los 4 cuadros del dinero" (empleado, autoempleado, dueño de negocio e inversionista, con cierre "comenta SUMIAGO"), en móvil 9:16 y PC 16:9. Úsala cuando pidan hacer, rehacer o adaptar el video del Día 85.
---

# Día 85 — "Los 4 cuadros del dinero"

Reel vertical de 1080x1920 a 30 fps y unos 59 s. Fondo blanco con los colores de Sumiago: rojo, negro y gris. Lleva música suave hecha por código, efectos de sonido, subtítulos palabra por palabra y textos revelados desde una máscara. Las animaciones van al ritmo de la voz.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+ y FFmpeg en el PATH.
- Paquetes: `pip install pillow numpy opencv-python-headless`
- Fuente **Poppins Bold**: `Poppins-Bold.ttf` instalada o copiada a una carpeta `fonts/` dentro de la skill. Si no está, usa Arial Bold.
- Las imágenes ya vienen en `assets/`: `mascota-frontal.png`, `mascota-pulgar.png` y `logo-color.png`.
- Tu clave de Fish Audio en la variable `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.**

## Archivos

- `guion.txt`: las 15 frases, una por línea. Cada línea es una escena.
- `scripts/voz.py`: voz de la mascota con Fish Audio (`bd35c17b29c54d3e9d2663863a28d212`), sin silencios y un poco más rápida. Crea `voice.wav` y `durs.json`.
  - Usa el modelo gratis `s2.1-pro-free`.
  - Si tu cuenta tiene saldo y quieres el modelo normal: `set FISH_MODEL=s1`.
- `scripts/timing.py`: tiempos por palabra, alineados a las pausas reales de la voz, y momentos de cada efecto (`EV`).
- `scripts/lib.py`: motor común: texto con máscara, burbujas, mascota que habla y parpadea, monedas, engranajes, sellos, confeti y subtítulos.
- `scripts/render.py`: las 15 escenas y sus transformaciones.
- `scripts/audio.py`: voz + música (C–G–Am–F, 104 bpm) bajita que baja más cuando habla la voz, + whoosh, pops, monedas, dings, tic-tac y golpes. Crea `mix.wav`.

## Pasos

Trabaja en una carpeta vacía y ejecuta desde ahí:

```
set FISH_API_KEY=tu_clave
python ruta/dia-85/scripts/voz.py
python ruta/dia-85/scripts/audio.py
python ruta/dia-85/scripts/render.py test 3 9 17 25 33 41 50 56
```

Revisa las imágenes `test_*.jpg`. Luego saca el video en dos partes (puedes correrlas en dos ventanas). `N` es la duración total × 30; con la voz original, `N = 1762`:

```
python ruta/dia-85/scripts/render.py seg 0 881 a.mp4
python ruta/dia-85/scripts/render.py seg 881 1762 b.mp4
```

Únelas y ponles el sonido:

```
(echo file 'a.mp4' & echo file 'b.mp4') > cc.txt
ffmpeg -y -f concat -i cc.txt -c copy v.mp4
ffmpeg -y -i v.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart dia-85.mp4
```

Versión 16:9 para PC:

```
ffmpeg -y -i dia-85.mp4 -filter_complex "[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=30:5,eq=brightness=-0.05[bg];[0:v]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0" -c:v libx264 -preset veryfast -crf 22 -pix_fmt yuv420p -c:a copy -movflags +faststart dia-85-pc.mp4
```

**Escúchalo completo** antes de publicarlo.

## Escenas (línea del guion → lo que se ve)

| # | Frase | En pantalla |
|---|-------|-------------|
| 0 | Todo el dinero que ganas… cuatro cuadros. | Lluvia de monedas; las 4 tarjetas aparecen una tras otra. |
| 1 | ¿En cuál estás tú? | Un hombre de traje entra y señala; aparece un "?". |
| 2 | A la izquierda… | Los cuadros de la derecha se van y los de la izquierda se agrandan. La tarjeta EMPLEADO se abre en la oficina. |
| 3 | El empleado trabaja para un jefe. | Oficina con reloj; entra el jefe y aparece el sello "TRABAJA PARA UN JEFE". |
| 4 | El autoempleado… no gana. | La cámara pasa a la tienda "MI NEGOCIO": aparece la corona, él se va, sello "CERRADO", burbuja en cama y "$0". |
| 5 | Los dos cambian tiempo por dinero… | Máquina reloj→moneda que llena un frasco y se detiene con "SE DETIENE". |
| 6 | A la derecha… | Los cuadros de la derecha se agrandan. DUEÑO DE NEGOCIO se abre en la escena del sistema. |
| 7 | El dueño de negocio tiene un sistema… | Engranajes; los trabajadores llegan uno a uno a la banda y las monedas llenan la bolsa. |
| 8 | Y el inversionista… | La cámara pasa al inversionista: siembra una moneda, crece el árbol y salen monedas. |
| 9 | De este lado, el dinero sigue entrando… | Dos paneles llenan un frasco y los dueños se desvanecen. |
| 10 | Por eso no se trata de trabajar más horas… | Reloj tachado; la figura roja camina al lado derecho y se iluminan los cuadros de la derecha. |
| 11 | Y una red de mercadeo… | La red crece nodo por nodo dentro de "DUEÑO DE NEGOCIO", con "MEDIO TIEMPO" y "SIN DEJAR TU TRABAJO". |
| 12 | Así que no importa cuánto ganas… | Una torre de monedas en AUTOEMPLEADO; luego brota una fuente de monedas desde DUEÑO DE NEGOCIO. |
| 13 | Compártelo… | Avión de papel del teléfono al grupo, que se vuelve rojo uno a uno. |
| 14 | Y si tú quieres… comenta SUMIAGO… | Logo, tarjeta con ✓, mascota hablando, comentario "SUMIAGO" y "…" escribiendo. |

Si cambias el guion, conserva las 15 líneas en el mismo orden y deja las palabras clave de `timing.py` (`EV`), porque cada efecto depende de ellas.
