#!/usr/bin/env python3
"""Sumiago · Tarea día 103 — "Dos barberías": la de la izquierda se llena gracias a su portada de negocio y el QR de fidelidad.
Uso:  python3 voz.py   (voz/vNN.wav, necesita FISH_API_KEY)
      python3 render.py still 3 12 25      -> cuadros de prueba (segundos) en salida/
      python3 render.py video [desde hasta] -> salida/v.mp4 (9:16 1080x1920)
Requiere: pip install cairocffi numpy, ffmpeg y la fuente Poppins instalada.
"""
import json, math, os, subprocess, sys, wave, random
import cairocffi as cairo

AQUI = os.path.dirname(os.path.abspath(__file__))
G = json.load(open(os.path.join(AQUI, 'guion.json'), encoding='utf-8'))
W, H, FPS = 1080, 1920, 30
HW = W // 2
FONT = 'Poppins'
RED, DRED, BLK, WHT, GRY = (0.88, 0.02, 0.0), (0.55, 0.0, 0.0), (0.07, 0.07, 0.07), (1, 1, 1), (0.45, 0.45, 0.48)
GRN, GOLD = (0.09, 0.64, 0.29), (0.98, 0.75, 0.14)
LEAD, GAP = 0.35, 0.40
PL, PR = 2.9, 9.5   # segundos por corte: izquierda (con Sumiago) y derecha
SAL = os.path.join(AQUI, 'salida'); os.makedirs(SAL, exist_ok=True)

def dur(f):
    with wave.open(f) as w: return w.getnframes() / w.getframerate()
ESC = []; t = LEAD
for i, e in enumerate(G['escenas']):
    v = os.path.join(AQUI, 'voz', f'v{i:02d}.wav')
    d = dur(v) if os.path.exists(v) else len(e['voz'].split()) / 2.7
    ESC.append(dict(e, t0=t, vd=d, t1=t + d + GAP)); t += d + GAP
TOTAL = t + 1.2
ESC[-1]['t1'] = TOTAL

def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def back(x):
    x = max(0.0, min(1.0, x)); c = 1.7
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def esc_en(tt):
    for e in ESC:
        if tt < e['t1']: return e
    return ESC[-1]

# ---------------- dibujo básico ----------------
def rgb(c, cr, a=1.0): cr.set_source_rgba(c[0], c[1], c[2], a)
def rrect(cr, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    cr.new_sub_path(); cr.arc(x + w - r, y + r, r, -math.pi / 2, 0); cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi); cr.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); cr.close_path()
from collections import namedtuple
_E = namedtuple('E', 'x_bearing y_bearing width height x_advance y_advance')
def ext(cr, s): return _E(*cr.text_extents(s))
def font(cr, s): cr.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(s)
def txt(cr, s, x, y, size, c=BLK, anchor='c', a=1.0):
    font(cr, size); e = ext(cr, s)
    xx = x - e.width / 2 - e.x_bearing if anchor == 'c' else (x - e.width - e.x_bearing if anchor == 'r' else x - e.x_bearing)
    cr.move_to(xx, y); rgb(c, cr, a); cr.show_text(s); return e.width
def line(cr, pts, w=6, c=BLK, a=1.0):
    cr.move_to(*pts[0]); [cr.line_to(*p) for p in pts[1:]]; rgb(c, cr, a); cr.set_line_width(w); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()

def stick(cr, x, y, s=1.0, mood='feliz', brazo=0.0, pierna=0.0, capa=False, delantal=False, pelo=None, mano=None, lagrima=0.0, mira=0.0):
    """Muñeco de palitos. (x, y) = pies. brazo/pierna = fase de animación."""
    k = s; r = 34 * k; hy = y - 210 * k; ny = hy + r; hip = y - 92 * k
    lw = 6.5 * k
    # piernas
    sw = math.sin(pierna) * 22 * k
    line(cr, [(x, hip), (x - 18 * k + sw, y)], lw); line(cr, [(x, hip), (x + 18 * k - sw, y)], lw)
    # cuerpo
    if delantal:
        cr.move_to(x - 30 * k, ny + 30 * k); cr.line_to(x + 30 * k, ny + 30 * k); cr.line_to(x + 34 * k, hip + 22 * k); cr.line_to(x - 34 * k, hip + 22 * k); cr.close_path(); rgb(BLK, cr); cr.fill()
        line(cr, [(x - 14 * k, ny + 6 * k), (x - 26 * k, ny + 32 * k)], 4 * k); line(cr, [(x + 14 * k, ny + 6 * k), (x + 26 * k, ny + 32 * k)], 4 * k)
    line(cr, [(x, ny), (x, hip)], lw)
    # brazos
    a1 = math.sin(brazo) * 0.35
    sh = ny + 22 * k
    if mano == 'tijera':
        ex, ey = x + 40 * k, sh + 28 * k; hx, hy2 = x + 70 * k + math.sin(brazo * 3) * 6 * k, sh - 6 * k
        line(cr, [(x, sh), (ex, ey), (hx, hy2)], lw)
        o = abs(math.sin(brazo * 6)) * 0.5 + 0.1
        for sg in (1, -1):
            line(cr, [(hx, hy2), (hx + 34 * k * math.cos(-0.3 + sg * o), hy2 + 34 * k * math.sin(-0.3 + sg * o))], 4.5 * k, GRY)
        line(cr, [(x, sh), (x - 32 * k, sh + 40 * k), (x - 24 * k, sh + 80 * k)], lw)
    elif mano == 'celular':
        line(cr, [(x, sh), (x + 34 * k, sh + 34 * k), (x + 52 * k, sh - 4 * k)], lw)
        rrect(cr, x + 42 * k, sh - 44 * k, 30 * k, 50 * k, 6 * k); rgb(BLK, cr); cr.fill()
        rrect(cr, x + 45 * k, sh - 40 * k, 24 * k, 40 * k, 3 * k); rgb((0.75, 0.88, 1), cr); cr.fill()
        line(cr, [(x, sh), (x - 30 * k, sh + 44 * k), (x - 26 * k, sh + 84 * k)], lw)
    elif mano == 'arriba':
        line(cr, [(x, sh), (x - 36 * k, sh - 30 * k), (x - 46 * k, sh - 72 * k)], lw)
        line(cr, [(x, sh), (x + 36 * k, sh - 30 * k), (x + 46 * k, sh - 72 * k)], lw)
    elif mano == 'papel':
        line(cr, [(x, sh), (x + 36 * k, sh + 30 * k), (x + 60 * k, sh + 20 * k)], lw)
        line(cr, [(x, sh), (x - 30 * k, sh + 44 * k), (x - 26 * k, sh + 84 * k)], lw)
    else:
        line(cr, [(x, sh), (x - 30 * k, sh + 44 * k + a1 * 20 * k), (x - 26 * k, sh + 84 * k)], lw)
        line(cr, [(x, sh), (x + 30 * k, sh + 44 * k - a1 * 20 * k), (x + 26 * k, sh + 84 * k)], lw)
    head(cr, x, hy, r, mood, pelo, lagrima, mira)

