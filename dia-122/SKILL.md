---
name: dia-122
description: Crea el video del Día 122 de Tareas Diarias de Sumiago, "8 restaurantes sin cocinar nada" (arrendar un terreno de 20 x 20 m, poner ocho locales de comida y alquilarlos), con la vaca Pancha y Beto, maqueta 3D de caricatura, voz de Fish Audio, 1:06 en bucle, en móvil 9:16 y PC 16:9. Cierra invitando a subir la hoja de vida en Empléate con Sumiago y a publicar los locales en el Marketplace. Úsala para hacerlo, rehacerlo o crear otro video 3D de plazas de comida, locales o negocios de alquiler.
---

# Día 122 — 8 restaurantes sin cocinar nada

Animación 3D hecha con código (three.js). Personajes propios: la vaca Pancha y Beto. No sale la mascota.

Escenas (una por frase de `guion.json`): plaza de noche y Pancha descansando · terreno de 20 x 20 m · restaurante gigante tachado, ocho locales, mesas y luces · seis comidas · la llave · dale like · cuentas · lista antes de invertir · hoja de vida en Empléate con Sumiago · locales en el Marketplace · "Ahora dime…", que pega con la primera frase.

Cuentas del ejemplo: renta $15.000, ocho locales a $5.000 = $40.000 de ingreso bruto, $25.000 antes de otros gastos (pesos mexicanos). Es un ejemplo, no una ganancia asegurada. Antes de alquilar los locales hace falta que el dueño del terreno permita subarrendar.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio). Poppins y Archivo Black tienen licencia OFL; three.js, MIT.

## Pasos

Requiere Python 3.10+, Node 18+, FFmpeg, `pip install playwright numpy scipy pillow requests` y `playwright install chromium`. Si ya tienes Chrome: `export CHROME=/ruta/a/chrome`.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo && mkdir st out
npm init -y && npm i three@0.170 esbuild
export FISH_API_KEY=tu_clave
python3 voz.py                              # voz/: audio + tiempo de cada palabra
python3 tl.py                               # tl.json y voz.wav (66 s)
bash armar.sh                               # i.html
python3 render.py movil still 1,6,14,24,45  # cuadros de prueba en st/ (también: pc)
python3 audio.py                            # mix.wav: voz + música + efectos
for f in movil pc; do bash render_todo.sh $f; ffmpeg -y -i mudo_$f.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af "volume=1.8dB,aresample=176400,alimiter=limit=.8:level=0,aresample=44100" -t 66 -movflags +faststart out/dia-122-$f.mp4; done
python3 portada.py                          # portadas y miniatura
```

**Nunca subas la clave a GitHub.**

## Para cambiarlo

- **Guion y voz:** `guion.json`. Si cambias palabras, revisa los `w('frase','palabra')` de `escena.js` y `audio.py`.
- **Locales y comidas:** `LOC` y `COM` en `plaza.js`. **Precios y rótulos:** `hud()` y `ROT` en `escena.js`.
- **Cámara:** lista `TOM`. **Día y noche:** `noche(t)`.
