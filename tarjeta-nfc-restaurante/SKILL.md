---
name: tarjeta-nfc-restaurante
description: Crea el video del Día 102 de Tareas Diarias de Sumiago, "Tarjeta NFC para restaurantes", con voz de Fish Audio, subtítulos palabra por palabra, escenas animadas, música y logo final, en móvil 9:16 y PC 16:9 (unos 63 s). Úsala para hacerlo, rehacerlo o adaptar su guion a otro tema.
---

# Día 102 — Tarjeta NFC para restaurantes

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

1. ¿Tu restaurante está lleno, y tus clientes siguen esperando la carta?
2. Y mientras el mesero corre, la mesa se impacienta.
3. Cartas manchadas, precios tachados, y otra impresión cada vez que cambias un plato.
4. Ahora imagina que tu cliente solo acerca su celular.
5. Con la tarjeta NFC de Sumiago se abre tu negocio: menú con precios, y botón de WhatsApp, sin descargar nada.
6. Coloca el número de su mesa, elige los platos, y el pedido te llega organizado por WhatsApp.
7. Sirve para pedidos en la mesa, y también a domicilio.
8. Si te gusta este tipo de contenido, ¡dale like!
9. ¿Cambió un precio? Lo actualizas en tu página, y la tarjeta sigue siendo la misma.
10. ¿El celular no lee la tarjeta? También trae un código QR: lo escanea, y llega al mismo menú.
11. ¿Y cómo la consigues? Es muy fácil.
12. Tú mismo la personalizas con los datos de tu negocio, y la imprimes desde casa.
13. Una tarjeta en cada mesa, y tu carta siempre al día. Menos espera, mejor atención.
14. Si estás interesado, visita el enlace de mi perfil.

## Para cambiarlo

Todo está en `guion.json`: `lineas` es lo que dice la voz y `escenas` lo que se ve en cada frase.

- `en`: cuándo entra cada pieza, en segundos o con una palabra de la frase.
- `tema`: `rojo`, `claro`, `verde` o `vino`.
- Piezas (`k`): titulo, emoji, pill, imagen, tarjetas, lista, celular, contador, barras, curva, red, gente, duelo, montana, chat, calendario, tocar, comentario, logo. Se dibujan en `motor.js`.
- Las cifras de los gráficos son ilustrativas. No prometas ganancias.