def head(cr, x, y, r, mood='feliz', pelo=None, lagrima=0.0, mira=0.0, pelo_h=None):
    cr.arc(x, y, r, 0, 2 * math.pi); rgb(WHT, cr); cr.fill_preserve(); rgb(BLK, cr); cr.set_line_width(r * 0.16); cr.stroke()
    if pelo_h is not None:
        ry = r * (0.42 + 0.95 * pelo_h); cy = y - r * 0.38
        cr.save(); cr.rectangle(x - r * 2, cy - ry - 2, r * 4, ry + 2 + r * 0.08); cr.clip()
        cr.save(); cr.translate(x, cy); cr.scale(r * (1.08 + 0.18 * pelo_h), ry); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore(); rgb(BLK, cr); cr.fill()
        cr.restore()
    if pelo == 'corto':
        cr.arc(x, y, r, math.pi * 1.05, math.pi * 1.95); cr.close_path(); rgb(BLK, cr); cr.fill()
    elif pelo == 'largo':
        cr.arc(x, y - r * 0.1, r * 1.08, math.pi * 0.95, math.pi * 2.05); cr.close_path(); rgb(BLK, cr); cr.fill()
        cr.arc(x, y + r * 0.05, r * 0.86, 0, 2 * math.pi); rgb(WHT, cr); cr.fill()
    if mood.startswith('perfil'):
        # mirando a la izquierda (hacia la cabeza del cliente)
        cr.arc(x - r * 0.5, y - r * 0.08, r * 0.12, 0, 2 * math.pi); rgb(BLK, cr); cr.fill()
        cr.move_to(x - r * 0.98, y - r * 0.05); cr.line_to(x - r * 1.18, y + r * 0.16); cr.line_to(x - r * 0.95, y + r * 0.2); rgb(WHT, cr); cr.fill_preserve(); rgb(BLK, cr); cr.set_line_width(r * 0.1); cr.stroke()
        if mood == 'perfil':
            cr.arc(x - r * 0.62, y + r * 0.42, r * 0.2, 0.1 * math.pi, 0.75 * math.pi); rgb(BLK, cr); cr.set_line_width(r * 0.09); cr.stroke()
        else:
            line(cr, [(x - r * 0.78, y + r * 0.5), (x - r * 0.48, y + r * 0.5)], r * 0.08)
        return
    ex = r * 0.36; ey = -r * 0.08; mx = mira * r * 0.12
    for sg in (-1, 1):
        if mood == 'triste':
            line(cr, [(x + sg * ex - r * 0.16 + mx, y + ey - r * 0.2 - sg * r * 0.05), (x + sg * ex + r * 0.16 + mx, y + ey - r * 0.2 + sg * r * 0.05)], r * 0.08)
        cr.arc(x + sg * ex + mx, y + ey, r * 0.11, 0, 2 * math.pi); rgb(BLK, cr); cr.fill()
    if mood == 'tranquilo':
        for sg in (-1, 1):
            cr.arc(x + sg * ex, y + ey, r * 0.13, 0.1 * math.pi, 0.9 * math.pi); rgb(WHT, cr); cr.fill()
        cr.arc(x + mx, y + r * 0.12, r * 0.36, 0.2 * math.pi, 0.8 * math.pi); rgb(BLK, cr); cr.set_line_width(r * 0.1); cr.stroke()
    elif mood == 'feliz':
        cr.arc(x + mx, y + r * 0.12, r * 0.42, 0.15 * math.pi, 0.85 * math.pi); rgb(BLK, cr); cr.set_line_width(r * 0.1); cr.stroke()
    elif mood == 'muyfeliz':
        cr.arc(x + mx, y + r * 0.1, r * 0.46, 0, math.pi); cr.close_path(); rgb(BLK, cr); cr.fill()
        cr.arc(x + mx, y + r * 0.42, r * 0.2, math.pi, 2 * math.pi); rgb(RED, cr); cr.fill()
    elif mood == 'triste':
        cr.arc(x + mx, y + r * 0.62, r * 0.32, 1.15 * math.pi, 1.85 * math.pi); rgb(BLK, cr); cr.set_line_width(r * 0.1); cr.stroke()
    else:
        line(cr, [(x - r * 0.25 + mx, y + r * 0.4), (x + r * 0.25 + mx, y + r * 0.4)], r * 0.09)
    if lagrima > 0:
        yy = y + r * 0.1 + lagrima * r * 0.8
        cr.move_to(x + ex + r * 0.05, yy - r * 0.2); cr.curve_to(x + ex + r * 0.22, yy, x + ex + r * 0.14, yy + r * 0.16, x + ex + r * 0.05, yy + r * 0.16)
        cr.curve_to(x + ex - r * 0.04, yy + r * 0.16, x + ex - r * 0.12, yy, x + ex + r * 0.05, yy - r * 0.2); rgb((0.35, 0.65, 1), cr); cr.fill()

