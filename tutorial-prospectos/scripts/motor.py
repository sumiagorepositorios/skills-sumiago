"""Motor común de dibujo para los videos de Sumiago (cairo): utilidades, fondos, subtítulos, personajes,
teléfono, portada y el bucle de render. Lo usan render.py de cada skill (copia idéntica en cada carpeta)."""
import sys, os, math, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cairo
import numpy as np
import timing as T
from timing import EV, L, durs, words, chunks

W, H, FPS = 1080, 1920, 30
ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
F = 'Inter'
ROJO = (0.882, 0.024, 0.0)
NEGRO = (0.07, 0.07, 0.08)
BLANCO = (1, 1, 1)
GRIS = (0.62, 0.64, 0.70)
GRIS_C = (0.90, 0.91, 0.93)
PIEL = (0.86, 0.67, 0.49); PIEL2 = (0.63, 0.43, 0.29); PIEL3 = (0.45, 0.30, 0.20)
PELO = (0.36, 0.22, 0.12); PELO_N = (0.12, 0.09, 0.08)
ROSA = (1.0, 0.35, 0.62); AMAR = (1.0, 0.78, 0.18); MORADO = (0.64, 0.52, 1.0)
VERDE = (0.72, 0.93, 0.18)
CAMISAS = [(0.16, 0.62, 0.56), (0.92, 0.75, 0.33), (0.85, 0.27, 0.35), (0.48, 0.38, 0.85), (0.22, 0.45, 0.85), (0.95, 0.55, 0.25)]
KEY = set()  # palabras clave del subtítulo; cada render.py la llena
LOGO = cairo.ImageSurface.create_from_png(os.path.join(ASSETS, 'logo-color.png'))

# ---------------- utilidades ----------------
def cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = cl(x); return 1 - (1 - x) ** 3
def inout(x): x = cl(x); return 3 * x * x - 2 * x * x * x
def back(x):
    x = cl(x); c = 1.9; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def ap(t, t0, d=0.35): return cl((t - t0) / d)  # progreso 0..1 desde t0
def lerp(a, b, k): return a + (b - a) * k

def rrect(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()

def fill(c, col, a=1.0): c.set_source_rgba(*col, a); c.fill()
def circ(c, x, y, r, col, a=1.0): c.new_sub_path(); c.arc(x, y, r, 0, 2 * math.pi); fill(c, col, a)

def font(c, size, bold=True, black=False):
    c.select_font_face(F + (' Black' if black else ''), cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)

def tw(c, s): return c.text_extents(s).x_advance

def text(c, s, x, y, size, col=BLANCO, a=1.0, bold=True, align='l', black=False):
    font(c, size, bold, black); w = tw(c, s)
    if align == 'c': x -= w / 2
    elif align == 'r': x -= w
    c.move_to(x, y); c.set_source_rgba(*col, a); c.show_text(s); return w

class pushed:
    """contexto: traslada/escala alrededor de (x, y) y aplica alpha con un grupo"""
    def __init__(self, c, x=0, y=0, s=1.0, a=1.0, rot=0.0):
        self.c, self.x, self.y, self.s, self.a, self.rot = c, x, y, max(s, 0.001), a, rot
    def __enter__(self):
        c = self.c; c.new_path(); c.save()
        if self.a < 1: c.push_group()
        c.translate(self.x, self.y); c.rotate(self.rot); c.scale(self.s, self.s); c.translate(-self.x, -self.y)
        return c
    def __exit__(self, *e):
        c = self.c
        if self.a < 1: c.pop_group_to_source(); c.paint_with_alpha(max(0, self.a))
        c.restore()

# ---------------- fondo (escenario azul con reflectores) ----------------
def fondo_escenario(c, t):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.09, 0.11, 0.22); g.add_color_stop_rgb(1, 0.05, 0.06, 0.13)
    c.set_source(g); c.paint()
    for k in range(6):
        x0 = 90 + k * 180 + 30 * math.sin(t * 0.5 + k * 1.7); sw = 0.10 + 0.04 * math.sin(t * 0.3 + k)
        c.move_to(x0 - 22, -10); c.line_to(x0 + 22, -10)
        c.line_to(x0 + 22 + (k - 2.5) * 120 + 260 * sw, H * 0.86); c.line_to(x0 - 22 + (k - 2.5) * 120 - 260 * sw, H * 0.86); c.close_path()
        g = cairo.LinearGradient(0, 0, 0, H * 0.86); g.add_color_stop_rgba(0, 0.75, 0.78, 0.9, 0.16); g.add_color_stop_rgba(1, 0.75, 0.78, 0.9, 0.0)
        c.set_source(g); c.fill()
    g = cairo.RadialGradient(W / 2, H * 0.93, 10, W / 2, H * 0.93, 620)
    g.add_color_stop_rgba(0, 0.95, 0.85, 0.65, 0.13); g.add_color_stop_rgba(1, 0.95, 0.85, 0.65, 0)
    c.set_source(g); c.paint()

