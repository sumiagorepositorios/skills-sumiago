---
name: dia-66
description: Crea el video del Día 67 de Tareas Diarias de Sumiago, "El enlace que decepcionaba", con voz de Fish Audio, subtítulos palabra por palabra, escenas animadas, música y logo final, en móvil 9:16 y PC 16:9 (unos 56 s). Úsala para hacerlo, rehacerlo o adaptar su guion a otro tema.
---

# Día 67 — El enlace que decepcionaba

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

1. Oye, escucha esto.
2. Estaba en TikTok viendo videos, y de pronto me aparece un creador que enseña a ganar dinero con inteligencia artificial.
3. Me llamó la atención su video, y cómo en cada uno invitaba a entrar al link de su perfil.
4. Entré, y me desilusioné: su portada era solo una lista de enlaces.
5. Tanto trabajo en sus videos, y la gente llegaba a una página que no le hacía justicia.
6. Pero ahí estaba su botón: Contáctame por WhatsApp.
7. Y se me ocurrió una idea brillante: mostrarle las portadas profesionales de Sumiago punto com.
8. Su nombre, su foto, sus botones y sus colores, en una dirección que es solo suya.
9. Y con la versión Pro, sabría de dónde llegan sus visitas, y recibiría pedidos por WhatsApp.
10. Si tú también invitas a la gente al link de tu perfil, pregúntate: ¿qué encuentran cuando llegan?
11. Crea tu portada gratis en Sumiago punto com.
12. Entra al link de mi perfil, y empieza hoy.

## Para cambiarlo

Todo está en `guion.json`: `lineas` es lo que dice la voz y `escenas` lo que se ve en cada frase.

- `en`: cuándo entra cada pieza, en segundos o con una palabra de la frase.
- `tema`: `rojo`, `claro`, `verde` o `vino`.
- Piezas (`k`): titulo, emoji, pill, imagen, tarjetas, lista, celular, contador, barras, curva, red, gente, duelo, montana, chat, calendario, tocar, comentario, logo. Se dibujan en `motor.js`.
- Las cifras de los gráficos son ilustrativas. No prometas ganancias.
