---
name: dia-102
description: Crea el video del Día 102 de Tareas Diarias de Sumiago, "Vende sin inventario y sin salir en cámara". Enseña 5 pasos para vender por internet con el Marketplace de Sumiago (Biblioteca de anuncios, temporada, Gana comisión, fotos y videos con IA, probar con poco antes de invertir). Sale en móvil 9:16 y PC 16:9 con la mascota. Úsala cuando pidan hacerlo, rehacerlo o cambiarle los pasos o los productos.
---

# Día 102 — Vende sin inventario y sin salir en cámara

Gancho: "¿Quieres vender por internet, pero no tienes productos, ni plata para inventario, y te da pena salir en cámara?". Siguen 5 pasos:
1. Vende lo que la gente ya compra: Biblioteca de anuncios de Facebook, tu país, busca "termos" o "kits de viaje".
2. Adelántate a la temporada: en diciembre piensa en enero (kits escolares, juegos didácticos).
3. Vende sin inventario: Marketplace de Sumiago → **Gana comisión** (compartes productos de otros y te llevas su %).
4. No salgas en cámara: foto o video del producto con IA.
5. Prueba con poco: publica gratis en el Marketplace, mira cuál te escriben más por WhatsApp y solo ahí inviertes (el botón Promocionar casi siempre sale caro).

Cierre: "Si quieres más información, visita el enlace de mi perfil".

Reglas:
- No se prometen ganancias ni se dan cifras.
- Los colores son rojo, negro, blanco y gris, con la mascota de Sumiago.
- La voz es la de Fish "narrador educativo sumiago" (`bd35c17b29c54d3e9d2663863a28d212`), modelo `s2.1-pro-free`.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Pasos

Requiere Python 3.10+, FFmpeg y `pip install pillow`.

```
mkdir trabajo && cp -r scripts/* trabajo/ && cp -r assets trabajo/assets && cd trabajo
python3 render.py --frames                  # imágenes de prueba de cada escena en salida/
export FISH_AUDIO_API_KEY=tu_clave
python3 render.py                           # salida/: video 9:16 y 16:9 con voz y música
python3 portada.py                          # portadas 9:16 y miniatura de YouTube
```

Sin clave puedes probar los tiempos con `python3 render.py --sin-voz`.

**Nunca subas la clave a GitHub.** Para cambiar el video edita `guion.json`: cada escena tiene `voz` (lo que dice el narrador, con números en letras) y `sub` (los subtítulos; lo que va entre `*asteriscos*` sale resaltado en rojo). Los dibujos de cada escena están en `render.py`, según su `tipo` (gancho, biblioteca, temporada, comision, ia, prueba, cierre).