def silla(cr, x, y, s=1.0):
    k = s
    rrect(cr, x - 16 * k, y - 60 * k, 32 * k, 60 * k, 6 * k); rgb((0.6, 0.6, 0.62), cr); cr.fill()
    cr.save(); cr.translate(x, y); cr.scale(1, 0.25); cr.arc(0, 0, 70 * k, 0, 2 * math.pi); cr.restore(); rgb((0.55, 0.55, 0.57), cr); cr.fill()
    rrect(cr, x - 70 * k, y - 112 * k, 140 * k, 52 * k, 14 * k); rgb((0.13, 0.13, 0.14), cr); cr.fill()
    rrect(cr, x + 30 * k, y - 250 * k, 46 * k, 160 * k, 16 * k); rgb((0.13, 0.13, 0.14), cr); cr.fill()

def cliente_sentado(cr, x, y, s, mood, t, corte=0.0, pelo_h=None):
    k = s; hx, hy = x - 10 * k, y - 262 * k
    # capa negra
    cr.move_to(hx - 16 * k, hy + 34 * k); cr.curve_to(hx - 78 * k, hy + 110 * k, hx - 86 * k, y - 120 * k, hx - 70 * k, y - 96 * k)
    cr.line_to(hx + 66 * k, y - 96 * k); cr.curve_to(hx + 78 * k, y - 140 * k, hx + 60 * k, hy + 100 * k, hx + 16 * k, hy + 34 * k); cr.close_path(); rgb((0.1, 0.1, 0.11), cr); cr.fill()
    line(cr, [(hx - 50 * k, y - 100 * k), (hx - 84 * k, y - 40 * k), (hx - 96 * k, y + 6 * k)], 6 * k)
    line(cr, [(hx - 20 * k, y - 100 * k), (hx - 54 * k, y - 40 * k), (hx - 66 * k, y + 6 * k)], 6 * k)
    head(cr, hx, hy, 36 * k, mood, None if pelo_h is not None else ('corto' if corte > 0.5 else 'largo'), pelo_h=pelo_h)
    return hx, hy

def barbero(cr, x, y, s, hx, hy, tt, mood='feliz', vel=1.0):
    """Barbero de lado, mirando la cabeza del cliente (hx, hy), con tijera y peine."""
    k = s; r = 34 * k; cabeza_y = y - 210 * k; ny = cabeza_y + r; hip = y - 92 * k; lw = 6.5 * k; sh = ny + 22 * k
    line(cr, [(x, hip), (x - 18 * k, y)], lw); line(cr, [(x, hip), (x + 16 * k, y)], lw)
    cr.move_to(x - 30 * k, ny + 30 * k); cr.line_to(x + 30 * k, ny + 30 * k); cr.line_to(x + 34 * k, hip + 22 * k); cr.line_to(x - 34 * k, hip + 22 * k); cr.close_path(); rgb(BLK, cr); cr.fill()
    line(cr, [(x, ny), (x, hip)], lw)
    sn = tt * 7 * vel
    tx = hx + 30 * k + math.sin(sn * 0.5) * 22 * k; ty = hy - 34 * k + math.cos(sn * 0.37) * 16 * k
    ex = (x + tx) / 2 + 6 * k; ey = max(sh, ty) + 34 * k
    cx2 = hx + 18 * k + math.cos(sn * 0.5) * 14 * k; cy2 = hy - 4 * k
    line(cr, [(x, sh), (x - 10 * k, sh + 44 * k), (cx2, cy2 + 10 * k)], lw)
    rrect(cr, cx2 - 4 * k, cy2 - 18 * k, 10 * k, 30 * k, 3 * k); rgb(RED, cr); cr.fill()
    head(cr, x - 4 * k, cabeza_y + 6 * k, r, 'perfil' if mood == 'feliz' else 'perfil-serio', 'corto')

def mano_frente(cr, x, y, s, hx, hy, tt, vel=1.0):
    k = s; ny = y - 210 * k + 34 * k; sh = ny + 22 * k; lw = 6.5 * k; sn = tt * 7 * vel
    tx = hx + 34 * k + math.sin(sn * 0.5) * 18 * k; ty = hy - 30 * k + math.cos(sn * 0.37) * 14 * k
    ex = x - 40 * k; ey = sh + 50 * k
    line(cr, [(x, sh), (ex, ey), (tx, ty)], lw)
    o = abs(math.sin(sn * 2.2)) * 0.55 + 0.08
    for sg in (1, -1): line(cr, [(tx, ty), (tx - 34 * k * math.cos(sg * o), ty - 34 * k * math.sin(sg * o) - 4 * k)], 4.5 * k, GRY)
    cr.arc(tx + 4 * k, ty + 2 * k, 7 * k, 0, 2 * math.pi); rgb(WHT, cr); cr.fill_preserve(); rgb(BLK, cr); cr.set_line_width(3 * k); cr.stroke()

