---
name: gastos-hormiga
description: Crea el video del Día 23 de Tareas Diarias de Sumiago, "Gastos hormiga". Muestra cómo $1,50 de café al día se vuelven $547,50 al año y $5 diarios se vuelven $1.825; luego invita a revisar el banco y cierra con Sumiago, la red social de negocios, y "comenta SUMIAGO". Dura unos 75 s en móvil 9:16 y PC 16:9. Úsala cuando pidan hacerlo, rehacerlo o adaptarlo.
---

# Día 23 — Gastos hormiga

Es un video animado en 2D, dibujado a 1080x1920 y 30 fps, con un chico de gorra roja y buzo negro. Tiene estas escenas:

1. Una pirámide de tazas con la etiqueta "POR ADELANTADO $547" y una nube que dice "¿$547 de golpe?".
2. En el mostrador del café, una moneda cae en la caja con la etiqueta "CADA DÍA $1,50". Al lado crece una columna de monedas: el contador pasa del DÍA 1 al 365 y termina en "EN UN AÑO $547,50".
3. En la mesa aparecen el café $1,50, el snack $1,80, la suscripción Premium $9,99/mes y la bolsa OFERTA $3, con el aviso "¡ES BARATO!". Luego sale el letrero "GASTOS HORMIGA" y las hormigas se llevan las monedas. Al final las hormigas se comen las columnas de "TU SUELDO".
4. Escena de "dale like" con un pulgar que se toca.
5. Un calendario de 2027 que se llena de monedas hasta "AL AÑO $1.825", con signos "?" en "ni recuerdas".
6. Una X roja sobre el café que sale volando con "¡CLARO QUE NO!".
7. El celular "Mi banco" con sus movimientos, el total "PEQUEÑOS GASTOS $44,97" y una ✓ o una ✗ en cada gasto.
8. El celular se transforma en la tarjeta de Sumiago, "LA RED SOCIAL DE NEGOCIOS". Aparece "GENERAR INGRESOS" con monedas y el chico con su café.
9. El mundo con un avión, la maleta, el portátil y el texto "NÓMADA DIGITAL".
10. Una caja de comentario que escribe "SUMIAGO", la pastilla "ENLACE EN MI PERFIL" y el cierre con el logo y sumiago.com.

Reglas:
- Los colores son rojo, negro, blanco y gris; solo las monedas van en dorado.
- Los subtítulos salen en mayúsculas, palabra por palabra, desde una máscara. Las palabras clave llevan caja roja.
- La música va bajita, unos 12 dB por debajo de la voz, y lleva efectos sincronizados con cada palabra.
- La voz es la de Fish "narrador educativo sumiago" (`bd35c17b29c54d3e9d2663863a28d212`), con el modelo `s2.1-pro-free`.
- No se prometen ganancias: el texto dice "aprendes a generar ingresos".

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Pasos

Requiere Python 3.10+, FFmpeg, la fuente **Inter** (Inter Black) y `pip install cairocffi numpy`.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo
export FISH_API_KEY=tu_clave        # Windows: set FISH_API_KEY=tu_clave
python voz.py                       # voz/l00.wav ... una por frase de guion.json
python audio.py                     # mix.wav (voz + música + efectos)
N=$(python -c "import math,json,subprocess;print(math.ceil(json.loads(subprocess.check_output(['python','hormiga.py','info']))['TOTAL']*30))")
python hormiga.py 0 $((N/2)) p1.mp4 & python hormiga.py $((N/2)) $N p2.mp4 & wait
printf "file p1.mp4\nfile p2.mp4\n" > l.txt
ffmpeg -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 22 -pix_fmt yuv420p -af loudnorm=I=-16:TP=-1.5:LRA=11 -c:a aac -b:a 160k -shortest -movflags +faststart dia-23.mp4
```

Para ver cuadros sueltos antes de renderizar: `python hormiga.py still 10 25 47`.

Versión PC 16:9 (el video vertical en el centro sobre un fondo desenfocado):

```
ffmpeg -i dia-23.mp4 -filter_complex "[0:v]split[a][b];[a]scale=480:270:force_original_aspect_ratio=increase,crop=480:270,boxblur=12:2,eq=brightness=-0.12,scale=1920:1080[bg];[b]scale=608:1080[fg];[bg][fg]overlay=(W-w)/2:0,format=yuv420p" -map 0:a -c:v libx264 -crf 23 -c:a copy dia-23-pc.mp4
```

**Nunca subas la clave de Fish a GitHub.** Para cambiar el texto, edita `guion.json`: `t` es el subtítulo y `v` es lo que dice la voz, con los números en letras. Las escenas son las funciones `sc_*` de `hormiga.py`; su orden y cuándo empieza cada una están en `SCENES`. Los efectos de sonido están en `audio.py`, sincronizados con `wt(frase, 'palabra')`.
