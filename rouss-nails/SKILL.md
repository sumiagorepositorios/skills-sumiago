---
name: rouss-nails
description: Crea el video de socio "Rouss Nails: donde cada corte es arte" (9:16, ~30 s, fotos y videos reales de la barbería, títulos dorados, subtítulos, tarjeta "¿Quieres una portada así?" y cierre de Sumiago, voz de Fish Audio). Úsala para hacer, rehacer o adaptar este video para otra barbería, salón de uñas, spa o negocio local con su Portada de Sumiago.
---

# Video de socio "Rouss Nails"

Video vertical 9:16 (1080x1920, 30 fps, unos 30 s) para Rouss Nails Barber Studio (San Mateo). Cada escena usa una foto o un clip real del negocio con zoom lento, un título en dos tonos (blanco y dorado) que entra suave y subtítulos grandes sincronizados con la voz. Al final muestra la tarjeta de su Portada de Sumiago con "¿QUIERES UNA PORTADA ASÍ?" y su enlace, y cierra con la publicidad de Sumiago ("sumiago.com · La red social internacional para impulsar tu negocio · Mira la portada de…").

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+ y FFmpeg en el PATH.
- Paquetes: `pip install pillow numpy`
- Las fuentes vienen en `fonts/` (licencia OFL) y el logo de Sumiago en `assets/`.
- Las fotos y videos del negocio en `material/` (ver `material/LEEME.md`).
- Tu clave de Fish Audio en la variable `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.**

## Pasos

Trabaja en una carpeta vacía (por ejemplo `trabajo/`) y ejecuta los scripts desde ahí.

1. **Ajusta `config.json`:** nombre del negocio, enlace de su portada (`sumiago.com/@Negocio`), color de los títulos y, por cada escena, el archivo de `material/`, el título (3 líneas: pequeña, grande blanca, grande dorada; deja `[]` para sin título) y la frase que dice la voz. La última escena (`"tipo": "portada"`) muestra la tarjeta de la portada.
2. **Voz:**
   ```
   set FISH_API_KEY=tu_clave
   python ruta/rouss-nails/scripts/voz.py
   ```
   Usa la voz del config (`3f45a7fd7a614655a61eb7027b955783`) con el modelo gratis `s2.1-pro-free`. Deja `vo/00.wav`, `vo/01.wav`…; si una frase falla, vuelve a correrlo y solo genera las que faltan.
3. **Prueba (opcional):** `python ruta/rouss-nails/scripts/armar.py prueba` guarda `prueba.jpg` con un cuadro de cada escena.
4. **Video completo:** `python ruta/rouss-nails/scripts/armar.py`. Cada escena dura lo que su frase (mínimo 2,6 s), con fundidos entre escenas y música suave que baja cuando habla la voz. Sale en `out/rouss-nails.mp4`.

## Para otro negocio

- Cambia el material y `config.json` (nombre, portada, frases, títulos). El campo `nombre` define el archivo de salida.
- Si el título no cabe, acorta la línea grande (máximo ~16 letras).
- Para otro color de títulos cambia `"color"` (RGB).
