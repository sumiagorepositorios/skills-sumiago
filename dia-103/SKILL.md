---
name: dia-103
description: Crea el video del Día 103 de Tareas Diarias de Sumiago, "Dos barberías". En pantalla dividida, la barbería CON SUMIAGO se llena gracias a su portada de negocio, el QR de fidelidad, los sellos digitales (50% al quinto corte) y los recordatorios, mientras la de al lado SIN SUMIAGO sigue con tarjetas de papel. Dibujos de palitos, 9:16 y 16:9, unos 55 s. Úsala para hacerlo, rehacerlo o cambiar el negocio (peluquería, uñas, lavadero…).
---

# Día 103 — Dos barberías

Pantalla dividida al estilo "Regular vs Pro": a la izquierda **CON SUMIAGO** (Barbería Estilo) y a la derecha **SIN SUMIAGO** (Barbería Clásica). El tablero "CORTES" de la izquierda sube sin parar, se llena de clientes y de billetes; la de la derecha se queda vacía y el barbero termina triste con las tarjetas de papel volando.

Historia (una escena por frase de `guion.json`):
1. Dos barberías, mismo corte, mismo precio.
2. La de la izquierda se llena. ¿Por qué?
3. Su dueño vio en redes un video de cómo tener clientes fieles.
4. Se registró gratis en Sumiago y creó la portada de su barbería (celular con la portada).
5. Activó el QR de fidelidad: escanea y regístrate en la app.
6. Un sello digital por corte; al quinto, 50% de descuento.
7. La quinta vez el cliente salió feliz: pagó la mitad.
8. La portada envía recordatorios: "Ya te toca tu corte".
9. La de al lado sigue con tarjetas de papel que se pierden.
10. Si te gusta este contenido, dale like.
11. Cierre: crea gratis tu portada de negocio en Sumiago. Visita el enlace de mi perfil.

Reglas: colores rojo, negro, blanco y gris; no se prometen ganancias; voz Fish "narrador educativo sumiago" (`bd35c17b29c54d3e9d2663863a28d212`), modelo `s2.1-pro-free`.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Pasos

Requiere Python 3.10+, FFmpeg, `pip install cairocffi numpy pillow requests` y la fuente **Poppins Bold** instalada en el sistema.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo
export FISH_API_KEY=tu_clave
python3 voz.py                                   # voz/vNN.wav, una por escena
python3 render.py still 3 20 33 44               # cuadros de prueba en salida/
N=$(python3 -c "import math,json,subprocess;print(math.ceil(json.loads(subprocess.check_output(['python3','render.py','info']))['TOTAL']*30))")
python3 render.py video 0 $((N/2)) salida/p1.mp4 & python3 render.py video $((N/2)) $N salida/p2.mp4 & wait
python3 audio.py                                 # salida/mix.wav (voz + música + tijeras y campanitas)
cd salida && printf "file p1.mp4\nfile p2.mp4\n" > l.txt && ffmpeg -f concat -i l.txt -c copy v.mp4
ffmpeg -i v.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -af loudnorm=I=-15:TP=-1.5 -shortest -movflags +faststart dia103.mp4 && cd ..
SIN_SUB=1 python3 render.py still 33 && python3 portada.py   # portada 9:16 y miniaturas de YouTube
```

Versión PC 16:9:

```
ffmpeg -i salida/dia103.mp4 -filter_complex "[0:v]split[a][b];[a]scale=480:270:force_original_aspect_ratio=increase,crop=480:270,boxblur=12:2,eq=brightness=-0.12,scale=1920:1080[bg];[b]scale=608:1080[fg];[bg][fg]overlay=(W-w)/2:0,format=yuv420p" -map 0:a -c:v libx264 -crf 21 -c:a copy salida/dia103-pc.mp4
```

**Nunca subas la clave a GitHub.** Para cambiar la historia edita `guion.json` (`voz` = lo que dice el narrador; `sub` = subtítulos, lo que va entre `*asteriscos*` sale en rojo). Los nombres de los negocios están en `barberia()` y las tarjetas del celular en `tarjeta()` de `render.py`.
