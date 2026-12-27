---
name: dia-71
description: Crea el video del Día 72 de Tareas Diarias de Sumiago, "La historia detrás de Sumiago", con voz de Fish Audio, subtítulos palabra por palabra, escenas animadas, música y logo final, en móvil 9:16 y PC 16:9 (unos 88 s). Úsala para hacerlo, rehacerlo o adaptar su guion a otro tema.
---

# Día 72 — La historia detrás de Sumiago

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

1. Un venezolano creó una de las redes sociales de negocios más grandes del mundo, casi sin pagar publicidad.
2. El venezolano David Torres usó una red social durante quince años, y en dos mil veintiséis se la cerraron, por publicar anuncios de su negocio y sus emprendimientos.
3. Abrió otra cuenta, y le pasó lo mismo: se la volvieron a cerrar al publicar.
4. Ahí vio la oportunidad: crear una red social de negocios que la gente no odiara.
5. En dos mil veintiséis fundó Sumiago punto com.
6. Su primer producto fue una portada de negocio digital, que se maneja toda desde el celular.
7. Y en un mundo lleno de colores, creó la red social de negocio roja, blanca, negra y gris.
8. Pero lo más interesante es cómo creció.
9. Según sus datos de dos mil veintiséis, entre el ochenta y el noventa por ciento de sus usuarios llegaron solos, recomendados por otros usuarios, sin publicidad pagada.
10. Conseguir cada usuario le costaba cero dólares.
11. Hoy, Sumiago tiene miles de usuarios en muy poco tiempo.
12. Y su marca es tan clara que hasta tiene personajes, Sumiago y Sumiaga, creados con inteligencia artificial. Y los usuarios hacen sus propios videos con ellos.
13. O sea, su mejor publicidad son sus usuarios. Cuando tu producto resuelve algo que la gente odia, ellos hacen el marketing por ti.
14. Envíale esto a ese amigo que está emprendiendo. Y cuéntame en comentarios: ¿tú ya tienes tu portada de negocios en Sumiago?
15. Sígueme, para más contenido como este.

## Para cambiarlo

Todo está en `guion.json`: `lineas` es lo que dice la voz y `escenas` lo que se ve en cada frase.

- `en`: cuándo entra cada pieza, en segundos o con una palabra de la frase.
- `tema`: `rojo`, `claro`, `verde` o `vino`.
- Piezas (`k`): titulo, emoji, pill, imagen, tarjetas, lista, celular, contador, barras, curva, red, gente, duelo, montana, chat, calendario, tocar, comentario, logo. Se dibujan en `motor.js`.
- Las cifras de los gráficos son ilustrativas. No prometas ganancias.
