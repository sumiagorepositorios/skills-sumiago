---
name: dia-114
description: Crea el video del Día 114 de Tareas Diarias de Sumiago, "El restaurante lleno que era una pesadilla" (Luis, dueño de un restaurante en Venezuela y otro en Colombia, ordena sus pedidos con Mi Portada de Negocios y Mi Tarjeta NFC). Historia 3D con diálogos y narrador, voces de Fish Audio, 80 s, en móvil 9:16 y PC 16:9. Úsala para hacerlo, rehacerlo o crear otra historia de restaurante o de un negocio que atiende mesas.
---

# Día 114 — El restaurante lleno que era una pesadilla

Animación 3D hecha con código (three.js) con los personajes del Día 109: Luis (barba, rojo y negro), el mesonero (el muchacho de cabello corto, ahora con delantal), la clienta de la flor, los niños y el amigo rubio, ahora clientes. Se suman el chef, una mesonera y dos clientes.

Historia (cada línea es una frase de `guion.json`):
1. Gancho: "Un restaurante lleno también puede ser una pesadilla", y se cae la torre de platos.
2. El chef y el mesonero, desesperados.
3. Luis tiene un restaurante en Venezuela y otro en Colombia (pantalla dividida) con el mismo problema.
4. Hora pico, pedidos cambiados, platos fríos y clientes que se van.
5. "Dale like. Seguimos."
6. Luis se rinde, y una noche ve un video de Sumiago.
7. Se registra, entra a Herramientas, Mi Portada de Negocios, sube su menú y activa Mi Tarjeta NFC.
8. El cliente acerca el teléfono, elige, coloca su número de mesa y envía. El pedido llega a la cocina.
9. Equipo contento, y el costo comparado con dos almuerzos.
10. Cierre: comenta SUMIAGO.

Reglas: sale "Historia ilustrativa"; no se prometen ganancias ni ventas; no aparece el número del día.

Voces de Fish Audio (modelo `s2.1-pro-free`), en `guion.json`: N narrador, L Luis, M mesonero, C chef. Cada personaje se graba en **una sola toma**. Las marcas entre corchetes (`[sad]`, `[excited]`…) son la emoción y no se leen.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio). `three.module.js` es de three.js (licencia MIT).

## Pasos

Requiere Python 3.10+, FFmpeg, `pip install playwright numpy scipy pillow requests`, `playwright install chromium` y las fuentes **Inter**, **Lora**, **Poppins Bold** y **Noto Color Emoji** instaladas. Si ya tienes Chrome: `export CHROME=/ruta/a/chrome`.

```
mkdir trabajo && cp scripts/* trabajo/ && cp -r assets trabajo/ && cd trabajo
export FISH_API_KEY=tu_clave
python3 voz.py                          # voz/: audios + tiempo de cada palabra
python3 tl.py                           # tl.json y voz.wav; ajusta la velocidad del narrador para llegar a 80 s
python3 render.py still movil           # un cuadro de prueba por plano en salida/ (también: still pc, o con segundos)
python3 audio.py                        # mix.wav: voz + música + efectos
mkdir -p out
python3 render.py video movil 0 2400 out/movil.mp4
python3 render.py video pc 0 2400 out/pc.mp4
for f in movil pc; do ffmpeg -y -i out/$f.mp4 -i mix.wav -map 0:v -map 1:a -c:v libx264 -crf 22 -pix_fmt yuv420p -c:a aac -b:a 160k -af loudnorm=I=-15:TP=-1.5 -ar 44100 -shortest -movflags +faststart out/dia-114-$f.mp4; done
SIN_SUB=1 python3 render.py still movil 1.3 56.2 && SIN_SUB=1 python3 render.py still pc 1.3 57.9 && python3 portada.py
```

**Nunca subas la clave a GitHub.**

## Para cambiarlo

- **Guion, voces, pausas, duración y palabras en rojo:** `guion.json`. Si cambias palabras, revisa en `escena.js` los `wt('frase', n)` y en `audio.py` los `W('frase', n)`: n es la posición de la palabra que dispara cada animación o efecto.
- **Nombre del restaurante, colores y platos:** `restaurante(...)`, el letrero `EL SABOR DE LUIS` y la lista `PLATOS`.
- **Personajes:** cada `new Persona({...})`. **Dónde se sienta cada cliente:** `SILLAS` y `SILLAS2`.
- **Escenarios:** Venezuela (`RV`), Colombia (`RC`), cocina (`COC`; `cocina(t,1)` en caos, `cocina(t,0)` en orden) y casa de Luis (`A`).
- **Planos:** cada `plano(inicio, …)`; con `{A, B}` la pantalla se divide en dos. `L2(pc, móvil)` separa los valores de cada formato.
- **Tarjetas y rótulos:** función `hud()`. **Transiciones:** lista `TR`.