# ---------------- subtítulos (palabra por palabra, palabra clave en caja roja) ----------------
def _limpia(w): return w.strip('¿?¡!.,:;…«»"').lower()
MOSTRAR = {}  # palabra dicha -> palabra mostrada en el subtítulo (p. ej. {'cuatro': '4'}); cada render.py la llena
def _disp(w):
    k = _limpia(w)
    if k in MOSTRAR: return w.replace(w.strip('¿?¡!.,:;…«»"'), MOSTRAR[k])
    return w

def subtitulos(c, t, y=130, size=50, caja=ROJO):
    ch = None
    for k in chunks:
        if k[0][0] - 0.05 <= t < k[-1][1] + 0.15: ch = k
    if ch is None or t > T.starts[-1] + durs[-1]: return
    vis = [w for w in ch if t >= w[0] - 0.04]
    if not vis: return
    font(c, size, True); sp = 15
    full = [(w, _limpia(w[2]) in KEY) for w in ch]
    widths = []
    for w, k in full:
        font(c, size, k); widths.append(tw(c, _disp(w[2])))
    total = sum(widths) + sp * (len(full) - 1)
    x = W / 2 - total / 2
    for (w, k), ww in zip(full, widths):
        if t >= w[0] - 0.04:
            p = ease(ap(t, w[0] - 0.04, 0.16))
            if k:
                pad = 8; bx, by, bw, bh = x - pad, y - size * 0.85, ww + 2 * pad, size * 1.18
                rrect(c, bx, by, bw, bh, 3); fill(c, (0.35, 0.03, 0.05), 0.55 * p)
                c.rectangle(bx, by, bw, bh); c.set_source_rgba(*caja, p); c.set_line_width(3); c.stroke()
                for dx, dy in ((bx, by), (bx + bw, by), (bx, by + bh), (bx + bw, by + bh)): circ(c, dx, dy, 5, BLANCO, p)
                text(c, _disp(w[2]), x, y + (1 - p) * 10, size, BLANCO, p, True)
            else:
                text(c, _disp(w[2]), x, y + (1 - p) * 10, size, (0.86, 0.87, 0.92), p, False)
        x += ww + sp

# ---------------- personajes ----------------
def cabeza_grande(c, cx, cy, s, piel=PIEL, pelo=PELO, barba=True, parpadeo=0.0, mirar=(0, 0), boca=0.0, camisa=(0.17, 0.19, 0.31)):
    """cabeza grande estilo plano (como el video 83). s = ancho de la cara"""
    c.save(); c.new_path()
    c.arc(cx, cy + s * 1.55, s * 1.05, math.pi, 2 * math.pi); c.rectangle(cx - s * 1.05, cy + s * 1.55, s * 2.1, s); fill(c, camisa)
    c.rectangle(cx - s * 0.2, cy + s * 0.45, s * 0.4, s * 0.62); fill(c, piel)
    for sx in (-1, 1): c.arc(cx + sx * s * 0.52, cy + s * 0.05, s * 0.13, 0, 2 * math.pi); fill(c, piel)
    rrect(c, cx - s * 0.5, cy - s * 0.55, s, s * 1.15, s * 0.26); fill(c, piel)
    if barba:
        c.move_to(cx - s * 0.5, cy - s * 0.05); c.line_to(cx - s * 0.5, cy + s * 0.3)
        c.curve_to(cx - s * 0.45, cy + s * 0.78, cx + s * 0.45, cy + s * 0.78, cx + s * 0.5, cy + s * 0.3)
        c.line_to(cx + s * 0.5, cy - s * 0.05); c.line_to(cx + s * 0.38, cy - s * 0.05)
        c.curve_to(cx + s * 0.36, cy + s * 0.42, cx - s * 0.36, cy + s * 0.42, cx - s * 0.38, cy - s * 0.05); c.close_path(); fill(c, pelo)
        rrect(c, cx - s * 0.2, cy + s * 0.22, s * 0.4, s * 0.12, s * 0.06); fill(c, pelo)
    # pelo arriba
    c.move_to(cx - s * 0.56, cy - s * 0.12)
    c.curve_to(cx - s * 0.62, cy - s * 0.8, cx + s * 0.62, cy - s * 0.8, cx + s * 0.56, cy - s * 0.12)
    c.line_to(cx + s * 0.48, cy - s * 0.18); c.curve_to(cx + s * 0.2, cy - s * 0.42, cx - s * 0.2, cy - s * 0.32, cx - s * 0.48, cy - s * 0.18)
    c.close_path(); fill(c, pelo)
    # ojos
    ey = cy - s * 0.02
    for sx in (-1, 1):
        ex = cx + sx * s * 0.2
        hh = s * 0.085 * (1 - 0.9 * parpadeo)
        c.save(); c.translate(ex, ey); c.scale(1, max(0.08, hh / (s * 0.085))); c.arc(0, 0, s * 0.085, 0, 2 * math.pi); c.restore(); fill(c, BLANCO)
        if parpadeo < 0.6: circ(c, ex + mirar[0] * s * 0.03, ey + mirar[1] * s * 0.03, s * 0.042, (0.12, 0.08, 0.07))
    # boca
    my = cy + s * 0.27
    if boca > 0.05:
        c.save(); c.translate(cx, my); c.scale(1, 0.3 + boca); c.arc(0, 0, s * 0.08, 0, 2 * math.pi); c.restore(); fill(c, (0.45, 0.12, 0.12))
    else:
        c.move_to(cx - s * 0.09, my); c.curve_to(cx - s * 0.03, my + s * 0.035, cx + s * 0.05, my + s * 0.02, cx + s * 0.1, my - s * 0.01)
        c.set_line_width(s * 0.03); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(0.5, 0.15, 0.15); c.stroke()
    c.restore()

