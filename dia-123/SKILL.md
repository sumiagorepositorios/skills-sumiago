---
name: dia-123
description: Crea el video del Día 123 de Tareas Diarias de Sumiago, "1 terreno, 3 hogares" (lote de 10 x 20 m con tu casa abajo y dos apartamentos para arrendar arriba), con la vaca Pancha y Beto, maqueta 3D que se abre por capas, voz de Fish Audio, 1:30 en bucle, en móvil 9:16 y PC 16:9. Pide like en la mitad y cierra invitando a vender con Dropshipping en Sumiago y a compartir. Úsala para hacerlo, rehacerlo o crear otro video 3D de casas con renta y distribución de espacios.
---

# Día 123 — 1 terreno, 3 hogares

Animación 3D hecha con código (three.js). Personajes propios: la vaca Pancha, su vecina y Beto. No sale la mascota.

Escenas (una por frase de `guion.json`): casa terminada y medidas · casa enorme y la inquilina en toalla por la sala · terreno en tres (5 + 10 + 5 m) · escalera a la izquierda · cochera de 5,8 m y entrada con jardín · sin techo: sala, comedor, cocina, dos cuartos, baño y patio · dale like · dos apartamentos de 43 m² en espejo · ruido y luz · tres hogares al atardecer · qué puedes vender · Dropshipping · red social · enlace del perfil · compártelo con cinco amigos · "Ah, y por cierto…", que pega con la primera frase.

Es una idea ilustrativa: retiros, altura, estructura y usos dependen de la norma de cada ciudad.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio). Poppins y Archivo Black tienen licencia OFL; three.js, MIT.

## Pasos

Requiere Python 3.10+, Node 18+, FFmpeg, `pip install playwright numpy scipy pillow requests` y `playwright install chromium`. Si ya tienes Chrome: `export CHROME=/ruta/a/chrome`.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo && mkdir st out
npm init -y && npm i three@0.170 esbuild
export FISH_API_KEY=tu_clave
python3 voz.py                               # voz/: audio + tiempo de cada palabra
python3 tl.py                                # tl.json y voz.wav (90 s)
bash armar.sh                                # i.html
python3 render.py movil still 0,9.9,22,31,46 # cuadros de prueba en st/ (también: pc)
python3 audio.py                             # mix.wav: voz + música + efectos
for f in movil pc; do bash render_todo.sh $f; bash fin.sh $f; done   # videos finales y versiones livianas en out/
python3 portada.py                           # portadas y miniatura
```

**Nunca subas la clave a GitHub.**

## Para cambiarlo

- **Guion y voz:** `guion.json`. Si cambias palabras, revisa los `w('frase','palabra')` de `escena.js` y `audio.py`.
- **Casa, muebles, escalera, cochera y patio:** `casa.js`. **Barrio y vaca:** `mundo.js`.
- **Cámara:** lista `TOM`. **Rótulos:** `ROT`. **Etiquetas y medidas:** `hud()`. **Lo que se vende:** `ITEM`.
