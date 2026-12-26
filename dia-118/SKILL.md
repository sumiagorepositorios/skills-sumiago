---
name: dia-118
description: Crea el video del Día 118 de Tareas Diarias de Sumiago, publicidad de las Tarjetas NFC para negocios (restaurantes, salones, uñas, barberías y gimnasios), con el ejemplo completo de un restaurante donde el cliente acerca el celular, se abre la portada, elige del menú y el pedido llega a la cocina. Fotos reales recortadas con celular animado, voz de Fish Audio, 66 s en bucle, en móvil 9:16 y PC 16:9. Úsala para hacerlo, rehacerlo o crear otra publicidad de un producto físico.
---

# Día 118 — Publicidad de Tarjetas NFC Sumiago

Fotos reales del producto recortadas sobre fondos de color y un celular animado hecho con código (canvas). No sale la mascota.

Escenas (una por frase de `guion.json`): te tienen que buscar · acerca el celular · ejemplo del restaurante (portada, mesa, menú, pedido, cocina) · sin NFC, escanea · salón · gimnasio · reseña · dale like · tu logo y software · compra 6 y 1 gratis · contacta o enlace del perfil · logo.

Reglas: fondos de colores, nunca negros; no aparece el número del día; no se prometen ventas; el pedido llega al WhatsApp del negocio, así funciona la portada; sale el aviso "Pantallas de ejemplo. Algunas funciones requieren membresía."; los QR del video no abren enlaces de otros.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio). Las tipografías tienen licencia OFL.

## Pasos

Requiere Python 3.10+, FFmpeg, `pip install playwright numpy scipy pillow requests` y `playwright install chromium`. Si ya tienes Chrome: `export CHROME=/ruta/a/chrome`.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo && mkdir out
export FISH_API_KEY=tu_clave
python3 voz.py                           # voz/: audio + tiempo de cada palabra
python3 tl.py                            # tl.json y voz.wav; ajusta la velocidad para durar 66 s
python3 render.py still movil 6 15 21    # cuadros de prueba en salida/ (también: still pc)
python3 audio.py                         # mix.wav: voz + música + efectos
for f in movil pc; do python3 render.py video $f 0 1980 out/$f.mp4; ffmpeg -y -i out/$f.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af "volume=2.4dB,aresample=176400,alimiter=limit=.58:level=0,aresample=44100" -t 66 -movflags +faststart out/dia-118-$f.mp4; done
python3 portada.py                       # portadas y miniatura
```

Escucha el resultado completo: a veces la voz se salta palabras repetidas. **Nunca subas la clave a GitHub.**

## Para cambiarlo

- **Guion y voz:** `guion.json`. Si cambias palabras, revisa los `w('palabra')` de `main.js` y `audio.py`.
- **Producto:** los recortes `c_*.png` (fondo transparente) y los fondos `bg_*.jpg`.
- **Pantallas del celular:** objeto `S_` de `main.js`. **Negocios:** `SEG`. **Colores de fondo:** `TI`.
