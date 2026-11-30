---
name: conector-claude
description: Crea el video "Claude + Sumiago" (Día 79 de Tareas Diarias de Sumiago), que enseña a conectar Claude con Sumiago usando el conector propio sumiago.com/claude/mcp (Configuración → Conectores → Agregar conector personalizado → nombre Sumiago → enlace → iniciar sesión en Sumiago → Permitir) y muestra a Claude creando un anuncio del Marketplace con solo escribirle, además de buscar productos, cambiar precios y marcar vendidos. Estilo portátil sobre fondo oscuro con brillo rojo, pantalla con pasos, cursor que hace clic, flecha roja que señala, sello CONECTADO, cámara que sigue lo importante y subtítulos grandes con la palabra clave en recuadro rojo. Sale en móvil 9:16 y PC 16:9 con narrador de Fish, música y efectos. Úsala para rehacer este video o hacer otros tutoriales de pasos en pantalla con este estilo.
---

# Claude + Sumiago (Día 79)

Reel de unos 51 s (30 fps) dibujado con HTML/CSS en Chrome. Imita el estilo de los videos tipo "tutorial en portátil": fondo oscuro con brillo rojo, un portátil con teclado en perspectiva y, en su pantalla, una interfaz de chat donde un cursor hace clic paso a paso. La cámara (`camara()` en `anim.html`) hace zoom y sigue lo importante; los subtítulos suben desde una máscara.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+, FFmpeg y Google Chrome. `pip install playwright numpy pillow`
- Fuentes Inter Display e Inter (Black, ExtraBold) y una fuente de emojis a color.
- `assets/logo-sumiago-light.png` y `assets/corazon.png` (el corazón del logo, para la ficha del gancho).
- Tu clave de Fish Audio en `FISH_API_KEY` (nunca la pongas en los archivos ni la subas a GitHub). Voz: "narrador educativo sumiago" (`bd35c17b29c54d3e9d2663863a28d212`), modelo `s2.1-pro-free`.

## Pasos

Copia `guion.json` y la carpeta `assets` junto a los scripts de `scripts/` en una carpeta y ejecuta desde ahí (en Windows usa `set` en vez de `export`):

```
export FISH_API_KEY=tu_clave
export CHROME=/ruta/a/chrome
python voz.py                       # voz por frase -> vt/ (corrige la cabecera WAV de Fish y quita silencios)
python tl.py                        # duración de escenas y subtítulos -> dur.js
python shoot.py full movil_tmp.mp4  # cuadros móvil 1080x1920 + eventos.json
python shoot.py full pc pc_tmp.mp4  # cuadros PC 1920x1080
python sound.py                     # música, efectos y voz -> fx.wav
ffmpeg -y -i movil_tmp.mp4 -i fx.wav -map 0:v -map 1:a -c:v libx264 -b:v 2400k -c:a aac -b:a 160k -shortest -movflags +faststart dia-79.mp4
ffmpeg -y -i pc_tmp.mp4 -i fx.wav -map 0:v -map 1:a -c:v libx264 -b:v 2400k -c:a aac -b:a 160k -shortest -movflags +faststart dia-79-pc.mp4
```

- Sin clave: `python tl.py --sin-voz` estima los tiempos para revisar la animación.
- Revisar momentos: `python shoot.py test 2.5,12,21` (agrega `pc` para la versión horizontal).
- Los clics, el tecleo, el sello y los "pop" salen de `EVENTS` en `anim.html`, así el sonido siempre cae justo con la imagen.

## Escenas

| # | Voz | En pantalla |
|---|-----|-------------|
| 0 | Tu inteligencia artificial ya puede publicar tus anuncios en Sumiago. | Fichas "IA (Claude)" + corazón de Sumiago = 🔥 y "TU IA PUBLICA TUS ANUNCIOS"; las fichas vuelan y se vuelven la pantalla del portátil |
| 1 | Paso uno: en Claude entra a Configuración y luego a Conectores. | Cursor toca Configuración y la pestaña Conectores, flecha roja |
| 2 | Toca Agregar conector personalizado, y de nombre escribe Sumiago. | Ventana "Agregar conector personalizado", se escribe "Sumiago" |
| 3 | En el enlace pega sumiago.com/claude/mcp, y toca Agregar. | Se escribe https://sumiago.com/claude/mcp y clic en Agregar |
| 4 | Se abre Sumiago: inicias sesión con tu cuenta y tocas Permitir. | Pantalla real de permiso de Sumiago, clic en Permitir |
| 5 | Y listo. Claude ya está conectado a Sumiago. | Fila "Sumiago · Conectado" y sello CONECTADO |
| 6 | Ahora solo le escribes: publica mi nevera Samsung a 800.000 pesos en Soacha. | El pedido se escribe en la caja del chat |
| 7 | Claude te arma el anuncio con título, descripción y precio. Tú solo subes la foto y publicas. | Tarjeta del anuncio; se sube la foto y sale "✓ Publicado en Sumiago" |
| 8 | También busca productos por ti, cambia precios y marca lo que ya vendiste. | Etiquetas 🔎 Busca productos, 💲 Cambia precios, ✅ Marca vendido |
| 9 | ¿Quieres que te ayude a conectarlo? Comenta SUMIAGO y regístrate gratis en sumiago.com. | Logo, burbuja "Comenta SUMIAGO" y "Regístrate gratis en sumiago.com" |

## Reglas

- Solo pasos y funciones reales del conector (crear anuncio queda como borrador hasta subir la foto y publicar).
- Sin logos de otras marcas: Claude aparece solo con su nombre.
- Sin promesas de ganancias.
