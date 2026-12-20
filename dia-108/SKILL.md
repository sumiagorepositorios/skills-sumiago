---
name: dia-108
description: Crea el video del Día 108 de Tareas Diarias de Sumiago, "¿Te escriben y no compran?": 6 errores de WhatsApp Business (foto y nombre, perfil vacío, catálogo, bienvenida y ausencia, respuestas rápidas, etiquetas) que termina en la Portada de Negocios Sumiago. 1:20, móvil 9:16 y PC 16:9. Úsala para hacerlo, rehacerlo o crear otro video de consejos de WhatsApp o redes sociales.
---

# Día 108 — WhatsApp Business: 6 errores que te hacen perder clientes

Un WhatsApp Business de prueba ("Mates Top") pasa por el chat, el perfil y la lista de chats y se arregla error por error: logo y nombre del negocio, descripción con horario y dirección, catálogo con precios, mensaje de ausencia, respuestas rápidas (/precios) y etiquetas (Nuevo, Pendiente de pago, Pagado). Al final un cliente pregunta "¿dónde puedo ver todo?": en vez de 10 fotos se manda un solo enlace, la Portada de Negocios Sumiago, cuyos botones se convierten en catálogo (imagen + título) que lleva a WhatsApp o al carrito.

- Cierre siempre igual: la **Portada de Negocios Sumiago** (logo, botones con movimiento, mapa de Google, QR de fidelidad) y la invitación a entrar al perfil y tocar el enlace.
- No se dan cifras ni promesas de ganancias.
- **Voz:** Fish "narrador educativo sumiago" `bd35c17b29c54d3e9d2663863a28d212`, modelo `s2.1-pro-free`, acelerada a 1.25.
- **Estilo:** fondo blanco con puntos, rojo #e10600, negro y gris, Poppins, teléfono simulado en HTML, cursor que toca, títulos arriba y subtítulos abajo.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Pasos

Requiere Python 3.10+, FFmpeg, `pip install playwright numpy`, `playwright install chromium` y las fuentes **Poppins** y **Noto Color Emoji** instaladas.

```
mkdir trabajo && cp scripts/* assets/* trabajo/ && cd trabajo
export FISH_API_KEY=tu_clave
python3 voz.py 1.25 && python3 musica.py       # voz por escena (voz/ y vz/) y música propia
python3 rec.py v 720 1280 && python3 rec.py h 1280 720
DIA=108 python3 mix.py v && DIA=108 python3 mix.py h   # dia-108-movil.mp4 (1080x1920) y dia-108-pc.mp4 (1920x1080)
```

**Nunca subas la clave a GitHub.**

## Para cambiarlo

- **Texto de la voz:** `guion.json` (las marcas entre corchetes son emociones para Fish). Copia el mismo texto sin corchetes en `texto.json` (de ahí salen los subtítulos).
- **Animación de cada escena:** objeto `SC` de `video.html` (una función por clave del guion; `at(segundos, ...)` programa cada paso, `capt()` cambia el título).
- **Duración:** la marca la voz; si queda larga sube la velocidad en `voz.py` (1.2–1.3).
