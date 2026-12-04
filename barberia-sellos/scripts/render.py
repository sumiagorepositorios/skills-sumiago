"""Render del video "Tarjeta de sellos" (barbería, Día 83) en 1080x1920 a 30 fps, dibujado con cairo.
Uso (desde la carpeta de trabajo, donde están voice.wav y durs.json):
  python render.py test 2 10 20 ...      -> imágenes test_XX.jpg en esos segundos
  python render.py seg INI FIN salida.mp4  -> cuadros INI..FIN-1 en un mp4 sin sonido
  python render.py total                   -> número total de cuadros
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from motor import *
import motor as M

M.KEY.update({'barbería', 'cabezas', 'descuentos', 'tres', 'sellos', 'qr', 'sumiago', 'aviso', 'gratis', 'amigo', 'doble', 'clientes',
              'anuncios', 'cuatro', 'degradado', 'fade', 'cualquiera', 'silla', 'portada'})
M.MOSTRAR.update({'cuatro': '4', 'sumiago': 'SUMIAGO'})

def wallet(c, x, y, w, h, llenos, t, t_ultimo=None):
    c.rectangle(x, y, w, h); fill(c, (0.06, 0.06, 0.08))
    text(c, 'Wallet', x + 40, y + 130, 34, BLANCO, 1, True)
    tarjeta_sellos(c, x + 30, y + 330, w - 60, llenos, t=t, t_ultimo=t_ultimo)
    qr(c, x + w / 2 - 95, y + h - 300, 190, 11)

def portada_sellos(c, cx, cy, s=1.0, alpha=1.0, llenos=6):
    w, h = 700, 520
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
        tarjeta_sellos(c, x + 30, y + 290, 380, llenos)
        qr(c, x + 470, y + 300, 190, 5)

def e0(c, t, lt):
    s = 520; bl = 1.0 if (lt % 3.1) > 2.95 else 0.0
    p = ease(ap(lt, 0, 0.5))
    with pushed(c, W / 2, 1200, lerp(0.9, 1, p), p):
        cabeza_grande(c, W / 2, 1050, s, parpadeo=bl, mirar=(0.4, 0))
        maquina(c, W / 2 - 230, 960, 260, -0.45, math.sin(t * 90) * 3)

def multitud(c, t, t0, filas=4, cols=5, y0=1040, cara=1):
    for k in range(filas * cols):
        tk = t0 + k * 0.04
        if t < tk: continue
        i, j = k % cols, k // cols
        x = 150 + i * 195 + (95 if j % 2 else 0) * 0; y = y0 + j * 190
        with pushed(c, x, y, back(ap(t, tk, 0.3))):
            persona(c, x, y, 120, CAMISAS[k % 6], [PIEL, PIEL2, PIEL3][k % 3], [PELO, PELO_N][k % 2], k % 3 == 0, cara)

def e1(c, t, lt):
    multitud(c, t, L(1), 4, 5, 1000)
    p = back(ap(lt, 0, 0.4))
    with pushed(c, W / 2, 560, p):
        text(c, '-50%', W / 2, 620, 190, AMAR, 1, True, 'c', black=True)
    q = ease(ap(t, EV['desc1'] + 0.1, 0.3))
    if q > 0:
        c.set_line_width(24); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*ROJO)
        c.move_to(250, 600); c.line_to(250 + 580 * q, 600 - 120 * q); c.stroke()

def e2(c, t, lt):
    labs = [('1', ROSA), ('2', AMAR), ('3', MORADO)]
    for k, (n, col) in enumerate(labs):
        tk = EV['tres2'] + k * 0.18
        if t < tk: continue
        x = 210 + k * 330; y = 1000
        with pushed(c, x, y, back(ap(t, tk, 0.35))):
            rrect(c, x - 140, y - 150, 280, 300, 40); fill(c, (0.13, 0.15, 0.27))
            rrect(c, x - 140, y - 150, 280, 300, 40); c.set_source_rgb(*col); c.set_line_width(6); c.stroke()
            text(c, n, x, y + 55, 170, col, 1, True, 'c', black=True)

def e3(c, t, lt):
    numero(c, 1, ROSA, t, L(3))
    ll = 0 if t < EV['most3'] else 1
    telefono(c, W / 2 + 40, 1060, 440, 900, lambda c, x, y, w, h: wallet(c, x, y, w, h, ll, t, EV['most3']), True, ease(ap(lt, 0, 0.4)))
    if t >= EV['qr3'] - 0.1:
        q = back(ap(t, EV['qr3'] - 0.1, 0.4))
        with pushed(c, 190, 1150, q):
            rrect(c, 60, 980, 260, 340, 20); fill(c, BLANCO)
            qr(c, 100, 1010, 180, 11)
            text(c, 'Escanea y guarda', 190, 1240, 24, NEGRO, 1, True, 'c'); text(c, 'tu tarjeta', 190, 1272, 24, NEGRO, 1, True, 'c')
            rrect(c, 80, 1290, 220, 20, 10); fill(c, ROJO)
    if t >= EV['sumi3'] - 0.1:
        q = back(ap(t, EV['sumi3'] - 0.1, 0.4))
        with pushed(c, 860, 520, q):
            rrect(c, 700, 470, 320, 100, 24); fill(c, BLANCO); rrect(c, 700, 470, 320, 100, 24); c.set_source_rgb(*ROJO); c.set_line_width(5); c.stroke()
            logo(c, 860, 520, 270)
    if t >= EV['apps3'] - 0.1:
        q = back(ap(t, EV['apps3'] - 0.1, 0.4))
        with pushed(c, 880, 1500, q):
            rrect(c, 740, 1450, 280, 100, 50); fill(c, ROJO); text(c, 'Sin apps', 880, 1517, 44, BLANCO, 1, True, 'c', black=True)

def e4(c, t, lt):
    def scr(c, x, y, w, h):
        g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, 0.12, 0.2, 0.25); g.add_color_stop_rgb(1, 0.05, 0.25, 0.2)
        c.rectangle(x, y, w, h); c.set_source(g); c.fill()
        text(c, 'Martes, 2 de diciembre', x + w / 2, y + 140, 26, BLANCO, 0.85, True, 'c')
        text(c, '17:30', x + w / 2, y + 260, 120, BLANCO, 1, True, 'c')
        if t >= EV['aviso4'] - 0.1:
            q = back(ap(t, EV['aviso4'] - 0.1, 0.4))
            with pushed(c, x + w / 2, y + 380, q):
                rrect(c, x + 20, y + 320, w - 40, 150, 26); fill(c, BLANCO, 0.95)
                rrect(c, x + 40, y + 340, 50, 50, 12); fill(c, ROJO); text(c, 'S', x + 65, y + 375, 32, BLANCO, 1, True, 'c', black=True)
                text(c, 'BARBERÍA NORTE · ahora', x + 104, y + 372, 20, GRIS, 1, True)
                text(c, '¡Te falta 1 sello para', x + 40, y + 420, 28, NEGRO, 1, True)
                text(c, 'tu corte gratis!', x + 40, y + 454, 28, NEGRO, 1, True)
        if t >= EV['gratis4']:
            with pushed(c, x + w / 2, y + 620, back(ap(t, EV['gratis4'], 0.4))):
                tarjeta_sellos(c, x + 30, y + 520, w - 60, 9)
    telefono(c, W / 2, 1060, 440, 900, scr, True, 1, 1, math.sin(t * 50) * 0.01 if t > EV['aviso4'] else 0)

def e5(c, t, lt):
    numero(c, 2, AMAR, t, L(5))
    xa = 540 if t < EV['amigo5'] else lerp(540, 400, ease(ap(t, EV['amigo5'], 0.4)))
    persona(c, xa, 1500, 260, CAMISAS[0], PIEL, PELO, True, 1)
    if t >= EV['amigo5']:
        q = ease(ap(t, EV['amigo5'], 0.5))
        persona(c, lerp(1250, 690, q), 1500, 260, CAMISAS[1], PIEL3, PELO_N, True, 1)
    if t >= EV['doble5'] - 0.2:
        for k, x in enumerate((400, 690)):
            q = back(ap(t, EV['doble5'] - 0.2 + k * 0.1, 0.4))
            with pushed(c, x, 1000, q):
                circ(c, x, 1000, 60, VERDE); tijeras(c, x, 1000, 45, NEGRO, 0.8, 0.35)
                rrect(c, x + 30, 930, 70, 44, 22); fill(c, ROJO); text(c, 'x2', x + 65, 962, 28, BLANCO, 1, True, 'c', black=True)
        with pushed(c, 545, 1180, back(ap(t, EV['doble5'], 0.4))):
            circ(c, 545, 1180, 50, AMAR); text(c, '+', 545, 1200, 60, NEGRO, 1, True, 'c', black=True)

def e6(c, t, lt):
    niveles = [[540], [400, 680], [260, 450, 630, 820], [150, 300, 450, 600, 750, 900]]
    ys = [700, 960, 1220, 1480]; k = 0
    for n, (xs, y) in enumerate(zip(niveles, ys)):
        for x in xs:
            tk = L(6, 0.1) + k * 0.1; k += 1
            if t < tk: continue
            q = back(ap(t, tk, 0.3))
            if n > 0:
                px = niveles[n - 1][min(len(niveles[n - 1]) - 1, xs.index(x) // 2 if n < 3 else xs.index(x) * len(niveles[n - 1]) // len(xs))]
                c.move_to(px, ys[n - 1] - 40); c.line_to(x, y - 140); c.set_source_rgba(*VERDE, 0.6 * q); c.set_line_width(4); c.stroke()
            with pushed(c, x, y, q):
                persona(c, x, y, 110, CAMISAS[k % 6], [PIEL, PIEL2, PIEL3][k % 3], [PELO, PELO_N][k % 2], k % 2 == 0, 1)
                if n > 0: circ(c, x + 50, y - 190, 20, VERDE); text(c, '+1', x + 50, y - 182, 20, NEGRO, 1, True, 'c', black=True)
    if t >= EV['anuncios6'] - 0.1:
        q = ap(t, EV['anuncios6'] - 0.1, 0.6)
        with pushed(c, W / 2, 1700, back(min(1, q * 2))):
            rrect(c, 300, 1640, 480, 120, 20); fill(c, (0.4, 0.42, 0.48)); text(c, 'ANUNCIOS', W / 2, 1720, 54, (0.78, 0.79, 0.83), 1, True, 'c', black=True)
            if q > 0.35:
                r = ease((q - 0.35) / 0.2); c.set_line_width(14); c.set_source_rgb(*ROJO); c.set_line_cap(cairo.LINE_CAP_ROUND)
                c.move_to(310, 1650); c.line_to(310 + 460 * r, 1650 + 100 * r); c.stroke()

def e7(c, t, lt):
    numero(c, 3, MORADO, t, L(7))
    # semanas que pasan y el pelo que crece
    sem = 1 if t < EV['semanas7'] else min(4, 1 + int((t - EV['semanas7']) / 0.35) + 1)
    crece = cl((t - L(7)) / max(0.1, EV['degr7'] - L(7)))
    s = 500
    cabeza_grande(c, W / 2, 1100, s, pelo=PELO, mirar=(0, 0.3) if t < EV['solo7'] else (0.6, -0.6))
    c.move_to(W / 2 - s * 0.6, 1100 - s * 0.12)
    c.curve_to(W / 2 - s * 0.7, 1100 - s * (0.8 + 0.25 * crece), W / 2 + s * 0.7, 1100 - s * (0.8 + 0.25 * crece), W / 2 + s * 0.6, 1100 - s * 0.12)
    c.line_to(W / 2 + s * (0.5 + 0.1 * crece), 1100 + s * 0.1 * crece); c.line_to(W / 2 + s * 0.48, 1100 - s * 0.2)
    c.curve_to(W / 2 + s * 0.2, 1100 - s * 0.42, W / 2 - s * 0.2, 1100 - s * 0.32, W / 2 - s * 0.48, 1100 - s * 0.2)
    c.line_to(W / 2 - s * (0.5 + 0.1 * crece), 1100 + s * 0.1 * crece); c.close_path(); fill(c, PELO, crece)
    with pushed(c, 890, 690, back(ap(t, L(7, 0.1), 0.35))):
        rrect(c, 810, 600, 160, 180, 18); fill(c, BLANCO)
        c.save(); rrect(c, 810, 600, 160, 180, 18); c.clip(); c.rectangle(810, 600, 160, 46); fill(c, MORADO); c.restore()
        text(c, 'SEMANA', 890, 632, 22, BLANCO, 1, True, 'c'); text(c, str(sem), 890, 745, 96, MORADO, 1, True, 'c', black=True)
    if t >= EV['solo7']:
        notificacion(c, 110, 360, 860, 'BARBERÍA NORTE', '¿Repasamos ese fade?', ap(t, EV['solo7'], 0.4))

def e8(c, t, lt):
    meses = ['ENE', 'FEB', 'MAR', 'ABR', 'MAY', 'JUN']
    g = cairo.RadialGradient(W / 2, 1450, 20, W / 2, 1450, 420); g.add_color_stop_rgba(0, 1, 0.95, 0.8, 0.22); g.add_color_stop_rgba(1, 1, 0.95, 0.8, 0)
    c.set_source(g); c.paint()
    silla(c, W / 2, 1560, 400)
    per = 0.9; k = int(max(0, t - EV['dificil8']) / per) if t >= EV['dificil8'] else -1
    fase = ((t - EV['dificil8']) % per) / per if t >= EV['dificil8'] else 0
    on = t >= EV['dificil8'] and fase < 0.75
    if t < EV['dificil8'] or on:
        a = 1 if t < EV['dificil8'] else min(1, fase * 6, (0.75 - fase) * 6)
        persona(c, W / 2, 1200, 230, CAMISAS[2], PIEL3, PELO_N, True, 1, a)
    for i, m in enumerate(meses):
        x = 160 + i * 152; act = k >= i
        rrect(c, x - 62, 1740, 124, 64, 14); fill(c, VERDE if act else (0.3, 0.32, 0.4))
        text(c, m, x, 1784, 28, NEGRO if act else BLANCO, 1, True, 'c')

def e9(c, t, lt):
    p = back(ap(lt, 0, 0.5))
    portada_sellos(c, W / 2, 640, lerp(0.6, 0.92, p), cl(lt / 0.25))
    comentario_dm(c, 1000, t, EV['com9'] - 0.1, EV['sumi9'], EV['ense9'] - 0.1)
    tl = EV['virtual9'] + 0.2
    if t >= tl:
        with pushed(c, W / 2, 1640, back(ap(t, tl, 0.45))):
            rrect(c, W / 2 - 290, 1560, 580, 160, 80); fill(c, BLANCO); logo(c, W / 2, 1640, 480)

ESC = [e0, e1, e2, e3, e4, e5, e6, e7, e8, e9]

if __name__ == '__main__':
    correr(ESC, fondo_escenario, subtitulos)
