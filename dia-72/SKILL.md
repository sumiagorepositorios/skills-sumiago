---
name: dia-72
description: Crea el video del Día 73 de Tareas Diarias de Sumiago, "Mil fans verdaderos", con voz de Fish Audio, subtítulos palabra por palabra, escenas animadas, música y logo final, en móvil 9:16 y PC 16:9 (unos 60 s). Úsala para hacerlo, rehacerlo o adaptar su guion a otro tema.
---

# Día 73 — Mil fans verdaderos

Usa el mismo guion y las mismas ideas del video publicado, dibujado con animación 2D. **No es una copia cuadro por cuadro:** el código original no se guardó y esta versión se rehízo a partir del video.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio). Las tipografías tienen licencia OFL.

## Pasos

Requiere Python 3.10+, FFmpeg, `pip install playwright numpy scipy requests` y `playwright install chromium`. Si ya tienes Chrome: `export CHROME=/ruta/a/chrome`. En Windows usa `set` en vez de `export`.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo
export FISH_API_KEY=tu_clave
python3 voz.py                               # voz/: audio y tiempo de cada palabra
python3 tl.py                                # tl.json y voz.wav
python3 audio.py                             # mix.wav: voz + música + efectos
python3 render.py still movil 2 15 30        # cuadros de prueba en salida/ (también: still pc)
python3 render.py video movil dia-movil.mp4  # 1080x1920
python3 render.py video pc dia-pc.mp4        # 1920x1080
```

Mira y escucha el video completo antes de publicarlo. **Nunca subas tu clave a GitHub.**

## Guion

1. ¿Sabías que para vivir de lo que sabes, no necesitas un millón de seguidores?
2. Te bastan mil.
3. Lo calculó Kevin Kelly, uno de los fundadores de la revista Wired, y lo llamó mil fans verdaderos.
4. Un fan verdadero no solo te da like: compra todo lo que haces, y manejaría horas para verte.
5. Su cuenta: si cada uno te deja cien dólares al año, mil fans son cien mil dólares.
6. No es para hacerte millonario: es para vivir de lo que haces.
7. Y si sumas un fan nuevo al día, en menos de tres años llegas a mil.
8. Pero hay una condición: que te paguen directo a ti, sin intermediarios que se queden con casi todo.
9. Por eso, en vez de perseguir seguidores, junta a tus fans en una red social de negocios como Sumiago.
10. Ahí te conocen, se conocen entre ellos, y traen a otros.
11. No necesitas que te vea el mundo. Necesitas que mil personas no se quieran ir.
12. Si te gustaría crear tu propia comunidad en Sumiago, únete gratis a nuestra comunidad de ganadores. Comenta Sumiago.

## Para cambiarlo

Todo está en `guion.json`: `lineas` es lo que dice la voz y `escenas` lo que se ve en cada frase.

- `en`: cuándo entra cada pieza, en segundos o con una palabra de la frase.
- `tema`: `rojo`, `claro`, `verde` o `vino`.
- Piezas (`k`): titulo, emoji, pill, imagen, tarjetas, lista, celular, contador, barras, curva, red, gente, duelo, montana, chat, calendario, tocar, comentario, logo. Se dibujan en `motor.js`.
- Las cifras de los gráficos son ilustrativas. No prometas ganancias.
