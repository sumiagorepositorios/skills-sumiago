---
name: dia-109
description: Crea el video del Día 109 de Tareas Diarias de Sumiago, "La llamada que rompió una amistad" (dos amigos pierden su dinero en un Ponzi y se reconcilian con un negocio de ventas reales). Historia 3D con diálogos por teléfono y narrador, voces de Fish Audio, 65 s, en móvil 9:16 y PC 16:9. Úsala para hacerlo, rehacerlo o crear otra historia con personajes que hablan.
---

# Día 109 — La llamada que rompió una amistad

Animación 3D hecha con código (three.js), con los personajes del estilo del Día 104: Juan (sudadera blanca), Pedro (barba, rojo y negro), otro amigo (lentes oscuros), una clienta y los hijos de los dos socios.

Historia (cada línea es una frase de `guion.json`):
1. Gancho: la foto de los dos amigos se rompe.
2. Pedro llama a Juan (pantalla dividida): "¡Inviertes cien y te ganas doscientos!".
3. Juan invierte sin preguntar de dónde sale el dinero; al día siguiente el sitio ya no existe. Llora.
4. La pirámide se arma y se derrumba: era un Ponzi.
5. Pelea por teléfono y se cruzan bajo la lluvia sin hablarse.
6. Otro amigo lo convence y vuelve a caer.
7. Una noche ve un video de Sumiago; se registra gratis, prueba las herramientas y hace dropshipping en el Marketplace.
8. Primera venta, activa su membresía y llama a Pedro: "Esta vez sí sé de dónde sale el dinero".
9. Son socios, en familia: sus hijos aprenden marketing digital con inteligencia artificial.
10. Cierre: comenta SUMIAGO o entra al enlace del perfil.

Reglas: no se prometen ganancias; en las ventas sale "Historia ilustrativa. Los resultados dependen de cada persona."; se dice "activar" la membresía, no "pagar"; no se usan nombres de plataformas reales.

Voces de Fish Audio (modelo `s2.1-pro-free`), en `guion.json`: N narrador, J Juan, P Pedro, K otro amigo. Cada personaje se graba en **una sola toma** para que no le cambie la voz. Las marcas entre corchetes (`[sad]`, `[excited]`…) son la emoción y no se leen.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio). `three.module.js` es de three.js (licencia MIT).

## Pasos

Requiere Python 3.10+, FFmpeg, `pip install playwright numpy scipy pillow requests`, `playwright install chromium` y las fuentes **Inter**, **Lora** y **Poppins Bold** instaladas.

```
mkdir trabajo && cp scripts/* trabajo/ && cp -r assets trabajo/ && cd trabajo
export FISH_API_KEY=tu_clave
python3 voz.py                          # voz/: audios + tiempo de cada palabra
python3 tl.py                           # tl.json y voz.wav; ajusta la velocidad del narrador para llegar a 65 s
python3 render.py still movil           # un cuadro de prueba por plano en salida/ (también: still pc, o con segundos)
python3 audio.py                        # mix.wav: voz + música + efectos
mkdir -p out
python3 render.py video movil 0 1950 out/movil.mp4
python3 render.py video pc 0 1950 out/pc.mp4
for f in movil pc; do ffmpeg -y -i out/$f.mp4 -i mix.wav -map 0:v -map 1:a -c:v libx264 -crf 22 -pix_fmt yuv420p -c:a aac -b:a 160k -af loudnorm=I=-15:TP=-1.5 -ar 44100 -shortest -movflags +faststart out/dia-109-$f.mp4; done
SIN_SUB=1 python3 render.py still movil 1.6 && SIN_SUB=1 python3 render.py still pc 1.6 && python3 portada.py
```

**Nunca subas la clave a GitHub.**

## Para cambiarlo

- **Guion, voces, pausas, duración y palabras en rojo:** `guion.json`. Si cambias palabras, revisa en `escena.js` los `wt('frase', n)` y en `audio.py` los `W('frase', n)`: n es la posición de la palabra que dispara cada animación o efecto.
- **Personajes:** cada `new Persona({...})` de `escena.js` (`h:1` hombre, `esc` tamaño para niños, piel, ropa, peinado `corto|lado|mono|largo|bob|rizo`, `barba`, `oscuras`, `cadena`, `capucha`).
- **Escenarios:** casa de Juan (`A`), casa de Pedro (`B`), calle (`CAL`) y pirámide (`PI3`).
- **Planos:** cada `plano(inicio, …)`; con `{A, B}` la pantalla se divide en dos. `L2(pc, móvil)` separa los valores de cada formato.
- **Tarjetas y rótulos:** función `hud()`. **Transiciones:** lista `TR`.
