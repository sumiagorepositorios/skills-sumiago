---
name: dia-126
description: Crea el video del Día 126 de Tareas Diarias de Sumiago, "¿Quieres un 2027 próspero? Haz estas 5 cosas", en 3D con números gigantes, fuegos artificiales, recortes de en vivos con datos tapados, voz de hombre de Fish Audio, música y efectos propios, 1:08 en bucle, en móvil 9:16 y PC 16:9. Úsala para hacerlo, rehacerlo o crear otro video de lista de pasos con cierre al enlace del perfil.
---

# Día 126 — 2027 próspero: 5 cosas

Animación 3D hecha con código (three.js), con personajes propios. No sale la mascota.

Escenas (una por frase de `guion.json`): 2027 con fuegos · 5 cosas · atención · "no es nada de esto" con cuatro teléfonos en vivo tachados · 1 abre tu cuenta · 2 membresías · 3 cuatro redes, Tareas Diarias y regalo · 4 dropshipping y comisiones · 5 herramientas, portada y tarjeta NFC · local cerrado que abre · enlace del perfil · puente de la disciplina (frase de Jim Rohn, *The Treasury of Quotes*) · "Y ahora dime…", que pega con la primera frase.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio). Poppins y Archivo Black tienen licencia OFL; three.js, MIT.

## Pasos

Requiere Python 3.10+, Node 18+, FFmpeg, `pip install playwright numpy scipy pillow requests opencv-python` y `playwright install chromium`. Si ya tienes Chrome: `export CHROME=/ruta/a/chrome`.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo && mkdir st out voz fr
npm init -y && npm i three@0.170 esbuild
export FISH_API_KEY=tu_clave
python3 voz.py                                # voz/: audio + tiempo de cada palabra
python3 tl.py                                 # tl.json y voz.wav (68 s)
python3 clips.py                              # opcional: recortes en fr/ (ver abajo)
bash armar.sh                                 # i.html
python3 render.py movil still 1,9.6,22,40,52  # cuadros de prueba en st/ (también: pc)
python3 audio.py                              # mix.wav: voz + música + efectos
for f in movil pc; do python3 render.py $f video 0 1020; python3 render.py $f video 1020 2040; bash fin.sh $f 2027-$f; done
python3 portada.py                            # miniaturas vertical y horizontal
```

**Nunca subas la clave a GitHub.**

## Recortes de en vivos

No vienen en la skill porque muestran a otras personas. Usa los tuyos: cambia rutas, segundos y cajas en `clips.py`, que tapa rostros, nombres, chat y teléfonos. Revisa cuadro por cuadro que no se reconozca a nadie. Sin recortes, los teléfonos salen en gris con "EN VIVO".

## Para cambiarlo

- **Guion y voz:** `guion.json`. Si cambias palabras, revisa los `w('frase','palabra')` de `escena.js` y `audio.py`.
- **Escenas y cámara:** `estado()`. **Titulares:** `hud()`. **Colores:** `PAL`. **Pantallas del teléfono:** `pantalla()`.
