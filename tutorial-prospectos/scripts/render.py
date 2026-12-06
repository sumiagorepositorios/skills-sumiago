"""Render del tutorial "Cómo llegan tus prospectos a Mis Prospectos (CRM)" en 1080x1920 a 30 fps, dibujado con cairo.
Pantallas que imitan Sumiago (Mis Landing Page, Landing VSL con formulario, tablero de Mis Prospectos, aviso de Telegram,
Tunnels, WhatsApp, nota y "Para hoy") sobre un fondo oscuro con luz roja. Subtítulos arriba, palabra por palabra.
Uso (desde la carpeta de trabajo, donde están voice.wav y durs.json):
  python render.py test 2 10 20 ...      -> imágenes test_XX.jpg en esos segundos
  python render.py seg INI FIN salida.mp4  -> cuadros INI..FIN-1 en un mp4 sin sonido
  python render.py total                   -> número total de cuadros
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from motor import *
import motor as M

M.KEY.update({'crm', 'landing', 'vsl', 'usuario', 'whatsapp', 'video', 'formulario', 'nuevo', 'telegram', 'tunnels', 'nombre',
              'contactado', 'interesado', 'menú', 'registrado', 'activó', 'nota', 'hoy', 'respuesta'})
ROJO2 = (0.62, 0.02, 0.02); OSC = (0.11, 0.11, 0.13); OSC2 = (0.17, 0.17, 0.2); GRIS2 = (0.42, 0.43, 0.47)
FONDO_APP = (0.93, 0.93, 0.95); COL_BG = (0.88, 0.88, 0.9); TXT2 = (0.45, 0.46, 0.5); VERDE_W = (0.15, 0.68, 0.38); AZUL_T = (0.16, 0.6, 0.87)

# ---------------- subtítulos (palabra a palabra, la clave en recuadro rojo) ----------------
def subs_ref(c, t, y=250, size=52, ancho=920):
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

def fondo(c, t, i):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.06, 0.06, 0.07); g.add_color_stop_rgb(1, 0.1, 0.07, 0.08)
    c.set_source(g); c.paint()
    c.set_source_rgba(1, 1, 1, 0.03); c.set_line_width(1)
    for k in range(0, W, 60): c.move_to(k, 0); c.line_to(k, H); c.stroke()
    for k in range(0, H, 60): c.move_to(0, k); c.line_to(W, k); c.stroke()
    y = 1100 + 40 * math.sin(t * 0.4)
    g = cairo.RadialGradient(540, y, 20, 540, y, 850); g.add_color_stop_rgba(0, 0.75, 0.04, 0.02, 0.4); g.add_color_stop_rgba(1, 0.75, 0.04, 0.02, 0)
    c.set_source(g); c.paint()

# ---------------- piezas de interfaz ----------------
def sombra(c, x, y, w, h, r, a=0.45):
    for k in range(4): rrect(c, x - k * 4, y + 12 - k * 2, w + k * 8, h + k * 6, r + k * 4); fill(c, (0, 0, 0), a / 4)

def panel(c, x, y, w, h, r=26, col=BLANCO):
    sombra(c, x, y, w, h, r); rrect(c, x, y, w, h, r); fill(c, col)

def cursor(c, x, y, s=1.0, click=0.0):
    with pushed(c, x, y, s * (1 - 0.15 * math.sin(cl(click) * math.pi))):
        c.move_to(x, y); c.line_to(x, y + 56); c.line_to(x + 14, y + 42); c.line_to(x + 26, y + 66); c.line_to(x + 36, y + 61); c.line_to(x + 24, y + 38); c.line_to(x + 42, y + 38); c.close_path()
        c.set_source_rgb(*BLANCO); c.fill_preserve(); c.set_source_rgb(*NEGRO); c.set_line_width(3); c.stroke()
    if 0 < click < 1:
        c.arc(x, y, 20 + 50 * click, 0, 2 * math.pi); c.set_source_rgba(*ROJO, 1 - click); c.set_line_width(5); c.stroke()

def dedo(c, x, y, click=0.0):
    """toque con el dedo (celular)"""
    if 0 < click < 1:
        c.arc(x, y, 18 + 46 * click, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.8 * (1 - click)); c.set_line_width(5); c.stroke()
    s = 1 - 0.12 * math.sin(cl(click) * math.pi)
    with pushed(c, x, y, s):
        rrect(c, x - 24, y + 6, 48, 120, 24); fill(c, PIEL)
        rrect(c, x - 24, y + 6, 48, 40, 20); fill(c, (0.95, 0.85, 0.8))
        rrect(c, x - 34, y + 80, 68, 140, 30); fill(c, PIEL)

def ic_wa(c, x, y, r, col=BLANCO):
    c.new_sub_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*col); c.set_line_width(r * 0.18); c.stroke()
    c.move_to(x - r * 0.75, y + r * 0.6); c.line_to(x - r * 1.0, y + r * 1.05); c.line_to(x - r * 0.4, y + r * 0.88); c.close_path(); fill(c, col)
    c.save(); c.translate(x, y); c.rotate(0.7); rrect(c, -r * 0.18, -r * 0.48, r * 0.36, r * 0.96, r * 0.15); fill(c, col); c.restore()

def ic_reloj(c, x, y, r, col):
    c.new_sub_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*col); c.set_line_width(r * 0.2); c.stroke()
    c.move_to(x, y - r * 0.55); c.line_to(x, y); c.line_to(x + r * 0.45, y + r * 0.25); c.stroke()

def ic_lapiz(c, x, y, s, col):
    c.save(); c.translate(x, y); c.rotate(0.78); rrect(c, -s * 0.18, -s * 0.7, s * 0.36, s * 1.2, s * 0.06); fill(c, col)
    c.move_to(-s * 0.18, s * 0.5); c.line_to(0, s * 0.8); c.line_to(s * 0.18, s * 0.5); c.close_path(); fill(c, col); c.restore()

def ic_avion(c, x, y, s, col=BLANCO):
    c.move_to(x - s, y - s * 0.05); c.line_to(x + s, y - s * 0.75); c.line_to(x + s * 0.55, y + s * 0.8); c.line_to(x - s * 0.05, y + s * 0.3); c.close_path(); fill(c, col)
    c.move_to(x - s * 0.05, y + s * 0.3); c.line_to(x + s * 0.05, y + s * 0.8); c.line_to(x + s * 0.25, y + s * 0.45); c.close_path(); fill(c, (0.8, 0.9, 1))

def ic_embudo(c, x, y, s, col=BLANCO):
    c.move_to(x - s, y - s * 0.8); c.line_to(x + s, y - s * 0.8); c.line_to(x + s * 0.2, y + s * 0.1); c.line_to(x + s * 0.2, y + s * 0.8); c.line_to(x - s * 0.2, y + s * 0.6); c.line_to(x - s * 0.2, y + s * 0.1); c.close_path(); fill(c, col)

def tarjeta_pr(c, x, y, w, nombre, origen, nota=None, seg=None, etapa='Nuevo', hoy=False, s=1.0, a=1.0, rot=0.0, marca=None, t=0, tap_wa=None, tap_sel=None, red='Otro'):
    """tarjeta de Mis Prospectos. marca: 'origen' | 'nota' | 'seg' | 'wa' | 'nota_btn' | 'sel' resalta esa parte"""
    h = 230 + (78 if nota else 0) + (44 if seg else 0)
    with pushed(c, x + w / 2, y + h / 2, s, a, rot):
        sombra(c, x, y, w, h, 18, 0.25); rrect(c, x, y, w, h, 18); fill(c, BLANCO)
        c.save(); rrect(c, x - 30, y - 30, w + 60, h + 60, 18); c.clip()
        fs = 1.0 if w >= 450 else 0.8
        if hoy: rrect(c, x, y, w, h, 18); c.set_source_rgb(*ROJO); c.set_line_width(4); c.stroke()
        text(c, nombre, x + 24, y + 52, 36, NEGRO, 1, True, black=True)
        yy = y + 92
        ow = text(c, origen + ' · ' + red, x + 24, yy, 24, TXT2, 1, False)
        if marca == 'origen':
            rrect(c, x + 14, yy - 28, ow + 20, 40, 8); c.set_source_rgb(*ROJO); c.set_line_width(4); c.stroke()
        yy += 20
        if nota:
            rrect(c, x + 20, yy, w - 40, 66, 10); fill(c, (0.96, 0.96, 0.97))
            c.save(); rrect(c, x + 20, yy, w - 40, 66, 10); c.clip()
            text(c, nota[0], x + 34, yy + 28, 21 * fs, (0.3, 0.3, 0.33), 1, False); text(c, nota[1], x + 34, yy + 54, 21 * fs, (0.3, 0.3, 0.33), 1, False); c.restore()
            if marca == 'nota': rrect(c, x + 14, yy - 6, w - 28, 78, 12); c.set_source_rgb(*ROJO); c.set_line_width(4); c.stroke()
            yy += 78
        if seg:
            ic_reloj(c, x + 38, yy + 16, 11, ROJO); sw = text(c, 'Seguimiento: ' + seg, x + 58, yy + 25, 24, ROJO, 1, True)
            if marca == 'seg': rrect(c, x + 16, yy - 8, sw + 56, 46, 10); c.set_source_rgb(*ROJO); c.set_line_width(4); c.stroke()
            yy += 44
        by = yy + 6
        sc = 1 + (0.15 * math.sin(cl((t - tap_wa) / 0.3) * math.pi) if tap_wa is not None and t >= tap_wa else 0)
        with pushed(c, x + 58, by + 30, sc):
            rrect(c, x + 24, by, 68, 60, 12); fill(c, NEGRO); ic_wa(c, x + 58, by + 30, 14)
        if marca == 'wa': rrect(c, x + 16, by - 8, 84, 76, 14); c.set_source_rgb(*ROJO); c.set_line_width(4); c.stroke()
        rrect(c, x + 104, by, 120, 60, 12); c.set_source_rgb(0.85, 0.85, 0.88); c.set_line_width(2); c.stroke()
        ic_lapiz(c, x + 130, by + 30, 18, NEGRO); text(c, 'Nota', x + 150, by + 39, 24, NEGRO, 1, True, black=True)
        if marca == 'nota_btn': rrect(c, x + 96, by - 8, 136, 76, 14); c.set_source_rgb(*ROJO); c.set_line_width(4); c.stroke()
        sy = by + 74
        rrect(c, x + 24, sy, min(w - 48, 260), 56, 12); c.set_source_rgb(0.85, 0.85, 0.88); c.set_line_width(2); c.stroke()
        text(c, etapa, x + 44, sy + 37, 24, NEGRO, 1, True, black=True)
        ax = x + 24 + min(w - 48, 260) - 30
        c.move_to(ax - 9, sy + 24); c.line_to(ax, sy + 33); c.line_to(ax + 9, sy + 24); c.set_source_rgb(*NEGRO); c.set_line_width(3); c.stroke()
        if marca == 'sel': rrect(c, x + 16, sy - 8, min(w - 48, 260) + 16, 72, 14); c.set_source_rgb(*ROJO); c.set_line_width(4); c.stroke()
        c.restore()
    return h

def columna(c, x, y, w, h, titulo, n, negro=False, a=1.0, vacia=True, brillo=0.0):
    with pushed(c, x, y, 1, a):
        rrect(c, x, y, w, h, 20); fill(c, NEGRO if negro else COL_BG)
        if brillo > 0: rrect(c, x, y, w, h, 20); c.set_source_rgba(*ROJO, brillo); c.set_line_width(5); c.stroke()
        text(c, titulo, x + 20, y + 44, 24, BLANCO if negro else NEGRO, 1, True, black=True)
        font(c, 22, True, True); nw = max(36, tw(c, str(n)) + 22)
        rrect(c, x + w - 20 - nw, y + 22, nw, 34, 17); fill(c, ROJO if negro else NEGRO)
        text(c, str(n), x + w - 20 - nw / 2, y + 47, 22, BLANCO, 1, True, 'c', black=True)
        if vacia and n == 0: text(c, 'Sin prospectos aquí', x + w / 2, y + 110, 22, TXT2 if not negro else GRIS, 1, False, 'c')

def telefono_marco(c, cx, cy, w, h, dibuja, s=1.0, a=1.0, rot=0.0):
    with pushed(c, cx, cy, s, a, rot):
        x, y = cx - w / 2, cy - h / 2
        sombra(c, x - 14, y - 14, w + 28, h + 28, 70)
        rrect(c, x - 14, y - 14, w + 28, h + 28, 70); fill(c, (0.04, 0.04, 0.05))
        rrect(c, x - 14, y - 14, w + 28, h + 28, 70); c.set_source_rgb(0.3, 0.3, 0.34); c.set_line_width(3); c.stroke()
        c.save(); rrect(c, x, y, w, h, 58); c.clip(); dibuja(c, x, y, w, h); c.restore()
        rrect(c, cx - w * 0.15, y + 14, w * 0.3, 32, 16); fill(c, (0.04, 0.04, 0.05))

def escribir(txt, t, t0, dur):
    n = int(cl((t - t0) / dur) * len(txt)); return txt[:n]

# ---------------- datos ----------------
NOMBRE = 'María Pérez'; CORREO = 'maria@correo.com'; WA = '+57 300 123 4567'
NOTA_VSL = ('Dejó sus datos en tu Landing VSL.', 'Correo: maria@correo.com')

# ---------------- escenas ----------------
def e0(c, t, lt):
    p = back(ap(lt, 0.05, 0.5))
    with pushed(c, 540, 560, p):
        text(c, '¿Cómo llegan tus', 540, 520, 76, BLANCO, 1, True, 'c', black=True)
        rrect(c, 120, 560, 840, 130, 18); fill(c, ROJO)
        text(c, 'PROSPECTOS', 540, 655, 100, BLANCO, 1, True, 'c', black=True)
        text(c, 'a tu CRM?', 540, 790, 76, BLANCO, 1, True, 'c', black=True)
    # mini tablero con tarjetas que caen
    q = ease(ap(lt, 0.4, 0.6))
    with pushed(c, 540, 1300, lerp(0.8, 1, q), q):
        for k, (tt, n) in enumerate((('NUEVO', 3), ('CONTACTADO', 1), ('INTERESADO', 1))):
            columna(c, 90 + k * 310, 960, 290, 760, tt, 0, vacia=False)
        for k in range(5):
            col = [0, 0, 0, 1, 2][k]; fila = [0, 1, 2, 0, 0][k]
            tk = 0.8 + k * 0.45
            if lt < tk: continue
            d = ease(ap(lt, tk, 0.45))
            x = 104 + col * 310; y = lerp(1040 + fila * 210 - 160, 1040 + fila * 210, d)
            rrect(c, x, y, 262, 190, 14); fill(c, BLANCO, d)
            rrect(c, x + 18, y + 26, 160, 22, 8); fill(c, (0.2, 0.2, 0.22)); rrect(c, x + 18, y + 64, 200, 14, 7); fill(c, (0.8, 0.8, 0.84))
            rrect(c, x + 18, y + 110, 52, 46, 10); fill(c, NEGRO); ic_wa(c, x + 44, y + 133, 10)
            rrect(c, x + 80, y + 110, 90, 46, 10); c.set_source_rgb(0.85, 0.85, 0.88); c.set_line_width(2); c.stroke()
    if t >= EV['minuto0'] - 0.2:
        p = back(ap(t, EV['minuto0'] - 0.2, 0.4))
        with pushed(c, 860, 900, p, 1, 0.12):
            circ(c, 860, 900, 92, BLANCO); ic_reloj(c, 860, 880, 34, ROJO); text(c, '1 min', 860, 955, 30, NEGRO, 1, True, 'c', black=True)

LANDS = ['Página principal', 'Landing Page 1', 'Landing Marketplace', 'Landing Clasificados', 'Landing VSL (video + regalo)']
def e1(c, t, lt):
    p = back(ap(lt, 0, 0.45))
    with pushed(c, 540, 1060, p):
        panel(c, 60, 470, 960, 1180, 30, FONDO_APP)
        c.save(); rrect(c, 60, 470, 960, 1180, 30); c.clip(); c.rectangle(60, 470, 250, 1180); fill(c, NEGRO); c.restore()
        rrect(c, 85, 500, 200, 80, 18); fill(c, BLANCO); logo(c, 185, 540, 180)
        for k, (txt, on) in enumerate((('Dashboard', t >= EV['dash1'] - 0.2), ('Tareas', False), ('Academia', False), ('Mi Red', False))):
            yy = 610 + k * 84
            rrect(c, 78, yy, 214, 64, 14); fill(c, ROJO if on else (0.12, 0.12, 0.14))
            text(c, txt, 100, yy + 41, 24, BLANCO, 1, True, black=True)
        # contenido: Mis Landing Page
        q = ease(ap(t, EV['landing1'] - 0.3, 0.4))
        if q > 0:
            with pushed(c, 660, 900, 1, q):
                text(c, 'Mis Landing Page', 340, 560, 42, NEGRO, 1, True, black=True)
                for k, nm in enumerate(LANDS):
                    yy = 600 + k * 150; vsl = k == 4
                    on = vsl and t >= EV['landing1'] + 0.3
                    rrect(c, 340, yy, 650, 130, 18); fill(c, BLANCO)
                    if on: rrect(c, 340, yy, 650, 130, 18); c.set_source_rgb(*ROJO); c.set_line_width(5); c.stroke()
                    text(c, nm, 366, yy + 52, 27, NEGRO, 1, True, black=True)
                    text(c, 'sumiago.com/...?ref=tuusuario', 366, yy + 96, 22, TXT2, 1, False)
                    copied = vsl and t >= EV['copia1']
                    rrect(c, 840, yy + 36, 130, 58, 14); fill(c, (0.15, 0.68, 0.38) if copied else ROJO)
                    text(c, '¡Listo!' if copied else 'Copiar', 905, yy + 74, 24, BLANCO, 1, True, 'c', black=True)
        if t >= EV['copia1'] - 0.9:
            q = inout(ap(t, EV['copia1'] - 0.9, 0.8))
            cursor(c, lerp(700, 905, q), lerp(1500, 1260, q), 1.1, cl((t - EV['copia1']) / 0.4))
    if t >= EV['copia1'] + 0.1:
        p = back(ap(t, EV['copia1'] + 0.1, 0.4))
        with pushed(c, 540, 1760, p):
            rrect(c, 70, 1700, 940, 120, 60); fill(c, NEGRO); rrect(c, 70, 1700, 940, 120, 60); c.set_source_rgb(*ROJO); c.set_line_width(4); c.stroke()
            x = 120; x += text(c, 'sumiago.com/vsl.php?ref=', x, 1776, 38, BLANCO, 1, True)
            u = t >= EV['usuario1'] - 0.1
            w = text(c, 'tuusuario', x + 8, 1776, 38, ROJO if u else BLANCO, 1, True, black=True)
            if u: c.move_to(x + 8, 1790); c.line_to(x + 8 + w * ease(ap(t, EV['usuario1'] - 0.1, 0.3)), 1790); c.set_source_rgb(*ROJO); c.set_line_width(5); c.stroke()

def pill_enlace(c, cx, cy, s=1.0):
    with pushed(c, cx, cy, s):
        rrect(c, cx - 400, cy - 56, 800, 112, 56); fill(c, BLANCO)
        circ(c, cx - 330, cy, 36, ROJO); c.set_source_rgb(*BLANCO); c.set_line_width(6)
        for dx in (-9, 9): rrect(c, cx - 330 + dx - 15, cy - 11, 30, 22, 11); c.stroke()
        text(c, 'sumiago.com/vsl.php?ref=tuusuario', cx + 30, cy + 13, 34, NEGRO, 1, True, 'c', black=True)

def e2(c, t, lt):
    pill_enlace(c, 540, 620, back(ap(lt, 0, 0.4)))
    ITEMS = [('redes2', 'Redes', 240), ('estados2', 'Estados', 540), ('whats2', 'WhatsApp', 840)]
    for k, (e, txt, x) in enumerate(ITEMS):
        tk = EV[e] - 0.25
        if t < tk: continue
        q = ease(ap(t, tk, 0.4)); y = 1200
        c.move_to(540, 676); c.curve_to(540, 900, x, 900, lerp(540, x, q), lerp(676, y - 150, q)); c.set_source_rgba(*ROJO, 0.9); c.set_line_width(6); c.set_dash([16, 12], -t * 60); c.stroke(); c.set_dash([])
        p = back(ap(t, tk + 0.2, 0.4))
        with pushed(c, x, y, p):
            rrect(c, x - 130, y - 130, 260, 300, 40); fill(c, (0.13, 0.13, 0.15)); rrect(c, x - 130, y - 130, 260, 300, 40); c.set_source_rgb(*ROJO); c.set_line_width(3); c.stroke()
            if k == 0:
                for j, (dx, dy) in enumerate(((-40, -20), (40, -50), (40, 20))): circ(c, x + dx, y + dy, 24, BLANCO)
                c.move_to(x - 40, y - 20); c.line_to(x + 40, y - 50); c.move_to(x - 40, y - 20); c.line_to(x + 40, y + 20); c.set_source_rgb(*BLANCO); c.set_line_width(7); c.stroke()
            elif k == 1:
                c.arc(x, y - 15, 62, 0, 2 * math.pi); c.set_source_rgb(*ROJO); c.set_line_width(9); c.set_dash([30, 10]); c.stroke(); c.set_dash([])
                circ(c, x, y - 15, 48, (0.3, 0.3, 0.34)); circ(c, x, y - 30, 18, PIEL); c.arc(x, y + 22, 30, math.pi, 2 * math.pi); fill(c, PIEL)
            else:
                circ(c, x, y - 15, 62, VERDE_W); ic_wa(c, x, y - 15, 30)
            text(c, txt, x, y + 130, 36, BLANCO, 1, True, 'c', black=True)

def pantalla_vsl(c, x, y, w, h, t, prog=0.0, form=0.0, campos=('', '', ''), boton=None):
    c.rectangle(x, y, w, h); fill(c, (0.05, 0.05, 0.06))
    g = cairo.RadialGradient(x + w / 2, y + h * 0.45, 10, x + w / 2, y + h * 0.45, w); g.add_color_stop_rgba(0, 0.6, 0.03, 0.02, 0.5); g.add_color_stop_rgba(1, 0.6, 0.03, 0.02, 0)
    c.rectangle(x, y, w, h); c.set_source(g); c.fill()
    cx = x + w / 2
    circ(c, cx - 150, y + 108, 12, ROJO); text(c, 'MIRA EL VIDEO COMPLETO', cx + 14, y + 118, 26, BLANCO, 1, True, 'c', black=True)
    text(c, 'POTENCIALIZA', cx, y + 220, 58, BLANCO, 1, True, 'c', black=True)
    text(c, 'TU NEGOCIO', cx, y + 280, 58, ROJO, 1, True, 'c', black=True)
    vx, vy, vw, vh = x + 30, y + 330, w - 60, (w - 60) * 9 / 16
    rrect(c, vx, vy, vw, vh, 22); fill(c, (0.12, 0.12, 0.14))
    c.save(); rrect(c, vx, vy, vw, vh, 22); c.clip()
    for k in range(3):
        bx = vx + 60 + k * 170; rrect(c, bx, vy + 90, 130, 150, 10); fill(c, ROJO if k == 0 else (0.25, 0.25, 0.28))
        c.rectangle(bx - 10, vy + 70, 150, 30); fill(c, BLANCO if k == 0 else (0.3, 0.3, 0.33))
    c.rectangle(vx, vy + vh - 12, vw * prog, 12); fill(c, ROJO); c.restore()
    if prog <= 0.02:
        circ(c, cx, vy + vh / 2, 54, ROJO); c.move_to(cx - 16, vy + vh / 2 - 26); c.line_to(cx + 28, vy + vh / 2); c.line_to(cx - 16, vy + vh / 2 + 26); c.close_path(); fill(c, BLANCO)
    if form > 0:
        fy = lerp(y + h, y + 150, ease(form))
        rrect(c, x + 24, fy, w - 48, h, 30); fill(c, BLANCO)
        text(c, '¡Espera!', cx, fy + 70, 40, ROJO, 1, True, 'c', black=True)
        text(c, 'Te tenemos un regalo', cx, fy + 122, 40, NEGRO, 1, True, 'c', black=True)
        for k, (lab, val) in enumerate(zip(('Tu nombre', 'Tu correo', 'Tu WhatsApp (con código de país)'), campos)):
            yy = fy + 170 + k * 150
            text(c, lab, x + 60, yy + 30, 24, (0.3, 0.3, 0.33), 1, True)
            rrect(c, x + 56, yy + 46, w - 112, 76, 14); c.set_source_rgb(0.82, 0.82, 0.86); c.set_line_width(3); c.stroke()
            if val: text(c, val, x + 80, yy + 96, 30, NEGRO, 1, False)
            if val and (int(t * 2.5) % 2 == 0) and len([v for v in campos if v]) == k + 1: c.rectangle(x + 82 + tw(c, val), yy + 66, 3, 38); fill(c, NEGRO)
        by = fy + 640; pr = boton is not None and t >= boton
        with pushed(c, cx, by + 40, 1 - 0.06 * math.sin(cl((t - boton) / 0.3) * math.pi) if pr else 1):
            rrect(c, x + 56, by, w - 112, 84, 18); fill(c, ROJO2 if pr else ROJO)
            text(c, 'Quiero mi día gratis', cx, by + 54, 34, BLANCO, 1, True, 'c', black=True)

def e3(c, t, lt):
    prog = cl((t - EV['video3']) / max(0.6, durs[3] - (EV['video3'] - T.starts[3]) - 0.1)) if t >= EV['video3'] - 0.1 else 0
    telefono_marco(c, 540, 1180, 640, 1300, lambda c, x, y, w, h: pantalla_vsl(c, x, y, w, h, t, prog), back(ap(lt, 0, 0.45)))
    if EV['abre3'] - 0.6 <= t < EV['video3'] + 0.3:
        dedo(c, 540, 1000, cl((t - EV['abre3'] + 0.1) / 0.4))

def e4(c, t, lt):
    tf = EV['formulario4'] - 0.4
    campos = (escribir(NOMBRE, t, EV['nombre4'] - 0.15, 0.5), escribir(CORREO, t, EV['correo4'] - 0.15, 0.6), escribir(WA, t, EV['whats4'] - 0.15, 0.6))
    boton = T.starts[5] - 0.45
    telefono_marco(c, 540, 1180, 640, 1300, lambda c, x, y, w, h: pantalla_vsl(c, x, y, w, h, t, 1.0, ap(t, tf, 0.5), campos, boton))
    if t >= boton - 0.3: dedo(c, 540, 1180 - 650 + 250 + 640 + 40, cl((t - boton) / 0.4))

def tablero3(c, t, nombres=('NUEVO', 'CONTACTADO', 'INTERESADO'), cuentas=(0, 0, 0), y=520, h=1300, brillo=(0, 0, 0)):
    for k in range(3): columna(c, 30 + k * 345, y, 330, h, nombres[k], cuentas[k], brillo=brillo[k])

def e5(c, t, lt):
    llega = EV['cae5'] - 0.2; d = ease(ap(t, llega, 0.55))
    zoom = ease(ap(t, EV['etiqueta5'] - 0.5, 0.5))
    with pushed(c, 540, 1100, lerp(1, 0.92, zoom), 1 - 0.8 * zoom):
        tablero3(c, t, cuentas=(1 if d >= 1 else 0, 0, 0), brillo=(0.9 * (1 - abs(1 - 2 * cl((t - EV['nuevo5'] + 0.3) / 0.8))), 0, 0))
        if t >= llega:
            tarjeta_pr(c, 42, lerp(-200, 600, d), 306, NOMBRE, 'Landing VSL', NOTA_VSL, 'hoy', 'Nuevo', True, 1, 1, (1 - d) * -0.3)
    if zoom > 0:
        mk = 'origen' if t < EV['correo5'] - 0.1 else 'nota' if t < EV['hoy5'] - 0.1 else 'seg'
        tarjeta_pr(c, 120, 700, 840, NOMBRE, 'Landing VSL', NOTA_VSL, 'hoy', 'Nuevo', True, lerp(0.5, 1, back(zoom)), zoom, 0, mk)
        with pushed(c, 540, 1380, zoom):
            rrect(c, 330, 1340, 420, 84, 42); fill(c, BLANCO); text(c, 'Columna NUEVO', 540, 1395, 36, NEGRO, 1, True, 'c', black=True)
    if t < llega + 0.5:
        q = ease(ap(t, T.starts[5], 0.4))
        telefono_marco(c, 540, lerp(1180, 2600, q), 640, 1300, lambda c, x, y, w, h: pantalla_vsl(c, x, y, w, h, t, 1.0, 1.0, (NOMBRE, CORREO, WA)), 1, 1 - q)

def e6(c, t, lt):
    def pant(c, x, y, w, h):
        g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, 0.15, 0.1, 0.14); g.add_color_stop_rgb(1, 0.35, 0.08, 0.08)
        c.rectangle(x, y, w, h); c.set_source(g); c.fill()
        text(c, '9:41', x + w / 2, y + 260, 150, BLANCO, 1, False, 'c')
        text(c, 'sábado, 5 de diciembre', x + w / 2, y + 320, 30, BLANCO, 0.85, False, 'c')
        if t >= EV['aviso6'] - 0.5 or t >= EV['telegram6'] + 0.2:
            p = back(ap(t, min(EV['aviso6'] - 0.5, EV['telegram6'] + 0.2), 0.45)); ny = y + 420
            with pushed(c, x + w / 2, ny + 130, p, cl(p * 2)):
                rrect(c, x + 24, ny, w - 48, 270, 30); fill(c, BLANCO, 0.96)
                circ(c, x + 80, ny + 60, 32, AZUL_T); ic_avion(c, x + 78, ny + 62, 16)
                text(c, 'Telegram · ahora', x + 128, ny + 70, 24, TXT2, 1, True)
                text(c, '¡Nuevo prospecto desde', x + 50, ny + 130, 30, NEGRO, 1, True, black=True)
                text(c, 'tu Landing VSL!', x + 50, ny + 168, 30, NEGRO, 1, True, black=True)
                text(c, NOMBRE + ' · ' + WA, x + 50, ny + 210, 24, (0.3, 0.3, 0.33), 1, False)
                text(c, 'Ya está en Mis Prospectos.', x + 50, ny + 246, 24, (0.3, 0.3, 0.33), 1, False)
    vib = 6 * math.sin(t * 60) * (1 - cl((t - EV['aviso6'] + 0.5) / 0.6)) if t >= EV['aviso6'] - 0.5 else 0
    telefono_marco(c, 540 + vib, 1180, 640, 1300, pant, back(ap(lt, 0, 0.45)))

def e7(c, t, lt):
    # página de túnel con formulario -> tarjeta "Tunnels" en Nuevo
    p = back(ap(lt, 0, 0.4))
    with pushed(c, 300, 820, p):
        panel(c, 60, 470, 480, 640, 26)
        c.save(); rrect(c, 60, 470, 480, 640, 26); c.clip(); c.rectangle(60, 470, 480, 80); fill(c, ROJO); c.restore()
        ic_embudo(c, 110, 510, 22); text(c, 'Mi túnel', 150, 522, 32, BLANCO, 1, True, black=True)
        text(c, 'Recibe la guía gratis', 90, 610, 32, NEGRO, 1, True, black=True)
        for k, v in enumerate(('Carlos Ruiz', 'carlos@correo.com', '+58 412 765 4321')):
            yy = 650 + k * 100; rrect(c, 90, yy, 420, 76, 12); c.set_source_rgb(0.82, 0.82, 0.86); c.set_line_width(3); c.stroke()
            text(c, escribir(v, t, T.starts[7] + 0.2 + k * 0.4, 0.4), 110, yy + 49, 28, NEGRO, 1, False)
        pr = t >= EV['tunnels7'] - 0.3
        rrect(c, 90, 960, 420, 84, 16); fill(c, ROJO2 if pr else ROJO); text(c, 'Enviar', 300, 1014, 34, BLANCO, 1, True, 'c', black=True)
    columna(c, 600, 470, 430, 1100, 'NUEVO', 1 + (1 if t >= EV['tunnels7'] else 0), vacia=False)
    tarjeta_pr(c, 615, 960 if t >= EV['tunnels7'] else 560, 400, NOMBRE, 'Landing VSL', None, 'hoy', 'Nuevo', True, 0.9)
    if t >= EV['tunnels7'] - 0.3:
        d = ease(ap(t, EV['tunnels7'] - 0.3, 0.5))
        tarjeta_pr(c, lerp(150, 615, d), lerp(1100, 560, d), 400, 'Carlos Ruiz', 'Tunnels', None, 'hoy', 'Nuevo', True, lerp(0.6, 0.9, d), 1, (1 - d) * 0.3,
                   marca='origen' if d >= 1 else None)
    if t >= EV['tunnels7'] - 0.3 and t < EV['tunnels7'] + 0.2:
        c.move_to(540, 1000); c.line_to(600, 900); c.set_source_rgba(*ROJO, 1); c.set_line_width(6); c.stroke()

def e8(c, t, lt):
    tap = EV['toca8'] + 0.35; chat = ease(ap(t, EV['mensaje8'] - 0.3, 0.45))
    with pushed(c, 540, 900, lerp(1.0, 0.0, 0) , 1 - chat * 0.0):
        tarjeta_pr(c, 190, lerp(620, 420, chat), 700, NOMBRE, 'Landing VSL', NOTA_VSL, 'hoy', 'Nuevo', True, 1, 1 - 0.5 * chat, 0, 'wa' if t < tap + 0.4 else None, t, tap)
    if EV['toca8'] - 0.4 <= t < tap + 0.5: dedo(c, 248, 620 + 230 + 78 + 44 + 6 + 30, cl((t - tap) / 0.4))
    if chat > 0:
        y0 = lerp(1950, 900, chat)
        panel(c, 90, y0, 900, 900, 30, (0.93, 0.9, 0.86))
        c.save(); rrect(c, 90, y0, 900, 900, 30); c.clip(); c.rectangle(90, y0, 900, 130); fill(c, (0.07, 0.37, 0.33)); c.restore()
        circ(c, 170, y0 + 65, 40, (0.8, 0.8, 0.84)); text(c, NOMBRE, 230, y0 + 60, 34, BLANCO, 1, True, black=True); text(c, 'WhatsApp', 230, y0 + 98, 24, BLANCO, 0.8, False)
        msg = ['Hola María, soy Ana de Sumiago.', '¿Cómo estás? Te escribo para', 'seguir conversando sobre Sumiago.']
        by = y0 + 190
        rrect(c, 300, by, 650, 210, 22); fill(c, (0.85, 0.97, 0.78))
        for k, l in enumerate(msg):
            xx = 330; yy = by + 60 + k * 50
            if k == 0 and t >= EV['nombre8'] - 0.15:
                w0 = text(c, 'Hola ', xx, yy, 30, NEGRO, 1, False)
                ww = tw(c, 'María')
                rrect(c, xx + w0 - 6, yy - 32, ww + 12, 42, 8); fill(c, ROJO, 0.2)
                text(c, 'María', xx + w0, yy, 30, ROJO, 1, True); text(c, ', soy Ana de Sumiago.', xx + w0 + ww + 4, yy, 30, NEGRO, 1, False)
            else: text(c, l, xx, yy, 30, NEGRO, 1, False)
        rrect(c, 130, y0 + 780, 700, 84, 42); fill(c, BLANCO); circ(c, 920, y0 + 822, 42, (0.07, 0.37, 0.33)); ic_avion(c, 918, y0 + 822, 18)

def e9(c, t, lt):
    t_a, t_c, t_i = EV['arrastra9'], EV['contactado9'], EV['interesado9']
    tel = ease(ap(t, EV['celular9'] - 0.4, 0.5))
    with pushed(c, 540, 1100, lerp(1, 0.9, tel), 1 - tel * 0.85):
        # destino según el momento
        x0, x1, x2 = 42, 387, 732
        q1 = inout(ap(t, t_a + 0.1, max(0.4, t_c - t_a - 0.1))); q2 = inout(ap(t, t_c + 0.25, max(0.4, t_i - t_c - 0.1)))
        x = lerp(lerp(x0, x1, q1), x2, q2); n = (1 if q1 < 0.5 else 0, 1 if 0.5 <= q1 and q2 < 0.5 else 0, 1 if q2 >= 0.5 else 0)
        tablero3(c, t, cuentas=n, brillo=(0, 0.8 if 0.2 < q1 < 0.95 else 0, 0.8 if 0.2 < q2 < 0.95 else 0))
        eta = 'Nuevo' if q1 < 0.5 else 'Contactado' if q2 < 0.5 else 'Interesado'
        lev = math.sin(q1 * math.pi) + math.sin(q2 * math.pi)
        tarjeta_pr(c, x, 600 - 30 * lev, 306, NOMBRE, 'Landing VSL', NOTA_VSL, 'hoy', eta, True, 1 + 0.05 * lev, 1, 0.05 * lev)
        cursor(c, x + 160, 680 - 30 * lev, 1.1, cl((t - t_a) / 0.3) if t < t_a + 0.3 else 0)
    if tel > 0:
        def pant(c, x, y, w, h):
            c.rectangle(x, y, w, h); fill(c, FONDO_APP)
            text(c, 'Mis Prospectos', x + 40, y + 120, 40, NEGRO, 1, True, black=True)
            tarjeta_pr(c, x + 30, y + 170, w - 60, NOMBRE, 'Landing VSL', None, 'hoy', 'Interesado' if t >= EV['menu9'] + 0.6 else 'Contactado', True, 1, 1, 0, 'sel')
            if t >= EV['menu9'] - 0.1 and t < EV['menu9'] + 0.6:
                p = ease(ap(t, EV['menu9'] - 0.1, 0.25)); my = y + 170 + 330
                rrect(c, x + 50, my, 360, 6 * 64 * p, 14); fill(c, BLANCO)
                rrect(c, x + 50, my, 360, 6 * 64 * p, 14); c.set_source_rgb(0.75, 0.75, 0.8); c.set_line_width(2); c.stroke()
                for k, op in enumerate(('Nuevo', 'Contactado', 'Interesado', 'Registrado', 'Activó membresía', 'Descartado')):
                    if (k + 1) * 64 * p > 6 * 64 * p + 1 or p < 0.95: continue
                    if op == 'Interesado': rrect(c, x + 56, my + k * 64 + 6, 348, 54, 10); fill(c, ROJO)
                    text(c, op, x + 76, my + k * 64 + 42, 26, BLANCO if op == 'Interesado' else NEGRO, 1, True)
        telefono_marco(c, 540, 1180, 640, 1300, pant, 1, tel)
        if t >= EV['menu9'] - 0.6: dedo(c, 540 - 320 + 30 + 160, 1180 - 650 + 170 + 290, cl((t - EV['menu9'] + 0.3) / 0.4))

REFS = ['Jaime Luna', 'Jhonatan Reyes', 'Lusmila Vásquez']
def e10(c, t, lt):
    columna(c, 40, 520, 490, 1300, 'REGISTRADO', 0, vacia=False)
    columna(c, 550, 520, 490, 1300, 'ACTIVÓ MEMBRESÍA', 0, negro=True, vacia=False)
    mov = ease(ap(t, EV['activo10'] - 0.4, 0.6))
    nreg = sum(1 for k in range(3) if t >= EV['registra10'] - 0.2 + k * 0.25) - (1 if mov >= 0.5 else 0)
    # contadores encima
    for x, n, neg in ((40, max(0, nreg), False), (550, 1 if mov >= 0.5 else 0, True)):
        font(c, 22, True, True); nw = max(36, tw(c, str(n)) + 22)
        rrect(c, x + 490 - 20 - nw, 542, nw, 34, 17); fill(c, ROJO if neg else NEGRO); text(c, str(n), x + 490 - 20 - nw / 2, 567, 22, BLANCO, 1, True, 'c', black=True)
    for k, nm in enumerate(REFS):
        tk = EV['registra10'] - 0.2 + k * 0.25
        if t < tk: continue
        d = ease(ap(t, tk, 0.4))
        if k == 0 and mov > 0:
            x = lerp(60, 570, mov); y = lerp(600, 600, mov) - 60 * math.sin(mov * math.pi)
            tarjeta_pr(c, x, y, 450, nm, 'Tu referido', None, None, 'Activó membresía' if mov >= 0.5 else 'Registrado', False, 1 + 0.05 * math.sin(mov * math.pi), red='WhatsApp')
        else:
            yy = 600 + (k - (1 if mov >= 1 else 0)) * 270 if k > 0 else 600
            tarjeta_pr(c, 60, lerp(yy - 120, yy, d), 450, nm, 'Tu referido', None, None, 'Registrado', False, 1, d, red='WhatsApp')
    if mov >= 1: confeti(c, 795, 700, t, EV['activo10'] + 0.2, 40, 420, 1.4)
    if t >= EV['referidos10'] - 0.2 and t < EV['registra10']:
        p = back(ap(t, EV['referidos10'] - 0.2, 0.35))
        with pushed(c, 540, 1500, p):
            rrect(c, 200, 1440, 680, 120, 60); fill(c, ROJO); text(c, 'Aparecen solos', 540, 1518, 50, BLANCO, 1, True, 'c', black=True)

def e11(c, t, lt):
    hoy = ease(ap(t, EV['hoy11'] - 0.4, 0.4))
    with pushed(c, 540, 1000, lerp(1, 0.9, hoy), 1 - hoy):
        panel(c, 90, 480, 900, 1060, 30)
        text(c, 'Editar prospecto', 140, 570, 46, NEGRO, 1, True, black=True)
        text(c, 'Nombre', 140, 650, 26, (0.3, 0.3, 0.33), 1, True)
        rrect(c, 136, 670, 808, 80, 14); c.set_source_rgb(0.82, 0.82, 0.86); c.set_line_width(3); c.stroke(); text(c, NOMBRE, 160, 722, 30, NEGRO, 1, False)
        text(c, 'Próximo seguimiento', 140, 810, 26, (0.3, 0.3, 0.33), 1, True)
        on = t >= EV['fecha11'] - 0.2
        rrect(c, 136, 830, 808, 80, 14); c.set_source_rgb(*(ROJO if on else (0.82, 0.82, 0.86))); c.set_line_width(4 if on else 3); c.stroke()
        text(c, escribir('06/12/2026  10:00 a. m.', t, EV['fecha11'] - 0.2, 0.7) or 'dd/mm/aaaa  --:--', 160, 882, 30, NEGRO if on else TXT2, 1, False)
        text(c, 'Nota', 140, 970, 26, (0.3, 0.3, 0.33), 1, True)
        on2 = t >= EV['nota11'] - 0.2
        rrect(c, 136, 990, 808, 220, 14); c.set_source_rgb(*(ROJO if on2 and not on else (0.82, 0.82, 0.86))); c.set_line_width(4 if on2 and not on else 3); c.stroke()
        l1 = escribir('Le interesa el Marketplace.', t, EV['nota11'], 0.9); l2 = escribir('Escribirle en la tarde.', t, EV['nota11'] + 0.9, 0.8)
        text(c, l1, 160, 1050, 30, NEGRO, 1, False); text(c, l2, 160, 1095, 30, NEGRO, 1, False)
        rrect(c, 620, 1290, 320, 90, 16); fill(c, ROJO); text(c, 'Guardar', 780, 1348, 34, BLANCO, 1, True, 'c', black=True)
        rrect(c, 380, 1290, 220, 90, 16); c.set_source_rgb(0.82, 0.82, 0.86); c.set_line_width(3); c.stroke(); text(c, 'Cancelar', 490, 1348, 30, NEGRO, 1, True, 'c')
        gt = EV['seguim11'] + 0.4
        if t >= gt - 0.5: cursor(c, lerp(900, 780, ease(ap(t, gt - 0.5, 0.4))), lerp(1600, 1335, ease(ap(t, gt - 0.5, 0.4))), 1.1, cl((t - gt) / 0.4))
    if hoy > 0:
        with pushed(c, 540, 1000, lerp(1.1, 1, hoy), hoy):
            panel(c, 60, 560, 960, 300, 26, FONDO_APP)
            rrect(c, 90, 600, 330, 220, 20); fill(c, NEGRO)
            text(c, '1', 255, 720, 96, ROJO, 1, True, 'c', black=True); text(c, 'Para hoy', 255, 790, 30, BLANCO, 1, True, 'c')
            for k, (n, l) in enumerate((('1', 'Nuevos'), ('0', 'En conversación'))):
                rrect(c, 440 + k * 280, 600, 260, 220, 20); fill(c, BLANCO)
                text(c, n, 570 + k * 280, 720, 80, NEGRO, 1, True, 'c', black=True); text(c, l, 570 + k * 280, 790, 26, TXT2, 1, False, 'c')
            for k, (l, on) in enumerate((('Todos', False), ('Para hoy (1)', True), ('Nuevo (1)', False))):
                xx = 80 + k * 310; rrect(c, xx, 920, 290, 76, 38); fill(c, ROJO if on else BLANCO)
                if not on: rrect(c, xx, 920, 290, 76, 38); c.set_source_rgb(0.82, 0.82, 0.86); c.set_line_width(2); c.stroke()
                text(c, l, xx + 145, 970, 30, BLANCO if on else NEGRO, 1, True, 'c', black=True)
            tarjeta_pr(c, 240, 1060, 600, NOMBRE, 'Landing VSL', ('Le interesa el Marketplace.', 'Escribirle en la tarde.'), 'hoy, 10:00 a. m.', 'Interesado', True, back(ap(t, EV['hoy11'], 0.4)))

def e12(c, t, lt):
    p = back(ap(lt, 0, 0.45))
    with pushed(c, 540, 1100, lerp(0.85, 0.72, inout(lt / durs[12])), 1):
        cols = (('NUEVO', 2), ('CONTACTADO', 1), ('INTERESADO', 1))
        tablero3(c, t, ('NUEVO', 'CONTACTADO', 'INTERESADO'), (2, 1, 1), 380, 1500)
        tarjeta_pr(c, 42, 460, 306, 'Carlos Ruiz', 'Tunnels', None, 'hoy', 'Nuevo', True)
        tarjeta_pr(c, 42, 780, 306, 'Ana Gómez', 'Landing VSL', None, 'mañana', 'Nuevo')
        tarjeta_pr(c, 387, 460, 306, 'Pedro Díaz', 'Agregado por ti', None, None, 'Contactado')
        tarjeta_pr(c, 732, 460, 306, NOMBRE, 'Landing VSL', None, 'hoy', 'Interesado', True)
    with pushed(c, 540, 1560, p):
        rrect(c, 130, 1480, 820, 160, 40); fill(c, BLANCO); logo(c, 540, 1560, 520)
    if t >= EV['respuesta12'] - 0.3:
        q = back(ap(t, EV['respuesta12'] - 0.3, 0.4))
        with pushed(c, 540, 1740, q):
            check(c, 230, 1740, 40); text(c, 'Nadie sin respuesta', 580, 1760, 54, BLANCO, 1, True, 'c', black=True)

ESC = [e0, e1, e2, e3, e4, e5, e6, e7, e8, e9, e10, e11, e12]

if __name__ == '__main__':
    correr(ESC, fondo, subs_ref)
