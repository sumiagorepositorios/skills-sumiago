"""Portada (miniatura) para subir el video a redes: portada-redes.png (1080x1920) y portada-redes-16x9.png (1920x1080).
Uso: python portada_redes.py   (desde la carpeta de trabajo)"""
import sys, os
sys.argv = [sys.argv[0], 'nada']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import *

surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
fondo(c, 0, 0)
banda(c, 0)
muneco(c, 280, 2150, 1000, C_CLIENTE, mirar=1, bL=0.15, bR=1.2)
tarjeta(c, 730, 1420, 500, -0.12)
with pushed(c, 540, 760, 1, 1, -0.04):
    rrect(c, 90, 460, 900, 560, 30); fill(c, ROJO2)
    text(c, '¿QUÉ ES EL', 540, 600, 80, BLANCO, 1, True, 'c', black=True)
    text(c, 'NETWORK', 540, 770, 160, NEGRO, 1, True, 'c', black=True)
    text(c, 'MARKETING?', 540, 920, 124, BLANCO, 1, True, 'c', black=True)
rrect(c, W / 2 - 230, 1740, 460, 110, 55); fill(c, BLANCO); logo(c, W / 2, 1795, 380)
surf.write_to_png('portada-redes.png')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'portada-redes.png', '-filter_complex',
                '[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=30:5,eq=brightness=-0.08[bg];[0:v]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0',
                'portada-redes-16x9.png'], check=True)
print('portada-redes.png y portada-redes-16x9.png listas')
