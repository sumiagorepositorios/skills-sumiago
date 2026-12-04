---
name: barberia-agenda
description: Crea el video "La silla vacía" (Día 86 de Tareas Diarias de Sumiago) para barberías: el celular que no para, la fila y el martes vacío, y la solución con la portada de negocio (agenda de turnos, precios y reseñas), con cierre "comenta SUMIAGO", en móvil 9:16 y PC 16:9. Úsala cuando pidan hacer, rehacer o adaptar este video o uno parecido para otro negocio.
---

# Día 86 — "La silla vacía" (barberías)

Reel vertical 1080x1920 a 30 fps, de unos 45–55 s según la voz. Sigue el estilo del video de barberías del Día 83: escenario azul oscuro con reflectores, personajes planos, subtítulos arriba palabra por palabra con las palabras clave en caja roja, números de colores (1 rosa, 2 amarillo, 3 morado) y cierre con la portada de negocio, comentario "SUMIAGO", mensaje directo y logo. Todo se dibuja con código (cairo). No usa marcas ni logos de apps reales.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+ y FFmpeg en el PATH.
- Paquetes: `pip install pycairo numpy pillow`
- Fuente **Inter** (Regular, Bold y Black) instalada.
- `assets/logo-color.png` (logo de Sumiago, ya viene).
- Tu clave de Fish Audio en `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.**

## Archivos

- `guion.txt`: 13 frases, una por línea. Cada línea es una escena.
- `scripts/voz.py`: voz oficial de Sumiago en Fish Audio (`bd35c17b29c54d3e9d2663863a28d212`, modelo `s2.1-pro-free`; con saldo puedes usar `FISH_MODEL=s1`). Crea `voice.wav` y `durs.json`.
- `scripts/timing.py`: tiempos por palabra alineados a las pausas de la voz y subtítulos. **Sin voz** usa tiempos estimados y el video sale marcado "BORRADOR SIN VOZ" (sirve para revisar escenas).
- `scripts/eventos.py`: palabra del guion en la que ocurre cada animación y cada efecto.
- `scripts/motor.py`: motor común de dibujo (fondo, subtítulos, personajes, teléfono, portada, bucle de render). Es igual en las skills `barberia-sellos`, `molde-viral`, `dia-84` y `regalo-de-pedrito`.
- `scripts/render.py`: las 13 escenas.
- `scripts/sonido.py` + `scripts/audio.py`: música lo-fi suave hecha por código (Am7–Dm7–G7–Cmaj7, 90 bpm) que baja cuando habla la voz + efectos (máquina, vibración, mensajes, pops, dings, tijeras, caja registradora). Crean `mix.wav`.

## Pasos

En una carpeta vacía:

```
set FISH_API_KEY=tu_clave            (Linux/Mac: export FISH_API_KEY=tu_clave)
python ruta/barberia-agenda/scripts/voz.py
python ruta/barberia-agenda/scripts/audio.py
python ruta/barberia-agenda/scripts/render.py test 2 8 15 22 30 38 45
```

Revisa los `test_*.jpg`. `python ruta/barberia-agenda/scripts/render.py total` da el número de cuadros `N`; saca el video en dos partes (en dos ventanas va más rápido):

```
python ruta/barberia-agenda/scripts/render.py seg 0 MITAD a.mp4
python ruta/barberia-agenda/scripts/render.py seg MITAD N b.mp4
(echo file 'a.mp4' & echo file 'b.mp4') > cc.txt
ffmpeg -y -f concat -i cc.txt -c copy v.mp4
ffmpeg -y -i v.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart dia-86.mp4
```

PC 16:9 (fondo difuminado):

```
ffmpeg -y -i dia-86.mp4 -filter_complex "[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=30:5,eq=brightness=-0.05[bg];[0:v]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0" -c:v libx264 -preset veryfast -crf 22 -pix_fmt yuv420p -c:a copy -movflags +faststart dia-86-pc.mp4
```

Versiones livianas y miniaturas para Tareas Diarias:

```
ffmpeg -y -i dia-86.mp4 -vf scale=540:960 -c:v libx264 -preset veryfast -crf 28 -c:a aac -b:a 96k -movflags +faststart dia-86.lite.mp4
ffmpeg -y -i dia-86-pc.mp4 -vf scale=960:540 -c:v libx264 -preset veryfast -crf 28 -c:a aac -b:a 96k -movflags +faststart dia-86-pc.lite.mp4
ffmpeg -y -ss 3 -i dia-86.mp4 -frames:v 1 -vf scale=540:960 dia-86.jpg
ffmpeg -y -ss 3 -i dia-86-pc.mp4 -frames:v 1 -vf scale=960:540 dia-86-pc.jpg
```

Portada para redes (`portada-redes.png` vertical y `portada-redes-16x9.png` horizontal):

```
python ruta/barberia-agenda/scripts/portada_redes.py
```

**Escúchalo completo** antes de publicarlo.

## Escenas (línea del guion → lo que se ve)

| # | Frase | En pantalla |
|---|-------|-------------|
| 0 | Si tuviera una barbería, esto es lo primero que arreglaría. | Barbero grande con la máquina vibrando; etiqueta roja "#1". |
| 1 | No es el corte. Es el celular. | Tijeras "EL CORTE" que se tachan; entra el celular vibrando con "99+". |
| 2 | Cada cinco minutos: ¿hay turno? ¿Cuánto el fade? ¿A qué hora cierras? | Reloj "5 min"; chat de clientes que se llena con cada pregunta y más mensajes; el contador sube. |
| 3 | Y tú contestando, con la máquina en la mano. | Cliente molesto en la silla roja; el barbero con la máquina en una mano y el celular en la otra; gota de sudor. |
| 4 | Mientras tanto, la fila crece… y el que tiene prisa, se va. | Bancas que se llenan, cartel "FILA", uno mira el reloj y se va: "−1 cliente". |
| 5 | El sábado, todos a la misma hora. Y el martes, la silla vacía. | Calendario SÁB con muchos clientes a las 10:00; pasa a MAR con la silla vacía, reloj y "0 clientes". |
| 6 | Por eso yo crearía una portada en Sumiago con tres cosas. | Portada "Barbería Norte" y las tarjetas 1 Agenda, 2 Precios, 3 Reseñas. |
| 7 | Una: agenda. El cliente elige el día y la hora, sin escribirte. | Teléfono "Reserva tu turno": toca MAR y 4:30, "Turno reservado" y aviso "Carlos reservó el martes 4:30". |
| 8 | Dos: precios a la vista. Nadie vuelve a preguntar cuánto. | Lista "Cortes y precios"; burbuja "¿Cuánto?" que se tacha. |
| 9 | Tres: reseñas. Cinco estrellas convencen más que cualquier anuncio. | Tres reseñas con estrellas que se llenan; un "ANUNCIO" gris que se tacha. |
| 10 | Y para el martes flojo, un botón: martes de fade, veinte por ciento. | Portada con botones; el botón rojo "Martes de fade: 20% de descuento" se sacude y sale el sello "-20%". |
| 11 | Resultado: el sábado en orden, el martes lleno, y tú cortando, no chateando. | Lista de turnos del sábado con ✓, sillas del martes llenas con "LLENO" y el barbero cortando con el celular boca abajo; "chat" tachado. |
| 12 | ¿Tienes barbería? Comenta SUMIAGO y te muestro cómo quedaría tu portada de negocio virtual. | Portada, comentario "SUMIAGO" que se escribe, mensaje directo con "Ver mi portada / Otro negocio" y logo de Sumiago. |

## Para adaptarlo a otro negocio

Cambia el guion (mantén 13 líneas en el mismo orden) y las palabras de `eventos.py` si cambias las palabras clave, porque cada animación depende de ellas. Los textos de la portada, servicios, precios y reseñas están en `render.py` (`portada`, `e7`, `e8`, `e9`). Los números en la voz van escritos en palabras.
