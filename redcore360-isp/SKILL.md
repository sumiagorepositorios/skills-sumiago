---
name: redcore360-isp
description: Crea el video de socio "RedCore360: el centro de control de tu ISP" (9:16, ~61 s, software para proveedores de internet con cobro por Pago Móvil, MikroTik/OLT, mapa de fibra y portal del cliente, con voz de Fish Audio y cierre de Sumiago). Úsala cuando pidan hacer, rehacer o adaptar este video, o uno parecido para otro software.
---

# Video de socio "RedCore360: el centro de control de tu ISP"

Video vertical 1080x1920 a 30 fps, de unos 61 s, para RedCore360 (redcore360.com, WhatsApp +58 424-612-5408). Tiene fondo oscuro con luces rojas, interfaces dibujadas con código, subtítulos abajo con palabras clave en amarillo y, al final, el cierre de Sumiago: "¿Quieres hacer videos así para tu NEGOCIO? / para VENDERLOS?", "Visita el enlace de mi perfil", el logo y el botón sumiago.com.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Escenas (línea del guion → lo que se ve)

| # | Frase | En pantalla |
|---|-------|-------------|
| 1 | ¿Todavía manejas tu proveedor de internet con hojas de cálculo…? | "¿Tu ISP vive en Excel?", hoja verde que se llena con "Moroso", "¿Pagó?", "#REF!" y tiembla en "manual" |
| 2 | Conoce RedCore360… | Logo 360 que gira, "RedCore360" y "El Centro de Control que tu ISP necesita" |
| 3 | Clientes, red y facturación… | Etiqueta "Todo en un solo lugar"; 3 tarjetas que se unen en "Una sola plataforma" |
| 4 | Cobra por Pago Móvil… | "Pago Móvil recibido Bs. 1.150,00", "≈ $25,00 · tasa BCV del día", "Conciliado automáticamente" y aviso de WhatsApp |
| 5 | Corta y reconecta… | Lista de clientes: Luis pasa a "Cortado" y José a "Reconectado"; "Corte y reconexión por impago" |
| 6 | Visualiza tu mapa de fibra… | Red de nodos que se conecta en cadena y caja "NAP-07 · 5 libres · 7 ocupados" |
| 7 | Y tus clientes se autogestionan… | Celular con el portal: pagar factura, estado del servicio, reportar falla, mis facturas; "Sin instalar apps" |
| 8 | Más de treinta y cinco módulos… | 12 íconos en cadena, contador "+35 módulos" y "Base de datos aislada por ISP" |
| 9 | Planes desde veinte dólares… | "Planes desde $20/mes", "Prueba GRATIS 15 días", WhatsApp y web |
| 10 | Si deseas hacer videos como este… | Cierre de Sumiago |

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
python armar.py redcore360-isp
```

Antes de filmar todo, puedes revisar cuadros sueltos: `python export.py && python page.py && python shot.py 3 10 18 30`.

Para Tareas Diarias / Videos de Socios se suben a `sumiago/assets/videos-socios/`:

- `redcore360-isp.mp4`
- `redcore360-isp.lite.mp4`: 540x960, crf 30, audio aac de 96k.
- `redcore360-isp.jpg`: portada de 540x960.

**Escúchalo completo** antes de publicarlo.

## Para otro negocio

- Cambia `guion.txt` y `guion_tts.txt`, conservando la última línea (el cierre de Sumiago).
- En `escenas.js` deja una función por línea del guion (menos la última). Cambia `THEME` (colores del fondo y de la etiqueta) y `KEY` (palabras que salen en amarillo).
- Si una animación sale antes o después de tiempo, revisa la palabra que usa `at()`. Busca por el comienzo de la palabra, sin tildes de puntuación.
