"""Portada (miniatura) para subir el video a redes: portada-redes.png (1080x1920) y portada-redes-16x9.png (1920x1080).
Uso: python portada_redes.py   (desde la carpeta de trabajo)"""
import sys, os
sys.argv = [sys.argv[0], 'nada']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import *

surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
campo(c, 0); pueblo(c, 0, 1, 1); lote(c, 0); calle(c, 0)
casa(c, 560, 1390, 300)
chip(c, 820, 1470, 'PAGADO', VERDEB, 1, 40)
chico(c, 200, 1640, 260, brazo=1)
globo(c, 220, 1250, '25 años', 1)
g = cairo.LinearGradient(0, 0, 0, 900); g.add_color_stop_rgba(0, 0, 0, 0, 0.75); g.add_color_stop_rgba(1, 0, 0, 0, 0)
c.rectangle(0, 0, W, 900); c.set_source(g); c.fill()
text(c, '¿Eres joven?', W / 2, 270, 84, BLANCO, 1, True, 'c', black=True)
rrect(c, 70, 320, 940, 150, 16); fill(c, ROJO)
text(c, 'COMPRA UN TERRENO', W / 2, 425, 80, BLANCO, 1, True, 'c', black=True)
text(c, 'no esperes a juntar', W / 2, 560, 66, BLANCO, 1, True, 'c', black=True)
text(c, 'para una casa', W / 2, 640, 66, AMARB, 1, True, 'c', black=True)
rrect(c, W / 2 - 230, 1760, 460, 110, 55); fill(c, BLANCO); logo(c, W / 2, 1815, 380)
surf.write_to_png('portada-redes.png')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'portada-redes.png', '-filter_complex',
                '[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=30:5,eq=brightness=-0.08[bg];[0:v]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0',
                'portada-redes-16x9.png'], check=True)
print('portada-redes.png y portada-redes-16x9.png listas')