def persona(c, cx, base, s, camisa, piel=PIEL, pelo=PELO, barba=False, cara=1, alpha=1.0):
    """persona pequeña (busto). base = línea inferior. cara: 1 feliz, 0 neutra, -1 molesta"""
    c.new_path()
    with pushed(c, cx, base, 1, alpha):
        c.arc(cx, base - s * 0.45, s * 0.62, math.pi, 2 * math.pi); c.rectangle(cx - s * 0.62, base - s * 0.45, s * 1.24, s * 0.45); fill(c, camisa)
        c.rectangle(cx - s * 0.12, base - s * 1.18, s * 0.24, s * 0.2); fill(c, piel)
        hy = base - s * 1.45
        for sx in (-1, 1): circ(c, cx + sx * s * 0.38, hy, s * 0.09, piel)
        rrect(c, cx - s * 0.37, hy - s * 0.42, s * 0.74, s * 0.8, s * 0.22); fill(c, piel)
        c.move_to(cx - s * 0.4, hy - s * 0.12); c.curve_to(cx - s * 0.44, hy - s * 0.62, cx + s * 0.44, hy - s * 0.62, cx + s * 0.4, hy - s * 0.12)
        c.curve_to(cx + s * 0.1, hy - s * 0.3, cx - s * 0.1, hy - s * 0.3, cx - s * 0.4, hy - s * 0.12); fill(c, pelo)
        if barba:
            c.move_to(cx - s * 0.37, hy + s * 0.02); c.curve_to(cx - s * 0.33, hy + s * 0.48, cx + s * 0.33, hy + s * 0.48, cx + s * 0.37, hy + s * 0.02)
            c.curve_to(cx + s * 0.2, hy + s * 0.28, cx - s * 0.2, hy + s * 0.28, cx - s * 0.37, hy + s * 0.02); fill(c, pelo)
        for sx in (-1, 1): circ(c, cx + sx * s * 0.14, hy, s * 0.06, BLANCO); circ(c, cx + sx * s * 0.14, hy + s * 0.01, s * 0.03, (0.1, 0.07, 0.06))
        my = hy + s * 0.2
        c.set_line_width(s * 0.035); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(0.45, 0.13, 0.13)
        if cara > 0: c.arc(cx, my - s * 0.06, s * 0.1, 0.2 * math.pi, 0.8 * math.pi)
        elif cara < 0: c.arc(cx, my + s * 0.06, s * 0.09, 1.2 * math.pi, 1.8 * math.pi)
        else: c.move_to(cx - s * 0.08, my); c.line_to(cx + s * 0.08, my)
        c.stroke()

