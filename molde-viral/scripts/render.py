"""Render del video "Molde viral" (Día 80) en 1080x1920 a 30 fps, dibujado con cairo.
Uso (desde la carpeta de trabajo, donde están voice.wav y durs.json):
  python render.py test 2 10 20 ...      -> imágenes test_XX.jpg en esos segundos
  python render.py seg INI FIN salida.mp4  -> cuadros INI..FIN-1 en un mp4 sin sonido
  python render.py total                   -> número total de cuadros
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from motor import *
import motor as M

M.KEY.update({'publicidad', 'molde', 'empujando', 'palabra', 'millón', 'graba', 'gancho', 'estructura', 'comentarios', 'perfil'})
GRIS_O = (0.13, 0.13, 0.15)
PUR = (0.55, 0.3, 0.85); PUR2 = (0.75, 0.45, 0.95); VERDE_R = (0.2, 0.7, 0.35)
_rb = np.random.default_rng(4); BOKEH = [(_rb.uniform(0, W), _rb.uniform(0, H), _rb.uniform(14, 46), _rb.uniform(0, 6.28)) for _ in range(46)]

def fondo_bokeh(c, t):
    c.set_source_rgb(0.03, 0.02, 0.02); c.paint()
    g = cairo.RadialGradient(W / 2, H * 0.45, 50, W / 2, H * 0.45, 900)
    g.add_color_stop_rgba(0, 0.45, 0.02, 0.02, 0.9); g.add_color_stop_rgba(1, 0.05, 0.0, 0.0, 0)
    c.set_source(g); c.paint()
    for x, y, r, f in BOKEH:
        yy = (y - t * 18) % H; a = 0.16 + 0.1 * math.sin(t * 1.3 + f)
        g = cairo.RadialGradient(x, yy, 0, x, yy, r)
        g.add_color_stop_rgba(0, 0.95, 0.15, 0.12, a); g.add_color_stop_rgba(1, 0.95, 0.15, 0.12, 0)
        c.set_source(g); c.arc(x, yy, r, 0, 2 * math.pi); c.fill()
    rrect(c, W / 2 - 130, 40, 260, 54, 27); fill(c, (0, 0, 0), 0.45)
    circ(c, W / 2 - 98, 67, 10, ROJO); text(c, '@sumiagolatam', W / 2 + 14, 78, 26, BLANCO, 0.9, True, 'c')

def lupa(c, x, y, r, col=BLANCO):
    c.new_sub_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*col); c.set_line_width(r * 0.3); c.stroke()
    c.move_to(x + r * 0.7, y + r * 0.7); c.line_to(x + r * 1.5, y + r * 1.5); c.stroke()

def avatar(c, x, y, r, k, a=1.0):
    col = [ROJO, (0.3, 0.5, 0.95), VERDE_R, AMAR, PUR2, (0.95, 0.55, 0.25)][k % 6]
    circ(c, x, y, r, BLANCO, a); circ(c, x, y, r * 0.86, col, a)
    circ(c, x, y - r * 0.2, r * 0.3, PIEL, a)
    c.save(); c.arc(x, y, r * 0.86, 0, 2 * math.pi); c.clip(); circ(c, x, y + r * 0.6, r * 0.5, PIEL, a); c.restore()

def play(c, x, y, s, col=ROJO):
    rrect(c, x - s * 0.7, y - s, s * 1.4, s * 2, s * 0.25); fill(c, col)
    c.move_to(x - s * 0.22, y - s * 0.3); c.line_to(x + s * 0.32, y); c.line_to(x - s * 0.22, y + s * 0.3); c.close_path(); fill(c, BLANCO)

def reel(c, x, y, w, h, col=ROJO, prog=0.0, borde=None, vistas=None):
    rrect(c, x, y, w, h, w * 0.08)
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, *col); g.add_color_stop_rgb(1, *[v * 0.45 for v in col]); c.set_source(g); c.fill()
    for k, ww in enumerate((0.7, 0.45)): rrect(c, x + w * (1 - ww) / 2, y + h * (0.08 + k * 0.07), w * ww, h * 0.04, h * 0.02); fill(c, BLANCO, 0.85 - k * 0.3)
    circ(c, x + w / 2, y + h * 0.48, w * 0.13, PIEL)
    c.save(); rrect(c, x, y, w, h, w * 0.08); c.clip(); circ(c, x + w / 2, y + h * 0.82, w * 0.3, (1, 1, 1), 0.25); c.restore()
    if prog > 0: rrect(c, x + w * 0.08, y + h * 0.92, w * 0.84 * prog, 8, 4); fill(c, BLANCO)
    if vistas: text(c, '▶ ' + vistas, x + w * 0.1, y + h * 0.88, w * 0.11, BLANCO, 1, True, black=True)
    if borde: rrect(c, x - 6, y - 6, w + 12, h + 12, w * 0.09); c.set_source_rgb(*borde); c.set_line_width(8); c.stroke()

def cel(c, cx, cy, w, h, dib, a=1.0, s=1.0):
    with pushed(c, cx, cy, s, a):
        x, y = cx - w / 2, cy - h / 2
        rrect(c, x - 12, y - 12, w + 24, h + 24, 60); fill(c, (0.05, 0.05, 0.06))
        rrect(c, x - 12, y - 12, w + 24, h + 24, 60); c.set_source_rgb(0.3, 0.3, 0.34); c.set_line_width(3); c.stroke()
        c.save(); rrect(c, x, y, w, h, 50); c.clip(); c.rectangle(x, y, w, h); fill(c, (0.07, 0.07, 0.09))
        if dib: dib(c, x, y, w, h)
        c.restore()
        rrect(c, cx - w * 0.15, y + 10, w * 0.3, 26, 13); fill(c, (0, 0, 0))

def paso(c, n, titulo, t, t0):
    p = ease(ap(t, t0, 0.35))
    with pushed(c, W / 2, 270, 1, p):
        font(c, 46, True, True); w = tw(c, titulo) + 110; x = W / 2 - w / 2
        rrect(c, x, 232, 84, 62, 10); fill(c, ROJO); text(c, f'{n:02d}', x + 42, 280, 40, BLANCO, 1, True, 'c', black=True)
        text(c, titulo, x + 104, 280, 46, BLANCO, 1, True, black=True)

def etiqueta(c, txt, x, y, col=ROJO, tcol=BLANCO, size=34, p=1.0, rot=0.0):
    font(c, size, True, True); w = tw(c, txt) + 40
    with pushed(c, x, y, back(p), cl(p * 3), rot):
        rrect(c, x - w / 2, y - size * 0.8, w, size * 1.5, 10); fill(c, col)
        text(c, txt, x, y + size * 0.3, size, tcol, 1, True, 'c', black=True)

def e0(c, t, lt):
    n = int(lerp(854, 48465, ease(ap(t, EV['miles0'], 1.6))))
    etiqueta(c, f'{n:,}'.replace(',', '.') + ' vistas', W / 2, 470, BLANCO, NEGRO, 44, ap(lt, 0, 0.3))
    k = 0
    for i in range(30):
        tk = 0.2 + i * 0.12 if i < 8 else EV['miles0'] + (i - 8) * 0.06
        if t < tk: continue
        a = i * 2.4; r = 230 + (i % 5) * 50
        with pushed(c, W / 2 + math.cos(a) * r, 900 + math.sin(a) * r, back(ap(t, tk, 0.3))):
            avatar(c, W / 2 + math.cos(a) * r, 900 + math.sin(a) * r, 34, i)
    with pushed(c, W / 2, 900, 1 + 0.04 * math.sin(t * 6)): play(c, W / 2, 900, 110)
    if t >= EV['sin0'] - 0.1:
        p = back(ap(t, EV['sin0'] - 0.1, 0.4))
        with pushed(c, W / 2, 1300, p):
            text(c, 'SIN PAGAR', W / 2, 1290, 100, BLANCO, 1, True, 'c', black=True)
            text(c, 'PUBLICIDAD', W / 2, 1390, 100, ROJO, 1, True, 'c', black=True)

def e1(c, t, lt):
    x0 = W / 2 if t < EV['molde1'] else lerp(W / 2, 330, ease(ap(t, EV['molde1'] - 0.2, 0.4)))
    with pushed(c, x0, 900, back(ap(lt, 0, 0.4))):
        rrect(c, x0 - 160, 700, 320, 400, 30); fill(c, GRIS_O)
        text(c, '?', x0, 920, 200, AMAR, 1, True, 'c', black=True); text(c, 'ADIVINAR', x0, 1050, 44, GRIS, 1, True, 'c', black=True)
        if t >= EV['adiv1'] + 0.4:
            q = ease(ap(t, EV['adiv1'] + 0.4, 0.3)); c.set_line_width(22); c.set_source_rgb(*ROJO); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(x0 - 110, 760); c.line_to(x0 - 110 + 220 * q, 760 + 260 * q); c.stroke()
            c.move_to(x0 + 110, 760); c.line_to(x0 + 110 - 220 * q, 760 + 260 * q); c.stroke()
    if t >= EV['molde1'] - 0.2:
        with pushed(c, 760, 900, back(ap(t, EV['molde1'] - 0.2, 0.45))):
            rrect(c, 600, 700, 320, 400, 30); fill(c, BLANCO)
            rrect(c, 600, 700, 320, 400, 30); c.set_source_rgb(*ROJO); c.set_line_width(10); c.stroke()
            for k in range(3): rrect(c, 650, 760 + k * 90, 220, 60, 12); fill(c, (0.93, 0.85, 0.85))
            text(c, 'MOLDE ✓', 760, 1060, 50, ROJO, 1, True, 'c', black=True)
        if t >= EV['func1']: etiqueta(c, 'YA FUNCIONÓ', 760, 1220, VERDE_R, BLANCO, 38, ap(t, EV['func1'], 0.35))

def e2(c, t, lt):
    pr = cl(lt / max(0.1, durs[2]))
    cel(c, W / 2, 880, 380, 680, lambda c, x, y, w, h: reel(c, x + 20, y + 60, w - 40, h - 120, ROJO, pr), 1, back(ap(lt, 0, 0.4)))
    if t >= EV['segui2'] - 0.2:
        for k in range(6):
            tk = EV['segui2'] - 0.2 + k * 0.08
            if t >= tk:
                with pushed(c, 345 + k * 78, 1300, back(ap(t, tk, 0.3))): avatar(c, 345 + k * 78, 1300, 32, k)
        text(c, 'TUS SEGUIDORES', W / 2, 1380, 34, GRIS_C, 1, True, 'c', black=True)
    if t >= EV['atrapa2']:
        etiqueta(c, 'TE ATRAPA = MÁS ALCANCE', W / 2, 400, BLANCO, ROJO, 40, ap(t, EV['atrapa2'], 0.35))
    if t >= EV['empu2']:
        for i in range(26):
            tk = EV['empu2'] + i * 0.07
            if t < tk: continue
            a = i * 2.39; r = 330 + (i % 4) * 70 + ease(ap(t, tk, 0.6)) * 30
            avatar(c, W / 2 + math.cos(a) * r, 880 + math.sin(a) * r * 1.2, 28, i, cl((t - tk) / 0.2))

def tarjeta_cuenta(c, x, y, nombre, col, prog, corona=False):
    if corona:
        cx, cy = x + 110, y - 85
        c.move_to(cx - 40, cy + 22); c.line_to(cx - 44, cy - 20); c.line_to(cx - 20, cy); c.line_to(cx, cy - 30); c.line_to(cx + 20, cy)
        c.line_to(cx + 44, cy - 20); c.line_to(cx + 40, cy + 22); c.close_path(); fill(c, AMAR)
    text(c, nombre, x + 110, y - 20, 36, BLANCO, 1, True, 'c', black=True)
    reel(c, x, y, 220, 380, col)
    rrect(c, x, y + 400, 220, 14, 7); fill(c, (0.3, 0.3, 0.33))
    rrect(c, x, y + 400, 220 * prog, 14, 7); fill(c, ROJO if col == ROJO else GRIS)

def e3(c, t, lt):
    pf = lerp(0.05, 0.22, ease(ap(t, EV['famosa3'], 0.8))); pp = lerp(0.05, 1.0, ease(ap(t, EV['peq3'], 2.2)))
    with pushed(c, W / 2, 900, back(ap(lt, 0, 0.4))):
        tarjeta_cuenta(c, 170, 700, 'FAMOSA', (0.4, 0.4, 0.44), pf, True)
        tarjeta_cuenta(c, 690, 700, 'PEQUEÑA', ROJO, pp)
    if t >= EV['mal3']: etiqueta(c, 'MAL VIDEO', 280, 1260, GRIS_O, GRIS, 34, ap(t, EV['mal3'], 0.3))
    if t >= EV['peq3'] + 0.3: etiqueta(c, 'BUEN MOLDE', 800, 1260, ROJO, BLANCO, 34, ap(t, EV['peq3'] + 0.3, 0.3))

def e4(c, t, lt):
    paso(c, 1, 'BUSCA UNA PALABRA', t, L(4))
    q = 'comprar casa'; n = int(cl((t - EV['comprar4'] + 0.1) / 0.6) * len(q)) if t >= EV['casas4'] else 0
    def scr(c, x, y, w, h):
        rrect(c, x + 24, y + 80, w - 48, 70, 35); c.set_source_rgb(*ROJO); c.set_line_width(4); c.stroke()
        lupa(c, x + 62, y + 114, 13); text(c, (q[:n] if n else 'Buscar'), x + 90, y + 126, 30, BLANCO if n else GRIS, 1, True)
        if (t * 2) % 1 < 0.5: c.rectangle(x + 92 + n * 16.5, y + 98, 3, 36); fill(c, BLANCO)
    cel(c, W / 2, 1000, 400, 760, scr, 1, back(ap(lt, 0, 0.4)))
    if t >= EV['casas4'] - 0.2: etiqueta(c, 'Si vendes casas', W / 2, 1490, BLANCO, NEGRO, 36, ap(t, EV['casas4'] - 0.2, 0.3))

def grilla(c, x, y, w, h, sel=None, t=0):
    cols = [ROJO, (0.25, 0.45, 0.9), (0.15, 0.6, 0.7), (0.85, 0.55, 0.15), PUR, (0.85, 0.35, 0.2), (0.2, 0.6, 0.3), (0.65, 0.3, 0.6), (0.9, 0.3, 0.3)]
    rrect(c, x + 20, y + 70, w - 40, 54, 27); c.set_source_rgb(*ROJO); c.set_line_width(3); c.stroke()
    lupa(c, x + 48, y + 96, 10); text(c, 'comprar casa', x + 68, y + 106, 24, BLANCO, 1, True)
    gw = (w - 60) / 3; gh = gw * 1.5
    for k in range(9):
        xx = x + 20 + (k % 3) * (gw + 10); yy = y + 150 + (k // 3) * (gh + 10)
        a = 0.35 if (sel is not None and k != sel) else 1
        with pushed(c, xx + gw / 2, yy + gh / 2, 1, a): reel(c, xx, yy, gw, gh, cols[k], borde=BLANCO if k == sel else None, vistas='+1M' if k == sel else None)

def e5(c, t, lt):
    paso(c, 2, 'UN REEL DE +1 MILLÓN', t, L(5))
    if t < EV['millon5'] + 0.2:
        sel = 4 if t >= EV['elige5'] + 0.3 else None
        cel(c, W / 2, 1000, 400, 760, lambda c, x, y, w, h: grilla(c, x, y, w, h, sel, t), 1, back(ap(lt, 0, 0.4)))
    else:
        p = back(ap(t, EV['millon5'] + 0.2, 0.45))
        with pushed(c, W / 2, 1000, p, 1, -0.04):
            c.save(); rrect(c, W / 2 - 230, 600, 460, 800, 40); fill(c, ROJO, 0.25); c.restore()
            reel(c, W / 2 - 210, 620, 420, 760, PUR, vistas='+1M')
        if t >= EV['numero5']: etiqueta(c, 'PROBADO', 330, 640, BLANCO, VERDE_R, 46, ap(t, EV['numero5'], 0.35), -0.2)
        if t >= EV['gusta5']: etiqueta(c, 'LE GUSTA A LA GENTE', W / 2, 1520, ROJO, BLANCO, 38, ap(t, EV['gusta5'], 0.3))

def e6(c, t, lt):
    paso(c, 3, 'GRABA TU PANTALLA', t, L(6))
    rec = t >= EV['graba6']; s = max(0, t - EV['graba6'])
    def scr(c, x, y, w, h):
        reel(c, x + 20, y + 60, w - 40, h - 120, PUR, cl(s / 4), borde=ROJO if rec else None, vistas='+1M')
        if rec:
            rrect(c, x + w / 2 - 70, y + 76, 140, 44, 22); fill(c, (0, 0, 0), 0.6)
            circ(c, x + w / 2 - 44, y + 98, 9, ROJO, 0.5 + 0.5 * math.sin(t * 8)); text(c, f'0:{int(s):02d}', x + w / 2 + 10, y + 108, 26, BLANCO, 1, True, 'c')
    cel(c, W / 2, 960, 400, 720, scr, 1, back(ap(lt, 0, 0.4)))
    with pushed(c, W / 2, 1420, back(ap(t, EV['graba6'] - 0.2, 0.35))):
        circ(c, W / 2, 1420, 56, BLANCO); circ(c, W / 2, 1420, 46, (0.05, 0.05, 0.06))
        if rec: rrect(c, W / 2 - 22, 1398, 44, 44, 8); fill(c, ROJO)
        else: circ(c, W / 2, 1420, 34, ROJO)
    if t >= EV['celular6']: etiqueta(c, 'TU CELULAR YA LO HACE', W / 2, 1560, BLANCO, NEGRO, 36, ap(t, EV['celular6'], 0.3))

CHIPS = [('GANCHO', ROJO), ('DESARROLLO', (0.3, 0.3, 0.34)), ('DURACIÓN', (0.3, 0.3, 0.34)), ('CIERRE', ROJO)]
def e7(c, t, lt):
    paso(c, 4, 'ANALÍZALO CON TU IA', t, L(7))
    evs = [EV['gancho7'], EV['avanza7'], EV['dura7'], EV['cierra7']]
    def scr(c, x, y, w, h):
        text(c, 'Tu IA', x + w / 2, y + 100, 30, BLANCO, 1, True, 'c')
        if t >= EV['subele7']:
            with pushed(c, x + w - 120, y + 260, back(ap(t, EV['subele7'], 0.35))): reel(c, x + w - 190, y + 150, 150, 230, PUR)
        if t >= EV['desarme7'] - 0.2:
            rrect(c, x + 30, y + 420, w - 60, 56, 16); fill(c, (0.2, 0.2, 0.24)); text(c, 'Desarma su estructura', x + 50, y + 456, 24, BLANCO, 1, True)
        for k, (n, col) in enumerate(CHIPS):
            if t >= evs[k] - 0.1:
                with pushed(c, x + 30, y + 520 + k * 66, 1, ap(t, evs[k] - 0.1, 0.2)):
                    rrect(c, x + 30, y + 500 + k * 66, 240, 52, 10); fill(c, col); text(c, n, x + 48, y + 536 + k * 66, 24, BLANCO, 1, True, black=True)
    cel(c, W / 2, 1000, 400, 800, scr, 1, back(ap(lt, 0, 0.4)))

def columna(c, x, y, titulo, col, chips_on, tachado=0.0, vistas=None):
    text(c, titulo, x + 120, y - 30, 38, BLANCO, 1, True, 'c', black=True)
    reel(c, x, y, 240, 360, col, borde=AMAR, vistas=vistas)
    for k, (n, cc) in enumerate([('GANCHO', ROJO), ('DESARROLLO', (0.3, 0.3, 0.34)), ('CIERRE', (0.4, 0.4, 0.44))]):
        if k < chips_on:
            rrect(c, x, y + 385 + k * 58, 240, 48, 8); fill(c, cc); text(c, n, x + 120, y + 418 + k * 58, 24, BLANCO, 1, True, 'c', black=True)
    if tachado > 0:
        c.set_line_width(22); c.set_source_rgb(*ROJO); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(x + 50, y + 100); c.line_to(x + 50 + 140 * tachado, y + 100 + 160 * tachado); c.stroke()
        c.move_to(x + 190, y + 100); c.line_to(x + 190 - 140 * tachado, y + 100 + 160 * tachado); c.stroke()

def e8(c, t, lt):
    on = 1 + min(2, int(max(0, t - EV['tema8']) / 0.35)) if t >= EV['tema8'] else 1
    with pushed(c, W / 2, 1000, back(ap(lt, 0, 0.4))):
        columna(c, 220, 780, 'VIRAL', PUR, 3, vistas='+1M'); columna(c, 620, 780, 'EL TUYO', VERDE_R, on)
    if t >= EV['estru8'] - 0.2: etiqueta(c, 'LA MISMA ESTRUCTURA', W / 2, 600, AMAR, NEGRO, 40, ap(t, EV['estru8'] - 0.2, 0.35))
    if t >= EV['guion8']: etiqueta(c, 'GUION NUEVO', 740, 1530, BLANCO, NEGRO, 32, ap(t, EV['guion8'], 0.3))

def e9(c, t, lt):
    tach = ease(ap(t, EV['copias9'] + 0.1, 0.3)) if t >= EV['copias9'] else 0
    columna(c, 220, 780, 'VIRAL', PUR, 3, tach, '+1M'); columna(c, 620, 780, 'EL TUYO', VERDE_R, 3)
    if t >= EV['molde9'] - 0.15: etiqueta(c, 'COPIA EL MOLDE ✓', W / 2, 600, AMAR, NEGRO, 42, ap(t, EV['molde9'] - 0.15, 0.35))

def e10(c, t, lt):
    etiqueta(c, '¿QUÉ PALABRA BUSCARÍAS?', W / 2, 480, BLANCO, NEGRO, 40, ap(lt, 0, 0.35))
    with pushed(c, W / 2, 950, 1 + 0.04 * math.sin(t * 6)): play(c, W / 2, 950, 100)
    for k, (w, x, y) in enumerate([('casas', 260, 760), ('zapatos', 820, 900), ('comida', 290, 1140), ('autos', 800, 1180), ('ropa', 540, 1300)]):
        tk = EV['palabra10'] + k * 0.25
        if t >= tk: etiqueta(c, w, x, y + math.sin(t * 2 + k) * 8, BLANCO, NEGRO, 32, ap(t, tk, 0.3))
    if t >= EV['coment10'] - 0.3:
        for i in range(14):
            tk = EV['coment10'] - 0.3 + i * 0.06
            if t >= tk:
                a = i * 2.39; r = 400 + (i % 3) * 40
                avatar(c, W / 2 + math.cos(a) * r, 960 + math.sin(a) * r * 1.1, 26, i, cl((t - tk) / 0.2))

def e11(c, t, lt):
    with pushed(c, W / 2, 700, back(ap(lt, 0, 0.45))):
        rrect(c, W / 2 - 300, 610, 600, 190, 40); fill(c, BLANCO); logo(c, W / 2, 705, 520)
    if t >= EV['minutos11'] - 0.4:
        p = ease(ap(t, EV['minutos11'] - 0.4, 0.35))
        text(c, 'Este video lo hice', W / 2, 960, 56, BLANCO, p, True, 'c', black=True)
        w2 = text(c, 'en minutos', W / 2 - 30, 1030, 56, ROJO, p, True, 'c', black=True)
        bx = W / 2 + w2 / 2 - 10
        c.move_to(bx + 18, 980); c.line_to(bx - 4, 1014); c.line_to(bx + 12, 1014); c.line_to(bx + 2, 1044); c.line_to(bx + 30, 1004)
        c.line_to(bx + 14, 1004); c.close_path(); fill(c, AMAR, p)
    if t >= EV['link11'] - 0.1:
        p = back(ap(t, EV['link11'] - 0.1, 0.4))
        with pushed(c, W / 2, 1250, p):
            rrect(c, W / 2 - 230, 1180, 460, 140, 26); fill(c, BLANCO)
            rrect(c, W / 2 - 230, 1180, 460, 140, 26); c.set_source_rgb(*ROJO); c.set_line_width(8); c.stroke()
            text(c, 'El link está en', W / 2 + 30, 1228, 26, NEGRO, 1, True, 'c')
            text(c, 'MI PERFIL', W / 2 + 30, 1290, 62, ROJO, 1, True, 'c', black=True)
        ya = 170 - 20 * abs(math.sin(t * 5))
        c.move_to(W / 2, ya - 40); c.line_to(W / 2 + 40, ya); c.line_to(W / 2 - 40, ya); c.close_path(); fill(c, ROJO, p)

ESC = [e0, e1, e2, e3, e4, e5, e6, e7, e8, e9, e10, e11]

if __name__ == '__main__':
    correr(ESC, fondo_bokeh, lambda c, t: subs_centro(c, t, y=1700))
