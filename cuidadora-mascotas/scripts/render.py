"""Render del video "María, la cuidadora de perros" (Día 90 de Tareas Diarias) en 1080x1920 a 30 fps, dibujado con cairo.
Historia: María cuida y pasea perros, se queda sin clientes, ve un video de Sumiago, publica gratis su servicio en el
Marketplace (Servicios > Mascotas) y le empiezan a escribir por WhatsApp clientes de su zona.
Uso (desde la carpeta de trabajo, donde están voice.wav y durs.json):
  python render.py test 2 10 20 ...      -> imágenes test_XX.jpg en esos segundos
  python render.py seg INI FIN salida.mp4  -> cuadros INI..FIN-1 en un mp4 sin sonido
  python render.py total                   -> número total de cuadros
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from piezas import *
import motor as M

M.KEY.update({'maría', 'perros', 'pasear', 'clientes', 'llegar', 'correa', 'silencio', 'sumiago', 'marketplace', 'servicio', 'sumiago.com',
              'gratis', 'mascotas', 'fotos', 'zona', 'whatsapp', 'interesado', 'intermediarios', 'llena', 'perfil'})
C_MARIA = ROJO; PELO_M = (0.25, 0.14, 0.08); VERDE_W = (0.15, 0.68, 0.38)
PERROS = [((0.85, 0.62, 0.35), (0.6, 0.38, 0.18)), ((0.95, 0.95, 0.95), (0.25, 0.25, 0.27)), ((0.2, 0.2, 0.22), (0.1, 0.1, 0.11)),
          ((0.75, 0.75, 0.78), (0.45, 0.45, 0.5)), ((0.9, 0.78, 0.55), (0.7, 0.5, 0.3))]

# ---------------- perro ----------------
def perro(c, x, base, s, k=0, t=0.0, andar=0.0, dir=1, cola=1.0, alpha=1.0, sentado=False, salto=0.0):
    """perro de lado. s = altura aprox. dir 1 mira a la derecha, -1 a la izquierda"""
    col, osc = PERROS[k % len(PERROS)]
    u = s / 10.0
    y = base - salto * u * 3
    with pushed(c, x, base, 1, alpha):
        c.save(); c.translate(x, base + 0.1 * u); c.scale(1, 0.2); c.arc(0, 0, 4 * u, 0, 2 * math.pi); c.restore(); fill(c, (0, 0, 0), 0.25)
        c.save(); c.translate(x, y); c.scale(dir, 1)
        # patas
        for j, px in enumerate((-2.6, -1.6, 1.6, 2.6)):
            ph = math.sin(t * 12 + j * math.pi / 2) * andar
            if sentado and px < 0: continue
            c.save(); c.translate(px * u, -3.2 * u); c.rotate(ph * 0.45)
            rrect(c, -0.42 * u, 0, 0.84 * u, 3.2 * u, 0.4 * u); fill(c, osc if j % 2 else col); c.restore()
        # cola
        wag = math.sin(t * 14) * 0.5 * cola
        c.save(); c.translate(-3.4 * u, -5.4 * u); c.rotate(-0.9 + wag)
        rrect(c, -0.3 * u, -2.6 * u, 0.6 * u, 2.8 * u, 0.3 * u); fill(c, col); c.restore()
        # cuerpo
        if sentado:
            c.save(); c.translate(-0.5 * u, -4.2 * u); c.rotate(-0.5); c.scale(1, 0.75); c.arc(0, 0, 3.4 * u, 0, 2 * math.pi); c.restore(); fill(c, col)
        else:
            rrect(c, -3.8 * u, -6.6 * u, 7.4 * u, 3.8 * u, 1.9 * u); fill(c, col)
            c.save(); c.translate(-0.6 * u, -5.0 * u); c.scale(1, 0.5); c.arc(0, 0, 1.8 * u, 0, 2 * math.pi); c.restore(); fill(c, osc, 0.5)
        # cabeza
        hx, hy = (3.4 * u, -8.2 * u) if not sentado else (1.8 * u, -8.6 * u)
        rrect(c, hx - 1.9 * u, hy - 1.8 * u, 3.6 * u, 3.4 * u, 1.5 * u); fill(c, col)
        rrect(c, hx + 0.6 * u, hy - 0.2 * u, 2.2 * u, 1.7 * u, 0.8 * u); fill(c, (0.95, 0.88, 0.8) if k % 3 != 2 else (0.35, 0.35, 0.38))
        circ(c, hx + 2.7 * u, hy + 0.15 * u, 0.42 * u, (0.08, 0.06, 0.06))
        circ(c, hx + 0.5 * u, hy - 0.7 * u, 0.3 * u, (0.08, 0.06, 0.06))
        c.save(); c.translate(hx - 1.1 * u, hy - 1.4 * u); c.rotate(0.35 + 0.08 * math.sin(t * 6)); rrect(c, -0.7 * u, 0, 1.4 * u, 2.6 * u, 0.7 * u); fill(c, osc); c.restore()
        c.move_to(hx + 1.6 * u, hy + 1.2 * u); c.curve_to(hx + 1.9 * u, hy + 1.7 * u, hx + 2.4 * u, hy + 1.6 * u, hx + 2.6 * u, hy + 1.2 * u); c.set_source_rgb(0.3, 0.1, 0.1); c.set_line_width(0.18 * u); c.stroke()
        # collar
        c.save(); c.translate(hx - 1.0 * u, hy + 1.2 * u); c.rotate(0.3); rrect(c, -0.5 * u, -0.2 * u, 1.6 * u, 0.55 * u, 0.25 * u); fill(c, ROJO); c.restore()
        c.restore()
    cx_ = x + dir * ((hx - 1.0 * u) if not sentado else 0.8 * u)
    return (cx_, y + hy + 1.3 * u)

def correa(c, a, b, flojo=60, col=ROJO, w=5):
    c.move_to(*a); c.curve_to(a[0], a[1] + flojo, b[0], b[1] + flojo, b[0], b[1]); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()

def maria(c, x, base, s, bL=0.2, bR=0.2, cara=1, mirar=0, alpha=1.0, mano_obj=None, brillo=0.0):
    return muneco(c, x, base, s, C_MARIA, PIEL2, PELO_M, bL, bR, cara, None, mirar, alpha, mano_obj, brillo, True)

def corazon(c, x, y, s, col=ROJO, a=1.0):
    c.save(); c.translate(x, y); c.move_to(0, 18 * s); c.curve_to(-40 * s, -10 * s, -18 * s, -40 * s, 0, -18 * s); c.curve_to(18 * s, -40 * s, 40 * s, -10 * s, 0, 18 * s); c.restore(); fill(c, col, a)

def celular(c, cx, cy, w, h, dibuja, s=1.0, rot=0.0, a=1.0, vib=0.0):
    with pushed(c, cx + vib, cy, s, a, rot):
        x, y = cx + vib - w / 2, cy - h / 2
        c.save(); rrect(c, x - 8, y + 16, w + 16, h + 16, w * 0.12); fill(c, (0, 0, 0), 0.35); c.restore()
        rrect(c, x - 12, y - 12, w + 24, h + 24, w * 0.12); fill(c, (0.04, 0.04, 0.05))
        c.save(); rrect(c, x, y, w, h, w * 0.1); c.clip(); dibuja(c, x, y, w, h); c.restore()
        rrect(c, cx + vib - w * 0.14, y + 10, w * 0.28, w * 0.06, w * 0.03); fill(c, (0.04, 0.04, 0.05))

def ic_wa(c, x, y, r, col=BLANCO):
    c.new_sub_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*col); c.set_line_width(r * 0.18); c.stroke()
    c.move_to(x - r * 0.75, y + r * 0.6); c.line_to(x - r * 1.0, y + r * 1.05); c.line_to(x - r * 0.4, y + r * 0.88); c.close_path(); fill(c, col)
    c.save(); c.translate(x, y); c.rotate(0.7); rrect(c, -r * 0.18, -r * 0.48, r * 0.36, r * 0.96, r * 0.15); fill(c, col); c.restore()

def pin(c, x, y, s, col=ROJO, a=1.0):
    with pushed(c, x, y, 1, a):
        c.move_to(x, y); c.curve_to(x - s * 0.9, y - s * 0.9, x - s * 0.7, y - s * 1.9, x, y - s * 1.9)
        c.curve_to(x + s * 0.7, y - s * 1.9, x + s * 0.9, y - s * 0.9, x, y); fill(c, col)
        circ(c, x, y - s * 1.3, s * 0.32, BLANCO)

def casita(c, x, y, s, col=OSC2, techo=ROJO):
    c.rectangle(x - s, y - s * 1.2, 2 * s, 1.2 * s); fill(c, col)
    c.move_to(x - s * 1.25, y - s * 1.15); c.line_to(x, y - s * 2.1); c.line_to(x + s * 1.25, y - s * 1.15); c.close_path(); fill(c, techo)
    c.rectangle(x - s * 0.25, y - s * 0.7, s * 0.5, s * 0.7); fill(c, BLANCO, 0.85)

def foto_perro(c, x, y, w, h, k, t):
    rrect(c, x, y, w, h, 14); fill(c, (0.55, 0.75, 0.55) if k % 2 == 0 else (0.6, 0.72, 0.85))
    c.save(); rrect(c, x, y, w, h, 14); c.clip()
    c.rectangle(x, y + h * 0.7, w, h * 0.3); fill(c, (0.4, 0.6, 0.35))
    perro(c, x + w * 0.45, y + h * 0.92, h * 0.55, k, t, 0, 1, 1)
    c.restore()

# ---------------- fondos ----------------
def _cielo(c, dia=1.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    if dia > 0.5: g.add_color_stop_rgb(0, 0.55, 0.75, 0.95); g.add_color_stop_rgb(1, 0.9, 0.95, 1.0)
    else: g.add_color_stop_rgb(0, 0.05, 0.06, 0.12); g.add_color_stop_rgb(1, 0.12, 0.1, 0.18)
    c.set_source(g); c.paint()

def calle(c, t, vel=0.0):
    _cielo(c, 1)
    circ(c, 880, 560, 90, (1, 0.9, 0.5)); circ(c, 880, 560, 130, (1, 0.9, 0.5), 0.25)
    off = (t * vel) % 360
    for k in range(-1, 5):  # casas al fondo
        x = k * 360 - off
        c.rectangle(x + 20, 900, 300, 420); fill(c, [(0.85, 0.85, 0.88), (0.7, 0.71, 0.75), (0.92, 0.9, 0.88)][k % 3])
        c.move_to(x, 905); c.line_to(x + 170, 760); c.line_to(x + 340, 905); c.close_path(); fill(c, [ROJO, OSC2, (0.55, 0.05, 0.05)][k % 3])
        for j in range(2): c.rectangle(x + 60 + j * 140, 980, 80, 90); fill(c, (0.55, 0.7, 0.85))
        c.rectangle(x + 140, 1180, 70, 140); fill(c, (0.35, 0.22, 0.15))
    off2 = (t * vel * 1.3) % 480
    for k in range(-1, 4):  # árboles
        x = k * 480 - off2 + 100
        c.rectangle(x - 14, 1180, 28, 160); fill(c, (0.4, 0.26, 0.15)); circ(c, x, 1140, 90, (0.25, 0.55, 0.3)); circ(c, x - 50, 1180, 60, (0.3, 0.6, 0.32)); circ(c, x + 55, 1175, 65, (0.22, 0.5, 0.28))
    c.rectangle(0, 1320, W, 120); fill(c, (0.78, 0.78, 0.8))
    for k in range(-1, 12): c.rectangle(k * 110 - (t * vel * 1.6) % 110, 1320, 4, 120); fill(c, (0.6, 0.6, 0.63))
    c.rectangle(0, 1440, W, H - 1440); fill(c, (0.3, 0.6, 0.32))

def casa_int(c, t, luz=1.0):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.93 * luz + 0.05, 0.88 * luz + 0.05, 0.85 * luz + 0.06); g.add_color_stop_rgb(1, 0.85 * luz + 0.05, 0.8 * luz + 0.05, 0.78 * luz + 0.06)
    c.set_source(g); c.paint()
    c.rectangle(0, 1450, W, H - 1450); fill(c, (0.55 * luz + 0.08, 0.38 * luz + 0.06, 0.26 * luz + 0.05))
    for k in range(9): c.rectangle(k * 130, 1450, 3, H - 1450); fill(c, (0, 0, 0), 0.12)
    c.rectangle(0, 1440, W, 16); fill(c, (0.4 * luz + 0.05, 0.28 * luz + 0.04, 0.2 * luz + 0.04))

def noche_int(c, t):
    c.set_source_rgb(0.08, 0.08, 0.12); c.paint()
    rrect(c, 620, 470, 360, 420, 12); fill(c, (0.2, 0.18, 0.25))
    c.rectangle(640, 490, 320, 380); fill(c, (0.05, 0.06, 0.14))
    circ(c, 860, 590, 50, (0.95, 0.93, 0.8)); circ(c, 880, 575, 46, (0.05, 0.06, 0.14))
    rnd = np.random.default_rng(2)
    for k in range(12): circ(c, rnd.uniform(650, 950), rnd.uniform(500, 860), rnd.uniform(1.5, 3.5), BLANCO, 0.4 + 0.4 * math.sin(t * 2 + k))
    c.rectangle(798, 490, 6, 380); fill(c, (0.2, 0.18, 0.25)); c.rectangle(640, 676, 320, 6); fill(c, (0.2, 0.18, 0.25))
    c.rectangle(0, 1450, W, H - 1450); fill(c, (0.12, 0.1, 0.12))

def fondo(c, t, i):
    if i in (1, 10): calle(c, t, 140)
    elif i == 4 or i == 5: noche_int(c, t)
    elif i in (2, 3): casa_int(c, t, 0.55)
    elif i == 0: casa_int(c, t, 1.0)
    else:
        g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.06, 0.06, 0.07); g.add_color_stop_rgb(1, 0.12, 0.07, 0.08)
        c.set_source(g); c.paint()
        g = cairo.RadialGradient(540, 1150, 20, 540, 1150, 850); g.add_color_stop_rgba(0, 0.75, 0.04, 0.02, 0.4); g.add_color_stop_rgba(1, 0.75, 0.04, 0.02, 0)
        c.set_source(g); c.paint()
    g = cairo.LinearGradient(0, 0, 0, 520); g.add_color_stop_rgba(0, 0, 0, 0, 0.8); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, 520); c.set_source(g); c.fill()

# ---------------- escenas ----------------
def e0(c, t, lt):
    # sala de María: cama de perro, ventana, puerta
    rrect(c, 640, 560, 340, 360, 10); fill(c, (0.4, 0.3, 0.25)); c.rectangle(658, 578, 304, 324); fill(c, (0.6, 0.8, 0.95))
    circ(c, 900, 660, 40, (1, 0.92, 0.55))
    rrect(c, 60, 800, 300, 650, 10); fill(c, (0.45, 0.3, 0.2)); circ(c, 320, 1130, 14, ORO)
    c.save(); c.translate(760, 1440); c.scale(1, 0.35); c.arc(0, 0, 200, 0, 2 * math.pi); c.restore(); fill(c, (0.65, 0.08, 0.08))
    c.save(); c.translate(760, 1430); c.scale(1, 0.3); c.arc(0, 0, 150, 0, 2 * math.pi); c.restore(); fill(c, (0.85, 0.2, 0.2))
    p = ap(t, EV['casa0'] - 0.6, 0.8)
    if p > 0:  # cliente que deja a su perro
        q = ease(p); xc = lerp(-120, 230, q)
        maria  # noqa
        muneco(c, xc, 1560, 640, GRIS2, PIEL3, PELO_N, 0.2, 0.9, 1, None, 1)
        mano = (xc + 1.45 * 64 + math.sin(0.9) * 3.1 * 64, 1560 - 6.7 * 64 + math.cos(0.9) * 3.1 * 64)
        col = perro(c, xc + 250, 1560, 210, 3, t, 0.6 * (1 - q), 1, 1)
        correa(c, mano, col, 40)
    maria(c, 660, 1640, 900, 0.25, 0.9, 1, -1 if p > 0 else 0)
    perro(c, 820, 1440, 200, 0, t, 0, -1, 1, sentado=True)
    perro(c, 470, 1660, 240, 1, t, 0, 1, 1, salto=abs(math.sin(t * 5)) * 0.4)
    if t >= EV['visita0'] - 0.2:  # tarjeta: ella también los visita
        q = back(ap(t, EV['visita0'] - 0.2, 0.4))
        with pushed(c, 540, 560, q):
            rrect(c, 120, 410, 840, 290, 30); fill(c, BLANCO)
            casita(c, 260, 640, 66, (0.92, 0.88, 0.85), ROJO); casita(c, 820, 640, 66, (0.92, 0.88, 0.85), OSC2)
            text(c, 'María', 260, 680, 28, NEGRO, 1, True, 'c'); text(c, 'Cliente', 820, 680, 28, NEGRO, 1, True, 'c')
            d = ease(ap(t, EV['visita0'], 0.9))
            c.move_to(340, 580); c.curve_to(450, 450, 630, 450, lerp(340, 740, d), lerp(580, 580, d)); c.set_source_rgb(*ROJO); c.set_line_width(6); c.set_dash([14, 10]); c.stroke(); c.set_dash([])
            if t >= EV['buscar0'] - 0.1: perro(c, 700, 650, 100, 4, t, 0, -1, 1, salto=abs(math.sin(t * 6)) * 0.6)

def e1(c, t, lt):
    bob = abs(math.sin(t * 6)) * 10
    hand = maria(c, 380, 1700 - bob, 900, 0.2, 0.75)
    for k, (x, sz) in enumerate(((700, 230), (860, 190), (1000, 210))):
        col = perro(c, x, 1720 + k * 25, sz, k, t, 1, 1, 1)
        correa(c, (380 + 1.45 * 90 + math.sin(0.75) * 3.1 * 90, 1700 - bob - 6.7 * 90 + math.cos(0.75) * 3.1 * 90), col, 50)
    if t >= EV['encanta1'] - 0.3:
        p = ap(t, EV['encanta1'] - 0.3, 1.2)
        for k in range(3):
            q = cl(p * 1.3 - k * 0.15)
            if 0 < q < 1: corazon(c, 330 + k * 60, 820 - q * 260, 1.5, ROJO, 1 - q)

def e2(c, t, lt):
    p = back(ap(lt, 0, 0.4))
    with pushed(c, 540, 900, p):
        rrect(c, 140, 560, 800, 680, 30); fill(c, BLANCO)
        c.save(); rrect(c, 140, 560, 800, 680, 30); c.clip(); c.rectangle(140, 560, 800, 110); fill(c, ROJO); c.restore()
        text(c, 'MI AGENDA', 540, 635, 46, BLANCO, 1, True, 'c', black=True)
        for k in range(14):
            x = 190 + (k % 7) * 102; y = 720 + (k // 7) * 230
            rrect(c, x, y, 86, 190, 12); fill(c, (0.95, 0.95, 0.96))
            text(c, str(k + 1), x + 43, y + 40, 28, GRIS2, 1, True, 'c')
            vac = t >= EV['dejaron2'] - 0.3 + k * 0.05
            if not vac: perro(c, x + 43, y + 160, 80, k, t, 0, 1, 1)
            else:
                q = ease(ap(t, EV['dejaron2'] - 0.3 + k * 0.05, 0.2))
                c.move_to(x + 20, y + 80); c.line_to(x + 20 + 46 * q, y + 80 + 80 * q); c.set_source_rgb(*ROJO); c.set_line_width(6); c.stroke()
    q = back(ap(t, EV['llegar2'] - 0.3, 0.4))
    with pushed(c, 540, 1400, q):
        rrect(c, 260, 1340, 560, 120, 60); fill(c, NEGRO); text(c, '0 clientes', 540, 1420, 56, ROJO, 1, True, 'c', black=True)
    maria(c, 160, 1950, 700, 0.1, 0.1, -1, 1)

def e3(c, t, lt):
    # gancho con la correa colgada
    circ(c, 300, 620, 16, (0.4, 0.4, 0.42))
    sw = math.sin(t * 1.5) * 0.05
    c.save(); c.translate(300, 620); c.rotate(sw)
    c.move_to(0, 0); c.curve_to(-60, 160, -40, 360, 0, 420); c.curve_to(40, 360, 60, 160, 0, 0); c.set_source_rgb(*ROJO); c.set_line_width(10); c.stroke()
    rrect(c, -24, 410, 48, 60, 10); fill(c, (0.6, 0.6, 0.63)); c.restore()
    if t >= EV['correa3'] - 0.2:
        q = back(ap(t, EV['correa3'] - 0.2, 0.35))
        with pushed(c, 300, 520, q): etiqueta_simple(c, 300, 520, 'sin paseos')
    # mesa con el teléfono en silencio
    c.rectangle(560, 1180, 440, 30); fill(c, (0.35, 0.22, 0.14)); c.rectangle(600, 1210, 24, 240); fill(c, (0.3, 0.18, 0.1)); c.rectangle(936, 1210, 24, 240); fill(c, (0.3, 0.18, 0.1))
    rrect(c, 700, 1140, 160, 40, 10); fill(c, (0.05, 0.05, 0.06))
    if t >= EV['tel3'] - 0.2:
        q = back(ap(t, EV['tel3'] - 0.2, 0.35))
        with pushed(c, 780, 1000, q):
            circ(c, 780, 1000, 80, BLANCO)
            c.move_to(745, 980); c.line_to(770, 980); c.line_to(800, 950); c.line_to(800, 1050); c.line_to(770, 1020); c.line_to(745, 1020); c.close_path(); fill(c, NEGRO)
            c.move_to(815, 975); c.line_to(845, 1025); c.move_to(845, 975); c.line_to(815, 1025); c.set_source_rgb(*ROJO); c.set_line_width(7); c.stroke()
    # reloj
    circ(c, 830, 640, 90, BLANCO); c.set_source_rgb(*NEGRO); c.set_line_width(6); c.new_sub_path(); c.arc(830, 640, 90, 0, 2 * math.pi); c.stroke()
    a = t * 2.5; c.move_to(830, 640); c.line_to(830 + 70 * math.sin(a), 640 - 70 * math.cos(a)); c.stroke(); c.move_to(830, 640); c.line_to(830, 590); c.stroke()
    maria(c, 430, 1800, 820, 0.05, 0.05, -1, 0)
    perro(c, 700, 1760, 200, 0, t, 0, -1, 0.1, sentado=True)
    if t >= EV['nada3'] - 0.2:
        for k in range(3):
            q = ap(t, EV['nada3'] - 0.2 + k * 0.3, 1.0)
            if 0 < q < 1: text(c, 'z', 560 + k * 40, 900 - q * 200, 50 + k * 10, BLANCO, 1 - q, True, black=True)

def etiqueta_simple(c, x, y, txt, col=NEGRO, tcol=BLANCO, size=40):
    font(c, size, True, True); w = tw(c, txt) + size * 1.2
    rrect(c, x - w / 2, y - size, w, size * 1.6, size * 0.8); fill(c, col)
    text(c, txt, x, y + size * 0.34, size, tcol, 1, True, 'c', black=True)

def feed(c, x, y, w, h, t, sumi):
    c.rectangle(x, y, w, h); fill(c, (0.08, 0.08, 0.09))
    off = (t * 140) % 420 if not sumi else 0
    for k in range(-1, 4):
        yy = y + 80 + k * 420 - off
        rrect(c, x + 20, yy, w - 40, 380, 20); fill(c, (0.2, 0.2, 0.23))
        circ(c, x + 60, yy + 40, 18, (0.45, 0.45, 0.5)); rrect(c, x + 90, yy + 30, 160, 20, 10); fill(c, (0.45, 0.45, 0.5))
    if sumi > 0:
        q = ease(sumi); yy = lerp(y + h, y + 110, q)
        rrect(c, x + 16, yy, w - 32, h - 200, 22); fill(c, (0.08, 0.02, 0.02))
        g = cairo.RadialGradient(x + w / 2, yy + 300, 20, x + w / 2, yy + 300, w); g.add_color_stop_rgba(0, 0.8, 0.05, 0.02, 0.8); g.add_color_stop_rgba(1, 0.8, 0.05, 0.02, 0)
        c.save(); rrect(c, x + 16, yy, w - 32, h - 200, 22); c.clip(); c.set_source(g); c.paint()
        rrect(c, x + 60, yy + 60, w - 120, 110, 20); fill(c, BLANCO); logo(c, x + w / 2, yy + 115, w - 160)
        text(c, 'MARKETPLACE', x + w / 2, yy + 260, 44, BLANCO, 1, True, 'c', black=True)
        text(c, 'Publica gratis', x + w / 2, yy + 320, 34, (1, 0.8, 0.8), 1, True, 'c')
        for k in range(3): rrect(c, x + 50 + k * ((w - 100) / 3), yy + 370, (w - 100) / 3 - 16, 160, 14); fill(c, BLANCO, 0.9)
        c.restore()

def e4(c, t, lt):
    # María en el sofá de noche con el celular
    rrect(c, 60, 1200, 960, 300, 40); fill(c, (0.28, 0.28, 0.32))
    maria(c, 330, 1700, 760, 0.1, 1.15, 1 if t >= EV['sumiago4'] else 0, 1)
    rrect(c, 60, 1400, 960, 160, 40); fill(c, (0.35, 0.35, 0.4))
    sumi = ap(t, EV['video4'] - 0.3, 0.5)
    celular(c, 720, 1040, 380, 720, lambda c, x, y, w, h: feed(c, x, y, w, h, t, sumi), 1, 0.06)
    g = cairo.RadialGradient(720, 1040, 50, 720, 1040, 500); g.add_color_stop_rgba(0, 1, 0.3, 0.2, 0.25 * sumi); g.add_color_stop_rgba(1, 1, 0.3, 0.2, 0)
    c.set_source(g); c.paint()

def e5(c, t, lt):
    maria(c, 300, 1800, 860, 0.1, 1.9 if t >= EV['publico5'] else 1.15, 1, 1)
    p = back(ap(t, EV['penso5'] - 0.1, 0.4))
    with pushed(c, 640, 760, p):
        for (dx, dy, r) in ((-200, 230, 22), (-250, 290, 14)): circ(c, 640 + dx, 760 + dy, r, BLANCO)
        rrect(c, 300, 600, 700, 320, 160); fill(c, BLANCO)
        text(c, '¿Y si publico ahí', 650, 740, 50, NEGRO, 1, True, 'c', black=True)
        text(c, 'mi servicio?', 650, 810, 50, ROJO, 1, True, 'c', black=True)
    if t >= EV['publico5'] - 0.1:
        q = back(ap(t, EV['publico5'] - 0.1, 0.35))
        with pushed(c, 520, 1020, q):
            for k in range(10):
                a = k * math.pi / 5 + t; c.move_to(520 + 70 * math.cos(a), 1020 + 70 * math.sin(a)); c.line_to(520 + 100 * math.cos(a), 1020 + 100 * math.sin(a))
                c.set_source_rgb(*ORO); c.set_line_width(6); c.stroke()
            circ(c, 520, 1020, 50, (1, 0.9, 0.4)); rrect(c, 500, 1065, 40, 30, 6); fill(c, GRIS2)

def pantalla_publicar(c, x, y, w, h, t):
    c.rectangle(x, y, w, h); fill(c, (0.96, 0.96, 0.97))
    rrect(c, x + 20, y + 70, w - 40, 64, 32); fill(c, BLANCO); text(c, escribir('sumiago.com', t, EV['web6'] - 0.2, 0.5), x + 50, y + 113, 30, NEGRO, 1, False)
    c.rectangle(x, y + 150, w, 90); fill(c, NEGRO); logo_y = y + 195
    rrect(c, x + 20, logo_y - 32, 230, 64, 14); fill(c, BLANCO); logo(c, x + 135, logo_y, 200)
    text(c, 'Publicar anuncio', x + 30, y + 300, 40, NEGRO, 1, True, black=True)
    if t >= EV['gratis6'] - 0.2:
        q = back(ap(t, EV['gratis6'] - 0.2, 0.35))
        with pushed(c, x + w - 110, y + 285, q, 1, 0.1): rrect(c, x + w - 190, y + 255, 160, 60, 30); fill(c, VERDE_W); text(c, 'GRATIS', x + w - 110, y + 297, 30, BLANCO, 1, True, 'c', black=True)
    text(c, 'Categoría', x + 30, y + 380, 26, GRIS2, 1, True)
    for k, (lab, e) in enumerate((('🧰 Servicios', 'servicios6'), ('Mascotas', 'mascotas6'))):
        on = t >= EV[e] - 0.1; xx = x + 30 + k * 280
        rrect(c, xx, y + 400, 260, 70, 35); fill(c, ROJO if on else BLANCO)
        if not on: rrect(c, xx, y + 400, 260, 70, 35); c.set_source_rgb(0.8, 0.8, 0.84); c.set_line_width(2); c.stroke()
        text(c, lab.replace('🧰 ', ''), xx + 130, y + 446, 30, BLANCO if on else NEGRO, 1, True, 'c', black=True)
    text(c, 'Título', x + 30, y + 530, 26, GRIS2, 1, True)
    rrect(c, x + 26, y + 550, w - 52, 80, 14); c.set_source_rgb(*(ROJO if t >= EV['cuido6'] - 0.2 else (0.8, 0.8, 0.84))); c.set_line_width(3); c.stroke()
    text(c, escribir('Cuido y paseo a tu perro', t, EV['cuido6'] - 0.2, 1.1), x + 46, y + 603, 32, NEGRO, 1, True)
    for k in range(3): rrect(c, x + 30 + k * ((w - 60) / 3), y + 660, (w - 60) / 3 - 16, 150, 14); c.set_source_rgb(0.8, 0.8, 0.84); c.set_line_width(2); c.set_dash([10, 8]); c.stroke(); c.set_dash([])
    pr = t >= EV['perro6'] + 0.3
    rrect(c, x + 26, y + h - 150, w - 52, 96, 20); fill(c, ROJO2 if pr else ROJO); text(c, 'Publicar', x + w / 2, y + h - 88, 40, BLANCO, 1, True, 'c', black=True)

def escribir(txt, t, t0, dur):
    return txt[:int(cl((t - t0) / dur) * len(txt))]

def e6(c, t, lt):
    celular(c, 540, 1180, 620, 1240, lambda c, x, y, w, h: pantalla_publicar(c, x, y, w, h, t), back(ap(lt, 0, 0.45)))
    tp = EV['perro6'] + 0.3
    if t >= tp - 0.6: cursor(c, lerp(900, 560, ease(ap(t, tp - 0.6, 0.5))), lerp(1900, 1720, ease(ap(t, tp - 0.6, 0.5))), 1.1, cl((t - tp) / 0.4))

def anuncio(c, x, y, w, t, fotos=0.0, zona=0.0, wa=0.0, s=1.0, a=1.0):
    h = 900
    with pushed(c, x + w / 2, y + h / 2, s, a):
        sombra = 0; rrect(c, x + 8, y + 16, w, h, 30); fill(c, (0, 0, 0), 0.35)
        rrect(c, x, y, w, h, 30); fill(c, BLANCO)
        c.save(); rrect(c, x, y, w, h, 30); c.clip()
        if fotos > 0:
            q = ease(fotos); foto_perro(c, x + lerp(-w, 0, q), y, w, 420, 0, t)
            for k in range(3):
                qq = back(ap(fotos * 1.6, 0.4 + k * 0.15, 0.3));
                with pushed(c, x + 40 + k * 150 + 65, y + 450 + 50, qq): foto_perro(c, x + 40 + k * 150, y + 450, 130, 100, k + 1, t)
        else: c.rectangle(x, y, w, 420); fill(c, (0.9, 0.9, 0.92))
        c.restore()
        rrect(c, x + 24, y + 24, 150, 50, 25); fill(c, ROJO); text(c, 'Mascotas', x + 99, y + 58, 24, BLANCO, 1, True, 'c', black=True)
        text(c, 'Cuido y paseo a tu perro', x + 40, y + 620, 42, NEGRO, 1, True, black=True)
        text(c, 'Servicios · Precio a convenir', x + 40, y + 665, 26, GRIS2, 1, False)
        if zona > 0:
            q = back(zona)
            with pushed(c, x + 80, y + 730, q): pin(c, x + 70, y + 750, 22); text(c, 'Tu zona · a domicilio', x + 105, y + 742, 30, NEGRO, 1, True)
        if wa > 0:
            q = back(wa)
            with pushed(c, x + w / 2, y + 830, q):
                rrect(c, x + 40, y + 785, w - 80, 90, 45); fill(c, VERDE_W); ic_wa(c, x + 110, y + 830, 22); text(c, 'Escríbeme por WhatsApp', x + w / 2 + 30, y + 843, 32, BLANCO, 1, True, 'c', black=True)

def e7(c, t, lt):
    anuncio(c, 160, 560, 760, t, ap(t, EV['fotos7'] - 0.3, 0.6), ap(t, EV['zona7'] - 0.2, 0.35), ap(t, EV['whats7'] - 0.2, 0.35), back(ap(lt, 0, 0.4)))

def chat(c, x, y, w, h, t, msgs):
    c.rectangle(x, y, w, h); fill(c, (0.93, 0.9, 0.86))
    c.rectangle(x, y, w, 150); fill(c, (0.07, 0.37, 0.33))
    circ(c, x + 80, y + 95, 38, (0.8, 0.8, 0.84)); text(c, 'Clientes nuevos', x + 135, y + 105, 32, BLANCO, 1, True, black=True)
    yy = y + 190
    for k, (t0, txt) in enumerate(msgs):
        if t < t0: continue
        q = back(ap(t, t0, 0.35)); lines = txt.split('\n')
        bh = 30 + 42 * len(lines)
        with pushed(c, x + 40, yy + bh / 2, q):
            rrect(c, x + 30, yy, w - 120, bh, 20); fill(c, BLANCO)
            for j, l in enumerate(lines): text(c, l, x + 54, yy + 50 + j * 42, 28, NEGRO, 1, False)
        yy += bh + 24

def e8(c, t, lt):
    ring = EV['sonó8'] - 0.2
    vib = 8 * math.sin(t * 60) if ring <= t < ring + 0.8 else 0
    msgs = [(ring + 0.4, 'Hola, vi tu anuncio en Sumiago.\n¿Cuidas perros en mi zona?')]
    celular(c, 540, 1100, 560, 1060, lambda c, x, y, w, h: chat(c, x, y, w, h, t, msgs), back(ap(lt, 0, 0.4)), 0, 1, vib)
    if t >= EV['zona8'] - 0.3:  # mapa: misma zona
        q = back(ap(t, EV['zona8'] - 0.3, 0.4))
        with pushed(c, 540, 1760, q):
            rrect(c, 140, 1660, 800, 200, 30); fill(c, BLANCO)
            c.arc(540, 1760, 80, 0, 2 * math.pi); c.set_source_rgba(*ROJO, 0.15); c.fill()
            pin(c, 500, 1790, 30); pin(c, 590, 1780, 30, OSC2)
            text(c, 'María', 330, 1775, 34, NEGRO, 1, True, 'c', black=True); text(c, 'Cliente', 760, 1775, 34, NEGRO, 1, True, 'c', black=True)
    if t >= EV['interesado8'] - 0.2:
        q = back(ap(t, EV['interesado8'] - 0.2, 0.35))
        with pushed(c, 820, 560, q, 1, 0.1): etiqueta_simple(c, 820, 560, '¡Interesado!', ROJO, BLANCO, 40)

def e9(c, t, lt):
    msgs = [(T.starts[9] - 1.0, 'Hola, vi tu anuncio en Sumiago.\n¿Cuidas perros en mi zona?'),
            (EV['otro9'] - 0.1, '¿Puedes pasear a mi perro\nlos fines de semana?'),
            (EV['otro9b'] - 0.1, 'Buenas, necesito que cuides\na mi perrita el viernes.'),
            (EV['whats9'] - 0.3, '¿Me pasas precio del paseo?')]
    celular(c, 540, 1100, 560, 1060, lambda c, x, y, w, h: chat(c, x, y, w, h, t, msgs), 1)
    n = sum(1 for m in msgs if t >= m[0])
    circ(c, 830, 590, 50, ROJO); text(c, str(n), 830, 607, 48, BLANCO, 1, True, 'c', black=True)
    if t >= EV['inter9'] - 0.3:
        q = back(ap(t, EV['inter9'] - 0.3, 0.4))
        with pushed(c, 540, 1760, q):
            rrect(c, 120, 1690, 840, 140, 70); fill(c, NEGRO)
            ic_wa(c, 210, 1760, 30, VERDE_W); text(c, 'Directo a ti, sin intermediarios', 570, 1774, 38, BLANCO, 1, True, 'c', black=True)

def e10(c, t, lt):
    bob = abs(math.sin(t * 6)) * 10
    maria(c, 300, 1720 - bob, 900, 0.2, 0.75, 1, 1, 1, None, 0)
    mano = (300 + 1.45 * 90 + math.sin(0.75) * 3.1 * 90, 1720 - bob - 6.7 * 90 + math.cos(0.75) * 3.1 * 90)
    for k, (x, y, sz) in enumerate(((620, 1700, 220), (780, 1760, 190), (930, 1690, 200), (1060, 1770, 180), (700, 1830, 170))):
        if t < EV['llena10'] - 0.5 and k > 1: continue
        col = perro(c, x, y, sz, k, t, 1, 1, 1, lerp(0, 1, ease(ap(t, EV['llena10'] - 0.5 + k * 0.1, 0.4))) if k > 1 else 1)
        correa(c, mano, col, 40)
    if t >= EV['sumiago10'] - 0.3:
        q = back(ap(t, EV['sumiago10'] - 0.3, 0.4))
        with pushed(c, 540, 700, q):
            rrect(c, 250, 620, 580, 150, 40); fill(c, BLANCO); logo(c, 540, 695, 480)

def e11(c, t, lt):
    p = back(ap(lt, 0, 0.45))
    with pushed(c, 540, 700, p):
        rrect(c, 200, 600, 680, 190, 44); fill(c, BLANCO); logo(c, 540, 695, 580)
    perro(c, 300, 1150, 260, 0, t, 0, 1, 1, sentado=True)
    perro(c, 780, 1150, 240, 2, t, 0, -1, 1, sentado=True)
    if t >= EV['servicio11'] - 0.3:
        q = back(ap(t, EV['servicio11'] - 0.3, 0.4))
        with pushed(c, 540, 1000, q): etiqueta_simple(c, 540, 1000, 'Da a conocer tu servicio', ROJO, BLANCO, 42)
    if t >= EV['perfil11'] - 0.3:
        q = back(ap(t, EV['perfil11'] - 0.3, 0.4))
        with pushed(c, 540, 1390, q):
            rrect(c, 150, 1300, 780, 180, 40); fill(c, (0.13, 0.13, 0.15)); rrect(c, 150, 1300, 780, 180, 40); c.set_source_rgb(*ROJO); c.set_line_width(4); c.stroke()
            circ(c, 260, 1390, 56, ROJO); text(c, 'S', 260, 1412, 60, BLANCO, 1, True, 'c', black=True)
            text(c, 'Visita mi perfil', 340, 1408, 52, BLANCO, 1, True, black=True)
    if t >= EV['web11'] - 0.3:
        q = back(ap(t, EV['web11'] - 0.3, 0.4))
        with pushed(c, 540, 1590, q):
            rrect(c, 230, 1530, 620, 120, 60); fill(c, BLANCO); text(c, 'sumiago.com', 540, 1610, 58, ROJO, 1, True, 'c', black=True)
        cursor(c, lerp(900, 640, ease(ap(t, EV['web11'], 0.5))), lerp(1850, 1600, ease(ap(t, EV['web11'], 0.5))), 1.1, cl((t - EV['web11'] - 0.5) / 0.4))

ESC = [e0, e1, e2, e3, e4, e5, e6, e7, e8, e9, e10, e11]

if __name__ == '__main__':
    correr(ESC, fondo, subs_ref)
