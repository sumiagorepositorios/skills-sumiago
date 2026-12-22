---
name: arte-en-piedra-historia
description: Crea el comercial de socio "Arte en Piedra: ¿qué le faltaba a esta casa?" (60 s, 9:16 y 16:9, caricatura 3D mezclada con videos reales, voz de Fish Audio, final que empalma con el inicio y cierre de Sumiago). Úsala para hacer, rehacer o adaptar este video, o un comercial con historia para otro negocio de construcción o remodelación.
---

# Comercial "Arte en Piedra: ¿qué le faltaba a esta casa?"

Comercial de 60 s (30 fps) en 1080x1920 y 1920x1080. Cuenta la historia de una casa sin carácter que se transforma con piedra, sin hablar de precios. Mezcla caricatura 3D (three.js) con tomas reales del negocio, subtítulos palabra por palabra, música y efectos propios. El último cuadro y la música empalman con el inicio para que se repita como si fuera continuo.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Linux, macOS o WSL con Python 3.10+, Node 18+, FFmpeg y Google Chrome (si está en otra ruta, ponla en la variable `CHROME`).
- `pip install numpy scipy pillow opencv-python-headless`
- Solo si cambias el guion: tu clave de Fish Audio en `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.**

## Pasos

1. Copia la carpeta `proyecto/` a tu carpeta de trabajo y entra en la copia.
2. Ejecuta `bash armar.sh`. Usa la voz ya grabada (`voice.flac`), tarda unos 15 a 30 minutos y deja los dos videos y las dos miniaturas en `out/`.
3. Para probar cuadros sin hacer todo el video (con `seg/` ya creado): `python3 comp.py v 15.5 48.9` los guarda en `chk/`.

## Archivos de `proyecto/`

- `voz.py`: guion, voz `3f45a7fd7a614655a61eb7027b955783`, recorte de silencios y tiempos de cada palabra (`words.json`).
- `js/scene.js`: escenas 3D y el empalme final con el inicio.
- `comp.py`: tomas reales, logo del cliente, transiciones y subtítulos.
- `inp.py`: extrae las tomas y borra las palabras quemadas en los videos originales.
- `audio.py`: música y efectos. `mini.py`: miniaturas.
- `s2.mp4` a `s5.mp4`: videos reales del negocio.

## Para otro negocio

1. Cambia los videos `s2` a `s5` y sus tamaños en `SZ` de `inp.py`.
2. Cambia el guion en `voz.py` y ejecútalo. **Los tiempos cambian:** ajusta las escenas en `scene.js`, `comp.py` (`V`, `HS`, `SEG`, `CUTS`), `audio.py` y `armar.sh` según lo que imprime `voz.py`.
3. El logo del cliente se recorta de `s5.mp4` en `mklogo()` de `comp.py`, y su eslogan está ahí mismo.
4. Mantén el total en 60 s: el empalme usa los últimos 0,7 s.
5. Usa solo historias y datos que el negocio confirme.
