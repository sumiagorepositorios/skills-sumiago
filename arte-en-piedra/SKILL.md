---
name: arte-en-piedra
description: Crea el video de socio "Arte en Piedra: somos fabricantes" (9:16, 65 s, fotos y videos reales del cliente, voz de Fish Audio y cierre de Sumiago). Úsala cuando pidan hacer, rehacer o adaptar este video, o un video de venta para otro fabricante con sus propias fotos y videos.
---

# Video de socio "Arte en Piedra: somos fabricantes"

Video vertical 9:16 (1080x1920, 30 fps, unos 65 s) para Arte en Piedra, fabricantes de piedra decorativa (WhatsApp +57 311 750 8997). Vende con el material real del cliente: pared lisa que se vuelve piedra, fachada, bodega llena ("inventario listo"), la piedra Ekos en mano (la más vendida, en dark, beige y gris), Listón beige, Quebracho café e Irregular Rock, los espacios (fachadas, baños, cocinas, barras y muros de jardín), colores a gusto (con "*Aplican términos y condiciones"), "32 piezas = 1 m²", "El lujo también está en las paredes" y el botón de WhatsApp. Cierra con la publicidad de Sumiago.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+ y FFmpeg en el PATH.
- Paquetes: `pip install pillow numpy`
- Las fuentes vienen en `fonts/` (licencia OFL) y el logo de Sumiago en `assets/`.
- Las fotos y los 3 videos del cliente vienen en `material/`.
- Tu clave de Fish Audio en la variable `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.**

## Pasos

Trabaja en una carpeta vacía (por ejemplo `trabajo/`) y ejecuta los scripts desde ahí.

1. **Voz.** Lee `guion.txt` (11 líneas: 10 del video y la última del cierre de Sumiago):
   ```
   set FISH_API_KEY=tu_clave
   python ruta/arte-en-piedra/scripts/voz.py
   ```
   Usa la voz `8730dce743254904a745d6e134e18c6b` con el modelo gratis `s2.1-pro-free`. Si una línea falla, espera unos segundos y vuelve a correrlo. Deja `vo/00.wav` a `vo/10.wav`.
2. **Prueba de cuadros (opcional).** `python ruta/arte-en-piedra/scripts/escenas.py preview 0@3.6 3@6 6@3` guarda `prueba.jpg` con esos momentos (escena@segundo).
3. **Video completo.** `python ruta/arte-en-piedra/scripts/armar.py` renderiza las 10 escenas, la música, el cierre de Sumiago y mezcla la voz. Sale en `out/arte-en-piedra.mp4`.

## Para otro fabricante

- Cambia las fotos y videos de `material/` (mismos nombres) y el guion.
- Si una frase dura más que su escena, `armar.py` avisa: alarga esa duración en `DURS` de `escenas.py` y de `musica.py`.
- Los textos de pantalla, el logo del cliente (se recorta de `linea-productos.jpg`) y el WhatsApp están en las funciones `s1` a `s10` de `escenas.py`.
