---
name: volumen-absurdo
description: Crea el video "Volumen absurdo" (Día 80 de Tareas Diarias de Sumiago): reflexión al estilo de los reels de motivación con frase de Alex Hormozi ("haz tanto volumen que sea absurdo que no te salga bien") con escenas de canasta y balones, cerebro con red de neuronas, pesas y 66 días seguidos, currículums que vuelan, cuadrícula de llamadas, cartel NO y gráfica del dolor de cada no, cuadrícula de videos que despega, Tareas Diarias de 90 días que construyen un equipo con comisiones recurrentes y el Sueldo Mensual, gráfica de la carrera de un científico (Science), escalera de lunes a domingo y comunidad con el logo de Sumiago; cierra con "Comenta SUMIAGO". Subtítulos arriba palabra por palabra con la palabra clave en recuadro rojo con tiradores. Dibujado en canvas, móvil 9:16 y PC 16:9, narrador de Fish, música y efectos. Úsala para rehacer este video o hacer reflexiones motivacionales con este estilo.
---

# Volumen absurdo (Día 80)

Reel de unos 70 s (30 fps) dibujado en un solo `<canvas>` (`anim.html`, función `render(t)`), sobre fondo oscuro con estrellas y brillo de color por escena. Cada escena es una función `escXxx(lt, u, dur)` en coordenadas 1080x1920; en PC se escala al centro.

Copyright © Sumiago. Uso solo con autorización (ver LICENSE del repositorio).

## Qué necesitas

- Python 3.10+, FFmpeg y Google Chrome. `pip install playwright numpy pillow`
- Fuentes Inter Display e Inter y una fuente de emojis a color.
- `assets/logo-sumiago-light.png`.
- Tu clave de Fish Audio en `FISH_API_KEY` (nunca en los archivos). Voz: "narrador educativo sumiago" (`bd35c17b29c54d3e9d2663863a28d212`), modelo `s2.1-pro-free`.

## Pasos

Copia `guion.json` y `assets/` junto a los scripts y ejecuta desde ahí:

```
export FISH_API_KEY=tu_clave
python voz.py                       # voz por frase -> vt/
python tl.py                        # escenas, palabras y bloques de subtítulos -> dur.js
python shoot.py full movil_tmp.mp4  # 1080x1920 + eventos.json
python shoot.py full pc pc_tmp.mp4  # 1920x1080
python sound.py                     # música, efectos y voz -> fx.wav
ffmpeg -y -i movil_tmp.mp4 -i fx.wav -map 0:v -map 1:a -c:v libx264 -b:v 2400k -c:a aac -b:a 160k -shortest dia-80.mp4
```

- `python tl.py --sin-voz` estima tiempos sin la voz. `python shoot.py test 3,20,45` saca cuadros sueltos.
- Las palabras clave de cada escena (`clave` en `guion.json`) salen en recuadro rojo y hacen un "pop".

## Escenas

| # | Voz | En pantalla |
|---|-----|-------------|
| 0 | Alex Hormozi dice que hagas tanto volumen, que sea absurdo que no te salga bien. Absurdo. | Canasta con contador INTENTOS/DENTRO y montón de balones |
| 1 | ¿Y qué significa esto en tu cerebro? | Cerebro de red de neuronas con una conexión que se enciende |
| 2 | Significa ir al gimnasio tantos días… 66 días de media. | Pesa que se ilumina y cuadrícula DÍAS SEGUIDOS hasta 66/66 |
| 3 | Mandar tantos currículums, que sea absurdo que nadie te llame. | Hojas que vuelan, contador 38→150 y teléfono "Entrevista" |
| 4 | Hacer tantas llamadas de ventas… que nadie te diga que sí. | 20 contactos que se ponen rojos con X y el último en verde "¡SÍ!" |
| 5 | El primer no duele. El vigésimo, casi nada… | Cartel NO y gráfica "LO QUE TE DUELE CADA «NO»" del nº 1 al nº 20 |
| 6 | Publicar tantos videos, que sea absurdo que ninguno despegue. | Cuadrícula de videos con vistas y el último "🚀 248 k" |
| 7 | Hacer las Tareas Diarias de Sumiago… Sueldo Mensual. | Calendario DÍA 1→90, árbol "TU EQUIPO", barras de comisiones M1–M6 e insignia 🏆 Sueldo Mensual |
| 8 | En Science vieron… en cualquier momento. | Gráfica "LA CARRERA DE UN CIENTÍFICO" con barra dorada y estrella |
| 9 | Diseña tus días alrededor de lo que quieres… | Escalera LUN→DOM que se ilumina y muñequito que sube a la estrella |
| 10 | Porque tu cerebro se vuelve bueno en lo que repites… | Cerebro con la conexión dorada brillando |
| 11 | Comenta SUMIAGO… sesiones grupales conmigo cada semana. | Círculo de personas con el logo de Sumiago, "Sesiones · cada semana" y sumiago.com |

## Reglas

- Sin promesas de ganancias: se habla de construir un equipo y acercarse al Sueldo Mensual, no de cifras.
- Colores de Sumiago (rojo, negro, blanco); el dorado solo para estrellas y el Sueldo Mensual.
