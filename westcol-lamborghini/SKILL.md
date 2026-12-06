---
name: westcol-lamborghini
description: Crea el video "De la plaza de mercado al Lamborghini" (Día 91 de Tareas Diarias de Sumiago): la historia de Westcol contada con un muñeco 2D, subtítulos con la palabra clave en rojo y cierre "Comenta SUMIAGO"; en móvil 9:16 y PC 16:9, con miniaturas. Úsala para hacer, rehacer o adaptar este video o historias parecidas de personajes famosos.
---

# Día 91 — "De la plaza de mercado al Lamborghini"

Historia narrada de unos 70 s, al estilo de los videos virales de "historias de éxito": un muñeco 2D, fondo oscuro con brillo rojo, escenas de color y subtítulos arriba de 2–3 palabras con la palabra clave en un recuadro rojo. Vertical 1080x1920 y horizontal 1920x1080 a 30 fps, dibujados en HTML/SVG y filmados con Playwright. Voz "narrador educativo sumiago" de Fish Audio.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+, FFmpeg y Playwright (`pip install playwright numpy soundfile pillow` y `playwright install chromium`).
- Fuente **Poppins** (Bold) instalada.
- Tu clave de Fish Audio en `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.**

## Archivos

- `guion.txt`: 13 frases, una por línea (guion aprobado).
- `scripts/voz.py`: pide cada frase a Fish (modelo `s2.1-pro-free`, voz `bd35c17b29c54d3e9d2663863a28d212`) y guarda `voz/NN.mp3`.
- `scripts/audio.py`: recorta silencios, acelera un 7 % y une las frases. Crea `voz_full.wav` y `timing.json`.
- `scripts/words.py`: tiempos aproximados de cada palabra (pausas reales entre comas). Crea `words.json`.
- `scripts/scene.js`: fondos, muñeco (`person`: ropa `young`, `work` o `famous`; poses `idle`, `wave`, `phone`, `up`, `carry`, `cross`), siluetas, etiquetas con máscara y tarjetas.
- `scripts/scenes2.js`: las 15 escenas: Lamborghini, nombre real, streamer, plaza de mercado, familia, Minecraft, pandemia, bombillo, streaming con meta de 90 días, 4.000.000, zoom a la cara, negocios, buscador, producto/servicio/a quién, cierre Sumiago.
- `scripts/page.py`: arma `video.html` (9:16) y `video_pc.html` (16:9: escena a la izquierda, subtítulos grandes a la derecha, fondo desenfocado).
- `scripts/rend.py`: filma un tramo de la página a MP4.
- `scripts/mix.py`: música bajita, efectos (whoosh, pop, campana) y voz. Crea `mix.wav`.
- `scripts/thumb.py`: miniaturas "DE LA PLAZA DE MERCADO AL LAMBORGHINI — ¿CÓMO LO HIZO?".
- `assets/logo-sumiago-light.png`.

## Pasos

Trabaja en una carpeta nueva con `guion.txt`, el logo y todos los scripts juntos:

```
cp guion.txt assets/logo-sumiago-light.png scripts/* trabajo/ && cd trabajo
export FISH_API_KEY=tu_clave          (Windows: set FISH_API_KEY=tu_clave)
python voz.py && python audio.py && python words.py && python page.py
# móvil, en tramos de 10 s, y luego unir:
for a in 0 10 20 30 40 50 60; do python rend.py $a $((a+10)) p_$a.mp4; done
# PC: lo mismo con PAGE=video_pc.html delante de python rend.py
python mix.py
ffmpeg -f concat -safe 0 -i lista.txt -c copy mudo.mp4
ffmpeg -i mudo.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart dia-91.mp4
python thumb.py   (abre thumb_movil.html / thumb_pc.html y toma la captura)
```

El último tramo termina en `total` de `timing.json`. Para Tareas Diarias también se suben `dia-NN.lite.mp4` (540x960 / 960x540) y `dia-NN.jpg` (la miniatura reducida).

## Para adaptarla a otro personaje

1. Escribe el guion nuevo en `guion.txt` (una frase por escena) y apruébalo antes de gastar créditos de Fish.
2. En `scenes2.js` cambia los textos de las etiquetas y los objetos de cada escena; las escenas se sincronizan solas con `at('palabra')`.
3. En `page.py` ajusta la lista `KEY` de palabras que van en recuadro rojo.
