---
name: dia-128
description: Crea el video del Día 128 de Tareas Diarias de Sumiago, "Acerca tu celular… y mira lo que pasa", promoción de stickers NFC para restaurantes, barberías y salones de belleza, con grabación real, stickers en 3D, globo con países, voz de mujer de Fish Audio, música y efectos propios, 1:04 en bucle, en móvil 9:16 y PC 16:9. Úsala para hacerlo, rehacerlo o crear otra promoción de un producto físico con demostración real.
---

# Día 128 — Stickers NFC para negocios

Mezcla una grabación real (`demo.mp4`) con animación 3D hecha con código (three.js). En PC la grabación va dentro de un celular, con los textos a la izquierda. No sale la mascota.

Escenas (una por frase de `guion.json`): acerca tu celular · sticker inteligente, Android y iPhone · restaurante: mesa, menú, plato y cocina · barbería: tarjeta de cortes, 5 = 50 % o 10 = gratis · salón: 5 visitas = uñas de regalo · más negocios · portada · globo con países · pide tu presupuesto · "Y dile a tus clientes…", que pega con la primera frase.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio). Poppins y Archivo Black tienen licencia OFL; three.js, MIT.

## Pasos

Requiere Python 3.10+, Node 18+, FFmpeg, `pip install playwright numpy scipy requests` y `playwright install chromium`. Si ya tienes Chrome: `export CHROME=/ruta/a/chrome`.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo && mkdir st voz fr
npm init -y && npm i three@0.170 esbuild topojson-client d3-geo world-atlas
ffmpeg -i demo.mp4 -start_number 0 -q:v 2 fr/%03d.jpg   # 420 cuadros de la grabación
export FISH_API_KEY=tu_clave
python3 voz.py                                # voz/: audio + tiempo de cada palabra
python3 tl.py                                 # tl.json y voz.wav (64 s)
bash armar.sh                                 # i.html
python3 render.py movil still 1,8,18,29,46,58 # cuadros de prueba en st/ (también: pc)
python3 audio.py                              # mix.wav: voz + música + efectos
for f in movil pc; do python3 render.py $f video 0 960; python3 render.py $f video 960 1920; bash fin.sh $f NFC-$f; done
python3 portada.py                            # miniaturas vertical y horizontal
```

**Nunca subas la clave a GitHub.**

## Para cambiarlo

- **Guion y voz:** `guion.json`. Si cambias palabras, revisa los `w('frase','palabra')` de `escena.js` y `audio.py`.
- **Grabación:** cambia `demo.mp4` y los segundos de cada toma en `clip()`.
- **Stickers:** `st_resto.jpg`, `st_barber.jpg`, `st_salon.jpg`.
- **Escenas y cámara:** `estado()`. **Titulares:** `hud()`. **Colores:** `PAL`.
- **Premios:** en Sumiago cada negocio elige una sola meta de sellos (5 cortes con 50 % o 10 con uno gratis).
