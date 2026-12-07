---
name: dia-92
description: Crea el video del Día 92 de Tareas Diarias de Sumiago, "El tercer video" (historia de Andrés y Carlos, de un video de Sumiago al Marketplace con dropshipping, 40 carros y +10 llamadas al día; cierre "Comenta SUMIAGO"), con muñecos 2D estilo Día 91 y fondos de colores por escena, en móvil 9:16 y PC 16:9 con miniaturas. Úsala cuando pidan hacer, rehacer o adaptar el video del Día 92.
---

# Día 92 — "El tercer video"

Historia narrada de unos 81 s, con el estilo de muñecos del Día 91 (`westcol-lamborghini`):

- Muñecos 2D dibujados en SVG.
- **Fondos de colores que expresan cada escena** (función `BG(i,t)` en `scenes3.js`):
  - casa al atardecer (sueldo que no alcanza);
  - noche en la ciudad (el tercer video);
  - morado de decisión (se registra);
  - sol naranja (se gana por todos lados);
  - mañana con nubes (tareas diarias);
  - calle de día (estado de WhatsApp);
  - verde de chat;
  - lila de comunidad;
  - venta de carros con banderines;
  - rosa de compartir;
  - amarillo de celebración (llamadas y ventas);
  - atardecer (todo empezó con un video);
  - turquesa (tu turno);
  - rojo Sumiago en el cierre.
- Subtítulos arriba en caja oscura, con la palabra clave en un recuadro rojo.
- Transición con un círculo rojo en cada cambio de escena.

Personajes:

- **Andrés:** camiseta azul.
- **Carlos:** camiseta verde, gorra y bigote.
- **La comunidad:** muñecos de varios colores.

Vende sin decir "regístrate": la membresía anual aparece como un paso de la historia de Carlos, y al final se pregunta "¿Lo vas a ignorar… o vas a ser el próximo Andrés?".

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Técnicas que aplica

- **Texto revelado desde una máscara:** las etiquetas `chip()` se destapan de izquierda a derecha.
- **Movimientos encadenados:**
  - La barra del sueldo se vacía y las monedas vuelan al arriendo.
  - Los videos 1.º y 2.º se tachan y el 3.º brilla.
  - Las tareas se marcan una tras otra.
  - Los dropshipperos se conectan uno a uno.
  - Los sellos "VENDIDO" caen en cadena.
- **Cámara que sigue algo importante:** sigue el video de Andrés hasta su "ESTADO" y de ahí al teléfono de Carlos.
- **Objetos que se transforman:**
  - La pantalla del teléfono se vuelve la escena de Sumiago.
  - La tarjeta del carro se vuelve la vitrina de 40 carros.
  - Un carro se vuelve el teléfono que suena.
  - Todo regresa a un solo video, la "Tarea del día".
- **Sincronización con la voz:** todo entra con `at('palabra')`. El contador llega a 40 en "cuarenta" y a 10 llamadas en "diez".
- **Música bajita** con efectos de sonido: whoosh, pops, monedas, clic, timbre, sellos y dings.

## Qué necesitas

- Python 3.10+, FFmpeg y Playwright:
  - `pip install playwright numpy pillow`
  - `playwright install chromium`, o usa tu Chrome con `CHROME=ruta/a/chrome`.
