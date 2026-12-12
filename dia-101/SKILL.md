---
name: dia-101
description: Crea el video del Día 101 de Tareas Diarias de Sumiago, "La historia de Juancito". Es una historia didáctica que explica el plan de compensación (Start→Max, los 7 bonos, pagos los días 5 y 20, referidos de regalo) con un emprendedor digital. Dura unos 2:10 en móvil 9:16 y PC 16:9. Úsala cuando pidan hacerlo, rehacerlo o cambiarle el personaje.
---

# Día 101 — La historia de Juancito

Juancito vende cursos de diseño por internet y casi no vende. Entra a Sumiago y publica en Clasificados. Luego se activa con Start, activa el dropshipping en el Marketplace y recomienda Sumiago. Pedro entra con Plus y Laura con Max, y él gana la Bienvenida de primera y segunda generación. Después sube a Max pagando la diferencia. Siguen Red 10, Fondo Comunidad con Ganancia Compartida 50/50, Líder en 6 generaciones, Residual en 10 niveles, Retiros con el 5 %, Mundial con el 10 % y 5 directos Max, y la billetera los días 5 y 20. Cierra con "12 meses después" e ingreso extra sin cifras, los referidos de regalo por Tareas Diarias, el chat de la comunidad y "comenta SUMIAGO".

Reglas:
- No se dan cifras de ganancias.
- La etiqueta "Historia de ejemplo" sale abajo en todo el video.
- Los colores son rojo, negro, blanco y gris.
- La voz es la de Fish "narrador educativo sumiago" (`bd35c17b29c54d3e9d2663863a28d212`), modelo `s2.1-pro-free`.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Pasos

Requiere Python 3.10+, FFmpeg, `pip install cairocffi numpy` y la fuente Fira Sans.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo
export FISH_API_KEY=tu_clave
python voz.py            # voz/l00.wav ... (una por frase de guion.json)
python audio.py          # mix.wav
N=$(python -c "import math,json,subprocess;print(math.ceil(json.loads(subprocess.check_output(['python','juan.py','info']))['TOTAL']*30))")
python juan.py 0 $((N/2)) p1.mp4 & python juan.py $((N/2)) $N p2.mp4 & wait
printf "file p1.mp4\nfile p2.mp4\n" > l.txt && ffmpeg -f concat -i l.txt -c copy v.mp4
ffmpeg -i v.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart dia101.mp4
```

Para ver cuadros sueltos antes de renderizar: `python juan.py still 10 40 90`.

Versión PC 16:9:

```
ffmpeg -i dia101.mp4 -filter_complex "[0:v]split[a][b];[a]scale=480:270:force_original_aspect_ratio=increase,crop=480:270,boxblur=12:2,eq=brightness=-0.12,scale=1920:1080[bg];[b]scale=608:1080[fg];[bg][fg]overlay=(W-w)/2:0,format=yuv420p" -map 0:a -c:v libx264 -crf 21 -c:a copy dia101-pc.mp4
```

**Nunca subas la clave a GitHub.** Para cambiar la historia, edita `guion.json` (`t` = subtítulo, `v` = voz con los números en letras). Las escenas están en `scene()` de `juan.py` y van una por frase.
