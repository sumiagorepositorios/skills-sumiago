"""Sumiago · Tareas Diarias · Día 102 — "Gastos hormiga". 1080x1920, 30 fps.
Uso: python hormiga.py info | still t1 t2 ... | F0 F1 salida.mp4"""
import cairocffi as cairo, math, json, subprocess, sys, random, wave, os
import numpy as np

W, H, FPS = 1080, 1920, 30
_sc = cairo.Context.scale
def _safe_scale(self, sx, sy=None):
    sy = sx if sy is None else sy
    _sc(self, sx if abs(sx) > 1e-4 else 1e-4, sy if abs(sy) > 1e-4 else 1e-4)
cairo.Context.scale = _safe_scale

RED = (0.90, 0.15, 0.18); DRED = (0.55, 0.05, 0.08); BLK = (0.07, 0.07, 0.08); CHAR = (0.13, 0.13, 0.15)
WHT = (1, 1, 1); GRY = (0.55, 0.56, 0.6); LGRY = (0.88, 0.88, 0.9); GOLD = (1.0, 0.76, 0.12); DGOLD = (0.8, 0.52, 0.04)
SKIN = (0.96, 0.78, 0.62); FONT = "Inter Black"

# ---------------- tiempos ----------------
L = json.load(open('guion.json')); VOZ = 'voz'
def wavdur(f): w = wave.open(f); return w.getnframes() / w.getframerate()
def wavdata(f):
    w = wave.open(f); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768; return a, w.getframerate()
DUR = [wavdur(f'{VOZ}/l{i:02d}.wav') for i in range(len(L))]
GAP = {5: 0.6, 6: 0.55, 10: 0.5, 12: 0.4}
S = []; t = 0.4
for i, d in enumerate(DUR): S.append(t); t += d + GAP.get(i, 0.32)
E = [S[i] + DUR[i] for i in range(len(L))]
TOTAL = E[-1] + 3.2

PUN = ',:.…?'
def align(i):
    """Tiempos de palabra: pausas reales del audio en la puntuación + reparto por letras."""
    a, sr = wavdata(f'{VOZ}/l{i:02d}.wav'); hop = int(0.01 * sr)
    rms = np.array([np.sqrt(np.mean(a[k:k + hop] ** 2)) for k in range(0, len(a) - hop, hop)])
    sil = rms < rms.max() * 0.08; runs = []; k = 0
    while k < len(sil):
        if sil[k]:
            j = k
            while j < len(sil) and sil[j]: j += 1
            if j - k >= 8 and k > 5 and j < len(sil) - 3: runs.append((k * 0.01, j * 0.01))
            k = j
        else: k += 1
    ws = L[i]['t'].split(); brk = [n for n, x in enumerate(ws[:-1]) if x[-1] in PUN]
    runs = sorted(sorted(runs, key=lambda r: r[0] - r[1])[:len(brk)])
    if len(runs) < len(brk): brk = sorted(sorted(brk, key=lambda n: (ws[n][-1] not in '.:?…', n))[:len(runs)])
    segs = []; s0 = 0.0; b0 = 0
    for bi, r in zip(brk, runs): segs.append((b0, bi + 1, s0, r[0])); b0 = bi + 1; s0 = r[1]
    segs.append((b0, len(ws), s0, DUR[i])); out = []
    for a0, a1, t0, t1 in segs:
        part = ws[a0:a1]; tot = sum(len(x) + 2 for x in part); tt = t0
        for x in part: out.append((x, S[i] + tt)); tt += (len(x) + 2) / tot * (t1 - t0)
    return out
WORDS = [align(i) for i in range(len(L))]
def wt(i, sub, n=0):
    k = 0
    for w, s in WORDS[i]:
        if sub in w.lower():
            if k == n: return s
            k += 1
    return S[i]
CHUNKS = []
for i in range(len(L)):
    ch = []; cur = []
    for j, (w, s) in enumerate(WORDS[i]):
        cur.append(j)
        if w[-1] in PUN or len(cur) >= 3: ch.append(cur); cur = []
    if cur: ch.append(cur)
    CHUNKS.append(ch)
HL = ('547', 'adelantado', 'pensarías', 'día', 'exactamente', 'snack', 'suscripciones', 'baratas', 'hormiga', 'sueldo', 'like',
      '1.825', 'año', 'café', 'banco', 'súmalos', 'pena', 'sumiago', 'ingresos', 'nómada', 'perfil', 'centavos')

# ---------------- utilidades ----------------
def clamp(x, a=0, b=1): return max(a, min(b, x))
def p(t, a, b): return clamp((t - a) / (b - a)) if b != a else float(t >= a)
def eo(x): return 1 - (1 - x) ** 3
def eio(x): return 3 * x * x - 2 * x * x * x
def eb(x):
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    c1 = 1.9; c3 = c1 + 1; return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def lerp(a, b, k): return a + (b - a) * k
def col(ctx, c, a=1.0): ctx.set_source_rgba(c[0], c[1], c[2], a)
def rr(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2); ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()
def frr(ctx, x, y, w, h, r, c, a=1): rr(ctx, x, y, w, h, r); col(ctx, c, a); ctx.fill()
def circ(ctx, x, y, r, c, a=1): ctx.new_sub_path(); ctx.arc(x, y, max(r, 0.1), 0, 2 * math.pi); col(ctx, c, a); ctx.fill()
def ell(ctx, x, y, rx, ry, c, a=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.new_sub_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); col(ctx, c, a); ctx.fill()
def ring(ctx, x, y, r, c, lw, a=1): ctx.new_sub_path(); ctx.arc(x, y, r, 0, 2 * math.pi); col(ctx, c, a); ctx.set_line_width(lw); ctx.stroke()
def font(ctx, size, f=FONT): ctx.select_font_face(f, 0, 1); ctx.set_font_size(size)
def tw(ctx, s, size, f=FONT): font(ctx, size, f); return ctx.text_extents(s)[4]
def text(ctx, s, x, y, size, c=WHT, align='c', a=1, f=FONT):
    font(ctx, size, f); w = ctx.text_extents(s)[4]
    xx = x - w / 2 if align == 'c' else (x - w if align == 'r' else x)
    ctx.move_to(xx, y + size * 0.36); col(ctx, c, a); ctx.show_text(s)
def stext(ctx, s, x, y, size, c=WHT, sc=BLK, lw=10, a=1):
    font(ctx, size); w = ctx.text_extents(s)[4]; ctx.move_to(x - w / 2, y + size * 0.36); ctx.text_path(s)
    col(ctx, sc, a); ctx.set_line_width(lw); ctx.set_line_join(1); ctx.stroke_preserve(); col(ctx, c, a); ctx.fill()
def pop_in(ctx, x, y, k): ctx.translate(x, y); ctx.scale(max(1e-3, k), max(1e-3, k))
def tap(ctx, x, y, k):
    if k <= 0 or k >= 1: return
    ring(ctx, x, y, 30 + 70 * k, WHT, 8 * (1 - k), 1 - k); circ(ctx, x, y, 30, WHT, 0.7 * (1 - k))

def tag(ctx, x, y, top, big, k, size=64, bg=BLK, fg=WHT, acc=RED):
    """Etiqueta de precio que crece con rebote."""
    if k <= 0: return
    ctx.save(); pop_in(ctx, x, y, eb(k))
    w = max(tw(ctx, big, size), tw(ctx, top, size * 0.34)) + 60; h = size * 1.05 + (size * 0.5 if top else 0) + 26
    frr(ctx, -w / 2 - 6, -h / 2 - 6, w + 12, h + 12, 22, acc); frr(ctx, -w / 2, -h / 2, w, h, 18, bg)
    if top:
        text(ctx, top, 0, -h / 2 + size * 0.42, size * 0.34, (0.75, 0.75, 0.78)); text(ctx, big, 0, size * 0.28, size, fg)
    else: text(ctx, big, 0, 0, size, fg)
    ctx.restore()

