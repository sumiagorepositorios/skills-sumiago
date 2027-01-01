---
name: dia-129
description: Crea el video del Día 129 de Tareas Diarias de Sumiago, "Lo decreto desde hoy", motivación de enero 2027 con personajes 3D de caricatura (12 uvas, maleta, rueda de hámster, metas, miedos, decreto, 3 tips y Sumiago), voz de Fish Audio, música y efectos propios, 1:10 en bucle, en móvil 9:16 y PC 16:9. Úsala para hacerlo, rehacerlo o crear otro video motivacional con personajes que cambian de cara, ropa y escena en cada frase.
---

# Día 129 — ¡Lo decreto desde hoy!

Animación 3D hecha con código (three.js), con personajes propios de borde negro y caras que cambian. No sale la mascota.

Escenas (una por frase de `guion.json`): cae el 2027 · 12 uvas con contador · maleta hasta la esquina · rueda de hámster · "la cambias tú" · metas · personas que suman y multiplican · pensar, caminar y vestirse · el monstruo de los miedos · hoy decreto · comenta "Lo decreto desde hoy" · 3 tips · Sumiago · enlace y membresías · "puedes hacer hoy, porque…", que pega con la primera frase.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio). Poppins y Archivo Black tienen licencia OFL; three.js, MIT.

## Pasos

Requiere Python 3.10+, Node 18+, FFmpeg, `pip install playwright numpy scipy requests` y `playwright install chromium`. Si ya tienes Chrome: `export CHROME=/ruta/a/chrome`.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo && mkdir st voz
npm init -y && npm i three@0.170 esbuild topojson-client d3-geo world-atlas
export FISH_API_KEY=tu_clave
python3 voz.py                                # voz/: audio + tiempo de cada palabra
python3 tl.py                                 # tl.json y voz.wav (70 s)
bash armar.sh                                 # i.html
python3 render.py movil still 1,8,18,29,46,58 # cuadros de prueba en st/ (también: pc)
python3 audio.py                              # mix.wav: voz + música + efectos
for f in movil pc; do python3 render.py $f video 0 1050; python3 render.py $f video 1050 2100; bash fin.sh $f Lo-Decreto-$f; done
python3 portada.py                            # miniaturas vertical y horizontal
```

**Nunca subas la clave a GitHub.** La voz es del catálogo de Fish; cámbiala en `voces` de `guion.json`.

## Para cambiarlo

- **Guion y voz:** `guion.json`. Si cambias palabras, revisa los `w('frase','palabra')` de `escena.js` y `audio.py`.
- **Personajes:** `hum({...})` (piel, pelo, ropa, traje, capa). **Poses y caras:** `P(personaje,{f:'feliz',bi:[adelante,afuera],...})`; caras: triste, normal, feliz, wow, deci, miedo, come.
- **Escenas y cámara:** `estado()`. **Titulares:** `hud()`. **Colores:** `PAL`.
