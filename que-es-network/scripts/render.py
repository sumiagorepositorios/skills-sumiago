"""Render del video "¿Qué es el network marketing?" (Día 89 de Tareas Diarias) en 1080x1920 a 30 fps, dibujado con cairo.
Mismos escenarios del video de referencia (supermercado, caja, TV de ofertas, tarjeta de cliente preferente, -100%,
salida con clientes, sala con sofá, empresa y publicidad, red que crece, la X roja, puerta "Tu negocio")
pero con los colores de Sumiago: rojo, negro, blanco y gris.
Uso (desde la carpeta de trabajo, donde están voice.wav y durs.json):
  python render.py test 2 10 20 ...      -> imágenes test_XX.jpg en esos segundos
  python render.py seg INI FIN salida.mp4  -> cuadros INI..FIN-1 en un mp4 sin sonido
  python render.py total                   -> número total de cuadros
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from motor import *
import motor as M

M.KEY.update({'network', 'supermercado', 'televisión', 'preferente', '21', '100%', 'conviene', 'porcentaje', 'gratis', 'publicidad',
              'equipo', 'registrar', 'servicio', 'fácil', 'poco', 'propio', 'país', 'automático', 'sumiago', 'enlace', 'crm', 'vsl', 'clic'})
ROJO2 = (0.62, 0.02, 0.02); OSC = (0.11, 0.11, 0.13); OSC2 = (0.17, 0.17, 0.2); GRIS2 = (0.42, 0.43, 0.47)
PANT = (0.15, 0.16, 0.2); ORO = (0.96, 0.78, 0.3); VERDE_B = (0.2, 0.62, 0.32)
C_CLIENTE = ROJO; C_CAJERA = GRIS2
AMIGOS = [(0.92, 0.92, 0.94), (0.32, 0.33, 0.37), (0.7, 0.08, 0.1)]
PIELES = [PIEL, PIEL2, PIEL3, (0.78, 0.58, 0.42)]

# ---------------- subtítulos (palabra a palabra, la clave en recuadro rojo) ----------------
def subs_ref(c, t, y=300, size=54, ancho=900):
    ch = None
    for k in M.chunks:
        if k[0][0] - 0.05 <= t < k[-1][1] + 0.2: ch = k
    if ch is None or t > T.starts[-1] + durs[-1]: return
    font(c, size, True); sp = 15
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
                c.save(); font(c, size, on or k); c.move_to(x + 3, yy + 4); c.text_path(M._disp(w[2])); c.set_source_rgba(0, 0, 0, 0.55 * p); c.fill(); c.restore()
                if k:
                    pad = 7; bx, by, bw, bh = x - pad, yy - size * 0.84, ww + 2 * pad, size * 1.12
                    c.rectangle(bx, by, bw, bh); fill(c, ROJO2, 0.45 * p)
                    c.rectangle(bx, by, bw, bh); c.set_source_rgba(*ROJO, p); c.set_line_width(3); c.stroke()
                    for dx, dy in ((bx, by), (bx + bw, by + bh)):
                        circ(c, dx, dy, 6, BLANCO, p); c.new_sub_path(); c.arc(dx, dy, 6, 0, 2 * math.pi); c.set_source_rgba(*ROJO, p); c.set_line_width(2); c.stroke()
                col = BLANCO if (on or k) else (0.62, 0.62, 0.66)
                text(c, M._disp(w[2]), x, yy, size, col, p, on or k)
            x += ww + sp

# ---------------- fondos ----------------
def _fondo_super():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, 1200); g.add_color_stop_rgb(0, 0.09, 0.09, 0.11); g.add_color_stop_rgb(1, 0.17, 0.17, 0.2)
    c.set_source(g); c.paint()
    rnd = np.random.default_rng(11)
    cols = [ROJO, BLANCO, (0.78, 0.79, 0.82), (0.55, 0.05, 0.05), (0.32, 0.33, 0.37), (0.95, 0.35, 0.3), (0.9, 0.9, 0.92)]
    for fila in range(5):
        yb = 360 + fila * 190
        x = 10
        while x < W - 20:
            kind = rnd.integers(0, 3); col = cols[rnd.integers(0, len(cols))]; wd = rnd.integers(46, 86)
            if kind == 0:  # caja
                h = rnd.integers(90, 150); rrect(c, x, yb - h, wd, h, 6); fill(c, col)
                c.rectangle(x + 8, yb - h * 0.62, wd - 16, h * 0.22); fill(c, BLANCO if col != BLANCO else ROJO, 0.85)
            elif kind == 1:  # botella
                h = rnd.integers(110, 160); rrect(c, x + 4, yb - h * 0.72, wd - 8, h * 0.72, 12); fill(c, col)
                rrect(c, x + wd / 2 - 9, yb - h, 18, h * 0.32, 5); fill(c, col)
                c.rectangle(x + 4, yb - h * 0.45, wd - 8, h * 0.16); fill(c, BLANCO if col != BLANCO else ROJO, 0.85)
            else:  # lata
                h = rnd.integers(70, 100); rrect(c, x, yb - h, wd, h, 8); fill(c, col)
                c.rectangle(x, yb - h + 10, wd, 6); fill(c, (1, 1, 1), 0.35)
            x += wd + rnd.integers(6, 16)
        rrect(c, 0, yb, W, 22, 3); fill(c, (0.78, 0.79, 0.82)); c.rectangle(0, yb + 22, W, 10); fill(c, (0.35, 0.36, 0.4))
        for k in range(6):
            rrect(c, 40 + k * 190, yb + 4, 86, 24, 4); fill(c, BLANCO); text(c, f'${rnd.integers(1, 9)},{rnd.integers(10, 99)}', 83 + k * 190, yb + 23, 18, ROJO, 1, True, 'c')
    # piso con baldosas en perspectiva
    y0 = 1300
    g = cairo.LinearGradient(0, y0, 0, H); g.add_color_stop_rgb(0, 0.72, 0.73, 0.76); g.add_color_stop_rgb(1, 0.9, 0.9, 0.92)
    c.rectangle(0, y0, W, H - y0); c.set_source(g); c.fill()
    c.set_source_rgba(0.5, 0.5, 0.55, 0.5); c.set_line_width(2)
    for k in range(-12, 13):
        c.move_to(W / 2 + k * 60, y0); c.line_to(W / 2 + k * 260, H); c.stroke()
    yy = y0; d = 30
    while yy < H: c.move_to(0, yy); c.line_to(W, yy); c.stroke(); yy += d; d *= 1.35
    # franja "OFERTA · SÚPER" arriba
    return s
SUPER = None
def banda(c, t, y=60, a=1.0):
    c.rectangle(0, y - 44, W, 62); fill(c, ROJO, a)
    font(c, 34, True, True); s = 'OFERTA · SÚPER · '; ww = tw(c, s); x = -((t * 120) % ww)
    while x < W: text(c, s, x, y, 34, BLANCO, a, True, black=True); x += ww

def fondo(c, t, i):
    global SUPER
    if i <= 4:
        if SUPER is None: SUPER = _fondo_super()
        c.set_source_surface(SUPER, 0, 0); c.paint()
        g = cairo.LinearGradient(0, 0, 0, 560); g.add_color_stop_rgba(0, 0, 0, 0, 0.92); g.add_color_stop_rgba(0.6, 0, 0, 0, 0.8); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        c.rectangle(0, 0, W, 560); c.set_source(g); c.fill()
    elif i == 5:
        g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.18, 0.06, 0.07); g.add_color_stop_rgb(1, 0.3, 0.1, 0.1)
        c.set_source(g); c.paint()
        c.rectangle(0, 1380, W, H - 1380); fill(c, (0.22, 0.13, 0.1))
        c.save(); c.translate(540, 1560); c.scale(1, 0.22); c.arc(0, 0, 520, 0, 2 * math.pi); c.restore(); fill(c, (0.55, 0.08, 0.08))
        c.save(); c.translate(540, 1560); c.scale(1, 0.22); c.arc(0, 0, 440, 0, 2 * math.pi); c.restore(); c.set_source_rgba(1, 1, 1, 0.12); c.set_line_width(4); c.stroke()
        # cuadro y lámpara
        rrect(c, 640, 560, 300, 220, 8); fill(c, (0.75, 0.55, 0.2)); c.rectangle(658, 578, 264, 184); fill(c, (0.35, 0.5, 0.6))
        c.move_to(658, 762); c.line_to(760, 660); c.line_to(830, 720); c.line_to(880, 680); c.line_to(922, 730); c.line_to(922, 762); c.close_path(); fill(c, (0.25, 0.4, 0.3))
        circ(c, 860, 625, 22, AMAR)
        g = cairo.RadialGradient(140, 700, 10, 140, 700, 380); g.add_color_stop_rgba(0, 1, 0.85, 0.55, 0.45); g.add_color_stop_rgba(1, 1, 0.85, 0.55, 0)
        c.set_source(g); c.paint()
        c.move_to(90, 640); c.line_to(190, 640); c.line_to(170, 720); c.line_to(110, 720); c.close_path(); fill(c, (0.95, 0.85, 0.65))
        c.rectangle(136, 720, 8, 560); fill(c, (0.2, 0.2, 0.22))
    else:
        g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.07, 0.07, 0.09); g.add_color_stop_rgb(0.6, 0.12, 0.08, 0.1); g.add_color_stop_rgb(1, 0.05, 0.05, 0.06)
        c.set_source(g); c.paint()
        rnd = np.random.default_rng(5)
        for k in range(70):
            x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1, 3)
            circ(c, x, y, r, BLANCO, 0.15 + 0.25 * (0.5 + 0.5 * math.sin(t * 1.5 + k)))
        g = cairo.RadialGradient(540, 1100, 20, 540, 1100, 900); g.add_color_stop_rgba(0, 0.55, 0.05, 0.05, 0.35); g.add_color_stop_rgba(1, 0.55, 0.05, 0.05, 0)
        c.set_source(g); c.paint()

# ---------------- personajes ----------------
def muneco(c, x, base, s, camisa, piel=PIEL, pelo=PELO, bL=0.18, bR=0.18, cara=1, gorra=None, mirar=0.0, alpha=1.0, mano_obj=None, brillo=0.0, pelo_largo=False):
    """persona de cuerpo entero estilo plano. s = altura total. bL/bR = ángulo del brazo (0 abajo, 1.57 horizontal hacia afuera)"""
    u = s / 10.0
    with pushed(c, x, base, 1, alpha):
        if brillo > 0:
            g = cairo.RadialGradient(x, base - 5 * u, u, x, base - 5 * u, 7 * u); g.add_color_stop_rgba(0, 1, 0.9, 0.7, 0.55 * brillo); g.add_color_stop_rgba(1, 1, 0.9, 0.7, 0)
            c.set_source(g); c.arc(x, base - 5 * u, 7 * u, 0, 2 * math.pi); c.fill()
        c.save(); c.translate(x, base + 0.05 * u); c.scale(1, 0.22); c.arc(0, 0, 2.2 * u, 0, 2 * math.pi); c.restore(); fill(c, (0, 0, 0), 0.25)
        for sx in (-1, 1):
            c.rectangle(x + sx * 0.75 * u - 0.55 * u, base - 3.6 * u, 1.1 * u, 3.3 * u); fill(c, PANT)
            rrect(c, x + sx * 0.75 * u - 0.7 * u, base - 0.5 * u, 1.4 * u, 0.55 * u, 0.25 * u); fill(c, (0.08, 0.08, 0.09))
        manos = {}
        for sx, a in ((-1, bL), (1, bR)):
            sxp, syp = x + sx * 1.45 * u, base - 6.7 * u
            ex, ey = sxp + sx * math.sin(a) * 3.1 * u, syp + math.cos(a) * 3.1 * u
            c.move_to(sxp, syp); c.line_to(ex, ey); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(0.85 * u)
            c.set_source_rgb(*tuple(v * 0.85 for v in camisa)); c.stroke()
            circ(c, ex, ey, 0.45 * u, piel); manos[sx] = (ex, ey)
        rrect(c, x - 1.75 * u, base - 7.2 * u, 3.5 * u, 3.9 * u, 0.7 * u); fill(c, camisa)
        c.rectangle(x - 1.75 * u, base - 3.75 * u, 3.5 * u, 0.45 * u); fill(c, (0.1, 0.1, 0.12))
        c.rectangle(x - 0.38 * u, base - 7.75 * u, 0.76 * u, 0.7 * u); fill(c, piel)
        hy = base - 9.0 * u
        if pelo_largo:
            rrect(c, x - 1.55 * u, hy - 1.2 * u, 3.1 * u, 3.0 * u, 1.0 * u); fill(c, pelo)
        for sx in (-1, 1): circ(c, x + sx * 1.38 * u, hy + 0.1 * u, 0.28 * u, piel)
        rrect(c, x - 1.38 * u, hy - 1.3 * u, 2.76 * u, 2.65 * u, 1.05 * u); fill(c, piel)
        c.new_path(); c.arc(x, hy - 0.15 * u, 1.45 * u, math.pi * 1.05, math.pi * 1.95)
        c.curve_to(x + 1.0 * u, hy - 0.75 * u, x - 0.2 * u, hy - 0.95 * u, x - 1.38 * u, hy - 0.5 * u); c.close_path(); fill(c, pelo)
        for sx in (-1, 1): circ(c, x + sx * 0.55 * u + mirar * 0.25 * u, hy + 0.05 * u, 0.2 * u, (0.12, 0.09, 0.08))
        c.set_line_width(0.16 * u); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(0.45, 0.13, 0.12)
        my = hy + 0.65 * u
        if cara > 0: c.arc(x + mirar * 0.15 * u, my - 0.3 * u, 0.42 * u, 0.25 * math.pi, 0.75 * math.pi)
        elif cara < 0: c.arc(x, my + 0.25 * u, 0.35 * u, 1.25 * math.pi, 1.75 * math.pi)
        else: c.move_to(x - 0.3 * u, my); c.line_to(x + 0.3 * u, my)
        c.stroke()
        if gorra:
            c.new_path(); c.arc(x, hy - 0.55 * u, 1.45 * u, math.pi, 2 * math.pi); c.close_path(); fill(c, gorra)
            rrect(c, x - 0.2 * u, hy - 0.75 * u, 2.2 * u, 0.4 * u, 0.2 * u); fill(c, tuple(v * 0.75 for v in gorra))
            circ(c, x, hy - 1.25 * u, 0.32 * u, BLANCO)
        if mano_obj: mano_obj(c, manos)
    return manos

def billete(c, x, y, s, rot=0.0, a=1.0):
    with pushed(c, x, y, 1, a, rot):
        rrect(c, x - s, y - s * 0.5, 2 * s, s, s * 0.1); fill(c, VERDE_B)
        rrect(c, x - s * 0.85, y - s * 0.38, 1.7 * s, 0.76 * s, s * 0.08); c.set_source_rgb(0.75, 0.95, 0.75); c.set_line_width(s * 0.06); c.stroke()
        text(c, '$', x, y + s * 0.22, s * 0.65, BLANCO, 1, True, 'c', black=True)

def moneda(c, x, y, r, a=1.0, txt='$'):
    circ(c, x, y, r, (0.85, 0.6, 0.12), a); circ(c, x, y, r * 0.82, ORO, a)
    text(c, txt, x, y + r * 0.38, r * 1.05, (0.6, 0.38, 0.05), a, True, 'c', black=True)

def tarjeta(c, cx, cy, w, rot=0.0, s=1.0, a=1.0):
    """tarjeta CLIENTE PREFERENTE (negra con franja roja)"""
    h = w * 0.62
    with pushed(c, cx, cy, s, a, rot):
        x, y = cx - w / 2, cy - h / 2
        c.save(); rrect(c, x + 6, y + 10, w, h, w * 0.06); fill(c, (0, 0, 0), 0.35); c.restore()
        g = cairo.LinearGradient(x, y, x + w, y + h); g.add_color_stop_rgb(0, 0.16, 0.16, 0.19); g.add_color_stop_rgb(1, 0.05, 0.05, 0.06)
        rrect(c, x, y, w, h, w * 0.06); c.set_source(g); c.fill()
        c.save(); rrect(c, x, y, w, h, w * 0.06); c.clip(); c.rectangle(x, y + h * 0.7, w, h * 0.08); fill(c, ROJO); c.restore()
        rrect(c, x + w * 0.08, y + h * 0.2, w * 0.16, h * 0.2, w * 0.02); fill(c, ORO)
        estrella(c, x + w * 0.85, y + h * 0.25, w * 0.07, BLANCO)
        text(c, 'CLIENTE', x + w * 0.08, y + h * 0.56, w * 0.085, BLANCO, 1, True, black=True)
        text(c, 'PREFERENTE', x + w * 0.08, y + h * 0.66, w * 0.085, BLANCO, 1, True, black=True)

def producto(c, x, base, k, s=1.0):
    cols = [ROJO, BLANCO, GRIS, (0.55, 0.05, 0.05)]; col = cols[k % 4]
    if k % 3 == 0: rrect(c, x - 22 * s, base - 60 * s, 44 * s, 60 * s, 5 * s); fill(c, col)
    elif k % 3 == 1:
        rrect(c, x - 16 * s, base - 54 * s, 32 * s, 54 * s, 8 * s); fill(c, col); rrect(c, x - 7 * s, base - 72 * s, 14 * s, 20 * s, 4 * s); fill(c, col)
    else: rrect(c, x - 18 * s, base - 40 * s, 36 * s, 40 * s, 6 * s); fill(c, col)
    c.rectangle(x - 14 * s, base - 30 * s, 28 * s, 8 * s); fill(c, ROJO if col == BLANCO else BLANCO, 0.8)

def caja_registradora(c, t, conv=True):
    # mostrador y banda
    rrect(c, 560, 1250, 560, 420, 18); fill(c, OSC2)
    c.rectangle(560, 1250, 560, 40); fill(c, (0.75, 0.76, 0.8))
    c.rectangle(560, 1290, 560, 16); fill(c, ROJO)
    c.rectangle(580, 1214, 500, 36); fill(c, (0.06, 0.06, 0.07))
    off = (t * 80) % 40 if conv else 0
    for k in range(14):
        xx = 580 + k * 40 - off
        if 580 <= xx <= 1078: c.move_to(xx, 1216); c.line_to(xx, 1248); c.set_source_rgba(1, 1, 1, 0.15); c.set_line_width(3); c.stroke()
    for k in range(4): producto(c, 640 + k * 100 - (off if conv else 0) * 0.0, 1216, k + 1, 1.1)
    # pantalla del total
    c.rectangle(1000, 1000, 14, 214); fill(c, (0.3, 0.3, 0.33))
    rrect(c, 900, 930, 170, 90, 12); fill(c, (0.06, 0.06, 0.07)); text(c, '$ 87,40', 985, 990, 36, ROJO, 1, True, 'c', black=True)

def tele(c, cx, cy, w, h, t, apagar=None):
    rrect(c, cx - w / 2 - 14, cy - h / 2 - 14, w + 28, h + 28, 18); fill(c, (0.04, 0.04, 0.05))
    c.rectangle(cx - 10, cy - h / 2 - 120, 20, 110); fill(c, (0.25, 0.25, 0.28))
    c.save(); c.rectangle(cx - w / 2, cy - h / 2, w, h); c.clip()
    q = 0 if apagar is None else cl((t - apagar) / 0.35)
    if q < 1:
        g = cairo.RadialGradient(cx, cy, 10, cx, cy, w * 0.7); g.add_color_stop_rgb(0, 1, 0.82, 0.25); g.add_color_stop_rgb(1, 0.95, 0.45, 0.1)
        c.rectangle(cx - w / 2, cy - h / 2, w, h); c.set_source(g); c.fill()
        for k in range(12):
            a = k * math.pi / 6 + t * 0.6
            c.move_to(cx, cy); c.line_to(cx + math.cos(a) * w, cy + math.sin(a) * w); c.line_to(cx + math.cos(a + 0.18) * w, cy + math.sin(a + 0.18) * w); c.close_path(); fill(c, BLANCO, 0.15)
        pul = 1 + 0.05 * math.sin(t * 8)
        with pushed(c, cx, cy - h * 0.08, pul, 1, -0.06):
            rrect(c, cx - w * 0.36, cy - h * 0.3, w * 0.72, h * 0.36, 14); fill(c, ROJO)
            text(c, '¡OFERTA!', cx, cy - h * 0.02, h * 0.22, BLANCO, 1, True, 'c', black=True)
        rrect(c, cx - w * 0.2, cy + h * 0.16, w * 0.4, h * 0.15, h * 0.07); fill(c, OSC)
        text(c, '¡SOLO HOY!', cx, cy + h * 0.27, h * 0.09, BLANCO, 1, True, 'c', black=True)
        # megáfono
        c.move_to(cx - w * 0.46, cy - h * 0.18); c.line_to(cx - w * 0.33, cy - h * 0.28); c.line_to(cx - w * 0.33, cy + h * 0.02); c.line_to(cx - w * 0.46, cy - h * 0.06); c.close_path(); fill(c, BLANCO)
    if q > 0:
        c.rectangle(cx - w / 2, cy - h / 2, w, h); fill(c, (0.03, 0.03, 0.04), q)
        if q < 1: c.rectangle(cx - w / 2 * (1 - q), cy - 3, w * (1 - q), 6); fill(c, BLANCO, 1 - q)
    c.restore()

def globo_pensar(c, x, y, w, h, p, dibuja):
    if p <= 0: return
    with pushed(c, x, y + h / 2, back(p), cl(p * 3)):
        for k, (dx, dy, r) in enumerate(((-w * 0.32, h * 0.62, 14), (-w * 0.4, h * 0.8, 9))): circ(c, x + dx, y + dy, r, BLANCO)
        rrect(c, x - w / 2, y - h / 2, w, h, h / 2); fill(c, BLANCO)
        dibuja(c, x, y)

def etiqueta(c, x, y, txt, size=30, col=ROJO, tcol=BLANCO, rot=0.0, s=1.0, a=1.0):
    font(c, size, True, True); w = tw(c, txt) + size
    with pushed(c, x, y, s, a, rot):
        c.move_to(x - w / 2 - size * 0.5, y); c.line_to(x - w / 2, y - size * 0.75); c.line_to(x + w / 2, y - size * 0.75)
        c.line_to(x + w / 2, y + size * 0.75); c.line_to(x - w / 2, y + size * 0.75); c.close_path(); fill(c, col)
        circ(c, x - w / 2 + 4, y, size * 0.14, BLANCO)
        text(c, txt, x + size * 0.12, y + size * 0.36, size, tcol, 1, True, 'c', black=True)

def carrito(c, x, base, s, lleno=0, tags=0.0, t=0):
    u = s / 10
    c.set_source_rgb(0.75, 0.76, 0.8); c.set_line_width(0.35 * u); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(x - 5 * u, base - 7 * u); c.line_to(x - 3.6 * u, base - 7 * u); c.line_to(x - 2.4 * u, base - 2 * u); c.line_to(x + 4.6 * u, base - 2 * u); c.line_to(x + 5.4 * u, base - 6 * u); c.line_to(x - 2.9 * u, base - 6 * u); c.stroke()
    for k in range(1, 6):
        xx = x - 2.9 * u + k * 1.4 * u; c.move_to(xx, base - 6 * u); c.line_to(xx - 0.15 * u, base - 2 * u); c.set_line_width(0.15 * u); c.stroke()
    for k in range(int(lleno)): producto(c, x - 1.8 * u + (k % 5) * 1.4 * u, base - 5.6 * u - (k // 5) * 0.4 * u, k, u / 11)
    for sx in (-1.6, 3.8): circ(c, x + sx * u, base - 0.6 * u, 0.6 * u, (0.15, 0.15, 0.17)); circ(c, x + sx * u, base - 0.6 * u, 0.25 * u, GRIS)
    if tags > 0:
        for k in range(5):
            p = back(ap(tags, k * 0.12, 0.3))
            if p > 0: etiqueta(c, x - 3 * u + k * 1.9 * u, base - 7.2 * u - (k % 2) * 1.2 * u, '-100%', 0.62 * u, ROJO, BLANCO, -0.25 + k * 0.12, p)

def edificio(c, x, base, w, h, luz=1.0, t=0):
    rrect(c, x - w / 2, base - h, w, h, 8); fill(c, (0.2, 0.21, 0.25))
    c.rectangle(x - w / 2, base - h - 50, w * 0.6, 50); fill(c, ROJO)
    text(c, 'EMPRESA', x - w / 2 + w * 0.3, base - h - 14, 30, BLANCO, 1, True, 'c', black=True)
    for j in range(int(h // 70) - 1):
        for i in range(3):
            on = luz * (0.6 + 0.4 * math.sin(t * 2 + i * 1.3 + j))
            rrect(c, x - w / 2 + 26 + i * (w - 52) / 3 + 6, base - h + 30 + j * 70, (w - 52) / 3 - 12, 40, 4); fill(c, AMAR, 0.35 + 0.6 * on)
    rrect(c, x - 30, base - 70, 60, 70, 4); fill(c, (0.08, 0.08, 0.1))

def valla(c, x, y, w, h, encendida=1.0):
    c.rectangle(x - 8, y + h / 2, 16, 380); fill(c, (0.3, 0.3, 0.33))
    rrect(c, x - w / 2 - 10, y - h / 2 - 10, w + 20, h + 20, 10); fill(c, (0.12, 0.12, 0.14))
    rrect(c, x - w / 2, y - h / 2, w, h, 6); fill(c, (0.08, 0.08, 0.09))
    rrect(c, x - w / 2, y - h / 2, w, h, 6); fill(c, ORO, encendida)
    text(c, 'PUBLICIDAD', x, y + 14, 40, OSC if encendida > 0.5 else GRIS2, 1, True, 'c', black=True)

def flujo_billetes(c, a, b, t, p, curva=-260, n=9, a_=1.0):
    """billetes que viajan de a hasta b por un arco; p = cuánto del arco está activo"""
    if p <= 0: return
    for k in range(n):
        q = ((t * 0.55 + k / n) % 1.0) * p
        x = (1 - q) ** 2 * a[0] + 2 * (1 - q) * q * (a[0] + b[0]) / 2 + q * q * b[0]
        y = (1 - q) ** 2 * a[1] + 2 * (1 - q) * q * ((a[1] + b[1]) / 2 + curva) + q * q * b[1]
        billete(c, x, y, 26, q * 3 + k, a_)

def gran_x(c, cx, cy, s, p):
    if p <= 0: return
    with pushed(c, cx, cy, lerp(1.6, 1, ease(p)), cl(p * 2)):
        for sg in (-1, 1):
            c.move_to(cx - s, cy - s * sg); c.line_to(cx + s, cy + s * sg)
            c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(1, 1, 1); c.set_line_width(s * 0.36); c.stroke()
            c.move_to(cx - s, cy - s * sg); c.line_to(cx + s, cy + s * sg); c.set_source_rgb(*ROJO); c.set_line_width(s * 0.26); c.stroke()

def puerta(c, x, base, w, h, txt, col=OSC2, letrero=ROJO, abierta=0.0, luz=0.0):
    if luz > 0:
        g = cairo.RadialGradient(x, base - h / 2, 10, x, base - h / 2, h); g.add_color_stop_rgba(0, 1, 0.9, 0.7, 0.5 * luz); g.add_color_stop_rgba(1, 1, 0.9, 0.7, 0)
        c.set_source(g); c.arc(x, base - h / 2, h, 0, 2 * math.pi); c.fill()
    rrect(c, x - w / 2 - 16, base - h - 16, w + 32, h + 16, 8); fill(c, (0.35, 0.25, 0.2))
    c.rectangle(x - w / 2, base - h, w, h); fill(c, (1, 0.95, 0.8) if abierta > 0 else OSC)
    ww = w * (1 - 0.7 * abierta)
    c.rectangle(x - w / 2, base - h, ww, h); fill(c, col)
    circ(c, x - w / 2 + ww - 24, base - h / 2, 8, ORO)
    font(c, 30, True, True); tw_ = tw(c, txt) + 30
    rrect(c, x - tw_ / 2, base - h * 0.78, tw_, 52, 6); fill(c, letrero)
    text(c, txt, x, base - h * 0.78 + 38, 30, BLANCO, 1, True, 'c', black=True)

def globo_tierra(c, cx, cy, r, t, p):
    if p <= 0: return
    with pushed(c, cx, cy, back(p), cl(p * 2)):
        circ(c, cx, cy, r, (0.2, 0.22, 0.28))
        c.save(); c.arc(cx, cy, r, 0, 2 * math.pi); c.clip()
        rnd = np.random.default_rng(3)
        for k in range(9):
            ang = rnd.uniform(0, 2 * math.pi); ox = ((rnd.uniform(-1, 1) + t * 0.08) % 2 - 1) * r
            c.save(); c.translate(cx + ox, cy + rnd.uniform(-0.6, 0.6) * r); c.scale(1, 0.6); c.arc(0, 0, rnd.uniform(0.18, 0.35) * r, 0, 2 * math.pi); c.restore(); fill(c, GRIS2)
        c.restore()
        c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(3)
        for k in (-0.5, 0, 0.5):
            c.save(); c.translate(cx, cy); c.scale(abs(k) + 0.05 if k else 0.05, 1); c.arc(0, 0, r, 0, 2 * math.pi); c.restore(); c.stroke()
            c.move_to(cx - r * math.sqrt(1 - k * k), cy + k * r); c.line_to(cx + r * math.sqrt(1 - k * k), cy + k * r); c.stroke()
        c.arc(cx, cy, r, 0, 2 * math.pi); c.set_source_rgb(*BLANCO); c.set_line_width(4); c.stroke()

def pin(c, x, y, s, p):
    if p <= 0: return
    with pushed(c, x, y, back(p)):
        c.move_to(x, y); c.curve_to(x - s * 0.9, y - s * 0.9, x - s * 0.7, y - s * 1.9, x, y - s * 1.9)
        c.curve_to(x + s * 0.7, y - s * 1.9, x + s * 0.9, y - s * 0.9, x, y); fill(c, ROJO)
        circ(c, x, y - s * 1.3, s * 0.32, BLANCO)

def engrane(c, cx, cy, r, ang, col, dientes=10):
    c.save(); c.translate(cx, cy); c.rotate(ang); c.new_path()
    for k in range(dientes * 2):
        a0 = k * math.pi / dientes; rr = r if k % 2 == 0 else r * 0.8
        c.arc(0, 0, rr, a0, a0 + math.pi / dientes)
    c.close_path(); fill(c, col)
    circ(c, 0, 0, r * 0.32, OSC); c.restore()

def chip(c, x, y, w, txt, icono, p, h=96):
    if p <= 0: return
    with pushed(c, x + w / 2, y + h / 2, back(p), cl(p * 2)):
        rrect(c, x, y, w, h, 22); fill(c, (0.13, 0.13, 0.15))
        rrect(c, x, y, w, h, 22); c.set_source_rgb(*ROJO); c.set_line_width(3); c.stroke()
        circ(c, x + 50, y + h / 2, 30, ROJO); icono(c, x + 50, y + h / 2)
        text(c, txt, x + 96, y + h / 2 + 13, 34, BLANCO, 1, True, black=True)

# iconos pequeños (centrados en x, y)
def ic_auto(c, x, y): engrane(c, x, y, 18, 0, BLANCO, 8)
def ic_tienda(c, x, y):
    c.rectangle(x - 15, y - 4, 30, 20); fill(c, BLANCO); c.move_to(x - 19, y - 4); c.line_to(x - 13, y - 16); c.line_to(x + 13, y - 16); c.line_to(x + 19, y - 4); c.close_path(); fill(c, BLANCO)
    c.rectangle(x - 5, y + 4, 10, 12); fill(c, ROJO)
def ic_anuncio(c, x, y):
    c.move_to(x - 16, y - 6); c.line_to(x + 10, y - 16); c.line_to(x + 10, y + 14); c.line_to(x - 16, y + 4); c.close_path(); fill(c, BLANCO); c.rectangle(x - 12, y + 4, 7, 12); fill(c, BLANCO)
def ic_pagina(c, x, y):
    rrect(c, x - 16, y - 18, 32, 36, 4); fill(c, BLANCO); c.rectangle(x - 11, y - 12, 22, 8); fill(c, ROJO)
    for k in range(2): c.rectangle(x - 11, y + 0 + k * 8, 22, 3); fill(c, ROJO)
def ic_crm(c, x, y):
    for k, hh in enumerate((14, 22, 30)): c.rectangle(x - 15 + k * 11, y + 15 - hh, 8, hh); fill(c, BLANCO)
def ic_video(c, x, y):
    c.move_to(x - 8, y - 13); c.line_to(x + 14, y); c.line_to(x - 8, y + 13); c.close_path(); fill(c, BLANCO)
def ic_curso(c, x, y):
    c.move_to(x - 20, y - 4); c.line_to(x, y - 14); c.line_to(x + 20, y - 4); c.line_to(x, y + 6); c.close_path(); fill(c, BLANCO)
    c.rectangle(x - 11, y, 22, 10); fill(c, BLANCO)
def ic_herram(c, x, y):
    c.save(); c.translate(x, y); c.rotate(-0.78); rrect(c, -4, -4, 8, 26, 3); fill(c, BLANCO)
    c.new_sub_path(); c.arc(0, -10, 10, 0, 2 * math.pi); fill(c, BLANCO); c.rectangle(-3, -22, 6, 10); fill(c, ROJO); c.restore()

def cursor(c, x, y, s=1.0, click=0.0):
    with pushed(c, x, y, s * (1 - 0.15 * math.sin(cl(click) * math.pi))):
        c.move_to(x, y); c.line_to(x, y + 56); c.line_to(x + 14, y + 42); c.line_to(x + 26, y + 66); c.line_to(x + 36, y + 61); c.line_to(x + 24, y + 38); c.line_to(x + 42, y + 38); c.close_path()
        c.set_source_rgb(*BLANCO); c.fill_preserve(); c.set_source_rgb(*NEGRO); c.set_line_width(3); c.stroke()
    if 0 < click < 1:
        c.arc(x, y, 20 + 50 * click, 0, 2 * math.pi); c.set_source_rgba(*ROJO, 1 - click); c.set_line_width(5); c.stroke()

def boca(t):
    """apertura de boca según la voz (0..1)"""
    for a, b, w, li in M.words:
        if a <= t < b: return 0.5 + 0.5 * math.sin((t - a) * 22)
    return 0.0

# ---------------- escenas ----------------
def e0(c, t, lt):
    banda(c, t)
    muneco(c, 150, 2050, 900, C_CLIENTE, mirar=1, bL=0.2, bR=0.6)
    p = back(ap(lt, 0.05, 0.45))
    with pushed(c, 540, 900, p, cl(p * 2), -0.04):
        rrect(c, 90, 640, 900, 520, 30); fill(c, ROJO2)
        for k in range(16):
            a = k * math.pi / 8 + t * 0.3
            c.save(); rrect(c, 90, 640, 900, 520, 30); c.clip()
            c.move_to(540, 900); c.line_to(540 + math.cos(a) * 900, 900 + math.sin(a) * 900); c.line_to(540 + math.cos(a + 0.2) * 900, 900 + math.sin(a + 0.2) * 900); c.close_path(); fill(c, ROJO, 0.55); c.restore()
        text(c, '¿QUÉ ES EL', 540, 760, 74, BLANCO, 1, True, 'c', black=True)
        q = back(ap(t, EV['network0'] - 0.1, 0.35))
        with pushed(c, 540, 880, q):
            text(c, 'NETWORK', 540, 915, 150, NEGRO, 1, True, 'c', black=True)
        q = back(ap(t, EV['marketing0'] - 0.1, 0.35))
        with pushed(c, 540, 1040, q):
            text(c, 'MARKETING?', 540, 1080, 118, BLANCO, 1, True, 'c', black=True)

def escena_caja(c, t, cam=(540, 1000, 1.0), apagar=None, manoX=None, tv_y=640):
    with pushed(c, cam[0], cam[1], cam[2]):
        banda(c, t, 60)
        tele(c, 540, tv_y, 520, 300, t, apagar)
        muneco(c, 820, 1560, 760, C_CAJERA, gorra=ROJO, mirar=-1, bL=0.5, bR=0.15, cara=1)
        caja_registradora(c, t)
        def mano(c, m):
            if manoX is not None:
                x, y = m[1]; billete(c, x + 20, y - 10, 46, -0.2)
        muneco(c, 330, 1830, 980, C_CLIENTE, mirar=1, bL=0.15, bR=manoX if manoX is not None else 0.2, mano_obj=mano)

def e1(c, t, lt):
    z = lerp(1.0, 1.06, inout(lt / durs[1]))
    br = lerp(0.2, 1.25, ease(ap(t, EV['pagas1'] - 0.1, 0.5)))
    escena_caja(c, t, (540, 1100, z), None, br if t >= EV['pagas1'] - 0.1 else None)
    if t >= EV['dice1'] - 0.2:
        p = ap(t, EV['dice1'] - 0.2, 0.3)
        with pushed(c, 860, 610, back(p)):
            rrect(c, 760, 560, 200, 100, 50); fill(c, BLANCO)
            c.move_to(800, 650); c.line_to(790, 690); c.line_to(840, 655); fill(c, BLANCO)
            for k in range(3): circ(c, 810 + k * 50, 610 - 8 * max(0, math.sin(t * 9 - k)), 13, GRIS2)

def e2(c, t, lt):
    # acercamiento a la TV que se apaga, luego tarjeta, precio y -100%
    zin = inout(ap(t, EV['dejamos2'] - 0.1, 0.6)); zout = inout(ap(t, EV['cliente2'] - 0.4, 0.6))
    z = lerp(1.0, lerp(1.7, 1.0, zout), zin) if True else 1
    cy = lerp(1100, lerp(640, 1100, zout), zin)
    escena_caja(c, t, (540, cy, z), EV['tele2'])
    if t >= EV['cliente2'] - 0.3:
        c.rectangle(0, 470, W, H); fill(c, (0.03, 0.03, 0.04), 0.7 * ease(ap(t, EV['cliente2'] - 0.3, 0.4)))
        p = back(ap(t, EV['cliente2'] - 0.2, 0.45))
        flot = 10 * math.sin(t * 2.4)
        tarjeta(c, 540, 960 + flot, 640, -0.08 + 0.03 * math.sin(t * 1.7), p, cl(p * 2))
    if t >= EV['d21'] - 0.15:
        p = back(ap(t, EV['d21'] - 0.15, 0.4))
        etiqueta(c, 780, 700, 'menos de $21', 46, BLANCO, ROJO, 0.1, p)
    if t >= EV['pct2'] - 0.12:
        p = back(ap(t, EV['pct2'] - 0.12, 0.45)); sh = 6 * math.sin(t * 40) * (1 - cl((t - EV['pct2']) / 0.5))
        with pushed(c, 540, 1420, p, 1, -0.06):
            c.save(); font(c, 230, True, True); c.move_to(540 - tw(c, '-100%') / 2 + 8 + sh, 1500 + 10); c.text_path('-100%'); c.set_source_rgba(0, 0, 0, 0.5); c.fill(); c.restore()
            font(c, 230, True, True); x0 = 540 - tw(c, '-100%') / 2 + sh
            c.move_to(x0, 1500); c.text_path('-100%'); c.set_source_rgb(*ROJO); c.fill_preserve(); c.set_source_rgb(*BLANCO); c.set_line_width(10); c.stroke()
            c.move_to(x0, 1500); c.text_path('-100%'); c.set_source_rgb(*ROJO); c.fill()
    if t >= EV['todo2'] - 0.1:
        for k in range(7):
            p = back(ap(t, EV['todo2'] - 0.1 + k * 0.1, 0.3))
            x = 90 + k * 150; y = 1700 + (k % 2) * 110
            if p > 0: etiqueta(c, x, y, '-100%', 30, ROJO, BLANCO, -0.2 + (k % 3) * 0.15, p)

def e3(c, t, lt):
    banda(c, t)
    x = lerp(380, 480, inout(lt / durs[3]))
    carrito(c, x + 300, 1760, 560, 10, tags=lt + 0.6, t=t)
    muneco(c, x, 1800, 1000, C_CLIENTE, mirar=1, bL=0.15, bR=1.25)
    p = ap(t, EV['piensas3'] - 0.1, 0.35)
    def dib(c, x0, y0):
        if t < EV['igual3']:
            for k in range(3): circ(c, x0 - 50 + k * 50, y0, 13, GRIS2)
        elif t < EV['conviene3'] - 0.1:
            producto(c, x0 - 60, y0 + 40, 1, 1.0); text(c, '= aquí', x0 + 40, y0 + 18, 44, NEGRO, 1, True, 'c', black=True)
        else:
            check(c, x0 - 150, y0, 40); text(c, '¡Me conviene!', x0 + 40, y0 + 16, 50, NEGRO, 1, True, 'c', black=True)
    globo_pensar(c, 560, 640, 520, 200, p, dib)

def e4(c, t, lt):
    # puerta de salida con luz
    c.rectangle(200, 560, 680, 760); fill(c, (0.25, 0.25, 0.28))
    g = cairo.LinearGradient(0, 600, 0, 1320); g.add_color_stop_rgb(0, 0.95, 0.97, 1); g.add_color_stop_rgb(1, 0.8, 0.85, 0.9)
    c.rectangle(230, 600, 620, 720); c.set_source(g); c.fill()
    c.rectangle(536, 600, 8, 720); fill(c, (0.5, 0.5, 0.55))
    rrect(c, 440, 500, 200, 60, 8); fill(c, ROJO); text(c, 'SALIDA', 540, 543, 34, BLANCO, 1, True, 'c', black=True)
    banda(c, t)
    base = 1700
    for k, (x, col, piel) in enumerate(((220, AMIGOS[0], PIELES[1]), (850, AMIGOS[1], PIELES[2]), (980, AMIGOS[2], PIELES[3]))):
        tk = EV['otros4'] - 0.3 + k * 0.2
        if t < tk: continue
        p = ease(ap(t, tk, 0.5)); xx = x + (1 - p) * (300 if x > 540 else -300)
        def mano(c, m, k=k):
            if t >= EV['clientes4'] - 0.2 + k * 0.12:
                q = back(ap(t, EV['clientes4'] - 0.2 + k * 0.12, 0.35)); x_, y_ = m[1 if x > 540 else -1]
                tarjeta(c, x_, y_ - 40, 130, 0.2, q)
        muneco(c, xx, base - (k == 2) * 40, 720 if k != 2 else 640, col, piel, PELO_N if k == 1 else PELO, bL=0.4 if x < 540 else 0.2, bR=0.4 if x > 540 else 0.2, mano_obj=mano, mirar=1 if x < 540 else -1, pelo_largo=(k == 0))
        if t >= EV['desc4'] - 0.15 + k * 0.1:
            q = back(ap(t, EV['desc4'] - 0.15 + k * 0.1, 0.3)); etiqueta(c, xx, base - 820, '-100%', 28, ROJO, BLANCO, -0.1, q)
    br = 0.35 if t < EV['tu4'] else lerp(0.35, 2.4, ease(ap(t, EV['tu4'], 0.4)))
    muneco(c, 540, 1800, 860, C_CLIENTE, bL=br, bR=br, brillo=ease(ap(t, EV['tu4'], 0.5)), mirar=0)
    if t >= EV['pct4'] - 0.2:
        for k in range(3):
            src = ((220, 1250), (850, 1250), (960, 1300))[k]
            for j in range(3):
                q = ((t - EV['pct4'] + 0.2) * 0.9 + j / 3 + k * 0.11) % 1
                if t < EV['pct4'] - 0.2 + j * 0.25: continue
                x = lerp(src[0], 540, q); y = lerp(src[1], 1050, q) - math.sin(q * math.pi) * 200
                moneda(c, x, y, 26, 1 - q * 0.3, '%')
    if t >= EV['compren4'] - 0.2:
        p = back(ap(t, EV['compren4'] - 0.2, 0.35))
        with pushed(c, 540, 780, p):
            rrect(c, 380, 720, 320, 110, 55); fill(c, OSC); rrect(c, 380, 720, 320, 110, 55); c.set_source_rgb(*ORO); c.set_line_width(4); c.stroke()
            moneda(c, 440, 775, 36, 1, '%'); text(c, '+ %', 590, 798, 62, ORO, 1, True, 'c', black=True)

def e5(c, t, lt):
    # sofá
    rrect(c, 70, 1000, 940, 380, 50); fill(c, (0.35, 0.36, 0.4))
    rrect(c, 40, 1150, 120, 300, 40); fill(c, (0.3, 0.31, 0.35)); rrect(c, 920, 1150, 120, 300, 40); fill(c, (0.3, 0.31, 0.35))
    def phone(c, m):
        x, y = m[1]
        with pushed(c, x, y, 1, 1, 0.25):
            rrect(c, x - 70, y - 220, 140, 250, 22); fill(c, (0.05, 0.05, 0.06))
            rrect(c, x - 60, y - 208, 120, 226, 16); fill(c, ROJO if t < EV['esto5'] - 0.1 else OSC)
            if t < EV['esto5'] - 0.1:
                circ(c, x, y - 110, 32, BLANCO); c.move_to(x - 10, y - 128); c.line_to(x + 18, y - 110); c.line_to(x - 10, y - 92); c.close_path(); fill(c, ROJO)
                text(c, 'SERIES', x, y - 40, 22, BLANCO, 1, True, 'c', black=True)
            else:
                tarjeta(c, x, y - 100, 104, 0, back(ap(t, EV['esto5'] - 0.1, 0.35)))
    muneco(c, 760, 1560, 840, AMIGOS[1], PIELES[2], PELO_N, bL=0.2, bR=0.15, mirar=-1)
    muneco(c, 360, 1560, 860, C_CLIENTE, bL=0.1, bR=1.0, mirar=1, mano_obj=phone)
    rrect(c, 70, 1300, 940, 160, 40); fill(c, (0.4, 0.41, 0.46))
    # mesa y café
    c.rectangle(330, 1560, 420, 36); fill(c, (0.35, 0.18, 0.1)); c.rectangle(360, 1596, 20, 120); fill(c, (0.3, 0.15, 0.08)); c.rectangle(700, 1596, 20, 120); fill(c, (0.3, 0.15, 0.08))
    rrect(c, 490, 1480, 100, 80, 14); fill(c, BLANCO); c.arc(600, 1515, 22, -math.pi / 2, math.pi / 2); c.set_source_rgb(*BLANCO); c.set_line_width(10); c.stroke()
    for k in range(3):
        c.move_to(515 + k * 25, 1470)
        for j in range(8): c.line_to(515 + k * 25 + 10 * math.sin(t * 4 + j * 0.8 + k), 1470 - j * 18)
        c.set_source_rgba(1, 1, 1, 0.4); c.set_line_width(5); c.stroke()
    if t >= EV['gratis5'] - 0.15:
        p = back(ap(t, EV['gratis5'] - 0.15, 0.35))
        with pushed(c, 560, 800, p, 1, -0.06):
            rrect(c, 430, 730, 260, 140, 22); fill(c, BLANCO); text(c, '$0', 560, 835, 96, VERDE_B, 1, True, 'c', black=True)
    if t >= EV['gusta5'] - 0.2:
        p = ap(t, EV['gusta5'] - 0.2, 1.2)
        for k in range(3):
            q = cl(p * 1.3 - k * 0.15); x = 760 + k * 40 - 30; y = 900 - q * 260
            if 0 < q < 1:
                c.save(); c.translate(x, y); s = 1.4 * (0.6 + 0.4 * back(q * 3))
                c.move_to(0, 18 * s); c.curve_to(-40 * s, -10 * s, -18 * s, -40 * s, 0, -18 * s); c.curve_to(18 * s, -40 * s, 40 * s, -10 * s, 0, 18 * s); c.restore(); fill(c, ROJO, 1 - q)
    if t >= EV['esto5'] - 0.1:
        p = back(ap(t, EV['esto5'] - 0.1, 0.35))
        with pushed(c, 760, 690, p):
            rrect(c, 600, 620, 340, 120, 30); fill(c, BLANCO); c.move_to(700, 735); c.line_to(690, 780); c.line_to(740, 738); fill(c, BLANCO)
            text(c, '¿Y por qué no?', 770, 700, 40, NEGRO, 1, True, 'c', black=True)

def e6(c, t, lt):
    E_, V_, P_ = (230, 1360), (850, 860), (560, 1720)
    edificio(c, E_[0], E_[1], 300, 640, 1, t)
    apag = ease(ap(t, EV['paga6'] - 0.1, 0.4))
    valla(c, V_[0], V_[1], 380, 220, 1 - apag)
    flujo_billetes(c, (E_[0] + 80, E_[1] - 600), (V_[0], V_[1]), t, 1 - apag, -200)
    if t >= EV['paga6'] - 0.1:
        flujo_billetes(c, (E_[0] + 120, E_[1] - 420), (P_[0], P_[1] - 520), t, ease(ap(t, EV['paga6'] - 0.1, 0.6)), -260)
    muneco(c, P_[0], P_[1], 700, C_CLIENTE, bL=lerp(0.2, 2.3, apag), bR=lerp(0.2, 2.3, apag), brillo=apag, mirar=-1 if apag < 0.5 else 0)
    if t >= EV['antes6'] - 0.1:
        p = back(ap(t, EV['antes6'] - 0.1, 0.35))
        with pushed(c, V_[0], V_[1] + 190, p):
            rrect(c, V_[0] - 120, V_[1] + 150, 240, 64, 32); fill(c, OSC2); text(c, 'antes', V_[0], V_[1] + 194, 36, GRIS, 1, True, 'c', black=True)
            c.move_to(V_[0] - 90, V_[1] + 182); c.line_to(V_[0] + 90, V_[1] + 182); c.set_source_rgb(*ROJO); c.set_line_width(6); c.stroke()

RED1 = [(-260, -260), (260, -240), (-290, 220), (280, 250)]
def e7(c, t, lt):
    cx, cy = 540, 1150
    p1 = ap(t, EV['ensenas7'] - 0.25, 0.5); p2 = ap(t, EV['mismo7'] - 0.25, 0.6)
    pts2 = []
    for k, (dx, dy) in enumerate(RED1):
        for j in (-1, 1):
            a = math.atan2(dy, dx) + j * 0.55; pts2.append((k, cx + dx + math.cos(a) * 250, cy + dy + math.sin(a) * 250))
    c.set_line_width(5)
    for k, (dx, dy) in enumerate(RED1):
        q = ease(cl(p1 * 1.6 - k * 0.15))
        if q > 0: c.move_to(cx, cy - 120); c.line_to(lerp(cx, cx + dx, q), lerp(cy - 120, cy + dy - 120, q)); c.set_source_rgba(*ORO, 0.85); c.stroke()
    for n, (k, x, y) in enumerate(pts2):
        q = ease(cl(p2 * 1.5 - n * 0.06))
        if q > 0:
            x0, y0 = cx + RED1[k][0], cy + RED1[k][1] - 120
            c.move_to(x0, y0); c.line_to(lerp(x0, x, q), lerp(y0, y - 90, q)); c.set_source_rgba(*ORO, 0.6); c.set_line_width(4); c.stroke()
    for n, (k, x, y) in enumerate(pts2):
        q = ease(cl(p2 * 1.5 - n * 0.06 - 0.3))
        if q > 0: muneco(c, x, y, 190, AMIGOS[n % 3], PIELES[n % 4], PELO_N if n % 2 else PELO, alpha=q, mirar=0)
    for k, (dx, dy) in enumerate(RED1):
        q = ease(cl(p1 * 1.6 - k * 0.15 - 0.2))
        if q > 0: muneco(c, cx + dx, cy + dy, 260, AMIGOS[k % 3], PIELES[(k + 1) % 4], PELO if k % 2 else PELO_N, alpha=q, bL=0.3, bR=0.3)
    muneco(c, cx, cy, 340, C_CLIENTE, bL=0.6, bR=0.6, brillo=1.0)
    if t >= EV['pct7'] - 0.2:
        for k, (dx, dy) in enumerate(RED1):
            q = ((t - EV['pct7'] + 0.2) * 1.1 + k * 0.25) % 1
            moneda(c, lerp(cx + dx, cx, q), lerp(cy + dy - 120, cy - 150, q), 22, 1, '%')
    if t >= EV['equipo7'] - 0.15:
        p = back(ap(t, EV['equipo7'] - 0.15, 0.4))
        with pushed(c, 540, 1690, p):
            rrect(c, 330, 1630, 420, 110, 55); fill(c, ROJO); text(c, 'TU EQUIPO', 540, 1705, 54, BLANCO, 1, True, 'c', black=True)

def e8(c, t, lt):
    sale = ease(ap(t, EV['ofreciendo8'] - 0.3, 0.5))
    with pushed(c, 540, 1100, lerp(1, 0.55, sale), 1 - sale * 0.85, 0):
        g = cairo.RadialGradient(540, 1100, 20, 540, 1100, 700); g.add_color_stop_rgba(0, 0.6, 0.1, 0.1, 0.5); g.add_color_stop_rgba(1, 0.6, 0.1, 0.1, 0)
        c.set_source(g); c.arc(540, 1100, 700, 0, 2 * math.pi); c.fill()
        puerta(c, 540, 1500, 380, 640, 'SOLO REGISTROS', OSC2, (0.45, 0.45, 0.5))
        for k in range(4): moneda(c, 380 + k * 110, 740 + 15 * math.sin(t * 3 + k), 26, 0.9)
        muneco(c, 540, 1560, 420, AMIGOS[1], PIELES[2], PELO_N, cara=0, mirar=0)
        gran_x(c, 540, 1150, 330, ap(t, EV['registrar8'] - 0.15, 0.3))
    ITEMS = [('fisico8', 'Producto físico', 'caja'), ('virtual8', 'Producto virtual', 'cel'), ('servicio8', 'Servicio', 'serv')]
    for k, (e, txt, ic) in enumerate(ITEMS):
        if t < EV[e] - 0.2: continue
        p = back(ap(t, EV[e] - 0.2, 0.4)); y = 820 + k * 330
        with pushed(c, 540, y + 120, p, cl(p * 2)):
            rrect(c, 140, y, 800, 240, 36); fill(c, (0.13, 0.13, 0.15)); rrect(c, 140, y, 800, 240, 36); c.set_source_rgb(*ROJO); c.set_line_width(4); c.stroke()
            ix, iy = 280, y + 120
            if ic == 'caja':
                c.move_to(ix - 70, iy - 30); c.line_to(ix, iy - 65); c.line_to(ix + 70, iy - 30); c.line_to(ix, iy + 5); c.close_path(); fill(c, (0.85, 0.65, 0.4))
                c.move_to(ix - 70, iy - 30); c.line_to(ix, iy + 5); c.line_to(ix, iy + 80); c.line_to(ix - 70, iy + 45); c.close_path(); fill(c, (0.7, 0.5, 0.3))
                c.move_to(ix + 70, iy - 30); c.line_to(ix, iy + 5); c.line_to(ix, iy + 80); c.line_to(ix + 70, iy + 45); c.close_path(); fill(c, (0.6, 0.42, 0.25))
            elif ic == 'cel':
                rrect(c, ix - 50, iy - 85, 100, 170, 16); fill(c, (0.05, 0.05, 0.06)); rrect(c, ix - 42, iy - 75, 84, 150, 10); fill(c, ROJO)
                ic_video(c, ix, iy)
            else:
                circ(c, ix, iy - 40, 34, PIEL); c.arc(ix, iy + 70, 70, math.pi, 2 * math.pi); fill(c, GRIS2); check(c, ix + 55, iy + 30, 28)
            text(c, txt, 400, y + 140, 58, BLANCO, 1, True, black=True)

def e9(c, t, lt):
    puerta(c, 540, 1180, 360, 560, 'DINERO FÁCIL', (0.85, 0.7, 0.2), OSC)
    p = ap(t, EV['facil9'] - 0.2, 0.3)
    for k, (y, ang) in enumerate(((880, 0.35), (980, -0.3))):
        q = ease(cl(p * 2 - k * 0.5))
        if q <= 0: continue
        c.save(); c.translate(540, y); c.rotate(ang); w = 560 * q
        c.rectangle(-w / 2, -30, w, 60); fill(c, AMAR)
        c.save(); c.rectangle(-w / 2, -30, w, 60); c.clip()
        for j in range(-12, 12): c.move_to(j * 50, -30); c.line_to(j * 50 + 30, -30); c.line_to(j * 50 + 0, 30); c.line_to(j * 50 - 30, 30); c.close_path(); fill(c, NEGRO)
        c.restore(); c.restore()
    q = ap(t, EV['mayoria9'] - 0.3, 0.6)
    rnd = np.random.default_rng(4)
    n = 0
    for fila in range(3):
        for k in range(7):
            x = 110 + k * 145 + (fila % 2) * 50; base = 1560 + fila * 120
            d = cl(q * 2.2 - n * 0.05); n += 1
            if d <= 0: continue
            muneco(c, x, base + (1 - ease(d)) * 60, 300, AMIGOS[n % 3], PIELES[n % 4], PELO_N if n % 2 else PELO, alpha=ease(d), cara=0)
            if t >= EV['poco9'] - 0.15 and n % 3 == 0:
                moneda(c, x + 40, base - 290, 12 * back(ap(t, EV['poco9'] - 0.15 + (n % 5) * 0.03, 0.3)) + 0.01)

def e10(c, t, lt):
    # escalera hacia la puerta "TU NEGOCIO"
    for k in range(6):
        c.rectangle(80 + k * 140, 1720 - k * 110, 1000, 110 * (k + 1)); fill(c, (0.75 - k * 0.04, 0.72 - k * 0.04, 0.8 - k * 0.03))
    puerta(c, 860, 1720 - 6 * 110 + 110, 240, 420, 'TU NEGOCIO', (0.45, 0.25, 0.15), ROJO, abierta=ease(ap(t, EV['propio10'], 0.5)), luz=ease(ap(t, EV['propio10'], 0.5)))
    q = inout(ap(t, EV['construyen10'] - 0.4, max(0.5, EV['propio10'] - EV['construyen10'] + 0.4)))
    paso = q * 4.4; kk = int(paso); fr = paso - kk
    x = 170 + paso * 140; base = 1720 - kk * 110 - (math.sin(fr * math.pi) * 40 if q < 1 else 0)
    def libro(c, m):
        x_, y_ = m[1]; rrect(c, x_ - 30, y_ - 40, 60, 80, 6); fill(c, ROJO); c.rectangle(x_ - 22, y_ - 30, 6, 60); fill(c, BLANCO)
    muneco(c, x, base, 330, C_CLIENTE, bL=0.4, bR=0.3, mano_obj=libro, mirar=1)
    gp = ap(t, EV['crecer10'] - 0.2, 0.45)
    globo_tierra(c, 330, 800, 220, t, gp)
    for k, (dx, dy) in enumerate(((-90, -60), (60, -120), (120, 40), (-40, 90), (-150, 30))):
        pin(c, 330 + dx, 800 + dy, 32, back(ap(t, EV['pais10'] - 0.25 + k * 0.08, 0.3)))

def e11(c, t, lt):
    ang = t * 1.6
    pa = back(ap(lt, 0, 0.45))
    with pushed(c, 540, 1000, pa):
        engrane(c, 400, 900, 190, ang, GRIS2, 12)
        engrane(c, 690, 1150, 140, -ang * 1.35 + 0.2, ROJO, 9)
        engrane(c, 430, 1290, 100, ang * 1.9, BLANCO, 7)
    for k, (e, txt) in enumerate((('semi11', 'SEMIAUTOMÁTICO'), ('auto11', 'AUTOMÁTICO'))):
        if t < EV[e] - 0.2: continue
        p = back(ap(t, EV[e] - 0.2, 0.35)); y = 1480 + k * 150
        with pushed(c, 540, y, p):
            font(c, 62, True, True); w = tw(c, txt) + 80
            rrect(c, 540 - w / 2, y - 60, w, 110, 55); fill(c, ROJO if k else OSC2); rrect(c, 540 - w / 2, y - 60, w, 110, 55); c.set_source_rgb(*BLANCO); c.set_line_width(3); c.stroke()
            text(c, txt, 540, y + 18, 62, BLANCO, 1, True, 'c', black=True)
    # gráfica que crece
    if t >= EV['crecen11'] - 0.2:
        q = ease(ap(t, EV['crecen11'] - 0.2, 1.2))
        for k, hh in enumerate((80, 130, 190, 270)):
            h = hh * cl(q * 1.6 - k * 0.2)
            rrect(c, 760 + k * 60, 760 - h, 44, h, 6); fill(c, ROJO if k == 3 else BLANCO)

HERR = [('semi12', 'Sistema automático', ic_auto), ('market12', 'Marketplace', ic_tienda), ('anuncios12', 'Anuncios clasificados', ic_anuncio),
        ('landing12', 'Landing page', ic_pagina), ('crm12', 'CRM', ic_crm), ('vsl12', 'VSL', ic_video), ('cursos12', 'Cursos', ic_curso),
        ('herram12', 'Herramientas', ic_herram)]
def e12(c, t, lt):
    sube = ease(ap(t, EV['enlace12'] - 0.6, 0.5))
    with pushed(c, 540, 600, back(ap(lt, 0, 0.45))):
        rrect(c, 240, 520, 600, 160, 40); fill(c, BLANCO); logo(c, 540, 600, 500)
    for k, (e, txt, ic) in enumerate(HERR):
        tk = EV[e] - 0.2
        if k == 0: tk = min(tk, EV['sumiago12'] + 0.6)
        p = ap(t, tk, 0.35)
        if k in (4, 5): x = 120 if k == 4 else 560; y = 760 + 4 * 118; w = 400
        else:
            row = k if k < 4 else k - 1; x = 120; w = 840; y = 760 + row * 118
        chip(c, x, y - sube * 60, w, txt, ic, p)
    if t >= EV['negocio12'] - 0.2:
        q = ease(ap(t, EV['negocio12'] - 0.2, 0.6))
        c.move_to(160, 1720); c.line_to(400, 1660); c.line_to(560, 1690); c.line_to(lerp(560, 920, q), lerp(1690, 1560, q))
        c.set_source_rgba(*ROJO, 1 - ease(ap(t, EV['enlace12'] - 0.4, 0.3))); c.set_line_width(10); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    if t >= EV['enlace12'] - 0.3:
        p = back(ap(t, EV['enlace12'] - 0.3, 0.4))
        with pushed(c, 540, 1660, p):
            rrect(c, 160, 1600, 760, 120, 60); fill(c, BLANCO)
            circ(c, 230, 1660, 34, ROJO); c.set_source_rgb(*BLANCO); c.set_line_width(6)
            for dx in (-8, 8): rrect(c, 230 + dx - 14, 1660 - 10, 28, 20, 10); c.stroke()
            text(c, 'sumiago.com/tu-enlace', 560, 1675, 44, NEGRO, 1, True, 'c', black=True)

def e13(c, t, lt):
    with pushed(c, 540, 640, back(ap(lt, 0, 0.45))):
        rrect(c, 240, 560, 600, 160, 40); fill(c, BLANCO); logo(c, 540, 640, 500)
    # comentario
    if t >= EV['comenta13'] - 0.15:
        q = ease(ap(t, EV['comenta13'] - 0.15, 0.35)); y = 860
        with pushed(c, 540, y + 52, 1, q):
            rrect(c, 120, y, 840, 104, 52); fill(c, BLANCO); circ(c, 180, y + 52, 26, (0.85, 0.85, 0.88))
            n = int(cl((t - EV['sumi13'] + 0.25) / 0.5) * 7)
            text(c, 'SUMIAGO'[:n] if n else 'Añade un comentario…', 228, y + 66, 44 if n else 32, ROJO if n else GRIS, 1, bool(n), black=bool(n))
            circ(c, 900, y + 52, 32, ROJO); c.move_to(890, y + 36); c.line_to(916, y + 52); c.line_to(890, y + 68); c.close_path(); fill(c, BLANCO)
    # perfil con el enlace
    if t >= EV['perfil13'] - 0.2:
        p = back(ap(t, EV['perfil13'] - 0.2, 0.4)); y = 1080
        with pushed(c, 540, y + 230, p):
            rrect(c, 140, y, 800, 470, 40); fill(c, (0.13, 0.13, 0.15)); rrect(c, 140, y, 800, 470, 40); c.set_source_rgb(*GRIS2); c.set_line_width(3); c.stroke()
            circ(c, 270, y + 120, 74, BLANCO); circ(c, 270, y + 120, 66, ROJO); text(c, 'S', 270, y + 150, 84, BLANCO, 1, True, 'c', black=True)
            text(c, 'Mi perfil', 380, y + 105, 50, BLANCO, 1, True, black=True); text(c, 'Seguidores · Me gusta', 380, y + 150, 28, GRIS, 1, False)
            on = t >= EV['clic13']
            sc = 1 + 0.05 * math.sin(cl((t - EV['clic13']) / 0.3) * math.pi)
            with pushed(c, 540, y + 330, sc):
                rrect(c, 200, y + 270, 680, 120, 60); fill(c, ROJO if on else BLANCO)
                c.set_source_rgb(*(BLANCO if on else ROJO)); c.set_line_width(6)
                for dx in (-8, 8): rrect(c, 290 + dx - 14, y + 330 - 10, 28, 20, 10); c.stroke()
                text(c, 'sumiago.com', 570, y + 348, 50, BLANCO if on else NEGRO, 1, True, 'c', black=True)
        if t >= EV['clic13'] - 0.6:
            q = ease(ap(t, EV['clic13'] - 0.6, 0.5))
            cursor(c, lerp(980, 640, q), lerp(1800, y + 340, q), 1.2, cl((t - EV['clic13']) / 0.4))

ESC = [e0, e1, e2, e3, e4, e5, e6, e7, e8, e9, e10, e11, e12, e13]

if __name__ == '__main__':
    correr(ESC, fondo, subs_ref)