def reveal(ctx, s, x, y, size, k, c=WHT, bg=RED):
    """Texto que sube desde detrás de una máscara (sobre una pastilla)."""
    if k <= 0: return
    w = tw(ctx, s, size) + 56; h = size * 1.5
    bw = w * eo(p(k, 0, 0.45))
    frr(ctx, x - bw / 2, y - h / 2, bw, h, h * 0.3, bg)
    ctx.save(); ctx.rectangle(x - w / 2, y - h / 2, w, h); ctx.clip()
    dy = (1 - eo(p(k, 0.25, 1))) * h; text(ctx, s, x, y + dy, size, c); ctx.restore()

# ---------------- objetos ----------------
def coin(ctx, x, y, r, a=1):
    circ(ctx, x, y, r, DGOLD, a); circ(ctx, x, y, r * 0.84, GOLD, a); text(ctx, "$", x, y, r * 1.05, DGOLD, a=a)
def coin_side(ctx, x, y, w, a=1):
    frr(ctx, x - w / 2, y - w * 0.11, w, w * 0.22, w * 0.11, DGOLD, a); ell(ctx, x, y - w * 0.08, w / 2, w * 0.12, GOLD, a)
def stack(ctx, x, yb, w, h):
    """Columna de monedas vista de lado."""
    if h <= 0: return
    frr(ctx, x - w / 2, yb - h, w, h, 8, DGOLD)
    ctx.save(); ctx.rectangle(x - w / 2, yb - h, w, h); ctx.clip()
    for yy in np.arange(yb, yb - h, -w * 0.16): ctx.rectangle(x - w / 2, yy - 3, w, 3); col(ctx, (0.68, 0.42, 0.02)); ctx.fill()
    ctx.rectangle(x - w / 2 + w * 0.12, yb - h, w * 0.16, h); col(ctx, (1, 0.88, 0.45), 0.6); ctx.fill(); ctx.restore()
    ell(ctx, x, yb - h, w / 2, w * 0.13, GOLD)
def fly(ctx, x0, y0, x1, y1, k, r=30, h=200):
    if k <= 0 or k >= 1: return
    q = eio(k); coin(ctx, lerp(x0, x1, q), lerp(y0, y1, q) - math.sin(q * math.pi) * h, r)

def cup(ctx, x, y, s, t=None, a=1):
    """Taza de café con plato (y = base del plato)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ell(ctx, 0, 0, 120, 22, (0.82, 0.82, 0.85), a); ell(ctx, 0, -6, 104, 16, WHT, a)
    ring_ = (0, -80); ctx.new_sub_path(); ctx.arc(78, -70, 30, -1.4, 1.4); col(ctx, WHT, a); ctx.set_line_width(14); ctx.stroke()
    ctx.move_to(-82, -130); ctx.line_to(82, -130); ctx.curve_to(80, -40, 50, -8, 0, -8); ctx.curve_to(-50, -8, -80, -40, -82, -130); ctx.close_path()
    col(ctx, WHT, a); ctx.fill()
    ctx.save(); ctx.move_to(-82, -130); ctx.line_to(82, -130); ctx.curve_to(80, -40, 50, -8, 0, -8); ctx.curve_to(-50, -8, -80, -40, -82, -130); ctx.clip()
    ctx.rectangle(-90, -100, 180, 24); col(ctx, RED, a); ctx.fill()
    ctx.rectangle(-90, -130, 30, 130); col(ctx, (0.85, 0.85, 0.88), a * 0.5); ctx.fill(); ctx.restore()
    ell(ctx, 0, -130, 82, 15, (0.88, 0.88, 0.9), a); ell(ctx, 0, -128, 72, 11, (0.36, 0.2, 0.1), a)
    if t is not None:
        ctx.set_line_cap(1)
        for j in range(3):
            ph = (t * 0.6 + j / 3) % 1; xx = (j - 1) * 34
            ctx.move_to(xx, -150 - ph * 120)
            for q in range(1, 9): ctx.line_to(xx + math.sin(q * 0.8 + t * 3 + j) * 10, -150 - ph * 120 - q * 9)
            col(ctx, WHT, a * 0.55 * math.sin(ph * math.pi)); ctx.set_line_width(9); ctx.stroke()
    ctx.restore()
_CUP = {}
def cup_sprite():
    if 'c' in _CUP: return _CUP['c']
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 140, 110); c = cairo.Context(s); cup(c, 64, 100, 0.48); _CUP['c'] = s; return s
def mini_cup(ctx, x, y, s=1, a=1):
    sp = cup_sprite(); ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.set_source_surface(sp, -64, -100); ctx.paint_with_alpha(a); ctx.restore()

def snack(ctx, x, y, s=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-85, -230); ctx.line_to(85, -230); ctx.line_to(95, 0); ctx.line_to(-95, 0); ctx.close_path(); col(ctx, RED); ctx.fill()
    for xx in range(-80, 90, 16): ctx.move_to(xx, -230); ctx.line_to(xx + 8, -244); ctx.line_to(xx + 16, -230); col(ctx, RED); ctx.fill()
    frr(ctx, -70, -205, 140, 44, 10, WHT); text(ctx, "SNACK", 0, -183, 34, RED)
    circ(ctx, 0, -95, 52, WHT)
    for dx, dy in ((-18, -10), (16, -18), (2, 16), (-20, 22), (22, 14)): ell(ctx, dx, -95 + dy, 16, 11, GOLD)
    ctx.restore()
def phone_premium(ctx, x, y, s=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    frr(ctx, -85, -300, 170, 300, 26, BLK); frr(ctx, -74, -286, 148, 272, 18, (0.16, 0.16, 0.19))
    circ(ctx, 0, -180, 42, RED); col(ctx, WHT); ctx.move_to(-12, -202); ctx.line_to(22, -180); ctx.line_to(-12, -158); ctx.close_path(); ctx.fill()
    text(ctx, "PREMIUM", 0, -110, 24, WHT); text(ctx, "cada mes", 0, -80, 18, GRY, f="Inter")
    ctx.restore()
def bag(ctx, x, y, s=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_sub_path(); ctx.arc(-35, -190, 26, math.pi, 0); col(ctx, (0.4, 0.27, 0.15)); ctx.set_line_width(9); ctx.stroke()
    ctx.new_sub_path(); ctx.arc(35, -190, 26, math.pi, 0); ctx.stroke()
    frr(ctx, -100, -190, 200, 190, 10, (0.82, 0.66, 0.46)); ctx.rectangle(-100, -120, 200, 48); col(ctx, RED); ctx.fill()
    text(ctx, "OFERTA", 0, -96, 34, WHT); ctx.restore()

def ant(ctx, x, y, s, ph, carry=True, face=1):
    """Hormiga caminando (y = suelo) con moneda encima."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * face, s)
    col(ctx, BLK); ctx.set_line_width(4); ctx.set_line_cap(1)
    for k in range(3):
        sw = math.sin(ph + k * 2.1) * 8
        for sg in (-1, 1):
            bx = -22 + k * 22; ctx.move_to(bx, -18); ctx.line_to(bx + sg * 4 + sw * sg, -8); ctx.line_to(bx + sg * 8 + sw, 0); ctx.stroke()
    ell(ctx, -30, -22, 18, 13, BLK); ell(ctx, 0, -22, 12, 10, BLK); ell(ctx, 26, -26, 13, 12, BLK)
    ctx.move_to(32, -36); ctx.line_to(44, -54); ctx.move_to(28, -36); ctx.line_to(34, -56); ctx.set_line_width(3); ctx.stroke()
    circ(ctx, 31, -29, 3, WHT)
    if carry: coin(ctx, -4, -52, 22)
    ctx.restore()

