---
name: dia-107
description: Crea el video del Día 107 de Tareas Diarias de Sumiago, "¿Tu perfil de negocio no vende?": 6 arreglos al perfil de Instagram (foto, usuario, nombre, bio en 4 líneas, destacadas y enlace) que termina en la Portada de Negocios Sumiago. 1:05, móvil 9:16 y PC 16:9. Úsala para hacerlo, rehacerlo o crear otro video de consejos de redes sociales.
---

# Día 107 — Arregla tu perfil de negocio

Un perfil de Instagram de prueba ("Mates Top") se va arreglando punto por punto: foto con logo, usuario corto, nombre con lo que busca el cliente, biografía en 4 líneas, destacadas como catálogo y el enlace del perfil. En el enlace aparece el giro: en vez de cualquier link, la Portada de Negocios Sumiago.

- Cierre siempre igual: la **Portada de Negocios Sumiago** (logo, botones con movimiento, mapa de Google, QR de fidelidad) y la invitación a entrar al perfil y tocar el enlace.
- No se dan cifras ni promesas de ganancias.
- **Voz:** Fish "narrador educativo sumiago" `bd35c17b29c54d3e9d2663863a28d212`, modelo `s2.1-pro-free`, acelerada a 1.2.
- **Estilo:** fondo blanco con puntos, rojo #e10600, negro y gris, Poppins, teléfono simulado en HTML, cursor que toca, títulos arriba y subtítulos abajo.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Pasos

Requiere Python 3.10+, FFmpeg, `pip install playwright numpy`, `playwright install chromium` y las fuentes **Poppins** y **Noto Color Emoji** instaladas.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo
export FISH_API_KEY=tu_clave
python3 voz.py 1.2 && python3 musica.py       # voz por escena (voz/ y vz/) y música propia
python3 rec.py v 720 1280 && python3 rec.py h 1280 720
DIA=107 python3 mix.py v && DIA=107 python3 mix.py h   # dia-107-movil.mp4 (1080x1920) y dia-107-pc.mp4 (1920x1080)
```

**Nunca subas la clave a GitHub.**

## Para cambiarlo

- **Texto de la voz:** `guion.json` (las marcas entre corchetes son emociones para Fish). Copia el mismo texto sin corchetes en `texto.json` (de ahí salen los subtítulos).
- **Animación de cada escena:** objeto `SC` de `video.html` (una función por clave del guion; `at(segundos, ...)` programa cada paso, `capt()` cambia el título).
- **Duración:** la marca la voz; si queda larga sube la velocidad en `voz.py` (1.2–1.3).
