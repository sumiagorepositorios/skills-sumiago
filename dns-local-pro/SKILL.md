---
name: dns-local-pro
description: Crea el video de socio "DNS Local Pro: tu ISP más rápido y sin anuncios" (9:16, ~70 s, DNS con caché para ISPs de RedCore360 con Escudo que bloquea anuncios, voz de Fish Audio y cierre de Sumiago). Úsala cuando pidan hacer, rehacer o adaptar este video, o uno parecido para otro software.
---

# Video de socio "DNS Local Pro: tu ISP más rápido y sin anuncios"

Video vertical 1080x1920 a 30 fps, de unos 70 s, para DNS Local Pro de RedCore360 (dnsmanager.redcore360.com). Fondo oscuro con luces rojas y cuadrícula en movimiento, interfaces dibujadas con código (HTML/SVG), subtítulos abajo, música hecha por código y, al final, el cierre blanco de Sumiago con corazones: "¿Quieres hacer videos así para tu NEGOCIO? / para VENDERLOS?", "Visita el enlace de mi perfil", el logo y el botón sumiago.com.

La versión para el cliente es la misma sin la última escena (60 s): borra la última línea de `guion.txt`.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Escenas (línea del guion → lo que se ve)

| # | Frase | En pantalla |
|---|-------|-------------|
| 1 | ¿Tus clientes se quejan de que el internet carga lento? | Navegador "Resolviendo host…" que no carga y burbujas "¡No carga nada!", "¿Otra vez lento?" |
| 2 | Con DNS Local Pro… | Anillo rojo que gira con "DNS", "DNS LOCAL PRO · Un DNS propio para tu ISP" |
| 3 | Responde desde su caché… | Diagrama: 4 dispositivos → PC DNS (⚡ CACHÉ) → internet; las repetidas vuelven verdes, la nueva sube a internet |
| 4 | Menos tráfico… | 3 tarjetas: Menos tráfico, Navegación más rápida, Más estabilidad |
| 5 | Es compatible con MikroTik… | "Listo en 15 minutos": MikroTik, Servicio de Windows, Acceso restringido, Panel en español |
| 6 | Y aunque venza la licencia… | Panel "Licencia vencida · Aviso de pago" con "DNS ACTIVO" latiendo |
| 7 | Y ahora, con Escudo… | Escudo rojo que tacha anuncios "AD" que llegan volando; "Con un solo ajuste" |
| 8 | Funciona en toda tu red… | Celulares, Smart TV, Consolas y Computadoras, cada uno con su escudo |
| 9 | Páginas más limpias y rápidas… | Página "Sin Escudo" llena de anuncios que carga lento vs "Con Escudo" limpia que carga al instante |
| 10 | Y no es otro programa… | Panel "Mi licencia": interruptor de Escudo que se enciende, "✓ Escudo activado" |
| 11 | Planes desde cinco dólares… | Tarjetas $5/mes, $14/3 meses, $25/6 meses y $40/año (⭐ Mejor precio) |
| 12 | Descárgalo hoy… | Botón "Descargar para Windows", dnsmanager.redcore360.com, "Cotiza por WhatsApp" |
| 13 | Si deseas hacer videos como este… | Cierre de Sumiago |

## Qué necesitas

- Python 3.10+, FFmpeg y Playwright:
  - `pip install playwright numpy pillow`
  - luego `playwright install chromium`, o usa tu Chrome con `CHROME=ruta` (Windows: `set CHROME=C:\Program Files\Google\Chrome\Application\chrome.exe`).
- Las fuentes Poppins (Bold y Medium) vienen en `fonts/`. Los íconos son emojis (en Windows salen con Segoe UI Emoji).
- Tu clave de Fish Audio en `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.**

## Archivos

- `guion.txt`: una frase por escena, escrita como se pronuncia (la lee la voz). `render.py` cambia "punto com" por ".com" en los subtítulos.
- `scripts/voz.py`: voz de Fish Audio (`f186d3dafbd244eca689a212b5ba0269`, modelo gratis `s2.1-pro-free`; cámbiala con `FISH_VOICE_ID`). Crea `l1.mp3`, `l2.mp3`… y no repite las que ya están.
- `scripts/video.html`: todas las escenas. La función `render(t)` dibuja el cuadro del segundo `t`; cada escena tiene su bloque `if(i==N)`.
- `scripts/render.py`: mide la voz, calcula el tiempo de cada escena (`timing.json`) y filma cada escena a `sc/sN.mp4`. `preview` hace cuadros de prueba.
- `scripts/mix.py`: música suave hecha por código que baja cuando habla la voz, whoosh entre escenas; une las escenas y el audio.
- `assets/logo-sumiago.png`: logo del cierre.

## Pasos

```
mkdir trabajo
cp guion.txt assets/* fonts/*.ttf scripts/* trabajo/
cd trabajo
export FISH_API_KEY=tu_clave        (Windows: set FISH_API_KEY=tu_clave)
python voz.py
python render.py preview 2:0.85 6:0.9 12:0.95     (revisa los prev_*.jpg)
python render.py full
python mix.py dns-local-pro.mp4 0.1
```

## Para adaptarlo a otro software

1. Cambia las frases de `guion.txt` (una por escena) y borra los `l*.mp3` de las que cambiaste.
2. En `video.html` cambia los textos de cada `<div class="scene" id="sN">` y, si agregas o quitas escenas, ajusta los números de los bloques `if(i==N)` (la escena 1 es `i==0`).
3. Corre de nuevo los pasos. Para rehacer una sola escena: `python render.py full 6` y luego `python mix.py`.