# ---------------- personaje ----------------
CAP = RED; HOOD = CHAR; PANTS = (0.24, 0.27, 0.35); HAIR = (0.22, 0.14, 0.08)
def chico(ctx, x, yf, sc, mood='normal', arm=None, t=0, look=0):
    """Chico de gorra roja y buzo negro. arm: None | 'wave' | 'thumb' | 'cup' | 'point' | 'think'."""
    ctx.save(); ctx.translate(x, yf); ctx.scale(sc, sc)
    br = math.sin(t * 2.2) * 2.5
    for sg in (-1, 1):
        frr(ctx, sg * 30 - 21, -190, 42, 180, 16, PANTS); frr(ctx, sg * 30 - 28 + sg * 6, -22, 62, 30, 14, WHT)
        ctx.rectangle(sg * 30 - 28 + sg * 6, -2, 62, 6); col(ctx, (0.75, 0.75, 0.78)); ctx.fill()
    ctx.translate(0, br * 0.4)
    # brazo trasero
    ctx.save(); ctx.translate(-66, -370); ctx.rotate(0.12); frr(ctx, -20, 0, 40, 165, 20, HOOD); circ(ctx, 0, 172, 18, SKIN); ctx.restore()
    frr(ctx, -78, -400, 156, 230, 52, HOOD)
    ctx.move_to(-78, -230); ctx.line_to(78, -230); ctx.line_to(78, -186); ctx.line_to(-78, -186); ctx.close_path(); col(ctx, (0.1, 0.1, 0.12)); ctx.fill()
    frr(ctx, -46, -300, 92, 60, 16, (0.17, 0.17, 0.2))
    col(ctx, RED); ctx.set_line_width(5); ctx.set_line_cap(1)
    for sg in (-1, 1): ctx.move_to(sg * 16, -392); ctx.line_to(sg * 18, -330); ctx.stroke()
    # brazo delantero
    ctx.save(); ctx.translate(66, -370)
    if arm == 'wave': ctx.rotate(-2.5 + math.sin(t * 9) * 0.35)
    elif arm == 'thumb': ctx.rotate(-1.9)
    elif arm == 'cup': ctx.rotate(-0.9)
    elif arm == 'point': ctx.rotate(-1.35)
    elif arm == 'think': ctx.rotate(-2.75)
    else: ctx.rotate(-0.12)
    frr(ctx, -20, 0, 40, 165, 20, HOOD); circ(ctx, 0, 172, 19, SKIN)
    if arm == 'thumb': frr(ctx, -6, 172, 12, 40, 6, SKIN)
    if arm == 'cup':
        ctx.save(); ctx.translate(0, 200); ctx.rotate(0.9); cup(ctx, 10, 40, 0.38, t); ctx.restore()
    ctx.restore()
    # cabeza
    frr(ctx, -20, -430, 40, 36, 10, SKIN)
    hx, hy = look * 6, -500
    circ(ctx, hx - 62, hy + 8, 14, SKIN); circ(ctx, hx + 62, hy + 8, 14, SKIN)
    circ(ctx, hx, hy, 64, SKIN)
    ctx.new_sub_path(); ctx.arc(hx, hy - 4, 65, math.pi * 0.98, math.pi * 2.02); ctx.close_path(); col(ctx, HAIR); ctx.fill()
    ctx.new_sub_path(); ctx.arc(hx, hy - 16, 68, math.pi, 2 * math.pi); ctx.close_path(); col(ctx, CAP); ctx.fill()
    frr(ctx, hx - 72, hy - 26, 144, 18, 9, (0.7, 0.08, 0.12)); frr(ctx, hx + 10, hy - 30, 90, 16, 8, (0.75, 0.1, 0.14))
    circ(ctx, hx, hy - 84, 7, (0.7, 0.08, 0.12)); frr(ctx, hx - 14, hy - 66, 28, 22, 6, WHT); text(ctx, "S", hx, hy - 55, 18, RED)
    blink = (t % 3.7) < 0.12
    ex = hx + look * 4
    for sg in (-1, 1):
        if blink: ctx.rectangle(ex + sg * 22 - 7, hy + 6, 14, 3); col(ctx, BLK); ctx.fill()
        else: ell(ctx, ex + sg * 22, hy + 6, 6, 8 if mood != 'surprised' else 10, BLK)
    col(ctx, (0.25, 0.15, 0.08)); ctx.set_line_width(5); ctx.set_line_cap(1)
    for sg in (-1, 1):
        if mood == 'sad': ctx.move_to(ex + sg * 34, hy - 8); ctx.line_to(ex + sg * 12, hy - 16)
        elif mood == 'surprised': ctx.move_to(ex + sg * 32, hy - 20); ctx.line_to(ex + sg * 12, hy - 22)
        elif mood == 'think': ctx.move_to(ex + sg * 32, hy - 12 - (sg + 1) * 4); ctx.line_to(ex + sg * 12, hy - 14)
        else: ctx.move_to(ex + sg * 32, hy - 12); ctx.line_to(ex + sg * 12, hy - 14)
        ctx.stroke()
    my = hy + 34; c2 = (0.45, 0.12, 0.12)
    if mood == 'happy':
        ctx.move_to(ex - 22, my - 4); ctx.curve_to(ex - 14, my + 20, ex + 14, my + 20, ex + 22, my - 4); ctx.close_path(); col(ctx, c2); ctx.fill()
    elif mood == 'surprised': ell(ctx, ex, my + 4, 10, 13, c2)
    elif mood == 'sad':
        ctx.new_sub_path(); ctx.arc(ex, my + 14, 15, math.pi + 0.5, 2 * math.pi - 0.5); col(ctx, c2); ctx.set_line_width(5); ctx.stroke()
    elif mood == 'think': ctx.move_to(ex - 6, my + 2); ctx.line_to(ex + 16, my - 3); col(ctx, c2); ctx.set_line_width(5); ctx.stroke()
    else:
        ctx.new_sub_path(); ctx.arc(ex, my - 6, 14, 0.4, math.pi - 0.4); col(ctx, c2); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()

# ---------------- fondos (en caché) ----------------
_BG = {}
def cached(key, fn):
    if key not in _BG:
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); fn(c); _BG[key] = s
    return _BG[key]
def _stage(c):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.09, 0.02, 0.03); g.add_color_stop_rgb(0.6, 0.16, 0.03, 0.05); g.add_color_stop_rgb(1, 0.05, 0.04, 0.05)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    c.rectangle(0, 1250, W, 670); col(c, (0.1, 0.09, 0.1)); c.fill(); c.rectangle(0, 1250, W, 8); col(c, RED, 0.6); c.fill()
def _cafe(c):
    g = cairo.LinearGradient(0, 0, 0, 1000); g.add_color_stop_rgb(0, 0.95, 0.93, 0.9); g.add_color_stop_rgb(1, 0.9, 0.88, 0.85)
    c.rectangle(0, 0, W, 1000); c.set_source(g); c.fill()
    for xx in range(-40, W, 160): c.rectangle(xx, 0, 70, 1000); col(c, (0.92, 0.9, 0.87)); c.fill()
    frr(c, -30, 330, 330, 150, 16, RED); text(c, "CAFÉ", 135, 405, 84, WHT)
    frr(c, 770, 300, 260, 26, 6, (0.3, 0.2, 0.15))
    for k, cc in enumerate([RED, CHAR, WHT, RED]): mini_cup(c, 810 + k * 60, 300, 0.75)
    c.rectangle(0, 1000, W, 920); col(c, DRED); c.fill()
    for xx in range(30, W, 220): frr(c, xx, 1060, 180, 380, 14, (0.48, 0.04, 0.07))
    frr(c, -20, 960, W + 40, 60, 10, BLK); c.rectangle(0, 1450, W, 470); col(c, (0.12, 0.1, 0.1)); c.fill()
    c.rectangle(0, 1450, W, 8); col(c, RED, 0.5); c.fill()
