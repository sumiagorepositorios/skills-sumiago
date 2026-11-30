---
name: dia-76
description: Crea el video del Día 76 de Tareas Diarias de Sumiago, "Una vez más" (tipografía en movimiento estilo motion graphics con la historia de David Torres, fundador de Sumiago: más de 200 negocios fracasados, le cerraban las redes por publicar negocios de inversión, 15 años intentando mientras su mujer, estilista, sostenía la casa; el 201 tampoco funcionó y el siguiente sí: Sumiago, la red social internacional de negocios; los empresarios le dijeron que no y lo lanzó solo; contraste con "el otro" que lo dejó en el 200; frase "los que ganan no se caen menos: se caen una vez más de las que se rinden"; cierre "Escribe SUMIAGO"), en móvil 9:16 y PC 16:9, con narrador, música, efectos y logo. Úsala cuando pidan hacer, rehacer o adaptar el video del Día 76 o un video motivacional de historia de fracasos y perseverancia.
---

# Día 76 — "Una vez más"

Reel vertical de unos 88 s (1080x1920, 30 fps) hecho solo con texto animado, figuras e interfaces, igual que los Días 64-75. Es la historia de perseverancia de David Torres, fundador de Sumiago, inspirada en el formato de historias de "el que fracasó miles de veces y la siguiente funcionó".

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+, FFmpeg en el PATH y Google Chrome. Paquetes: `pip install playwright numpy pillow`
- Fuentes **Inter Display** (Black, ExtraBold), **Inter** (Medium, Black, Bold, SemiBold) y **Crimson Text** SemiBold Italic, instaladas o en una carpeta `fonts/` junto a `anim.html`. Una fuente de emojis a color (banderas, cohete, tijeras).
- `assets/logo-sumiago.png`.
- Tu clave de Fish Audio en `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.** Modelo por defecto `s2.1-pro-free`. Voz: "narrador educativo sumiago".

## Pasos

Copia `guion.json` a una carpeta vacía y ejecuta desde ahí (en Windows usa `set` en vez de `export`):

```
export FISH_API_KEY=tu_clave
export CHROME=/ruta/a/chrome
python ruta/dia-76/scripts/voz.py
python ruta/dia-76/scripts/tl.py
python ruta/dia-76/scripts/sound.py
python ruta/dia-76/scripts/shoot.py full
ffmpeg -y -i video_tmp.mp4 -i fx.wav -map 0:v -map 1:a -c:v libx264 -preset slow -b:v 1150k -maxrate 1600k -bufsize 3000k -c:a aac -b:a 160k -shortest -movflags +faststart dia-76.mp4
python ruta/dia-76/scripts/pc.py dia-76.mp4 dia-76-pc.mp4
```

Para revisar momentos sueltos: `python ruta/dia-76/scripts/shoot.py test 2,20,55`.

## Escenas

| # | Voz | En pantalla |
|---|-----|-------------|
| 0 | Este hombre fracasó más de 200 veces seguidas. | Contador 0→200 en recuadro rojo, cuadrícula de ✕ |
| 1 | Se llama David Torres. | Avatar "DT" con anillo que se dibuja, "DAVID Torres." |
| 2 | Entraba de negocio en negocio digital de inversiones… | Tarjetas de negocios que entran y se "publican", reacciones |
| 3 | Le cerraban las redes… | "LAS REDES", tarjeta 🔒 "Cuenta suspendida" que tiembla |
| 4 | …esos negocios no duraban nada. | "NO DURABAN nada.", tarjetas que caen |
| 5 | Y pensó: voy a crear un negocio donde no pierda nadie… | Cita en cursiva, "NADIE", tres personas con ✓ |
| 6-7 | Hizo un negocio… no funcionó. Otro, tampoco. | Barra de prueba que termina en ✕; dos ✕ |
| 8 | Diez. Cien. Doscientos. | Contador y la cámara se aleja sobre 200 ✕ |
| 9 | Pasaron 15 años. | Calendario que corre hasta 15 |
| 10-11 | Sueldo de su mujer, estilista… él seguía. | Salón con tijeras; laptop de noche, "SEGUÍA" |
| 12-13 | 201… y el siguiente funcionó: | La ✕ gira, se vuelve ✓ verde y crece (transforma la escena) |
| 14 | una red social internacional… Sumiago. | Red de nodos que se conecta, logo y "SUMIAGO" |
| 15-17 | Lo bueno… empresarios dijeron que no… lanzarlo solo. | Sellos "NO" sobre 4 empresarios; cohete 🚀 |
| 18 | Hoy se registran personas de todo el mundo… | Globo con banderas, barras que crecen (sin cifras) |
| 19-21 | Imagina a otro… lo dejó… nadie sabe su nombre. | Silueta gris "?", "LO DEJÓ", nombre borroso |
| 22-24 | ¿Qué separa a los dos? Uno… una vez más. | DT vs ?, "1" gigante con acercamiento, "UNA VEZ MÁS" |
| 25-28 | Envíaselo… sígueme… escribe Sumiago… herramientas. | Fondo claro: enviar a un amigo, Seguir, comentario "SUMIAGO", herramientas |
| — | Cierre | Logo, "Comenta SUMIAGO", "LINK EN MI PERFIL" |

## Estilo y reglas

- Fondo negro con brillo rojo Sumiago; el segundo acto (escenas 25-29) en fondo claro. Rojo `#E10600`, negro, blanco y gris; verde solo para el ✓ "funcionó".
- Palabras que suben desde una máscara, palabras clave en recuadro rojo, acentos en cursiva serif, acercamiento lento en cada escena y transición con desenfoque.
- Sin silencios: cada escena dura su frase + 0,2 s y su animación se acelera o frena para caber (`tl.py`).
- En la voz, "200 veces" se escribe "doscientas veces" y los números en palabras.
- Nada de promesas de ganancias ni cifras de usuarios. No escribir el nombre de la plataforma madre.
