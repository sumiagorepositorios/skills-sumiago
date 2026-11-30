---
name: dia-73
description: Crea el video del Día 73 de Tareas Diarias de Sumiago, "Tu negocio en Clasificados" (tipografía en movimiento estilo motion graphics con un ejemplo cotidiano: Doña Carmen hace tortas y solo la ven sus amigos, publica un anuncio en Clasificados de Sumiago en 4 pasos —título, qué vende, foto real, enlace—, sale al aire en unos 5 minutos, Andrés toca Contáctame y le escribe por WhatsApp, ella ve impresiones y clics en su panel, gratis con la membresía —mensual 1 anuncio, anual 12—; cierre "Entra a Clasificados en sumiago.com y publica el tuyo hoy"), en móvil 9:16 y PC 16:9, con narrador, música, efectos y logo. Úsala cuando pidan hacer, rehacer o adaptar el video del Día 73 o un video que explique los Anuncios Clasificados de Sumiago.
---

# Día 73 — "Tu negocio en Clasificados"

Reel vertical de unos 50 s (1080x1920, 30 fps) hecho solo con texto animado, figuras e interfaces, igual que los Días 64-67. Cuenta la historia de Doña Carmen, que vende tortas, y enseña paso a paso cómo publicar un anuncio en **Clasificados** de Sumiago y cómo le llegan clientes por WhatsApp.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+, FFmpeg en el PATH y Google Chrome. Paquetes: `pip install playwright numpy pillow`
- Fuentes **Inter Display** (Black, ExtraBold), **Inter** (Medium, Black, Bold, SemiBold) y **Crimson Text** SemiBold Italic, instaladas o en una carpeta `fonts/` junto a `anim.html`. Una fuente de emojis a color (tortas, regalo, megáfono, corona).
- `assets/logo-sumiago.png`.
- Tu clave de Fish Audio en `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.** Modelo por defecto `s2.1-pro-free`. Voz: "narrador educativo sumiago".

## Pasos

Copia `guion.json` a una carpeta vacía y ejecuta desde ahí (en Windows usa `set` en vez de `export`):

```
export FISH_API_KEY=tu_clave
export CHROME=/ruta/a/chrome          (en Windows: set CHROME=C:\Program Files\Google\Chrome\Application\chrome.exe)
python ruta/dia-73/scripts/voz.py
python ruta/dia-73/scripts/tl.py
python ruta/dia-73/scripts/sound.py
python ruta/dia-73/scripts/shoot.py full
ffmpeg -y -i video_tmp.mp4 -i fx.wav -map 0:v -map 1:a -c:v libx264 -preset slow -b:v 1150k -maxrate 1600k -bufsize 3000k -c:a aac -b:a 160k -shortest -movflags +faststart dia-73.mp4
python ruta/dia-73/scripts/pc.py dia-73.mp4 dia-73-pc.mp4
```

Para revisar momentos sueltos sin renderizar todo: `python ruta/dia-73/scripts/shoot.py test 2,12.2,24`.

## Escenas

| # | Voz | En pantalla | Técnica / sonido |
|---|-----|-------------|------------------|
| 0 | Doña Carmen hace las mejores tortas de su barrio. | "TORTAS" en recuadro rojo que gira; tarjeta con la torta y destellos | golpe, pops |
| 1 | Pero las publica en sus redes, y solo las ven sus amigos. | "SUS AMIGOS"; publicación con 3 me gusta y tres caritas | pops |
| 2 | Un día descubrió los Anuncios Clasificados de Sumiago. | "ANUNCIOS", "Clasificados" en cursiva serif, megáfono | barrido, pop |
| 3 | Escribió un título: Tortas por encargo, Doña Carmen. | PASO 1; campo de título que se escribe solo con contador | tecleo |
| 4 | Contó qué vende, subió una foto real… y pegó el enlace… | PASOS 2, 3 y 4; tres campos que se llenan y marcan ✓ | tecleo, pops |
| 5 | Tocó Enviar, y en unos cinco minutos su anuncio ya estaba al aire. | Botón "Enviar a revisión", cuenta regresiva 5→✓, "¡AL AIRE!" verde | clic, ding |
| 6 | Ahí aparece, con su foto, su título, y un botón verde… Contáctame. | Tarjeta del anuncio con borde rojo, foto, título, enlace, Contáctame verde y Visitar sitio web | pops |
| 7 | Esa misma tarde, Andrés buscaba un regalo… y tocó Contáctame. | "Andrés", "regalo" 🎁; tarjeta mini y cursor que toca Contáctame con onda verde | clic |
| 8 | A Carmen le llegó un WhatsApp… | Chat de WhatsApp: mensaje de Andrés que se escribe y respuesta de Carmen | tecleo, ding |
| 9 | Y en su panel, ve cuántas personas vieron su anuncio, y cuántas le dieron clic. | Panel con Impresiones, Clics, CTR que suben y barras | pops |
| 10 | Publicar es gratis con tu membresía: la mensual incluye un anuncio, y la anual, doce. | "GRATIS"; tarjetas Mensual 1 / Anual 12 | pops |
| 11 | Tu negocio merece que lo descubran. | Fondo claro (segundo acto); "DESCUBRAN" en recuadro | golpe, barrido |
| 12 | Entra a Clasificados en sumiago punto com, y publica el tuyo hoy. | "CLASIFICADOS", "en sumiago.com", casilla ✓ "HOY" | pop, ding |
| — | Cierre | Logo, "Publica tu negocio", "LINK EN MI PERFIL" | golpe |

## Estilo y reglas

- Fondo negro con brillo rojo Sumiago que se mueve; el segundo acto (escenas 11-12 y logo) cambia a fondo claro. Rojo `#E10600`, negro, blanco y gris; el verde solo para WhatsApp y "al aire".
- Palabras que suben desde una máscara, palabras clave en recuadro rojo, acentos en cursiva serif, acercamiento lento de cámara en cada escena y transición con desenfoque.
- Sin silencios: cada escena dura su frase + 0,2 s (mínimo 55 % de su tiempo de diseño) y su animación se acelera o frena para caber (`tl.py`). No usar «…» en el texto de la voz. La música baja cuando habla el narrador.
- Doña Carmen, Andrés y las cifras del panel son ilustrativos. Nada de promesas de ganancias. No escribir el nombre de la plataforma madre.