def _room(c):
    g = cairo.LinearGradient(0, 0, 0, 1100); g.add_color_stop_rgb(0, 0.95, 0.94, 0.92); g.add_color_stop_rgb(1, 0.9, 0.89, 0.87)
    c.rectangle(0, 0, W, 1100); c.set_source(g); c.fill()
    frr(c, 560, 200, 460, 560, 14, WHT)
    g2 = cairo.LinearGradient(0, 220, 0, 740); g2.add_color_stop_rgb(0, 0.62, 0.78, 0.93); g2.add_color_stop_rgb(1, 0.86, 0.92, 0.97)
    c.rectangle(580, 220, 420, 520); c.set_source(g2); c.fill()
    random.seed(4)
    for k in range(9):
        bh = 120 + random.random() * 260; c.rectangle(580 + k * 47, 740 - bh, 43, bh); col(c, (0.66, 0.72, 0.82)); c.fill()
        for wy in range(int(740 - bh + 16), 730, 30): c.rectangle(590 + k * 47, wy, 8, 12); c.rectangle(606 + k * 47, wy, 8, 12); col(c, (0.85, 0.88, 0.93)); c.fill()
    c.rectangle(786, 220, 10, 520); col(c, WHT); c.fill(); c.rectangle(580, 476, 420, 10); c.fill()
    c.rectangle(0, 0, 70, 1100); col(c, RED); c.fill(); c.rectangle(70, 0, 14, 1100); col(c, DRED); c.fill()
    for k, a in enumerate((-0.7, -0.35, 0, 0.35, 0.7)):
        c.save(); c.translate(250, 700); c.rotate(a); c.scale(20, 80); c.new_sub_path(); c.arc(0, -1, 1, 0, 6.3); c.restore(); col(c, (0.2, 0.5, 0.3)); c.fill()
    frr(c, 210, 690, 80, 90, 12, CHAR); frr(c, 140, 780, 240, 18, 6, (0.4, 0.28, 0.2))
    frr(c, 140, 130, 240, 270, 10, BLK); frr(c, 155, 145, 210, 240, 6, WHT)
    circ(c, 260, 235, 55, RED); text(c, "$", 260, 235, 64, WHT); text(c, "AHORRA", 260, 335, 32, BLK)
    c.rectangle(0, 1100, W, 820); col(c, (0.58, 0.42, 0.3)); c.fill()
    for k in range(14): c.rectangle(0, 1100 + k * 60, W, 3); col(c, (0.5, 0.36, 0.25)); c.fill()
def bg_stage(ctx): ctx.set_source_surface(cached('stage', _stage), 0, 0); ctx.paint()
def bg_cafe(ctx): ctx.set_source_surface(cached('cafe', _cafe), 0, 0); ctx.paint()
def bg_room(ctx): ctx.set_source_surface(cached('room', _room), 0, 0); ctx.paint()
def spot(ctx, x, a=0.16, top=-50, bot=1260, w=340):
    g = cairo.LinearGradient(0, top, 0, bot); g.add_color_stop_rgba(0, 1, 1, 0.95, a); g.add_color_stop_rgba(1, 1, 1, 0.95, a * 0.3)
    ctx.move_to(x - 40, top); ctx.line_to(x + 40, top); ctx.line_to(x + w / 2, bot); ctx.line_to(x - w / 2, bot); ctx.close_path(); ctx.set_source(g); ctx.fill()
    ell(ctx, x, bot, w / 2, 26, (1, 1, 0.95), a * 1.4)
def lamp(ctx, x, y, sw=0):
    ctx.save(); ctx.translate(x, 0); ctx.rotate(sw)
    ctx.rectangle(-3, 0, 6, y); col(ctx, BLK); ctx.fill()
    ctx.move_to(-110, y + 70); ctx.line_to(110, y + 70); ctx.line_to(40, y); ctx.line_to(-40, y); ctx.close_path(); col(ctx, RED); ctx.fill()
    ell(ctx, 0, y + 72, 60, 12, (1, 0.95, 0.7)); ctx.restore()
def table(ctx, y=1060):
    frr(ctx, -40, y, W + 80, 44, 10, (0.36, 0.22, 0.14)); ctx.rectangle(0, y + 44, W, 20); col(ctx, (0.28, 0.17, 0.11)); ctx.fill()
def counter_front(ctx):
    ctx.save(); ctx.rectangle(-400, 1000, W + 800, 920); ctx.clip(); ctx.set_source_surface(cached('cafe', _cafe), 0, 0); ctx.paint()
    ctx.rectangle(-400, 1000, 400, 920); ctx.rectangle(W, 1000, 400, 920); col(ctx, DRED); ctx.fill(); ctx.restore()
    frr(ctx, -400, 980, W + 800, 50, 8, BLK)
def register(ctx, x, y):
    frr(ctx, x - 80, y - 110, 160, 110, 14, CHAR); frr(ctx, x - 60, y - 96, 120, 50, 8, (0.3, 0.85, 0.55))
    text(ctx, "$1,50", x, y - 71, 30, BLK); frr(ctx, x - 70, y - 160, 140, 54, 10, (0.2, 0.2, 0.23)); ctx.rectangle(x - 40, y - 140, 80, 6); col(ctx, BLK); ctx.fill()

# ---------------- subtítulos ----------------
CAP_Y = 1440
def captions(ctx, t):
    li = None
    for i in range(len(L)):
        if S[i] - 0.05 <= t < (S[i + 1] - 0.05 if i + 1 < len(L) else E[i] + 0.6): li = i
    if li is None or t > E[li] + 0.5: return
    ws = WORDS[li]; wi = max([j for j, (w, s) in enumerate(ws) if s <= t] or [0])
    chunk = next(c for c in CHUNKS[li] if wi in c); shown = [j for j in chunk if j <= wi]
    size = 74; words = [ws[j][0].upper() for j in shown]
    widths = [tw(ctx, w, size) for w in words]; gap = 22; total = sum(widths) + gap * (len(shown) - 1)
    if total > W - 80: size = int(size * (W - 80) / total); widths = [tw(ctx, w, size) for w in words]; total = sum(widths) + gap * (len(shown) - 1)
    x = W / 2 - total / 2
    for j, word, w in zip(shown, words, widths):
        age = t - ws[j][1]; k = eb(p(age, 0, 0.2)); a = p(age, 0, 0.08)
        hl = any(h in word.lower() for h in HL)
        ctx.save(); ctx.rectangle(x - 30, CAP_Y - 70, w + 60, 140); ctx.clip()
        dy = (1 - eo(p(age, 0, 0.22))) * 90
        ctx.translate(x + w / 2, CAP_Y + dy)
        if hl:
            bw = (w + 26) * eo(p(age, 0.05, 0.25)); frr(ctx, -bw / 2, -size * 0.62, bw, size * 1.24, 14, RED, a)
        stext(ctx, word, 0, 0, size, WHT, BLK, 12 if not hl else 0.1, a)
        ctx.restore(); x += w + gap