def mechones(cr, hx, hy, k, tt, P, u0, u1, piso):
    """Pelitos que caen mientras corta."""
    ciclo = int(tt / P); u = (tt % P) / P
    random.seed(ciclo * 31 + int(hx))
    for i in range(16):
        ub = u0 + (u1 - u0) * random.random(); dx = random.uniform(-38, 38) * k; vx = random.uniform(-20, 20) * k
        q = (u - ub) * P
        if q < 0 or q > 1.4: continue
        px = hx + dx + vx * q; py = hy - 30 * k + 520 * q * q * k + 40 * q * k
        if py > piso: py = piso
        ang = random.uniform(0, math.pi) + q * 3
        line(cr, [(px, py), (px + 9 * k * math.cos(ang), py + 9 * k * math.sin(ang))], 2.6 * k)

def puesto(cr, x0, tt, P, vel, mood_b, mood_c, piso_y, hora_fin=None, u_forzado=None):
    """Silla + cliente al que le cortan + barbero. El cliente entra, lo motilan y sale."""
    k = 1.4; cx = x0 + 215; cy = piso_y - 40; B = 1.85
    u = (tt % P) / P if u_forzado is None else u_forzado
    if hora_fin is not None and tt > hora_fin: return False
    silla(cr, cx, cy, k)
    if u < 0.1:   # entra caminando
        a = u / 0.1; stick(cr, x0 - 40 + a * (cx - x0 + 20), piso_y + 20, 1.2, 'feliz', pierna=tt * 12, pelo='largo', mira=1)
        barbero(cr, cx + 160, piso_y + 30, B, cx - 20, cy - 330, 0, mood_b, vel)
    elif u < 0.86:
        corte = (u - 0.1) / 0.76
        hx, hy = cx - 10 * k, cy - 262 * k
        bx = cx + 150 + math.sin(tt * 1.6 * vel) * 16; by = piso_y + 30 - abs(math.sin(tt * 3.2 * vel)) * 6
        barbero(cr, bx, by, B, hx, hy, tt, mood_b, vel)
        cliente_sentado(cr, cx, cy, k, mood_c, tt, pelo_h=1 - ease(corte))
        mano_frente(cr, bx, by, B, hx, hy, tt, vel)
        mechones(cr, hx, hy, k, tt, P, 0.12, 0.84, piso_y)
    else:          # se para feliz y se va
        a = (u - 0.86) / 0.14
        barbero(cr, cx + 160, piso_y + 30, B, cx - 20, cy - 330, 0, mood_b, vel)
        stick(cr, cx - a * 200, piso_y + 30, 1.45, 'muyfeliz', pierna=tt * 12, pelo='corto', mira=-1, mano='arriba' if a < 0.5 else None)
    return True

def billetes(cr, x, y, n, s=1.0):
    random.seed(7)
    for i in range(int(n)):
        col = i % 6; row = i // 6
        bx = x + col * 30 * s - row * 8 * s + random.uniform(-4, 4); by = y - row * 12 * s + random.uniform(-2, 2)
        rrect(cr, bx, by, 46 * s, 22 * s, 3 * s); rgb((0.42, 0.7, 0.42), cr); cr.fill_preserve(); rgb((0.2, 0.45, 0.2), cr); cr.set_line_width(1.6 * s); cr.stroke()
        cr.arc(bx + 23 * s, by + 11 * s, 6 * s, 0, 2 * math.pi); rgb((0.75, 0.9, 0.7), cr); cr.fill()

# ---------------- estado de la historia ----------------
def estado(tt):
    """Cuántos cortes lleva cada barbería y cuánta gente espera, según el tiempo."""
    p = cl(tt / TOTAL)
    izq = 3 + int(tt / PL); der = 2 + int(min(tt, ESC[6]['t0']) / PR)
    fila_i = min(4, 1 + int(p * 5)); fila_d = 0 if p > 0.35 else 1
    return izq, der, fila_i, fila_d, p

