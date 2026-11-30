---
name: chat-desconocido
description: Crea el video "Chat con un desconocido" (Día 75 de Tareas Diarias de Sumiago): pantalla dividida estilo videochat aleatorio con dos personajes animados (ilustración SVG con boca sincronizada a la voz, parpadeo y lágrimas). Una chica triste a punto de rendirse (12 entrevistas rechazadas) habla con un chico que le cuenta de Sumiago (Marketplace, página de negocio, cursos de marketing e IA, cuenta gratis); él revela que hace un año estaba igual, la llamada se corta, ella escribe sumiago.com y "tres meses después" es ella quien le habla a un nuevo desconocido. Móvil 9:16 y PC 16:9, con dos voces de Fish, subtítulos, música y efectos. Úsala para rehacer este video o crear historias de diálogo entre dos personajes en videochat.
---

# Chat con un desconocido (Día 75)

Reel vertical de unos 83 s (1080x1920, 30 fps). Arriba la cámara del desconocido, abajo la de ella ("Tú"), como en las apps de videochat aleatorio. Todo se dibuja con HTML/SVG; no usa marcas ni logos de apps reales.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+, FFmpeg y Google Chrome. `pip install playwright numpy pillow`
- Fuentes Inter Display / Inter / Crimson Text y una fuente de emojis a color.
- Tu clave de Fish Audio en `FISH_API_KEY` (nunca en los archivos). Voces: chica «chica» de Algodón De azúcar (https://fish.audio/m/65c2169f8afc4766a1dae5c6400e379e), chico «Chico» de Vale O (https://fish.audio/m/ac3a6d071a1e402eb0455c69aa931d3b); se cambian en `voz.py`.
- El modelo a veces cambia el tono en una línea. Mide el tono de cada línea con `python ruta/scripts/f0.py` (chica ≈ 250 Hz, chico ≈ 138 Hz) y rehaz con `voz.py N` las que se alejen más de 20 Hz.

## Pasos

Copia `dialogo.json`, `scripts/anim.html` y `assets/logo-sumiago.png` a una carpeta vacía y ejecuta desde ahí:

```
export FISH_API_KEY=tu_clave
python ruta/scripts/voz.py        # voces por línea -> vt/
python ruta/scripts/asr.py        # tiempos de cada palabra (subtítulos) -> palabras.json
python ruta/scripts/tl.py         # línea de tiempo, subtítulos y boca -> tl.js
python ruta/scripts/sound.py      # música, efectos y voces -> fx.wav
CHROME=/ruta/chrome python ruta/scripts/shoot.py full
ffmpeg -y -i video_tmp.mp4 -i fx.wav -map 0:v -map 1:a -c:v libx264 -preset slow -b:v 1150k -maxrate 1600k -bufsize 3000k -c:a aac -b:a 160k -shortest -movflags +faststart dia-75.mp4
python ruta/scripts/pc.py dia-75.mp4 dia-75-pc.mp4
```

Revisar momentos: `python ruta/scripts/shoot.py test 1,20,70`. Para una portada sin subtítulos: en la página, `window.CLEAN=1; render(t)`.

## Historia

| Línea | Quién | Qué pasa en pantalla |
|---|---|---|
| 0 | Ella | Llorando, su cursor va hacia "Siguiente". Gancho: "Ella estaba a punto de rendirse…" |
| 1-6 | Él / Ella | Él no la salta; ella cuenta lo de las 12 entrevistas y que nadie la ve |
| 7 | Él | Aparecen Marketplace, Tu página de negocio y Marketing e IA, y "SUMIAGO" |
| 8-9 | Ella / Él | Ella duda ("¿otra estafa?"); él: cuenta gratis, sin pedirle nada |
| 10-11 | Ella / Él | "Hace un año yo estaba igual": su cámara pasa a sepia con "HACE 1 AÑO" |
| 12-13 | Ella / Él | Él empieza a darle el link y se corta: estática, "El desconocido se desconectó" |
| 14 | Ella | Escribe sumiago.com en el navegador |
| — | — | "TRES MESES después" |
| 15 | Ella | Feliz, cuarto con su marca "Tortas Vale" y un WhatsApp de un cliente; arriba un nuevo desconocido llorando: "Ey, no te voy a saltar. ¿Estás bien?" |
| — | Cierre | Logo, "¿A quién le vas a pasar el link?", "Comenta SUMIAGO" |

## Reglas

- Los personajes no son oficiales de la marca: no llevan el logo de Sumiago en la ropa.
- Nada de promesas de ganancias ni cifras de dinero; los beneficios son funciones reales de Sumiago.
- No usar nombres ni logos de apps de videochat reales.
