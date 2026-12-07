---
name: dia-92
description: Crea el video del Día 92 de Tareas Diarias de Sumiago, "El tercer video" (historia de Andrés y Carlos, de un video de Sumiago al Marketplace con dropshipping, 40 carros y +10 llamadas al día; cierre "comenta SUMIAGO"), en móvil 9:16 y PC 16:9. Úsala cuando pidan hacer, rehacer o adaptar el video del Día 92.
---

# Día 92 — "El tercer video"

Reel vertical de 1080x1920 a 30 fps, de unos 81 s. Es una historia que vende sin decir "regístrate".

- **Andrés:** el sueldo no le alcanza. Ignora dos videos de Sumiago, con el tercero se registra y empieza a hacer las tareas diarias.
- **Carlos:** vende carros usados. Ve el estado de WhatsApp de Andrés, activa la membresía anual y publica 40 carros. La comunidad de dropshipperos los comparte, y ahora tiene más de 10 llamadas al día y cierra de 3 a 5 ventas por semana.

Al final la pregunta pone a quien mira en el lugar de Andrés.

Lleva fondo blanco con los colores de Sumiago (rojo, negro y gris), música bajita hecha por código, efectos de sonido y subtítulos palabra por palabra.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Técnicas que aplica

- **Texto revelado desde una máscara:** todos los títulos.
- **Movimientos encadenados:**
  - La barra del sueldo se vacía y las monedas vuelan a la casa del arriendo.
  - Las tareas se marcan una tras otra.
  - Los dropshipperos aparecen uno a uno.
  - Los sellos "VENDIDO" caen uno tras otro.
- **Cámara que sigue algo importante:** sigue el video de Andrés desde sus redes, pasando por el "ESTADO", hasta el teléfono de Carlos.
- **Objetos que se transforman para presentar la escena siguiente:**
  - La pantalla del teléfono se abre hacia adentro de Sumiago.
  - La tarjeta del carro crece y se vuelve la vitrina de 40 carros.
  - Un carro se vuelve el teléfono que suena.
  - Todo regresa a un solo video, "TAREA DEL DÍA".
- **Sincronización con la voz:** cada efecto entra en la palabra exacta (`EV` en `timing.py`). El contador de carros llega a 40 cuando la voz dice "cuarenta" y el de llamadas a 10 en "diez".

## Qué necesitas

- Python 3.10+ y FFmpeg en el PATH.
- Paquetes: `pip install pillow numpy opencv-python-headless`
- Fuente **Poppins Bold**: `Poppins-Bold.ttf` instalada o copiada a `fonts/` dentro de la skill. Si no está, usa Arial Bold.
- Las imágenes ya vienen en `assets/`:
  - mascota, mascota con el pulgar arriba y logo;
  - `personajes/`: Andrés = `mateo`, Carlos = `nico`, y la comunidad.
- Tu clave de Fish Audio en `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.**

## Archivos

- `guion.txt`: las 14 frases, una por línea. Cada línea es una escena.
- `scripts/voz.py`: voz de la mascota en Fish Audio (`bd35c17b29c54d3e9d2663863a28d212`).
  - Usa el modelo gratis `s2.1-pro-free`.
  - Con saldo en tu cuenta puedes usar el modelo normal: `set FISH_MODEL=s1`.
  - Crea `voice.wav` y `durs.json`.
- `scripts/timing.py`: tiempos por palabra alineados a las pausas reales de la voz, y los momentos de cada efecto.
- `scripts/lib.py`: motor común: texto con máscara, burbujas, mascota que habla, monedas, sellos, confeti y subtítulos.
- `scripts/render.py`: las 14 escenas.
- `scripts/audio.py`: voz, música bajita y efectos de sonido. Los efectos son: whoosh, pops, monedas, clic, timbre de llamada, sellos y dings. Crea `mix.wav`.

## Pasos

Trabaja en una carpeta vacía y ejecuta desde ahí:

```
set FISH_API_KEY=tu_clave
python ruta/dia-92/scripts/voz.py
python ruta/dia-92/scripts/audio.py
python ruta/dia-92/scripts/render.py test 2 10 15 22 34 41 48 55 63 70 79
```

Revisa las imágenes `test_*.jpg`. Luego saca el video en dos partes (puedes correrlas en dos ventanas). `N` es la duración total × 30; con la voz original, `N = 2441`:

```
python ruta/dia-92/scripts/render.py seg 0 1220 a.mp4
python ruta/dia-92/scripts/render.py seg 1220 2441 b.mp4
(echo file 'a.mp4' & echo file 'b.mp4') > cc.txt
ffmpeg -y -f concat -i cc.txt -c copy v.mp4
ffmpeg -y -i v.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart dia-92.mp4
```

Versión 16:9 para PC:

```
ffmpeg -y -i dia-92.mp4 -filter_complex "[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=30:5,eq=brightness=-0.05[bg];[0:v]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0" -c:v libx264 -preset veryfast -crf 22 -pix_fmt yuv420p -c:a copy -movflags +faststart dia-92-pc.mp4
```

**Escúchalo completo** antes de publicarlo.

## Escenas

| # | Frase | En pantalla |
|---|-------|-------------|
| 0 | El sueldo no le alcanzaba… | Andrés triste; la barra del sueldo se vacía en el arriendo; calendario casi sin usar. |
| 1 | Una noche… el tercero… | Teléfono con el feed que se desplaza hasta el video de Sumiago; 1.º y 2.º tachados, 3.º brillando. |
| 2 | "Mira de qué se trata"… se registró. | Botón REGISTRARME pulsado, confeti; la pantalla se abre hacia adentro. |
| 3 | Adentro entendió… | Logo; muro de videos de Sumiago de muchas personas; monedas desde las 4 esquinas. |
| 4 | Abrió cuentas… tareas diarias… | 4 cuentas nuevas; lista de tareas con check; interruptor "MODO SEMIAUTOMÁTICO" activado. |
| 5 | Carlos vio su estado… carros usados… | La cámara sigue el video hasta el teléfono de Carlos; carros con "SE VENDE" y sello "0 VENTAS". |
| 6 | Marketplace… "Parcero, ¿eso qué es?" | Chat con el estado del Marketplace; Carlos escribe y habla. |
| 7 | Dropshipping… comisión que tú eliges. | El carro en el centro, la comunidad alrededor con líneas y monedas, y el deslizador de comisión. |
| 8 | Se registró, membresía anual, cuarenta carros. | La tarjeta se vuelve vitrina; el contador sube hasta 40 en "cuarenta"; chips REGISTRADO y MEMBRESÍA ANUAL. |
| 9 | La comunidad los comparte… | Los 40 carros salen volando hacia los dropshipperos y aparecen iconos de redes. |
| 10 | +10 llamadas… 3 a 5 ventas. | Un carro se vuelve el teléfono que suena; +10 LLAMADAS AL DÍA; sellos VENDIDO encadenados. |
| 11 | Todo empezó con un video… | Todo regresa a un video en el teléfono de Andrés; "TAREA DEL DÍA" ✓. |
| 12 | Ahora mismo tú… ¿el próximo Andrés? | "ESTE VIDEO"; botones IGNORAR / SER EL PRÓXIMO ANDRÉS; el cursor va al rojo. |
| 13 | Comenta SUMIAGO… enlace. | Logo, mascota hablando, comentario "SUMIAGO" y "ENLACE EN PERFIL". |

Si cambias el guion, conserva las 14 líneas en el mismo orden y las palabras clave de `timing.py` (`EV`).
