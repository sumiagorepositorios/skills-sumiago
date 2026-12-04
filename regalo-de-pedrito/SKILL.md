---
name: regalo-de-pedrito
description: Crea el video "El regalo de Pedrito" (Día 82 de Tareas Diarias de Sumiago): historia animada de Alfonzo, un carpintero sin trabajo que no tiene para el cumpleaños de su hijo, se registra gratis en Sumiago, vende sus muebles y a los seis meses le regala una consola, con tres voces, en móvil 9:16 y PC 16:9. Úsala cuando pidan hacer, rehacer o adaptar el video del Día 82.
---

# Día 82 — "El regalo de Pedrito"

Reel vertical 1080x1920 a 30 fps, de unos 2 minutos según las voces. Es una historia con personajes planos: Alfonzo (camisa de cuadros y bigote) y su hijo Pedrito (camisa azul y gorro de fiesta). Los subtítulos van abajo en una caja: blanca con texto negro para el diálogo, con el nombre encima (ALFONZO / PEDRITO), y gris oscura para el narrador y el video de Sumiago. Todo se dibuja con código (cairo).

**Importante:** esta skill **recrea** el video con el motor común (mismo guion y mismo mensaje), pero **no es una copia exacta** del video publicado: ese se hizo con otro código que no se guardó. Las voces son las **probables** del original.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+ y FFmpeg en el PATH.
- Paquetes: `pip install pycairo numpy pillow`
- Fuente **Inter** (Regular, Bold y Black) instalada.
- `assets/logo-color.png` (ya viene).
- Tu clave de Fish Audio en `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.**

## Voces (en `scripts/voz.py`, `VOCES`)

En `guion.txt`, cada línea empieza con la letra de su voz:

- `N|` narrador: "Presentador" `6d13d023d0f44401a6070bdfde9ef620`
- `A|` Alfonzo: voz de hombre `ac3a6d071a1e402eb0455c69aa931d3b`, un poco más grave
- `P|` Pedrito: `65c2169f8afc4766a1dae5c6400e379e`, subida de tono para que suene a niño
- `V|` el video de Sumiago que ve Alfonzo: voz oficial `bd35c17b29c54d3e9d2663863a28d212`

Modelo `s2.1-pro-free`; con saldo puedes usar `FISH_MODEL=s1`. Si una voz no te convence, cambia su id o su filtro en `VOCES`.

## Archivos

- `guion.txt`: 22 líneas, una por escena.
- `scripts/timing.py`, `scripts/eventos.py`, `scripts/motor.py`: tiempos, palabra de cada animación y motor común. **Sin voz** marca "BORRADOR SIN VOZ".
- `scripts/render.py`: personajes (Alfonzo, Pedrito y el vecino), fondos (cuarto con vela, calle, cuarto de día, noche, app, gráficas, barrio y sala) y las 22 escenas.
- `scripts/sonido.py` + `scripts/audio.py`: música hecha por código (triste al inicio, alegre desde que se registra, emotiva en el regalo) y efectos (golpes en puertas, grillos, celular, pops, monedas y confeti). Crean `mix.wav`.

## Pasos

En una carpeta vacía:

```
set FISH_API_KEY=tu_clave            (Linux/Mac: export FISH_API_KEY=tu_clave)
python ruta/regalo-de-pedrito/scripts/voz.py
python ruta/regalo-de-pedrito/scripts/audio.py
python ruta/regalo-de-pedrito/scripts/render.py test 3 15 30 45 60 75 90 105
python ruta/regalo-de-pedrito/scripts/render.py total
```

`total` da el número de cuadros `N`. Saca el video en dos partes (en dos ventanas va más rápido) y únelo con el sonido:

```
python ruta/regalo-de-pedrito/scripts/render.py seg 0 MITAD a.mp4
python ruta/regalo-de-pedrito/scripts/render.py seg MITAD N b.mp4
(echo file 'a.mp4' & echo file 'b.mp4') > cc.txt
ffmpeg -y -f concat -i cc.txt -c copy v.mp4
ffmpeg -y -i v.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart dia-82.mp4
```

PC 16:9, versiones livianas y miniaturas: los mismos comandos de la skill `barberia-agenda` cambiando `dia-86` por `dia-82`.

**Escúchalo completo** antes de publicarlo.

## Escenas

| # | Voz | Frase | En pantalla |
|---|-----|-------|-------------|
| 0 | A | Hoy mi hijo cumple seis años… | Cara de Alfonzo iluminada por la vela de un cupcake "6"; "HOY CUMPLE 6 AÑOS". |
| 1 | N | Alfonzo es carpintero… puertas que nunca se abren. | Calle con TALLER, OBRA y MUEBLERÍA, sellos "NO HAY TRABAJO"; "CARPINTERO SIN TRABAJO". |
| 2–3 | P / A | ¡Papi, papi! ¿Hoy sí vamos a tener torta? / Hoy no, campeón… | Pedrito con gorro de fiesta y globos; "bolsillos vacíos". |
| 4–5 | N / A | Esa noche… / Dios mío… Una sola. | Cuarto de noche con luna; Alfonzo llora y reza; "UNA OPORTUNIDAD". |
| 6–7 | N / V | Tomó su celular… / Sumiago, la red social de negocios… | El celular se enciende con el video de Sumiago: Marketplace, Tienda online, Portada de negocios, Cursos, Gana compartiendo y "¡REGÍSTRATE GRATIS!". |
| 8 | A | ¿Gratis? Yo no tengo nada que perder. | Alfonzo sorprendido y luego feliz. |
| 9–10 | N | Se registró sin pagar… / Publicó sus muebles… | Registro gratis, membresías Mensual y Anual, "Empezar con lo GRATIS"; Mis herramientas: mesa de roble, portada y enlace compartido. |
| 11 | A | ¡Me escribieron! ¡Quieren una mesa y cuatro sillas! | Notificación "Quiero una mesa y 4 sillas". |
| 12–13 | N | Membresía mensual… equipo… sueldo / anual… beneficios | Red que crece y gráficas con monedas; beneficios de la anual. |
| 14 | N | Seis meses después… Ropa nueva. Reloj nuevo. Zapatos nuevos. | Calendario "6 MESES"; Alfonzo de traje en el barrio, el vecino asombrado y las etiquetas. |
| 15–19 | A / P | ¿Te acuerdas…? / Sí, papi… / Cierra los ojos / ¿Ya? / ¡Ábrelos! | Sala: Pedrito cierra los ojos, aparece el regalo y se abre. |
| 20 | P | ¡Una consola! ¡Gracias, papi! | Consola, estrellas y confeti. |
| 21 | P | Si quieres escuchar más historias… regístrate en Sumiago. | Pedrito con la consola, logo y "VE A MI PERFIL". |

Si cambias el guion, conserva las 22 líneas en el mismo orden y revisa `eventos.py`.
