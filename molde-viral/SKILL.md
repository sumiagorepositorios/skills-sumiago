---
name: molde-viral
description: Crea el video "Molde viral" (Día 80 de Tareas Diarias de Sumiago): cómo crecer sin pagar publicidad copiando el molde de un reel de más de un millón de vistas en 4 pasos (buscar, elegir, grabar pantalla y analizar con IA), en móvil 9:16 y PC 16:9. Úsala cuando pidan hacer, rehacer o adaptar el video del Día 80.
---

# Día 80 — "Molde viral"

Reel vertical 1080x1920 a 30 fps, de unos 65 s según la voz. Fondo negro con resplandor rojo y luces desenfocadas, el usuario "@sumiagolatam" arriba, subtítulo grande abajo con la palabra clave en cajita gris, pasos "01–04" con número en rojo, teléfonos y reels dibujados. Cierre con el logo, "Este video lo hice en minutos" y "El link está en MI PERFIL". Todo se dibuja con código (cairo); no usa marcas ni logos de apps reales (Instagram solo se nombra en la voz).

**Importante:** esta skill **recrea** el video con el motor común (mismo guion, misma voz y mismo mensaje), pero **no es una copia exacta** del video publicado: ese se hizo con otro código que no se guardó.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+ y FFmpeg en el PATH.
- Paquetes: `pip install pycairo numpy pillow`
- Fuente **Inter** (Regular, Bold y Black) instalada.
- `assets/logo-color.png` (ya viene).
- Tu clave de Fish Audio en `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.**

## Archivos

- `guion.txt`: 12 frases, una por línea (cada línea es una escena).
- `scripts/voz.py`: voz oficial de Sumiago en Fish Audio (`bd35c17b29c54d3e9d2663863a28d212`, modelo `s2.1-pro-free`; con saldo `FISH_MODEL=s1`). Crea `voice.wav` y `durs.json`.
- `scripts/timing.py`: tiempos por palabra alineados a la voz. **Sin voz** usa tiempos estimados y marca "BORRADOR SIN VOZ".
- `scripts/eventos.py`: palabra en la que ocurre cada animación y cada efecto.
- `scripts/motor.py`: motor común (subtítulos, piezas, bucle de render).
- `scripts/render.py`: fondo con luces, reels, teléfonos y las 12 escenas.
- `scripts/sonido.py` + `scripts/audio.py`: música pop suave hecha por código, que baja con la voz, y efectos. Crean `mix.wav`.

## Pasos

En una carpeta vacía:

```
set FISH_API_KEY=tu_clave            (Linux/Mac: export FISH_API_KEY=tu_clave)
python ruta/molde-viral/scripts/voz.py
python ruta/molde-viral/scripts/audio.py
python ruta/molde-viral/scripts/render.py test 2 10 20 30 40 50 60
python ruta/molde-viral/scripts/render.py total
```

`total` da el número de cuadros `N`. Saca el video en dos partes y únelo con el sonido:

```
python ruta/molde-viral/scripts/render.py seg 0 MITAD a.mp4
python ruta/molde-viral/scripts/render.py seg MITAD N b.mp4
(echo file 'a.mp4' & echo file 'b.mp4') > cc.txt
ffmpeg -y -f concat -i cc.txt -c copy v.mp4
ffmpeg -y -i v.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart dia-80.mp4
```

PC 16:9, versiones livianas y miniaturas: los mismos comandos de la skill `barberia-agenda` cambiando `dia-86` por `dia-80`.

**Escúchalo completo** antes de publicarlo.

## Escenas

| # | Frase | En pantalla |
|---|-------|-------------|
| 0 | ¿Cómo hacer que tu perfil le llegue a miles…? | Botón de play con contador de vistas 854 → 48.465, avatares que aparecen y "SIN PAGAR PUBLICIDAD". |
| 1 | Las cuentas que más crecen dejaron de adivinar… molde | Tarjeta "ADIVINAR" que se tacha y tarjeta "MOLDE ✓" con "YA FUNCIONÓ". |
| 2 | Porque Instagram primero muestra tu reel… | Teléfono con un reel, "TUS SEGUIDORES", "TE ATRAPA = MÁS ALCANCE" y avatares que se multiplican. |
| 3 | Así, una cuenta pequeña… le gana a una famosa… | FAMOSA (corona, barra corta, "MAL VIDEO") contra PEQUEÑA (barra llena, "BUEN MOLDE"). |
| 4 | Paso uno: busca una palabra… comprar casa | "01 BUSCA UNA PALABRA": se escribe "comprar casa" en el buscador. |
| 5 | Paso dos: elige un reel con más de un millón… | "02 UN REEL DE +1 MILLÓN": grilla de reels, se elige uno, se agranda con "+1M", "PROBADO" y "LE GUSTA A LA GENTE". |
| 6 | Paso tres: graba tu pantalla… | "03 GRABA TU PANTALLA": reel con borde rojo, contador de grabación y botón de grabar. |
| 7 | Paso cuatro: abre tu inteligencia artificial… | "04 ANALÍZALO CON TU IA": se sube el video y salen GANCHO, DESARROLLO, DURACIÓN y CIERRE con cada palabra. |
| 8 | Con ese análisis te escribe un guion nuevo… | VIRAL contra EL TUYO con los mismos bloques y "LA MISMA ESTRUCTURA". |
| 9 | Ojo: no copias el video. Copias el molde… | El viral se tacha y sale "COPIA EL MOLDE ✓". |
| 10 | ¿Qué palabra buscarías tú primero? | "¿QUÉ PALABRA BUSCARÍAS?", palabras flotando (casas, zapatos, comida…) y avatares. |
| 11 | Este video lo hice en minutos… El link está en mi perfil. | Logo, "Este video lo hice en minutos" y botón "MI PERFIL" con flecha hacia arriba. |

Si cambias el guion, conserva las 12 líneas en el mismo orden y revisa `eventos.py`.
