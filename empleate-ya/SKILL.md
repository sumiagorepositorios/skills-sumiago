---
name: empleate-ya
description: Crea el video "Empléate Ya" (Día 77 de Tareas Diarias de Sumiago). Es una videollamada en pantalla dividida con dos personajes animados (SVG con boca sincronizada a la voz). Dani camina furiosa por la calle en modo selfie, con caras de rabia y de tristeza; lleva 3 meses buscando empleo y se gastó lo de la semana imprimiendo hojas de vida. Leo, relajado en su balcón con un jugo, la calma y le explica Empléate Ya / Contrátame Sumiago: inscripción gratis, datos, experiencia, estudios, foto y hoja de vida en PDF, perfil revisado y publicado, empresas que buscan por profesión, ciudad y experiencia y escriben por WhatsApp o correo, contacto privado solo para empresas registradas y tú decides qué se publica. Al final ella tira las hojas al viento, se inscribe y su perfil queda publicado; "dos meses después" vuelve a encontrarse con Leo ya contratada (oficina, carnet) y le agradece por recomendarle sumiago.com, y cierra con el logo animado. Sale en móvil 9:16 y PC 16:9, con dos voces de Fish, subtítulos, sonido de calle, música y efectos. Úsala para rehacer este video o para hacer otros videos de diálogo sobre empleo.
---

# Empléate Ya (Día 77)

Reel vertical de unos 101 s (1080x1920, 30 fps). Arriba está la cámara de Leo, en su balcón de noche (fondo morado intenso con ciudad iluminada para que resalten su camisa y su cara). Abajo está la de Dani en modo selfie: camina siempre de frente y la calle se aleja detrás de ella en perspectiva (edificios, postes y rayas del piso que van hacia el fondo). Luego aparecen la inscripción en Contrátame Sumiago dentro de un celular, "Perfil publicado ✓", "DOS MESES después", la segunda llamada en la oficina ("¡Me contrataron!", herramientas de Sumiago y "Escribe SUMIAGO") y el logo animado.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+, FFmpeg y Google Chrome. `pip install playwright numpy pillow`
- Fuentes Inter Display, Inter y Crimson Text, y una fuente de emojis a color.
- Tu clave de Fish Audio en `FISH_API_KEY` (nunca la pongas en los archivos). Voces: Dani usa «Chica» de La Clau nose (https://fish.audio/m/054162b8fe8f492a95ea7f0f8d4514b6) y Leo usa «Chico» de Vale O (https://fish.audio/m/ac3a6d071a1e402eb0455c69aa931d3b).

## Pasos

Copia `dialogo.json`, `scripts/anim.html` y `assets/logo-sumiago.png` a una carpeta vacía y ejecuta desde ahí:

```
export FISH_API_KEY=tu_clave
python ruta/scripts/voz.py
python ruta/scripts/f0.py         # tono de cada línea: Dani ≈ 295 Hz, Leo ≈ 150 Hz; rehaz con voz.py N la que se aleje más de 20 Hz
python ruta/scripts/asr.py
python ruta/scripts/tl.py
python ruta/scripts/sound.py
CHROME=/ruta/chrome python ruta/scripts/shoot.py full
ffmpeg -y -i video_tmp.mp4 -i fx.wav -map 0:v -map 1:a -c:v libx264 -preset slow -b:v 1150k -maxrate 1600k -bufsize 3000k -c:a aac -b:a 160k -shortest -movflags +faststart dia-77.mp4
python ruta/scripts/pc.py dia-77.mp4 dia-77-pc.mp4
```

## Reglas

- Que ningún personaje cambie de voz ni de tono entre frases (revísalo con `f0.py`).
- Los personajes no son oficiales de la marca, así que no llevan el logo de Sumiago.
- Solo se nombran funciones reales de Contrátame Sumiago. No se promete empleo ni dinero: al final solo se ve "tu perfil ya está visible para las empresas".
