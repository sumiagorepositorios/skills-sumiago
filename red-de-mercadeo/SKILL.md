---
name: red-de-mercadeo
description: Crea el video "¿Por qué tanta gente dice que las redes de mercadeo no funcionan?" (Día 87 de Tareas Diarias de Sumiago): las 3 razones (pensaron que era fácil, sin oportunidad real, entraron solos) y cierre "comenta SUMIAGO", en móvil 9:16 y PC 16:9. Úsala cuando pidan hacer, rehacer o adaptar el video del Día 87.
---

# Día 87 — "¿Por qué las redes de mercadeo no funcionan?"

Reel vertical 1080x1920 a 30 fps, de unos 50 s según la voz. Sigue el estilo del video de referencia que mandó el usuario: fondo casi negro con un foco de luz cálida, peones color crema, maceta, kit rojo, torre de "$$$", bandera y líneas de luz naranja. Los subtítulos van arriba, palabra por palabra: las dichas en gris, la actual en blanco y la palabra clave dentro de un recuadro azul con puntos en las esquinas. Solo se ve el texto, sin minutos ni segundos. Todo se dibuja con código (cairo).

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+ y FFmpeg en el PATH.
- Paquetes: `pip install pycairo numpy pillow`
- Fuente **Inter** (Regular, Bold y Black) instalada.
- `assets/logo-color.png` (ya viene).
- Tu clave de Fish Audio en `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.**

## Archivos

- `guion.txt`: 13 líneas, una por escena (es el guion del usuario, tal cual).
- `scripts/voz.py`: voz oficial de Sumiago en Fish Audio (`bd35c17b29c54d3e9d2663863a28d212`, modelo `s2.1-pro-free`; con saldo puedes usar `FISH_MODEL=s1`). Crea `voice.wav` y `durs.json`.
- `scripts/timing.py`, `scripts/eventos.py`, `scripts/motor.py`: tiempos, la palabra de cada animación y el motor común (igual al de `barberia-agenda`). **Sin voz** marca el video como "BORRADOR SIN VOZ".
- `scripts/render.py`: el fondo con foco, los subtítulos, las piezas (peón, hoja, celular con anuncio, kit, maceta, torre, bandera, líneas de luz) y las 13 escenas.
- `scripts/sonido.py` + `scripts/audio.py`: piano suave sin batería hecho por código, que baja cuando habla la voz, y efectos. Crean `mix.wav`.

## Pasos

En una carpeta vacía:

```
set FISH_API_KEY=tu_clave            (Linux/Mac: export FISH_API_KEY=tu_clave)
python ruta/red-de-mercadeo/scripts/voz.py
python ruta/red-de-mercadeo/scripts/audio.py
python ruta/red-de-mercadeo/scripts/render.py test 2 8 15 22 30 38 45
python ruta/red-de-mercadeo/scripts/render.py total
```

`total` da el número de cuadros `N`. Saca el video en dos partes (en dos ventanas va más rápido) y únelas con el sonido:

```
python ruta/red-de-mercadeo/scripts/render.py seg 0 MITAD a.mp4
python ruta/red-de-mercadeo/scripts/render.py seg MITAD N b.mp4
(echo file 'a.mp4' & echo file 'b.mp4') > cc.txt
ffmpeg -y -f concat -i cc.txt -c copy v.mp4
ffmpeg -y -i v.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart dia-87.mp4
```

Para la versión de PC 16:9, las versiones livianas y las miniaturas, usa los mismos comandos de la skill `barberia-agenda` cambiando `dia-86` por `dia-87`.

Portada para redes (`portada-redes.png` vertical y `portada-redes-16x9.png` horizontal):

```
python ruta/red-de-mercadeo/scripts/portada_redes.py
```

**Escúchalo completo** antes de publicarlo.

## Escenas

| # | Frase | En pantalla |
|---|-------|-------------|
| 0 | ¿Por qué tanta gente dice que las redes de mercadeo no funcionan? | Hoja "MI RED DE MERCADEO" con un organigrama, rodeada de peones con globos ("No funciona", "Yo lo intenté", "Pura pérdida"…) y el sello "NO FUNCIONA". |
| 1 | Casi nunca es por el modelo: es por cómo entraron. | El sello se va, el organigrama se ilumina y aparecen tres peones con "razón 1, 2 y 3". |
| 2 | Primero: pensaron que era fácil. | "razón 1": peón y celular con el anuncio "Gana $5,000 al mes ¡Es fácil!". |
| 3 | Compraron su kit y esperaron que el celular sonara solo. | Cae el KIT; el celular pasa a "21:47 · 0 mensajes" y el contador "esperando día 1 → 30". |
| 4 | Pero esto es un negocio: si no invitas… nada crece. | Hoja "Mi negocio" con Invitar, Seguimiento y Capacitarme en 0, y una gráfica de ingresos plana. |
| 5 | Es como sembrar una semilla y nunca regarla. | Cae la semilla, sale un brote, la tierra se seca y el brote se marchita; "riegos 0". |
| 6 | Segundo: no se unieron a una oportunidad real. | "razón 2": sube una torre de "$$$" y aparece "¿oportunidad real?". |
| 7 | Una empresa sin productos físicos o digitales… se cae tarde o temprano. | La torre se vuelve de vidrio con "?", salen las etiquetas "producto físico" y "producto digital" punteadas, "recompra 0", y la torre se derrumba. |
| 8 | Y tercero: entraron solos, sin un equipo. | "razón 3": un peón solo, una bandera lejos y los lugares vacíos del equipo. |
| 9 | Sin nadie que les enseñe el camino… su primer resultado. | El peón avanza por un camino, se rinde a la mitad y la bandera brilla con "1er resultado". |
| 10 | Así que la red no falló: les faltó el trabajo, las tácticas, estrategias y el equipo correcto. | Sello "NO FALLÓ" y una red de luz que une la maceta con el kit, la torre de productos y el equipo, con las etiquetas trabajo, tácticas, estrategias y equipo. |
| 11 | Si quieres impulsar tu empresa de venta directa… herramientas de posicionamiento, | Logo de Sumiago y sus herramientas (Portada de negocio, Marketplace, Clasificados, Videos virales, Gana con Marketing) con una flecha que sube. |
| 12 | comenta SUMIAGO, o envíaselo a un amigo que esté buscando avanzar con su red. | La red de luz, la tarjeta "Tu comentario: SUMIAGO", una línea que llega a un amigo y el logo. |

Si cambias el guion, conserva las 13 líneas en el mismo orden y revisa `eventos.py`.
