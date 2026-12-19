---
name: dia-105
description: Crea el video del Día 105 de Tareas Diarias de Sumiago, "El cajón de las clientas perdidas" (tarjetas de sellos olvidadas en un salón de belleza y la tarjeta digital con QR Fidelidad). Animación 2D, voces de mujer de Fish Audio, 50 s, en móvil 9:16 y PC 16:9. Úsala para hacerlo, rehacerlo o adaptarlo a otro negocio.
---

# Día 105 — El cajón de las clientas perdidas

Animación plana (lienzo 2D en el navegador, sin librerías). Historia, una línea de `guion.json` por frase:
1. Abre ese cajón: está lleno de tarjetas de sellos a medias. Cada una es una clienta que no ha vuelto.
2. La dueña encuentra la de Carolina. El papel no le puede avisar.
3. Con Sumiago la tarjeta vive en el celular: sin papel y sin perderse.
4. **A la mitad:** "Si te gusta este tipo de contenido, dale like".
5. Tres pasos: 1) escanea tu QR y se registra una sola vez; 2) en cada visita escanea y su sello se marca solo; 3) le llega el aviso "Te falta 1 sello".
6. Carolina vuelve, gana su premio y el cajón queda vacío.
7. Cierre: "Visita el enlace de mi perfil".

Reglas: colores rojo, negro, blanco y gris; el salón es inventado ("Negocio de ejemplo" en pantalla); no se prometen ganancias ni se dice que el QR Fidelidad es gratis (es PRO). Los pasos siguen cómo funciona de verdad el QR Fidelidad (máximo 1 sello por día, aviso al faltar 1).

Voces de Fish Audio (modelo `s2.1-pro-free`), todas de mujer: narradora `5e816f5a0658460b960881a24733c418` (una sola toma), dueña `a1070fc5bc824bb79dfa0007c00dfd0f`, Carolina `35929683c49c4ec0bf779dc07d22620b`.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Pasos

Requiere Python 3.10+, FFmpeg, `pip install playwright numpy scipy pillow requests`, `playwright install chromium` y las fuentes **Inter** y **Poppins Bold** instaladas.

```
mkdir trabajo && cp scripts/* trabajo/ && cp -r assets trabajo/ && cd trabajo
export FISH_API_KEY=tu_clave
python3 voz.py                          # voz/: audios + tiempo de cada palabra
python3 tl.py                           # tl.json y voz.wav
python3 render.py still movil           # un cuadro por escena en salida/ (también: still pc, o con segundos)
python3 audio.py                        # mix.wav: voz + música + efectos
mkdir -p out
python3 render.py video movil 0 1500 out/movil.mp4
python3 render.py video pc 0 1500 out/pc.mp4
for f in movil pc; do ffmpeg -y -i out/$f.mp4 -i mix.wav -map 0:v -map 1:a -c:v libx264 -crf 22 -pix_fmt yuv420p -c:a aac -b:a 160k -af loudnorm=I=-15:TP=-1.5 -ar 44100 -shortest -movflags +faststart out/dia-105-$f.mp4; done
SIN_SUB=1 python3 render.py still movil 4.5 && SIN_SUB=1 python3 render.py still pc 4.5 && python3 portada.py   # portadas
```

**Nunca subas la clave a GitHub.**

## Para cambiarlo

- **Guion y pausas:** `guion.json`. Si cambias palabras, revisa en `escena.js` los `w('frase', n)` y en `audio.py` los `W('frase', n)`: n es la posición de la palabra que dispara cada animación o efecto.
- **Negocio:** busca "Salón Camelia" y "Manicure de regalo" en `escena.js`.
- **Escenas:** cada `esc(inicio, …)`. **Rótulos:** lista `R`. **Chicas:** `DUE` y `CAR`. **QR:** `assets/qr.png`.
