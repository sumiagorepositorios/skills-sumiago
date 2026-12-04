---
name: dia-84
description: Crea el video del Día 84 de Tareas Diarias de Sumiago, "¿Te atreverías?": abre con un clip viral, muestra cuánto pudo pagar YouTube por 2 millones de vistas y presenta las formas de ganar en Sumiago sin mostrar tu rostro, con cierre "la puerta del éxito", en móvil 9:16 y PC 16:9. Úsala cuando pidan hacer, rehacer o adaptar el video del Día 84.
---

# Día 84 — "¿Te atreverías?"

Reel vertical 1080x1920 a 30 fps, de unos 60 s según la voz. Abre con 9,5 s de un clip (sin voz). Después: fondo negro con resplandor rojo y cuadrícula suave, logo pequeño arriba, subtítulos abajo que aparecen palabra por palabra (de gris a blanco) con las palabras clave en amarillo. Todo lo demás se dibuja con código (cairo).

**Importante:** esta skill **recrea** el video con el motor común (mismo guion y mismo mensaje), pero **no es una copia exacta** del video publicado. **El clip de apertura no viene en la skill:** el original usaba un video de otro canal. Pon tu propio clip como `clip.mp4` en la carpeta de trabajo, solo si tienes permiso para usarlo. Si no hay clip, sale un recuadro "TU CLIP AQUÍ".

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+ y FFmpeg en el PATH.
- Paquetes: `pip install pycairo numpy pillow`
- Fuente **Inter** (Regular, Bold y Black) instalada.
- `assets/logo-color.png` (ya viene).
- Opcional: `clip.mp4` (vertical, de al menos 9,5 s) en la carpeta de trabajo. Se usa con su sonido en la escena 0 y como miniatura del video en la escena 1.
- Tu clave de Fish Audio en `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.**

## Archivos

- `guion.txt`: la primera línea `#PAUSA 9.5` es el clip (sin voz). Luego vienen 10 frases, una por escena. Los números van en palabras; el subtítulo muestra "2 millones" y "4.000".
- `scripts/voz.py`: voz oficial de Sumiago en Fish Audio (`bd35c17b29c54d3e9d2663863a28d212`, modelo `s2.1-pro-free`; con saldo `FISH_MODEL=s1`). Para `#PAUSA` deja silencio. Crea `voice.wav` y `durs.json`.
- `scripts/timing.py`, `scripts/eventos.py`, `scripts/motor.py`: tiempos, palabras de cada animación y motor común. **Sin voz** marca "BORRADOR SIN VOZ".
- `scripts/render.py`: el clip, la tarjeta del video con vistas, monedas, cámara tachada, las 5 formas de ganar, el mentor, los ingresos y la puerta.
- `scripts/sonido.py` + `scripts/audio.py`: sonido del clip, música de tensión y luego pop suave (hechas por código) y efectos. Crean `mix.wav`.

## Pasos

En una carpeta vacía (con tu `clip.mp4`, si lo tienes):

```
set FISH_API_KEY=tu_clave            (Linux/Mac: export FISH_API_KEY=tu_clave)
python ruta/dia-84/scripts/voz.py
python ruta/dia-84/scripts/audio.py
python ruta/dia-84/scripts/render.py test 3 12 20 30 40 50
python ruta/dia-84/scripts/render.py total
```

`total` da el número de cuadros `N`. Saca el video en dos partes y únelo con el sonido:

```
python ruta/dia-84/scripts/render.py seg 0 MITAD a.mp4
python ruta/dia-84/scripts/render.py seg MITAD N b.mp4
(echo file 'a.mp4' & echo file 'b.mp4') > cc.txt
ffmpeg -y -f concat -i cc.txt -c copy v.mp4
ffmpeg -y -i v.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart dia-84.mp4
```

PC 16:9, versiones livianas y miniaturas: los mismos comandos de la skill `barberia-agenda` cambiando `dia-86` por `dia-84`.

**Escúchalo completo** antes de publicarlo.

## Escenas

| # | Frase | En pantalla |
|---|-------|-------------|
| 0 | (clip, 9,5 s) | Tu clip a pantalla completa con su sonido. |
| 1 | Este canal de YouTube se dedica… dos millones de reproducciones. | Tarjeta del video (miniatura del clip, "Canal de bromas") con vistas 0 → 161.114 → 2.000.000 y "+2 MILLONES". |
| 2 | Con esas vistas, YouTube le pudo pagar hasta unos cuatro mil dólares. | Lluvia de monedas, moneda grande y "$4.000 USD". |
| 3 | ¿Y tú? ¿Te atreverías a grabar algo así? | "¿Y tú?" y una cámara que se tacha. |
| 4 | Tranquilo, no tienes que hacerlo. | Píldora "No tienes que hacerlo ;)". |
| 5 | Pero en Sumiago puedes ganar… sin mostrar tu rostro. | Logo, "puedes GANAR", "Sin hacer este tipo de videos" y "Sin mostrar tu rostro". |
| 6 | Con nuestras herramientas ganas de diferentes formas… | Línea de tiempo con Marketplace, Clasificados, Videos virales, Tu portada y Gana con Marketing, cada una con su palabra. |
| 7 | Todo desde tu celular, en pocos minutos al día… | Teléfono con el menú, reloj y "A tu propio ritmo". |
| 8 | Si quieres saber más, visita el enlace de mi perfil y únete. | Tarjeta "@tu_mentor" con su enlace; un dedo toca "ÚNETE". |
| 9 | Te mostraré cómo comenzar a facturar tus primeros ingresos. | Gráfica "Tus primeros ingresos" y píldoras "+ $25", "+ $40" y "+ $60". |
| 10 | Nos vemos de este lado, la puerta del éxito. | "LA PUERTA … DEL ÉXITO": la puerta roja se abre y muestra el logo con "Link en mi perfil". |

Si cambias el guion, conserva el orden de las líneas y revisa `eventos.py`.