def barberia(cr, x0, lado, tt, e):
    con = lado == 'izq'
    cr.save(); cr.rectangle(x0, 0, HW, H); cr.clip()
    # cielo
    g = cairo.LinearGradient(0, 0, 0, 900); tarde = cl((tt - TOTAL * 0.5) / (TOTAL * 0.5))
    g.add_color_stop_rgb(0, 0.42 + 0.4 * tarde, 0.72 - 0.1 * tarde, 0.95 - 0.35 * tarde); g.add_color_stop_rgb(1, 0.85, 0.93 - 0.08 * tarde, 0.98 - 0.25 * tarde)
    cr.rectangle(x0, 0, HW, 900); cr.set_source(g); cr.fill()
    # ciudad al fondo
    random.seed(3 if con else 5)
    for i in range(9):
        bw = random.randint(50, 90); bh = random.randint(160, 380); bx = x0 + i * 64 - 20
        cr.rectangle(bx, 900 - bh, bw, bh); rgb((0.62, 0.72, 0.82), cr, 0.55); cr.fill()
    # local
    cr.rectangle(x0 + 20, 560, HW - 40, 820); rgb((0.93, 0.89, 0.8) if con else (0.92, 0.9, 0.86), cr); cr.fill()
    cr.rectangle(x0 + 6, 530, HW - 12, 40); rgb((0.84, 0.8, 0.7), cr); cr.fill()
    # letrero de la barbería
    rrect(cr, x0 + 90, 578, HW - 180, 64, 12); rgb(BLK if con else (0.3, 0.3, 0.32), cr); cr.fill()
    txt(cr, 'BARBERÍA ESTILO' if con else 'BARBERÍA CLÁSICA', x0 + HW / 2, 622, 30, WHT)
    # ventana
    rrect(cr, x0 + 60, 680, 250, 300, 10); rgb((0.75, 0.86, 0.95), cr); cr.fill_preserve(); rgb((0.6, 0.55, 0.45), cr); cr.set_line_width(10); cr.stroke()
    line(cr, [(x0 + 185, 680), (x0 + 185, 980)], 6, (0.6, 0.55, 0.45))
    # poste de barbero
    px = x0 + HW - 70
    rrect(cr, px - 16, 690, 32, 190, 16); rgb(WHT, cr); cr.fill()
    cr.save(); rrect(cr, px - 16, 690, 32, 190, 16); cr.clip()
    off = (tt * 60) % 40
    for j in range(-2, 8):
        yy = 690 + j * 40 + off
        cr.move_to(px - 16, yy); cr.line_to(px + 16, yy - 22); cr.line_to(px + 16, yy - 10); cr.line_to(px - 16, yy + 12); cr.close_path(); rgb(RED if j % 2 else (0.15, 0.35, 0.8), cr); cr.fill()
    cr.restore()
    for yy in (684, 886): cr.arc(px, yy, 18, 0, 2 * math.pi); rgb((0.75, 0.75, 0.78), cr); cr.fill()
    # QR de fidelidad en la pared (solo la de Sumiago, desde que lo activa)
    qe = ESC[4]['t0']
    if con and tt > qe:
        a = ease((tt - qe) / 0.6); qx, qy = x0 + 340, 690
        cr.save(); cr.translate(qx + 60, qy + 70); cr.scale(a, a); cr.translate(-qx - 60, -qy - 70)
        rrect(cr, qx, qy, 120, 150, 12); rgb(WHT, cr); cr.fill_preserve(); rgb(RED, cr); cr.set_line_width(5); cr.stroke()
        qr(cr, qx + 22, qy + 16, 76); txt(cr, 'SELLOS', qx + 60, qy + 136, 20, RED)
        cr.restore()
    # mostrador con plata
    cr.rectangle(x0 + 20, 1210, 200, 170); rgb((0.45, 0.3, 0.2), cr); cr.fill()
    cr.rectangle(x0 + 14, 1196, 212, 22); rgb((0.35, 0.22, 0.14), cr); cr.fill()
    izq, der, fi, fd, p = estado(tt)
    if con: billetes(cr, x0 + 30, 1172, min(30, izq * 0.55), 0.95)
    elif p < 0.4: billetes(cr, x0 + 30, 1172, 2, 0.95)
    # piso
    cr.rectangle(x0, 1380, HW, H - 1380); rgb((0.66, 0.47, 0.32) if con else (0.88, 0.87, 0.85), cr); cr.fill()
    for j in range(8):
        line(cr, [(x0, 1380 + j * 70), (x0 + HW, 1380 + j * 70)], 2, (0.55, 0.38, 0.25) if con else (0.8, 0.8, 0.78))
    # tablero: cortes del día
    n = izq if con else der
    bx = x0 + HW / 2
    rrect(cr, bx - 130, 360, 260, 110, 18); rgb((0.15, 0.13, 0.12), cr); cr.fill_preserve(); rgb(GOLD, cr); cr.set_line_width(4); cr.stroke()
    txt(cr, 'CORTES', bx, 400, 24, (0.9, 0.85, 0.7))
    pulso = 1 + 0.12 * max(0, math.sin((tt * 3) % math.pi)) if con else 1
    cr.save(); cr.translate(bx, 448); cr.scale(pulso, pulso); txt(cr, str(n), 0, 0, 50, WHT); cr.restore()
    # escena
    k = e['k']
    if con:
        for j in range(fi + 1):
            sx = x0 + 40 + j * 44; bob = math.sin(tt * 3 + j) * 3
            stick(cr, sx, 1452 + bob, 0.82, 'feliz', pelo='largo' if j % 2 else None, mira=1.4, mano='celular' if j == 0 and k in ('qr', 'sellos', 'recordar') else None)
        uf = None
        if k == 'feliz': uf = 0.86 + 0.14 * cl((tt - e['t0']) / (e['t1'] - e['t0'])) * 0.6
        puesto(cr, x0, tt, PL, 1.4, 'feliz', 'tranquilo', 1620, u_forzado=uf)
    else:
        triste = k in ('papel', 'like', 'cierre') or tt > ESC[6]['t0']
        if not triste:
            if fd: stick(cr, x0 + 50, 1452, 0.82, 'neutro', mira=1.4)
            puesto(cr, x0, tt, PR, 0.7, 'neutro', 'neutro', 1620)
        else:
            silla(cr, x0 + 230, 1580, 1.55)
            lag = ((tt * 0.8) % 1.0) if k in ('papel', 'cierre') else 0
            stick(cr, x0 + 400, 1650, 1.5, 'triste', mano='papel' if k == 'papel' else None, delantal=True, lagrima=lag, mira=-0.6)
            if k == 'papel':
                # tarjetas de papel volando y cayendo
                q = (tt - e['t0'])
                for j in range(3):
                    fx = x0 + 300 + j * 60 + math.sin(q * 2 + j) * 30; fy = 1400 + ((q * 140 + j * 120) % 380)
                    cr.save(); cr.translate(fx, fy); cr.rotate(math.sin(q * 3 + j) * 0.8)
                    rrect(cr, -36, -22, 72, 44, 6); rgb((1, 0.98, 0.9), cr); cr.fill_preserve(); rgb(GRY, cr); cr.set_line_width(2.5); cr.stroke()
                    for z in range(5): cr.arc(-24 + z * 12, 0, 4.5, 0, 2 * math.pi); rgb(GRY, cr); cr.set_line_width(1.6); cr.stroke()
                    cr.restore()
    cr.restore()