def silla(c, cx, base, s, col=ROJO, alpha=1.0):
    with pushed(c, cx, base, 1, alpha):
        c.rectangle(cx - s * 0.05, base - s * 0.55, s * 0.1, s * 0.45); fill(c, (0.45, 0.47, 0.52))
        rrect(c, cx - s * 0.4, base - s * 0.12, s * 0.8, s * 0.1, s * 0.05); fill(c, (0.45, 0.47, 0.52))
        rrect(c, cx - s * 0.48, base - s * 0.8, s * 0.96, s * 0.3, s * 0.08); fill(c, tuple(v * 0.75 for v in col))
        rrect(c, cx - s * 0.38, base - s * 1.75, s * 0.76, s * 1.05, s * 0.12); fill(c, col)
        for sx in (-1, 1): rrect(c, cx + sx * s * 0.42 - s * 0.1, base - s * 1.05, s * 0.2, s * 0.35, s * 0.06); fill(c, tuple(v * 0.85 for v in col))

def tijeras(c, cx, cy, s, col=BLANCO, ang=0.0, abre=0.25):
    """tijeras: dos hojas que se cruzan en el eje, con argollas abajo"""
    c.save(); c.translate(cx, cy); c.rotate(ang); c.new_path()
    for sg in (-1, 1):
        c.save(); c.rotate(sg * abre)
        c.move_to(-s * 0.07, s * 0.05); c.line_to(0, -s * 0.62); c.line_to(s * 0.07, s * 0.05); c.close_path(); fill(c, col)
        c.move_to(0, s * 0.02); c.line_to(0, s * 0.22); c.set_source_rgb(*col); c.set_line_width(s * 0.08); c.stroke()
        c.new_sub_path(); c.arc(-sg * s * 0.06, s * 0.4, s * 0.15, 0, 2 * math.pi); c.set_line_width(s * 0.07); c.stroke()
        c.restore()
    c.new_sub_path(); c.arc(0, 0, s * 0.045, 0, 2 * math.pi); fill(c, (0.35, 0.35, 0.4))
    c.restore()

def maquina(c, cx, cy, s, ang=0.0, vib=0.0):
    c.save(); c.translate(cx + vib, cy); c.rotate(ang)
    rrect(c, -s * 0.22, -s * 0.55, s * 0.44, s * 1.1, s * 0.2); fill(c, (0.13, 0.13, 0.15))
    rrect(c, -s * 0.24, -s * 0.72, s * 0.48, s * 0.22, s * 0.04); fill(c, (0.72, 0.74, 0.78))
    for k in range(7): c.rectangle(-s * 0.21 + k * s * 0.065, -s * 0.8, s * 0.035, s * 0.1); fill(c, BLANCO)
    c.rectangle(-s * 0.22, -s * 0.05, s * 0.44, s * 0.06); fill(c, AMAR)
    circ(c, 0, -s * 0.22, s * 0.04, AMAR)
    c.restore()

def telefono(c, cx, cy, w, h, dibuja=None, mano=True, alpha=1.0, s=1.0, rot=0.0):
    with pushed(c, cx, cy, s, alpha, rot):
        x, y = cx - w / 2, cy - h / 2
        if mano:
            c.rectangle(cx - w * 0.28, cy + h * 0.3, w * 0.56, h * 0.9); fill(c, (0.22, 0.27, 0.42))
            rrect(c, cx - w * 0.38, cy + h * 0.18, w * 0.76, h * 0.38, w * 0.22); fill(c, PIEL)
        rrect(c, x - 10, y - 10, w + 20, h + 20, 64); fill(c, (0.05, 0.05, 0.06))
        rrect(c, x - 10, y - 10, w + 20, h + 20, 64); c.set_source_rgb(0.25, 0.26, 0.3); c.set_line_width(3); c.stroke()
        c.save(); rrect(c, x, y, w, h, 54); c.clip()
        c.rectangle(x, y, w, h); fill(c, (0.97, 0.97, 0.98))
        if dibuja: dibuja(c, x, y, w, h)
        c.restore()
        rrect(c, cx - w * 0.16, y + 12, w * 0.32, 30, 15); fill(c, (0.05, 0.05, 0.06))
        if mano:
            for k in range(4): rrect(c, x + w - 8, cy + h * 0.02 + k * 46, 44, 40, 18); fill(c, PIEL)
            rrect(c, x - 34, cy + h * 0.1, 50, 110, 22); fill(c, PIEL)

def burbuja(c, x, y, s, txt, lado='l', col=BLANCO, tcol=NEGRO, alpha=1.0, size=34):
    font(c, size, True); w = tw(c, txt) + 56; h = size + 40
    with pushed(c, x + (0 if lado == 'l' else w), y + h / 2, s, alpha):
        rrect(c, x, y, w, h, 26); fill(c, col)
        if lado == 'l': c.move_to(x + 10, y + h - 4); c.line_to(x - 12, y + h + 10); c.line_to(x + 34, y + h - 4)
        else: c.move_to(x + w - 10, y + h - 4); c.line_to(x + w + 12, y + h + 10); c.line_to(x + w - 34, y + h - 4)
        fill(c, col)
        text(c, txt, x + 28, y + h / 2 + size * 0.36, size, tcol, 1, True)
    return w, h

