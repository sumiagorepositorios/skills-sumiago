---
name: barberia-sellos
description: Crea el video "Si abriera una barbería" (Día 83 de Tareas Diarias de Sumiago): tarjeta de sellos en el móvil con el QR de la portada, sello doble por traer a un amigo y aviso a las 4 semanas, con cierre "comenta SUMIAGO", en móvil 9:16 y PC 16:9. Úsala cuando pidan hacer, rehacer o adaptar el video del Día 83.
---

# Día 83 — "Si abriera una barbería" (tarjeta de sellos)

Reel vertical 1080x1920 a 30 fps, de unos 45–50 s según la voz. Escenario azul oscuro con reflectores, personajes planos, subtítulos arriba palabra por palabra con las palabras clave en caja roja, números 1 rosa, 2 amarillo y 3 morado, y cierre con la portada de negocio, comentario "SUMIAGO", mensaje directo y logo. Todo se dibuja con código (cairo); no usa marcas ni logos de apps reales.

**Importante:** esta skill **recrea** el video con el motor común (mismo guion, misma voz y mismo mensaje), pero **no es una copia exacta** del video publicado: ese se hizo con otro código que no se guardó.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+ y FFmpeg en el PATH.
- Paquetes: `pip install pycairo numpy pillow`
- Fuente **Inter** (Regular, Bold y Black) instalada.
- `assets/logo-color.png` (ya viene).
- Tu clave de Fish Audio en `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.**

## Archivos

- `guion.txt`: 10 frases, una por línea (cada línea es una escena). Los números van en palabras ("cuatro semanas"); el subtítulo muestra "4".
- `scripts/voz.py`: voz oficial de Sumiago en Fish Audio (`bd35c17b29c54d3e9d2663863a28d212`, modelo `s2.1-pro-free`; con saldo puedes usar `FISH_MODEL=s1`). Crea `voice.wav` y `durs.json`.
- `scripts/timing.py`: tiempos por palabra alineados a las pausas de la voz. **Sin voz** usa tiempos estimados y marca el video "BORRADOR SIN VOZ".
- `scripts/eventos.py`: palabra del guion en la que ocurre cada animación y cada efecto.
- `scripts/motor.py`: motor común (fondo, subtítulos, personajes, teléfono, QR, tarjeta de sellos, notificación, cierre).
- `scripts/render.py`: las 10 escenas.
- `scripts/sonido.py` + `scripts/audio.py`: música lo-fi hecha por código que baja cuando habla la voz, y efectos (máquina, vibración, mensajes, pops, dings). Crean `mix.wav`.

## Pasos

En una carpeta vacía:

```
set FISH_API_KEY=tu_clave            (Linux/Mac: export FISH_API_KEY=tu_clave)
python ruta/barberia-sellos/scripts/voz.py
python ruta/barberia-sellos/scripts/audio.py
python ruta/barberia-sellos/scripts/render.py test 2 8 15 22 30 38 45
python ruta/barberia-sellos/scripts/render.py total
```

`total` da el número de cuadros `N`. Saca el video en dos partes (en dos ventanas va más rápido) y únelas con el sonido:

```
python ruta/barberia-sellos/scripts/render.py seg 0 MITAD a.mp4
python ruta/barberia-sellos/scripts/render.py seg MITAD N b.mp4
(echo file 'a.mp4' & echo file 'b.mp4') > cc.txt
ffmpeg -y -f concat -i cc.txt -c copy v.mp4
ffmpeg -y -i v.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart dia-83.mp4
```

PC 16:9, versiones livianas y miniaturas: los mismos comandos de la skill `barberia-agenda` cambiando `dia-86` por `dia-83`.

**Escúchalo completo** antes de publicarlo.

## Escenas

| # | Frase | En pantalla |
|---|-------|-------------|
| 0 | Si abriera una barbería, nunca me faltarían cabezas que cortar. | Barbero grande con la máquina vibrando. |
| 1 | Y no con descuentos. | Multitud de clientes y un "-50%" que se tacha. |
| 2 | Haría tres cosas. | Tarjetas 1, 2 y 3. |
| 3 | Una: su tarjeta de sellos en el móvil, con el QR… y sin apps. | Teléfono con la tarjeta de sellos tipo Wallet y su QR; cartel QR del mostrador, etiqueta Sumiago, primer sello y "Sin apps". |
| 4 | Si le falta un sello, le llega un aviso… | Pantalla bloqueada 17:30 con la notificación "¡Te falta 1 sello para tu corte gratis!" y la tarjeta 9/10. |
| 5 | Dos: si trae a un amigo, los dos se llevan sello doble. | Cliente, llega el amigo y a los dos les cae un sello "x2". |
| 6 | Tus clientes te traen clientes. Sin anuncios. | Red de clientes con "+1" y "ANUNCIOS" tachado. |
| 7 | Tres: si lleva cuatro semanas sin venir… ¿Repasamos ese fade? | Cabeza con el pelo que crece, calendario SEMANA 1→4 y aviso "¿Repasamos ese fade?". |
| 8 | Cortar pelo sabe cualquiera. Lo difícil es que vuelvan… | Silla roja; el cliente vuelve cada mes (ENE→JUN en verde). |
| 9 | ¿Tienes barbería? Comenta SUMIAGO… | Portada con tarjeta de sellos y QR, comentario "SUMIAGO", mensaje directo y logo. |

Si cambias el guion, conserva las 10 líneas en el mismo orden y revisa `eventos.py`, porque cada animación depende de esas palabras.