def qr(cr, x, y, s):
    random.seed(11); n = 21; c = s / n
    rgb(WHT, cr); cr.rectangle(x, y, s, s); cr.fill()
    for i in range(n):
        for j in range(n):
            f = lambda a, b: a < 7 and b < 7
            if f(i, j) or f(n - 1 - i, j) or f(i, n - 1 - j):
                li = i if i < 7 else n - 1 - i; lj = j if j < 7 else n - 1 - j
                on = li in (0, 6) or lj in (0, 6) or (2 <= li <= 4 and 2 <= lj <= 4)
            else: on = random.random() < 0.48
            if on: cr.rectangle(x + i * c, y + j * c, c + 0.3, c + 0.3); rgb(BLK, cr); cr.fill()

# ---------------- tarjetas del centro (lo que pasa en Sumiago) ----------------
def telefono(cr, cx, cy, w, h, a):
    cr.save(); cr.translate(cx, cy); s = 0.6 + 0.4 * back(a); cr.scale(s, s); cr.translate(-cx, -cy)
    x, y = cx - w / 2, cy - h / 2
    rrect(cr, x + 10, y + 16, w, h, 54); rgb(BLK, cr, 0.25); cr.fill()
    rrect(cr, x, y, w, h, 54); rgb(BLK, cr); cr.fill()
    rrect(cr, x + 16, y + 16, w - 32, h - 32, 42); rgb(WHT, cr); cr.fill()
    rrect(cr, cx - 60, y + 26, 120, 26, 13); rgb(BLK, cr); cr.fill()
    return x + 16, y + 16, w - 32, h - 32

def logo(cr, cx, cy, wdt, a=1.0):
    img = LOGO; s = wdt / img.get_width()
    cr.save(); cr.translate(cx - wdt / 2, cy - img.get_height() * s / 2); cr.scale(s, s); cr.set_source_surface(img, 0, 0); cr.paint_with_alpha(a); cr.restore()

