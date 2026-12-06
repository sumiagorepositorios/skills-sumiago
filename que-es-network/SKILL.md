---
name: que-es-network
description: Crea el video "¿Qué es el network marketing?" (Día 89 de Tareas Diarias de Sumiago): el ejemplo del supermercado y la tarjeta de cliente preferente, qué es y qué no es el network marketing, y cierre con las herramientas de Sumiago y "comenta SUMIAGO", en móvil 9:16 y PC 16:9. Úsala cuando pidan hacer, rehacer o adaptar el video del Día 89.
---

# Día 89 — "¿Qué es el network marketing?"

Reel vertical 1080x1920 a 30 fps, de unos 77 s según la voz. Copia los escenarios del video de referencia que mandó el usuario (animación plana: supermercado, caja con cajera, TV de ofertas, tarjeta de cliente preferente, descuento gigante, salida con clientes, sala con sofá, empresa y valla de publicidad, red de personas que crece, puerta con X roja, puerta "dinero fácil" con cinta, escalera hacia "Tu negocio") pero con los colores de Sumiago: rojo, negro, blanco y gris. Subtítulos arriba, palabra por palabra: las dichas en gris, la actual en blanco y la palabra clave dentro de un recuadro rojo con puntos en las esquinas. Todo se dibuja con código (cairo).

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+ y FFmpeg en el PATH.
- Paquetes: `pip install pycairo numpy pillow`
- Fuente **Inter** (Regular, Bold y Black) instalada.
- `assets/logo-color.png` (ya viene).
- Tu clave de Fish Audio en `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.**

## Archivos

- `guion.txt`: 14 líneas, una por escena (el guion aprobado por el usuario).
- `scripts/voz.py`: voz "narrador educativo sumiago" de Fish Audio (`bd35c17b29c54d3e9d2663863a28d212`, modelo `s2.1-pro-free`; con saldo puedes usar `FISH_MODEL=s1`). Crea `voice.wav` y `durs.json`.
- `scripts/timing.py`, `scripts/eventos.py`, `scripts/motor.py`: tiempos, la palabra de cada animación y el motor común. **Sin voz** marca el video como "BORRADOR SIN VOZ".
- `scripts/render.py`: fondos (supermercado prerenderizado, sala, noche), personajes de cuerpo entero (`muneco`), piezas (TV, caja registradora, tarjeta, carrito, edificio, valla, billetes, monedas, X, puertas, globo terráqueo, engranes, chips de herramientas) y las 14 escenas.
- `scripts/sonido.py` + `scripts/audio.py`: música hecha por código que baja cuando habla la voz, y efectos. Crean `mix.wav`.
- `scripts/portada_redes.py`: miniatura para redes.

## Pasos

En una carpeta vacía:

```
set FISH_API_KEY=tu_clave            (Linux/Mac: export FISH_API_KEY=tu_clave)
python ruta/que-es-network/scripts/voz.py
python ruta/que-es-network/scripts/audio.py
python ruta/que-es-network/scripts/render.py test 1 4 10 12.3 17 24 29 33 38 42 49 53 57 66 75
python ruta/que-es-network/scripts/render.py total
```

`total` da el número de cuadros `N`. Saca el video en partes (en varias ventanas va más rápido) y únelas con el sonido:

```
python ruta/que-es-network/scripts/render.py seg 0 MITAD a.mp4
python ruta/que-es-network/scripts/render.py seg MITAD N b.mp4
(echo file 'a.mp4' & echo file 'b.mp4') > cc.txt
ffmpeg -y -f concat -i cc.txt -c copy v.mp4
ffmpeg -y -i v.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart dia-89.mp4
```

PC 16:9 (fondo difuminado), versiones livianas y miniaturas:

```
ffmpeg -y -i dia-89.mp4 -filter_complex "[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=30:5,eq=brightness=-0.05[bg];[0:v]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0" -c:v libx264 -preset veryfast -crf 22 -pix_fmt yuv420p -c:a copy -movflags +faststart dia-89-pc.mp4
ffmpeg -y -i dia-89.mp4 -vf scale=540:960 -c:v libx264 -preset veryfast -crf 28 -c:a aac -b:a 96k -movflags +faststart dia-89.lite.mp4
ffmpeg -y -i dia-89-pc.mp4 -vf scale=960:540 -c:v libx264 -preset veryfast -crf 28 -c:a aac -b:a 96k -movflags +faststart dia-89-pc.lite.mp4
ffmpeg -y -ss 12.2 -i dia-89.mp4 -frames:v 1 -vf scale=540:960 dia-89.jpg
ffmpeg -y -ss 12.2 -i dia-89-pc.mp4 -frames:v 1 -vf scale=960:540 dia-89-pc.jpg
python ruta/que-es-network/scripts/portada_redes.py
```

**Escúchalo completo** antes de publicarlo (sobre todo "CRM", "VSL" y "100%").

## Escenas

| # | Frase | En pantalla |
|---|-------|-------------|
| 0 | ¿Qué es el network marketing? | Supermercado con la franja "OFERTA · SÚPER" y el cartel rojo "¿QUÉ ES EL NETWORK MARKETING?". |
| 1 | Imagina esto. Pagas tus compras… la cajera te dice: | Cliente de camisa roja en la caja, cajera con gorra roja, banda que se mueve, TV "¡OFERTA! ¡SOLO HOY!"; el cliente paga con un billete y la cajera escribe "…". |
| 2 | «Dejamos la publicidad en televisión… más del 100% de descuento…» | La cámara se acerca a la TV, que se apaga en "televisión"; se oscurece la escena y entra la tarjeta CLIENTE PREFERENTE, la etiqueta "menos de $21" y un "-100%" gigante; etiquetas "-100%" abajo. |
| 3 | Y piensas: si igual compro aquí, me conviene. | Cliente con el carrito lleno de etiquetas y globo de pensamiento "…" → "¡Me conviene!". |
| 4 | Y agrega: «Si recomiendas a otros… ganas un porcentaje…» | Puerta de SALIDA; llegan tres amigos, reciben su tarjeta y su "-100%"; monedas "%" vuelan al cliente, que brilla con los brazos arriba; cartel "+ %". |
| 5 | Si ya recomiendas gratis tus series favoritas… ¿por qué no esto? | Sala con sofá, lámpara, cuadro y café humeante; celular con "SERIES", "$0", corazones y, al final, la tarjeta en el celular y "¿Y por qué no?". |
| 6 | Eso es el network marketing: la empresa te paga a ti… publicidad. | Noche: edificio EMPRESA enviando billetes a la valla PUBLICIDAD; en "paga" la valla se apaga y los billetes van a la persona, que brilla; "antes" tachado. |
| 7 | Y si enseñas a otros… un porcentaje de tu equipo. | Red de personas en dos niveles con líneas doradas, monedas "%" hacia el centro y el cartel "TU EQUIPO". |
| 8 | Lo que no es: ganar solo por registrar personas… servicio. | Puerta "SOLO REGISTROS" con una X roja gigante; luego tarjetas "Producto físico", "Producto virtual" y "Servicio". |
| 9 | Y no es dinero fácil: la mayoría gana poco. | Puerta "DINERO FÁCIL" con cinta de precaución y una multitud con monedas diminutas. |
| 10 | Los que lo toman en serio construyen algo propio… cualquier país. | El cliente sube la escalera con un libro hasta la puerta "TU NEGOCIO", que se abre con luz; globo terráqueo con pines rojos. |
| 11 | Y crecen porque tienen un sistema semiautomático o automático. | Engranes girando, gráfica que sube y los carteles SEMIAUTOMÁTICO y AUTOMÁTICO. |
| 12 | En Sumiago puedes tener tu sistema… todo con tu propio enlace. | Logo y chips que entran con cada palabra: Sistema automático, Marketplace, Anuncios clasificados, Landing page, CRM, VSL, Cursos, Herramientas; flecha que sube y "sumiago.com/tu-enlace". |
| 13 | Comenta SUMIAGO… ve a mi perfil y le das un clic al enlace. | Barra de comentario que escribe SUMIAGO, tarjeta "Mi perfil" con el botón sumiago.com y el cursor que hace clic. |

Si cambias el guion, conserva las 14 líneas en el mismo orden y revisa `eventos.py`.