# ---------------- escenas ----------------
LOGO = cairo.ImageSurface.create_from_png('logo.png'); LOGOD = cairo.ImageSurface.create_from_png('logo_dark.png')
def logo(ctx, x, y, width, a=1, dark=False):
    LG = LOGOD if dark else LOGO; lw, lh = LG.get_width(), LG.get_height(); sc = width / lw
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc); ctx.set_source_surface(LG, -lw / 2, -lh / 2); ctx.paint_with_alpha(a); ctx.restore()

random.seed(7)
PYR = []  # pirámide de tazas: (fila, col)
for r in range(14):
    for cc in range(r + 1): PYR.append((r, cc))
FLY = [(random.uniform(-200, W + 200), random.uniform(-700, -100), random.uniform(0, 6.28), random.uniform(0.6, 1.1)) for _ in range(26)]

def sc_pyramid(ctx, t):
    """L0-L1: pirámide de 365 tazas pagadas por adelantado."""
    bg_stage(ctx); t0 = S[0]
    for x, a in ((200, 0.10), (540, 0.18), (880, 0.10)): spot(ctx, x, a)
    z = lerp(1.9, 1.0, eio(p(t, t0 + 0.2, wt(0, 'cada') - 0.2)))
    if t > S[1] - 0.2: z = lerp(1.0, 1.25, eio(p(t, S[1] - 0.2, S[1] + 0.8)))
    ctx.save(); ctx.translate(540, 1250); ctx.scale(z, z); ctx.translate(-540, -1250)
    grow = p(t, t0 + 0.1, wt(0, 'durante'))
    n = int(len(PYR) * eo(grow)); cw = 62; rh = 46
    for idx in range(n):
        r, cc = PYR[len(PYR) - 1 - idx]
        x = 540 + (cc - r / 2) * cw; y = 1250 - (13 - r) * rh
        mini_cup(ctx, x, y, 0.92)
    ctx.restore()
    for k, (x0, y0, rot, s) in enumerate(FLY):
        q = p(t, t0 + 0.3 + k * 0.1, t0 + 2.4 + k * 0.1)
        if 0 < q < 1:
            ctx.save(); ctx.translate(lerp(x0, 540 + (k % 7 - 3) * 60, eio(q)), lerp(y0, 700 + (k % 5) * 40, eio(q))); ctx.rotate(rot * (1 - q)); mini_cup(ctx, 0, 0, s); ctx.restore()
    chico(ctx, 820, 1300, 0.52 * z, 'surprised' if t > wt(0, '547') else 'normal', t=t, look=-1)
    tag(ctx, 540, 360, "POR ADELANTADO", "$547", p(t, wt(0, '547') - 0.1, wt(0, '547') + 0.35), 96)
    # nubes de pensamiento
    kb = p(t, S[1] - 0.1, S[1] + 0.3)
    if kb > 0:
        ctx.save(); pop_in(ctx, 560, 760, eb(kb))
        for dx, dy, r in ((-150, 0, 120), (0, -40, 150), (150, 0, 120), (-60, 70, 110), (80, 60, 110)): circ(ctx, dx, dy, r, WHT)
        text(ctx, "¿$547", 0, -40, 74, BLK); text(ctx, "de golpe?", 0, 50, 58, RED); ctx.restore()
        circ(ctx, 760, 960, 30 * eb(kb), WHT); circ(ctx, 800, 1030, 18 * eb(kb), WHT)

def sc_cafe_coin(ctx, t):
    """L2-L3: pagar $1,50 cada día; la columna de monedas crece hasta $547,50."""
    t2, t3 = S[2], S[3]
    ctx.save()
    bg_cafe(ctx); lamp(ctx, 540, 140, math.sin(t * 1.3) * 0.03)
    chico(ctx, 780, 1180, 1.0, 'surprised' if t > wt(3, 'exactamente') else ('happy' if t > wt(2, 'sientes') else 'normal'), t=t, look=-1)
    counter_front(ctx)
    register(ctx, 170, 985)
    # moneda que cae a la caja
    kc = p(t, t2 + 0.2, t2 + 0.9)
    if 0 < kc < 1: coin(ctx, 170 + 0 * kc, lerp(500, 860, eio(kc)), 34)
    kcup = eb(p(t, wt(2, 'día') - 0.1, wt(2, 'día') + 0.3))
    if kcup > 0: ctx.save(); pop_in(ctx, 470, 985, kcup); cup(ctx, 0, 0, 0.95, t); ctx.restore()
    # columna de monedas
    g = p(t, t3 + 0.2, wt(3, 'exactamente'))
    hcol = eio(g) * 700 + (8 if t > t3 else 0)
    if t > t3: stack(ctx, 320, 985, 120, hcol)
    for k in range(4):
        q = p(t, t3 + 0.2 + k * 0.55, t3 + 0.7 + k * 0.55)
        if 0 < q < 1: fly(ctx, 470, 860, 320, 985 - hcol - 20, q, 28, 120)
    ctx.restore()
    tag(ctx, 540, 380 - 0, "CADA DÍA", "$1,50", p(t, wt(2, 'día') - 0.1, wt(2, 'día') + 0.3) * (1 - p(t, t3 + 0.1, t3 + 0.3)), 84)
    if t > t3:
        d = int(lerp(1, 365, eio(g)))
        tag(ctx, 640, 470, "", f"DÍA {d}", p(t, t3, t3 + 0.25) * (1 - p(t, wt(3, 'exactamente') - 0.1, wt(3, 'exactamente') + 0.1)), 60)
        tag(ctx, 640, 470, "EN UN AÑO", "$547,50", p(t, wt(3, 'exactamente'), wt(3, 'exactamente') + 0.35), 100)

ITEMS = [  # (dibujo, x, precio, palabra clave, y de la etiqueta)
    ('cup', 190, '$1,50', None, 880), ('snack', 410, '$1,80', 'snack', 800), ('phone', 650, '$9,99/mes', 'suscripciones', 740), ('bag', 880, '$3', 'compritas', 820)]
def item_t(it):
    return S[4] + 0.05 if it[3] is None else wt(4, it[3]) - 0.15
def draw_item(ctx, kind, x, y, s, t):
    if kind == 'cup': cup(ctx, x, y, s * 0.85, t)
    elif kind == 'snack': snack(ctx, x, y, s)
    elif kind == 'phone': phone_premium(ctx, x, y, s)
    else: bag(ctx, x, y, s)
