---
name: dia-70
description: Crea el video del Día 71 de Tareas Diarias de Sumiago, "Misma oportunidad, dos mentes", con voz de Fish Audio, subtítulos palabra por palabra, escenas animadas, música y logo final, en móvil 9:16 y PC 16:9 (unos 67 s). Úsala para hacerlo, rehacerlo o adaptar su guion a otro tema.
---

# Día 71 — Misma oportunidad, dos mentes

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

1. Dos personas descubren Sumiago. La misma oportunidad.
2. La mente pobre dice: eso no funciona. Y sigue igual.
3. La mente millonaria hace justo lo contrario: se registra gratis, y empieza a usar todas las herramientas.
4. Uno, Gana con Marketing: aprende a vender por internet, paso a paso.
5. Dos, Videos Virales: crea videos con inteligencia artificial que enganchan.
6. Tres, Marketplace: publica lo que vendes, y llega a compradores de tu país.
7. Cuatro, Clasificados: anuncia tu negocio, y mira tus visitas y clics.
8. Cinco, Mi Portada: tu página de negocio, lista para compartir.
9. Seis, Tareas Diarias: un video nuevo cada día, para crecer en redes.
10. Siete, Empléate Ya: encuentra trabajo, o consigue clientes.
11. Ocho, Mi Red y Rango: invita, sube de rango, y gana tu sueldo mensual.
12. Mientras la mente pobre sigue esperando, la mente millonaria ya está construyendo.
13. ¿Tú cuál de los dos eres?
14. ¿Qué esperas? Escribe Sumiago, y te envío el enlace para que te registres gratis.

## Para cambiarlo

Todo está en `guion.json`: `lineas` es lo que dice la voz y `escenas` lo que se ve en cada frase.

- `en`: cuándo entra cada pieza, en segundos o con una palabra de la frase.
- `tema`: `rojo`, `claro`, `verde` o `vino`.
- Piezas (`k`): titulo, emoji, pill, imagen, tarjetas, lista, celular, contador, barras, curva, red, gente, duelo, montana, chat, calendario, tocar, comentario, logo. Se dibujan en `motor.js`.
- Las cifras de los gráficos son ilustrativas. No prometas ganancias.
