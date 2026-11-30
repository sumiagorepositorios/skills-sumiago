---
name: dia-75
description: Crea el video del Día 75 de Tareas Diarias de Sumiago, "Analiza tu video con IA" (tipografía en movimiento estilo motion graphics con una historia cotidiana: Laura sube un video de recetas cada semana pero no sabe qué título ponerle y casi nadie lo ve; en Videos Random de Sumiago encuentra la pestaña Analizar con IA, pega su enlace, la IA mira y escucha el video completo y le entrega 5 títulos virales con puntaje, descripción con capítulos y hashtags, y textos para WhatsApp, Instagram y TikTok; toca Copiar todo y en un minuto termina; con la membresía tiene 5 análisis al día y los videos ya analizados son gratis; cierre "Entra a Videos Random en sumiago.com y analiza tu video hoy"), en móvil 9:16 y PC 16:9, con narrador, música, efectos y logo. Úsala cuando pidan hacer, rehacer o adaptar el video del Día 75 o un video que explique la herramienta Analizar con IA de Sumiago.
---

# Día 75 — "Analiza tu video con IA"

Reel vertical de unos 49 s (1080x1920, 30 fps) hecho solo con texto animado, figuras e interfaces, igual que los Días 64-73. Cuenta la historia de Laura, que sube videos de recetas a YouTube, y enseña cómo la pestaña **Analizar con IA** de Videos Random le escribe títulos, descripción, hashtags y textos para sus redes.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+, FFmpeg en el PATH y Google Chrome. Paquetes: `pip install playwright numpy pillow`
- Fuentes **Inter Display** (Black, ExtraBold), **Inter** (Medium, Black, Bold, SemiBold) y **Crimson Text** SemiBold Italic, instaladas o en una carpeta `fonts/` junto a `anim.html`. Una fuente de emojis a color (chef, ojos, audífonos, reloj).
- `assets/logo-sumiago.png`.
- Tu clave de Fish Audio en `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.** Modelo por defecto `s2.1-pro-free`. Voz: "narrador educativo sumiago".

## Pasos

Copia `guion.json` a una carpeta vacía y ejecuta desde ahí (en Windows usa `set` en vez de `export`):

```
export FISH_API_KEY=tu_clave
export CHROME=/ruta/a/chrome          (en Windows: set CHROME=C:\Program Files\Google\Chrome\Application\chrome.exe)
python ruta/dia-75/scripts/voz.py
python ruta/dia-75/scripts/tl.py
python ruta/dia-75/scripts/sound.py
python ruta/dia-75/scripts/shoot.py full
ffmpeg -y -i video_tmp.mp4 -i fx.wav -map 0:v -map 1:a -c:v libx264 -preset slow -b:v 1150k -maxrate 1600k -bufsize 3000k -c:a aac -b:a 160k -shortest -movflags +faststart dia-75.mp4
python ruta/dia-75/scripts/pc.py dia-75.mp4 dia-75-pc.mp4
```

Para revisar momentos sueltos sin renderizar todo: `python ruta/dia-75/scripts/shoot.py test 2,13,24`.

## Escenas

| # | Voz | En pantalla | Técnica / sonido |
|---|-----|-------------|------------------|
| 0 | Laura sube un video nuevo a YouTube cada semana. | "Laura", "YOUTUBE" en recuadro rojo que gira, tarjeta "Subir video" con miniatura y barra de carga | golpe, pops |
| 1 | Pero nunca sabe qué título ponerle, y casi nadie lo ve. | "título" en cursiva serif; miniatura apagada, título "video receta final FINAL (2)" que se tacha, contador "12 vistas 😔" | pop |
| 2 | Un día, en Videos Random de Sumiago, encontró la pestaña Analizar con IA. | "Videos Random"; barra de pestañas, el cursor de Laura toca "✨ Analizar con IA" y se enciende en rojo | barrido, clic, pop |
| 3 | Pegó el enlace de su video, y tocó Analizar video. | PASO 1, "enlace"; campo con logo de YouTube que se escribe solo y botón "⚡ Analizar video" → "⏳ Analizando…" | tecleo, clic |
| 4 | La inteligencia artificial miró y escuchó su video completo. | "MIRÓ"; miniatura con escáner rojo y ondas de audio; 3 pasos que se marcan ✓ | pops, ding |
| 5 | Y le entregó cinco títulos virales, cada uno con su puntaje. | "5 títulos virales con puntaje"; 5 tarjetas que entran con su puntaje 9-9-8-8-7 y botón Copiar | pops |
| 6 | Una descripción lista para pegar, con capítulos y hashtags. | Descripción que se escribe sola, capítulos 0:00/0:42/2:15 y chips de hashtags | tecleo, pops |
| 7 | Y hasta los textos para su estado de WhatsApp, Instagram y TikTok. | "REDES"; pestañas WhatsApp → Instagram → TikTok que cambian el texto | barridos |
| 8 | Tocó Copiar todo, lo pegó en YouTube, y en un minuto terminó. | Botón "📋 Copiar todo" → "✓ ¡Copiado!" verde, reloj con aguja que da la vuelta, "1 MINUTO" | clic, ding |
| 9 | Y por fin, su video llegó a muchas más personas. | "MÁS PERSONAS"; contador de vistas que sube y barras "Antes / Con IA" | pop, ding |
| 10 | Con tu membresía tienes cinco análisis al día, y los videos ya analizados son gratis. | Tarjetas "⚡ 5 análisis al día" y "♻️ GRATIS videos ya analizados" | pops |
| 11 | Tu video merece que lo encuentren. | Fondo claro (segundo acto); "ENCUENTREN" en recuadro | golpe, barrido |
| 12 | Entra a Videos Random en sumiago punto com, y analiza tu video hoy. | "VIDEOS RANDOM", "en sumiago.com", casilla ✓ "HOY" | pop, ding |
| — | Cierre | Logo, "Analiza tu video", "LINK EN MI PERFIL" | golpe |

## Estilo y reglas

- Fondo negro con brillo rojo Sumiago que se mueve; el segundo acto (escenas 11-12 y logo) cambia a fondo claro. Rojo `#E10600`, negro, blanco y gris; el verde solo para "Copiado", puntajes altos y vistas; los colores de WhatsApp, Instagram y TikTok solo en sus pestañas.
- Palabras que suben desde una máscara, palabras clave en recuadro rojo, acentos en cursiva serif, acercamiento lento de cámara en cada escena y transición con desenfoque.
- Sin silencios: cada escena dura su frase + 0,2 s (mínimo 55 % de su tiempo de diseño) y su animación se acelera o frena para caber (`tl.py`). No usar «…» en el texto de la voz. La música baja cuando habla el narrador.
- Laura, sus títulos y las cifras de vistas son ilustrativos. Nada de promesas de vistas ni de ganancias. No escribir el nombre de la plataforma madre.
