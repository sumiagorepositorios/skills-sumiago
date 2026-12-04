"""Render del video "El regalo de Pedrito" (Día 82) en 1080x1920 a 30 fps, dibujado con cairo.
Uso (desde la carpeta de trabajo, donde están voice.wav y durs.json):
  python render.py test 2 10 20 ...      -> imágenes test_XX.jpg en esos segundos
  python render.py seg INI FIN salida.mp4  -> cuadros INI..FIN-1 en un mp4 sin sonido
  python render.py total                   -> número total de cuadros
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from motor import *
import motor as M

CAMISA = (0.55, 0.34, 0.2); CAMISA2 = (0.36, 0.2, 0.11)
PIEL_A = (0.66, 0.45, 0.3); PIEL_P = (0.76, 0.55, 0.38)
AZUL_P = (0.2, 0.45, 0.85); TRAJE = (0.12, 0.15, 0.3)
NOCHE = (0.1, 0.14, 0.32)

# ---------------- personajes ----------------
def cara(c, cx, cy, s, piel, pelo, bigote=False, expr='neutro', cerrados=False, lagrima=0.0, boca=0.0):
    for sx in (-1, 1): circ(c, cx + sx * s * 0.5, cy + s * 0.05, s * 0.12, piel)
    rrect(c, cx - s * 0.48, cy - s * 0.55, s * 0.96, s * 1.12, s * 0.3); fill(c, piel)
    c.move_to(cx - s * 0.52, cy - s * 0.1); c.curve_to(cx - s * 0.6, cy - s * 0.78, cx + s * 0.6, cy - s * 0.78, cx + s * 0.52, cy - s * 0.1)
    c.curve_to(cx + s * 0.3, cy - s * 0.4, cx - s * 0.3, cy - s * 0.4, cx - s * 0.52, cy - s * 0.1); fill(c, pelo)
    ey = cy - s * 0.02
    for sx in (-1, 1):
        ex = cx + sx * s * 0.2
        if cerrados:
            c.new_sub_path(); c.arc(ex, ey, s * 0.07, 0.15 * math.pi, 0.85 * math.pi); c.set_source_rgb(0.15, 0.1, 0.08); c.set_line_width(s * 0.03); c.stroke()
        else:
            circ(c, ex, ey, s * 0.09, BLANCO); circ(c, ex, ey + s * 0.01, s * 0.05, (0.15, 0.1, 0.08))
        # cejas
        inc = {'triste': 0.1, 'reza': 0.1, 'feliz': 0.03, 'sorpresa': 0.06}.get(expr, 0.0)
        c.move_to(ex - s * 0.1, ey - s * 0.15 - sx * inc * s); c.line_to(ex + s * 0.1, ey - s * 0.15 + sx * inc * s)
        c.set_source_rgb(0.1, 0.07, 0.06); c.set_line_width(s * 0.04); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    my = cy + s * 0.3
    if bigote:
        c.move_to(cx - s * 0.18, my - s * 0.06); c.curve_to(cx - s * 0.08, my - s * 0.14, cx + s * 0.08, my - s * 0.14, cx + s * 0.18, my - s * 0.06)
        c.curve_to(cx + s * 0.08, my - s * 0.08, cx - s * 0.08, my - s * 0.08, cx - s * 0.18, my - s * 0.06); fill(c, pelo)
    c.set_source_rgb(0.42, 0.12, 0.1); c.set_line_width(s * 0.035); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if boca > 0.05 or expr == 'sorpresa':
        b = max(boca, 0.5 if expr == 'sorpresa' else 0)
        c.save(); c.translate(cx, my + s * 0.02); c.scale(1, 0.4 + b); c.arc(0, 0, s * 0.08, 0, 2 * math.pi); c.restore(); fill(c, (0.4, 0.1, 0.1))
    elif expr in ('feliz',):
        c.new_sub_path(); c.arc(cx, my - s * 0.04, s * 0.12, 0.15 * math.pi, 0.85 * math.pi); c.stroke()
    elif expr in ('triste', 'reza'):
        c.new_sub_path(); c.arc(cx, my + s * 0.08, s * 0.1, 1.2 * math.pi, 1.8 * math.pi); c.stroke()
    else:
        c.move_to(cx - s * 0.08, my); c.line_to(cx + s * 0.08, my); c.stroke()
    if lagrima > 0:
        y = ey + s * 0.1 + lagrima * s * 0.35
        c.save(); c.translate(cx + s * 0.22, y); c.move_to(0, -s * 0.05); c.curve_to(s * 0.04, 0, s * 0.04, s * 0.04, 0, s * 0.04)
        c.curve_to(-s * 0.04, s * 0.04, -s * 0.04, 0, 0, -s * 0.05); c.restore(); fill(c, (0.6, 0.85, 1.0), 1 - lagrima * 0.5)

def camisa_cuadros(c, x, y, w, h, r):
    c.save(); rrect(c, x, y, w, h, r); c.clip()
    c.rectangle(x, y, w, h); fill(c, CAMISA)
    for k in range(int(w / 40) + 2): c.rectangle(x + k * 40, y, 12, h); fill(c, CAMISA2, 0.55)
    for k in range(int(h / 40) + 2): c.rectangle(x, y + k * 40, w, 12); fill(c, CAMISA2, 0.55)
    c.restore()

def alfonzo(c, cx, base, s, expr='neutro', traje=False, cerrados=False, lagrima=0.0, boca=0.0, manos=False):
    """busto de Alfonzo; s = ancho de la cara"""
    bw, bh = s * 2.1, s * 1.3; by = base - bh
    if traje:
        rrect(c, cx - bw / 2, by, bw, bh + 40, s * 0.5); fill(c, TRAJE)
        c.move_to(cx - s * 0.2, by); c.line_to(cx, by + s * 0.5); c.line_to(cx + s * 0.2, by); fill(c, BLANCO)
        c.move_to(cx - s * 0.06, by + s * 0.05); c.line_to(cx + s * 0.06, by + s * 0.05); c.line_to(cx + s * 0.04, by + s * 0.45); c.line_to(cx, by + s * 0.52)
        c.line_to(cx - s * 0.04, by + s * 0.45); c.close_path(); fill(c, ROJO)
    else:
        camisa_cuadros(c, cx - bw / 2, by, bw, bh + 40, s * 0.5)
    c.rectangle(cx - s * 0.18, by - s * 0.3, s * 0.36, s * 0.4); fill(c, PIEL_A)
    if manos:
        for sx in (-1, 1): rrect(c, cx + sx * s * 0.05 - s * 0.1, by - s * 0.05, s * 0.2, s * 0.5, s * 0.1); fill(c, PIEL_A)
    cara(c, cx, by - s * 0.75, s, PIEL_A, PELO_N, True, expr, cerrados, lagrima, boca)

def pedrito(c, cx, base, s, expr='feliz', gorro=False, cerrados=False, boca=0.0):
    bw, bh = s * 1.7, s * 1.0; by = base - bh
    rrect(c, cx - bw / 2, by, bw, bh + 40, s * 0.4); fill(c, AZUL_P)
    c.rectangle(cx - s * 0.14, by - s * 0.25, s * 0.28, s * 0.3); fill(c, PIEL_P)
    cara(c, cx, by - s * 0.68, s, PIEL_P, PELO_N, False, expr, cerrados, 0, boca)
    if gorro:
        hx, hy = cx + s * 0.1, by - s * 1.2
        c.move_to(hx - s * 0.3, hy + s * 0.05); c.line_to(hx + s * 0.05, hy - s * 0.55); c.line_to(hx + s * 0.32, hy + s * 0.02); c.close_path(); fill(c, ROJO)
        for k in range(3):
            c.move_to(hx - s * 0.22 + k * 0.14 * s, hy - s * 0.02 - k * 0.15 * s); c.line_to(hx - s * 0.05 + k * 0.12 * s, hy - k * 0.15 * s - s * 0.05)
            c.set_source_rgb(*AMAR); c.set_line_width(s * 0.05); c.stroke()
        circ(c, hx + s * 0.05, hy - s * 0.57, s * 0.07, AMAR)

def hablando(t, voz_linea):
    i, _ = T.scene(t)
    return (0.35 + 0.35 * abs(math.sin(t * 13))) if T.voz[i] == voz_linea and any(a <= t < b for a, b, w, li in words if li == i) else 0.0

def titulo(c, l1, l2, y, p, col2=ROJO):
    with pushed(c, W / 2, y, back(p), cl(p * 3)):
        font(c, 64, True, True); w1 = tw(c, l1); w2 = tw(c, l2) + 30
        text(c, l1, W / 2, y, 64, BLANCO, 1, True, 'c', black=True)
        rrect(c, W / 2 - w2 / 2, y + 16, w2, 84, 8); fill(c, col2); text(c, l2, W / 2, y + 82, 64, BLANCO, 1, True, 'c', black=True)

def italica(c, s, x, y, size, a=1.0):
    c.select_font_face('serif', cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
    w = c.text_extents(s).x_advance; c.move_to(x - w / 2, y); c.set_source_rgba(1, 1, 1, a); c.show_text(s)

# ---------------- fondos ----------------
def ventana(c, x, y, w, h, noche=True, luna=True, t=0):
    rrect(c, x - 14, y - 14, w + 28, h + 28, 6); fill(c, (0.75, 0.75, 0.8))
    c.rectangle(x, y, w, h); fill(c, (0.05, 0.08, 0.22) if noche else (0.6, 0.8, 0.95))
    if noche:
        rnd = np.random.default_rng(5)
        for k in range(18): circ(c, x + rnd.uniform(10, w - 10), y + rnd.uniform(10, h - 10), 2.5, BLANCO, 0.5 + 0.5 * math.sin(t * 2 + k))
        if luna: circ(c, x + w * 0.62, y + h * 0.32, w * 0.16, (1, 0.97, 0.85)); circ(c, x + w * 0.7, y + h * 0.27, w * 0.15, (0.05, 0.08, 0.22))
    c.rectangle(x + w / 2 - 6, y, 12, h); fill(c, (0.75, 0.75, 0.8)); c.rectangle(x, y + h / 2 - 6, w, 12); fill(c, (0.75, 0.75, 0.8))

def fondo82(c, t, i):
    if i == 0:
        c.set_source_rgb(0.1, 0.07, 0.05); c.paint()
        g = cairo.RadialGradient(W / 2, 1100, 20, W / 2, 1100, 900); g.add_color_stop_rgba(0, 1, 0.7, 0.3, 0.4 + 0.05 * math.sin(t * 9)); g.add_color_stop_rgba(1, 1, 0.6, 0.2, 0)
        c.set_source(g); c.paint()
    elif i == 1:
        c.set_source_rgb(0.62, 0.64, 0.7); c.paint(); c.rectangle(0, 1250, W, H); fill(c, (0.4, 0.4, 0.44))
    elif i in (2, 3):
        c.set_source_rgb(0.42, 0.36, 0.33); c.paint(); ventana(c, 120, 260, 300, 420, False)
        c.rectangle(560, 300, 260, 180); fill(c, (0.6, 0.55, 0.5)); c.rectangle(0, 1450, W, H); fill(c, (0.3, 0.24, 0.2))
    elif i in (4, 5, 6, 8):
        c.set_source_rgb(*NOCHE); c.paint(); ventana(c, 560, 380, 300, 420, True, True, t)
        c.rectangle(0, 1450, W, H); fill(c, (0.18, 0.3, 0.6)); c.rectangle(0, 1440, W, 22); fill(c, (0.85, 0.88, 0.95))
    elif i in (7, 9, 10, 11):
        c.set_source_rgb(0.1, 0.02, 0.03); c.paint()
        g = cairo.RadialGradient(W / 2, 900, 50, W / 2, 900, 900); g.add_color_stop_rgba(0, 0.5, 0.03, 0.03, 0.9); g.add_color_stop_rgba(1, 0.1, 0, 0, 0)
        c.set_source(g); c.paint()
    elif i in (12, 13):
        c.set_source_rgb(0.06, 0.06, 0.07); c.paint()
        c.set_source_rgba(1, 1, 1, 0.04); c.set_line_width(1)
        for k in range(0, H, 90): c.move_to(0, k); c.line_to(W, k)
        c.stroke()
    elif i == 14:
        c.set_source_rgb(0.55, 0.78, 0.95); c.paint(); circ(c, 540, 260, 70, (1, 0.95, 0.7))
        for x, col, hh in ((0, (0.95, 0.75, 0.3), 700), (380, (0.95, 0.85, 0.6), 600), (720, (0.6, 0.85, 0.6), 650)):
            c.move_to(x, 1450 - hh); c.line_to(x + 180, 1450 - hh - 160); c.line_to(x + 360, 1450 - hh); c.close_path(); fill(c, ROJO if x != 720 else (0.35, 0.55, 0.85))
            c.rectangle(x + 20, 1450 - hh, 320, hh); fill(c, col)
        c.rectangle(0, 1450, W, H); fill(c, (0.45, 0.45, 0.48))
    else:
        g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.72, 0.72, 0.75); g.add_color_stop_rgb(1, 0.55, 0.55, 0.58); c.set_source(g); c.paint()
        c.rectangle(0, 1450, W, H); fill(c, (0.36, 0.3, 0.27))

# ---------------- teléfono de la app ----------------
def app_tel(c, dib, a=1.0, cy=960, s=1.0):
    telefono(c, W / 2, cy, 520, 980, dib, False, a, s)

def campo(c, x, y, w, etq, val, n):
    rrect(c, x, y, w, 84, 12); fill(c, (0.95, 0.95, 0.96))
    text(c, etq, x + 16, y + 28, 18, GRIS, 1, False); text(c, val[:n], x + 16, y + 66, 28, NEGRO, 1, True)

# ---------------- escenas ----------------
def e0(c, t, lt):
    s = 640; z = lerp(1.25, 1.0, ease(lt / 3))
    with pushed(c, W / 2, 900, z):
        cara(c, W / 2, 760, s, PIEL_A, PELO_N, True, 'triste', boca=hablando(t, 'A'))
    # cupcake con vela 6
    x, y = W / 2, 1250
    c.move_to(x - 170, y); c.line_to(x + 170, y); c.line_to(x + 130, y + 230); c.line_to(x - 130, y + 230); c.close_path(); fill(c, (0.85, 0.55, 0.35))
    for k in range(5): c.rectangle(x - 140 + k * 70, y + 10, 14, 210); fill(c, (0.7, 0.42, 0.25))
    c.new_sub_path(); c.arc(x, y, 175, math.pi, 2 * math.pi); fill(c, (0.98, 0.93, 0.92))
    for (dx, dy, col) in ((-80, -60, ROJO), (40, -90, (0.3, 0.5, 0.95)), (100, -40, AMAR)): circ(c, x + dx, y + dy, 14, col)
    text(c, '6', x, y - 110, 200, ROSA, 1, True, 'c', black=True)
    fl = 1 + 0.12 * math.sin(t * 14)
    c.save(); c.translate(x, y - 330); c.scale(1, fl); c.move_to(0, -60); c.curve_to(30, -10, 22, 30, 0, 30); c.curve_to(-22, 30, -30, -10, 0, -60); c.restore(); fill(c, AMAR)
    font(c, 60, True, True)
    if lt < durs[0]:
        p = ease(ap(t, EV['seis0'], 0.35))
        with pushed(c, W / 2, 260, 1, p):
            w1 = text(c, 'HOY CUMPLE ', 140, 270, 60, BLANCO, 1, True, black=True)
            rrect(c, 140 + w1 - 6, 212, 290, 76, 8); fill(c, ROJO); text(c, '6 AÑOS', 140 + w1 + 8, 270, 60, BLANCO, 1, True, black=True)
        if t >= EV['centavo0'] - 0.8: italica(c, 'y no tengo ni un centavo', W / 2, 360, 44, ease(ap(t, EV['centavo0'] - 0.8, 0.4)))

def e1(c, t, lt):
    ox = -ease(cl(lt / max(1, durs[1]))) * 900
    c.save(); c.translate(ox, 0)
    for k, n in enumerate(('TALLER', 'OBRA', 'MUEBLERÍA')):
        x = 140 + k * 620
        rrect(c, x, 560, 460, 700, 6); fill(c, (0.58, 0.5, 0.42) if k != 1 else (0.66, 0.58, 0.42))
        rrect(c, x + 120, 820, 220, 440, 6); fill(c, (0.22, 0.2, 0.2)); circ(c, x + 310, 1050, 10, AMAR)
        rrect(c, x + 60, 600, 340, 90, 8); fill(c, (0.12, 0.12, 0.14)); text(c, n, x + 230, 662, 46, BLANCO, 1, True, 'c', black=True)
        if t >= EV['nunca1'] - 0.4 + k * 0.15:
            with pushed(c, x + 230, 760, back(ap(t, EV['nunca1'] - 0.4 + k * 0.15, 0.35)), 1, -0.12):
                rrect(c, x + 30, 720, 400, 80, 8); fill(c, BLANCO); rrect(c, x + 30, 720, 400, 80, 8); c.set_source_rgb(*ROJO); c.set_line_width(5); c.stroke()
                text(c, 'NO HAY TRABAJO', x + 230, 774, 40, ROJO, 1, True, 'c', black=True)
    c.restore()
    alfonzo(c, W / 2, 1600, 300, 'triste', lagrima=0)
    titulo(c, 'CARPINTERO', 'SIN TRABAJO', 270, ap(t, EV['carp1'], 0.4))

def e23(c, t, lt, i):
    alfonzo(c, 330, 1650, 380, 'triste', boca=hablando(t, 'A'))
    py = 1650 + (20 * abs(math.sin(t * 8)) if i == 2 else 0)
    pedrito(c, 820, py, 260, 'feliz' if i == 2 else ('triste' if t > EV['no3'] + 0.3 else 'sorpresa'), True, boca=hablando(t, 'P'))
    for k, (dx, col) in enumerate(((-120, ROJO), (40, (0.3, 0.55, 0.95)))):
        bx = 900 + dx; by = 640 + 18 * math.sin(t * 2 + k)
        c.move_to(bx, by + 80); c.line_to(bx + 10, by + 420); c.set_source_rgb(0.9, 0.9, 0.9); c.set_line_width(3); c.stroke()
        c.save(); c.translate(bx, by); c.scale(0.85, 1); c.arc(0, 0, 90, 0, 2 * math.pi); c.restore(); fill(c, col)
    if i == 3 and t >= EV['no3']:
        with pushed(c, 330, 520, back(ap(t, EV['no3'], 0.35))):
            rrect(c, 160, 480, 340, 70, 14); fill(c, BLANCO); text(c, 'bolsillos vacíos', 330, 526, 32, NEGRO, 1, True, 'c')

def e2(c, t, lt): e23(c, t, lt, 2)
def e3(c, t, lt): e23(c, t, lt, 3)

def e4(c, t, lt):
    alfonzo(c, W / 2, 1520, 360, 'triste', lagrima=ease(ap(t, EV['corazon4'], 1.5)) if t >= EV['corazon4'] else 0)
    italica(c, 'Esa noche…', 300, 300, 70, ease(ap(lt, 0, 0.6)))

def e5(c, t, lt):
    alfonzo(c, W / 2, 1520, 380, 'reza', cerrados=t < EV['oport5'], manos=True, lagrima=cl((lt % 2.2) / 2.2), boca=hablando(t, 'A'))
    if t >= EV['oport5'] - 0.1:
        with pushed(c, W / 2, 330, back(ap(t, EV['oport5'] - 0.1, 0.4))):
            text(c, 'UNA', W / 2, 300, 72, BLANCO, 1, True, 'c', black=True)
            rrect(c, W / 2 - 330, 320, 660, 92, 8); fill(c, ROJO); text(c, 'OPORTUNIDAD', W / 2, 392, 72, BLANCO, 1, True, 'c', black=True)

def e6(c, t, lt):
    k = ease(ap(t, EV['celular6'] - 0.3, 0.8))
    if t < EV['video6']:
        alfonzo(c, W / 2, 1520, 360, 'triste')
        with pushed(c, W / 2, lerp(1700, 1200, k), 1):
            rrect(c, W / 2 - 80, lerp(1700, 1200, k) - 150, 160, 300, 24); fill(c, (0.05, 0.05, 0.06))
            g = cairo.RadialGradient(W / 2, lerp(1700, 1200, k), 10, W / 2, lerp(1700, 1200, k), 400); g.add_color_stop_rgba(0, 1, 0.9, 0.9, 0.3); g.add_color_stop_rgba(1, 1, 0.9, 0.9, 0)
            c.set_source(g); c.paint()
    else:
        q = ease(ap(t, EV['video6'], 0.6))
        app_tel(c, lambda c, x, y, w, h: (c.rectangle(x, y, w, h), fill(c, (0.25, 0.02, 0.03)), logo(c, x + w / 2, y + 300, 300)), q, 960, lerp(0.4, 1, q))

def pantalla_video(c, x, y, w, h, t):
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, 0.3, 0.02, 0.03); g.add_color_stop_rgb(1, 0.06, 0.02, 0.02); c.rectangle(x, y, w, h); c.set_source(g); c.fill()
    text(c, '▶ Video · Sumiago', x + 30, y + 80, 22, BLANCO, 0.8, True)
    rrect(c, x + 90, y + 120, w - 180, 130, 26); fill(c, BLANCO); logo(c, x + w / 2, y + 185, w - 230)
    if t >= EV['red7']:
        text(c, 'La red social de negocios', x + w / 2, y + 310, 30, BLANCO, 1, True, 'c', black=True)
        rrect(c, x + w / 2 - 150, y + 324, 300, 44, 8); fill(c, ROJO); text(c, 'INTERNACIONAL', x + w / 2, y + 357, 28, BLANCO, 1, True, 'c', black=True)
    for k, (n, e) in enumerate((('Marketplace', 'market7'), ('Tienda online', 'tienda7'), ('Portada de negocios', 'portada7'), ('Cursos', 'cursos7'), ('Gana compartiendo', 'compar7'))):
        if t < EV[e] - 0.1: continue
        q = back(ap(t, EV[e] - 0.1, 0.3)); yy = y + 400 + k * 84
        with pushed(c, x + w / 2, yy + 32, q):
            rrect(c, x + 40, yy, w - 80, 66, 12); fill(c, BLANCO); text(c, n, x + 70, yy + 44, 28, NEGRO, 1, True)
    if t >= EV['registra7'] - 0.1:
        with pushed(c, x + w / 2, y + h - 110, back(ap(t, EV['registra7'] - 0.1, 0.35)) * (1 + 0.04 * math.sin(t * 8))):
            rrect(c, x + 60, y + h - 150, w - 120, 80, 40); fill(c, ROJO); text(c, '¡REGÍSTRATE GRATIS!', x + w / 2, y + h - 98, 32, BLANCO, 1, True, 'c', black=True)

def e7(c, t, lt): app_tel(c, lambda c, x, y, w, h: pantalla_video(c, x, y, w, h, t))

def e8(c, t, lt):
    g = cairo.RadialGradient(W / 2, 1300, 20, W / 2, 1300, 600); g.add_color_stop_rgba(0, 1, 0.9, 0.9, 0.25); g.add_color_stop_rgba(1, 1, 0.9, 0.9, 0); c.set_source(g); c.paint()
    alfonzo(c, W / 2, 1600, 420, 'sorpresa' if t < EV['perder8'] else 'feliz', boca=hablando(t, 'A'))
    text(c, '¿Gratis?', W / 2, 360, 96, BLANCO, ease(ap(lt, 0, 0.3)), True, 'c', black=True)

def e9(c, t, lt):
    def scr(c, x, y, w, h):
        c.rectangle(x, y, w, h); fill(c, BLANCO); c.rectangle(x, y, w, 150); fill(c, ROJO)
        text(c, 'Crear cuenta gratis', x + 34, y + 110, 34, BLANCO, 1, True, black=True)
        n = int(max(0, t - L(9)) * 14)
        campo(c, x + 30, y + 180, w - 60, 'Nombre', 'Alfonzo', n); campo(c, x + 30, y + 280, w - 60, 'Oficio', 'Carpintero', max(0, n - 7))
        campo(c, x + 30, y + 380, w - 60, 'Correo', 'alfonzo@correo.com', max(0, n - 17))
        if t >= EV['peso9'] - 0.2:
            with pushed(c, x + w / 2, y + 520, back(ap(t, EV['peso9'] - 0.2, 0.35))):
                rrect(c, x + 30, y + 490, w - 60, 64, 32); fill(c, (0.15, 0.65, 0.35)); text(c, '✓ Registrado sin pagar', x + w / 2, y + 532, 28, BLANCO, 1, True, 'c', black=True)
        if t >= EV['membre9']:
            q = back(ap(t, EV['membre9'], 0.35))
            with pushed(c, x + w / 2, y + 640, q):
                rrect(c, x + 30, y + 590, (w - 80) / 2, 100, 14); fill(c, NEGRO); text(c, 'Mensual', x + 30 + (w - 80) / 4, y + 650, 28, BLANCO, 1, True, 'c', black=True)
                rrect(c, x + 50 + (w - 80) / 2, y + 590, (w - 80) / 2, 100, 14); fill(c, AMAR); text(c, 'Anual', x + 50 + 3 * (w - 80) / 4, y + 650, 28, NEGRO, 1, True, 'c', black=True)
        if t >= EV['gratis9'] - 0.3:
            with pushed(c, x + w / 2, y + 760, back(ap(t, EV['gratis9'] - 0.3, 0.35))):
                rrect(c, x + 30, y + 720, w - 60, 80, 40); fill(c, (0.15, 0.65, 0.35)); text(c, 'Empezar con lo GRATIS', x + w / 2, y + 772, 30, BLANCO, 1, True, 'c', black=True)
    app_tel(c, scr, ease(ap(lt, 0, 0.35)))

def herramientas(c, x, y, w, h, t, msg=False):
    c.rectangle(x, y, w, h); fill(c, BLANCO); c.rectangle(x, y, w, 150); fill(c, NEGRO)
    text(c, 'Mis herramientas', x + 34, y + 110, 34, BLANCO, 1, True, black=True)
    if t >= EV['muebles10'] - 0.2 or msg:
        rrect(c, x + 30, y + 190, w - 60, 130, 16); fill(c, (0.95, 0.95, 0.96))
        c.rectangle(x + 60, y + 225, 90, 18); fill(c, (0.55, 0.35, 0.2)); c.rectangle(x + 68, y + 243, 12, 50); fill(c, (0.55, 0.35, 0.2)); c.rectangle(x + 130, y + 243, 12, 50); fill(c, (0.55, 0.35, 0.2))
        text(c, 'Mesa de roble', x + 175, y + 245, 28, NEGRO, 1, True); text(c, 'Marketplace', x + 175, y + 282, 22, GRIS, 1, False)
    if t >= EV['portada10'] - 0.2 or msg:
        rrect(c, x + 30, y + 340, w - 60, 130, 16); fill(c, (0.95, 0.95, 0.96)); circ(c, x + 100, y + 405, 36, ROJO)
        text(c, 'sumiago.com/@alfonzo', x + 155, y + 400, 26, NEGRO, 1, True); text(c, 'Portada de negocios', x + 155, y + 436, 22, GRIS, 1, False)
    if t >= EV['enlace10'] - 0.2 or msg:
        for k, col in enumerate(((0.15, 0.7, 0.35), (0.2, 0.4, 0.85), (0.85, 0.25, 0.55), (0.1, 0.1, 0.1))):
            circ(c, x + w / 2 - 150 + k * 100, y + 540, 36, col)
            c.new_sub_path(); c.arc(x + w / 2 - 150 + k * 100, y + 540, 14, 0, 2 * math.pi); c.set_source_rgb(*BLANCO); c.set_line_width(4); c.stroke()
        text(c, 'Enlace compartido', x + w / 2, y + 625, 26, ROJO, 1, True, 'c')
    if msg:
        q = back(ap(t, EV['escri11'] - 0.3, 0.4))
        with pushed(c, x + w / 2, y + 130, q):
            rrect(c, x + 20, y + 60, w - 40, 150, 22); fill(c, BLANCO); rrect(c, x + 20, y + 60, w - 40, 150, 22); c.set_source_rgb(0.15, 0.7, 0.35); c.set_line_width(5); c.stroke()
            circ(c, x + 80, y + 135, 30, (0.15, 0.7, 0.35)); text(c, 'Nuevo mensaje · Marketplace', x + 130, y + 120, 24, NEGRO, 1, True)
            text(c, '"Quiero una mesa y 4 sillas"', x + 130, y + 162, 26, NEGRO, 1, False)

def e10(c, t, lt): app_tel(c, lambda c, x, y, w, h: herramientas(c, x, y, w, h, t), ease(ap(lt, 0, 0.35)))

def e11(c, t, lt):
    c.set_source_rgb(0.96, 0.96, 0.97); c.paint()
    app_tel(c, lambda c, x, y, w, h: herramientas(c, x, y, w, h, t, True), 1, 660, 0.62)
    alfonzo(c, W / 2, 1760, 280, 'feliz', boca=hablando(t, 'A'))

def red(c, cx, cy, t, t0, n=12):
    circ(c, cx, cy, 44, ROJO); circ(c, cx, cy, 30, BLANCO); circ(c, cx, cy, 20, ROJO)
    for k in range(n):
        tk = t0 + k * 0.08
        if t < tk: continue
        a = k * 2 * math.pi / n; x = cx + math.cos(a) * 160; y = cy + math.sin(a) * 160; q = back(ap(t, tk, 0.3))
        c.move_to(cx, cy); c.line_to(x, y); c.set_source_rgba(*ROJO, 0.7); c.set_line_width(4); c.stroke()
        with pushed(c, x, y, q): circ(c, x, y, 26, AMAR); circ(c, x, y - 5, 9, PIEL_A); c.new_sub_path(); c.arc(x, y + 12, 12, math.pi, 2 * math.pi); fill(c, PIEL_A)

def grafica(c, t, t0, d, pts, x0=120, y0=1500, w=840, h=700, col=(0.15, 0.75, 0.35)):
    q = ease(ap(t, t0, d)); n = len(pts) - 1
    c.move_to(x0, y0 - pts[0] * h)
    for k in range(1, len(pts)):
        f = cl(q * n - (k - 1))
        if f <= 0: break
        xa, ya = x0 + (k - 1) * w / n, y0 - pts[k - 1] * h; xb, yb = x0 + k * w / n, y0 - pts[k] * h
        c.line_to(lerp(xa, xb, f), lerp(ya, yb, f)); last = (lerp(xa, xb, f), lerp(ya, yb, f))
    c.set_source_rgb(*col); c.set_line_width(12); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    if q > 0:
        x = x0 + q * w; k = min(n - 1, int(q * n)); f = q * n - k; y = y0 - lerp(pts[k], pts[k + 1], f) * h
        circ(c, x, y - 50, 42, AMAR); text(c, '$', x, y - 34, 50, (0.6, 0.4, 0.05), 1, True, 'c', black=True)

def e12(c, t, lt):
    with pushed(c, 260, 300, back(ap(t, EV['mensual12'] - 0.2, 0.35))):
        rrect(c, 60, 250, 420, 90, 14); fill(c, BLANCO); text(c, '✓ Membresía mensual', 270, 308, 34, NEGRO, 1, True, 'c', black=True)
    if t >= EV['equipo12'] - 0.2: red(c, W / 2, 800, t, EV['equipo12'] - 0.2)
    if t >= EV['sueldo12'] - 0.6: grafica(c, t, EV['sueldo12'] - 0.6, 1.2, [0.05, 0.2, 0.15, 0.35])

def e13(c, t, lt):
    with pushed(c, 260, 300, back(ap(t, EV['anual13'] - 0.2, 0.35))):
        rrect(c, 60, 250, 420, 90, 14); fill(c, AMAR); text(c, '★ Membresía ANUAL', 270, 308, 34, NEGRO, 1, True, 'c', black=True)
    for k, n in enumerate(('Cupos libres', 'Rangos', 'Videos virales', 'Tareas diarias', 'Clasificados')):
        tk = EV['anual13'] + 0.2 + k * 0.15
        if t >= tk:
            with pushed(c, 260, 430 + k * 80, back(ap(t, tk, 0.3))):
                rrect(c, 70, 395 + k * 80, 380, 64, 12); fill(c, BLANCO); text(c, n, 100, 438 + k * 80, 30, NEGRO, 1, True)
    red(c, 760, 600, t, L(13), 12)
    grafica(c, t, EV['multi13'] - 0.6, 1.0, [0.1, 0.3, 0.25, 0.5, 0.95])

def e14(c, t, lt):
    if t < EV['vecinos14'] - 0.2:
        c.set_source_rgb(0.06, 0.06, 0.07); c.paint()
        with pushed(c, W / 2, 760, back(ap(lt, 0, 0.45))):
            rrect(c, W / 2 - 170, 560, 340, 380, 26); fill(c, BLANCO)
            c.save(); rrect(c, W / 2 - 170, 560, 340, 380, 26); c.clip(); c.rectangle(W / 2 - 170, 560, 340, 90); fill(c, ROJO); c.restore()
            text(c, 'MESES', W / 2, 622, 40, BLANCO, 1, True, 'c', black=True); text(c, '6', W / 2, 880, 230, NEGRO, 1, True, 'c', black=True)
        text(c, 'SEIS MESES', W / 2, 1120, 96, BLANCO, ease(ap(lt, 0.2, 0.4)), True, 'c', black=True)
        italica(c, 'después', W / 2, 1220, 80, ease(ap(lt, 0.4, 0.4)))
        return
    # vecino asomado
    circ(c, 840, 930, 90, (0.85, 0.9, 1.0)); cara(c, 840, 930, 110, PIEL, (0.85, 0.85, 0.85), False, 'sorpresa')
    alfonzo(c, W / 2, 1750, 360, 'feliz', traje=True)
    for k, (n, e, x, y) in enumerate((('Ropa nueva', 'ropa14', 250, 1300), ('Reloj nuevo', 'reloj14', 830, 1420), ('Zapatos nuevos', 'zapatos14', 280, 1560))):
        if t >= EV[e] - 0.1:
            with pushed(c, x, y, back(ap(t, EV[e] - 0.1, 0.35))):
                font(c, 34, True, True); w = tw(c, n) + 40; rrect(c, x - w / 2, y - 40, w, 64, 32); fill(c, BLANCO); text(c, n, x, y + 4, 34, NEGRO, 1, True, 'c', black=True)
    if t < EV['ropa14']: titulo(c, '¡ESE ES', 'ALFONZO?', 300, ap(t, EV['vecinos14'], 0.4))

def sala(c, t, i):
    alfonzo(c, 320, 1700, 360, 'feliz' if i >= 17 else 'triste', traje=True, boca=hablando(t, 'A'))
    cerr = i in (17, 18) and not (i == 17 and t < EV['cierra17'])
    pedrito(c, 790, 1700, 280, 'sorpresa' if i == 19 else ('feliz' if i != 16 else 'triste'), cerrados=cerr, boca=hablando(t, 'P'))

def regalo(c, x, y, s, abre=0.0):
    rrect(c, x - s / 2, y - s * 0.7, s, s * 0.7, 10); fill(c, ROJO)
    c.rectangle(x - s * 0.08, y - s * 0.7, s * 0.16, s * 0.7); fill(c, AMAR)
    with pushed(c, x, y - s * 0.75, 1, 1, -abre * 0.6):
        c.translate(0, -abre * 200)
        rrect(c, x - s * 0.55, y - s * 0.86, s * 1.1, s * 0.2, 8); fill(c, (0.85, 0.05, 0.02)); c.rectangle(x - s * 0.08, y - s * 0.86, s * 0.16, s * 0.2); fill(c, AMAR)
        for sx in (-1, 1): c.save(); c.translate(x + sx * s * 0.12, y - s * 0.92); c.scale(1.4, 0.8); c.arc(0, 0, s * 0.1, 0, 2 * math.pi); c.restore(); fill(c, AMAR)

def consola(c, x, y, s, a=1.0):
    with pushed(c, x, y, 1, a):
        rrect(c, x - s * 0.8, y - s * 0.32, s * 1.6, s * 0.64, s * 0.3); fill(c, (0.12, 0.12, 0.14))
        rrect(c, x - s * 0.42, y - s * 0.22, s * 0.84, s * 0.44, s * 0.06); fill(c, (0.3, 0.55, 0.9))
        circ(c, x - s * 0.6, y, s * 0.09, (0.5, 0.5, 0.55))
        for dx, dy, col in ((0.6, -0.08, ROJO), (0.68, 0.0, AMAR), (0.6, 0.08, VERDE), (0.52, 0.0, (0.3, 0.5, 0.95))): circ(c, x + s * dx, y + s * dy, s * 0.05, col)

def e15(c, t, lt): sala(c, t, 15)
def e16(c, t, lt): sala(c, t, 16)
def e17(c, t, lt):
    sala(c, t, 17)
    if t >= EV['cierra17']: regalo(c, 540, 1500, 240)
def e18(c, t, lt): sala(c, t, 18); regalo(c, 540, 1500, 240)
def e19(c, t, lt):
    sala(c, t, 19); regalo(c, 540, 1500, 240, ease(ap(t, EV['abrelos19'], 0.5)))
def e20(c, t, lt):
    sala(c, t, 20)
    consola(c, 560, 1330, 200)
    for k in range(10):
        a = t * 1.5 + k * 0.63; r = 360 + 30 * math.sin(t * 3 + k)
        estrella(c, 560 + math.cos(a) * r, 1330 + math.sin(a) * r * 0.5, 16, AMAR, 0.8)
    confeti(c, 540, 1000, t, L(20), 60, 600, 1.8)
    confeti(c, 540, 1000, t, EV['mejor20'], 60, 600, 1.8, 9)
def e21(c, t, lt):
    pedrito(c, W / 2, 1700, 320, 'feliz', boca=hablando(t, 'P'))
    consola(c, W / 2, 1520, 220)
    with pushed(c, W / 2, 470, back(ap(t, EV['perfil21'] - 0.4, 0.45))):
        rrect(c, W / 2 - 300, 380, 600, 180, 40); fill(c, BLANCO); logo(c, W / 2, 470, 520)
    if t >= EV['sumi21'] - 0.3:
        with pushed(c, W / 2, 700, back(ap(t, EV['sumi21'] - 0.3, 0.4))):
            rrect(c, W / 2 - 230, 640, 460, 110, 55); fill(c, ROJO); text(c, 'VE A MI PERFIL', W / 2, 712, 46, BLANCO, 1, True, 'c', black=True)

ESC = [e0, e1, e2, e3, e4, e5, e6, e7, e8, e9, e10, e11, e12, e13, e14, e15, e16, e17, e18, e19, e20, e21]
ETQ = {'A': 'ALFONZO', 'P': 'PEDRITO', 'V': 'VIDEO SUMIAGO'}

if __name__ == '__main__':
    correr(ESC, fondo82, lambda c, t: subs_caja(c, t, y=1660, size=54, voz_blanca=('A', 'P'), etiquetas=ETQ))
