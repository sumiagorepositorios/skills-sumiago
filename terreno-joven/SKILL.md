---
name: terreno-joven
description: Crea el video "¿Por qué si eres joven deberías pensar en comprar un terreno?" (Colombia): precios que suben más rápido que los ingresos, primera casa a los 39, el terreno como puerta de entrada, el tiempo como ventaja, lista "Antes de comprar" y cierre de dropshipping con "comenta SUMIAGO", en móvil 9:16 y PC 16:9. Úsala cuando pidan hacer, rehacer o adaptar este video.
---

# "¿Por qué si eres joven deberías comprar un terreno?"

Reel vertical 1080x1920 a 30 fps, de unos 63 s según la voz. Sigue el estilo del video de referencia que mandó el usuario: ilustración plana con un joven de buzo rojo y jean, atardecer con edificios, gráfico de barras CASAS contra INGRESOS, torta de cumpleaños, puerta "TERRENO", lote de tierra con cerca naranja y un pueblo que crece alrededor, reloj de arena, lista "ANTES DE COMPRAR" y calendario de renta. Los subtítulos van arriba, palabra por palabra: las dichas en gris, la actual en blanco y la palabra clave dentro de un recuadro azul con puntos en las esquinas. Solo se ve el texto, sin minutos ni segundos. Todo se dibuja con código (cairo). Los precios van en pesos colombianos.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+ y FFmpeg en el PATH.
- Paquetes: `pip install pycairo numpy pillow`
- Fuente **Inter** (Regular, Bold y Black) instalada.
- `assets/logo-color.png` (ya viene).
- Tu clave de Fish Audio en `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.**

## Archivos

- `guion.txt`: 12 líneas, una por escena (el guion del usuario).
- `scripts/voz.py`: voz oficial de Sumiago en Fish Audio (`bd35c17b29c54d3e9d2663863a28d212`, modelo `s2.1-pro-free`). Crea `voice.wav` y `durs.json`.
- `scripts/timing.py`, `scripts/eventos.py`, `scripts/motor.py`: tiempos, la palabra de cada animación y el motor común. **Sin voz** marca el video como "BORRADOR SIN VOZ".
- `scripts/render.py`: fondos (atardecer, sala oscura, campo), subtítulos, piezas (joven, casa, etiqueta de precio, letrero, torta, puerta, lote, pueblo, reloj de arena, portapapeles, calendario, billetes) y las 12 escenas.
- `scripts/sonido.py` + `scripts/audio.py`: música suave hecha por código que baja cuando habla la voz, y efectos. Crean `mix.wav`.
- `scripts/portada_redes.py`: portada para redes.

## Pasos

En una carpeta vacía:

```
set FISH_API_KEY=tu_clave            (Linux/Mac: export FISH_API_KEY=tu_clave)
python ruta/terreno-joven/scripts/voz.py
python ruta/terreno-joven/scripts/audio.py
python ruta/terreno-joven/scripts/render.py test 2 9 13 19 24 28 32 38 43 47 51 55 59
python ruta/terreno-joven/scripts/render.py total
```

`total` da el número de cuadros `N`. Saca el video en partes (en varias ventanas va más rápido) y únelas con el sonido:

```
python ruta/terreno-joven/scripts/render.py seg 0 MITAD a.mp4
python ruta/terreno-joven/scripts/render.py seg MITAD N b.mp4
(echo file 'a.mp4' & echo file 'b.mp4') > cc.txt
ffmpeg -y -f concat -i cc.txt -c copy v.mp4
ffmpeg -y -i v.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart terreno-joven.mp4
```

Para la versión de PC 16:9, las versiones livianas y las miniaturas, usa los mismos comandos de la skill `barberia-agenda`.

Portada para redes (`portada-redes.png` vertical y `portada-redes-16x9.png` horizontal):

```
python ruta/terreno-joven/scripts/portada_redes.py
```

**Escúchalo completo** antes de publicarlo.

## Escenas

| # | Frase | En pantalla |
|---|-------|-------------|
| 0 | ¿Por qué si eres joven deberías pensar en comprar un terreno…? | Atardecer con edificios; el joven trota hacia una casa con la etiqueta PRECIO que sube de $180.000.000 a $230.000.000. |
| 1 | Mira esto: en diez años, las casas en Colombia costaron más del doble… | Gráfico CASAS contra INGRESOS: el año pasa de 2015 a 2025, CASAS sube "+108 %" e INGRESOS apenas "+25 %". |
| 2 | Por eso, según el sector inmobiliario… cerca de los 39 años. | "SEGÚN EL SECTOR INMOBILIARIO" y una torta cuyo número sube de 25 a 39, con "¡FELIZ 39!" y confeti. |
| 3 | Si esperas a juntar para una casa, el precio corre más rápido que tú. | El joven trota pero la casa y la etiqueta (de $260 a $390 millones) se escapan con líneas de velocidad. |
| 4 | Un terreno es la puerta de entrada… inicial y mensualidades. | La puerta "TERRENO" se abre y aparece el lote con "SE VENDE", "CASA PROMEDIO $280.000.000", "TERRENO MUCHO MENOS", INICIAL y varias MES. |
| 5 | Y tu mayor ventaja no es el dinero: es el tiempo. | "TU MAYOR VENTAJA": reloj de arena con una moneda tachada (DINERO) que cambia a la arena cayendo y "TIEMPO". |
| 6 | Si compras a los 25 en una zona que está creciendo… | "25 años", el letrero pasa a APARTADO, el año corre de 2027 a 2032 y aparecen casas, una escuela y la calle. |
| 7 | Lo pagas poco a poco… el terreno ya es tuyo. | El lote se llena de cuadros verdes "PAGADO 0 → 100 %", se construye la casa, "31 años" y "ES TUYO". |
| 8 | Eso sí: revisa la ubicación, que tenga escrituras… | Portapapeles "ANTES DE COMPRAR": Ubicación, Escrituras y Mensualidad se marcan una por una. |
| 9 | Porque la renta que pagas cada mes no regresa… pero un terreno pagado se queda contigo. | Calendario RENTA "MES 1 → 12", billetes que salen por la ventana, sello "NO REGRESA"; luego la casa en el lote con "PAGADO" y un check verde. |
| 10 | Si quieres aprender a ganar haciendo dropshipping con terrenos, casas, apartamentos y carros, | Logo de Sumiago, "DROPSHIPPING" y cuatro tarjetas: TERRENOS, CASAS, APTOS y CARROS. |
| 11 | comenta SUMIAGO y dale clic al enlace de mi perfil y te envío la información. | Tarjeta "Tu comentario: SUMIAGO", perfil con el botón "sumiago.com" que se toca y "Te envío la información". |

Si cambias el guion, conserva las 12 líneas en el mismo orden y revisa `eventos.py`.
