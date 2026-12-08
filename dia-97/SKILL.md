---
name: dia-97
description: Crea el video del Día 97 de Tareas Diarias de Sumiago, el VSL de la página principal "Si estás aquí es porque algo en tu negocio no está funcionando" (unos 90 s, dolores, ganchos y cierres, "somos una red social de negocios internacional", CREAR CUENTA GRATIS), en móvil 9:16 y PC 16:9. Úsala cuando pidan hacer, rehacer o adaptar este video o un VSL cerrador parecido.
---

# Día 97 — VSL de la página principal de Sumiago

Video de ventas que vende sin parecer venta. Dura unos 90 s y se usa arriba del título en sumiago.com y en el Día 97 de Tareas Diarias. Va en móvil (1080x1920) y en PC (1920x1080: escena a la izquierda y subtítulos grandes a la derecha sobre el mismo fondo desenfocado).

Estructura del guion (14 líneas en `guion.txt`):

1. **Dolor:** negocio físico o virtual que no cierra ventas, o alguien que busca ganar algo extra.
2. **Dolor:** publica y nadie escribe, solo preguntan "¿precio?"; anuncios que queman plata; fin de mes en rojo.
3. **Dolor:** solo, gritando con un megáfono entre la multitud.
4. **Gancho 1:** de 1 a 100 vendedores.
5. **Solución:** Sumiago, "somos una red social de negocios internacional", con Marketplace, dropshipping, comunidad y clientes por WhatsApp.
6. **Cierre 1:** "CREAR CUENTA GRATIS" y "1.er artículo GRATIS".
7. **Gancho 2:** ganar "SIN TENER NEGOCIO": tareas diarias y comisiones directas.
8. **Cierre 2:** 3 pasos: regístrate, mira y activa la membresía. "Desbloqueas todo."
9. **Dolor final:** calendario de ENE a DIC en gris, "MISMO LUGAR".
10. **Cierre total:** rayos rojos con el logo, "TÚ DECIDES" y el botón "CREAR CUENTA GRATIS" con flechas hacia abajo.

Reglas de texto: no menciona "BinanTrader" ni "donaciones", solo dice "comisiones directas" (sin niveles) y no dice el precio de la membresía.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+, FFmpeg y Playwright:
  - `pip install playwright numpy pillow`
  - luego `playwright install chromium`, o usa tu Chrome con `CHROME=ruta`.
- Fuente **Poppins** (Bold) instalada.
- Tu clave de Fish Audio en `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.**

## Archivos

- `guion.txt`: las 14 líneas (subtítulos y voz).
- `scripts/voz.py`: voz de la mascota Sumiago en Fish Audio (`bd35c17b29c54d3e9d2663863a28d212`, modelo `s2.1-pro-free`). Reintenta si el servidor falla. Crea `voice.wav` y `durs.json`.
- `scripts/timing.py`: tiempos de cada palabra, alineados a las pausas de la voz, y momentos de los efectos (`EV`).
- `scripts/export.py`: crea `timing.json` y `words.json`.
- `scripts/scene.js` y `scripts/helpers.js`: motor de muñecos, etiquetas, billetes, rayos, escritorio, laptop y botones.
- `scripts/vsl.js`: las 14 escenas, cada una con su fondo de color.
- `scripts/page.py`: arma `video.html` (9:16) y `video_pc.html` (16:9).
- `scripts/shot.py`: prueba de cuadros (`python shot.py 8 40 85` crea `test_*.jpg`).
- `scripts/rend.py`: filma un tramo a MP4.
- `scripts/mix.py`: voz, música bajita y efectos sincronizados. Crea `mix.wav`.
- `assets/logo-sumiago-light.png` y `assets/mascota.png`.

## Pasos

```
mkdir trabajo && cp guion.txt assets/* scripts/* trabajo/ && cd trabajo
export FISH_API_KEY=tu_clave        (Windows: set FISH_API_KEY=tu_clave)
python voz.py && python export.py && python mix.py && python page.py
python rend.py 0 45 m1.mp4
python rend.py 45 89.605 m2.mp4
PAGE=video_pc.html python rend.py 0 45 p1.mp4
PAGE=video_pc.html python rend.py 45 89.605 p2.mp4
```

`export.py` muestra el `total`; con la voz original es 89.605 s. Usa ese número como final del segundo tramo.

Une las partes:

```
(echo file 'm1.mp4'; echo file 'm2.mp4') > lm.txt && ffmpeg -f concat -i lm.txt -c copy mudo_m.mp4
ffmpeg -i mudo_m.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart dia-97.mp4
```

Haz lo mismo con `p1` y `p2` para la versión de PC.

Para Tareas Diarias también se suben:

- `dia-97.lite.mp4`: 540x960 en móvil y 960x540 en PC (crf 30, audio aac de 96k).
- `dia-97.jpg`: un cuadro del segundo 7,6.

Para la página principal se usa la versión de 720p (`vsl-inicio-movil.mp4` y `vsl-inicio-pc.mp4`).

**Escúchalo completo** antes de publicarlo.

Si cambias una frase, revisa que la palabra de cada evento siga en `EV` de `timing.py`.
