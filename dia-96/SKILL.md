---
name: dia-96
description: Crea el video del Día 96 de Tareas Diarias de Sumiago, "¿Así te pagan?" (de estudiar y buscar empleo a que te paguen con un trofeo y más tareas por el mismo sueldo, y cómo Sumiago te hace dueño de tu tiempo), estilo dibujo a mano con cabezas blancas grandes, una voz de Fish Audio por personaje, 1:03, en móvil 9:16 y PC 16:9 con miniaturas. Úsala cuando pidan hacer, rehacer o adaptar el video del Día 96.
---

# Día 96 — "¿Así te pagan?"

Video de 1:03 con estilo de dibujo a mano:

- Personajes grandes con cabeza blanca y contorno negro.
- Oficina beige con el jefe arriba en su montaña de monedas y el empleado grande abajo, entre torres de papeles.
- Una sala de casa y una calle con puertas.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Voces (Fish Audio, una por personaje)

En `guion_voces.txt` cada línea es `PERSONAJE|texto`.

| Personaje | Voz (`reference_id`) |
|---|---|
| NARRADOR (tú) | mascota Sumiago `bd35c17b29c54d3e9d2663863a28d212`, 1,5 semitonos más aguda |
| MAMA | Voz Femenina Español `bfed5c0810a347dbb62e8ccce7f59c48` |
| PAPA | Presentador `6d13d023d0f44401a6070bdfde9ef620` |
| JEFE | Esqueleto `a335d470fff248e8890dce6550a2874b` |
| SENOR ("No.") | Lee know `95f7b8fe6a264953bad59931c6f8c571` |
| SENORA ("No hay vacantes") | Voz Femenina, más aguda |

## Escenas y gancho

| # | Quién | En pantalla |
|---|---|---|
| 0 | Narrador: "¿Así te pagan a ti también?" | **Gancho:** la oficina del video de referencia, el trofeo que brilla, papeles que crecen y "¿ASÍ TE PAGAN?" |
| 1 | Mamá | La sala; el hijo se gradúa con birrete y diploma; "ESTUDIA" y "PERSONA DE BIEN" |
| 2 | Papá | Señala la puerta y dice "¡A BUSCAR EMPLEO!" |
| 3 | Narrador | La impresora saca hojas de vida una tras otra; la plata vuela y el contador de gasto baja |
| 4 | Señor | Puerta; el señor dice "No" y aparece un sello rojo "NO" |
| 5 | Señora | Cartel "NO HAY VACANTES" |
| 6 | Narrador | Tres puertas se cierran en cadena con "¡PUM!"; el protagonista llora |
| 7 | Jefe | Sello "¡CONTRATADO!" y confeti; el protagonista con ojos de estrella |
| 8 | Narrador | Banda transportadora; "NO ESTUDIÉ ESTO", "NI ME GUSTA"; perrito "NECESIDAD" que ladra; sello "SÍ O SÍ" |
| 9 | Narrador | Redoble y la cámara se acerca: "Y TE PAGAN ASÍ…" |
| 10 | Jefe | "¡WOW!", trofeo que brilla, placa "NUEVO CARGO" y "+ TAREAS" |
| 11 | Narrador | Torres de papeles gigantes; sello "MISMO SUELDO" con trombón triste |
| 12 | Narrador | Los papeles salen volando, el fondo se vuelve rojo Sumiago y aparecen "DUEÑO DE MI TIEMPO", el reloj y el logo |
| 13 | Narrador | Comentario "¡Me identifico!", botón "SUSCRIBIRME" que cambia a "✓ SUSCRITO", like, "ENLACE EN MI PERFIL" y lista de tareas diarias |

El video dura 1:03 porque `pausas.py` agrega pausas dramáticas al final de algunas líneas (lista `EXTRA`). Las animaciones siguen la duración real de cada frase hablada (`spoken.json`).

## Qué necesitas

- Python 3.10+, FFmpeg y Playwright:
  - `pip install playwright numpy pillow`
  - luego `playwright install chromium`, o usa tu Chrome con `CHROME=ruta`.
- Fuente **Poppins** (Bold).
- Tu clave de Fish Audio en `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.**

## Pasos

```
mkdir trabajo && cp guion.txt guion_voces.txt assets/* scripts/* trabajo/ && cd trabajo
export FISH_API_KEY=tu_clave        (Windows: set FISH_API_KEY=tu_clave)
python voz.py          # una voz por personaje, con reintentos si Fish responde 503
python pausas.py       # pausas dramáticas; el video queda de 1:03
python export.py && python mix.py && python page.py
python rend.py 0 31.5 m1.mp4
python rend.py 31.5 62.979 m2.mp4
PAGE=video_pc.html python rend.py 0 31.5 p1.mp4
PAGE=video_pc.html python rend.py 31.5 62.979 p2.mp4
```

Une las partes:

```
(echo file 'm1.mp4'; echo file 'm2.mp4') > lm.txt && ffmpeg -f concat -i lm.txt -c copy mudo_m.mp4
ffmpeg -i mudo_m.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart dia-96.mp4
```

Haz lo mismo con `p1` y `p2` para la versión de PC.

Para las miniaturas, corre `python thumbshot.py`.

Para Tareas Diarias también se suben:

- `dia-96.lite.mp4`: 540x960 en móvil y 960x540 en PC.
- `dia-96.jpg`: la miniatura reducida.

**Escúchalo completo** antes de publicarlo.

## Archivos

- `guion.txt`: lo que dicen los subtítulos.
- `guion_voces.txt`: el mismo texto con el personaje de cada línea.
- `scripts/escenas.js`: el estilo de dibujo, con estas funciones:
  - `pj()`: personaje con caras `cry`, `stars`, `cool`, `angry`, `shock`, `happy` y `sad`, y peinados `corto`, `mama`, `papa` y `senora`;
  - `oficinaCompleta()`;
  - objetos: puertas, trofeo, perrito, hojas de vida y sellos.
- `scripts/scene.js`: utilidades y la función `chip()`.
- `scripts/page.py`: subtítulos con las palabras clave en rojo y un destello blanco en cada cambio de escena.
- `scripts/mix.py`: música bajita y efectos de sonido: impresora, monedas, portazos, fanfarria, ladrido, redoble, trombón triste y dings.
