"""Versión de computadora 16:9 (1920x1080) del tutorial de Mis Prospectos, diseñada en horizontal:
a la izquierda el paso, el título de la explicación y los subtítulos grandes; a la derecha la demostración
(las mismas escenas de render.py, a escala).
Uso (en la carpeta de trabajo, con voice.wav y durs.json):
  python render16.py test 3 20 ...         -> test16_XX.jpg
  python render16.py seg INI FIN salida.mp4
  python render16.py total
"""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_argv = sys.argv; sys.argv = [sys.argv[0], 'nada']
import render as R
sys.argv = _argv
from render import *
import motor as M

W2, H2 = 1920, 1080
TITULOS = ['Tus prospectos llegan solos', 'Copia el enlace de tu Landing VSL', 'Compártelo', 'La persona mira tu video',
           'Llena el formulario', 'Cae en Mis Prospectos', 'Aviso en Telegram', 'También con Tunnels', 'Escríbele por WhatsApp',
           'Mueve la tarjeta', 'Tus referidos, automáticos', 'Nota y seguimiento', 'Nadie sin respuesta']
# zona del video vertical que se muestra a la derecha
Y0, Y1 = 430, 1900; ESC_S = (H2 - 80) / (Y1 - Y0); ANCHO = 1080 * ESC_S; X_DEMO = W2 - ANCHO - 70

def fondo16(c, t):
    g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, 0.05, 0.05, 0.06); g.add_color_stop_rgb(1, 0.11, 0.06, 0.07)
    c.set_source(g); c.paint()
    c.set_source_rgba(1, 1, 1, 0.03); c.set_line_width(1)
    for k in range(0, W2, 60): c.move_to(k, 0); c.line_to(k, H2); c.stroke()
    for k in range(0, H2, 60): c.move_to(0, k); c.line_to(W2, k); c.stroke()
    x = X_DEMO + ANCHO / 2 + 40 * math.sin(t * 0.4)
    g = cairo.RadialGradient(x, 560, 20, x, 560, 760); g.add_color_stop_rgba(0, 0.75, 0.04, 0.02, 0.45); g.add_color_stop_rgba(1, 0.75, 0.04, 0.02, 0)
    c.set_source(g); c.paint()

def envolver(c, s, size, ancho, black=True):
    font(c, size, True, black); out, cur = [], ''
    for w in s.split():
        p = (cur + ' ' + w).strip()
        if cur and tw(c, p) > ancho: out.append(cur); cur = w
        else: cur = p
    if cur: out.append(cur)
    return out

def subs16(c, t, x0=110, y0=740, size=58, ancho=1000):
    ch = None
    for k in M.chunks:
        if k[0][0] - 0.05 <= t < k[-1][1] + 0.2: ch = k
    if ch is None or t > T.starts[-1] + durs[-1]: return
    font(c, size, True); sp = 14; x = x0; y = y0
    for w in ch:
        s = M._disp(w[2]); font(c, size, True); ww = tw(c, s)
        if x > x0 and x + ww > x0 + ancho: x = x0; y += size * 1.3
        if t >= w[0] - 0.08:
            on = w[0] - 0.08 <= t < w[1] + 0.05 or w is ch[-1] and t >= w[0]
            k = M._limpia(w[2]) in M.KEY; p = ease(ap(t, w[0] - 0.08, 0.14))
            if k:
                rrect(c, x - 7, y - size * 0.84, ww + 14, size * 1.12, 6); fill(c, ROJO2, 0.45 * p)
                rrect(c, x - 7, y - size * 0.84, ww + 14, size * 1.12, 6); c.set_source_rgba(*ROJO, p); c.set_line_width(3); c.stroke()
            text(c, s, x, y, size, BLANCO if (on or k) else (0.62, 0.62, 0.66), p, True)
        x += ww + sp

def izquierda(c, t, i, lt):
    rrect(c, 100, 64, 300, 96, 28); fill(c, BLANCO); logo(c, 250, 112, 250)
    p = back(ap(lt, 0, 0.45))
    with pushed(c, 110, 280, p, cl(p * 2)):
        rrect(c, 110, 236, 250, 62, 31); fill(c, ROJO)
        text(c, f'PASO {i + 1} DE {len(TITULOS)}', 235, 278, 28, BLANCO, 1, True, 'c', black=True)
    q = ease(ap(lt, 0.1, 0.5))
    for k, l in enumerate(envolver(c, TITULOS[i], 86, 960)):
        text(c, l, 110 - (1 - q) * 60, 430 + k * 100, 86, BLANCO, q, True, black=True)
    c.rectangle(110, 560 if len(envolver(c, TITULOS[i], 86, 960)) > 1 else 470, 120 * q, 8); fill(c, ROJO)
    subs16(c, t)
    # progreso
    for k in range(len(TITULOS)):
        x = 110 + k * 58
        rrect(c, x, 990, 46, 10, 5); fill(c, ROJO if k < i else (BLANCO if k == i else (0.3, 0.3, 0.34)))
    text(c, 'Mis Prospectos · Tutorial', 110, 960, 26, GRIS, 1, False)

def demo(c, t, i, lt):
    x, y = X_DEMO, 40
    c.save()
    rrect(c, x, y, ANCHO, H2 - 80, 30); c.clip()
    c.translate(x, y); c.scale(ESC_S, ESC_S); c.translate(0, -Y0)
    R.fondo(c, t, i)
    z = 1 + 0.04 * (1 - ease(lt / 0.3)) if i > 0 else 1
    with pushed(c, W / 2, (Y0 + Y1) / 2, z):
        R.ESC[i](c, t, lt)
    c.restore()
    rrect(c, x, y, ANCHO, H2 - 80, 30); c.set_source_rgba(1, 1, 1, 0.12); c.set_line_width(2); c.stroke()

def frame(f):
    t = f / FPS
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(surf)
    i, lt = T.scene(t)
    fondo16(c, t); demo(c, t, i, lt); izquierda(c, t, i, lt)
    return surf

def to_rgb(surf):
    a = np.ndarray((H2, W2, 4), np.uint8, surf.get_data()); return a[:, :, [2, 1, 0]].copy()

if __name__ == '__main__':
    modo = sys.argv[1] if len(sys.argv) > 1 else ''
    if modo == 'test':
        from PIL import Image
        for s in sys.argv[2:]: Image.fromarray(to_rgb(frame(int(float(s) * FPS)))).save(f'test16_{float(s):05.1f}.jpg', quality=88); print('test', s)
    elif modo == 'seg':
        a, b, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W2}x{H2}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        for f in range(a, b): p.stdin.write(to_rgb(frame(f)).tobytes())
        p.stdin.close(); p.wait()
    elif modo == 'total': print(int(T.TOTAL * FPS))
    else: print('uso: render16.py test S1 S2 ... | seg INI FIN salida.mp4 | total')
