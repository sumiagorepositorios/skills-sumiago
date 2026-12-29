---
name: dia-124
description: Crea el video del Día 124 de Tareas Diarias de Sumiago, "Salón vacío, 5 sellos, salón lleno" (Rosa, dueña de un salón de belleza sin clientas, descubre la tarjeta de sellos con QR Fidelidad), animación 3D cinematográfica con texturas PBR, reflejos, brillo, luz volumétrica y color de cine, voz de Fish Audio, 1:30, en móvil 9:16 y PC 16:9. Úsala para hacerlo, rehacerlo o crear otro video 3D con personajes para barbería, spa, uñas u otro negocio local.
---

# Día 124 — Salón vacío, 5 sellos, salón lleno

Animación 3D hecha con código (three.js). Personajes propios: Rosa, sus clientas y cinco estilistas. No sale la mascota.

Escenas (una por frase de `guion.json`): salón vacío con lluvia · secado, corte y uñas · se van a otro salón · tarjeta de sellos · Rosa en el celular encuentra este mismo video · oferta de Sumiago · 4 pasos (regístrate, portada, fidelidad, imprime el QR) · escanea y gana un sello · premio a los 5 sellos y sello por traer amiga · Juanita, Claudia y María traen gente · cinco estilistas · perder un sello · enlace del perfil.

Las 6 capas: movimiento por código (lluvia, polvo, cabello), texturas PBR, reflejo real del piso, luces con brillo, luz volumétrica y corrección de color.

QR Fidelidad requiere membresía: el video lo dice en pequeño. No quitar esa nota.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio). Poppins y Archivo Black tienen licencia OFL; three.js y qrcode.js, MIT.

## Pasos

Requiere Python 3.10+, Node 18+, FFmpeg, `pip install playwright numpy scipy pillow requests fonttools brotli` y `playwright install chromium`. Si ya tienes Chrome: `export CHROME=/ruta/a/chrome`.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo && mkdir st out
npm init -y && npm i three@0.170 esbuild
export FISH_API_KEY=tu_clave
python3 voz.py                               # voz/: audio + tiempo de cada palabra
python3 tl.py                                # tl.json y voz.wav (90 s)
bash armar.sh                                # i.html
python3 render.py movil still 1,6,22,40,71   # cuadros de prueba en st/ (también: pc)
python3 audio.py                             # mix.wav: voz + música + efectos
for f in movil pc; do bash render_todo.sh $f; bash fin.sh $f; done   # videos finales y livianos en out/
SIN_TEXTO=1 python3 render.py movil still 75; SIN_TEXTO=1 python3 render.py pc still 75
python3 portada.py st/movil_75.00.jpg st/pc_75.00.jpg                # portadas y miniaturas
```

**Nunca subas la clave a GitHub.**

## Para cambiarlo

- **Guion y voz:** `guion.json`. Si cambias palabras, revisa los `V('frase','palabra')` de `escena.js` y los `w(...)` de `audio.py`.
- **Personajes y poses:** `base.js` (`per`, `pose`). **Local, calle y luces:** `salon.js`.
- **Cámara:** lista `TO`. **Títulos:** `TI`. **Acción de cada toma:** `acto()`. **Celular y tarjeta:** `PAN` y `dT`. **Luz triste o alegre:** `animo()`.
- `gancho.jpg` es el cuadro del segundo 1: sale en el celular de Rosa. Repítelo si cambias el inicio.
