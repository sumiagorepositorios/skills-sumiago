---
name: dia-69
description: Crea el video del Día 70 de Tareas Diarias de Sumiago, "¿Cuál es tu plan B?", con voz de Fish Audio, subtítulos palabra por palabra, escenas animadas, música y logo final, en móvil 9:16 y PC 16:9 (unos 54 s). Úsala para hacerlo, rehacerlo o adaptar su guion a otro tema.
---

# Día 70 — ¿Cuál es tu plan B?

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

1. Imagina una oficina con miles de personas trabajando en computadora.
2. Ahora imagina que la inteligencia artificial puede hacer gran parte de ese trabajo.
3. No pasa de un día para otro. Primero cambia una tarea, luego otra.
4. Y quien no aprende a usarla, se queda por fuera.
5. Mientras tanto, las máquinas trabajan sin descanso.
6. Cada año, la inteligencia artificial hace más cosas que antes solo hacían las personas.
7. Entonces, ¿cuál es tu plan B?
8. Le preguntamos a una inteligencia artificial qué hacemos los humanos.
9. Uno: aprende a darle órdenes. Quien sabe usar la IA, trabaja más rápido.
10. Dos: lo humano vale más. Cuidar, enseñar, crear confianza.
11. Y tres: la IA no te reemplaza a ti. Te reemplaza quien sí sabe usarla.
12. ¿Quieres aprender a trabajar con la IA, y no quedarte por fuera? Comenta Sumiago, y te digo cómo.

## Para cambiarlo

Todo está en `guion.json`: `lineas` es lo que dice la voz y `escenas` lo que se ve en cada frase.

- `en`: cuándo entra cada pieza, en segundos o con una palabra de la frase.
- `tema`: `rojo`, `claro`, `verde` o `vino`.
- Piezas (`k`): titulo, emoji, pill, imagen, tarjetas, lista, celular, contador, barras, curva, red, gente, duelo, montana, chat, calendario, tocar, comentario, logo. Se dibujan en `motor.js`.
- Las cifras de los gráficos son ilustrativas. No prometas ganancias.