def numero(c, n, col, t, t0):
    p = back(ap(t, t0, 0.4))
    with pushed(c, 95, 280, p, cl((t - t0) / 0.15)):
        text(c, str(n), 95, 310, 110, col, 1, True, 'c', black=True)

def calendario(c, cx, cy, s, dia, col=(0.48, 0.38, 0.85), alpha=1.0, sc=1.0):
    with pushed(c, cx, cy, sc, alpha):
        rrect(c, cx - s / 2, cy - s / 2, s, s * 1.05, s * 0.12); fill(c, BLANCO)
        c.save(); rrect(c, cx - s / 2, cy - s / 2, s, s * 1.05, s * 0.12); c.clip(); c.rectangle(cx - s / 2, cy - s / 2, s, s * 0.3); fill(c, col); c.restore()
        text(c, dia, cx, cy - s * 0.27, s * 0.17, BLANCO, 1, True, 'c')
        for k in range(2): rrect(c, cx - s * 0.3 + k * s * 0.5, cy - s * 0.6, s * 0.1, s * 0.2, s * 0.05); fill(c, (0.3, 0.3, 0.35))

def reloj(c, cx, cy, r, t, alpha=1.0, col=BLANCO):
    with pushed(c, cx, cy, 1, alpha):
        circ(c, cx, cy, r, col); c.arc(cx, cy, r, 0, 2 * math.pi); c.set_source_rgb(0.2, 0.2, 0.25); c.set_line_width(r * 0.1); c.stroke()
        for a, l, wd in ((t * 2.0, r * 0.75, r * 0.07), (t * 0.17, r * 0.5, r * 0.1)):
            c.move_to(cx, cy); c.line_to(cx + math.sin(a) * l, cy - math.cos(a) * l); c.set_line_width(wd); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*NEGRO); c.stroke()
        circ(c, cx, cy, r * 0.08, ROJO)

def estrella(c, cx, cy, r, col=AMAR, a=1.0):
    c.move_to(cx, cy - r)
    for k in range(1, 10):
        ang = -math.pi / 2 + k * math.pi / 5; rr = r if k % 2 == 0 else r * 0.45
        c.line_to(cx + math.cos(ang) * rr, cy + math.sin(ang) * rr)
    c.close_path(); fill(c, col, a)

def check(c, cx, cy, r, col=(0.15, 0.72, 0.35), p=1.0):
    circ(c, cx, cy, r, col)
    c.move_to(cx - r * 0.45, cy); c.line_to(cx - r * 0.1, cy + r * 0.35); c.line_to(cx + r * 0.5, cy - r * 0.35)
    c.set_source_rgb(*BLANCO); c.set_line_width(r * 0.18); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()

def logo(c, cx, cy, w, alpha=1.0):
    k = w / LOGO.get_width()
    c.save(); c.translate(cx - w / 2, cy - LOGO.get_height() * k / 2); c.scale(k, k); c.set_source_surface(LOGO, 0, 0); c.paint_with_alpha(alpha); c.restore()

def portada(c, cx, cy, s=1.0, alpha=1.0, botones=0, boton_t=None, t=0):
    """tarjeta de portada de negocio (Barbería Norte)"""
    w, h = 700, 430 + botones * 96
    with pushed(c, cx, cy, s, alpha):
        x, y = cx - w / 2, cy - h / 2
        rrect(c, x, y, w, h, 34); fill(c, BLANCO)
        c.save(); rrect(c, x, y, w, h, 34); c.clip()
        g = cairo.LinearGradient(x, 0, x + w, 0); g.add_color_stop_rgb(0, 0.1, 0.02, 0.02); g.add_color_stop_rgb(1, *ROJO)
        c.rectangle(x, y, w, 150); c.set_source(g); c.fill(); c.restore()
        text(c, 'Portada de negocio', x + w - 34, y + 54, 26, BLANCO, 1, True, 'r')
        circ(c, x + 110, y + 160, 74, BLANCO); circ(c, x + 110, y + 160, 64, (0.15, 0.16, 0.2)); tijeras(c, x + 110, y + 160, 42, BLANCO, 0.0, 0.35)
        text(c, 'Barbería Norte', x + 205, y + 210, 46, NEGRO, 1, True)
        text(c, 'sumiago.com/@barberia', x + 207, y + 252, 28, ROJO, 1, True)
        # estrellas
        for k in range(5): estrella(c, x + 220 + k * 38, y + 300, 16)
        text(c, '4,9 · 128 reseñas', x + 420, y + 310, 26, GRIS, 1, True)
        by = y + 350
        rrect(c, x + 40, by, w - 80, 64, 32); fill(c, (0.15, 0.65, 0.35))
        text(c, 'Reserva por WhatsApp', cx, by + 42, 30, BLANCO, 1, True, 'c')
        labels = [('Reserva tu turno ahora', NEGRO), ('Ver cortes y precios', NEGRO), ('Martes de fade: 20% de descuento', ROJO)]
        for k in range(botones):
            yy = by + 96 + k * 96
            lab, col = labels[k % 3]
            sh = 0
            if boton_t is not None and k == 2:
                pp = ap(t, boton_t, 0.7); sh = math.sin(pp * math.pi * 6) * 0.06 * (1 - pp)
            with pushed(c, cx, yy + 32, 1 + (0.06 if (boton_t is not None and k == 2 and t > boton_t) else 0), 1, sh):
                rrect(c, x + 40, yy, w - 80, 64, 32); fill(c, col)
                text(c, lab, cx, yy + 42, 29, BLANCO, 1, True, 'c')

