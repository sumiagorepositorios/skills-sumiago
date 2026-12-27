---
name: dia-68
description: Crea el video del Día 69 de Tareas Diarias de Sumiago, "Un buen video es una montaña rusa", con voz de Fish Audio, subtítulos palabra por palabra, escenas animadas, música y logo final, en móvil 9:16 y PC 16:9 (unos 51 s). Úsala para hacerlo, rehacerlo o adaptar su guion a otro tema.
---

# Día 69 — Un buen video es una montaña rusa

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

1. ¿Por qué hay videos que la gente ve hasta el final, y otros que deja a la mitad?
2. Porque un buen video se arma como una montaña rusa, con ocho piezas, siempre en el mismo orden.
3. Pieza uno, el gancho: una frase que los frena mientras pasan el dedo.
4. Pieza dos, la promesa: les dices qué se llevan si se quedan.
5. Pieza tres, la subida: les das algo útil que no sabían.
6. Pieza cuatro, el bucle: abres una pregunta y no la respondes todavía. Como esta: ¿por qué sigues viendo este video?
7. Cinco, seis y siete: repites. Otro dato, otro bucle, y el último dato.
8. Y pieza ocho, el freno: les dices cuál es el siguiente paso.
9. Ya sabes por qué sigues aquí: porque este video está hecho con las mismas ocho piezas.
10. ¿Quieres crear videos que enganchen así? Comenta Sumiago, y te envío el enlace.

## Para cambiarlo

Todo está en `guion.json`: `lineas` es lo que dice la voz y `escenas` lo que se ve en cada frase.

- `en`: cuándo entra cada pieza, en segundos o con una palabra de la frase.
- `tema`: `rojo`, `claro`, `verde` o `vino`.
- Piezas (`k`): titulo, emoji, pill, imagen, tarjetas, lista, celular, contador, barras, curva, red, gente, duelo, montana, chat, calendario, tocar, comentario, logo. Se dibujan en `motor.js`.
- Las cifras de los gráficos son ilustrativas. No prometas ganancias.
