---
name: dia-104
description: Crea el video del Día 104 de Tareas Diarias de Sumiago, "Cómo perder a tu mejor clienta" (spa de uñas). Animación 3D con chicas, voces de mujer de Fish Audio, 50 s, en móvil 9:16 y PC 16:9 nativos. Úsala para hacerlo, rehacerlo o adaptarlo a otro negocio (peluquería, spa, estética, barbería…).
---

# Día 104 — Cómo perder a tu mejor clienta (spa de uñas)

Animación 3D hecha con código (three.js): la dueña del spa, Vale (la clienta), la chica del spa de enfrente y otra clienta. Tono irónico: tres pasos para perder a tu mejor clienta y, al final, cómo evitarlo con la portada de negocio de Sumiago.

Historia (cada línea es una frase de `guion.json`):
1. ¿Quieres perder a tu mejor clienta? ¡Es facilísimo!
2. **Paso 1:** tarda un día en contestarle el WhatsApp (chat "Sin respuesta · 24 h").
3. **Paso 2:** que tenga que llamar y no le contestes ("Llamada perdida").
4. **Paso 3:** dos años contigo y ni las gracias ni un diseño gratis (ficha "clienta fiel"; primer plano pintando las uñas).
5. Vale cruza la calle y la reciben en el spa de enfrente. No fue por el precio: nadie la hizo sentir especial.
6. Con la portada de negocio reserva su cita en línea (Agenda) y suma sellos digitales (QR Fidelidad); gana su premio y vuelve.
7. Cierre: "Comenta SUMIAGO y te enseño cómo hacerlo" + logo.

Reglas: colores rojo, negro, blanco y gris; no se prometen ganancias; la Agenda y el QR Fidelidad son funciones PRO de la portada, así que no se dice que son gratis; no se usan marcas reales.

Voces de Fish Audio (modelo `s2.1-pro-free`), todas de mujer:
- Narradora: "Mujer" `5e816f5a0658460b960881a24733c418` (toda la narración sale en **una sola toma** para que no cambie el tono).
- Vale: "Chica" `35929683c49c4ec0bf779dc07d22620b`.
- Spa de enfrente: "Locutora mujer" `a1070fc5bc824bb79dfa0007c00dfd0f`.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio). `three.module.js` es de three.js (licencia MIT).

## Pasos

Requiere Python 3.10+, FFmpeg, `pip install playwright numpy scipy pillow requests`, `playwright install chromium` y las fuentes **Inter**, **Lora** y **Poppins Bold** instaladas.

```
mkdir trabajo && cp scripts/* trabajo/ && cp -r assets trabajo/ && cd trabajo
export FISH_API_KEY=tu_clave
python3 voz.py                          # voz/: audios + tiempo de cada palabra
python3 tl.py                           # tl.json (tiempos) y voz.wav; avisa si se pasa de 50 s
python3 render.py still movil           # un cuadro de prueba por plano en salida/ (también: still pc, o con segundos)
python3 audio.py                        # mix.wav: voz + música suave + efectos
mkdir -p out
python3 render.py video movil 0 1500 out/movil.mp4
python3 render.py video pc 0 1500 out/pc.mp4
for f in movil pc; do ffmpeg -y -i out/$f.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -af loudnorm=I=-15:TP=-1.5 -ar 44100 -shortest -movflags +faststart out/dia-104-$f.mp4; done
SIN_SUB=1 python3 render.py still movil 1.2 && SIN_SUB=1 python3 render.py still pc 1.2 && python3 portada.py   # portadas
```

**Nunca subas la clave a GitHub.**

## Para cambiarlo

- **Guion, pausas, duración y palabras en rojo:** `guion.json` (`lineas`, `pausas`, `dur`, `clave`). Si cambias palabras, revisa en `escena.js` y `audio.py` los `wt('frase', n)` / `W('frase', n)`: n es la posición de la palabra que dispara cada animación o efecto.
- **Personajes:** las cuatro `new Chica({...})` de `escena.js` (piel, ropa, peinado `mono|largo|bob|rizo`, gafas, uñas).
- **Locales:** `local()`, `station()`, `shelf()` y los letreros `neon()`.
- **Planos y cámara:** cada `plano(inicio, …)`; `LAND` es la versión PC.
- **Tarjetas** (chat, llamada, ficha, reserva, sellos): función `hud()`.
