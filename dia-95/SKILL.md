---
name: dia-95
description: Crea el video del Día 95 de Tareas Diarias de Sumiago, "El sueldo es la droga más adictiva", animado tipo explicativo (personaje con suero "SUELDO", frasco que se vacía, calendario, jefe, años que pasan) con voz Fish Presentador, en móvil 9:16 y PC 16:9. Úsala cuando pidan hacer, rehacer o adaptar el video del Día 94 o 95.
---

# Día 95 — "El sueldo es la droga más adictiva"

Video animado de 1:03, narrado con la voz **Presentador** de Fish Audio. Cada frase del guion tiene su escena, y los subtítulos van palabra por palabra con las palabras clave resaltadas. Cada escena tiene un fondo ilustrado que acompaña lo que se dice: hospital, sala con varios pacientes, farmacia, sala de la casa, cocina con ventana (mañana, atardecer, noche y lunes soleado), oficina con ciudad, campo abierto con sol, fondo de red social y fondo rojo de Sumiago. Los subtítulos van sobre una banda oscura para que se lean en cualquier fondo.

| # | Frase | Escena |
|---|---|---|
| 1 | El sueldo es la droga… | personaje conectado a un suero "SUELDO · 1 DOSIS AL MES", etiquetas DROGA y ADICTIVA |
| 2 | La mayoría ni siquiera sabe… | 5 personas de colores, cada una con su suero, y la etiqueta ADICTOS |
| 3 | Te dan la dosis justa… | gotero que deja caer monedas en la mano, calendario "CADA MES 1x" |
| 4 | Lo suficiente para pagar cuentas… | facturas ARRIENDO, LUZ, AGUA y TARJETA que se marcan PAGADO; "LIBRE" tachado |
| 4b | Cada mes te prometes… | calendario que pasa los meses, globo "Este mes sí va a ser diferente…" y sello MENTIRA |
| 5-7 | Los primeros días… monedas | frasco "TU SUELDO" que se vacía, días 1→30, cara feliz → preocupada → triste, ANSIEDAD |
| 8 | La siguiente dosis… lunes | el frasco se vuelve a llenar, LUNES 1, salta de alegría |
| 9 | Lo peor es la abstinencia… | se aferra al suero temblando; llega el jefe "¡A TRABAJAR!", reloj, NO ALCANZA |
| 10 | Así se te pasan los años | escritorio, año 2026→2046, el personaje envejece |
| 10b | Tus sueños se quedan para después… | globo de sueños (casa, playa, viaje) que se pone gris; DESPUÉS, CUANDO HAYA TIEMPO, CUANDO HAYA DINERO |
| 11 | El problema no es trabajar… | TRABAJAR ✓ y luego un suero con 2 espacios vacíos "?", UNA SOLA DOSIS |
| 12 | Dejar de depender… sin estafas | tijeras que cortan el tubo; 3 ingresos y SIN RIESGOS, SIN TRAMPAS, SIN ESTAFAS |
| 13 | Comenta SUMIAGO… | comentario "SUMIAGO" escribiéndose y RED SOCIAL DE NEGOCIOS |
| 14 | Dale me gusta… | corazones, SIGUIENDO, COMPARTE con avión de papel; cierre con el logo |

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+, FFmpeg, `pip install numpy pillow`.
- Fuente **Inter Display** (Black, Bold). Si tu sistema la tiene en otra ruta, cambia `F` al inicio de `render.py`.
- Una API key de Fish Audio.

## Archivos

- `scripts/seg.json`: las 16 frases del guion. Si cambias una, `render.py` cambia los subtítulos solo.
- `scripts/voz.py`: genera `s1.wav` … `s16.wav` con Fish, y les quita los silencios del principio y del final.
- `scripts/render.py`: dibuja todo el video (1080x1920, 30 fps) con PIL. Las escenas están en `sc()`.
- `scripts/fondos.py`: los fondos ilustrados. `render.py` los asigna a cada frase con `ORDER`.
- `scripts/mix.py`: voz con música suave de fondo que baja un poco cuando habla. Crea `final.wav`.
- `assets/musica-suave.mp3` y `assets/pc-bg.png` (fondo de la versión PC).

## Pasos

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo
FISH_AUDIO_API_KEY=tu_clave python voz.py
python render.py . movil-silent.mp4
python mix.py .
ffmpeg -i movil-silent.mp4 -i final.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart dia-95.mp4
ffmpeg -loop 1 -i pc-bg.png -i movil-silent.mp4 -i final.wav -filter_complex "[1:v]scale=540:960[v];[0:v][v]overlay=690:60:shortest=1,format=yuv420p" -map 2:a -c:v libx264 -crf 22 -r 30 -c:a aac -b:a 160k -shortest -movflags +faststart dia-95-pc.mp4
```

Para ver fotogramas sueltos antes de renderizar: `python render.py . x.mp4 2,11,28` crea `prev_2.jpg`, etc.

Para Tareas Diarias también se suben `dia-95.lite.mp4` (540x960 y 960x540) y `dia-95.jpg`.

**Escúchalo completo** antes de publicarlo.
