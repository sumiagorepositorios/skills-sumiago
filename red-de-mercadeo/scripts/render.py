"""Render del video "¿Por qué las redes de mercadeo no funcionan?" (Día 87) en 1080x1920 a 30 fps, dibujado con cairo.
Estilo: fondo casi negro con una luz cálida, peones color crema, acentos naranja y subtítulos arriba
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

M.KEY.update({'funcionan', 'entraron', 'fácil', 'solo', 'crece', 'regarla', 'real', 'temprano', 'equipo', 'resultado', 'falló', 'correcto', 'sumiago', 'posicionamiento'})
NAR = (0.98, 0.55, 0.15); NAR2 = (0.85, 0.42, 0.12); AZUL = (0.25, 0.45, 0.95)
CREMA = (0.93, 0.9, 0.84); CREMA2 = (0.62, 0.58, 0.52)

# ---------------- fondo: casi negro con un foco cálido ----------------
FOCO = {0: (540, 900), 1: (540, 900), 2: (540, 1000), 3: (540, 1000), 4: (540, 1050), 5: (540, 1050), 6: (560, 1050), 7: (560, 1050),
        8: (480, 1100), 9: (540, 1150), 10: (540, 1150), 11: (540, 1050), 12: (540, 1100)}
def fondo_calido(c, t, i):
    c.set_source_rgb(0.035, 0.028, 0.024); c.paint()
    x, y = FOCO.get(i, (540, 1000))
    g = cairo.RadialGradient(x, y, 30, x, y, 900)
    g.add_color_stop_rgba(0, 0.42, 0.24, 0.1, 0.75); g.add_color_stop_rgba(0.45, 0.2, 0.11, 0.05, 0.45); g.add_color_stop_rgba(1, 0.02, 0.01, 0.01, 0)
    c.set_source(g); c.paint()

# ---------------- subtítulos estilo referencia ----------------
def subs_ref(c, t, y=330, size=52, ancho=900):
    ch = None
    for k in M.chunks:
        if k[0][0] - 0.05 <= t < k[-1][1] + 0.2: ch = k
    if ch is None or t > T.starts[-1] + durs[-1]: return
    # dos renglones: se reparten las palabras para que ninguno pase del ancho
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
                    c.rectangle(bx, by, bw, bh); fill(c, AZUL, 0.22 * p)
                    c.rectangle(bx, by, bw, bh); c.set_source_rgba(*AZUL, p); c.set_line_width(3); c.stroke()
                    for dx, dy in ((bx, by), (bx + bw, by + bh)):
                        circ(c, dx, dy, 6, BLANCO, p); c.new_sub_path(); c.arc(dx, dy, 6, 0, 2 * math.pi); c.set_source_rgba(*AZUL, p); c.set_line_width(2); c.stroke()
                col = BLANCO if (on or k) else (0.58, 0.56, 0.54)
                text(c, M._disp(w[2]), x, yy, size, col, p, on or k)
            x += ww + sp

# ---------------- piezas ----------------
def peon(c, x, base, s, a=1.0, brillo=0.0):
    """peón color crema con sombra (s = alto aprox. / 2)"""
    with pushed(c, x, base, 1, a):
        c.save(); c.translate(x, base); c.scale(1, 0.28); c.arc(0, 0, s * 0.75, 0, 2 * math.pi); c.restore(); fill(c, (0, 0, 0), 0.45)
        g = cairo.LinearGradient(x - s * 0.6, 0, x + s * 0.6, 0)
        g.add_color_stop_rgb(0, *CREMA2); g.add_color_stop_rgb(0.35, *CREMA); g.add_color_stop_rgb(1, *[v * 0.62 for v in CREMA])
        c.move_to(x - s * 0.62, base - s * 0.05)
        c.curve_to(x - s * 0.6, base - s * 0.55, x - s * 0.28, base - s * 0.75, x - s * 0.18, base - s * 1.0)
        c.line_to(x + s * 0.18, base - s * 1.0)
        c.curve_to(x + s * 0.28, base - s * 0.75, x + s * 0.6, base - s * 0.55, x + s * 0.62, base - s * 0.05)
        c.curve_to(x + s * 0.3, base + s * 0.08, x - s * 0.3, base + s * 0.08, x - s * 0.62, base - s * 0.05); c.close_path()
        c.set_source(g); c.fill()
        c.save(); c.translate(x, base - s * 1.0); c.scale(1, 0.32); c.arc(0, 0, s * 0.3, 0, 2 * math.pi); c.restore(); fill(c, CREMA)
        g = cairo.RadialGradient(x - s * 0.12, base - s * 1.35, s * 0.04, x, base - s * 1.25, s * 0.34)
        g.add_color_stop_rgb(0, 1, 0.98, 0.94); g.add_color_stop_rgb(1, *CREMA2)
        c.arc(x, base - s * 1.27, s * 0.3, 0, 2 * math.pi); c.set_source(g); c.fill()
        if brillo > 0:
            g = cairo.RadialGradient(x, base - s * 0.6, 5, x, base - s * 0.6, s * 1.6); g.add_color_stop_rgba(0, 1, 0.75, 0.35, 0.5 * brillo); g.add_color_stop_rgba(1, 1, 0.75, 0.35, 0)
            c.set_source(g); c.arc(x, base - s * 0.6, s * 1.6, 0, 2 * math.pi); c.fill()

def globo(c, x, y, txt, p=1.0):
    font(c, 26, True); w = tw(c, txt) + 30
    with pushed(c, x, y, back(p), cl(p * 3)):
        rrect(c, x - w / 2, y - 22, w, 44, 14); fill(c, (0.92, 0.91, 0.88))
        c.move_to(x - 8, y + 21); c.line_to(x, y + 34); c.line_to(x + 8, y + 21); fill(c, (0.92, 0.91, 0.88))
        text(c, txt, x, y + 9, 26, NEGRO, 1, True, 'c')

def hoja(c, x, y, w, h, rot=0.0, a=1.0):
    with pushed(c, x + w / 2, y + h / 2, 1, a, rot):
        c.rectangle(x + 8, y + 12, w, h); fill(c, (0, 0, 0), 0.4)
        c.rectangle(x, y, w, h); fill(c, (0.93, 0.91, 0.86))
        for k in range(int(h / 34)): c.rectangle(x + 20, y + 70 + k * 34, w - 40, 1.5); fill(c, (0.6, 0.7, 0.85), 0.4)
        c.rectangle(x + 46, y, 2, h); fill(c, (0.9, 0.5, 0.5), 0.5)

def organigrama(c, cx, cy, s, col=(0.25, 0.25, 0.28)):
    circ(c, cx, cy, s * 0.07, col)
    for k in range(3):
        x = cx + (k - 1) * s * 0.35; c.move_to(cx, cy); c.line_to(x, cy + s * 0.25); c.set_source_rgb(*col); c.set_line_width(3); c.stroke(); circ(c, x, cy + s * 0.25, s * 0.05, col)
        for j in range(2):
            x2 = x + (j - 0.5) * s * 0.16; c.move_to(x, cy + s * 0.25); c.line_to(x2, cy + s * 0.45); c.stroke(); circ(c, x2, cy + s * 0.45, s * 0.035, col)

def sello(c, x, y, txt, p, rot=-0.15):
    if p <= 0: return
    sc = lerp(1.8, 1.0, ease(p)); a = cl(p * 2)
    with pushed(c, x, y, sc, a, rot):
        font(c, 70, True, True); w = tw(c, txt) + 50
        rrect(c, x - w / 2, y - 55, w, 110, 10); c.set_source_rgba(0.85, 0.15, 0.12, 0.9); c.set_line_width(9); c.stroke()
        text(c, txt, x, y + 25, 70, (0.85, 0.15, 0.12), 0.9, True, 'c', black=True)

def cel_ad(c, x, y, s, modo='ad', t=0, rot=-0.25, a=1.0, dia=1):
    with pushed(c, x, y, s, a, rot):
        rrect(c, x - 150, y - 270, 300, 540, 40); fill(c, (0.06, 0.06, 0.07))
        rrect(c, x - 150, y - 270, 300, 540, 40); c.set_source_rgb(0.3, 0.3, 0.33); c.set_line_width(4); c.stroke()
        rrect(c, x - 136, y - 256, 272, 512, 30); fill(c, (0.15, 0.12, 0.1))
        if modo == 'ad':
            text(c, 'Publicidad', x, y - 190, 20, GRIS, 1, False, 'c')
            text(c, 'Gana', x, y - 110, 46, BLANCO, 1, True, 'c', black=True)
            text(c, '$5,000', x, y - 40, 74, NAR, 1, True, 'c', black=True)
            text(c, 'al mes', x, y + 10, 36, BLANCO, 1, True, 'c')
            text(c, '¡Es fácil!', x, y + 90, 48, NAR, 1, True, 'c', black=True)
            rrect(c, x - 95, y + 140, 190, 54, 27); fill(c, NAR); text(c, 'Quiero entrar', x, y + 175, 22, NEGRO, 1, True, 'c')
        else:
            text(c, '21:47', x, y - 120, 76, BLANCO, 0.9, True, 'c')
            text(c, 'Martes', x, y - 70, 22, GRIS, 1, False, 'c')
            rrect(c, x - 110, y - 20, 220, 60, 14); fill(c, (0.25, 0.22, 0.2)); text(c, '0 mensajes', x, y + 18, 24, GRIS_C, 1, True, 'c')
    if modo != 'ad':
        rrect(c, x - 80, y + 300, 160, 80, 14); fill(c, (0.08, 0.07, 0.07), a); rrect(c, x - 80, y + 300, 160, 80, 14); c.set_source_rgba(0.4, 0.36, 0.32, a); c.set_line_width(2); c.stroke()
        text(c, 'esperando', x, y + 328, 18, GRIS, a, False, 'c'); text(c, f'día {dia}', x, y + 364, 34, BLANCO, a, True, 'c', black=True)

def kit(c, x, y, s, a=1.0, rot=0.1):
    with pushed(c, x, y, 1, a, rot):
        c.move_to(x - s, y - s * 0.3); c.line_to(x - s * 0.55, y - s * 0.65); c.line_to(x + s * 1.0, y - s * 0.65); c.line_to(x + s * 0.55, y - s * 0.3); c.close_path(); fill(c, (0.85, 0.2, 0.15))
        c.rectangle(x - s, y - s * 0.3, s * 1.55, s * 0.9); fill(c, (0.7, 0.12, 0.1))
        c.move_to(x + s * 0.55, y - s * 0.3); c.line_to(x + s * 1.0, y - s * 0.65); c.line_to(x + s * 1.0, y + s * 0.25); c.line_to(x + s * 0.55, y + s * 0.6); c.close_path(); fill(c, (0.5, 0.08, 0.06))
        c.rectangle(x - s * 0.3, y - s * 0.3, s * 0.14, s * 0.9); fill(c, BLANCO, 0.9)
        text(c, 'KIT', x - s * 0.22, y + s * 0.25, s * 0.45, BLANCO, 1, True, 'c', black=True)

def contador(c, x, y, etq, val, a=1.0):
    rrect(c, x - 60, y - 40, 120, 86, 14); fill(c, (0.08, 0.07, 0.07), a); rrect(c, x - 60, y - 40, 120, 86, 14); c.set_source_rgba(0.45, 0.4, 0.35, a); c.set_line_width(2); c.stroke()
    text(c, etq, x, y - 12, 18, GRIS, a, False, 'c'); text(c, str(val), x, y + 32, 44, BLANCO, a, True, 'c', black=True)

def etiqueta_razon(c, n, t, t0):
    p = ease(ap(t, t0, 0.3))
    with pushed(c, 120, 560, 1, p):
        rrect(c, 60, 510, 120, 100, 14); fill(c, (0.08, 0.07, 0.07)); rrect(c, 60, 510, 120, 100, 14); c.set_source_rgb(0.45, 0.4, 0.35); c.set_line_width(2); c.stroke()
        text(c, 'razón', 120, 545, 20, GRIS, 1, False, 'c'); text(c, str(n), 120, 592, 46, BLANCO, 1, True, 'c', black=True)

def maceta(c, x, y, s, seca=0.0, brote=0.0, a=1.0):
    with pushed(c, x, y, 1, a):
        c.save(); c.translate(x, y + s * 0.95); c.scale(1, 0.25); c.arc(0, 0, s * 0.8, 0, 2 * math.pi); c.restore(); fill(c, (0, 0, 0), 0.4)
        g = cairo.LinearGradient(x - s, 0, x + s, 0); g.add_color_stop_rgb(0, 0.55, 0.25, 0.12); g.add_color_stop_rgb(0.4, 0.85, 0.45, 0.22); g.add_color_stop_rgb(1, 0.45, 0.2, 0.1)
        c.move_to(x - s, y); c.line_to(x + s, y); c.line_to(x + s * 0.72, y + s * 0.95); c.line_to(x - s * 0.72, y + s * 0.95); c.close_path(); c.set_source(g); c.fill()
        c.save(); c.translate(x, y); c.scale(1, 0.25); c.arc(0, 0, s * 1.04, 0, 2 * math.pi); c.restore(); fill(c, (0.78, 0.4, 0.2))
        c.save(); c.translate(x, y); c.scale(1, 0.22); c.arc(0, 0, s * 0.92, 0, 2 * math.pi); c.restore()
        fill(c, (lerp(0.22, 0.45, seca), lerp(0.14, 0.32, seca), lerp(0.08, 0.2, seca)))
        if seca > 0.3:
            c.set_source_rgba(0.15, 0.1, 0.06, seca); c.set_line_width(3)
            for k in range(5):
                a0 = k * 1.3; c.move_to(x, y); c.line_to(x + math.cos(a0) * s * 0.6, y + math.sin(a0) * s * 0.13); c.stroke()
        if brote > 0:
            h = s * 0.9 * brote; cae = seca * 0.9
            c.move_to(x, y); c.curve_to(x, y - h * 0.5, x + h * 0.4 * cae, y - h * (1 - 0.4 * cae), x + h * 0.6 * cae, y - h * (1 - 0.6 * cae))
            col = (lerp(0.3, 0.55, seca), lerp(0.6, 0.45, seca), lerp(0.25, 0.2, seca)); c.set_source_rgb(*col); c.set_line_width(7); c.stroke()
            tx, ty = x + h * 0.6 * cae, y - h * (1 - 0.6 * cae)
            for sg in (-1, 1):
                c.save(); c.translate(tx, ty); c.rotate(sg * 0.8 + cae * 1.2); c.scale(1, 0.45); c.arc(sg * s * 0.18 * brote, 0, s * 0.18 * brote, 0, 2 * math.pi); c.restore(); fill(c, col)

def torre(c, x, base, w, h, vidrio=0.0, a=1.0, derrumbe=0.0):
    if derrumbe > 0:
        rnd = np.random.default_rng(4)
        for k in range(7):
            bx = x + rnd.uniform(-w, w) * derrumbe; by = base - h * (k / 7) * (1 - derrumbe) - 30 * k * (1 - derrumbe)
            with pushed(c, bx, by, 1, a, rnd.uniform(-0.6, 0.6) * derrumbe):
                rrect(c, bx - w / 2, by - h / 7, w, h / 7, 6); fill(c, (0.62, 0.6, 0.57)); rrect(c, bx - w / 2, by - h / 7, w, h / 7, 6); c.set_source_rgb(0.4, 0.38, 0.36); c.set_line_width(2); c.stroke()
        return
    with pushed(c, x, base, 1, a):
        c.save(); c.translate(x, base); c.scale(1, 0.25); c.arc(0, 0, w * 0.75, 0, 2 * math.pi); c.restore(); fill(c, (0, 0, 0), 0.4)
        piedra = (0.62, 0.6, 0.57)
        if vidrio < 1:
            g = cairo.LinearGradient(x - w / 2, 0, x + w / 2, 0); g.add_color_stop_rgb(0, 0.45, 0.43, 0.41); g.add_color_stop_rgb(0.4, *piedra); g.add_color_stop_rgb(1, 0.4, 0.38, 0.36)
            c.rectangle(x - w / 2, base - h, w, h); c.set_source(g); c.paint_with_alpha(0) if False else None
            c.rectangle(x - w / 2, base - h, w, h); c.save(); c.clip(); c.set_source(g); c.paint_with_alpha(1 - vidrio); c.restore()
        c.rectangle(x - w / 2, base - h, w, h); c.set_source_rgba(1, 0.7, 0.4, 0.15 + 0.3 * vidrio); c.set_line_width(3); c.stroke()
        if vidrio > 0:
            for k in range(1, 4): c.rectangle(x - w / 2, base - h * k / 4, w, 2); fill(c, (1, 0.7, 0.4), 0.3 * vidrio)
        text(c, '$$$', x, base - h + 80, w * 0.32, NAR, 0.9 - 0.55 * vidrio, True, 'c', black=True)
        if vidrio > 0.5:
            c.new_sub_path(); c.arc(x, base - h * 0.45, w * 0.28, 0, 2 * math.pi); c.set_source_rgba(*NAR, vidrio); c.set_line_width(4); c.stroke()
            text(c, '?', x, base - h * 0.45 + w * 0.12, w * 0.34, BLANCO, vidrio, True, 'c', black=True)

def bandera(c, x, base, s, brillo=0.0):
    c.move_to(x, base); c.line_to(x + s * 0.12, base - s * 1.4); c.set_source_rgb(0.65, 0.6, 0.55); c.set_line_width(6); c.stroke()
    c.move_to(x + s * 0.12, base - s * 1.4); c.line_to(x - s * 0.9, base - s * 1.2); c.line_to(x + s * 0.08, base - s * 0.95); c.close_path(); fill(c, (0.6, 0.38, 0.25))
    if brillo > 0:
        g = cairo.RadialGradient(x, base - s, 5, x, base - s, s * 1.8); g.add_color_stop_rgba(0, 1, 0.8, 0.4, 0.5 * brillo); g.add_color_stop_rgba(1, 1, 0.8, 0.4, 0)
        c.set_source(g); c.arc(x, base - s, s * 1.8, 0, 2 * math.pi); c.fill()

def linea_luz(c, a, b, p, w=5):
    if p <= 0: return
    x = lerp(a[0], b[0], p); y = lerp(a[1], b[1], p)
    c.move_to(*a); c.line_to(x, y); c.set_source_rgba(1, 0.7, 0.3, 0.35); c.set_line_width(w * 4); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.move_to(*a); c.line_to(x, y); c.set_source_rgb(1, 0.8, 0.45); c.set_line_width(w); c.stroke()

# ---------------- escenas ----------------
FRASES = ['No funciona', 'Yo lo intenté', 'Pura pérdida', 'Es mentira', 'No sirve', 'Es mentira', 'No funciona', 'No sirve']
def e0(c, t, lt):
    hoja(c, 340, 760, 400, 460, 0, ease(ap(lt, 0, 0.4)))
    text(c, 'MI RED DE MERCADEO', 540, 830, 30, (0.25, 0.25, 0.28), 1, True, 'c', black=True)
    organigrama(c, 540, 900, 340)
    for k in range(8):
        a = -math.pi / 2 + k * 2 * math.pi / 8; x = 540 + math.cos(a) * 380; y = 1000 + math.sin(a) * 420
        tk = EV['gente0'] - 0.3 + k * 0.08
        if t >= tk: peon(c, x, y + 60, 70, ease(ap(t, tk, 0.3)))
        tg = EV['dice0'] + k * 0.18
        if t >= tg: globo(c, x, y - 140, FRASES[k], ap(t, tg, 0.3))
    sello(c, 540, 1080, 'NO FUNCIONA', ap(t, EV['funcionan0'], 0.25))

def e1(c, t, lt):
    k = ease(ap(t, EV['entraron1'] - 0.4, 0.6))
    with pushed(c, 540, 1000, lerp(1.0, 0.6, k), 1 - k):
        hoja(c, 340, 760, 400, 460)
        text(c, 'MI RED DE MERCADEO', 540, 830, 30, (0.25, 0.25, 0.28), 1, True, 'c', black=True)
        organigrama(c, 540, 900, 340, NAR2 if t >= EV['modelo1'] else (0.25, 0.25, 0.28))
        sello(c, 540, 1080, 'NO FUNCIONA', 1 - ease(ap(t, EV['modelo1'], 0.5)))
        if t >= EV['modelo1']:
            g = cairo.RadialGradient(540, 1000, 10, 540, 1000, 300); g.add_color_stop_rgba(0, 1, 0.8, 0.4, 0.35); g.add_color_stop_rgba(1, 1, 0.8, 0.4, 0)
            c.set_source(g); c.arc(540, 1000, 300, 0, 2 * math.pi); c.fill()
    if t >= EV['entraron1'] - 0.2:
        for n, (x, y) in enumerate(((300, 900), (700, 1100), (420, 1400))):
            tk = EV['entraron1'] - 0.2 + n * 0.25
            if t >= tk:
                peon(c, x, y, 55, ease(ap(t, tk, 0.3)))
                contador(c, x + 120, y - 90, 'razón', n + 1, ease(ap(t, tk, 0.3)))

def e2(c, t, lt):
    etiqueta_razon(c, 1, t, L(2))
    peon(c, 360, 1100, 120)
    if t >= EV['pensaron2'] - 0.2:
        cel_ad(c, 690, 1150, back(ap(t, EV['pensaron2'] - 0.2, 0.45)), 'ad', t)
        if t >= EV['facil2']:
            g = cairo.RadialGradient(690, 1240, 10, 690, 1240, 220); g.add_color_stop_rgba(0, 1, 0.6, 0.2, 0.4 * ap(t, EV['facil2'], 0.3)); g.add_color_stop_rgba(1, 1, 0.6, 0.2, 0)
            c.set_source(g); c.arc(690, 1240, 220, 0, 2 * math.pi); c.fill()

def e3(c, t, lt):
    etiqueta_razon(c, 1, t, L(3) - 1)
    peon(c, 330, 1100, 120)
    if t >= EV['kit3'] - 0.3:
        q = ease(ap(t, EV['kit3'] - 0.3, 0.45)); kit(c, 700, lerp(400, 800, q), 120, 1, lerp(-0.5, 0.15, q))
    modo = 'ad' if t < EV['esperaron3'] else 'espera'
    dia = 1 + int(29 * ease(ap(t, EV['esperaron3'], max(0.5, EV['solo3'] - EV['esperaron3']))))
    cel_ad(c, 700, 1250, 0.85, modo, t, -0.2, 1, dia)

def check(c, x, y, txt, val, p):
    with pushed(c, x, y, 1, p):
        c.rectangle(x, y - 26, 30, 30); c.set_source_rgb(0.2, 0.2, 0.22); c.set_line_width(3); c.stroke()
        text(c, txt, x + 50, y, 36, (0.15, 0.15, 0.18), 1, True)
        text(c, str(val), x + 420, y, 36, NAR, 1, True, black=True)

def e4(c, t, lt):
    hoja(c, 260, 640, 560, 720, -0.04, ease(ap(lt, 0, 0.4)))
    with pushed(c, 540, 1000, 1, 1, -0.04):
        text(c, 'Mi negocio', 330, 750, 52, (0.12, 0.12, 0.15), 1, True, black=True)
        c.rectangle(330, 768, 260, 6); fill(c, NAR)
        for k, (txt, e) in enumerate((('Invitar', 'invitas4'), ('Seguimiento', 'seguim4'), ('Capacitarme', 'capac4'))):
            if t >= EV[e] - 0.2: check(c, 330, 860 + k * 80, txt, 0, ease(ap(t, EV[e] - 0.2, 0.3)))
        if t >= EV['nada4'] - 0.2:
            p = ease(ap(t, EV['nada4'] - 0.2, 0.3))
            text(c, 'ingresos', 330, 1140, 24, GRIS, p, False)
            c.move_to(330, 1150); c.line_to(330, 1300); c.line_to(750, 1300); c.set_source_rgba(0.2, 0.2, 0.22, p); c.set_line_width(3); c.stroke()
            q = ap(t, EV['crece4'] - 0.3, 0.8); c.move_to(335, 1290); c.line_to(335 + 410 * q, 1290 - 6 * math.sin(q * 6)); c.set_source_rgba(*NAR, p); c.set_line_width(6); c.stroke()

def e5(c, t, lt):
    seca = ease(ap(t, EV['nunca5'], 1.2)) if t >= EV['nunca5'] else 0
    brote = ease(ap(t, EV['semilla5'], 0.8)) if t >= EV['semilla5'] else 0
    maceta(c, 540, 980, 260, seca, brote * (1 - 0.2 * seca))
    if t < EV['semilla5'] + 0.2 and t >= EV['sembrar5']:
        y = lerp(600, 960, ease(ap(t, EV['sembrar5'], 0.5))); c.save(); c.translate(540, y); c.scale(0.7, 1); c.arc(0, 0, 18, 0, 2 * math.pi); c.restore(); fill(c, (0.6, 0.42, 0.22))
    if t >= EV['nunca5'] - 0.2: contador(c, 540, 1380, 'riegos', 0, ease(ap(t, EV['nunca5'] - 0.2, 0.3)))

def e6(c, t, lt):
    etiqueta_razon(c, 2, t, L(6))
    kit(c, 200, 1000, 70, 0.7); cel_ad(c, 230, 1150, 0.35, 'espera', t, -0.3, 0.7, 30)
    if t >= EV['unieron6'] - 0.2:
        torre(c, 560, 1350, 230, lerp(0, 620, ease(ap(t, EV['unieron6'] - 0.2, 0.6))))
    peon(c, 820, 1400, 110)
    if t >= EV['real6']:
        etq = 'oportunidad'; p = ease(ap(t, EV['real6'], 0.3))
        rrect(c, 420, 1440, 280, 60, 30); fill(c, (0.08, 0.07, 0.07), p); text(c, '¿' + etq + ' real?', 560, 1481, 30, NAR, p, True, 'c', black=True)

def e7(c, t, lt):
    kit(c, 200, 1000, 70, 0.7); cel_ad(c, 230, 1150, 0.35, 'espera', t, -0.3, 0.7, 30)
    vid = ease(ap(t, EV['productos7'] - 0.2, 0.6)); der = ease(ap(t, EV['cae7'], 0.7)) if t >= EV['cae7'] else 0
    torre(c, 560, 1350, 230, 620, vid, 1, der)
    for k, (txt, e) in enumerate((('producto físico', 'fisicos7'), ('producto digital', 'digitales7'))):
        if t >= EV[e] - 0.15 and der == 0:
            p = ease(ap(t, EV[e] - 0.15, 0.3)); x = 560; y = 900 + k * 90
            font(c, 28, True); w = tw(c, txt) + 40
            rrect(c, x - w / 2 - 230, y - 30, w, 50, 25); c.set_source_rgba(*NAR, p); c.set_line_width(3); c.set_dash([8, 6]); c.stroke(); c.set_dash([])
            text(c, txt, x - 230, y + 4, 28, NAR, p, True, 'c')
    peon(c, 820, 1400, 110)
    if t >= EV['comprar7'] - 0.3: contador(c, 860, 1560, 'recompra', 0, ease(ap(t, EV['comprar7'] - 0.3, 0.3)))

def e8(c, t, lt):
    etiqueta_razon(c, 3, t, L(8))
    peon(c, 300, 1150, 120)
    bandera(c, 820, 1500, 140)
    if t >= EV['equipo8'] - 0.2:
        p = ease(ap(t, EV['equipo8'] - 0.2, 0.4))
        for k, (dx, dy) in enumerate(((-150, 60), (150, 60), (0, 140))):
            c.save(); c.translate(300 + dx, 1150 + dy); c.scale(1, 0.3); c.arc(0, 0, 70, 0, 2 * math.pi); c.restore()
            c.set_source_rgba(0.7, 0.62, 0.55, 0.7 * p); c.set_line_width(3); c.set_dash([10, 8]); c.stroke(); c.set_dash([])

def e9(c, t, lt):
    bandera(c, 820, 1500, 140, ease(ap(t, EV['resultado9'], 0.5)) if t >= EV['resultado9'] else 0)
    n = 14; avance = ease(ap(t, EV['camino9'] - 0.3, max(0.5, EV['dejan9'] - EV['camino9'])))
    for k in range(n):
        f = k / n
        if f > avance * 0.55: break
        x = lerp(320, 800, f); y = lerp(1180, 1480, f) + 30 * math.sin(f * 6)
        c.save(); c.translate(x, y); c.scale(1, 0.4); c.arc(0, 0, 18, 0, 2 * math.pi); c.restore(); fill(c, (0.55, 0.48, 0.42), 0.8)
    a = 1 - (ease(ap(t, EV['dejan9'] + 0.2, 0.6)) if t >= EV['dejan9'] else 0) * 0.85
    px = lerp(320, 800, min(avance, 1) * 0.55); py = lerp(1180, 1480, min(avance, 1) * 0.55)
    peon(c, px, py - 30, 110, a)
    if t >= EV['resultado9']:
        p = ease(ap(t, EV['resultado9'], 0.3)); rrect(c, 700, 1540, 260, 56, 28); fill(c, (0.08, 0.07, 0.07), p); text(c, '1er resultado', 830, 1578, 28, NAR, p, True, 'c', black=True)

def e10(c, t, lt):
    A, B, C2 = (330, 1050), (760, 1120), (420, 1560)
    maceta(c, A[0] - 40, A[1] - 40, 60, 0, 1); kit(c, A[0] + 70, A[1] - 60, 45, 1)
    torre(c, B[0], B[1] + 60, 140, 380); text(c, 'PRODUCTOS', B[0], B[1] + 40, 20, BLANCO, 0.8, True, 'c', black=True)
    for k, (dx, dy) in enumerate(((0, 0), (-70, 30), (70, 30), (-35, 70), (35, 70))): peon(c, C2[0] + dx, C2[1] + dy, 40, 1, 0.6 if t >= EV['equipo10'] else 0)
    linea_luz(c, A, B, ease(ap(t, EV['trabajo10'] - 0.2, 0.5)))
    linea_luz(c, B, C2, ease(ap(t, EV['estrat10'] - 0.2, 0.5)))
    linea_luz(c, C2, A, ease(ap(t, EV['equipo10'] - 0.2, 0.5)))
    for k, (txt, e, x, y) in enumerate((('trabajo', 'trabajo10', 330, 880), ('tácticas', 'tacticas10', 760, 640), ('estrategias', 'estrat10', 800, 1360), ('equipo', 'equipo10', 330, 1720))):
        if t >= EV[e] - 0.15:
            p = ease(ap(t, EV[e] - 0.15, 0.3)); font(c, 32, True); w = tw(c, txt) + 40
            rrect(c, x - w / 2, y - 34, w, 54, 27); fill(c, (0.08, 0.07, 0.07), p); rrect(c, x - w / 2, y - 34, w, 54, 27); c.set_source_rgba(*NAR, p); c.set_line_width(3); c.stroke()
            text(c, txt, x, y + 4, 32, BLANCO, p, True, 'c', black=True)
    if t < EV['trabajo10']:
        sello(c, 540, 1300, 'NO FALLÓ', ap(t, EV['fallo10'], 0.25), -0.1)

HERR = ['Portada de negocio', 'Marketplace', 'Clasificados', 'Videos virales', 'Gana con Marketing']
def e11(c, t, lt):
    with pushed(c, 540, 640, back(ap(lt, 0, 0.45))):
        rrect(c, 240, 560, 600, 160, 40); fill(c, BLANCO); logo(c, 540, 640, 500)
    for k, h in enumerate(HERR):
        tk = EV['herram11'] - 0.2 + k * 0.18
        if t < tk: continue
        p = back(ap(t, tk, 0.35)); y = 840 + k * 120
        with pushed(c, 540, y + 40, p):
            rrect(c, 200, y, 680, 90, 45); fill(c, (0.1, 0.08, 0.07)); rrect(c, 200, y, 680, 90, 45); c.set_source_rgb(*NAR); c.set_line_width(3); c.stroke()
            circ(c, 250, y + 45, 18, NAR); text(c, h, 290, y + 56, 36, BLANCO, 1, True, black=True)
    if t >= EV['posic11']:
        p = ease(ap(t, EV['posic11'], 0.5))
        c.move_to(200, 1520); c.line_to(400, 1470); c.line_to(560, 1490); c.line_to(880, 1400)
        c.set_source_rgba(*NAR, p); c.set_line_width(8); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
        c.move_to(880, 1400); c.line_to(850, 1385); c.line_to(870, 1430); c.close_path(); fill(c, NAR, p)

def e12(c, t, lt):
    A, B, C2 = (330, 900), (760, 980), (420, 1380)
    maceta(c, A[0] - 40, A[1] - 40, 60, 0, 1); kit(c, A[0] + 70, A[1] - 60, 45, 1)
    torre(c, B[0], B[1] + 60, 140, 380)
    for k, (dx, dy) in enumerate(((0, 0), (-70, 30), (70, 30), (-35, 70), (35, 70))): peon(c, C2[0] + dx, C2[1] + dy, 40, 1, 0.6)
    for a, b in ((A, B), (B, C2), (C2, A)): linea_luz(c, a, b, 1)
    if t >= EV['comenta12'] - 0.1:
        p = back(ap(t, EV['comenta12'] - 0.1, 0.4))
        with pushed(c, 540, 1560, p):
            rrect(c, 260, 1480, 560, 160, 26); fill(c, (0.08, 0.07, 0.07)); rrect(c, 260, 1480, 560, 160, 26); c.set_source_rgb(*NAR); c.set_line_width(3); c.stroke()
            circ(c, 320, 1540, 28, BLANCO); circ(c, 320, 1532, 10, NEGRO); c.new_sub_path(); c.arc(320, 1556, 14, math.pi, 2 * math.pi); fill(c, NEGRO)
            text(c, 'Tu comentario', 370, 1530, 22, GRIS, 1, False)
            n = int(cl((t - EV['sumi12'] + 0.2) / 0.5) * 7)
            text(c, 'SUMIAGO'[:n], 370, 1605, 62, ROJO, 1, True, black=True)
    if t >= EV['amigo12'] - 0.2:
        q = ease(ap(t, EV['amigo12'] - 0.2, 0.6))
        linea_luz(c, C2, (lerp(C2[0], 860, q), lerp(C2[1], 1300, q)), 1, 4)
        peon(c, 860, 1330, 55, q, q)
    if t >= EV['red12'] + 0.2:
        with pushed(c, 540, 560, back(ap(t, EV['red12'] + 0.2, 0.45))):
            rrect(c, 240, 480, 600, 160, 40); fill(c, BLANCO); logo(c, 540, 560, 500)

ESC = [e0, e1, e2, e3, e4, e5, e6, e7, e8, e9, e10, e11, e12]

if __name__ == '__main__':
    correr(ESC, fondo_calido, subs_ref)
