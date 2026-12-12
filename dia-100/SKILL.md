---
name: dia-100
description: Crea el video del Día 100 de Tareas Diarias de Sumiago, "Clientes para tu barbería". Una barbería nueva pasa de Instagram a un link de reservas, reseñas con estrellas, portada de negocio en Google, promo de fidelidad y mensaje de regreso. Dura unos 73 s y va en móvil 9:16 y PC 16:9. Úsala cuando pidan hacer, rehacer o adaptar este video a otro negocio.
---

# Día 100 — Clientes para tu barbería

Narrador: voz de Fish "narrador educativo sumiago" (`bd35c17b29c54d3e9d2663863a28d212`), modelo gratis `s2.1-pro-free`.

Escenas (ilustración plana, colores rojo, negro, blanco y gris):

1. Fachada de la BARBERÍA, se corta la cinta y nadie entra.
2. Zoom al sillón: el barbero toma la foto y aparece Instagram con corazones.
3. Celular con la bandeja de Instagram llena de "¿Cuánto cuesta?".
4. Link en el perfil → portada con servicios → elige hora → "Reserva confirmada".
5. Mapa con la barbería sin reseñas y un "?".
6. "Califica tu visita": 5 estrellas, comentario y "Publicar reseña".
7. Búsqueda "barbería cerca": sale primera con 4.9 y luego su portada con reseñas.
8. Un cliente que vino una vez se va y no vuelve.
9. Tarjeta "Dale like".
10. QR Fidelidad: sellos 1-10, el 5º con 50 % y el 10º GRATIS.
11. Calendario de un mes y notificación "¡Te extrañamos! Reserva otra vez".
12. Fila de clientes, estrellas sobre el letrero y confeti.
13. "LINK EN MI PERFIL" y cierre con el logo de Sumiago y sumiago.com.

Subtítulos arriba, palabra por palabra, con las palabras clave en recuadro rojo. Barra inferior con 5 íconos que se encienden (inicio, Instagram, link, estrella, campana).

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Pasos

Requiere Python 3.10+, FFmpeg y `pip install cairocffi numpy`. Fuente: Fira Sans instalada en el sistema.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo
export FISH_API_KEY=tu_clave
python voz.py                 # una pista por frase en voz/
python audio.py               # mix.wav: voz + música bajita + efectos
N=$(python -c "import math,json,subprocess;print(math.ceil(json.loads(subprocess.check_output(['python','render.py','info']))['TOTAL']*30))")
python render.py 0 $((N/2)) p1.mp4 & python render.py $((N/2)) $N p2.mp4 & wait
printf "file p1.mp4\nfile p2.mp4\n" > l.txt
ffmpeg -f concat -i l.txt -c copy v.mp4
ffmpeg -i v.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart dia100.mp4
```

**Nunca subas la clave a GitHub.** El texto está en `guion.json` (`t` = subtítulo, `v` = lo que lee la voz, con los números en letras).

Versión PC 16:9 (el video al centro sobre su propio fondo desenfocado):

```
ffmpeg -i dia100.mp4 -filter_complex "[0:v]split[a][b];[a]scale=480:270:force_original_aspect_ratio=increase,crop=480:270,boxblur=12:2,eq=brightness=-0.12,scale=1920:1080[bg];[b]scale=608:1080[fg];[bg][fg]overlay=(W-w)/2:0,format=yuv420p" -map 0:a -c:v libx264 -crf 21 -c:a copy dia100-pc.mp4
```

Para Tareas Diarias van a `assets/tareas/videos-{movil,pc}/` como `dia-100.mp4`, `dia-100.lite.mp4` (540x960 / 960x540) y `dia-100.jpg` (cuadro del segundo 62).

Para otro negocio cambia los textos de `guion.json` y los rótulos en `render.py` ("BARBERÍA", "Barbería Pro", servicios y precios).
