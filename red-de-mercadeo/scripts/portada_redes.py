"""Portada (miniatura) para subir el video a redes: portada-redes.png (1080x1920) y portada-redes-16x9.png (1920x1080).
Uso: python portada_redes.py   (desde la carpeta de trabajo)"""
import sys, os
sys.argv = [sys.argv[0], 'nada']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import *

surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
fondo_calido(c, 0, 0)
text(c, '¿Por qué las', W / 2, 260, 76, BLANCO, 1, True, 'c', black=True)
rrect(c, 90, 300, 900, 130, 14); fill(c, (0.85, 0.15, 0.12))
text(c, 'REDES DE MERCADEO', W / 2, 392, 74, BLANCO, 1, True, 'c', black=True)
text(c, 'no funcionan?', W / 2, 520, 76, BLANCO, 1, True, 'c', black=True)
hoja(c, 340, 760, 400, 460)
text(c, 'MI RED DE MERCADEO', 540, 830, 30, (0.25, 0.25, 0.28), 1, True, 'c', black=True)
organigrama(c, 540, 900, 340)
for k in range(8):
    a = -math.pi / 2 + k * 2 * math.pi / 8; x = 540 + math.cos(a) * 380; y = 1000 + math.sin(a) * 420
    peon(c, x, y + 60, 70)
    if k in (2, 4, 6): globo(c, x, y - 140, FRASES[k])
sello(c, 540, 1080, 'NO FUNCIONA', 1)
rrect(c, 190, 1560, 700, 120, 60); fill(c, (0.08, 0.07, 0.07)); rrect(c, 190, 1560, 700, 120, 60); c.set_source_rgb(*NAR); c.set_line_width(4); c.stroke()
text(c, 'Las 3 razones reales', W / 2, 1638, 50, NAR, 1, True, 'c', black=True)
rrect(c, W / 2 - 230, 1740, 460, 110, 55); fill(c, BLANCO); logo(c, W / 2, 1795, 380)
surf.write_to_png('portada-redes.png')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'portada-redes.png', '-filter_complex',
                '[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=30:5,eq=brightness=-0.08[bg];[0:v]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0',
                'portada-redes-16x9.png'], check=True)
print('portada-redes.png y portada-redes-16x9.png listas')
