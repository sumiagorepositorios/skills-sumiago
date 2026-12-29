---
name: dia-125
description: Crea el video del Día 125 de Tareas Diarias de Sumiago, "Mismo inicio, otro final" (dos mineros, uno gasta todo y otro reinvierte, comparados con dos emprendedores de Sumiago, uno distraído en redes y otro enfocado), animación 3D en pantalla dividida, voz de Fish Audio, 1:04, en móvil 9:16 y PC 16:9, con final que pega con el inicio. Úsala para hacerlo, rehacerlo o crear otro video 3D de comparación lado a lado.
---

# Día 125 — Mismo inicio, otro final

Animación 3D hecha con código (three.js). Personajes propios: el del casco amarillo (izquierda) y el del casco azul (derecha); en la segunda parte son los mismos con gorra. No sale la mascota.

Escenas (una por frase de `guion.json`): dos mineros pican · una semana: banquete / primera máquina · un mes: más fiesta / produce el doble · un año: vuelve a cero / mina entera · dos emprendedores empiezan en Sumiago · dale like · el distraído deja la laptop por el celular · el enfocado publica, aprende y responde · un mes · un año · enlace del perfil y regreso a la mina.

La última frase termina en "la historia de estos" y el video vuelve a empezar con "Dos mineros…". La nota "Historia ilustrativa. Los resultados dependen de cada persona." no se quita.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio). Poppins y Archivo Black tienen licencia OFL; three.js, MIT.

## Pasos

Requiere Python 3.10+, Node 18+, FFmpeg, la fuente Noto Color Emoji, `pip install playwright numpy scipy pillow requests fonttools brotli` y `playwright install chromium`. Si ya tienes Chrome: `export CHROME=/ruta/a/chrome`.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo && mkdir st out
npm init -y && npm i three@0.170 esbuild
export FISH_API_KEY=tu_clave
python3 voz.py                               # voz/: audio + tiempo de cada palabra
python3 tl.py                                # tl.json y voz.wav (64 s)
bash armar.sh                                # i.html
python3 render.py movil still 1,8,18,27,40   # cuadros de prueba en st/ (también: pc)
python3 audio.py                             # mix.wav: voz + música + efectos
for f in movil pc; do bash render_todo.sh $f; bash fin.sh $f; done   # videos finales y livianos en out/
SIN_TEXTO=1 python3 render.py movil still 17.24; SIN_TEXTO=1 python3 render.py pc still 17.24
python3 portada.py st/movil_17.24.jpg st/pc_17.24.jpg                # portadas y miniaturas
```

**Nunca subas la clave a GitHub.**

## Para cambiarlo

- **Guion y voz:** `guion.json`. Si cambias palabras, revisa los `V('frase','palabra')` de `escena.js` y los `w(...)` de `audio.py`.
- **Personajes:** `hombre.js` (`hombre`, `posar`). **Mina y máquinas:** `mina.js`. **Cuartos y muebles:** `cuarto.js`.
- **Ancho de cada lado en cada momento:** lista `SP`. **Títulos de tiempo:** `ROT`. **Letreros y tarjetas:** `extras()`. **Acción:** `escL`, `escR`, `escI`, `escD`. **Cámara:** `CAMS`.