def tarjeta(cr, tt, e):
    k = e['k']; q = tt - e['t0']; a = ease(q / 0.45); sal = ease((e['t1'] - tt) / 0.3)
    a = min(a, sal)
    if a <= 0.01: return
    if k in ('redes', 'portada', 'qr', 'sellos', 'recordar'):
        rgb(BLK, cr, 0.45 * a); cr.rectangle(0, 0, W, H); cr.fill()
        x, y, w, h = telefono(cr, W / 2, 900, 520, 980, a)
        cr.save(); rrect(cr, x, y, w, h, 42); cr.clip()
        if k == 'redes':
            rgb(BLK, cr); cr.rectangle(x, y, w, h); cr.fill()
            g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, 0.25, 0.2, 0.18); g.add_color_stop_rgb(1, 0.08, 0.08, 0.08); cr.rectangle(x, y, w, h); cr.set_source(g); cr.fill()
            stick(cr, x + w / 2, y + 560, 1.15, 'muyfeliz', mano='arriba', delantal=True)
            txt(cr, 'Cómo tener', x + w / 2, y + 650, 44, WHT); txt(cr, 'CLIENTES FIELES', x + w / 2, y + 710, 46, GOLD)
            for j, n in enumerate(['12,4 K', '843', '2,1 K']):
                cx3, cy3 = x + w - 52, y + 290 + j * 120
                if j == 0: corazon(cr, cx3, cy3, 22)
                else: cr.arc(cx3, cy3, 20, 0, 2 * math.pi); rgb(WHT, cr); cr.fill()
                txt(cr, n, cx3, cy3 + 52, 22, WHT)
            pr = cl(q / e['vd']); rgb(WHT, cr, 0.35); cr.rectangle(x + 30, y + h - 40, w - 60, 6); cr.fill(); rgb(RED, cr); cr.rectangle(x + 30, y + h - 40, (w - 60) * pr, 6); cr.fill()
        elif k == 'portada':
            rgb((0.97, 0.97, 0.98), cr); cr.rectangle(x, y, w, h); cr.fill()
            g = cairo.LinearGradient(x, y, x + w, y + 300); g.add_color_stop_rgb(0, *RED); g.add_color_stop_rgb(1, *DRED); cr.rectangle(x, y, w, 300); cr.set_source(g); cr.fill()
            cr.arc(x + w / 2, y + 300, 74, 0, 2 * math.pi); rgb(WHT, cr); cr.fill(); cr.arc(x + w / 2, y + 300, 64, 0, 2 * math.pi); rgb(BLK, cr); cr.fill()
            txt(cr, 'BE', x + w / 2, y + 318, 46, WHT)
            txt(cr, 'Barbería Estilo', x + w / 2, y + 430, 40, BLK); txt(cr, 'sumiago.com/@barberiaestilo', x + w / 2, y + 470, 20, GRY)
            for j, (t2, c) in enumerate([('Reservar cita', RED), ('QR de fidelidad', BLK), ('WhatsApp', GRN)]):
                ap = ease((q - 0.6 - j * 0.35) / 0.4)
                if ap <= 0: continue
                by = y + 520 + j * 100 + (1 - ap) * 40
                rrect(cr, x + 40, by, w - 80, 76, 20); rgb(c, cr, ap); cr.fill(); txt(cr, t2, x + w / 2, by + 50, 30, WHT, a=ap)
            logo(cr, x + w / 2, y + h - 70, 220)
            if q > 1.8: chip(cr, W / 2, 1480, '¡REGISTRO GRATIS!', GRN, ease((q - 1.8) / 0.4))
        elif k == 'qr':
            rgb(WHT, cr); cr.rectangle(x, y, w, h); cr.fill()
            txt(cr, 'Escanea y gana', x + w / 2, y + 120, 40, BLK); txt(cr, 'SELLOS', x + w / 2, y + 180, 52, RED)
            qs = 300; qx, qy = x + (w - qs) / 2, y + 240
            rrect(cr, qx - 22, qy - 22, qs + 44, qs + 44, 24); rgb(RED, cr); cr.set_line_width(8); cr.stroke()
            qr(cr, qx, qy, qs)
            sc = (q * 0.7) % 1.0; ly = qy + qs * sc
            rgb(RED, cr, 0.85); cr.rectangle(qx - 10, ly - 3, qs + 20, 6); cr.fill()
            txt(cr, 'Barbería Estilo', x + w / 2, y + 650, 32, BLK); txt(cr, 'Regístrate en la app', x + w / 2, y + 700, 26, GRY)
            logo(cr, x + w / 2, y + h - 70, 220)
        elif k == 'sellos':
            rgb((0.98, 0.96, 0.94), cr); cr.rectangle(x, y, w, h); cr.fill()
            txt(cr, 'Mis sellos', x + w / 2, y + 120, 44, BLK); txt(cr, 'Barbería Estilo', x + w / 2, y + 165, 26, GRY)
            n = min(5, int(q / (e['vd'] * 0.85 / 5)) + 1)
            for j in range(5):
                cx2 = x + 90 + (j % 3) * 130 + (65 if j >= 3 else 0); cy2 = y + 300 + (j // 3) * 150
                on = j < n; ap = ease((q - j * e['vd'] * 0.85 / 5) / 0.3) if on else 0
                cr.arc(cx2, cy2, 56, 0, 2 * math.pi); rgb((0.9, 0.9, 0.92), cr); cr.fill()
                if on:
                    cr.save(); cr.translate(cx2, cy2); s2 = 0.5 + 0.5 * back(ap); cr.scale(s2, s2)
                    cr.arc(0, 0, 56, 0, 2 * math.pi); rgb(GOLD if j == 4 else RED, cr); cr.fill()
                    (txt(cr, '50%', 0, 13, 34, WHT) if j == 4 else tijera(cr, 0, 0, 1.0)); cr.restore()
                else: txt(cr, str(j + 1), cx2, cy2 + 14, 36, GRY)
            txt(cr, f'{n} de 5 cortes', x + w / 2, y + 620, 36, BLK)
            if n == 5: chip(cr, x + w / 2, y + 720, '50% DE DESCUENTO', GOLD, ease((q - e['vd'] * 0.85) / 0.4), BLK)
            logo(cr, x + w / 2, y + h - 70, 220)
        elif k == 'recordar':
            g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, 0.12, 0.12, 0.2); g.add_color_stop_rgb(1, 0.45, 0.1, 0.12); cr.rectangle(x, y, w, h); cr.set_source(g); cr.fill()
            txt(cr, '9:41', x + w / 2, y + 220, 110, WHT); txt(cr, 'viernes, 18 de diciembre', x + w / 2, y + 270, 24, WHT, a=0.8)
            for j, (ti, me) in enumerate([('Barbería Estilo', 'Ya te toca tu corte. ¿Reservamos?'), ('Barbería Estilo', 'Te falta 1 sello para el 50%')]):
                ap = ease((q - 0.4 - j * 1.1) / 0.45)
                if ap <= 0: continue
                ny = y + 360 + j * 160 - (1 - ap) * 60
                rrect(cr, x + 24, ny, w - 48, 136, 26); rgb(WHT, cr, 0.93 * ap); cr.fill()
                rrect(cr, x + 44, ny + 24, 56, 56, 14); rgb(RED, cr, ap); cr.fill(); tijera(cr, x + 72, ny + 52, 0.6, ap)
                txt(cr, ti, x + 116, ny + 52, 24, BLK, 'l', ap); txt(cr, 'ahora', x + w - 44, ny + 52, 18, GRY, 'r', ap)
                txt(cr, me, x + 44, ny + 112, 24, (0.2, 0.2, 0.22), 'l', ap)
        cr.restore()
    elif k == 'feliz':
        chip(cr, HW / 2, 1050, 'PAGÓ EL 50%', GOLD, a, BLK)
        stamp = back(cl((q - 0.3) / 0.5))
        cr.save(); cr.translate(HW / 2 + 150, 900); cr.rotate(-0.25); cr.scale(stamp, stamp)
        cr.arc(0, 0, 70, 0, 2 * math.pi); rgb(RED, cr, a); cr.fill(); txt(cr, '-50%', 0, 14, 40, WHT, a=a); cr.restore()
    elif k == 'like':
        rgb(BLK, cr, 0.35 * a); cr.rectangle(0, 0, W, H); cr.fill()
        s = back(cl(q / 0.5)) * (1 + 0.05 * math.sin(q * 8))
        cr.save(); cr.translate(W / 2, 900); cr.scale(s, s)
        cr.arc(0, 0, 190, 0, 2 * math.pi); rgb(RED, cr); cr.fill()
        pulgar(cr); cr.restore()
        txt(cr, 'DALE LIKE', W / 2, 1180, 76, WHT, a=a)
    elif k == 'cierre':
        rgb(WHT, cr, 0.9 * a); rrect(cr, 90, 640, W - 180, 520, 40); cr.fill()
        logo(cr, W / 2, 740, 440, a)
        txt(cr, 'Crea GRATIS la portada', W / 2, 880, 50, BLK, a=a); txt(cr, 'de tu negocio', W / 2, 942, 50, BLK, a=a)
        chip(cr, W / 2, 1060, 'QR DE FIDELIDAD + SELLOS', RED, ease((q - 0.6) / 0.4))

