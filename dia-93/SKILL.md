---
name: dia-93
description: Crea el video del Día 93 de Tareas Diarias de Sumiago, "Las 10 carreras que pagan en dólares" (del 10 al 2 con su sueldo mensual, y el número 1 es Agente Independiente SUMIAGO con sus herramientas; cierre "link en mi perfil"), con laptop en un escritorio y fondos de colores que cambian según la profesión, en móvil 9:16 y PC 16:9 con miniaturas. Úsala cuando pidan hacer, rehacer o adaptar el video del Día 93.
---

# Día 93 — "Las 10 carreras que pagan en dólares… y la número 1 es Sumiago"

Video de unos 127 s, con un ranking del 10 al 1. Siempre hay una laptop sobre un escritorio, y su pantalla cambia según la profesión. El fondo de color cambia con lo que se dice en cada escena.

Los sueldos son mensuales: el sueldo anual de EE. UU. − 70 % ÷ 12.

| Puesto | Profesión | Sueldo mensual | Pantalla | Fondo |
|---|---|---|---|---|
| 10 | Diseñador web y apps | $2.450 | página que se arma y cursor en EMPEZAR | rosa y lila con figuras |
| 9 | Programador | $2.475 | código que se escribe y "✓ funciona" | turquesa con `</>` |
| 8 | Probador de software | $2.550 | lista con bichos que se vuelven ✓ | amarillo con bichos |
| 7 | Analista de sistemas | $2.600 | diagrama EMPRESA → NECESITA → PEDIDOS → SISTEMA | celeste con flechas |
| 6 | Científico de datos | $2.800 | millones de puntos y línea de tendencia | violeta con puntos |
| 5 | Ciberseguridad | $3.125 | escudo y "ACCESO DENEGADO" al hacker | naranja con candados |
| 4 | Arquitecto de redes | $3.250 | red de nodos que se conecta | cian con redes |
| 3 | Desarrollador de software | $3.325 | app que se arma con íconos | verde lima con apps |
| 2 | Arquitecto de bases de datos | $3.400 | cilindros que caen y candado | índigo con bases de datos |
| 1 | **Agente Independiente SUMIAGO** | supera a todos | la pantalla se vuelve roja con el logo; aparecen las herramientas | rayos rojos y naranjas, con la mascota |

Las otras escenas:

- **Inicio:** la cámara sigue un billete desde el cielo hasta la laptop ("dolares.app"). Fondo verde dinero.
- **Hoja "mejor-pagadas.xls":** las barras del 10 al 2 se llenan; el puesto 1 queda en "?"; al decir "programar" aparece una X sobre `</>`. Fondo azul.
- **Ojo:** gráfica de barras: EE. UU. contra SUMIAGO, la de Sumiago más alta, con la frase "Desde cualquier país". Fondo amarillo de advertencia.
- **La habilidad:** un puente se arma tabla por tabla entre "OPORTUNIDAD" y "QUIEN LA BUSCA", y la mascota llega al centro: tú eres el puente. Fondo menta.
- **Cierre:** "Envíaselo a ese amigo" con un avión de papel, lluvia de billetes, logo y botón "Link en mi perfil". Fondo rojo Sumiago.

En la escena del número 1 aparece el aviso "Resultados según tu constancia y disciplina."

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Técnicas que aplica

- **Texto revelado desde una máscara:** las etiquetas `chip()` con el nombre de cada profesión.
- **Movimientos encadenados:**
  - Las barras de la hoja se llenan una tras otra.
  - Las tarjetas de la página aparecen en orden.
  - Los ✓ se marcan uno a uno.
  - Los nodos se conectan en cadena.
  - Los cilindros caen uno tras otro.
  - Las herramientas salen una por una.
  - Las tablas del puente se ponen en orden.
- **Cámara que sigue algo importante:** sigue el billete del inicio hasta la laptop.
- **Objetos que se transforman:**
  - La pantalla de la laptop cambia de una profesión a otra con un barrido.
  - El número de puesto cambia.
  - En el número 1, el "?" se vuelve la pantalla roja de Sumiago.
- **Sincronización con la voz:** el sueldo y la lluvia de billetes salen justo cuando la voz dice el monto. Cada herramienta aparece cuando se nombra (`at('palabra')`).
- **Música bajita** y efectos de sonido: whoosh, golpes, pops, dings, monedas y clics.

## Qué necesitas

- Python 3.10+, FFmpeg y Playwright:
  - `pip install playwright numpy pillow`
  - luego `playwright install chromium`, o usa tu Chrome con `CHROME=ruta`.
- Fuente **Poppins** (Bold) instalada.
- Tu clave de Fish Audio en `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.**

## Archivos

- `guion.txt`: las 16 líneas como se ven en los subtítulos, con los montos en cifras.
- `guion_tts.txt`: el mismo texto con los números en letras, para la voz ("dos mil cuatrocientos cincuenta").
- `scripts/voz.py`: voz de la mascota en Fish Audio (`bd35c17b29c54d3e9d2663863a28d212`, modelo `s2.1-pro-free`). Lee `guion_tts.txt` y crea `voice.wav` y `durs.json`.
- `scripts/timing.py`: tiempos de cada palabra.
  - Los montos pesan según cómo se pronuncian (`SPOKEN`).
  - También están los momentos de los efectos (`EV`).
- `scripts/export.py`: crea `timing.json` y `words.json` para la página.
- `scripts/scene.js`: el motor: muñecos, `chip()`, `pop()` y fondos.
- `scripts/scenes93.js`: las escenas, la laptop, el escritorio, las pantallas `SCR` y los fondos por profesión (`PROF`).
- `scripts/page.py`: arma `video.html` (9:16) y `video_pc.html` (16:9). Incluye los subtítulos con las palabras clave en rojo.
- `scripts/rend.py`: filma un tramo a MP4.
- `scripts/mix.py`: voz, música bajita y efectos. Crea `mix.wav`.
- `scripts/thumb_movil.html`, `scripts/thumb_pc.html` y `scripts/thumbshot.py`: miniaturas "10 CARRERAS QUE PAGAN EN DÓLARES".
- `assets/logo-sumiago-light.png` y `assets/mascota.png`.

## Pasos

```
mkdir trabajo && cp guion.txt guion_tts.txt assets/* scripts/* trabajo/ && cd trabajo
export FISH_API_KEY=tu_clave        (Windows: set FISH_API_KEY=tu_clave)
python voz.py && python export.py && python mix.py && python page.py
python rend.py 0 63.5 m1.mp4
python rend.py 63.5 127.073 m2.mp4
PAGE=video_pc.html python rend.py 0 63.5 p1.mp4
PAGE=video_pc.html python rend.py 63.5 127.073 p2.mp4
```

`export.py` muestra el `total`; con la voz original es 127.073 s.

Une las partes:

```
(echo file 'm1.mp4'; echo file 'm2.mp4') > lm.txt && ffmpeg -f concat -i lm.txt -c copy mudo_m.mp4
ffmpeg -i mudo_m.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart dia-93.mp4
```

Haz lo mismo con `p1` y `p2` para la versión de PC.

Para las miniaturas, corre `python thumbshot.py`.

Para Tareas Diarias también se suben:

- `dia-93.lite.mp4`: 540x960 en móvil y 960x540 en PC.
- `dia-93.jpg`: la miniatura reducida.

**Escúchalo completo** antes de publicarlo.

Si cambias un monto, cámbialo en `guion.txt`, en `guion_tts.txt`, en `SPOKEN` de `timing.py` y en `PROF`/`AMT` de `scenes93.js`.
