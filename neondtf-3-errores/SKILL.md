---
name: neondtf-3-errores
description: Crea el video de socio "NeonDTF: 3 errores que te hacen perder dinero en DTF" (9:16 educativo, camiseta con lupa que muestra cada error y su solución, voz de Fish Audio y cierre de Sumiago). Úsala cuando pidan hacer, rehacer o adaptar este video, o un video de "errores y soluciones" para otro socio.
---

# Video de socio "NeonDTF: 3 errores que te hacen perder dinero en DTF"

Video vertical 9:16 (1080x1920, 30 fps, unos 65 s con el cierre) para Neon Estudio DTF (neondtf.store). Es educativo: vende sin parecer anuncio, enseñando tres errores comunes de impresión DTF sobre una camiseta (fondo pegado, logo pixelado y degradados sin semitonos), con una lupa que acerca el problema y la solución de NeonDTF justo después. Invita a guardar el video y cierra con la publicidad de Sumiago.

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
   python ruta/neondtf-3-errores/scripts/voz.py
   ```
   Usa la voz `8730dce743254904a745d6e134e18c6b` con el modelo gratis `s2.1-pro-free` (con el que se hizo el video). Si tienes crédito de API puedes usar `set FISH_MODEL=s1`. Si una línea falla con 402, espera unos segundos y vuelve a correrlo. Deja `vo/00.wav` a `vo/09.wav`.

2. **Revisión rápida** antes del render completo:
   ```
   python ruta/neondtf-3-errores/scripts/escenas.py preview 0@5.5 1@7.2 3@5.6 5@7.0 6@4.5 7@7.5 8@6.0
   ```
   Abre `prueba.jpg` y revisa que ningún texto se salga y que la lupa muestre el detalle (píxeles, manchas, puntos).

3. **Armar el video.**
   ```
   python ruta/neondtf-3-errores/scripts/armar.py
   ```
   Acelera la voz del video un 6 % (`TEMPO = 1.06` en `escenas.py`) para que quepa en menos de 60 s; la del cierre va normal. Sale `out/neondtf-3-errores.mp4`. Si una frase dura más que su escena, avisa en pantalla.

4. **Escúchalo completo** antes de publicarlo.

## Escenas (línea del guion → lo que se ve)

| # | Dur. | Frase | En pantalla |
|---|------|-------|-------------|
| 1 | 6,4 s | Tres errores que te hacen perder dinero… | "3 ERRORES", "PERDER DINERO" con billetes cayendo, fichas #1 #2 y "#3 ??" que late, "El #3 casi nadie lo nota" |
| 2 | 7,5 s | Error 1: fondo pegado | "ERROR #1 · FONDO PEGADO": camiseta con el diseño y su fondo impreso, sello "ESTO TAMBIÉN SE IMPRIME" y "− FILM", "− TINTA", "− POLVO" |
| 3 | 5,2 s | Solución: quita el fondo… | "SOLUCIÓN · QUITAR FONDO": botón "1 CLIC" y barrido que deja el estampado limpio, "✓ con NEON DTF" |
| 4 | 6,4 s | Error 2: logo pixelado | Estampado pixelado y lupa que acerca el borde escalonado, sello "SE NOTA TODO" |
| 5 | 5,7 s | Solución: vectorízalo… | Barrido a nítido, la lupa muestra el borde liso, el estampado crece y "A CUALQUIER TAMAÑO" |
| 6 | 7,3 s | Error 3: degradados sin semitonos | Estampado con resplandor manchado y lupa, sellos "MANCHAS" y "TACTO DURO" |
| 7 | 5,4 s | Solución: semitonos | Barrido a semitonos, la lupa muestra los puntos y "LISTO PARA DTF" |
| 8 | 7,9 s | Evita los tres errores… | Lista con ✓, "EN MENOS DE 3 MIN", contador 16 HERRAMIENTAS ONLINE y "MUCHAS SON GRATIS" |
| 9 | 6,4 s | Guarda este video… | Ícono de guardar, "GUARDA ESTE VIDEO", logo, "ENTRA HOY", web y "Link en el perfil" |
| 10 | 7,0 s | ¿Quieres videos como este…? | Cierre Sumiago con logo animado y botón "sumiago.com" |

## Estilo y reglas

- Reutiliza el estilo neón de `base.py` y `base2.py`. La camiseta, la lupa (`lens`) y las versiones del estampado (`withbg`, `pix`, `blotchy`, `half`, `clean`) están en `escenas.py`.
- Escenas de error con tinte rojo y zumbido; escenas de solución con tinte verde, "ding" y ritmo completo.
- Los tiempos de cada animación usan `V(segundo_de_la_frase)`, que ya incluye el desfase de 0,15 s y la aceleración de la voz: si cambias una frase, mide sus pausas y ajusta esos valores.
- Para otro socio: cambia `guion.txt`, los errores y soluciones de `escenas.py` y los tiempos de `SCENES`. Conserva la última línea del guion para el cierre de Sumiago.
