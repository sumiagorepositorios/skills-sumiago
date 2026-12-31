---
name: dia-127
description: Crea el video del Día 127 de Tareas Diarias de Sumiago, "¿Otro año igual? Que 2027 no se te vaya mirando una pantalla", en 3D con muñecos con visores en una banda, reloj de arena, despertar masivo y las herramientas de Sumiago una por una, voz de Fish Audio, música y efectos propios, 1:06 en bucle, en móvil 9:16 y PC 16:9. Úsala para hacerlo, rehacerlo o crear otro video de reflexión que termina mostrando herramientas.
---

# Día 127 — ¿Otro año igual?

Animación 3D hecha con código (three.js), con muñecos propios. Los iconos de redes son genéricos: no uses logos de otras marcas. No sale la mascota.

Escenas (una por frase de `guion.json`): banda de muñecos con visor · una hora, dos horas, hijos y sueños · reloj de arena · despierta y logo · portada de negocio · Marketplace y Clasificados · dropshipping · dale like · Tareas Diarias · tarjeta NFC · Empléate Ya · embudos y Voces IA · Gana con Marketing · el mismo celular construye tu futuro · enlace del perfil · "Que en diciembre no vuelvas a decir…", que pega con la primera frase.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio). Poppins y Archivo Black tienen licencia OFL; three.js, MIT.

## Pasos

Requiere Python 3.10+, Node 18+, FFmpeg, `pip install playwright numpy scipy requests` y `playwright install chromium`. Si ya tienes Chrome: `export CHROME=/ruta/a/chrome`.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo && mkdir st voz
npm init -y && npm i three@0.170 esbuild
export FISH_API_KEY=tu_clave
python3 voz.py                                # voz/: audio + tiempo de cada palabra
python3 tl.py                                 # tl.json y voz.wav (66 s)
bash armar.sh                                 # i.html
python3 render.py movil still 1,8,18,29,46,58 # cuadros de prueba en st/ (también: pc)
python3 audio.py                              # mix.wav: voz + música + efectos
for f in movil pc; do python3 render.py $f video 0 990; python3 render.py $f video 990 1980; bash fin.sh $f Despierta-$f; done
python3 portada.py                            # miniaturas vertical y horizontal
```

**Nunca subas la clave a GitHub.** La voz es del catálogo de Fish; cámbiala en `voces` de `guion.json`.

## Para cambiarlo

- **Guion y voz:** `guion.json`. Si cambias palabras, revisa los `w('frase','palabra')` de `escena.js` y `audio.py`.
- **Escenas y cámara:** `estado()`. **Titulares:** `hud()`. **Colores:** `PAL`. **Pantallas del teléfono:** `pantalla()`.
- **Música:** `triste()` y `baile()` en `audio.py`.