def chip(cr, x, y, s, c, a, tc=WHT):
    if a <= 0: return
    font(cr, 42); e = ext(cr, s); w = e.width + 70
    cr.save(); cr.translate(x, y); sc = 0.7 + 0.3 * back(a); cr.scale(sc, sc)
    rrect(cr, -w / 2, -42, w, 84, 42); rgb(c, cr, a); cr.fill(); txt(cr, s, 0, 15, 42, tc, a=a); cr.restore()

def tijera(cr, x, y, s=1.0, a=1.0):
    for sg in (1, -1):
        line(cr, [(x - 4 * s, y), (x + 26 * s, y + sg * 16 * s)], 7 * s, WHT, a)
        cr.arc(x - 14 * s, y - sg * 12 * s, 10 * s, 0, 2 * math.pi); rgb(WHT, cr, a); cr.set_line_width(5 * s); cr.stroke()

def corazon(cr, x, y, r):
    cr.move_to(x, y + r); cr.curve_to(x - r * 2, y - r * 0.2, x - r, y - r * 1.6, x, y - r * 0.5); cr.curve_to(x + r, y - r * 1.6, x + r * 2, y - r * 0.2, x, y + r)
    rgb(RED, cr); cr.fill()

def pulgar(cr):
    cr.move_to(-90, -10); cr.line_to(-40, -10); cr.line_to(-40, 110); cr.line_to(-90, 110); cr.close_path(); rgb(WHT, cr); cr.fill()
    cr.move_to(-28, -10); cr.line_to(10, -70); cr.curve_to(22, -110, 56, -100, 50, -60); cr.line_to(40, -20); cr.line_to(100, -20)
    cr.curve_to(130, -20, 130, 10, 112, 20); cr.curve_to(130, 34, 124, 56, 106, 60); cr.curve_to(120, 72, 112, 92, 96, 96)
    cr.curve_to(104, 110, 94, 120, 80, 120); cr.line_to(-28, 120); cr.close_path(); rgb(WHT, cr); cr.fill()

# ---------------- subtítulos ----------------
def subtitulo(cr, tt, e):
    subs = e['sub']; q = tt - e['t0']
    if q < 0: return
    i = min(len(subs) - 1, int(q / (e['vd'] / len(subs))))
    s = subs[i]; a = ease((q - i * e['vd'] / len(subs)) / 0.18)
    partes = s.split('*'); size = 50
    font(cr, size); tot = sum(ext(cr, p).x_advance for p in partes)
    while tot > W - 120 and size > 30: size -= 2; font(cr, size); tot = sum(ext(cr, p).x_advance for p in partes)
    y = 1745
    rrect(cr, W / 2 - tot / 2 - 30, y - size - 18, tot + 60, size + 52, 26); rgb(WHT, cr, 0.94 * a); cr.fill()
    x = W / 2 - tot / 2
    for j, p in enumerate(partes):
        cr.move_to(x, y); rgb(RED if j % 2 else BLK, cr, a); cr.show_text(p); x += ext(cr, p).x_advance

def etiquetas(cr):
    for i, (s, c) in enumerate([('CON SUMIAGO', RED), ('SIN SUMIAGO', (0.3, 0.3, 0.32))]):
        cx = HW / 2 + i * HW
        rrect(cr, cx - 200, 40, 400, 120, 18); rgb(WHT, cr); cr.fill_preserve(); rgb(BLK, cr); cr.set_line_width(5); cr.stroke()
        txt(cr, s.split()[0], cx, 92, 40, BLK); txt(cr, s.split()[1], cx, 140, 44, c)

def cuadro(tt, surf):
    cr = cairo.Context(surf)
    rgb((0.86, 0.84, 0.8), cr); cr.paint()
    e = esc_en(tt)
    barberia(cr, 0, 'izq', tt, e); barberia(cr, HW, 'der', tt, e)
    rgb(BLK, cr); cr.rectangle(HW - 5, 0, 10, H); cr.fill()
    etiquetas(cr)
    # destello verde cuando entra un corte nuevo en la de Sumiago
    tarjeta(cr, tt, e)
    if not os.environ.get('SIN_SUB'):
        subtitulo(cr, tt, e)
        if e['k'] not in ('cierre',): logo(cr, W / 2, 1870, 230, 0.95)
    # fundido al inicio y al final
    f = min(cl(tt / 0.4), cl((TOTAL - tt) / 0.5))
    if f < 1: rgb(BLK, cr, 1 - f); cr.rectangle(0, 0, W, H); cr.fill()

LOGO = cairo.ImageSurface.create_from_png(os.path.join(AQUI, 'logo-sumiago.png'))

if __name__ == '__main__':
    modo = sys.argv[1] if len(sys.argv) > 1 else 'info'
    if modo == 'info':
        print(json.dumps({'TOTAL': TOTAL, 'escenas': [(e['k'], round(e['t0'], 2), round(e['t1'], 2)) for e in ESC]})); sys.exit()
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    if modo == 'still':
        for s in sys.argv[2:]:
            cuadro(float(s), surf); surf.write_to_png(os.path.join(SAL, f'still_{s}.png'))
        sys.exit()
    a = int(sys.argv[2]) if len(sys.argv) > 2 else 0; b = int(sys.argv[3]) if len(sys.argv) > 3 else int(math.ceil(TOTAL * FPS))
    out = sys.argv[4] if len(sys.argv) > 4 else os.path.join(SAL, 'v.mp4')
    tmp = out[:-4] + '.tmp.mp4'
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for f in range(a, b):
        cuadro(f / FPS, surf); surf.flush(); ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close()
    if ff.wait() == 0: os.replace(tmp, out)
