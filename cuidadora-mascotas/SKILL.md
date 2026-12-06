---
name: cuidadora-mascotas
description: Crea el video "María, la cuidadora de perros" (Día 90 de Tareas Diarias de Sumiago): María se queda sin clientes, ve un video de Sumiago, publica gratis su servicio en el Marketplace (Servicios > Mascotas) y le escriben por WhatsApp clientes de su zona; en móvil 9:16 y PC 16:9 diseñado en horizontal. Úsala para hacer, rehacer o adaptar este video o historias parecidas de servicios.
---

# Día 90 — "María, la cuidadora de perros"

Historia narrada de unos 52 s. Vertical 1080x1920 y horizontal 1920x1080 a 30 fps, dibujados con código (cairo), en rojo, negro, blanco y gris con escenarios de color (casa, calle con sol, noche). Subtítulos palabra por palabra con la palabra clave en recuadro rojo. Voz "narrador educativo sumiago".

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+ y FFmpeg. `pip install pycairo numpy pillow`. Fuente **Inter** instalada.
- Tu clave de Fish Audio en `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.**

## Archivos

- `guion.txt`: 12 líneas, una por escena (guion aprobado).
- `scripts/voz.py`, `timing.py`, `eventos.py`, `motor.py`, `sonido.py`: voz, tiempos, eventos por palabra, motor y sonido.
- `scripts/piezas.py`: personajes de cuerpo entero (`muneco`, con pelo largo para María), billetes, tarjetas, cursor y subtítulos.
- `scripts/render.py`: perro animado (`perro`: anda, mueve la cola, se sienta, salta), correas, casa, calle que avanza, noche, celular, feed con el video de Sumiago, formulario "Publicar anuncio", anuncio armado, chat de WhatsApp, y las 12 escenas.
- `scripts/render16.py`: versión de computadora diseñada en horizontal: a la izquierda "LA HISTORIA DE MARÍA", el título de cada momento, subtítulos grandes y progreso; a la derecha la escena.
- `scripts/audio.py`: música y efectos. Crea `mix.wav`.

## Pasos

```
set FISH_API_KEY=tu_clave            (Linux/Mac: export FISH_API_KEY=tu_clave)
python ruta/cuidadora-mascotas/scripts/voz.py
python ruta/cuidadora-mascotas/scripts/audio.py
python ruta/cuidadora-mascotas/scripts/render.py test 2 4.5 8 12 18 21 26 30 35 40 44 49
python ruta/cuidadora-mascotas/scripts/render16.py test 4.5 26 40
python ruta/cuidadora-mascotas/scripts/render.py total
python ruta/cuidadora-mascotas/scripts/render.py seg 0 N v.mp4
python ruta/cuidadora-mascotas/scripts/render16.py seg 0 N hv.mp4
ffmpeg -y -i v.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart dia-90.mp4
ffmpeg -y -i hv.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart dia-90-pc.mp4
ffmpeg -y -i dia-90.mp4 -vf scale=540:960 -c:v libx264 -preset veryfast -crf 28 -c:a aac -b:a 96k -movflags +faststart dia-90.lite.mp4
ffmpeg -y -i dia-90-pc.mp4 -vf scale=960:540 -c:v libx264 -preset veryfast -crf 28 -c:a aac -b:a 96k -movflags +faststart dia-90-pc.lite.mp4
ffmpeg -y -ss 7.5 -i dia-90.mp4 -frames:v 1 -vf scale=540:960 dia-90.jpg
ffmpeg -y -ss 7.5 -i dia-90-pc.mp4 -frames:v 1 -vf scale=960:540 dia-90-pc.jpg
```

(`seg` acepta tramos: puedes partir 0..N en varias ventanas y unirlas con `ffmpeg -f concat`.)

## Escenas

| # | Frase | En pantalla |
|---|-------|-------------|
| 0 | María cuida perros… le dejan su mascota en casa, o ella los visita… | Sala de María con dos perros; entra un cliente con su perro con correa; tarjeta con la casa de María, la del cliente y el camino punteado. |
| 1 | También los saca a pasear por el barrio… | Calle soleada que avanza, María caminando con tres perros con correa; corazones en "encanta". |
| 2 | Pero un día los clientes dejaron de llegar. | Agenda con perros que se tachan día por día y "0 clientes". |
| 3 | La correa colgada, el teléfono en silencio… | Correa en el gancho ("sin paseos"), teléfono en silencio, reloj, María triste y "z z z". |
| 4 | Una noche… un video de Sumiago sobre el Marketplace. | Noche con luna; María en el sofá con el celular; en el feed sube el video de Sumiago "MARKETPLACE · Publica gratis". |
| 5 | Y pensó: «¿Y si publico ahí mi servicio?». | Globo de pensamiento y bombillo. |
| 6 | Entró a sumiago.com y publicó su anuncio gratis en Servicios, Mascotas… | Celular: se escribe sumiago.com, "Publicar anuncio", sello GRATIS, se eligen Servicios y Mascotas, se escribe el título y se toca Publicar. |
| 7 | Le puso sus fotos, su zona y su WhatsApp. | El anuncio se arma: foto grande y miniaturas, "Tu zona", botón de WhatsApp. |
| 8 | Al día siguiente sonó el teléfono… de su misma zona, interesado… | Celular que vibra con el primer mensaje; mapa con los dos pines en la misma zona; "¡Interesado!". |
| 9 | Después llegó otro mensaje, y otro más… sin intermediarios. | Más mensajes en el chat, contador y "Directo a ti, sin intermediarios". |
| 10 | Hoy María vuelve a salir con la correa llena… | Calle otra vez, María con cinco perros y el logo de Sumiago. |
| 11 | Si quieres dar a conocer tu servicio, visita mi perfil o entra a sumiago.com. | Logo, perros sentados, "Visita mi perfil" y "sumiago.com" con clic. |

Datos reales usados: en el Marketplace cualquier persona publica 1 anuncio gratis y existe la categoría Servicios > Mascotas; los interesados escriben directo al WhatsApp del anunciante.
