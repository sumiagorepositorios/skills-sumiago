"""Portada (miniatura) para subir el video a redes: portada-redes.png (1080x1920) y portada-redes-16x9.png (1920x1080).
Uso: python portada_redes.py   (desde la carpeta de trabajo)"""
import sys, os
sys.argv = [sys.argv[0], 'nada']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from motor import *

def dibujar(c):
    fondo_escenario(c, 3.0)
    # título
    text(c, 'SI TUVIERA UNA', W / 2, 250, 78, BLANCO, 1, True, 'c', black=True)
    rrect(c, 120, 280, 840, 130, 16); fill(c, ROJO)
    text(c, 'BARBERÍA…', W / 2, 382, 110, BLANCO, 1, True, 'c', black=True)
    text(c, 'arreglaría esto primero', W / 2, 490, 54, AMAR, 1, True, 'c', black=True)
    # barbero + celular que no para
    cabeza_grande(c, 400, 1150, 470, mirar=(0.6, 0))
    maquina(c, 175, 1060, 230, -0.45)
    def scr(c, x, y, w, h):
        c.rectangle(x, y, w, h); fill(c, (0.89, 0.87, 0.83))
        for k, m in enumerate(('¿Hay turno?', '¿Cuánto el fade?', '¿A qué hora cierras?')):
            font(c, 26, True); ww = tw(c, m) + 30
            rrect(c, x + 14, y + 80 + k * 66, ww, 52, 16); fill(c, BLANCO); text(c, m, x + 29, y + 115 + k * 66, 26, NEGRO, 1, True)
    telefono(c, 820, 1060, 300, 600, scr, True, 1, 1, 0.12)
    circ(c, 960, 760, 58, ROJO); text(c, '99+', 960, 776, 42, BLANCO, 1, True, 'c', black=True)
    # silla vacía
    silla(c, 860, 1700, 230)
    rrect(c, 70, 1560, 560, 170, 30); fill(c, NEGRO, 0.85)
    rrect(c, 70, 1560, 560, 170, 30); c.set_source_rgb(*ROJO); c.set_line_width(6); c.stroke()
    text(c, 'LA SILLA', 350, 1635, 62, BLANCO, 1, True, 'c', black=True)
    text(c, 'VACÍA', 350, 1708, 62, ROJO, 1, True, 'c', black=True)
    rrect(c, W / 2 - 230, 1780, 460, 100, 50); fill(c, BLANCO); logo(c, W / 2, 1830, 380)

surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf); dibujar(c)
surf.write_to_png('portada-redes.png')
# versión horizontal: la vertical al centro sobre fondo difuminado
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'portada-redes.png', '-filter_complex',
                '[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=30:5,eq=brightness=-0.08[bg];[0:v]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0',
                'portada-redes-16x9.png'], check=True)
print('portada-redes.png y portada-redes-16x9.png listas')
