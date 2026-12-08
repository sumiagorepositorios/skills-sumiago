---
name: turnospro-agenda
description: Crea el video de socio "TurnosPro: tu agenda en piloto automático" (9:16, ~57 s, app de reservas de citas para barberías, salones y consultorios, con voz de Fish Audio y cierre de Sumiago). Úsala cuando pidan hacer, rehacer o adaptar este video, o uno parecido para otra app o software.
---

# Video de socio "TurnosPro: tu agenda en piloto automático"

Video vertical 1080x1920 a 30 fps, de unos 57 s, para TurnosPro (turnospro.redcore360.com, WhatsApp 0424-612-5408). Tiene fondo morado oscuro con luces índigo, interfaces de la app dibujadas con código, subtítulos abajo con palabras clave en amarillo y, al final, el cierre de Sumiago: "¿Quieres hacer videos así para tu NEGOCIO? / para VENDERLOS?", "Visita el enlace de mi perfil", el logo y el botón sumiago.com.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Escenas (línea del guion → lo que se ve)

| # | Frase | En pantalla |
|---|-------|-------------|
| 1 | ¿Todavía agendas tus citas a mano…? | "¿Agendas a mano?", celular con mensajes que llegan uno a uno y sello "CITA PERDIDA" en "llegan" |
| 2 | Conoce TurnosPro… | Ícono de calendario con ✓, "TurnosPro" y "Tu agenda, en piloto automático" |
| 3 | Tus clientes reservan solos… | Etiqueta "Reservas 24/7"; app de Barbería Estilo: servicio, día, hora 10:30 (en "enlace"), "Confirmar reserva" y aviso "¡Reserva confirmada!" |
| 4 | Cada profesional tiene su propia agenda… | Agenda de Carlos, Ana y Luis; las citas aparecen en cadena y sale "✓ Sin choques" |
| 5 | Recordatorios automáticos… | Pantalla 9:41 con notificación de WhatsApp y de correo, y "✓ Nadie falta" |
| 6 | Y desde tu panel ves… | Contadores: citas hoy 18, ingresos $245, ocupación 87 %; barras de la semana y citas por confirmar |
| 7 | Ideal para barberías… | 5 tarjetas que salen cuando se nombran: barberías, salones, consultorios, talleres y estudios |
| 8 | Empieza gratis… | "Empieza GRATIS", planes $0 / $9 / $19 (Básico resaltado), "14 días del plan Básico · sin tarjeta", WhatsApp y web |
| 9 | Si deseas hacer videos como este… | Cierre de Sumiago |

## Qué necesitas

- Python 3.10+, FFmpeg y Playwright:
  - `pip install playwright numpy pillow`
  - luego `playwright install chromium`, o usa tu Chrome con `CHROME=ruta` (Windows: `set CHROME=C:\Program Files\Google\Chrome\Application\chrome.exe`).
- Las fuentes Poppins (Bold y Medium) vienen en `fonts/` y se incrustan en la página. Los íconos son emojis (en Windows salen con Segoe UI Emoji).
- Tu clave de Fish Audio en `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.**

## Archivos

- `guion.txt`: las frases como se ven en los subtítulos, una por escena. La última línea es el cierre de Sumiago.
- `guion_tts.txt`: el mismo texto escrito como se pronuncia (lo lee la voz).
- `scripts/voz.py`: voz de Fish Audio (`8730dce743254904a745d6e134e18c6b`, modelo gratis `s2.1-pro-free`; con saldo puedes usar `FISH_MODEL=s1`). Reintenta solo si el servidor responde con error y no repite las líneas que ya están listas. Crea `voice.wav` y `durs.json`.
- `scripts/timing.py` y `scripts/export.py`: tiempo de cada palabra, alineado a las pausas de la voz. Crean `timing.json` y `words.json`.
- `scripts/escenas.js`: una función por escena (todo en SVG). Cada animación sale cuando la voz dice su palabra con `at(línea, 'palabra')`.
- `scripts/base.js`: motor común. Incluye fondo oscuro con luces que se mueven, etiqueta superior (`chip`), celular, tarjetas, botón de WhatsApp, subtítulos abajo con palabras clave en amarillo, destello entre escenas y el cierre blanco de Sumiago con corazones.
- `scripts/page.py`: arma `video.html`.
- `scripts/shot.py`: prueba de cuadros (`python shot.py 4 12 20` crea `prueba.jpg`).
- `scripts/rend.py`: filma un tramo a MP4.
- `scripts/mix.py`: voz, música suave hecha por código (baja cuando habla la voz) y efectos (whoosh y pop en cada escena, dings en el cierre). Crea `mix.wav`.
- `scripts/armar.py`: corre todo lo anterior, filma en 2 partes a la vez y une el video con el audio.
- `assets/logo-sumiago.png`: logo de Sumiago para el cierre.

## Pasos

```
mkdir trabajo
cp guion.txt guion_tts.txt assets/* fonts/* scripts/* trabajo/
cd trabajo
export FISH_API_KEY=tu_clave        (Windows: set FISH_API_KEY=tu_clave)
python voz.py
python armar.py turnospro-agenda
```

Antes de filmar todo, puedes revisar cuadros sueltos: `python export.py && python page.py && python shot.py 3 10 18 30`.

Para Tareas Diarias / Videos de Socios se suben a `sumiago/assets/videos-socios/`:

- `turnospro-agenda.mp4`
- `turnospro-agenda.lite.mp4`: 540x960, crf 30, audio aac de 96k.
- `turnospro-agenda.jpg`: portada de 540x960.

**Escúchalo completo** antes de publicarlo.

## Para otro negocio

- Cambia `guion.txt` y `guion_tts.txt`, conservando la última línea (el cierre de Sumiago).
- En `escenas.js` deja una función por línea del guion (menos la última). Cambia `THEME` (colores del fondo y de la etiqueta) y `KEY` (palabras que salen en amarillo).
- Si una animación sale antes o después de tiempo, revisa la palabra que usa `at()`. Busca por el comienzo de la palabra, sin tildes de puntuación.
