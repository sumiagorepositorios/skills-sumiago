---
name: tutorial-prospectos
description: Crea el video tutorial de Mis Prospectos de Sumiago (sumiago.com/app/prospectos.php): cómo el enlace de la Landing VSL y los túneles llenan el CRM, aviso de Telegram, WhatsApp, arrastrar tarjetas, referidos automáticos, notas y "Para hoy", en 9:16 y 16:9. Úsala cuando pidan hacer, rehacer o adaptar este tutorial o uno parecido para otra sección.
---

# Tutorial — Mis Prospectos (CRM)

Video de unos 65 s, 1080x1920 a 30 fps, con pantallas dibujadas con código (cairo) que imitan Sumiago sobre un fondo oscuro con luz roja. Subtítulos arriba, palabra por palabra, con la palabra clave en recuadro rojo. Voz "narrador educativo sumiago".

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+ y FFmpeg en el PATH. Paquetes: `pip install pycairo numpy pillow`. Fuente **Inter** instalada.
- Tu clave de Fish Audio en `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.**

## Archivos

- `guion.txt`: 13 líneas, una por escena (guion aprobado).
- `scripts/voz.py`, `scripts/timing.py`, `scripts/eventos.py`, `scripts/motor.py`, `scripts/sonido.py`: voz, tiempos, eventos por palabra, motor y sonido (iguales a los de otros días).
- `scripts/render.py`: piezas de interfaz (tarjeta de prospecto, columna, teléfono, Landing VSL con formulario, panel Mis Landing Page, aviso, chat de WhatsApp, editor de nota) y las 13 escenas.
- `scripts/render16.py`: versión de computadora diseñada en horizontal (1920x1080): a la izquierda "PASO n DE 13", el título de la explicación, subtítulos grandes y barra de progreso; a la derecha la demostración (las mismas escenas, a escala). `python render16.py test 3 20` saca `test16_*.jpg`.
- `scripts/audio.py`: música lofi suave y efectos (clics al escribir, toques, aviso). Crea `mix.wav`.

## Pasos

```
set FISH_API_KEY=tu_clave            (Linux/Mac: export FISH_API_KEY=tu_clave)
python ruta/tutorial-prospectos/scripts/voz.py
python ruta/tutorial-prospectos/scripts/audio.py
python ruta/tutorial-prospectos/scripts/render.py test 3 9 15 20 26 32 36 40 43 46 52 58 63
python ruta/tutorial-prospectos/scripts/render.py total
python ruta/tutorial-prospectos/scripts/render.py seg 0 MITAD a.mp4
python ruta/tutorial-prospectos/scripts/render.py seg MITAD N b.mp4
(echo file 'a.mp4' & echo file 'b.mp4') > cc.txt
ffmpeg -y -f concat -i cc.txt -c copy v.mp4
ffmpeg -y -i v.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart prospectos-9x16.mp4
python ruta/tutorial-prospectos/scripts/render16.py seg 0 MITAD h1.mp4
python ruta/tutorial-prospectos/scripts/render16.py seg MITAD N h2.mp4
(echo file 'h1.mp4' & echo file 'h2.mp4') > hc.txt
ffmpeg -y -f concat -i hc.txt -c copy hv.mp4
ffmpeg -y -i hv.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart prospectos-16x9.mp4
ffmpeg -y -ss 25.8 -i prospectos-9x16.mp4 -frames:v 1 -vf scale=540:960 prospectos-9x16.jpg
ffmpeg -y -ss 25.8 -i prospectos-16x9.mp4 -frames:v 1 -vf scale=960:540 prospectos-16x9.jpg
```

En el sitio, los cuatro archivos van en `sumiago/assets/tutoriales/` y el botón **Tutorial** de `sumiago/app/prospectos.php` abre el de 9:16 en celular (pantalla angosta o vertical) y el de 16:9 en computadora. Si cambias el video, sube el número `?v=` (va en 2) en `prTutorial()` para que no salga el viejo guardado en caché.

## Escenas

| # | Frase | En pantalla |
|---|-------|-------------|
| 0 | ¿Cómo llegan tus prospectos a tu CRM…? | Título "PROSPECTOS" y un mini tablero donde caen tarjetas; reloj "1 min". |
| 1 | Entra a tu Dashboard… Landing VSL… tu usuario. | Panel con menú (Dashboard en rojo) y Mis Landing Page; el cursor copia la Landing VSL; enlace con "tuusuario" subrayado. |
| 2 | Compártelo en tus redes, estados o WhatsApp. | El enlace se reparte a Redes, Estados y WhatsApp. |
| 3 | La persona abre tu enlace y mira el video. | Celular con la Landing VSL; toque y barra del video que avanza. |
| 4 | Al terminar… formulario: nombre, correo y WhatsApp. | Sube el formulario "¡Espera! Te tenemos un regalo", se escriben los datos y se toca "Quiero mi día gratis". |
| 5 | …cae en Mis Prospectos, columna Nuevo, etiqueta, nota y seguimiento. | La tarjeta cae en NUEVO; luego en grande se resaltan "Landing VSL", la nota con el correo y "Seguimiento: hoy". |
| 6 | Si conectaste Telegram… aviso al celular. | Pantalla bloqueada con el aviso "¡Nuevo prospecto desde tu Landing VSL!". |
| 7 | Lo mismo pasa con los formularios de tus túneles en Tunnels. | Formulario de un túnel que se envía y la tarjeta "Tunnels" entra en NUEVO. |
| 8 | Toca el botón de WhatsApp… el mensaje ya va escrito… | Toque al botón negro y chat con "Hola María…" (el nombre resaltado). |
| 9 | Arrastra la tarjeta… En el celular, usa el menú. | El cursor arrastra la tarjeta a Contactado e Interesado; luego en el celular se elige "Interesado" en el menú. |
| 10 | Tus referidos aparecen solos… Registrado… Activó membresía. | Columnas Registrado y Activó membresía; entran referidos y uno pasa a la columna negra con confeti. |
| 11 | Usa Nota… próximo seguimiento… "Para hoy". | Ventana "Editar prospecto" con nota y fecha; luego "Para hoy (1)" y la tarjeta con su seguimiento. |
| 12 | Así ningún prospecto se te queda sin respuesta. | Tablero con tarjetas, logo de Sumiago y "Nadie sin respuesta". |
