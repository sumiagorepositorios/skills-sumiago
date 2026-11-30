---
name: analizar-con-ia
description: Crea el video "Analizar con IA" (Día 78 de Tareas Diarias de Sumiago), que explica y promociona la pestaña Analizar con IA de Videos Random (sumiago.com/app/videos-random.php?tab=ia) — pegas el enlace de YouTube y la IA mira y escucha el video completo y entrega 5 títulos virales con puntaje, descripción SEO con capítulos, hashtags, etiquetas, ganchos para los primeros 3 segundos, idea de miniatura y textos para WhatsApp, Instagram, TikTok y Facebook; historial "Mis análisis" gratis; resultado en español, inglés o portugués; 1 análisis de regalo sin membresía, 5 por día con la mensual y 10 con la anual. Estilo escenario 3D oscuro con vías de neón rojas, tarjetas de video que viajan, muñequitos, pedestales y subtítulos arriba con la palabra clave en recuadro rojo. Sale en móvil 9:16 y PC 16:9 con narrador de Fish, música y efectos. Úsala para rehacer este video o hacer otros videos explicativos de herramientas de Sumiago con este estilo.
---

# Analizar con IA (Día 78)

Reel vertical de unos 85 s (1080x1920, 30 fps) dibujado con HTML/SVG en Chrome. Imita el estilo de los videos tipo "escenario 3D con rieles de neón": piso oscuro con cuadrícula y columnas al fondo, vías que brillan en rojo con una luz que viaja, tarjetas de video sobre las vías, muñequitos grises, un arco escáner "IA", un camino en S con 7 puntos, pedestales con cifras, un bombillo que se transforma en la miniatura y una puerta que se abre al final. La cámara se mueve en 3D falso (función `pj` de `anim.html`) y sigue lo importante.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+, FFmpeg y Google Chrome. `pip install playwright numpy pillow`
- Fuentes Inter Display e Inter (Black, ExtraBold, SemiBold, Medium) y una fuente de emojis a color.
- `assets/logo-sumiago.png`.
- Tu clave de Fish Audio en `FISH_API_KEY` (nunca la pongas en los archivos ni la subas a GitHub). Voz: "narrador educativo sumiago" (`bd35c17b29c54d3e9d2663863a28d212`), modelo `s2.1-pro-free`.

## Pasos

Copia `guion.json` a una carpeta vacía y ejecuta desde ahí (en Windows usa `set` en vez de `export`):

```
export FISH_API_KEY=tu_clave
export CHROME=/ruta/a/chrome
python ruta/scripts/voz.py          # voz por frase -> vt/
python ruta/scripts/tl.py           # duración de escenas y subtítulos -> dur.js, caps.js
python ruta/scripts/sound.py        # música, efectos y voz -> fx.wav
python ruta/scripts/shoot.py full   # cuadros -> video_tmp.mp4
ffmpeg -y -i video_tmp.mp4 -i fx.wav -map 0:v -map 1:a -c:v libx264 -preset slow -b:v 1150k -maxrate 1600k -bufsize 3000k -c:a aac -b:a 160k -shortest -movflags +faststart dia-78.mp4
python ruta/scripts/pc.py dia-78.mp4 dia-78-pc.mp4
```

- Sin clave: `python ruta/scripts/tl.py --sin-voz` estima los tiempos para revisar la animación.
- Más rápido: `shoot.py part 0 42 a.mp4` y `shoot.py part 42 999 b.mp4` en dos ventanas y únelos con `ffmpeg -f concat`.
- Revisar momentos: `python ruta/scripts/shoot.py test 2,20,55`.

## Escenas

| # | Voz | En pantalla |
|---|-----|-------------|
| 0 | Sumiago ahora puede ver tus videos de YouTube por ti. | Torre con el logo y contador "x/10 videos vistos"; tarjetas que salen por una vía curva |
| 1 | …los mira y los escucha completos, de principio a fin. | Tarjeta "Tu video completo" con MIRA / ESCUCHA, onda de sonido y barra 0:00→8:42; la cámara la sigue |
| 2 | Tú pegas el enlace de tu video, | Barra blanca con el enlace que se escribe y botón "⚡ Analizar video" |
| 3 | y la IA te entrega todo lo que necesitas… | La tarjeta entra al arco escáner "IA" y salen 7 vías: Títulos, Descripción, Capítulos, Hashtags, Ganchos, Miniatura, Redes |
| 4 | Y esto importa mucho. | Camino en S con los puntos 1-7 que se encienden |
| 5 | …título cualquiera, y nadie lo encuentra. | Tarjeta gris "video final v2", muñequitos que se alejan, "NADIE" |
| 6 | Cinco títulos virales con su puntaje. | 5 títulos con círculos de puntaje y barras; la cámara baja por la lista |
| 7 | Descripción para buscadores, con capítulos y tiempos. | Panel "Descripción SEO", capítulos con tiempos y buscador que sube a #1 |
| 8 | Hashtags, etiquetas y ganchos para los primeros 3 segundos. | Hashtags que orbitan la tarjeta, etiquetas y anzuelo con cuenta 0:03→0:00 |
| 9 | Hasta la idea de la miniatura. | Bombillo que se transforma en la miniatura |
| 10 | Textos listos para WhatsApp, Instagram, TikTok y Facebook. | 4 celulares que llegan por la vía con "LISTO ✓" |
| 11 | Cada uno se copia con un solo toque. | Botón Copiar → "✓ Copiado" y el texto vuela al celular |
| 12 | Todo queda guardado en Mis análisis… no te cuesta nada. | Cuadrícula de análisis, lupa roja y "ÁBRELO GRATIS" |
| 13 | Español, inglés o portugués. | Globo y selector de idiomas |
| 14 | Sin membresía, un análisis de regalo. | Regalo en pedestal que se abre con un "1" |
| 15 | Mensual 5 por día, anual 10 por día. | Dos pedestales; la cámara pasa del 5 al 10 👑 |
| 16 | Mientras otros adivinan… tú ya tienes el paquete completo. | Vía "OTROS" con "?" que termina en FIN; vía "TÚ" con la tarjeta cargada de las 7 piezas |
| 17 | Entra a sumiago.com, Videos Random, y toca Analizar con IA. | Navegador: sumiago.com → menú Videos Random → pestaña "Analizar con IA NUEVO" |
| 18 | Comenta SUMIAGO y te enseño a usarlo. | Puerta roja que se abre en luz, muñequitos que entran y comentario "SUMIAGO" |
| — | Cierre | Logo, "Comenta SUMIAGO", "LINK EN MI PERFIL" |

## Estilo y reglas

- Fondo negro con luz roja arriba; rojo `#E10600`/`#FF2A1F`, negro, blanco y gris (verde solo para ✓ y puntajes altos).
- Subtítulos arriba que suben desde una máscara; la palabra clave de cada frase va entre `*asteriscos*` en `guion.json` y sale en recuadro rojo.
- Sin silencios: cada escena dura su frase + 0,25 s y su animación se acelera o frena para caber (`tl.py`).
- Solo funciones reales de la herramienta y límites reales (1 gratis, 5 por día mensual, 10 por día anual). Sin logos de otras marcas: las redes se muestran con su nombre y un emoji.