- Fuente **Poppins** (Bold) instalada.
- Tu clave de Fish Audio en `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.**

## Archivos

- `guion.txt`: las 14 frases, una por línea. Cada línea es una escena.
- `scripts/voz.py`: voz de la mascota en Fish Audio (`bd35c17b29c54d3e9d2663863a28d212`).
  - Usa el modelo `s2.1-pro-free`. Con `FISH_MODEL=s1` usa el modelo normal.
  - Quita los silencios, va un poco más rápida y crea `voice.wav` y `durs.json`.
- `scripts/timing.py`: tiempos de cada palabra, alineados a las pausas reales, y momentos de los efectos de sonido.
- `scripts/export.py`: crea `timing.json` y `words.json` para la página.
- `scripts/scene.js`: el motor del Día 91: fondos `bgDark`, `bgLight` y `rays`, el muñeco `person()`, y las etiquetas `chip()`.
  - El muñeco tiene estas opciones nuevas: `shirt`, `skin`, `hair`, `cap`, `mus` (bigote), `mood` (`sad` o `happy`) y `talk`.
- `scripts/scenes3.js`: las 14 escenas.
- `scripts/page.py`: arma `video.html` (9:16) y `video_pc.html` (16:9: escena a la izquierda, subtítulos grandes a la derecha y fondo desenfocado).
- `scripts/rend.py`: filma un tramo de la página a MP4.
- `scripts/mix.py`: voz, música bajita y efectos sincronizados. Crea `mix.wav`.
- `scripts/thumb_movil.html`, `scripts/thumb_pc.html` y `scripts/thumbshot.py`: miniaturas "IGNORÓ 2 VIDEOS… EL 3.º LE CAMBIÓ TODO".
- `assets/logo-sumiago-light.png`.

## Pasos

Trabaja en una carpeta nueva con todo junto:

```
cp guion.txt assets/logo-sumiago-light.png scripts/* trabajo/ && cd trabajo
export FISH_API_KEY=tu_clave        (Windows: set FISH_API_KEY=tu_clave)
python voz.py && python export.py && python mix.py && python page.py
```

`export.py` muestra el `total`, que con la voz original es 81.381 s. Filma en dos partes y une:

```
python rend.py 0 40.7 m1.mp4
python rend.py 40.7 81.381 m2.mp4
PAGE=video_pc.html python rend.py 0 40.7 p1.mp4
PAGE=video_pc.html python rend.py 40.7 81.381 p2.mp4
(echo file 'm1.mp4'; echo file 'm2.mp4') > lm.txt && ffmpeg -f concat -i lm.txt -c copy mudo_m.mp4
ffmpeg -i mudo_m.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart dia-92.mp4
```

Haz lo mismo con `p1` y `p2` para la versión de PC.

Para las miniaturas, corre `python thumbshot.py`, que crea `thumb_movil.jpg` y `thumb_pc.jpg`.

Para Tareas Diarias también se suben:

- `dia-92.lite.mp4`: 540x960 en móvil y 960x540 en PC.
- `dia-92.jpg`: la miniatura reducida.

**Escúchalo completo** antes de publicarlo.

## Escenas

| # | Frase | En pantalla |
|---|-------|-------------|
| 0 | El sueldo no le alcanzaba… | Andrés triste; la barra del sueldo se vacía en el arriendo; calendario casi sin usar. |
| 1 | Una noche… el tercero… | Luna; feed que se desplaza hasta el video de Sumiago; 1.º y 2.º tachados, 3.º brillando. |
| 2 | "Mira de qué se trata"… se registró. | Botón REGISTRARME, confeti; la pantalla se abre en rojo. |
| 3 | Adentro entendió… | Rayos rojos, logo, muro de videos de Sumiago de muchas personas y monedas desde las esquinas. |
| 4 | Abrió cuentas… tareas diarias… | Fondo claro: 4 cuentas nuevas, lista de tareas con check y "MODO SEMIAUTOMÁTICO" activado. |
| 5 | Carlos vio su estado… carros usados… | La cámara sigue el video hasta Carlos; carros "SE VENDE" y sello "0 VENTAS". |
| 6 | Marketplace… "Parcero, ¿eso qué es?" | Chat con el estado del Marketplace; Carlos escribe y habla. |
| 7 | Dropshipping… comisión que tú eliges. | Fondo claro: el carro en el centro, la comunidad conectada con monedas y el deslizador de comisión. |
| 8 | Se registró, membresía anual, cuarenta carros. | La tarjeta se vuelve vitrina; el contador llega a 40; etiquetas REGISTRADO y MEMBRESÍA ANUAL. |
| 9 | La comunidad los comparte… | Los 40 carros vuelan hacia los dropshipperos y aparecen iconos de redes. |
| 10 | +10 llamadas… 3 a 5 ventas. | Rayos rojos: un carro se vuelve el teléfono que suena; +10 LLAMADAS AL DÍA; sellos VENDIDO; Carlos celebra. |
| 11 | Todo empezó con un video… | Todo regresa al video en el teléfono; "Tarea del día" ✓. |
| 12 | Ahora mismo tú… ¿el próximo Andrés? | "ESTE VIDEO"; botones IGNORAR y SER EL PRÓXIMO ANDRÉS; el cursor va al rojo. |
| 13 | Comenta SUMIAGO… enlace. | Logo, "Comenta SUMIAGO", "Enlace en mi perfil" y sumiago.com. |

Si cambias el guion, conserva las 14 líneas en el mismo orden y las palabras que usan `at('...')` en `scenes3.js` y `EV` en `timing.py`.
