---
name: neondtf-pixeles-dtf
description: Crea el video de socio "NeonDTF: ¿cuántos píxeles necesita tu diseño?" (9:16 tutorial con la fórmula cm ÷ 2,54 × 300, tabla de tamaños y la solución de NeonDTF para logos pequeños, voz de Fish Audio y cierre de Sumiago). Úsala cuando pidan hacer, rehacer o adaptar este video, o un tutorial con fórmula para otro socio.
---

# Video de socio "NeonDTF: ¿cuántos píxeles necesita tu diseño?"

Video vertical 9:16 (1080x1920, 30 fps, unos 63 s con el cierre) para Neon Estudio DTF (neondtf.store). Es un tutorial que enseña algo útil y luego vende: la regla de 300 DPI, la fórmula **cm ÷ 2,54 × 300 = píxeles**, los tamaños comunes (bolsillo 9 cm ≈ 1.060 px, pecho 28 cm ≈ 3.300 px, espalda 35 cm ≈ 4.130 px) y qué pasa cuando el cliente manda un logo de 500 px. Termina con NeonDTF como solución (vectorizar o mejorar imagen), invita a guardar la fórmula y cierra con la publicidad de Sumiago.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+ y FFmpeg en el PATH.
- Paquetes: `pip install pillow numpy`
- Las fuentes vienen en `fonts/` (Inter Display Black, Poppins Bold y Medium, licencia OFL).
- El logo de Sumiago con fondo blanco viene en `assets/logo-sumiago-fondo-blanco.png`.
- Tu clave de Fish Audio en la variable `FISH_API_KEY`. **Nunca la escribas en los archivos ni la subas a GitHub.**

## Pasos

Trabaja en una carpeta vacía (por ejemplo `trabajo/`) y ejecuta los scripts desde ahí.

1. **Voz.** Lee `guion.txt` (10 líneas: 9 del video y la última del cierre de Sumiago):
   ```
   set FISH_API_KEY=tu_clave
   python ruta/neondtf-pixeles-dtf/scripts/voz.py
   ```
   Usa la voz `8730dce743254904a745d6e134e18c6b` con el modelo gratis `s2.1-pro-free` (con el que se hizo el video). Si tienes crédito de API puedes usar `set FISH_MODEL=s1`. Si una línea falla con 402, espera unos segundos y vuelve a correrlo. Deja `vo/00.wav` a `vo/09.wav`.

2. **Revisión rápida** antes del render completo:
   ```
   python ruta/neondtf-pixeles-dtf/scripts/escenas.py preview 0@6.0 2@5.7 3@6.3 4@7.7 5@6.0 6@7.5 7@5.5
   ```
   Abre `prueba.jpg` y revisa que la fórmula, los números y los textos no se salgan de la pantalla.

3. **Armar el video.**
   ```
   python ruta/neondtf-pixeles-dtf/scripts/armar.py
   ```
   Acelera la voz del video un 6 % (`TEMPO = 1.06` en `escenas.py`); la del cierre va normal. Sale `out/neondtf-pixeles-dtf.mp4` (sin el cierre dura 56 s).

4. **Escúchalo completo** antes de publicarlo.

## Escenas (línea del guion → lo que se ve)

| # | Dur. | Frase | En pantalla |
|---|------|-------|-------------|
| 1 | 6,3 s | ¿Sabes cuántos píxeles…? | "¿CUÁNTOS PÍXELES?", el diseño se arma con un mosaico de píxeles y "TE ENSEÑO EL TRUCO" |
| 2 | 4,0 s | La regla: 300 puntos por pulgada | Contador hasta 300, "PUNTOS POR PULGADA (300 DPI)", cuadro de una pulgada con puntos que se acerca y "1 pulgada = 2,54 cm" |
| 3 | 5,9 s | La fórmula… | Tarjeta donde aparece "cm ÷ 2,54 × 300 = PÍXELES" pieza por pieza, sincronizada con la voz |
| 4 | 6,5 s | Pecho de 28 cm ≈ 3.300 px | Camiseta con regla de 28 cm sobre el estampado, "28 ÷ 2,54 × 300" y contador "≈ 3.300 px" |
| 5 | 7,9 s | Bolsillo y espalda | Tabla de tamaños: BOLSILLO 9 cm → 1.060 px, PECHO 28 cm → 3.300 px, ESPALDA 35 cm → 4.130 px, con barras proporcionales |
| 6 | 6,2 s | El cliente manda 500 px… | Marco de 3.300 px con el logo pequeño en una esquina; al estirarlo se pixela y aparece el sello "SE PIXELA" |
| 7 | 7,7 s | Con Neon DTF… | Barrido de pixelado a nítido en la camiseta, lupa, "VECTORIZAR", "MEJORAR IMAGEN", "AL TAMAÑO QUE NECESITES" y "SIN PERDER CALIDAD" |
| 8 | 5,9 s | Guarda esta fórmula… | Ícono de guardar, tarjeta con la fórmula, contador 16 HERRAMIENTAS y "MUCHAS SON GRATIS" |
| 9 | 5,6 s | Entra hoy… | Logo, "ENTRA HOY", web y "Link en el perfil" |
| 10 | 7,0 s | ¿Quieres videos como este…? | Cierre Sumiago con logo animado y botón "sumiago.com" |

## Estilo y reglas

- Reutiliza el estilo neón de `base.py` y `base2.py`, y la camiseta y la lupa de `base4.py` (video "neondtf-3-errores").
- Los números están verificados: 9 ÷ 2,54 × 300 = 1.063; 28 ÷ 2,54 × 300 = 3.307; 35 ÷ 2,54 × 300 = 4.134 (redondeados en el video). Si cambias un tamaño, recalcula y cambia la voz y la pantalla a la vez.
- Los tiempos de cada animación usan `V(segundo_de_la_frase)`, que ya incluye el desfase de 0,15 s y la aceleración de la voz.
- Para otro socio: cambia `guion.txt`, los textos de `escenas.py` y los tiempos de `SCENES`. Conserva la última línea del guion para el cierre de Sumiago.