# ---------------- piezas extra ----------------
def qr(c, x, y, s, semilla=7, col=NEGRO, fondo_col=BLANCO):
    """código QR de mentira (decorativo), esquina superior izquierda en (x, y), lado s"""
    rnd = np.random.default_rng(semilla); n = 21; m = s / n
    c.rectangle(x - m, y - m, s + 2 * m, s + 2 * m); fill(c, fondo_col)
    g = rnd.random((n, n)) > 0.52
    for (fx, fy) in ((0, 0), (n - 7, 0), (0, n - 7)):
        g[fy:fy + 7, fx:fx + 7] = False
    for j in range(n):
        for i in range(n):
            if g[j, i]: c.rectangle(x + i * m, y + j * m, m + 0.5, m + 0.5)
    fill(c, col)
    for (fx, fy) in ((0, 0), (n - 7, 0), (0, n - 7)):
        c.rectangle(x + fx * m, y + fy * m, 7 * m, 7 * m); fill(c, col)
        c.rectangle(x + (fx + 1) * m, y + (fy + 1) * m, 5 * m, 5 * m); fill(c, fondo_col)
        c.rectangle(x + (fx + 2) * m, y + (fy + 2) * m, 3 * m, 3 * m); fill(c, col)

def tarjeta_sellos(c, x, y, w, llenos, total=10, nombre='Barbería Norte', premio='Corte gratis', t=0, t_ultimo=None, h=None):
    """tarjeta de sellos tipo Wallet (oscura) con círculos que se llenan"""
    h = h or w * 0.62
    rrect(c, x, y, w, h, w * 0.06); fill(c, (0.11, 0.12, 0.15))
    circ(c, x + w * 0.1, y + w * 0.1, w * 0.055, BLANCO); tijeras(c, x + w * 0.1, y + w * 0.1, w * 0.04, NEGRO, 0, 0.35)
    text(c, nombre, x + w * 0.19, y + w * 0.09, w * 0.055, BLANCO, 1, True)
    text(c, 'Tarjeta de sellos', x + w * 0.19, y + w * 0.14, w * 0.035, GRIS, 1, False)
    text(c, f'{llenos}/{total}', x + w * 0.93, y + w * 0.12, w * 0.07, VERDE, 1, True, 'r', black=True)
    per = total // 2; r = w * 0.048
    for k in range(total):
        cx = x + w * 0.12 + (k % per) * w * 0.17; cy = y + w * 0.27 + (k // per) * w * 0.14
        if k == total - 1:
            circ(c, cx, cy, r, (0.95, 0.45, 0.15)); estrella(c, cx, cy, r * 0.6, BLANCO); continue
        if k < llenos:
            sc = 1.0
            if t_ultimo is not None and k == llenos - 1: sc = back(ap(t, t_ultimo, 0.35))
            circ(c, cx, cy, r * sc, VERDE); tijeras(c, cx, cy, r * 0.75 * sc, NEGRO, 0.8, 0.35)
        else:
            c.new_sub_path(); c.arc(cx, cy, r, 0, 2 * math.pi); c.set_source_rgb(0.4, 0.42, 0.48); c.set_line_width(2); c.stroke()
    text(c, premio, x + w * 0.06, y + h - w * 0.04, w * 0.04, BLANCO, 1, True)

def notificacion(c, x, y, w, titulo, cuerpo, p=1.0, icono='S', hora='ahora'):
    with pushed(c, x + w / 2, y + 70, back(p), cl(p * 3)):
        rrect(c, x, y, w, 140, 30); fill(c, BLANCO, 0.97)
        rrect(c, x + 26, y + 32, 76, 76, 18); fill(c, ROJO); text(c, icono, x + 64, y + 86, 46, BLANCO, 1, True, 'c', black=True)
        text(c, f'{titulo} · {hora}', x + 126, y + 56, 24, GRIS, 1, True)
        text(c, cuerpo, x + 126, y + 102, 32, NEGRO, 1, True)

def comentario_dm(c, y, t, t_com, t_sumi, t_dm, negocio='barbería', palabra='SUMIAGO'):
    """barra de comentario donde se escribe la palabra + mensaje directo automático (cierre de varios videos)"""
    if t >= t_com:
        q = ease(ap(t, t_com, 0.35))
        with pushed(c, W / 2, y + 50, 1, q):
            rrect(c, 120, y, 840, 104, 52); fill(c, BLANCO)
            circ(c, 180, y + 52, 26, (0.85, 0.85, 0.88))
            n = int(cl((t - t_sumi + 0.25) / 0.5) * len(palabra))
            text(c, palabra[:n] if n else 'Añade un comentario…', 228, y + 66, 40 if n else 32, NEGRO if n else GRIS, 1, bool(n), black=bool(n))
            circ(c, 900, y + 52, 32, ROJO)
            c.move_to(890, y + 36); c.line_to(916, y + 52); c.line_to(890, y + 68); c.close_path(); fill(c, BLANCO)
    if t >= t_dm:
        q = back(ap(t, t_dm, 0.4)); y2 = y + 150
        with pushed(c, W / 2, y2 + 140, q):
            rrect(c, 120, y2, 840, 290, 34); fill(c, BLANCO)
            rrect(c, 160, y2 + 36, 64, 64, 14); fill(c, ROJO); text(c, 'S', 192, y2 + 82, 40, BLANCO, 1, True, 'c', black=True)
            text(c, 'Sumiago', 245, y2 + 64, 32, NEGRO, 1, True); text(c, 'Mensaje directo', 245, y2 + 96, 22, GRIS, 1, False)
            text(c, '¡Hola! Te enseño cómo quedaría', 160, y2 + 155, 32, NEGRO, 1, False)
            text(c, f'la portada de tu {negocio}', 160, y2 + 195, 32, NEGRO, 1, False)
            rrect(c, 160, y2 + 220, 370, 58, 29); fill(c, ROJO); text(c, 'Ver mi portada', 345, y2 + 259, 28, BLANCO, 1, True, 'c')
            rrect(c, 552, y2 + 220, 370, 58, 29); c.set_source_rgb(*ROJO); c.set_line_width(4); c.stroke()
            text(c, 'Otro negocio', 737, y2 + 259, 28, ROJO, 1, True, 'c')

def confeti(c, cx, cy, t, t0, n=40, radio=500, dur=1.4, semilla=3):
    if t < t0 or t > t0 + dur: return
    rnd = np.random.default_rng(semilla); q = (t - t0) / dur
    for k in range(n):
        a = rnd.uniform(0, 2 * math.pi); v = rnd.uniform(0.3, 1.0) * radio
        x = cx + math.cos(a) * v * ease(q); y = cy + math.sin(a) * v * ease(q) + 400 * q * q
        c.save(); c.translate(x, y); c.rotate(q * 8 + k); c.rectangle(-9, -5, 18, 10); c.restore()
        fill(c, [ROJO, AMAR, BLANCO, VERDE, ROSA][k % 5], 1 - q)

# ---------------- más estilos de subtítulos ----------------
def _chunk_actual(t, extra=0.15):
    ch = None
    for k in chunks:
        if k[0][0] - 0.05 <= t < k[-1][1] + extra: ch = k
    if ch is None or t > T.starts[-1] + durs[-1]: return None
    return ch

def subs_centro(c, t, y=1640, size=62, clave=ROJO, caja_clave=(0.35, 0.36, 0.4)):
    """bloque centrado abajo; palabra clave dentro de una cajita gris (estilo Día 80)"""
    ch = _chunk_actual(t)
    if not ch: return
    full = [(w, _limpia(w[2]) in KEY) for w in ch]; sp = 18; font(c, size, True, True)
    ws = [tw(c, _disp(w[2])) for w, k in full]; total = sum(ws) + sp * (len(ws) - 1)
    p0 = ease(ap(t, ch[0][0] - 0.05, 0.18)); x = W / 2 - total / 2
    with pushed(c, W / 2, y, lerp(0.85, 1, back(p0)), p0):
        for (w, k), ww in zip(full, ws):
            if k and t >= w[0] - 0.04:
                rrect(c, x - 12, y - size * 0.86, ww + 24, size * 1.2, 14); fill(c, caja_clave, 0.9)
            c.save(); c.set_source_rgba(0, 0, 0, 0.45); font(c, size, True, True); c.move_to(x + 3, y + 4); c.show_text(_disp(w[2])); c.restore()
            text(c, _disp(w[2]), x, y, size, BLANCO, 1, True, black=True)
            x += ww + sp

def subs_caja(c, t, y=1650, size=56, voz_blanca=('A', 'P'), etiquetas=None):
    """caja centrada: blanca con texto negro para diálogo y gris oscura para el narrador (estilo Día 82).
    etiquetas = {'A': 'ALFONZO', ...} pone el nombre encima de la caja."""
    ch = _chunk_actual(t, 0.25)
    if not ch: return
    s = ' '.join(_disp(w[2]) for w in ch); v = T.voz[ch[0][3]]
    blanca = v in voz_blanca
    font(c, size, True, True); ww = tw(c, s); bw, bh = ww + 56, size * 1.45
    p = back(ap(t, ch[0][0] - 0.05, 0.25))
    with pushed(c, W / 2, y, p):
        c.save(); rrect(c, W / 2 - bw / 2 + 4, y - bh / 2 + 8, bw, bh, 22); fill(c, (0, 0, 0), 0.35); c.restore()
        rrect(c, W / 2 - bw / 2, y - bh / 2, bw, bh, 22); fill(c, BLANCO if blanca else (0.25, 0.26, 0.3), 1 if blanca else 0.92)
        text(c, s, W / 2, y + size * 0.36, size, NEGRO if blanca else BLANCO, 1, True, 'c', black=True)
        if etiquetas and v in etiquetas:
            text(c, etiquetas[v], W / 2, y - bh / 2 - 14, 24, (0.85, 0.85, 0.88), 0.9, True, 'c')

def subs_progresivo(c, t, y=1600, size=50, clave=AMAR, x0=None):
    """las palabras aparecen una a una (gris → blanco); clave en amarillo (estilo Día 84)"""
    ch = _chunk_actual(t)
    if not ch: return
    font(c, size, True); sp = 14
    ws = [tw(c, _disp(w[2])) for w in ch]; total = sum(ws) + sp * (len(ws) - 1)
    x = (W / 2 - total / 2) if x0 is None else x0
    for w, ww in zip(ch, ws):
        if t >= w[0] - 0.3:
            k = _limpia(w[2]) in KEY; on = t >= w[0]
            col = clave if k else BLANCO
            text(c, _disp(w[2]), x, y, size, col if on else GRIS, 1 if on else 0.55, True)
        x += ww + sp

# ---------------- bucle de render ----------------
def correr(escenas, fondo, subs, marca_borrador=True, extra=None):
    """escenas: lista de funciones e(c, t, lt), una por línea del guion. fondo(c, t). subs(c, t).
    extra(c, t, i, lt) se dibuja encima de todo (opcional)."""
    def frame(f):
        t = f / FPS
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
        i, lt = T.scene(t)
        fondo(c, t, i) if fondo.__code__.co_argcount >= 3 else fondo(c, t)
        z = 1 + 0.04 * (1 - ease(lt / 0.3)) if i > 0 else 1
        with pushed(c, W / 2, H / 2, z):
            escenas[i](c, t, lt)
        if subs: subs(c, t)
        if extra: extra(c, t, i, lt)
        if T.BORRADOR and marca_borrador:
            text(c, 'BORRADOR SIN VOZ', W / 2, H - 40, 30, ROJO, 0.8, True, 'c')
        return surf
    def to_rgb(surf):
        a = np.ndarray((H, W, 4), np.uint8, surf.get_data())
        return a[:, :, [2, 1, 0]].copy()
    modo = sys.argv[1] if len(sys.argv) > 1 else ''
    if modo == 'test':
        from PIL import Image
        for s in sys.argv[2:]:
            Image.fromarray(to_rgb(frame(int(float(s) * FPS)))).save(f'test_{float(s):05.1f}.jpg', quality=88)
            print('test', s)
    elif modo == 'seg':
        a, b, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        for f in range(a, b):
            p.stdin.write(to_rgb(frame(f)).tobytes())
            if f % 150 == 0: print(f, '/', b, flush=True)
        p.stdin.close(); p.wait()
    elif modo == 'total':
        print(int(T.TOTAL * FPS))
    else:
        print('uso: render.py test S1 S2 ... | seg INI FIN salida.mp4 | total')
