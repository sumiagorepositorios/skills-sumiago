---
name: dia-110
description: Crea el video del Día 110 de Tareas Diarias de Sumiago, "Un ejército para vender tu inmueble" (vender solo contra vender con el dropshipping del Marketplace). Animación 3D tipo maqueta con fondos de colores por escenario, voz de Fish Audio, 64 s, en móvil 9:16 y PC 16:9. Úsala para hacerlo, rehacerlo o crear otro video 3D del Marketplace (inmuebles, carros, motos, electrodomésticos).
---

# Día 110 — Un ejército para vender tu inmueble

Animación 3D hecha con código (three.js): maquetas, muñecos, celulares gigantes y cámara en movimiento continuo. Subtítulos palabra por palabra y un rótulo rojo por idea.

Historia (cada línea es una frase de `guion.json`):
1. Gancho: "¿Tu casa lleva meses en venta? Quizás no es el precio. ¡Es que la estás vendiendo tú solo!"
2. Casa, apartamento, terreno, finca, penthouse y granja se transforman; solo llegas a tus contactos.
3. Un ejército de personas comparte el inmueble. "Quédate, que al final te digo cómo publicarlo gratis."
4. Pablo sueña con una zona mejor.
5. Publica en la página del logo azul y en la del amarillo: dos meses y nadie lo ayuda.
6. Una noche ve un video de Sumiago y publica allí.
7. Activa el dropshipping: del 3% al 10%.
8. La comparten de celular en celular.
9. En menos de un mes, ¡vendida!
10. Comenta Sumiago o entra al enlace del perfil y publica gratis.
11. También carro, moto o nevera. Dale like.

Reglas: fondos de colores vivos, nunca negros; no se muestra el número del día; no se usan logos de otras marcas; la historia de Pablo lleva "Historia de ejemplo"; no se promete un tiempo de venta.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio). Poppins tiene licencia OFL; three.js, MIT.

## Pasos

Requiere Python 3.10+, Node 18+, FFmpeg, `pip install playwright numpy scipy pillow` y `playwright install chromium`.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo
npm init -y && npm i three@0.170 esbuild
export FISH_API_KEY=tu_clave
python3 voz.py                       # voz de cada frase + tiempo de cada palabra
python3 tl.py                        # tl.json: reparte las pausas para llegar a 64 s
bash armar.sh                        # i.html
python3 render.py movil 1 still 1,13.4,47.7     # cuadros de prueba (también: pc)
python3 audio.py                     # mix.wav: voz + música + efectos
python3 render.py movil 1 full 0 1920
python3 render.py pc 1 full 0 1920
for f in movil pc; do ffmpeg -y -i seg_${f}_00000.mp4 -i mix.wav -map 0:v -map 1:a -c:v libx264 -crf 22 -pix_fmt yuv420p -c:a aac -b:a 192k -af loudnorm=I=-14:TP=-1.2 -ar 44100 -t 64 -movflags +faststart dia-110-$f.mp4; done
SIN_TEXTO=1 python3 render.py movil 1 still 13.6 && SIN_TEXTO=1 python3 render.py pc 1 still 13.6 && python3 portada.py   # v.jpg (9:16) y h.jpg (16:9)
```

Si Playwright no encuentra el navegador: `export CHROME=/ruta/a/google-chrome`.

**Nunca subas la clave a GitHub.**

## Para cambiarlo

- **Guion:** `guion.json`. Si cambias palabras, revisa en `escena.js` y `audio.py` los `at(frase, 'palabra')`: esa palabra dispara cada animación o efecto. `tl.py` corrige a mano dos palabras de las frases 7 y 10 (líneas `i==6` e `i==9`).
- **Voz:** `reference_id` en `voz.py`.
- **Fondos:** lista `BG` de `escena.js` (inicio, color del centro, color del borde).
- **Rótulos rojos:** lista `LB`. **Palabras resaltadas:** `KEY`.
- **Cámara:** lista `K` (segundo, giro, altura, distancia, punto al que mira).
- **Objetos:** `casa()`, `apto()`, `finca()`, `pent()`, `granja()`, `mansion()`, `car()`, `moto()`, `nevera()`, `person({...})`; `add(objeto, entra, sale)` los pone en escena.
- **Portadas:** textos en `portada.py`.