ANTS = [(random.uniform(0, 1), random.choice((0, 1, 2, 3))) for _ in range(9)]
def sc_table(ctx, t):
    """L4-L5: los pequeños gastos sobre la mesa y las hormigas que se llevan las monedas."""
    t4, t5 = S[4], S[5]; tsu = wt(5, 'comer') - 0.3
    if t < tsu:
        z = 1.0 + 0.12 * eio(p(t, t5, t5 + 1.5))
        ctx.save(); ctx.translate(540, 1060); ctx.scale(z, z); ctx.translate(-540, -1060)
        bg_room(ctx); table(ctx)
        for it in ITEMS:
            k = eb(p(t, item_t(it), item_t(it) + 0.35))
            if k <= 0: continue
            ctx.save(); pop_in(ctx, it[1], 1062, k); draw_item(ctx, it[0], 0, 0, 0.9, t); ctx.restore()
            tag(ctx, it[1], it[4], "", it[2], p(t, item_t(it) + 0.1, item_t(it) + 0.4), 40 if it[0] == 'phone' else 46)
        kb = p(t, wt(4, 'baratas') - 0.1, wt(4, 'baratas') + 0.3)
        if kb > 0: reveal(ctx, "¡ES BARATO!", 880, 680, 36, kb)
        # hormigas
        ka = p(t, wt(5, 'hormiga') - 0.2, E[5])
        if ka > 0:
            for n, (o, src) in enumerate(ANTS):
                q = (ka * 1.6 + o) % 1; it = ITEMS[src]
                x = lerp(it[1], -120, q) if n % 2 else lerp(it[1], W + 120, q)
                ant(ctx, x, 1060, 1.0, t * 14 + n, True, -1 if n % 2 else 1)
        ctx.restore()
        kg = p(t, wt(5, 'hormiga') - 0.25, wt(5, 'hormiga') + 0.2)
        if kg > 0:
            ctx.save(); pop_in(ctx, 540, 330, eb(kg)); frr(ctx, -330, -80, 660, 160, 30, RED); frr(ctx, -318, -68, 636, 136, 24, BLK)
            circ(ctx, -235, 0, 56, WHT); ant(ctx, -232, 28, 1.25, t * 10, False); text(ctx, "GASTOS", 60, -28, 54, WHT); text(ctx, "HORMIGA", 60, 32, 54, RED); ctx.restore()
        kn = p(t, wt(5, 'nada') - 0.1, wt(5, 'nada') + 0.3)
        if kn > 0: reveal(ctx, "PARECEN NADA", 540, 510, 40, kn, WHT, CHAR)
    else:
        # sueldo que se lo comen las hormigas
        bg_room(ctx); table(ctx)
        k = eb(p(t, tsu, tsu + 0.35)); eat = p(t, wt(5, 'comer'), E[5] + 0.4)
        hs = [520, 640, 760, 600, 480]
        for j, h in enumerate(hs):
            x = 180 + j * 180; hh = h * k * (1 - 0.55 * eio(clamp(eat * 1.3 - j * 0.06)))
            stack(ctx, x, 1060, 130, hh)
        for n in range(10):
            q = (eat * 1.4 + n * 0.1) % 1
            if eat > 0: ant(ctx, lerp(180 + (n % 5) * 180, -150 if n % 2 else W + 150, q), 1060, 1.0, t * 14 + n, True, -1 if n % 2 else 1)
        reveal(ctx, "TU SUELDO", 540, 330, 60, p(t, wt(5, 'sueldo') - 0.2, wt(5, 'sueldo') + 0.3))

def sc_like(ctx, t):
    """L6: dale like."""
    t6 = S[6]; bg_stage(ctx); spot(ctx, 540, 0.22)
    chico(ctx, 300, 1300, 0.78, 'happy', 'wave', t)
    k = eb(p(t, wt(6, 'like') - 0.3, wt(6, 'like') + 0.1))
    tl = wt(6, 'like')
    if k > 0:
        pr = 1 - 0.12 * math.sin(clamp((t - tl - 0.2) / 0.25) * math.pi)
        ctx.save(); pop_in(ctx, 740, 760, k * pr)
        liked = t > tl + 0.25
        circ(ctx, 0, 0, 150, RED if liked else WHT); ring(ctx, 0, 0, 150, WHT, 8)
        c2 = WHT if liked else RED
        ctx.save(); ctx.scale(1.4, 1.4)
        frr(ctx, -62, -6, 34, 76, 8, c2); ctx.move_to(-22, -6); ctx.line_to(-2, -70); ctx.curve_to(10, -96, 38, -84, 28, -50); ctx.line_to(20, -16)
        ctx.line_to(62, -16); ctx.curve_to(84, -16, 84, 10, 70, 14); ctx.curve_to(84, 24, 76, 44, 64, 44); ctx.curve_to(72, 56, 62, 72, 50, 70); ctx.line_to(-22, 70); ctx.close_path(); col(ctx, c2); ctx.fill()
        ctx.restore(); ctx.restore()
        tap(ctx, 790, 800, p(t, tl + 0.1, tl + 0.5))
        for j in range(8):
            hk = t - tl - 0.3 - j * 0.08
            if 0 < hk < 1.3:
                a = j * 0.8; circ(ctx, 740 + math.cos(a) * (170 + hk * 220), 760 + math.sin(a) * (170 + hk * 220), 16 * (1 - hk / 1.3), GOLD if j % 2 else RED)
    reveal(ctx, "SEGUIMOS...", 540, 330, 56, p(t, wt(6, 'seguimos') - 0.1, wt(6, 'seguimos') + 0.4))

