"""Render del video "La silla vacía" (barbería + agenda) en 1080x1920 a 30 fps, dibujado con cairo.
Uso (desde la carpeta de trabajo, donde están voice.wav y durs.json):
  python render.py test 2 10 20 ...      -> imágenes test_XX.jpg en esos segundos
  python render.py seg INI FIN salida.mp4  -> cuadros INI..FIN-1 en un mp4 sin sonido
  python render.py total                   -> número total de cuadros
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from motor import *
import motor as M

M.KEY.update({'barbería', 'primero', 'celular', 'turno', 'fade', 'cierras', 'máquina', 'prisa', 'vacía', 'portada', 'agenda', 'precios',
              'reseñas', 'anuncio', 'botón', 'lleno', 'cortando', 'sumiago', 'virtual', 'fila', 'tres'})

# ---------------- escenas ----------------
def e0(c, t, lt):
    s = 520; bl = 1.0 if (lt % 3.1) > 2.95 else 0.0
    p = ease(ap(lt, 0, 0.5))
    with pushed(c, W / 2, 1200, lerp(0.9, 1, p), p):
        cabeza_grande(c, W / 2, 1050, s, parpadeo=bl, mirar=(0.4, 0))
        vib = math.sin(t * 90) * 3
        maquina(c, W / 2 - 230, 960, 260, -0.45, vib)
    if t >= EV['primero']:
        p = back(ap(t, EV['primero'], 0.4))
        with pushed(c, 820, 560, p):
            rrect(c, 700, 500, 240, 120, 30); fill(c, ROJO); text(c, '#1', 820, 588, 76, BLANCO, 1, True, 'c', black=True)

def e1(c, t, lt):
    t1 = EV['cel1']
    if t < t1 - 0.1:
        p = back(ap(lt, 0, 0.4))
        with pushed(c, W / 2, 950, p):
            circ(c, W / 2, 950, 220, (0.17, 0.19, 0.31)); tijeras(c, W / 2, 950, 150, BLANCO, -0.6, 0.3 + 0.15 * math.sin(t * 12))
            text(c, 'EL CORTE', W / 2, 1260, 54, GRIS_C, 1, True, 'c')
        q = ease(ap(t, EV['corte1'] + 0.25, 0.25))
        if q > 0:
            c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*ROJO)
            c.move_to(W / 2 - 190, 760); c.line_to(W / 2 - 190 + 380 * q, 760 + 380 * q); c.stroke()
    else:
        p = back(ap(t, t1 - 0.1, 0.45)); sh = math.sin(t * 60) * 0.05
        def scr(c, x, y, w, h):
            c.rectangle(x, y, w, h); fill(c, (0.08, 0.1, 0.18))
            text(c, '17:30', x + w / 2, y + 190, 96, BLANCO, 1, True, 'c')
        telefono(c, W / 2, 1000, 420, 820, scr, True, p, p, sh)
        pb = back(ap(t, t1 + 0.15, 0.35))
        with pushed(c, W / 2 + 230, 600, pb):
            circ(c, W / 2 + 230, 600, 62, ROJO); text(c, '99+', W / 2 + 230, 616, 44, BLANCO, 1, True, 'c')
        for k in range(3):
            a = cl(1 - ((t * 2 + k / 3) % 1)); r = 260 + ((t * 2 + k / 3) % 1) * 90
            c.set_line_width(6); c.set_source_rgba(*BLANCO, a * 0.5 * p)
            c.arc(W / 2, 1000, r, -0.5, 0.5); c.stroke(); c.arc(W / 2, 1000, r, math.pi - 0.5, math.pi + 0.5); c.stroke()

def chat_scr(msgs, t):
    def d(c, x, y, w, h):
        c.rectangle(x, y, w, 150); fill(c, (0.1, 0.1, 0.12))
        circ(c, x + 70, y + 100, 30, GRIS); text(c, 'WhatsApp · Clientes', x + 115, y + 112, 28, BLANCO, 1, True)
        yy = y + 180
        for k, (tt, txt) in enumerate(msgs):
            if t < tt: continue
            p = back(ap(t, tt, 0.3))
            font(c, 36, True); ww = tw(c, txt) + 48
            with pushed(c, x + 30, yy + 36, p):
                rrect(c, x + 24, yy, ww, 74, 22); fill(c, BLANCO)
                text(c, txt, x + 48, yy + 50, 36, NEGRO, 1, True)
            yy += 90
    return d

def e2(c, t, lt):
    base = [(EV['turno2'] - 0.1, '¿Hay turno hoy?'), (EV['fade2'] - 0.15, '¿Cuánto el fade?'), (EV['cierras2'] - 0.2, '¿A qué hora cierras?')]
    extra = ['¿Atiendes ya?', '¿Hay fila?', 'Precio barba?', '¿Mañana a las 5?', 'Hola???']
    last = base[-1][0]
    msgs = base + [(last + 0.35 + k * 0.22, e) for k, e in enumerate(extra)]
    def scr(c, x, y, w, h):
        c.rectangle(x, y, w, h); fill(c, (0.89, 0.87, 0.83))
        chat_scr(msgs, t)(c, x, y, w, h)
    telefono(c, W / 2, 1060, 460, 900, scr, True, 1, 1, math.sin(t * 50) * 0.01)
    n = sum(1 for m in msgs if t >= m[0])
    with pushed(c, W / 2 + 250, 600, back(ap(t, base[0][0], 0.3))):
        circ(c, W / 2 + 250, 600, 58, ROJO); text(c, str(n * 7 + 3), W / 2 + 250, 616, 44, BLANCO, 1, True, 'c')
    pr = back(ap(t, EV['cinco2'], 0.35))
    with pushed(c, 190, 420, pr):
        reloj(c, 190, 420, 70, t * 3)
        text(c, '5 min', 300, 440, 48, BLANCO, 1, True)

def e3(c, t, lt):
    p = ease(ap(lt, 0, 0.4))
    with pushed(c, W / 2, 1300, lerp(0.92, 1, p), p):
        silla(c, 380, 1560, 330)
        persona(c, 380, 1250, 230, (0.85, 0.85, 0.88), PIEL2, PELO_N, False, -1)
        # capa
        c.move_to(230, 1260); c.line_to(530, 1260); c.line_to(580, 1420); c.line_to(180, 1420); c.close_path(); fill(c, (0.92, 0.92, 0.95))
        # barbero de pie
        persona(c, 740, 1560, 330, NEGRO, PIEL, PELO, True, 0)
        vib = math.sin(t * 90) * 3
        maquina(c, 560, 1180, 170, 0.5, vib)
        rrect(c, 595, 1150, 80, 60, 25); fill(c, PIEL)
    if t >= EV['maq3'] - 0.2:
        pp = back(ap(t, EV['maq3'] - 0.2, 0.4)); sh = math.sin(t * 50) * 0.08
        def scr(c, x, y, w, h):
            c.rectangle(x, y, w, h); fill(c, (0.89, 0.87, 0.83))
            for k in range(3): rrect(c, x + 14, y + 70 + k * 52, w - 50, 40, 12); fill(c, BLANCO)
        telefono(c, 900, 1030, 150, 290, scr, False, pp, pp, -0.2 + sh)
        rrect(c, 860, 1120, 90, 70, 28); fill(c, PIEL)
    # gota de sudor
    if t >= EV['mano3']:
        q = ap(t, EV['mano3'], 0.8)
        c.save(); c.translate(860, 700 + q * 60); c.move_to(0, -30); c.curve_to(22, 0, 22, 22, 0, 22); c.curve_to(-22, 22, -22, 0, 0, -30); c.restore()
        fill(c, (0.55, 0.8, 1.0), 1 - q * 0.3)

def e4(c, t, lt):
    # fila en una banca que crece
    pos = [(170, 1150), (370, 1150), (570, 1150), (770, 1150), (970, 1150), (270, 1560), (470, 1560), (670, 1560), (870, 1560)]
    t0 = L(4, 0.1); dt = max(0.18, (EV['prisa4'] - t0) / 9)
    c.rectangle(60, 1160, 960, 26); fill(c, (0.32, 0.24, 0.2)); c.rectangle(60, 1570, 960, 26); fill(c, (0.32, 0.24, 0.2))
    for k, (x, y) in enumerate(pos):
        tk = t0 + k * dt
        if t < tk: continue
        p = back(ap(t, tk, 0.3)); vy = 0; xo = 0; al = 1
        cara = 0 if t < EV['crece4'] else -1
        if k == 3 and t >= EV['va4'] - 0.15:
            q = inout(ap(t, EV['va4'] - 0.15, 0.9)); xo = q * 700; vy = -abs(math.sin(q * 14)) * 20; al = 1 - q * 0.6; cara = -1
        with pushed(c, x, y, p):
            persona(c, x + xo, y + vy, 150, CAMISAS[k % 6], [PIEL, PIEL2, PIEL3][k % 3], [PELO, PELO_N][k % 2], k % 3 == 1, cara, al)
        if k == 3 and EV['prisa4'] - 0.1 <= t < EV['va4'] + 0.6:
            pr = back(ap(t, EV['prisa4'] - 0.1, 0.35))
            with pushed(c, x + xo, y - 380, pr):
                circ(c, x + xo, y - 380, 62, BLANCO); reloj(c, x + xo, y - 380, 46, t * 6)
    if t >= EV['va4'] + 0.2:
        q = ap(t, EV['va4'] + 0.2, 1.0)
        text(c, '−1 cliente', 780, 760 - q * 60, 64, ROJO, 1 - cl(q - 0.7) * 3, True, 'c', black=True)
    if t >= EV['fila4'] - 0.1:
        p = back(ap(t, EV['fila4'] - 0.1, 0.35))
        with pushed(c, W / 2, 560, p):
            rrect(c, W / 2 - 170, 500, 340, 110, 55); fill(c, ROJO); text(c, 'FILA', W / 2, 578, 64, BLANCO, 1, True, 'c', black=True)

def e5(c, t, lt):
    tm = EV['mar5'] - 0.15
    k = inout(ap(t, tm, 0.55)); ox = -k * W
    # sábado lleno
    c.save(); c.translate(ox, 0)
    calendario(c, W / 2, 520, 220, 'SÁB', ROJO, 1, back(ap(lt, 0, 0.4)))
    text(c, '10:00 a. m.', W / 2, 760, 56, BLANCO, 1, True, 'c')
    for i in range(11):
        tk = EV['sab5'] + 0.1 + i * 0.09
        if t < tk: continue
        x = 140 + (i % 6) * 160 + (80 if i >= 6 else 0); y = 1250 + (i // 6) * 330
        with pushed(c, x, y, back(ap(t, tk, 0.25))):
            persona(c, x, y, 140, CAMISAS[i % 6], [PIEL, PIEL2, PIEL3][i % 3], [PELO, PELO_N][i % 2], i % 2 == 0, -1 if t > EV['misma5'] else 0)
    c.restore()
    # martes vacío
    c.save(); c.translate(ox + W, 0)
    calendario(c, W / 2, 520, 220, 'MAR', (0.48, 0.38, 0.85))
    g = cairo.RadialGradient(W / 2, 1500, 20, W / 2, 1500, 420); g.add_color_stop_rgba(0, 1, 0.95, 0.8, 0.25); g.add_color_stop_rgba(1, 1, 0.95, 0.8, 0)
    c.set_source(g); c.paint()
    silla(c, W / 2, 1620, 420)
    reloj(c, 860, 900, 80, t * 4)
    if t >= EV['silla5']:
        p = back(ap(t, EV['silla5'], 0.4))
        with pushed(c, 230, 900, p):
            text(c, '0', 230, 940, 150, GRIS, 1, True, 'c', black=True); text(c, 'clientes', 230, 1000, 40, GRIS, 1, True, 'c')
    c.restore()

def e6(c, t, lt):
    p = back(ap(lt, 0, 0.5))
    portada(c, W / 2, 820, lerp(0.6, 1, p), cl(lt / 0.25))
    labs = [('1', 'Agenda', ROSA), ('2', 'Precios', AMAR), ('3', 'Reseñas', MORADO)]
    for k, (n, lab, col) in enumerate(labs):
        tk = EV['tres6'] + k * 0.22
        if t < tk: continue
        q = back(ap(t, tk, 0.35)); x = 210 + k * 330; y = 1330
        with pushed(c, x, y, q):
            rrect(c, x - 140, y - 110, 280, 220, 36); fill(c, (0.13, 0.15, 0.27))
            rrect(c, x - 140, y - 110, 280, 220, 36); c.set_source_rgb(*col); c.set_line_width(5); c.stroke()
            text(c, n, x, y + 10, 100, col, 1, True, 'c', black=True)
            text(c, lab, x, y + 80, 40, BLANCO, 1, True, 'c')

def e7(c, t, lt):
    numero(c, 1, ROSA, t, L(7))
    dias = ['LUN', 'MAR', 'MIÉ', 'JUE', 'VIE', 'SÁB']
    horas = ['9:00', '9:45', '10:30', '11:15', '2:00', '2:45', '3:30', '4:30', '5:15', '6:00']
    sel_d = t >= EV['dia7']; sel_h = t >= EV['hora7']; ok = t >= EV['sin7'] - 0.1
    def scr(c, x, y, w, h):
        c.rectangle(x, y, w, h); fill(c, BLANCO)
        c.rectangle(x, y, w, 170); fill(c, NEGRO)
        text(c, 'Reserva tu turno', x + 34, y + 120, 36, BLANCO, 1, True)
        text(c, 'Barbería Norte', x + 34, y + 215, 26, GRIS, 1, True)
        for k, d in enumerate(dias):
            bx = x + 22 + k * ((w - 44) / 6); bw = (w - 44) / 6 - 8
            on = sel_d and k == 1
            rrect(c, bx, y + 245, bw, 90, 16); fill(c, ROJO if on else (0.93, 0.93, 0.95))
            text(c, d, bx + bw / 2, y + 300, 20, BLANCO if on else NEGRO, 1, True, 'c')
        for k, hh in enumerate(horas):
            bx = x + 26 + (k % 2) * ((w - 52) / 2); by = y + 370 + (k // 2) * 84; bw = (w - 52) / 2 - 12
            on = sel_h and k == 7
            rrect(c, bx, by, bw, 66, 33); fill(c, ROJO if on else (0.93, 0.93, 0.95))
            text(c, hh, bx + bw / 2, by + 44, 28, BLANCO if on else NEGRO, 1, True, 'c')
        if ok:
            q = back(ap(t, EV['sin7'] - 0.1, 0.4))
            with pushed(c, x + w / 2, y + h - 130, q):
                rrect(c, x + 20, y + h - 210, w - 40, 160, 28); fill(c, NEGRO)
                check(c, x + 85, y + h - 130, 34)
                text(c, 'Turno reservado', x + 135, y + h - 140, 30, BLANCO, 1, True)
                text(c, 'Martes · 4:30 p. m.', x + 135, y + h - 100, 26, VERDE, 1, True)
    p = ease(ap(lt, 0, 0.4))
    telefono(c, W / 2, 1080 + (1 - p) * 300, 480, 960, scr, True, p)
    # dedo
    tgt = None
    if EV['dia7'] - 0.35 <= t < EV['hora7'] - 0.1: tgt = (W / 2 - 240 + 22 + 1.5 * ((480 - 44) / 6), 1080 - 480 + 290, EV['dia7'])
    elif EV['hora7'] - 0.35 <= t < EV['sin7']: tgt = (W / 2 - 240 + 26 + 1.5 * ((480 - 52) / 2), 1080 - 480 + 370 + 3 * 84 + 33, EV['hora7'])
    if tgt:
        x, y, tt = tgt; pr = cl((t - (tt - 0.35)) / 0.35)
        circ(c, x + 30, y + 40 + (1 - pr) * 80, 34, PIEL, 0.95)
        if t >= tt:
            q = ap(t, tt, 0.4); c.arc(x, y, 30 + q * 50, 0, 2 * math.pi); c.set_source_rgba(*ROJO, 1 - q); c.set_line_width(6); c.stroke()
    # aviso al barbero
    if t >= EV['sin7'] + 0.4:
        q = back(ap(t, EV['sin7'] + 0.4, 0.4))
        with pushed(c, W / 2, 430, q):
            rrect(c, 130, 360, 820, 140, 32); fill(c, BLANCO)
            rrect(c, 160, 392, 76, 76, 18); fill(c, ROJO); text(c, 'S', 198, 446, 46, BLANCO, 1, True, 'c', black=True)
            text(c, 'Nuevo turno · ahora', 262, 412, 24, GRIS, 1, True)
            text(c, 'Carlos reservó el martes 4:30', 262, 458, 32, NEGRO, 1, True)

def e8(c, t, lt):
    numero(c, 2, AMAR, t, L(8))
    items = [('Corte clásico', '$10'), ('Fade / Degradado', '$12'), ('Perfilado de barba', '$8'), ('Corte + barba', '$18'), ('Diseño / Freestyle', '$5')]
    def scr(c, x, y, w, h):
        c.rectangle(x, y, w, h); fill(c, BLANCO)
        c.rectangle(x, y, w, 170); fill(c, NEGRO)
        text(c, 'Cortes y precios', x + 34, y + 120, 36, BLANCO, 1, True)
        for k, (n, pr) in enumerate(items):
            tk = EV['precios8'] + k * 0.15
            if t < tk: continue
            q = ease(ap(t, tk, 0.3)); yy = y + 210 + k * 130
            with pushed(c, x + w / 2, yy + 50, 1, q):
                c.translate((1 - q) * 120, 0)
                rrect(c, x + 22, yy, w - 44, 108, 22); fill(c, (0.95, 0.95, 0.96))
                circ(c, x + 82, yy + 54, 34, NEGRO); tijeras(c, x + 82, yy + 54, 22, BLANCO, 0, 0.35)
                text(c, n, x + 132, yy + 64, 27, NEGRO, 1, True)
                text(c, pr, x + w - 44, yy + 66, 36, ROJO, 1, True, 'r', black=True)
    p = ease(ap(lt, 0, 0.4))
    telefono(c, W / 2, 1080 + (1 - p) * 300, 480, 960, scr, True, p)
    if t >= EV['preg8'] - 0.2:
        q = back(ap(t, EV['preg8'] - 0.2, 0.35))
        burbuja(c, 640, 470, q, '¿Cuánto?', 'r', BLANCO, NEGRO, 1, 44)
        if t >= EV['cuanto8'] + 0.15:
            r = ease(ap(t, EV['cuanto8'] + 0.15, 0.25))
            c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*ROJO)
            c.move_to(640, 470); c.line_to(640 + 280 * r, 470 + 100 * r); c.stroke()
            c.move_to(640 + 280, 470); c.line_to(640 + 280 - 280 * r, 470 + 100 * r); c.stroke()

def e9(c, t, lt):
    numero(c, 3, MORADO, t, L(9))
    rs = [('Kevin D.', 'El mejor fade que me han hecho.'), ('Luis M.', 'Reservé y no esperé nada.'), ('Sebastián R.', 'Ya tengo mi barbero fijo.')]
    for k, (n, txt) in enumerate(rs):
        tk = EV['resenas9'] + k * 0.3
        if t < tk: continue
        q = back(ap(t, tk, 0.4)); y = 560 + k * 290
        with pushed(c, W / 2, y + 120, q):
            rrect(c, 110, y, 860, 240, 34); fill(c, BLANCO)
            persona(c, 200, y + 205, 105, CAMISAS[k + 1], [PIEL, PIEL2, PIEL3][k], [PELO_N, PELO][k % 2], k == 0, 1)
            text(c, n, 290, y + 70, 36, NEGRO, 1, True)
            text(c, txt, 290, y + 120, 30, (0.3, 0.3, 0.35), 1, False)
            for j in range(5):
                tj = EV['cinco9'] + j * 0.1 + k * 0.05
                if t >= tj:
                    estrella(c, 310 + j * 56, y + 180, 22 * back(ap(t, tj, 0.25)), AMAR)
                else:
                    estrella(c, 310 + j * 56, y + 180, 22, (0.85, 0.85, 0.88))
    if t >= EV['anuncio9'] - 0.15:
        q = ap(t, EV['anuncio9'] - 0.15, 0.6)
        with pushed(c, W / 2, 1560, back(min(1, q * 2)), 1 - cl(q - 0.75) * 4):
            rrect(c, 300, 1490, 480, 140, 20); fill(c, (0.4, 0.42, 0.48))
            text(c, 'ANUNCIO', W / 2, 1580, 56, (0.75, 0.76, 0.8), 1, True, 'c', black=True)
            if q > 0.35:
                r = ease((q - 0.35) / 0.2); c.set_line_width(14); c.set_source_rgb(*ROJO); c.set_line_cap(cairo.LINE_CAP_ROUND)
                c.move_to(310, 1500); c.line_to(310 + 460 * r, 1500 + 120 * r); c.stroke()

def e10(c, t, lt):
    p = ease(ap(lt, 0, 0.4))
    portada(c, W / 2, 1000, 0.98, p, 3, EV['boton10'], t)
    if t >= EV['flojo10'] - 0.3 and t < EV['boton10']:
        calendario(c, 170, 400, 160, 'MAR', (0.48, 0.38, 0.85), 1, back(ap(t, EV['flojo10'] - 0.3, 0.35)))
    if t >= EV['veinte10'] - 0.1:
        q = back(ap(t, EV['veinte10'] - 0.1, 0.4))
        with pushed(c, 870, 430, q, 1, -0.15):
            circ(c, 870, 430, 130, AMAR); text(c, '-20%', 870, 460, 78, NEGRO, 1, True, 'c', black=True)
    if t >= EV['boton10'] + 0.2:
        for k in range(10):
            a = k * 0.63 + 0.3; q = ap(t, EV['boton10'] + 0.2, 0.6)
            r = 380 + q * 120
            circ(c, W / 2 + math.cos(a) * r, 1390 + math.sin(a) * r * 0.4, 9, [ROJO, AMAR, BLANCO][k % 3], 1 - q)

def e11(c, t, lt):
    # sábado ordenado (lista de turnos), martes lleno, tú cortando
    ts, tm, tc = EV['sab11'] - 0.1, EV['mar11'] - 0.1, EV['cort11'] - 0.15
    if t < tm:
        calendario(c, 170, 400, 150, 'SÁB', ROJO, 1, back(ap(t, ts, 0.35)))
        nombres = ['9:00 · Carlos', '9:45 · Dani', '10:30 · Luis', '11:15 · Kevin', '2:00 · Sebas']
        for k, n in enumerate(nombres):
            tk = ts + 0.1 + k * 0.1
            if t < tk: continue
            q = ease(ap(t, tk, 0.3)); y = 620 + k * 170
            with pushed(c, W / 2, y + 60, 1, q):
                c.translate((1 - q) * 200, 0)
                rrect(c, 150, y, 780, 120, 30); fill(c, BLANCO)
                check(c, 220, y + 60, 34); text(c, n, 280, y + 74, 42, NEGRO, 1, True)
    elif t < tc:
        calendario(c, 170, 400, 150, 'MAR', (0.48, 0.38, 0.85))
        for k in range(3):
            x = 200 + k * 340
            silla(c, x, 1450, 280)
            tk = EV['lleno11'] - 0.2 + k * 0.12
            if t >= tk:
                with pushed(c, x, 1180, back(ap(t, tk, 0.3))):
                    persona(c, x, 1180, 190, CAMISAS[k + 2], [PIEL2, PIEL, PIEL3][k], [PELO_N, PELO][k % 2], k == 1, 1)
        if t >= EV['lleno11']:
            q = back(ap(t, EV['lleno11'], 0.4))
            with pushed(c, W / 2, 1650, q):
                rrect(c, W / 2 - 200, 1590, 400, 110, 55); fill(c, ROJO); text(c, 'LLENO', W / 2, 1668, 64, BLANCO, 1, True, 'c', black=True)
    else:
        p = ease(ap(t, tc, 0.4))
        with pushed(c, W / 2, 1300, lerp(0.92, 1, p), p):
            silla(c, 380, 1560, 330)
            persona(c, 380, 1250, 230, (0.85, 0.85, 0.88), PIEL2, PELO_N, False, 1)
            c.move_to(230, 1260); c.line_to(530, 1260); c.line_to(580, 1420); c.line_to(180, 1420); c.close_path(); fill(c, (0.92, 0.92, 0.95))
            persona(c, 740, 1560, 330, NEGRO, PIEL, PELO, True, 1)
            tijeras(c, 560, 1100, 110, (0.85, 0.87, 0.9), -0.8, 0.25 + 0.2 * abs(math.sin(t * 10)))
            rrect(c, 600, 1150, 80, 60, 25); fill(c, PIEL)
            # teléfono boca abajo en la mesa
            rrect(c, 820, 1640, 200, 40, 12); fill(c, (0.05, 0.05, 0.06))
        if t >= EV['chat11'] - 0.1:
            q = back(ap(t, EV['chat11'] - 0.1, 0.35))
            with pushed(c, 820, 520, q):
                rrect(c, 640, 450, 360, 140, 40); fill(c, BLANCO)
                text(c, 'chat', 820, 545, 58, GRIS, 1, True, 'c')
                c.set_line_width(12); c.set_source_rgb(*ROJO); c.move_to(670, 470); c.line_to(970, 570); c.stroke()

def e12(c, t, lt):
    p = back(ap(lt, 0, 0.5))
    portada(c, W / 2, 640, lerp(0.6, 0.92, p), cl(lt / 0.25))
    tc = EV['com12'] - 0.1
    if t >= tc:
        q = ease(ap(t, tc, 0.35)); y = 1020
        with pushed(c, W / 2, y + 50, 1, q):
            rrect(c, 120, y, 840, 104, 52); fill(c, BLANCO)
            circ(c, 180, y + 52, 26, (0.85, 0.85, 0.88))
            word = 'SUMIAGO'; n = int(cl((t - EV['sumi12'] + 0.25) / 0.5) * len(word))
            text(c, word[:n] if n else 'Añade un comentario…', 228, y + 66, 40 if n else 32, NEGRO if n else GRIS, 1, bool(n), black=bool(n))
            circ(c, 900, y + 52, 32, ROJO)
            c.move_to(890, y + 36); c.line_to(916, y + 52); c.line_to(890, y + 68); c.close_path(); fill(c, BLANCO)
    if t >= EV['muestro12'] - 0.1:
        q = back(ap(t, EV['muestro12'] - 0.1, 0.4)); y = 1170
        with pushed(c, W / 2, y + 140, q):
            rrect(c, 120, y, 840, 290, 34); fill(c, BLANCO)
            rrect(c, 160, y + 36, 64, 64, 14); fill(c, ROJO); text(c, 'S', 192, y + 82, 40, BLANCO, 1, True, 'c', black=True)
            text(c, 'Sumiago', 245, y + 64, 32, NEGRO, 1, True); text(c, 'Mensaje directo', 245, y + 96, 22, GRIS, 1, False)
            text(c, '¡Hola! Te enseño cómo quedaría', 160, y + 155, 32, NEGRO, 1, False)
            text(c, 'la portada de tu barbería', 160, y + 195, 32, NEGRO, 1, False)
            rrect(c, 160, y + 220, 370, 58, 29); fill(c, ROJO); text(c, 'Ver mi portada', 345, y + 259, 28, BLANCO, 1, True, 'c')
            rrect(c, 552, y + 220, 370, 58, 29); c.set_source_rgb(*ROJO); c.set_line_width(4); c.stroke()
            text(c, 'Otro negocio', 737, y + 259, 28, ROJO, 1, True, 'c')
    tl = EV['virtual12'] + 0.2
    if t >= tl:
        q = back(ap(t, tl, 0.45))
        with pushed(c, W / 2, 1640, q):
            rrect(c, W / 2 - 290, 1560, 580, 160, 80); fill(c, BLANCO)
            logo(c, W / 2, 1640, 480)

ESC = [e0, e1, e2, e3, e4, e5, e6, e7, e8, e9, e10, e11, e12]

if __name__ == '__main__':
    correr(ESC, fondo_escenario, subtitulos)
