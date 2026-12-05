"""Render del video "¿Por qué si eres joven deberías comprar un terreno?" en 1080x1920 a 30 fps, dibujado con cairo.
Estilo del video de referencia: ilustración plana con un joven de buzo rojo, atardecer con edificios, gráfico de barras,
torta de cumpleaños, terreno con cerca naranja y pueblo que crece, lista "Antes de comprar" y subtítulos arriba
(palabras dichas en gris, la actual en blanco, la clave dentro de un recuadro azul con puntos en las esquinas).
Uso (desde la carpeta de trabajo, donde están voice.wav y durs.json):
  python render.py test 2 10 20 ...      -> imágenes test_XX.jpg en esos segundos
  python render.py seg INI FIN salida.mp4  -> cuadros INI..FIN-1 en un mp4 sin sonido
  python render.py total                   -> número total de cuadros
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from motor import *
import motor as M

M.KEY.update({'terreno', 'doble', 'cuarta', '39', 'rápido', 'entrada', 'menos', 'tiempo', 'creciendo', 'tuyo', 'ubicación',
              'escrituras', 'ahogue', 'contigo', 'dropshipping', 'sumiago', 'información'})
AZUL = (0.25, 0.45, 0.95)
BUZO = (0.88, 0.16, 0.12); BUZO2 = (0.66, 0.1, 0.08); JEAN = (0.2, 0.36, 0.78); PIELC = (0.62, 0.41, 0.28); PELOC = (0.16, 0.1, 0.07)
NARANJA = (0.98, 0.42, 0.18); VERDEB = (0.15, 0.68, 0.3); AMARB = (1.0, 0.8, 0.2); TIERRA = (0.55, 0.38, 0.24)

def cop(v):
    return '$' + f'{int(v):,}'.replace(',', '.')

# ---------------- fondos ----------------
def cielo_atardecer(c, t):
    g = cairo.LinearGradient(0, 0, 0, 1450)
    g.add_color_stop_rgb(0, 0.2, 0.12, 0.35); g.add_color_stop_rgb(0.45, 0.55, 0.25, 0.5); g.add_color_stop_rgb(0.78, 0.95, 0.45, 0.45); g.add_color_stop_rgb(1, 1.0, 0.72, 0.42)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(640, 1290, 40, 640, 1290, 520); g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.9); g.add_color_stop_rgba(1, 1, 0.7, 0.5, 0)
    c.set_source(g); c.arc(640, 1290, 520, 0, 2 * math.pi); c.fill()
    circ(c, 640, 1290, 150, (1.0, 0.86, 0.55))
    rnd = np.random.default_rng(5); x = -20
    while x < W:
        w = rnd.uniform(90, 160); h = rnd.uniform(220, 560); col = (0.36, 0.22, 0.45) if rnd.random() < 0.5 else (0.3, 0.18, 0.4)
        c.rectangle(x, 1460 - h, w, h); fill(c, col)
        for yy in range(int(1460 - h + 30), 1440, 46):
            for xx in range(int(x + 16), int(x + w - 20), 34):
                if rnd.random() < 0.45: c.rectangle(xx, yy, 16, 22); fill(c, (1, 0.78, 0.45), 0.75)
        x += w + rnd.uniform(-10, 14)
    c.rectangle(0, 1460, W, 90); fill(c, (0.45, 0.42, 0.5)); c.rectangle(0, 1460, W, 8); fill(c, (0.6, 0.57, 0.62))
    c.rectangle(0, 1550, W, H - 1550); fill(c, (0.22, 0.22, 0.27))
    off = (t * 600) % 200
    for k in range(-1, 7): c.rectangle(k * 200 - off, 1730, 110, 16); fill(c, (1, 0.8, 0.25))

def sala_oscura(c, col=(0.16, 0.14, 0.3), col2=(0.08, 0.07, 0.16)):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *col2); g.add_color_stop_rgb(0.5, *col); g.add_color_stop_rgb(1, *col2)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    for y in range(520, 1500, 90): c.rectangle(80, y, W - 160, 2); fill(c, BLANCO, 0.05)

def nube(c, x, y, s, a=0.95):
    for dx, dy, r in ((0, 0, 1), (-0.9, 0.25, 0.7), (0.9, 0.25, 0.75), (-0.4, -0.35, 0.7), (0.45, -0.3, 0.6)):
        g = cairo.RadialGradient(x + dx * s, y + dy * s, 0, x + dx * s, y + dy * s, r * s * 1.15)
        g.add_color_stop_rgba(0, 1, 1, 1, a); g.add_color_stop_rgba(0.75, 1, 1, 1, a * 0.85); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.set_source(g); c.arc(x + dx * s, y + dy * s, r * s * 1.15, 0, 2 * math.pi); c.fill()

def arbol(c, x, y, s):
    c.rectangle(x - s * 0.08, y - s * 0.3, s * 0.16, s * 0.35); fill(c, (0.45, 0.28, 0.15))
    for dx, dy, r in ((0, -0.62, 0.42), (-0.28, -0.45, 0.3), (0.28, -0.45, 0.3)):
        g = cairo.RadialGradient(x + dx * s - r * s * 0.3, y + dy * s - r * s * 0.4, 2, x + dx * s, y + dy * s, r * s)
        g.add_color_stop_rgb(0, 0.5, 0.82, 0.32); g.add_color_stop_rgb(1, 0.2, 0.55, 0.18)
        c.set_source(g); c.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi); c.fill()

LOTE = [(250, 1120), (830, 1120), (1030, 1560), (50, 1560)]
def campo(c, t, gris=0.0):
    g = cairo.LinearGradient(0, 0, 0, 1100); g.add_color_stop_rgb(0, 0.18, 0.45, 0.9); g.add_color_stop_rgb(1, 0.62, 0.82, 1.0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    d = (t * 8) % 1400
    for x, y, s in ((150, 140, 110), (720, 110, 130), (1250, 170, 100)): nube(c, (x + d) % 1400 - 160, y, s)
    c.move_to(0, 1060); c.curve_to(250, 960, 450, 1020, 620, 990); c.curve_to(800, 960, 950, 1010, W, 980); c.line_to(W, 1200); c.line_to(0, 1200); c.close_path(); fill(c, (0.48, 0.6, 0.72))
    c.move_to(0, 1080); c.curve_to(300, 1010, 600, 1070, W, 1020); c.line_to(W, 1200); c.line_to(0, 1200); c.close_path(); fill(c, (0.36, 0.68, 0.3))
    c.rectangle(0, 1100, W, H - 1100); fill(c, (0.27, 0.62, 0.24))
    g = cairo.LinearGradient(0, 1500, 0, H); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0.1, 0, 0.35)
    c.rectangle(0, 1500, W, 420); c.set_source(g); c.fill()
    for x in (60, 170, 900, 1010, 330, 770): arbol(c, x, 1110, 120)
    if gris > 0: c.rectangle(0, 0, W, H); fill(c, (0.4, 0.42, 0.5), gris)

def lote(c, t, cerca=1.0):
    c.move_to(*LOTE[0])
    for p in LOTE[1:]: c.line_to(*p)
    c.close_path()
    g = cairo.LinearGradient(0, 1120, 0, 1560); g.add_color_stop_rgb(0, 0.6, 0.45, 0.3); g.add_color_stop_rgb(1, 0.5, 0.34, 0.2)
    c.set_source(g); c.fill()
    rnd = np.random.default_rng(11)
    for k in range(46):
        fy = rnd.uniform(0.05, 0.95); y = lerp(1120, 1560, fy); x0 = lerp(250, 50, fy); x1 = lerp(830, 1030, fy); x = rnd.uniform(x0 + 20, x1 - 20); s = lerp(10, 26, fy)
        for a in (-0.5, 0, 0.5):
            c.move_to(x, y); c.line_to(x + math.sin(a) * s, y - s * 1.3); c.set_source_rgb(0.3, 0.55, 0.22); c.set_line_width(3); c.stroke()
    if cerca > 0:
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for (x0, y0), (x1, y1) in zip(LOTE, LOTE[1:] + LOTE[:1]):
            for hh in (22, 48):
                c.move_to(x0, y0 - hh); c.line_to(x1, y1 - hh); c.set_source_rgba(0.95, 0.55, 0.2, cerca); c.set_line_width(4); c.stroke()
            n = int(math.hypot(x1 - x0, y1 - y0) / 110)
            for k in range(n + 1):
                x = lerp(x0, x1, k / n); y = lerp(y0, y1, k / n)
                c.move_to(x, y); c.line_to(x, y - 62); c.set_source_rgba(0.8, 0.45, 0.15, cerca); c.set_line_width(7); c.stroke()

def calle(c, t, a=1.0):
    c.rectangle(0, 1640, W, 140); fill(c, (0.25, 0.25, 0.28), a); c.rectangle(0, 1640, W, 8); fill(c, (0.6, 0.6, 0.62), a)
    for k in range(7): c.rectangle(k * 170 + 20, 1705, 90, 12); fill(c, (1, 0.8, 0.25), a)

def fondo(c, t, i):
    if i in (0, 3): cielo_atardecer(c, t)
    elif i == 1: sala_oscura(c)
    elif i == 2: sala_oscura(c, (0.3, 0.12, 0.2), (0.14, 0.06, 0.1))
    elif i == 4:
        if t < EV['entrada4'] + 0.1: sala_oscura(c, (0.2, 0.16, 0.34), (0.08, 0.07, 0.16))
        else: campo(c, t)
    elif i == 5: sala_oscura(c, (0.12, 0.14, 0.32), (0.05, 0.06, 0.14))
    elif i == 9 and t < EV['pero9'] - 0.15:
        g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.36, 0.38, 0.48); g.add_color_stop_rgb(1, 0.24, 0.25, 0.32)
        c.rectangle(0, 0, W, H); c.set_source(g); c.paint(); c.rectangle(0, 1560, W, H); fill(c, (0.3, 0.27, 0.28))
    elif i in (10, 11):
        c.set_source_rgb(0.05, 0.04, 0.05); c.paint()
        g = cairo.RadialGradient(540, 1050, 40, 540, 1050, 900); g.add_color_stop_rgba(0, 0.6, 0.05, 0.03, 0.75); g.add_color_stop_rgba(1, 0.05, 0, 0, 0)
        c.set_source(g); c.paint()
    else: campo(c, t)
    # franja superior oscura para que el subtítulo se lea
    g = cairo.LinearGradient(0, 0, 0, 520); g.add_color_stop_rgba(0, 0, 0, 0, 0.45); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, 520); c.set_source(g); c.fill()

# ---------------- subtítulos (igual al estilo de referencia) ----------------
def subs_ref(c, t, y=330, size=54, ancho=900):
    ch = None
    for k in M.chunks:
        if k[0][0] - 0.05 <= t < k[-1][1] + 0.2: ch = k
    if ch is None or t > T.starts[-1] + durs[-1]: return
    font(c, size, True); sp = 14
    ws = [tw(c, M._disp(w[2])) for w in ch]
    lineas, cur, cw = [], [], 0
    for w, ww in zip(ch, ws):
        if cur and cw + sp + ww > ancho: lineas.append(cur); cur, cw = [], 0
        cur.append((w, ww)); cw += ww + (sp if cur[:-1] else 0)
    if cur: lineas.append(cur)
    for li, ln in enumerate(lineas):
        total = sum(ww for _, ww in ln) + sp * (len(ln) - 1); x = W / 2 - total / 2; yy = y + li * size * 1.2
        for w, ww in ln:
            if t >= w[0] - 0.08:
                on = w[0] - 0.08 <= t < w[1] + 0.05 or w is ch[-1] and t >= w[0]
                k = M._limpia(w[2]) in M.KEY
                p = ease(ap(t, w[0] - 0.08, 0.14))
                if k:
                    pad = 6; bx, by, bw, bh = x - pad, yy - size * 0.84, ww + 2 * pad, size * 1.12
                    c.rectangle(bx, by, bw, bh); fill(c, AZUL, 0.25 * p)
                    c.rectangle(bx, by, bw, bh); c.set_source_rgba(*AZUL, p); c.set_line_width(3); c.stroke()
                    for dx, dy in ((bx, by), (bx + bw, by + bh)):
                        circ(c, dx, dy, 6, BLANCO, p); c.new_sub_path(); c.arc(dx, dy, 6, 0, 2 * math.pi); c.set_source_rgba(*AZUL, p); c.set_line_width(2); c.stroke()
                col = BLANCO if (on or k) else (0.78, 0.78, 0.82)
                c.save(); font(c, size, True); c.move_to(x + 2, yy + 3); c.text_path(M._disp(w[2])); c.set_source_rgba(0, 0, 0, 0.35 * p); c.fill(); c.restore()
                text(c, M._disp(w[2]), x, yy, size, col, p, on or k)
            x += ww + sp

# ---------------- piezas ----------------
def chico(c, x, base, s, run=None, a=1.0, mira=1, brazo=0.0):
    """joven de buzo rojo y jean, de perfil. s = alto total. run = fase del trote (None = de pie). brazo = 0..1 levanta el brazo"""
    with pushed(c, x, base, 1, a):
        c.save(); c.translate(x, base); c.scale(mira, 1); c.translate(-x, -base)
        c.save(); c.translate(x, base + 4); c.scale(1, 0.18); c.arc(0, 0, s * 0.2, 0, 2 * math.pi); c.restore(); fill(c, (0, 0, 0), 0.25)
        hip = (x, base - s * 0.46); hom = (x + s * 0.02, base - s * 0.78)
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        def pierna(ang, rod, col):
            kx = hip[0] + math.sin(ang) * s * 0.23; ky = hip[1] + math.cos(ang) * s * 0.23
            fx = kx + math.sin(ang - rod) * s * 0.23; fy = ky + math.cos(ang - rod) * s * 0.23
            c.move_to(*hip); c.line_to(kx, ky); c.line_to(fx, fy); c.set_source_rgb(*col); c.set_line_width(s * 0.085); c.stroke()
            c.save(); c.translate(fx + s * 0.03, fy); c.rotate(-(ang - rod) * 0.6); c.scale(1, 0.55); c.arc(0, 0, s * 0.055, 0, 2 * math.pi); c.restore(); fill(c, (0.97, 0.97, 0.97))
        def brazo_(ang, codo, col):
            ex = hom[0] + math.sin(ang) * s * 0.17; ey = hom[1] + math.cos(ang) * s * 0.17
            hx = ex + math.sin(ang + codo) * s * 0.16; hy = ey + math.cos(ang + codo) * s * 0.16
            c.move_to(*hom); c.line_to(ex, ey); c.line_to(hx, hy); c.set_source_rgb(*col); c.set_line_width(s * 0.07); c.stroke()
            circ(c, hx, hy, s * 0.034, PIELC)
        if run is None:
            pierna(0.08, 0, (0.15, 0.28, 0.65)); pierna(-0.06, 0, JEAN)
            brazo_(0.12, 0.05, BUZO2)
        else:
            sw = math.sin(run * 2 * math.pi)
            pierna(-0.75 * sw, 0.6 + 0.5 * max(0, sw), (0.15, 0.28, 0.65)); pierna(0.75 * sw, 0.6 + 0.5 * max(0, -sw), JEAN)
            brazo_(-0.9 * sw, 1.4, BUZO2)
        # torso (buzo)
        rrect(c, x - s * 0.1, base - s * 0.82, s * 0.22, s * 0.4, s * 0.07); fill(c, BUZO)
        c.rectangle(x - s * 0.1, base - s * 0.46, s * 0.22, s * 0.035); fill(c, BUZO2)
        # cabeza
        hx, hy = x + s * 0.03, base - s * 0.9
        c.arc(hx - s * 0.04, hy + s * 0.02, s * 0.1, 0, 2 * math.pi); fill(c, BUZO2)  # capucha
        c.rectangle(hx - s * 0.03, hy + s * 0.04, s * 0.06, s * 0.06); fill(c, PIELC)
        circ(c, hx, hy, s * 0.085, PIELC)
        c.new_sub_path(); c.arc(hx - s * 0.005, hy - s * 0.01, s * 0.09, math.pi * 0.95, math.pi * 2.05); fill(c, PELOC)
        circ(c, hx - s * 0.03, hy + s * 0.01, s * 0.022, (0.55, 0.35, 0.24))
        circ(c, hx + s * 0.05, hy, s * 0.012, (0.08, 0.06, 0.05))
        # brazo delantero
        if run is None:
            if brazo > 0:
                ang = lerp(0.1, math.pi * 0.92, ease(brazo)); brazo_(ang, lerp(0, -0.3, brazo), BUZO)
                if brazo > 0.9: circ(c, hom[0] + math.sin(ang) * s * 0.3, hom[1] + math.cos(ang) * s * 0.3, s * 0.04, PIELC)
            else: brazo_(-0.08, -0.05, BUZO)
        else:
            brazo_(0.9 * math.sin(run * 2 * math.pi), 1.4, BUZO)
        c.restore()

def casa(c, x, base, s, a=1.0, crece=1.0):
    """casa de dos pisos naranja (s = ancho)"""
    if crece <= 0: return
    with pushed(c, x, base, 1, a):
        c.save(); c.rectangle(x - s, base - s * 1.3 * crece - 10, s * 2, s * 1.3 * crece + 20); c.clip()
        w, h = s, s * 0.95
        c.rectangle(x - w / 2, base - h, w, h); fill(c, (0.88, 0.42, 0.25))
        c.rectangle(x + w * 0.25, base - h, w * 0.25, h); fill(c, (0.75, 0.33, 0.2))
        c.rectangle(x - w / 2 - 8, base - h - 18, w + 16, 22); fill(c, (0.5, 0.2, 0.12))
        c.rectangle(x + w * 0.22, base - h - 60, 34, 46); fill(c, (0.3, 0.28, 0.3))
        for wx, wy in ((-0.34, 0.12), (0.02, 0.12), (-0.34, 0.55)):
            c.rectangle(x + wx * w, base - h + wy * h, w * 0.26, h * 0.22); fill(c, (0.45, 0.2, 0.12))
            c.rectangle(x + wx * w + 6, base - h + wy * h + 6, w * 0.26 - 12, h * 0.22 - 12); fill(c, (1, 0.85, 0.5))
        c.rectangle(x + 0.02 * w, base - h * 0.4, w * 0.2, h * 0.4); fill(c, (0.4, 0.2, 0.12))
        circ(c, x + 0.18 * w, base - h * 0.2, 4, AMARB)
        c.restore()

def etiqueta(c, x, y, sup, val, col=(0.92, 0.3, 0.18), p=1.0, rot=-0.06, size=56, tcol=BLANCO):
    if p <= 0: return
    font(c, size, True, True); w = max(tw(c, val), 160) + 70
    with pushed(c, x, y, back(p), cl(p * 3), rot):
        c.move_to(x - w / 2 - 34, y); c.line_to(x - w / 2, y - 62); c.line_to(x + w / 2, y - 62); c.line_to(x + w / 2, y + 52); c.line_to(x - w / 2, y + 52); c.close_path()
        c.set_source_rgba(0, 0, 0, 0.25); c.save(); c.translate(6, 8); c.fill_preserve(); c.restore(); c.new_path()
        c.move_to(x - w / 2 - 34, y - 5); c.line_to(x - w / 2, y - 62); c.line_to(x + w / 2, y - 62); c.line_to(x + w / 2, y + 52); c.line_to(x - w / 2, y + 52); c.close_path(); fill(c, col)
        circ(c, x - w / 2 - 8, y - 5, 7, BLANCO)
        text(c, sup, x + 12, y - 26, 22, tcol, 0.9, True, 'c', black=True)
        text(c, val, x + 12, y + 32, size, tcol, 1, True, 'c', black=True)

def letrero(c, x, y, txt, p=1.0, col=(0.85, 0.12, 0.1)):
    if p <= 0: return
    with pushed(c, x, y + 80, back(p), cl(p * 3)):
        c.rectangle(x - 6, y + 30, 12, 90); fill(c, (0.55, 0.4, 0.3))
        font(c, 36, True, True); w = tw(c, txt) + 40
        rrect(c, x - w / 2, y - 34, w, 74, 8); fill(c, BLANCO); rrect(c, x - w / 2, y - 34, w, 74, 8); c.set_source_rgb(*col); c.set_line_width(5); c.stroke()
        text(c, txt, x, y + 16, 36, col, 1, True, 'c', black=True)

def globo(c, x, y, txt, p=1.0):
    if p <= 0: return
    font(c, 34, True, True); w = tw(c, txt) + 40
    with pushed(c, x, y, back(p), cl(p * 3)):
        rrect(c, x - w / 2, y - 34, w, 66, 33); fill(c, BLANCO)
        c.move_to(x - 10, y + 30); c.line_to(x + 4, y + 52); c.line_to(x + 14, y + 30); fill(c, BLANCO)
        text(c, txt, x, y + 12, 34, NEGRO, 1, True, 'c', black=True)

def chip(c, x, y, txt, col, p=1.0, size=44, tcol=BLANCO):
    if p <= 0: return
    font(c, size, True, True); w = tw(c, txt) + 44
    with pushed(c, x, y, back(p), cl(p * 3)):
        rrect(c, x - w / 2, y - size * 0.95, w, size * 1.45, 16); fill(c, col)
        text(c, txt, x, y + size * 0.15, size, tcol, 1, True, 'c', black=True)

def billete(c, x, y, s, rot=0.0, a=1.0):
    with pushed(c, x, y, 1, a, rot):
        rrect(c, x - s, y - s * 0.48, s * 2, s * 0.96, 6); fill(c, (0.2, 0.62, 0.32))
        rrect(c, x - s * 0.88, y - s * 0.38, s * 1.76, s * 0.76, 4); c.set_source_rgb(0.65, 0.9, 0.65); c.set_line_width(2); c.stroke()
        circ(c, x - s * 0.45, y, s * 0.26, (0.65, 0.9, 0.65)); text(c, '$', x - s * 0.45, y + s * 0.13, s * 0.36, (0.15, 0.5, 0.25), 1, True, 'c', black=True)

# ---------------- escenas ----------------
def precio_sube(t, t0, t1, a, b):
    return lerp(a, b, ease(ap(t, t0, max(0.3, t1 - t0))))

def e0(c, t, lt):
    rx = lerp(150, 330, ease(ap(lt, 0, 3)))
    casa(c, 830, 1462, 300)
    letrero(c, 300, 1270, 'SE VENDE', ease(ap(t, EV['terreno0'] - 0.2, 0.3)) * (1 - ap(t, EV['esperar0'], 0.3)))
    chico(c, rx, 1530, 300, run=lt * 1.6)
    v = precio_sube(t, EV['joven0'], EV['casa0'] + 0.5, 180e6, 230e6)
    etiqueta(c, 780, 960, 'PRECIO', cop(round(v, -6)), p=ease(ap(lt, 0.2, 0.4)))

BARS = [(330, 'CASAS', (0.92, 0.3, 0.2)), (750, 'INGRESOS', (0.2, 0.68, 0.32))]
def e1(c, t, lt):
    base = 1450
    año = 2015 + int(10 * ease(ap(t, EV['diez1'], 1.2)))
    chip(c, 750, 640, str(año), (0.24, 0.22, 0.38), ease(ap(lt, 0, 0.3)), 50, AMARB)
    c.set_dash([10, 8]); c.move_to(150, base - 300); c.line_to(930, base - 300); c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(3); c.stroke(); c.set_dash([])
    hc = lerp(300, 620, ease(ap(t, EV['doble1'] - 0.4, 1.0)))
    hi = lerp(300, 375, ease(ap(t, EV['cuarta1'] - 0.3, 0.8)))
    for (x, etq, col), h in zip(BARS, (hc, hi)):
        p = ease(ap(lt, 0.1, 0.4))
        g = cairo.LinearGradient(x - 110, 0, x + 110, 0); g.add_color_stop_rgb(0, *col); g.add_color_stop_rgb(1, *[v * 0.78 for v in col])
        rrect(c, x - 110, base - h * p, 220, h * p, 14); c.set_source(g); c.fill()
        text(c, etq, x, base - 40, 40, BLANCO, p, True, 'c', black=True)
        if etq == 'CASAS': casa(c, x, base - h * p, 110, p)
        else: billete(c, x, base - h * p - 50, 70, -0.08, p)
    if t >= EV['doble1']: chip(c, 330, 1450 - 620 - 200, '+108%', (0.9, 0.15, 0.12), ease(ap(t, EV['doble1'], 0.35)), 50)
    if t >= EV['cuarta1']: chip(c, 750, 1450 - 375 - 170, '+25%', (0.1, 0.55, 0.25), ease(ap(t, EV['cuarta1'], 0.35)), 50)

def torta(c, x, y, n, p=1.0):
    with pushed(c, x, y, back(p), cl(p * 3)):
        c.save(); c.translate(x, y + 150); c.scale(1, 0.18); c.arc(0, 0, 330, 0, 2 * math.pi); c.restore(); fill(c, (0.95, 0.95, 0.97))
        rrect(c, x - 270, y - 60, 540, 210, 20); fill(c, (0.95, 0.55, 0.7))
        c.rectangle(x - 270, y + 40, 540, 22); fill(c, BLANCO)
        c.save(); c.translate(x, y - 60); c.scale(1, 0.2); c.arc(0, 0, 270, 0, 2 * math.pi); c.restore(); fill(c, (1, 0.72, 0.82))
        for k in range(10): circ(c, x - 243 + k * 54, y - 40, 22, BLANCO)
        casa(c, x - 170, y - 50, 80)
        s = str(n); font(c, 230, True, True); w = tw(c, s)
        c.move_to(x + 40 - w / 2 + 6, y - 70 + 8); c.text_path(s); c.set_source_rgba(0.6, 0.4, 0, 0.6); c.fill()
        g = cairo.LinearGradient(0, y - 260, 0, y - 60); g.add_color_stop_rgb(0, 1, 0.9, 0.4); g.add_color_stop_rgb(1, 0.95, 0.65, 0.1)
        c.move_to(x + 40 - w / 2, y - 70); c.text_path(s); c.set_source(g); c.fill()
        for k, dx in enumerate((-50, 110)):
            fx = x + 40 + dx; fy = y - 300 + 6 * math.sin(k + y)
            c.save(); c.translate(fx, fy); c.scale(0.55, 1); c.arc(0, 0, 22, 0, 2 * math.pi); c.restore(); fill(c, (1, 0.85, 0.3))
            c.save(); c.translate(fx, fy + 6); c.scale(0.4, 0.7); c.arc(0, 0, 18, 0, 2 * math.pi); c.restore(); fill(c, (1, 0.97, 0.75))

def e2(c, t, lt):
    chip(c, 540, 640, 'SEGÚN EL SECTOR INMOBILIARIO', (0.2, 0.08, 0.13), ease(ap(t, EV['sector2'] - 0.2, 0.35)), 30, (0.95, 0.85, 0.85))
    n = 25 + int(round(14 * ease(ap(t, EV['primera2'], max(0.5, EV['n39_2'] - EV['primera2'])))))
    torta(c, 540, 1270, n, ease(ap(lt, 0, 0.4)))
    if t >= EV['n39_2']:
        chip(c, 540, 830, '¡FELIZ 39!', (0.88, 0.12, 0.12), ease(ap(t, EV['n39_2'], 0.35)), 62)
        confeti(c, 540, 900, t, EV['n39_2'], 60, 600, 1.8)

def e3(c, t, lt):
    huye = ease(ap(t, EV['corre3'] - 0.2, 1.2))
    cx = lerp(820, 1300, huye)
    casa(c, cx, 1462, 300)
    chico(c, lerp(180, 430, ease(ap(lt, 0, 3.5))), 1530, 300, run=lt * 1.8)
    v = precio_sube(t, EV['precio3'] - 0.3, EV['tu3'], 260e6, 390e6)
    etiqueta(c, lerp(760, 1180, huye), 960 - 40 * math.sin(lt * 9) * huye, 'PRECIO', cop(round(v, -6)), p=ease(ap(lt, 0, 0.3)))
    if t >= EV['rapido3']:
        for k in range(4):
            y = 1150 + k * 70; c.move_to(lerp(560, 900, huye) - 140, y); c.line_to(lerp(560, 900, huye) - 20, y); c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(6); c.stroke()

def puerta(c, x, y, abre, p=1.0):
    with pushed(c, x, y, back(p), cl(p * 3)):
        rrect(c, x - 170, y - 330, 340, 660, 8); fill(c, (0.3, 0.2, 0.14))
        c.rectangle(x - 150, y - 310, 300, 640); fill(c, (1, 0.92, 0.7), abre)
        w = 300 * (1 - 0.85 * ease(abre))
        c.rectangle(x - 150, y - 310, w, 640); fill(c, (0.72, 0.45, 0.24))
        if w > 80:
            for yy in (-260, 40): rrect(c, x - 150 + w * 0.15, y + yy, w * 0.7, 240, 8); c.set_source_rgb(0.55, 0.32, 0.16); c.set_line_width(5); c.stroke()
            circ(c, x - 150 + w * 0.88, y + 20, 12, AMARB)
        chip(c, x, y - 400, 'TERRENO', (0.88, 0.12, 0.12), 1, 44)

def e4(c, t, lt):
    if t < EV['entrada4'] + 0.1:
        abre = ease(ap(t, EV['puerta4'], 0.6))
        puerta(c, 540, 1150, abre, ease(ap(t, EV['terreno4'] - 0.2, 0.35)))
        chico(c, 760, 1500, 260)
        if abre > 0.6:
            g = cairo.RadialGradient(540, 1150, 20, 540, 1150, 600); g.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.4 * abre); g.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
            c.set_source(g); c.paint()
        return
    lote(c, t)
    letrero(c, 820, 1180, 'SE VENDE', 1)
    chico(c, 200, 1640, 260)
    etiqueta(c, 330, 840, 'CASA PROMEDIO', '$280.000.000', p=ease(ap(t, EV['cuesta4'] - 0.2, 0.35)), size=48)
    etiqueta(c, 740, 1010, 'TERRENO', 'MUCHO MENOS', col=AMARB, p=ease(ap(t, EV['menos4'] - 0.15, 0.35)), size=48, tcol=NEGRO, rot=0.04)
    if t >= EV['inicial4'] - 0.2: chip(c, 330, 1310, 'INICIAL', (0.95, 0.7, 0.1), ease(ap(t, EV['inicial4'] - 0.2, 0.3)), 34, NEGRO)
    for k in range(5):
        tk = EV['mensual4'] - 0.2 + k * 0.12
        if t >= tk: chip(c, 500 + k * 112, 1310, 'MES', (0.2, 0.42, 0.9), ease(ap(t, tk, 0.3)), 30)

def reloj_arena(c, x, y, t, flujo, modo):
    c.rectangle(x - 200, y - 330, 400, 34); fill(c, (0.3, 0.24, 0.2)); c.rectangle(x - 200, y + 296, 400, 34); fill(c, (0.3, 0.24, 0.2))
    c.move_to(x - 170, y - 296); c.line_to(x + 170, y - 296); c.line_to(x + 18, y); c.line_to(x + 170, y + 296); c.line_to(x - 170, y + 296); c.line_to(x - 18, y); c.close_path()
    c.set_source_rgba(0.7, 0.8, 1, 0.12); c.fill_preserve(); c.set_source_rgba(0.8, 0.85, 1, 0.5); c.set_line_width(4); c.stroke()
    arriba = 1 - flujo * 0.85; abajo = flujo
    if arriba > 0:
        hy = y - 296 * arriba
        c.move_to(x - 18 - 152 * arriba, hy); c.line_to(x + 18 + 152 * arriba, hy); c.line_to(x + 14, y - 10); c.line_to(x - 14, y - 10); c.close_path(); fill(c, (0.95, 0.75, 0.35))
    if abajo > 0:
        c.move_to(x - 170, y + 296); c.line_to(x + 170, y + 296); c.line_to(x + 170 - 150 * abajo * 0.3, y + 296 - 200 * abajo); c.line_to(x - 170 + 150 * abajo * 0.3, y + 296 - 200 * abajo); c.close_path(); fill(c, (0.95, 0.75, 0.35))
        c.rectangle(x - 3, y - 10, 6, 300 - 200 * abajo); fill(c, (0.95, 0.75, 0.35), 0.9)
    if modo == 'dinero':
        circ(c, x, y + 40, 74, (0.95, 0.72, 0.1)); circ(c, x, y + 40, 58, (1, 0.82, 0.25)); text(c, '$', x, y + 70, 84, (0.7, 0.45, 0.05), 1, True, 'c', black=True)

def e5(c, t, lt):
    chip(c, 540, 650, 'TU MAYOR VENTAJA', (0.12, 0.14, 0.32), ease(ap(t, EV['ventaja5'] - 0.2, 0.35)), 50)
    modo = 'dinero' if t < EV['tiempo5'] - 0.1 else 'tiempo'
    flujo = ease(ap(t, EV['tiempo5'] - 0.1, 2.5)) if modo == 'tiempo' else 0
    reloj_arena(c, 540, 1180, t, flujo, modo)
    if modo == 'dinero' and t >= EV['dinero5'] - 0.2:
        text(c, 'DINERO', 540, 1350, 44, BLANCO, ease(ap(t, EV['dinero5'] - 0.2, 0.3)), True, 'c', black=True)
        c.move_to(360, 1000); c.line_to(720, 1360); c.set_source_rgba(0.95, 0.2, 0.15, ease(ap(t, EV['dinero5'] + 0.3, 0.3))); c.set_line_width(14); c.stroke()
    if modo == 'tiempo': chip(c, 540, 1620, 'TIEMPO', (0.2, 0.42, 0.9), back(ap(t, EV['tiempo5'] - 0.1, 0.4)), 60)
    chico(c, 160, 1680, 240)

CASITAS = [(140, 1060, 0.9), (930, 1060, 0.9), (60, 1180, 1.0), (1010, 1190, 1.0), (300, 1040, 0.7), (780, 1040, 0.7)]
def pueblo(c, t, crece, escuela=0.0):
    for k, (x, y, s) in enumerate(CASITAS):
        p = cl(crece * len(CASITAS) - k)
        if p > 0: casa(c, x, y, 110 * s, 1, ease(p))
    if escuela > 0:
        with pushed(c, 540, 1100, 1, escuela):
            rrect(c, 420, 990, 240, 110, 4); fill(c, (0.95, 0.95, 0.97)); c.rectangle(420, 990, 240, 18); fill(c, (0.25, 0.45, 0.85))
            for k in range(4): c.rectangle(440 + k * 55, 1030, 36, 30); fill(c, (0.55, 0.75, 0.95))
            rrect(c, 470, 1068, 140, 26, 4); fill(c, (0.25, 0.45, 0.85)); text(c, 'ESCUELA', 540, 1089, 18, BLANCO, 1, True, 'c', black=True)

def e6(c, t, lt):
    crece = ease(ap(t, EV['creciendo6'], max(0.6, EV['alrededor6'] + 0.5 - EV['creciendo6'])))
    pueblo(c, t, crece, ease(ap(t, EV['ciudad6'], 0.6)))
    lote(c, t)
    calle(c, t, ease(ap(t, EV['ciudad6'] - 0.2, 0.5)))
    apart = t >= EV['zona6']
    letrero(c, 840, 1200, 'APARTADO' if apart else 'SE VENDE', 1)
    chico(c, 200, 1640, 260)
    if t >= EV['n25_6'] - 0.2: globo(c, 220, 1250, f"{25 + int(6 * ease(ap(t, EV['anos6'], max(0.5, EV['alrededor6'] - EV['anos6']))))} años", ease(ap(t, EV['n25_6'] - 0.2, 0.3)))
    if t >= EV['anos6'] - 0.2:
        año = 2027 + int(5 * ease(ap(t, EV['anos6'], max(0.5, EV['alrededor6'] - EV['anos6']))))
        chip(c, 160, 640, str(año), (0.12, 0.12, 0.16), ease(ap(t, EV['anos6'] - 0.2, 0.3)), 50, AMARB)

def e7(c, t, lt):
    pueblo(c, t, 1, 1); lote(c, t); calle(c, t)
    letrero(c, 840, 1200, 'APARTADO', 1 - ap(t, EV['construir7'], 0.3))
    pago = ease(ap(t, EV['pagas7'], max(0.6, EV['construir7'] - EV['pagas7'])))
    celdas = 24; n = int(pago * celdas)
    for k in range(celdas):
        fil, col = k // 6, k % 6
        fy0, fy1 = fil / 4, (fil + 1) / 4
        pts = []
        for fx, fy in ((col / 6, fy0), ((col + 1) / 6, fy0), ((col + 1) / 6, fy1), (col / 6, fy1)):
            y = lerp(1120, 1560, fy); x0 = lerp(250, 50, fy); x1 = lerp(830, 1030, fy); pts.append((lerp(x0, x1, fx), y))
        c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.close_path()
        if k < n: c.set_source_rgba(0.3, 0.85, 0.4, 0.55); c.fill_preserve()
        c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(2); c.stroke()
    chip(c, 330, 990, f'PAGADO {int(pago * 100)}%', (0.1, 0.12, 0.14), ease(ap(t, EV['pagas7'] - 0.2, 0.3)), 44, (0.45, 0.95, 0.5))
    casa(c, 560, 1390, 300, 1, ease(ap(t, EV['construir7'], 0.8)))
    chico(c, 200, 1640, 260, brazo=ap(t, EV['tuyo7'], 0.4))
    globo(c, 220, 1250, '31 años', 1)
    if t >= EV['tuyo7']: chip(c, 760, 1420, 'ES TUYO', VERDEB, ease(ap(t, EV['tuyo7'], 0.35)), 40)

def portapapeles(c, x, y, t, items, p=1.0):
    with pushed(c, x, y, back(p), cl(p * 3)):
        rrect(c, x - 300, y - 380, 600, 760, 24); fill(c, (0.62, 0.42, 0.24))
        rrect(c, x - 270, y - 340, 540, 700, 12); fill(c, (0.98, 0.97, 0.94))
        rrect(c, x - 110, y - 410, 220, 70, 16); fill(c, (0.6, 0.6, 0.62)); circ(c, x, y - 392, 12, (0.35, 0.35, 0.38))
        text(c, 'ANTES DE COMPRAR', x, y - 250, 42, (0.85, 0.15, 0.12), 1, True, 'c', black=True)
        cols = [(0.15, 0.7, 0.6), (0.55, 0.35, 0.9), (0.95, 0.55, 0.15)]
        for k, (tit, sub, on) in enumerate(items):
            yy = y - 150 + k * 165
            if on > 0:
                rrect(c, x - 245, yy - 55, 490, 130, 18); fill(c, cols[k], 0.15 * on); rrect(c, x - 245, yy - 55, 490, 130, 18); c.set_source_rgba(*cols[k], on); c.set_line_width(3); c.stroke()
            circ(c, x - 200, yy + 8, 28, cols[k]); text(c, str(k + 1), x - 200, yy + 22, 36, BLANCO, 1, True, 'c', black=True)
            if on > 0:
                text(c, tit, x - 155, yy + 12, 38, (0.12, 0.12, 0.15), on, True, black=True)
                text(c, sub, x - 155, yy + 52, 24, (0.4, 0.4, 0.45), on, False)
            else: text(c, '? ? ?', x - 155, yy + 22, 44, (0.6, 0.6, 0.65), 1, True, black=True)
            c.rectangle(x + 175, yy - 18, 46, 46); c.set_source_rgb(0.25, 0.25, 0.28); c.set_line_width(4); c.stroke()
            if on >= 1:
                q = 1.0; c.move_to(x + 180, yy + 4); c.line_to(x + 196, yy + 22); c.line_to(x + 232, yy - 26)
                c.set_source_rgb(0.15, 0.68, 0.3); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

def e8(c, t, lt):
    lote(c, t); chico(c, 140, 1700, 240)
    ev = [('UBICACIÓN', 'una zona que crece', 'ubic8'), ('ESCRITURAS', 'que sea tuyo de verdad', 'escrit8'), ('MENSUALIDAD', 'que no te ahogue', 'mensual8')]
    items = [(a, b, ap(t, EV[e] - 0.1, 0.25)) for a, b, e in ev]
    portapapeles(c, 560, 1180, t, items, ease(ap(t, EV['revisa8'] - 0.3, 0.4)))

def ventana(c, x, y, abre):
    rrect(c, x - 110, y - 170, 220, 340, 6); fill(c, (0.85, 0.9, 0.95))
    c.rectangle(x - 95, y - 155, 190, 310); fill(c, (0.6, 0.78, 0.95))
    c.rectangle(x - 4, y - 155, 8, 310); fill(c, (0.85, 0.9, 0.95))
    c.move_to(x + 4, y - 155); c.line_to(x + 4 + 100 * abre, y - 135); c.line_to(x + 4 + 100 * abre, y + 135); c.line_to(x + 4, y + 155); c.close_path(); fill(c, (0.75, 0.88, 1), 0.8)

def e9(c, t, lt):
    if t < EV['pero9'] - 0.15:
        mes = 1 + int(11 * ease(ap(t, EV['renta9'], max(0.6, EV['pero9'] - EV['renta9']))))
        rrect(c, 230, 780, 190, 220, 14); fill(c, BLANCO); rrect(c, 230, 780, 190, 56, 14); fill(c, (0.9, 0.2, 0.15)); c.rectangle(230, 815, 190, 21); fill(c, (0.9, 0.2, 0.15))
        text(c, 'RENTA', 325, 822, 30, BLANCO, 1, True, 'c', black=True); text(c, f'MES {mes}', 325, 950, 54, NEGRO, 1, True, 'c', black=True)
        ventana(c, 700, 900, 1)
        rnd = np.random.default_rng(3)
        for k in range(12):
            t0 = EV['renta9'] + k * 0.35
            if t < t0: continue
            q = (t - t0) / 1.1
            if q > 1: continue
            x = lerp(470, 900, q) + rnd.uniform(-30, 30); y = lerp(1450, 760, q) - 200 * math.sin(q * math.pi)
            billete(c, x, y, 46, q * 6 + k, 1 - q * 0.5)
        if t >= EV['regresa9'] - 0.2: sello_txt(c, 540, 1180, 'NO REGRESA', ap(t, EV['regresa9'] - 0.2, 0.25))
        chico(c, 470, 1640, 300)
        return
    lote(c, t); casa(c, 560, 1390, 300)
    chip(c, 820, 1470, 'PAGADO', VERDEB, ease(ap(t, EV['pagado9'] - 0.1, 0.35)), 40)
    if t >= EV['contigo9'] - 0.2:
        p = back(ap(t, EV['contigo9'] - 0.2, 0.4)); circ(c, 560, 900, 90 * p, VERDEB); check(c, 560, 900, 60 * p, BLANCO)
    chico(c, 230, 1640, 260, brazo=ap(t, EV['contigo9'], 0.4))

def sello_txt(c, x, y, txt, p, rot=-0.12):
    if p <= 0: return
    with pushed(c, x, y, lerp(1.8, 1.0, ease(p)), cl(p * 2), rot):
        font(c, 70, True, True); w = tw(c, txt) + 50
        rrect(c, x - w / 2, y - 55, w, 110, 10); fill(c, BLANCO, 0.9)
        rrect(c, x - w / 2, y - 55, w, 110, 10); c.set_source_rgb(0.85, 0.12, 0.1); c.set_line_width(9); c.stroke()
        text(c, txt, x, y + 25, 70, (0.85, 0.12, 0.1), 1, True, 'c', black=True)

def apto(c, x, base, s):
    c.rectangle(x - s * 0.4, base - s * 1.1, s * 0.8, s * 1.1); fill(c, (0.55, 0.6, 0.75))
    for r in range(5):
        for k in range(3): c.rectangle(x - s * 0.32 + k * s * 0.24, base - s * 1.02 + r * s * 0.2, s * 0.16, s * 0.12); fill(c, (1, 0.85, 0.5))

def carro(c, x, base, s):
    rrect(c, x - s * 0.6, base - s * 0.45, s * 1.2, s * 0.3, s * 0.1); fill(c, (0.9, 0.15, 0.12))
    c.move_to(x - s * 0.35, base - s * 0.45); c.line_to(x - s * 0.2, base - s * 0.72); c.line_to(x + s * 0.25, base - s * 0.72); c.line_to(x + s * 0.4, base - s * 0.45); c.close_path(); fill(c, (0.9, 0.15, 0.12))
    c.move_to(x - s * 0.28, base - s * 0.47); c.line_to(x - s * 0.17, base - s * 0.67); c.line_to(x + s * 0.22, base - s * 0.67); c.line_to(x + s * 0.33, base - s * 0.47); c.close_path(); fill(c, (0.7, 0.85, 1))
    for dx in (-0.33, 0.33): circ(c, x + dx * s, base - s * 0.15, s * 0.15, (0.1, 0.1, 0.12)); circ(c, x + dx * s, base - s * 0.15, s * 0.06, (0.7, 0.7, 0.72))

def tarjeta(c, x, y, txt, dib, p):
    if p <= 0: return
    with pushed(c, x, y, back(p), cl(p * 3)):
        rrect(c, x - 200, y - 190, 400, 380, 30); fill(c, (0.98, 0.97, 0.96))
        rrect(c, x - 200, y - 190, 400, 380, 30); c.set_source_rgb(*ROJO); c.set_line_width(5); c.stroke()
        dib(x, y + 40)
        rrect(c, x - 150, y + 90, 300, 66, 33); fill(c, ROJO); text(c, txt, x, y + 136, 36, BLANCO, 1, True, 'c', black=True)

def e10(c, t, lt):
    with pushed(c, 540, 640, back(ap(lt, 0, 0.45))):
        rrect(c, 240, 560, 600, 160, 40); fill(c, BLANCO); logo(c, 540, 640, 500)
    if t >= EV['drop10'] - 0.2: chip(c, 540, 840, 'DROPSHIPPING', (0.12, 0.12, 0.16), back(ap(t, EV['drop10'] - 0.2, 0.4)), 54, AMARB)
    items = [('TERRENOS', 'terrenos10', lambda x, y: (lote_mini(c, x, y))), ('CASAS', 'casas10', lambda x, y: casa(c, x, y + 30, 170)),
             ('APARTAMENTOS', 'aptos10', lambda x, y: apto(c, x, y + 30, 170)), ('CARROS', 'carros10', lambda x, y: carro(c, x, y + 30, 260))]
    for k, (txt, e, dib) in enumerate(items):
        x = 300 + (k % 2) * 480; y = 1160 + (k // 2) * 430
        tarjeta(c, x, y, txt if len(txt) < 11 else 'APTOS', dib, ap(t, EV[e] - 0.25, 0.4))

def lote_mini(c, x, y):
    c.move_to(x - 90, y - 70); c.line_to(x + 90, y - 70); c.line_to(x + 140, y + 30); c.line_to(x - 140, y + 30); c.close_path(); fill(c, TIERRA)
    c.move_to(x - 90, y - 70); c.line_to(x + 90, y - 70); c.line_to(x + 140, y + 30); c.line_to(x - 140, y + 30); c.close_path(); c.set_source_rgb(0.95, 0.55, 0.2); c.set_line_width(5); c.stroke()

def e11(c, t, lt):
    with pushed(c, 540, 1000, back(ap(t, EV['comenta11'] - 0.2, 0.4))):
        rrect(c, 160, 880, 760, 200, 30); fill(c, (0.1, 0.09, 0.1)); rrect(c, 160, 880, 760, 200, 30); c.set_source_rgb(*ROJO); c.set_line_width(4); c.stroke()
        circ(c, 240, 960, 40, BLANCO); circ(c, 240, 948, 14, NEGRO); c.new_sub_path(); c.arc(240, 980, 20, math.pi, 2 * math.pi); fill(c, NEGRO)
        text(c, 'Tu comentario', 300, 945, 28, GRIS, 1, False)
        n = int(cl((t - EV['sumi11'] + 0.2) / 0.5) * 7)
        text(c, 'SUMIAGO'[:n], 300, 1040, 80, ROJO, 1, True, black=True)
    if t >= EV['clic11'] - 0.3:
        p = back(ap(t, EV['clic11'] - 0.3, 0.4))
        with pushed(c, 540, 1400, p):
            rrect(c, 200, 1250, 680, 300, 34); fill(c, BLANCO)
            circ(c, 300, 1340, 56, (0.92, 0.92, 0.94)); logo(c, 300, 1340, 100)
            text(c, '@sumiago', 380, 1330, 40, NEGRO, 1, True, black=True); text(c, 'Enlace en mi perfil', 380, 1375, 26, GRIS, 1, False)
            rrect(c, 260, 1430, 560, 84, 42); fill(c, ROJO); text(c, 'sumiago.com', 540, 1486, 40, BLANCO, 1, True, 'c', black=True)
        if t >= EV['enlace11']:
            q = ap(t, EV['enlace11'], 0.5); hx, hy = lerp(900, 640, ease(q)), lerp(1750, 1500, ease(q))
            circ(c, hx, hy, 34, PIELC); c.rectangle(hx - 16, hy, 32, 120); fill(c, PIELC)
            if q >= 1: c.new_sub_path(); c.arc(hx, hy - 20, 30 + 40 * ap(t, EV['enlace11'] + 0.5, 0.4), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 1 - ap(t, EV['enlace11'] + 0.5, 0.4)); c.set_line_width(5); c.stroke()
    if t >= EV['envio11'] - 0.2:
        p = back(ap(t, EV['envio11'] - 0.2, 0.4))
        with pushed(c, 540, 1720, p):
            rrect(c, 230, 1660, 620, 120, 60); fill(c, VERDEB); text(c, 'Te envío la información', 540, 1735, 38, BLANCO, 1, True, 'c', black=True)
    with pushed(c, 540, 640, back(ap(lt, 0, 0.45))):
        rrect(c, 240, 560, 600, 160, 40); fill(c, BLANCO); logo(c, 540, 640, 500)

ESC = [e0, e1, e2, e3, e4, e5, e6, e7, e8, e9, e10, e11]

if __name__ == '__main__':
    correr(ESC, fondo, subs_ref)