MON = ['ENE', 'FEB', 'MAR', 'ABR', 'MAY', 'JUN', 'JUL', 'AGO', 'SEP', 'OCT', 'NOV', 'DIC']
def calendar(ctx, x, y, fill, fade=0):
    frr(ctx, x - 6, y - 6, 632, 792, 22, RED); frr(ctx, x, y, 620, 780, 18, WHT)
    frr(ctx, x, y, 620, 90, 18, BLK); ctx.rectangle(x, y + 60, 620, 30); col(ctx, BLK); ctx.fill(); text(ctx, "2027", x + 310, y + 45, 50, WHT)
    tot = 365; shown = int(tot * fill); d = 0
    for m in range(12):
        cx = x + 22 + (m % 3) * 200; cy = y + 112 + (m // 3) * 165
        text(ctx, MON[m], cx + 4, cy + 6, 20, RED, 'l')
        for dd in range(30 if m not in (0, 2, 4, 6, 7, 9, 11) else 31):
            if m == 1 and dd >= 28: break
            gx = cx + (dd % 7) * 25 + 10; gy = cy + 36 + (dd // 7) * 23
            if d < shown: coin(ctx, gx, gy, 10, 1 - fade * 0.75)
            else: circ(ctx, gx, gy, 3, LGRY)
            d += 1
def sc_calendar(ctx, t):
    """L7: $5 al día = $1.825 al año."""
    t7 = S[7]; bg_room(ctx)
    ctx.rectangle(0, 0, W, H); col(ctx, BLK, 0.25); ctx.fill()
    z = lerp(1.0, 1.08, eio(p(t, t7, E[7])))
    ctx.save(); ctx.translate(380, 760); ctx.scale(z, z); ctx.translate(-380, -760)
    fill = eio(p(t, wt(7, 'día') - 0.2, wt(7, 'año') + 0.1)); fade = p(t, wt(7, 'recuerdas') - 0.3, wt(7, 'recuerdas') + 0.3)
    ke = eb(p(t, t7 - 0.1, t7 + 0.4))
    ctx.save(); pop_in(ctx, 360, 760, ke); calendar(ctx, -310, -390, fill, fade); ctx.restore()
    ctx.restore()
    chico(ctx, 860, 1300, 0.7, 'surprised' if t > wt(7, 'año') else 'normal', t=t, look=-1)
    v = int(round(5 * 365 * fill / 5)) * 5
    if t > wt(7, '5') - 0.2:
        tag(ctx, 800, 300, "AL AÑO", f"${v:,}".replace(',', '.'), p(t, wt(7, '5') - 0.2, wt(7, '5') + 0.2), 76)
    for j in range(5):
        kq = eb(p(t, wt(7, 'recuerdas') + j * 0.12, wt(7, 'recuerdas') + j * 0.12 + 0.3))
        if kq > 0: ctx.save(); pop_in(ctx, 160 + j * 110, 640 + (j % 2) * 160, kq); circ(ctx, 0, 0, 44, RED); text(ctx, "?", 0, 0, 56, WHT); ctx.restore()

def sc_nocafe(ctx, t):
    """L8: ¿dejar tu café? Claro que no."""
    t8 = S[8]; bg_cafe(ctx); lamp(ctx, 540, 140, math.sin(t * 1.3) * 0.03)
    tn = wt(8, 'claro') - 0.1
    chico(ctx, 780, 1180, 1.0, 'sad' if t < tn else 'happy', 'thumb' if t > tn + 0.2 else None, t)
    counter_front(ctx); register(ctx, 170, 985)
    cup(ctx, 470, 985, 0.95, t)
    kx = eb(p(t, wt(8, 'dejar') - 0.15, wt(8, 'dejar') + 0.2)); gone = p(t, tn, tn + 0.45)
    if kx > 0 and gone < 1:
        ctx.save(); ctx.translate(470 + gone * 700, 880 - gone * 300); ctx.rotate(gone * 2.5); ctx.scale(kx, kx)
        col(ctx, RED, 1 - gone); ctx.set_line_width(40); ctx.set_line_cap(1)
        ctx.move_to(-150, -150); ctx.line_to(150, 150); ctx.move_to(150, -150); ctx.line_to(-150, 150); ctx.stroke(); ctx.restore()
    kc = p(t, tn + 0.1, tn + 0.5)
    if kc > 0: reveal(ctx, "¡CLARO QUE NO!", 540, 380, 60, kc)

BANK = [("Café", "-1,50"), ("Snack", "-1,80"), ("Streaming", "-9,99"), ("Café", "-1,50"), ("Tienda", "-3,00"), ("Apps", "-4,99"),
        ("Café", "-1,50"), ("Delivery", "-6,20"), ("Snack", "-1,80"), ("Café", "-1,50"), ("Oferta", "-3,00"), ("Juego", "-2,99"), ("Café", "-1,50"), ("Tienda", "-5,20")]
KEEP = {0, 3, 6, 9, 12, 4}
def bank_phone(ctx, t, x, y, s):
    t9 = S[9]
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    frr(ctx, -300, -560, 600, 1120, 70, BLK); frr(ctx, -282, -542, 564, 1084, 56, (0.97, 0.97, 0.98))
    frr(ctx, -70, -530, 140, 30, 15, BLK)
    ctx.save(); rr(ctx, -282, -542, 564, 1084, 56); ctx.clip()
    ctx.rectangle(-282, -542, 564, 210); col(ctx, RED); ctx.fill()
    text(ctx, "Mi banco", -240, -440, 44, WHT, 'l'); text(ctx, "Movimientos · último mes", -240, -385, 26, (1, 0.85, 0.85), 'l', f="Inter")
    ksum = p(t, wt(9, 'súmalos') - 0.2, wt(9, 'súmalos') + 0.9)
    hsum = 150 * eo(p(t, wt(9, 'súmalos') - 0.3, wt(9, 'súmalos')))
    if hsum > 0:
        frr(ctx, -250, -310, 500, hsum - 10, 20, BLK)
        if hsum > 120:
            text(ctx, "PEQUEÑOS GASTOS", -220, -270, 24, (0.8, 0.8, 0.82), 'l')
            text(ctx, f"${44.97 * eo(ksum):.2f}".replace('.', ','), -220, -205, 64, GOLD, 'l')
    scroll = eio(p(t, wt(9, 'revisa') - 0.2, wt(9, 'súmalos') - 0.3)) * 260
    y0 = -300 + hsum - scroll + 30
    for n, (name, amt) in enumerate(BANK):
        yy = y0 + n * 88
        if yy < -330 + hsum or yy > 540: continue
        ctx.rectangle(-250, yy + 74, 500, 2); col(ctx, LGRY); ctx.fill()
        circ(ctx, -210, yy + 36, 26, LGRY); text(ctx, name[0], -210, yy + 36, 26, RED)
        text(ctx, name, -165, yy + 36, 32, BLK, 'l', f="Inter"); text(ctx, amt, 170, yy + 36, 32, RED, 'r', f="Inter")
        kd = eb(p(t, wt(10, 'decide') + n * 0.1, wt(10, 'decide') + n * 0.1 + 0.3))
        if kd > 0:
            ctx.save(); pop_in(ctx, 222, yy + 36, kd)
            if n in KEEP:
                circ(ctx, 0, 0, 24, (0.2, 0.7, 0.4)); col(ctx, WHT); ctx.set_line_width(7); ctx.set_line_cap(1); ctx.move_to(-10, 0); ctx.line_to(-2, 9); ctx.line_to(12, -9); ctx.stroke()
            else:
                circ(ctx, 0, 0, 24, RED); col(ctx, WHT); ctx.set_line_width(7); ctx.set_line_cap(1); ctx.move_to(-9, -9); ctx.line_to(9, 9); ctx.move_to(9, -9); ctx.line_to(-9, 9); ctx.stroke()
            ctx.restore()
            if n not in KEEP: ctx.rectangle(-165, yy + 36, 335 * kd, 4); col(ctx, RED, 0.8); ctx.fill()
    ctx.restore(); ctx.restore()
def sc_bank(ctx, t):
    """L9-L10: abre tu banco, revisa, suma y decide."""
    t9 = S[9]; bg_room(ctx); ctx.rectangle(0, 0, W, H); col(ctx, BLK, 0.35); ctx.fill()
    k = eb(p(t, t9 - 0.1, t9 + 0.45))
    s = lerp(0.3, 0.98, k) * (1 + 0.04 * eio(p(t, S[10], E[10])))
    bank_phone(ctx, t, 540, 770, s)
    tap(ctx, 540, 400, p(t, wt(9, 'abre'), wt(9, 'abre') + 0.4))
    reveal(ctx, "¿VALE LA PENA?", 540, 1290, 52, p(t, wt(10, 'valen') - 0.2, wt(10, 'valen') + 0.3) * (1 - p(t, E[10] + 0.3, E[10] + 0.5)))

def globe(ctx, x, y, r, t):
    circ(ctx, x, y, r, (0.2, 0.45, 0.8))
    ctx.save(); ctx.new_sub_path(); ctx.arc(x, y, r, 0, 6.3); ctx.clip()
    off = (t * 60) % (2 * r)
    for k in range(-1, 3):
        bx = x - r + k * 2 * r - off
        for dx, dy, rx, ry in ((0.3, -0.35, 0.35, 0.25), (0.65, 0.2, 0.25, 0.35), (1.3, -0.1, 0.4, 0.3), (1.65, 0.45, 0.2, 0.18)):
            ell(ctx, bx + dx * r, y + dy * r, rx * r, ry * r, (0.3, 0.7, 0.4))
    ctx.restore(); ring(ctx, x, y, r, WHT, 8)
def plane(ctx, x, y, a, s=1):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    frr(ctx, -50, -10, 100, 20, 10, WHT); ctx.move_to(-5, 0); ctx.line_to(-25, -45); ctx.line_to(-8, -45); ctx.line_to(25, 0); ctx.close_path(); col(ctx, RED); ctx.fill()
    ctx.move_to(-5, 0); ctx.line_to(-25, 45); ctx.line_to(-8, 45); ctx.line_to(25, 0); ctx.close_path(); ctx.fill()
    ctx.move_to(-50, 0); ctx.line_to(-62, -22); ctx.line_to(-48, -22); ctx.line_to(-38, 0); ctx.close_path(); ctx.fill(); ctx.restore()
def laptop(ctx, x, y, s=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    frr(ctx, -110, -150, 220, 140, 10, CHAR); frr(ctx, -98, -138, 196, 116, 6, (0.95, 0.95, 0.97))
    logo(ctx, 0, -80, 160, dark=True); frr(ctx, -135, -10, 270, 16, 6, GRY); ctx.restore()
def sc_sumiago(ctx, t):
    """L11: Sumiago, la red social de negocios: generar ingresos y seguir con tu café."""
    t11 = S[11]; bg_stage(ctx); spot(ctx, 540, 0.2, w=520)
    # el teléfono del banco se transforma en la tarjeta de Sumiago
    km = eio(p(t, t11 - 0.15, t11 + 0.5))
    if km < 1:
        ctx.save(); ctx.translate(540, lerp(770, 520, km)); ctx.scale(lerp(0.98, 1.1, km), lerp(0.98, 0.268, km))
        frr(ctx, -300, -560, 600, 1120, 70, WHT, 1); ctx.restore()
    kl = eb(p(t, wt(11, 'sumiago') - 0.3, wt(11, 'sumiago') + 0.1))
    if kl > 0:
        ctx.save(); pop_in(ctx, 540, 520, kl); frr(ctx, -330, -150, 660, 300, 40, WHT); logo(ctx, 0, -20, 520, dark=True)
        text(ctx, "LA RED SOCIAL DE NEGOCIOS", 0, 100, 30, RED); ctx.restore()
    tr = p(t, wt(11, 'ingresos') - 0.2, E[11] + 0.3)
    chico(ctx, 540, 1300, 0.8, 'happy', 'cup' if t > wt(11, 'café') - 0.3 else 'point', t)
    if tr > 0:
        npile = int(14 * tr)
        for j in range(npile): coin_side(ctx, 800 + (j % 2) * 8, 1290 - j * 16, 90)
        for j in range(10):
            q = p(t, wt(11, 'ingresos') - 0.2 + j * 0.22, wt(11, 'ingresos') + 0.4 + j * 0.22)
            fly(ctx, 540 + (j % 3 - 1) * 120, 650, 800, 1260 - min(j, 13) * 16, q, 28, 160)
    reveal(ctx, "GENERAR INGRESOS", 540, 790, 50, p(t, wt(11, 'ingresos') - 0.2, wt(11, 'ingresos') + 0.3))

def sc_world(ctx, t):
    """L12: viajar por el mundo como nómada digital."""
    t12 = S[12]; bg_stage(ctx)
    for k in range(40):
        random.seed(k); circ(ctx, random.uniform(0, W), random.uniform(0, 1200), random.uniform(1, 3), WHT, 0.3 + 0.3 * math.sin(t * 2 + k))
    kg = eb(p(t, t12 - 0.1, t12 + 0.4)); ctx.save(); pop_in(ctx, 540, 640, kg); globe(ctx, 0, 0, 280, t); ctx.restore()
    a = t * 1.6; plane(ctx, 540 + math.cos(a) * 380, 640 + math.sin(a) * 140, a + math.pi / 2, 1.1 * kg)
    chico(ctx, 320, 1300, 0.68, 'happy', 'wave', t)
    frr(ctx, 600, 1120, 120, 170, 14, RED); frr(ctx, 630, 1090, 60, 34, 10, BLK); ctx.rectangle(600, 1180, 120, 14); col(ctx, DRED); ctx.fill()
    laptop(ctx, 850, 1300, 0.9)
    reveal(ctx, "NÓMADA DIGITAL", 540, 260, 64, p(t, wt(12, 'nómada') - 0.2, wt(12, 'nómada') + 0.3))

def sc_cta(ctx, t):
    """L13: Comenta SUMIAGO + cierre con el logo."""
    t13 = S[13]; tc = wt(13, 'comenta'); E_ = E[13]; bg_stage(ctx); spot(ctx, 540, 0.18)
    chico(ctx, 540, 1300, 0.7, 'happy', 'point', t)
    k = eb(p(t, t13 - 0.05, t13 + 0.35)) * (1 - eo(p(t, E_ + 0.4, E_ + 0.7)))
    if k > 0:
        ctx.save(); pop_in(ctx, 540, 380, k)
        frr(ctx, -450, -100, 900, 200, 100, WHT); circ(ctx, -360, 0, 62, RED); text(ctx, "S", -360, 0, 60, WHT)
        s = "SUMIAGO"; n = int(len(s) * p(t, tc + 0.1, tc + 0.6))
        text(ctx, s[:n] if n else "Añade un comentario...", -270, 0, 64 if n else 34, BLK if n else GRY, 'l', f=FONT if n else "Inter")
        circ(ctx, 360, 0, 58, RED); col(ctx, WHT); ctx.move_to(335, -28); ctx.line_to(392, 0); ctx.line_to(335, 28); ctx.close_path(); ctx.fill()
        ctx.restore(); tap(ctx, 900, 380, p(t, tc + 0.7, tc + 1.1))
    reveal(ctx, "ENLACE EN MI PERFIL", 540, 640, 46, p(t, wt(13, 'enlace') - 0.2, wt(13, 'enlace') + 0.3) * (1 - p(t, E_ + 0.4, E_ + 0.6)))
    kl = eo(p(t, E_ + 0.5, E_ + 1.0))
    if kl > 0:
        ctx.rectangle(0, 0, W, H); col(ctx, (0.05, 0.05, 0.06), 0.92 * kl); ctx.fill()
        for j in range(3):
            q = (t - E_ - 0.8 - j * 0.4)
            if q > 0: ring(ctx, 540, 860, 330 + q * 260, RED, 6, max(0, 0.6 - q * 0.4))
        ctx.save(); pop_in(ctx, 540, 860, lerp(0.6, 1, eb(p(t, E_ + 0.6, E_ + 1.1))))
        logo(ctx, 0, 0, 680, kl); text(ctx, "La red social de negocios", 0, 200, 46, (0.85, 0.85, 0.88), a=kl, f="Inter"); text(ctx, "sumiago.com", 0, 290, 70, RED, a=kl); ctx.restore()

SCENES = [(0, sc_pyramid), (S[2] - 0.15, sc_cafe_coin), (S[4] - 0.15, sc_table), (S[6] - 0.25, sc_like), (S[7] - 0.2, sc_calendar),
          (S[8] - 0.15, sc_nocafe), (S[9] - 0.15, sc_bank), (S[11] - 0.15, sc_sumiago), (S[12] - 0.1, sc_world), (S[13] - 0.1, sc_cta)]
TR = 0.32
def scene(ctx, t):
    idx = max(i for i, (s, f) in enumerate(SCENES) if t >= s)
    s0, f = SCENES[idx]; k = p(t, s0, s0 + TR)
    if idx > 0 and k < 1 and f is not sc_sumiago:
        q = eio(k); d = 1 if idx % 2 else -1
        ctx.save(); ctx.translate(-d * W * q, 0); SCENES[idx - 1][1](ctx, t); ctx.restore()
        ctx.save(); ctx.translate(d * W * (1 - q), 0); f(ctx, t); ctx.restore()
    else: f(ctx, t)

def frame(t):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); ctx = cairo.Context(s)
    scene(ctx, t); captions(ctx, t); s.flush(); return s

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        for tt in sys.argv[2:]: frame(float(tt)).write_to_png(f'st_{float(tt):06.1f}.png')
        sys.exit()
    if sys.argv[1] == 'info':
        print(json.dumps({'S': S, 'E': E, 'TOTAL': TOTAL, 'W': {i: WORDS[i] for i in range(len(L))}})); sys.exit()
    f0, f1, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', out + '.tmp.mp4'], stdin=subprocess.PIPE)
    for fi in range(f0, f1): pr.stdin.write(bytes(frame(fi / FPS).get_data()))
    pr.stdin.close()
    if pr.wait() == 0: os.rename(out + '.tmp.mp4', out)
