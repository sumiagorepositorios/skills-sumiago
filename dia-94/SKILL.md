---
name: dia-94
description: Crea el video del Día 94 de Tareas Diarias de Sumiago, "¿Qué voz usas en tus videos?", narrado por las 4 voces de la Biblioteca de Voces IA (Karla, Locutor, Amanda y Cruela), con una escena animada y un fondo distinto por frase, en móvil 9:16 y PC 16:9. Úsala cuando pidan hacer, rehacer o adaptar el video del Día 94.
---

# Día 94 — "¿Qué voz usas en tus videos?" (Voces IA de Sumiago)

Video de unos 35 s. Cada frase la dice una de las 4 voces oficiales de la **Biblioteca de Voces IA** de Sumiago (sumiago.com/app/voces-ia.php?tab=biblioteca). En cada frase cambian el fondo y la escena.

| # | Voz | Escena | Fondo |
|---|---|---|---|
| 1 | Karla Sumiago | burbujas "¿Qué voz usas?", "¿Cómo pones esa voz?", "¿Dónde la consigo?" y onda de voz | rojo oscuro |
| 2 | Locutor Sumiago | "Biblioteca de Voces IA": salen las 4 tarjetas de las voces y la etiqueta sumiago.com | rojo intenso |
| 3 | Amanda Sensual | micrófono → onda verde, "TU PROPIA VOZ", "CLÓNALA" y tarjeta "VOCES IA" | vino |
| 4 | Sumiaga Cruela | perfil de Sumiago con botón "+ SEGUIR" que se toca y pasa a "SIGUIENDO", con corazones | negro |
| 5 | Locutor Sumiago | red de negocios con nodos → checklist "Tareas diarias" → barras de ingresos → interruptor "SEMIAUTOMÁTICO" | gris |
| 6 | Karla Sumiago | "VIDEOS LISTOS": TEMA, GUION, MÚSICA y EFECTOS aparecen cuando se nombran | rojo y ámbar |
| 7 | Sumiaga Cruela | comentario "SUMIAGO" que se escribe letra a letra y "ENLACE EN MI PERFIL"; cierre con el logo | negro y rojo |

Siempre visibles: etiqueta "SUMIAGO · VOCES IA", subtítulos palabra por palabra con las palabras clave en rojo, y abajo el avatar de la voz que habla, con anillos y ondas que se mueven con su volumen. Al cambiar de escena entra con zoom y destello.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+, FFmpeg, `pip install numpy pillow`.
- Fuente **Inter Display** (Black, ExtraBold y Bold). Si tu sistema la tiene en otra ruta, cambia `F` al inicio de `render.py`.
- Membresía Anual de Sumiago para usar **Voces IA**.

## Archivos

- `guion.txt`: las 7 frases y la voz de cada una.
- `scripts/limpiar.py`: limpia los audios de Voces IA: quita las colas raras y los zumbidos del final y baja el ruido. Crea `l1.wav` … `l7.wav`.
- `scripts/render.py`: dibuja todo el video (1080x1920, 30 fps) a partir de `l1.wav` … `l7.wav`. Los tiempos de cada palabra salen del volumen de cada audio.
- `scripts/mix.py`: voces y música suave que baja cuando hablan. Crea `final.wav`. Con `WHOOSH=1` agrega un whoosh en cada cambio de escena.
- `assets/`: avatares de las 4 voces, `musica-suave.mp3`, `whoosh.mp3` y `pc-bg.png`, el fondo de la versión PC.

## Pasos

1. Entra a **Voces IA → Biblioteca de voces**. Genera cada frase de `guion.txt` con la voz que indica y descárgala como `l1.mp3` … `l7.mp3`.
2. Arma el video:

```
mkdir trabajo && cp assets/* scripts/* trabajo/ && cp l*.mp3 trabajo/ && cd trabajo
python limpiar.py
python render.py . movil-silent.mp4
python mix.py .
ffmpeg -i movil-silent.mp4 -i final.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart dia-94.mp4
ffmpeg -loop 1 -i pc-bg.png -i movil-silent.mp4 -i final.wav -filter_complex "[1:v]scale=540:960[v];[0:v][v]overlay=690:60:shortest=1,format=yuv420p" -map 2:a -c:v libx264 -crf 22 -r 30 -c:a aac -b:a 160k -shortest -movflags +faststart dia-94-pc.mp4
```

Para ver fotogramas sueltos antes de renderizar: `python render.py . x.mp4 1.5,10,20` crea `prev_1.5.jpg`, etc.

Para Tareas Diarias también se suben `dia-94.lite.mp4` (540x960 y 960x540) y `dia-94.jpg`.

**Escúchalo completo** antes de publicarlo.

Para cambiar una frase, cámbiala en `LINEAS` de `render.py` (texto de los subtítulos), vuelve a generar su audio en Voces IA y ajusta su escena en `draw_scene`.
