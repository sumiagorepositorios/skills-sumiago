import sys, json, math, random, os, subprocess, wave
_argv = sys.argv; sys.argv = ['x', 'info']
sys.path.insert(0, '.')
import render as R
sys.argv = _argv
import cairocffi as cairo
from render import (W, H, FPS, RED, DRED, BLK, WHT, GRY, GOLD, SKINS, col, rr, frr, circ, ring, font, tw, text,
                    star, heart, check, tap, thumbs, person, clamp, p, eo, eio, eb, lerp, phone_frame, PX, PY, PW, PH)

# ---------- timing (override render module data so captions work) ----------
L = json.load(open('guion.json')); VOZ = 'voz'
DUR = [R.wavdur(f'{VOZ}/l{i:02d}.wav') for i in range(len(L))]
S = []; t = 0.6
for i, d in enumerate(DUR):
    S.append(t); t += d + (0.5 if i in (5, 6, 16) else 0.34)
E = [S[i] + DUR[i] for i in range(len(L))]
TOTAL = E[-1] + 2.8
WORDS = []
for i, l in enumerate(L):
    ws = l['t'].split(); wts = [len(w) + (4 if w[-1] in ',.:?…' else 0) + 2 for w in ws]
    tot = sum(wts); c = 0; out = []
    for w, k in zip(ws, wts):
        out.append((w, S[i] + DUR[i] * c / tot)); c += k
    WORDS.append(out)
CHUNKS = []
for i in range(len(L)):
    ch = []; cur = []
    for j, (w, s) in enumerate(WORDS[i]):
        cur.append(j)
        if w[-1] in ',.:?…' or len(cur) >= 4: ch.append(cur); cur = []
    if cur: ch.append(cur)
    CHUNKS.append(ch)
R.L, R.S, R.E, R.WORDS, R.CHUNKS, R.DUR = L, S, E, WORDS, CHUNKS, DUR
R.HL = ('sumiago', 'clasificados', 'plan', 'start', 'marketplace', 'dropshipping', 'like', 'bienvenida', 'plus', 'max', 'red', 'fondo',
        'ganancia', 'líder', 'residual', 'retiros', 'mundial', 'billetera', 'tareas', 'referidos', 'comunidad', 'juancito')
def wt(i, sub, n=0):
    k = 0
    for w, s in WORDS[i]:
        if sub in w.lower():
            if k == n: return s
            k += 1
    return S[i]

# ---------- helpers ----------
JS = SKINS[1]; JH = (0.1, 0.07, 0.05); JSH = RED
def coin(ctx, x, y, r, a=1):
    circ(ctx, x, y, r, (0.85, 0.6, 0.05), a); circ(ctx, x, y, r * 0.84, GOLD, a)
    text(ctx, "$", x, y, r * 1.1, (0.7, 0.45, 0.0), a=a)
def fly(ctx, x0, y0, x1, y1, k, r=34, h=180):
    if k <= 0 or k >= 1: return
    q = eio(k); x = lerp(x0, x1, q); y = lerp(y0, y1, q) - math.sin(q * math.pi) * h
    coin(ctx, x, y, r)
def avatar(ctx, x, y, r, skin, hair, shirt, style='short', bg=(0.92, 0.92, 0.94)):
    ctx.save(); ctx.new_sub_path(); ctx.arc(x, y, r, 0, 6.3); ctx.clip()
    circ(ctx, x, y, r, bg)
    ctx.save(); ctx.translate(x, y + r * 1.05); ctx.scale(r * 0.85, r * 0.6); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); col(ctx, shirt); ctx.fill()
    if style == 'long': frr(ctx, x - r * 0.5, y - r * 0.55, r, r * 1.1, r * 0.4, hair)
    if style == 'afro': circ(ctx, x, y - r * 0.28, r * 0.6, hair)
    circ(ctx, x, y - r * 0.12, r * 0.42, skin)
    if style in ('short', 'long', 'cap'):
        ctx.new_sub_path(); ctx.arc(x, y - r * 0.17, r * 0.43, math.pi * 1.05, math.pi * 1.95); ctx.close_path(); col(ctx, hair); ctx.fill()
    if style == 'cap': frr(ctx, x - 0.05 * r, y - r * 0.4, r * 0.6, r * 0.13, r * 0.06, hair)
    circ(ctx, x - r * 0.14, y - r * 0.14, r * 0.05, BLK); circ(ctx, x + r * 0.14, y - r * 0.14, r * 0.05, BLK)
    ctx.new_sub_path(); ctx.arc(x, y - r * 0.02, r * 0.13, 0.2, math.pi - 0.2); col(ctx, (0.3, 0.1, 0.1)); ctx.set_line_width(max(2, r * 0.04)); ctx.stroke()
    ctx.restore()
    ring(ctx, x, y, r, WHT, max(3, r * 0.07))
J_AV = lambda c, x, y, r: avatar(c, x, y, r, JS, JH, JSH)
PEDRO = (SKINS[0], (0.35, 0.2, 0.1), (0.25, 0.5, 0.9), 'cap')
LAURA = (SKINS[3], (0.95, 0.78, 0.35), (0.95, 0.5, 0.7), 'long')
MEMB = {'Start': (0.55, 0.56, 0.6), 'Plus': (0.2, 0.5, 0.9), 'Pro': (0.55, 0.3, 0.85), 'Max': RED}
def badge(ctx, x, y, name, size=28, a=1):
    w = tw(ctx, name, size) + 34
    frr(ctx, x - w / 2, y - size * 0.75, w, size * 1.5, size * 0.75, MEMB.get(name, RED), a); text(ctx, name, x, y, size, WHT, a=a)
def pop_in(ctx, x, y, k):
    ctx.translate(x, y); ctx.scale(max(1e-3, k), max(1e-3, k))
def label(ctx, s, x, y, size=46, bg=BLK, fg=WHT, a=1):
    w = tw(ctx, s, size) + 50
    frr(ctx, x - w / 2, y - size * 0.8, w, size * 1.6, size * 0.4, bg, a); text(ctx, s, x, y, size, fg, a=a)
def face_mood(ctx, x, yf, sc, mood):
    hx, hy = x, yf - 360 * sc
    if mood == 'sad':
        circ(ctx, hx, hy + 15 * sc, 17 * sc, JS)
        ctx.new_sub_path(); ctx.arc(hx, hy + 32 * sc, 13 * sc, math.pi + 0.4, 2 * math.pi - 0.4); col(ctx, (0.3, 0.1, 0.1)); ctx.set_line_width(4 * sc); ctx.stroke()
        col(ctx, BLK); ctx.set_line_width(3 * sc)
        for sg in (-1, 1): ctx.move_to(hx + sg * 26 * sc, hy - 20 * sc); ctx.line_to(hx + sg * 8 * sc, hy - 14 * sc); ctx.stroke()
    elif mood == 'happy':
        circ(ctx, hx, hy + 15 * sc, 17 * sc, JS)
        ctx.move_to(hx - 18 * sc, hy + 10 * sc); ctx.curve_to(hx - 12 * sc, hy + 34 * sc, hx + 12 * sc, hy + 34 * sc, hx + 18 * sc, hy + 10 * sc); ctx.close_path()
        col(ctx, (0.35, 0.08, 0.1)); ctx.fill()
def juancito(ctx, x, yf, sc, mood='normal', phase=None, wave_arm=0, arm_up=0, face=1):
    person(ctx, x, yf, sc, JSH, (0.15, 0.17, 0.25), JS, JH, 'short', phase=phase, wave_arm=wave_arm, arm_up=arm_up, face=face)
    face_mood(ctx, x, yf, sc, mood)

# ---------- room ----------
_C = {}
def room_surface():
    if 'room' in _C: return _C['room']
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, 1400); g.add_color_stop_rgb(0, 0.86, 0.88, 0.92); g.add_color_stop_rgb(1, 0.93, 0.92, 0.9)
    c.rectangle(0, 0, W, 1400); c.set_source(g); c.fill()
    c.rectangle(0, 1400, W, 520); col(c, (0.6, 0.44, 0.32)); c.fill()
    for k in range(9): c.rectangle(0, 1400 + k * 60, W, 3); col(c, (0.5, 0.36, 0.26)); c.fill()
    c.rectangle(0, 1388, W, 16); col(c, WHT); c.fill()
    # window
    frr(c, 600, 430, 400, 440, 16, (0.95, 0.95, 0.96))
    g2 = cairo.LinearGradient(0, 450, 0, 850); g2.add_color_stop_rgb(0, 0.5, 0.75, 0.95); g2.add_color_stop_rgb(1, 0.8, 0.9, 0.98)
    c.rectangle(620, 450, 360, 400); c.set_source(g2); c.fill()
    random.seed(2)
    for k in range(8):
        bh = 80 + random.random() * 200; c.rectangle(620 + k * 46, 850 - bh, 42, bh); col(c, (0.62, 0.7, 0.82)); c.fill()
    c.rectangle(796, 450, 8, 400); col(c, (0.95, 0.95, 0.96)); c.fill(); c.rectangle(620, 646, 360, 8); c.fill()
    # shelf + books
    frr(c, 90, 600, 360, 18, 6, (0.45, 0.32, 0.24))
    for k, cc in enumerate([RED, (0.2, 0.2, 0.22), (0.3, 0.55, 0.9), GOLD, (0.25, 0.65, 0.45), RED]):
        hh = 90 + (k % 3) * 15; c.rectangle(110 + k * 45, 600 - hh, 36, hh); col(c, cc); c.fill()
    R.circ(c, 400, 560, 36, (0.25, 0.6, 0.35)); frr(c, 378, 560, 44, 40, 6, (0.8, 0.45, 0.3))
    # poster
    frr(c, 110, 700, 300, 220, 10, (0.15, 0.15, 0.17)); frr(c, 125, 715, 270, 190, 6, WHT)
    R.circ(c, 200, 790, 45, RED); frr(c, 240, 760, 120, 80, 10, (0.3, 0.55, 0.9)); text(c, "DISEÑO", 260, 875, 30, BLK)
    # plant
    c.new_path()
    for k, a in enumerate((-0.6, -0.25, 0.1, 0.45, 0.8)):
        c.save(); c.translate(980, 1300); c.rotate(a); c.scale(22, 90); c.arc(0, -1, 1, 0, 6.3); c.restore(); col(c, (0.2, 0.55, 0.3)); c.fill()
    frr(c, 945, 1290, 70, 110, 10, (0.85, 0.5, 0.3))
    _C['room'] = s; return s
def room_dim():
    if 'dim' in _C: return _C['dim']
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    c.set_source_surface(room_surface(), 0, 0); c.paint()
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 0.1, 0.03, 0.05, 0.78); g.add_color_stop_rgba(1, 0.05, 0.05, 0.07, 0.9)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    _C['dim'] = s; return s
def bg_room(ctx): ctx.set_source_surface(room_surface(), 0, 0); ctx.paint()
def bg_dim(ctx): ctx.set_source_surface(room_dim(), 0, 0); ctx.paint()
def desk(ctx, glow=0):
    frr(ctx, 100, 1170, 880, 36, 8, (0.36, 0.25, 0.19))
    ctx.rectangle(130, 1206, 820, 220); col(ctx, (0.45, 0.32, 0.24)); ctx.fill()
    for k in range(3): frr(ctx, 160, 1235 + k * 62, 240, 48, 8, (0.52, 0.38, 0.28)); circ(ctx, 280, 1259 + k * 62, 6, (0.3, 0.2, 0.15))
    # laptop (back to camera)
    ctx.move_to(190, 1170); ctx.line_to(430, 1170); ctx.line_to(415, 1015); ctx.line_to(205, 1015); ctx.close_path(); col(ctx, (0.72, 0.74, 0.78)); ctx.fill()
    circ(ctx, 310, 1090, 18, WHT, 0.85)
    if glow: circ(ctx, 310, 1000, 120, (0.6, 0.8, 1.0), 0.12 * glow)
    frr(ctx, 600, 1120, 70, 50, 10, WHT); ring(ctx, 680, 1145, 14, WHT, 6)

def scene_room(ctx, t, mood='normal', arm_up=0, wave_arm=0, extra=None):
    bg_room(ctx)
    juancito(ctx, 650, 1430, 1.2, mood, arm_up=arm_up, wave_arm=wave_arm)
    desk(ctx)
    if extra: extra(ctx)

def card(ctx, k, x, y, w, h, r=40, c=WHT):
    frr(ctx, x + 8, y + 14, w, h, r, BLK, 0.25 * k); frr(ctx, x, y, w, h, r, c, k)

def tree_link(ctx, x0, y0, x1, y1, k, c=(1, 1, 1), lw=6, a=0.6):
    if k <= 0: return
    col(ctx, c, a); ctx.set_line_width(lw); ctx.set_line_cap(1)
    ctx.move_to(x0, y0); ctx.line_to(lerp(x0, x1, k), lerp(y0, y1, k)); ctx.stroke()

def like_scene(ctx, t, i):
    bg_dim(ctx)
    tl = wt(i, 'like'); tsg = wt(i, 'sigamos')
    k = eb(p(t, S[i] - 0.05, S[i] + 0.4)); out = eo(p(t, tsg + 0.2, tsg + 0.6))
    ctx.save(); ctx.translate(540 - out * 1100, 900); ctx.scale(max(k, 1e-3), max(k, 1e-3))
    frr(ctx, -360, -380, 720, 760, 60, WHT)
    pulse = 1 + 0.06 * math.sin(t * 8) if t < tl else 1 + 0.25 * math.sin(p(t, tl, tl + 0.35) * math.pi)
    ctx.save(); ctx.scale(pulse, pulse); circ(ctx, 0, -60, 190, RED); thumbs(ctx, 10, -40, 170, WHT); ctx.restore()
    liked = t > tl
    frr(ctx, -230, 200, 460, 110, 55, RED if liked else (0.92, 0.92, 0.94))
    text(ctx, "¡Me gusta!" if liked else "Dale like", 0, 255, 44, WHT if liked else (0.2, 0.2, 0.22))
    tap(ctx, 60, 255, p(t, tl - 0.15, tl + 0.3))
    ctx.restore()
    for j in range(10):
        hk = t - tl - j * 0.08
        if 0 < hk < 1.4:
            heart(ctx, 540 + math.sin(j * 2.1) * 260 * eo(hk / 1.4), 860 - 520 * eo(hk / 1.4), 40, RED if j % 2 else (0.98, 0.45, 0.55), 1 - hk / 1.4)

LOGO = cairo.ImageSurface.create_from_png('logo.png')
LOGOD = cairo.ImageSurface.create_from_png('logo_dark.png')
def logo(ctx, x, y, width, a=1, dark=False):
    LG = LOGOD if dark else LOGO
    lw, lh = LG.get_width(), LG.get_height(); sc = width / lw
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc); ctx.set_source_surface(LG, -lw / 2, -lh / 2); ctx.paint_with_alpha(a); ctx.restore()

def lightbulb(ctx, x, y, s, k):
    ctx.save(); pop_in(ctx, x, y, k)
    for j in range(8):
        a = j * math.pi / 4; col(ctx, GOLD); ctx.set_line_width(8); ctx.set_line_cap(1)
        ctx.move_to(math.cos(a) * 75 * s, math.sin(a) * 75 * s - 10); ctx.line_to(math.cos(a) * 100 * s, math.sin(a) * 100 * s - 10); ctx.stroke()
    circ(ctx, 0, -10, 55 * s, (1, 0.9, 0.3)); frr(ctx, -25 * s, 40 * s, 50 * s, 30 * s, 6, GRY)
    ctx.restore()

BONOS = ['Bienvenida', 'Red 10', 'Fondo Comunidad', 'Bono Líder', 'Residual', 'Retiros', 'Mundial']

# ---------- scenes ----------
def scene(ctx, t):
    # 0: sad seller
    if t < S[1] - 0.05:
        def ex(c):
            k = eb(p(t, wt(0, 'vendía'), wt(0, 'vendía') + 0.4))
            if k > 0:
                c.save(); pop_in(c, 330, 560, k)
                frr(c, -230, -150, 460, 300, 30, WHT); frr(c, -230, -150, 460, 90, 30, (0.3, 0.55, 0.9)); c.rectangle(-230, -100, 460, 40); col(c, (0.3, 0.55, 0.9)); c.fill()
                text(c, "Curso de Diseño", 0, -100, 36, WHT)
                text(c, "Ventas de hoy", 0, -10, 30, (0.4, 0.4, 0.45), bold=False)
                kk = p(t, wt(0, 'nadie'), wt(0, 'nadie') + 0.3)
                text(c, "0", 0, 75, 90, RED if kk > 0 else BLK)
                c.restore()
        scene_room(ctx, t, 'sad' if t > wt(0, 'pero') else 'normal', extra=ex)
        return
    # 1: posts and nothing
    if t < S[2] - 0.05:
        bg_dim(ctx)
        k = eo(p(t, S[1] - 0.05, S[1] + 0.35))
        def cont(c, sx, sy, sw, sh):
            c.rectangle(sx, sy, sw, sh); col(c, (0.97, 0.97, 0.98)); c.fill()
            for j in range(3):
                off = (t - S[1]) * 260
                yy = sy + 60 + j * 520 - off % 520
                frr(c, sx + 30, yy, sw - 60, 480, 24, WHT)
                J_AV(c, sx + 85, yy + 60, 34); text(c, "juancito.design", sx + 135, yy + 60, 28, BLK, 'l')
                frr(c, sx + 50, yy + 110, sw - 100, 270, 16, [(0.3, 0.55, 0.9), RED, (0.25, 0.65, 0.45)][j])
                text(c, "¡Nuevo curso!", sx + sw / 2, yy + 245, 50, WHT)
                heart(c, sx + 80, yy + 425, 22, (0.75, 0.75, 0.78)); text(c, "0", sx + 115, yy + 425, 30, (0.5, 0.5, 0.55), 'l')
                text(c, "0 comentarios", sx + sw - 60, yy + 425, 26, (0.5, 0.5, 0.55), 'r', bold=False)
        phone_frame(ctx, cont, k, 540, 1300, 0.3)
        kn = eb(p(t, wt(1, 'nada'), wt(1, 'nada') + 0.35))
        if kn > 0:
            ctx.save(); pop_in(ctx, 820, 380, kn); ctx.rotate(0.1)
            frr(ctx, -150, -60, 300, 120, 30, BLK); text(ctx, "cri cri...", 0, 0, 44, WHT); ctx.restore()
        return
    # 2: enters Sumiago
    if t < S[3] - 0.05:
        bg_dim(ctx)
        kl = eb(p(t, wt(2, 'sumiago') - 0.2, wt(2, 'sumiago') + 0.3))
        kp = eo(p(t, wt(2, 'red') - 0.1, wt(2, 'red') + 0.4))
        if kp < 1:
            logo(ctx, 540, 900, 620 * max(kl, 1e-3), a=1 - kp)
        if kp > 0:
            def cont(c, sx, sy, sw, sh):
                c.rectangle(sx, sy, sw, sh); col(c, (0.96, 0.96, 0.97)); c.fill()
                c.rectangle(sx, sy, sw, 130); col(c, WHT); c.fill()
                logo(c, sx + 170, sy + 68, 240, dark=True)
                text(c, "La red social de negocios", sx + sw / 2, sy + 190, 32, BLK)
                items = [("Marketplace", RED), ("Clasificados", (0.2, 0.2, 0.22)), ("Mi Portada", (0.3, 0.55, 0.9)), ("Empléate Ya", (0.25, 0.65, 0.45)), ("Chat", (0.95, 0.6, 0.15)), ("Tareas Diarias", (0.55, 0.3, 0.85))]
                for j, (nm, cc) in enumerate(items):
                    ka = eb(p(t, wt(2, 'red') + 0.2 + j * 0.12, wt(2, 'red') + 0.5 + j * 0.12))
                    gx = sx + 40 + (j % 2) * (sw - 80) / 2; gy = sy + 260 + (j // 2) * 230
                    c.save(); pop_in(c, gx + (sw - 80) / 4, gy + 100, ka)
                    frr(c, -(sw - 80) / 4 + 10, -95, (sw - 80) / 2 - 20, 190, 24, WHT)
                    circ(c, 0, -25, 42, cc); text(c, nm, 0, 55, 28, BLK); c.restore()
                kg = eb(p(t, wt(2, 'alcance'), wt(2, 'alcance') + 0.4))
                c.save(); pop_in(c, sx + sw / 2, sy + 1060, kg)
                frr(c, -260, -55, 520, 110, 55, RED); text(c, "+ alcance para tu negocio", 0, 0, 32, WHT); c.restore()
            phone_frame(ctx, cont, kp, 540, 900, 0.3)
        return
    # 3: clasificados
    if t < S[4] - 0.05:
        bg_dim(ctx)
        k = eo(p(t, S[3] - 0.05, S[3] + 0.35))
        def cont(c, sx, sy, sw, sh):
            c.rectangle(sx, sy, sw, sh); col(c, (0.96, 0.96, 0.97)); c.fill()
            c.rectangle(sx, sy, sw, 130); col(c, RED); c.fill(); text(c, "Anuncios Clasificados", sx + sw / 2, sy + 68, 38, WHT)
            frr(c, sx + 30, sy + 160, sw - 60, 470, 24, WHT)
            frr(c, sx + 50, sy + 180, sw - 100, 260, 16, (0.3, 0.55, 0.9)); text(c, "Curso de Diseño", sx + sw / 2, sy + 310, 50, WHT)
            text(c, "Aprende Canva y Photoshop", sx + 60, sy + 490, 30, BLK, 'l')
            J_AV(c, sx + 95, sy + 570, 30); text(c, "Juancito", sx + 140, sy + 570, 28, (0.4, 0.4, 0.45), 'l')
            msgs = ["Me interesa tu curso", "¿Cómo lo compro?", "¡Lo quiero!"]
            for j, m in enumerate(msgs):
                ka = eb(p(t, wt(3, 'uno') + j * 0.45, wt(3, 'uno') + 0.3 + j * 0.45))
                yy = sy + 700 + j * 110
                c.save(); pop_in(c, sx + 70, yy, ka)
                avatar(c, 0, 0, 34, SKINS[j], (0.2, 0.15, 0.1), AV2[j]); wq = tw(c, m, 30)
                frr(c, 50, -36, wq + 50, 72, 26, WHT); text(c, m, 75, 0, 30, BLK, 'l'); c.restore()
            kv = eb(p(t, wt(3, 'compró'), wt(3, 'compró') + 0.35))
            if kv > 0:
                c.save(); pop_in(c, sx + sw / 2, sy + 1080, kv)
                frr(c, -230, -50, 460, 100, 50, (0.15, 0.7, 0.35)); text(c, "¡Nueva venta!", 0, 0, 38, WHT); c.restore()
        phone_frame(ctx, cont, k, 540, 1300, 0.3)
        return
    # 4: sees the plan
    if t < S[5] - 0.05:
        tp = wt(4, 'plan') - 0.15
        if t < tp:
            scene_room(ctx, t, 'normal', extra=lambda c: lightbulb(c, 650, 820, 1.0, eb(p(t, S[4], S[4] + 0.4))))
        else:
            bg_dim(ctx)
            k = eb(p(t, tp, tp + 0.4))
            ctx.save(); pop_in(ctx, 540, 960, k)
            card(ctx, 1, -440, -560, 880, 1120)
            rr(ctx, -440, -560, 880, 190, 40); ctx.save(); ctx.clip(); ctx.rectangle(-440, -560, 880, 190); col(ctx, RED); ctx.fill(); ctx.restore()
            text(ctx, "Plan de compensación", 0, -490, 50, WHT); text(ctx, "Sumiago", 0, -420, 34, WHT, bold=False)
            for j, b in enumerate(BONOS):
                ka = eb(p(t, tp + 0.3 + j * 0.13, tp + 0.55 + j * 0.13))
                yy = -300 + j * 118
                ctx.save(); ctx.translate(-360, yy); ctx.scale(max(ka, 1e-3), max(ka, 1e-3))
                coin(ctx, 40, 0, 38); text(ctx, b, 110, 0, 40, BLK, 'l'); ctx.restore()
            ctx.restore()
        return
    # 5: start + marketplace dropshipping
    if t < S[6] - 0.05:
        bg_dim(ctx)
        tm = wt(5, 'marketplace') - 0.3
        if t < tm:
            k = eb(p(t, S[5] - 0.05, S[5] + 0.4))
            ctx.save(); pop_in(ctx, 540, 900, k)
            card(ctx, 1, -400, -250, 800, 500, 50, (0.13, 0.13, 0.15))
            logo(ctx, -160, -150, 300)
            text(ctx, "Membresía mensual", -340, -10, 36, (0.75, 0.75, 0.8), 'l', bold=False)
            text(ctx, "Sumiago Start", -340, 70, 70, WHT, 'l')
            ka = eb(p(t, wt(5, 'start'), wt(5, 'start') + 0.35))
            ctx.save(); pop_in(ctx, 200, 170, ka); frr(ctx, -150, -40, 300, 80, 40, (0.15, 0.7, 0.35)); text(ctx, "ACTIVA", 30, 0, 34, WHT); check(ctx, -90, 0, 40, WHT, 7, 1); ctx.restore()
            ctx.restore()
        else:
            k = eo(p(t, tm, tm + 0.35)); td = wt(5, 'dropshipping'); ti = wt(5, 'impulsar')
            def cont(c, sx, sy, sw, sh):
                c.rectangle(sx, sy, sw, sh); col(c, (0.96, 0.96, 0.97)); c.fill()
                c.rectangle(sx, sy, sw, 130); col(c, BLK); c.fill(); text(c, "Marketplace", sx + sw / 2, sy + 68, 40, WHT)
                frr(c, sx + 30, sy + 160, sw - 60, 560, 24, WHT)
                frr(c, sx + 50, sy + 180, sw - 100, 300, 16, (0.3, 0.55, 0.9)); text(c, "Curso de Diseño", sx + sw / 2, sy + 330, 50, WHT)
                text(c, "Dropshipping", sx + 60, sy + 560, 34, BLK, 'l')
                text(c, "Otros lo venden por ti", sx + 60, sy + 610, 26, (0.45, 0.45, 0.5), 'l', bold=False)
                on = eo(p(t, td, td + 0.3))
                frr(c, sx + sw - 200, sy + 550, 130, 70, 35, (0.15, 0.7, 0.35) if on > 0.5 else (0.75, 0.75, 0.78))
                circ(c, sx + sw - 165 + 60 * on, sy + 585, 28, WHT)
                tap(c, sx + sw - 135, sy + 585, p(t, td - 0.25, td + 0.2))
                for j in range(8):
                    a = j / 8 * 2 * math.pi; kk = eo(p(t, ti + j * 0.12, ti + 0.6 + j * 0.12))
                    cx0, cy0 = sx + sw / 2, sy + 950
                    x1 = cx0 + math.cos(a) * 250; y1 = cy0 + math.sin(a) * 170
                    tree_link(c, cx0, cy0, x1, y1, kk, RED, 5, 0.5)
                    if kk > 0.9: avatar(c, x1, y1, 38, SKINS[j % 4], (0.2, 0.15, 0.1), AV2[j % 6])
                if t > ti: circ(c, sx + sw / 2, sy + 950, 60, RED); text(c, "Tu curso", sx + sw / 2, sy + 950, 24, WHT)
            phone_frame(ctx, cont, k, 540, 900, 0.4)
        return
    # 6: like
    if t < S[7] - 0.05:
        like_scene(ctx, t, 6); return
    # 7-8: Pedro, Laura tree
    if t < S[9] - 0.05:
        bg_dim(ctx)
        tP = wt(7, 'pedro'); tB = wt(7, 'bono'); tL = wt(8, 'laura'); tG = wt(8, 'segunda'); tC = wt(8, 'cobró')
        kJ = eb(p(t, S[7] - 0.05, S[7] + 0.35))
        ctx.save(); pop_in(ctx, 540, 500, kJ); J_AV(ctx, 0, 0, 110); ctx.restore()
        text(ctx, "Juancito", 540, 650, 40, WHT, a=kJ); badge(ctx, 540, 710, 'Start', 28, kJ)
        kp = eo(p(t, tP - 0.1, tP + 0.3))
        tree_link(ctx, 540, 740, 540, 900, kp)
        kp2 = eb(p(t, tP + 0.1, tP + 0.45))
        if kp2 > 0:
            ctx.save(); pop_in(ctx, 540, 1000, kp2); avatar(ctx, 0, 0, 95, *PEDRO); ctx.restore()
            text(ctx, "Pedro", 540, 1130, 38, WHT, a=kp2)
            badge(ctx, 540, 1188, 'Plus', 28, eb(p(t, wt(7, 'plus'), wt(7, 'plus') + 0.3)))
        fly(ctx, 540, 1000, 540, 500, p(t, tB - 0.2, tB + 0.6))
        kb = eb(p(t, tB + 0.4, tB + 0.7)) * (1 - p(t, S[8], S[8] + 0.3))
        if kb > 0:
            ctx.save(); pop_in(ctx, 820, 440, kb); label(ctx, "Bono de Bienvenida", 0, 0, 34, GOLD, BLK); ctx.restore()
        kl = eo(p(t, tL - 0.1, tL + 0.3))
        tree_link(ctx, 540, 1215, 540, 1370, kl)
        kl2 = eb(p(t, tL + 0.1, tL + 0.45))
        if kl2 > 0:
            ctx.save(); pop_in(ctx, 540, 1470, kl2); avatar(ctx, 0, 0, 95, *LAURA); ctx.restore()
            text(ctx, "Laura", 540, 1600, 38, WHT, a=kl2)
            badge(ctx, 540, 1658, 'Max', 28, eb(p(t, wt(8, 'max'), wt(8, 'max') + 0.3)))
        kg = eb(p(t, tG, tG + 0.35))
        if kg > 0:
            for (yy, lab) in ((1000, "1ª gen."), (1470, "2ª gen.")):
                ctx.save(); pop_in(ctx, 220, yy, kg); label(ctx, lab, 0, 0, 34, (0.25, 0.25, 0.28)); ctx.restore()
        fly(ctx, 540, 1470, 540, 500, p(t, tC - 0.1, tC + 0.8), h=300)
        fly(ctx, 540, 1470, 540, 1000, p(t, tC - 0.1, tC + 0.6), h=120)
        if t > tC + 0.7:
            k2 = eb(p(t, tC + 0.7, tC + 1.0)); ctx.save(); pop_in(ctx, 820, 440, k2); label(ctx, "Bono de Bienvenida", 0, 0, 34, GOLD, BLK); ctx.restore()
        return
    # 9: upgrade to Max
    if t < S[10] - 0.05:
        bg_dim(ctx)
        tm = wt(9, 'max'); td = wt(9, 'diferencia')
        k = eb(p(t, S[9] - 0.05, S[9] + 0.4))
        ctx.save(); pop_in(ctx, 540, 900, k)
        card(ctx, 1, -440, -420, 880, 840, 50, (0.13, 0.13, 0.15))
        J_AV(ctx, 0, -290, 80)
        text(ctx, "Tu membresía", 0, -160, 34, (0.75, 0.75, 0.8), bold=False)
        lv = ['Start', 'Plus', 'Pro', 'Max']
        pos = eio(p(t, wt(9, 'subió') - 0.1, tm + 0.2)) * 3
        for j, n in enumerate(lv):
            x = -300 + j * 200; on = pos >= j - 0.05
            circ(ctx, x, -40, 60, MEMB[n] if on else (0.3, 0.3, 0.33))
            text(ctx, n, x, -40, 32, WHT)
            if j < 3:
                frr(ctx, x + 62, -46, 76, 12, 6, (0.3, 0.3, 0.33)); frr(ctx, x + 62, -46, 76 * clamp(pos - j), 12, 6, RED)
        ring(ctx, -300 + pos * 200, -40, 72, GOLD, 8)
        kM = eb(p(t, tm, tm + 0.4))
        if kM > 0:
            ctx.save(); pop_in(ctx, 0, 120, kM); text(ctx, "Sumiago Max", 0, 0, 72, WHT); text(ctx, "la membresía más alta", 0, 70, 32, GOLD, bold=False); ctx.restore()
        kd = eb(p(t, td - 0.2, td + 0.2))
        if kd > 0:
            ctx.save(); pop_in(ctx, 0, 300, kd); frr(ctx, -300, -55, 600, 110, 55, RED); text(ctx, "Pagas solo la diferencia", 0, 0, 34, WHT); ctx.restore()
        ctx.restore()
        return
    # 10: Red 10
    if t < S[11] - 0.05:
        bg_dim(ctx)
        ctx.save(); pop_in(ctx, 540, 420, eb(p(t, S[10] - 0.05, S[10] + 0.3))); J_AV(ctx, 0, 0, 70); ctx.restore()
        badge(ctx, 540, 520, 'Max', 26)
        nl = p(t, S[10] + 0.2, wt(10, 'gana'))
        for lvl in range(10):
            kk = eo(p(nl * 10, lvl, lvl + 1))
            if kk <= 0: continue
            y = 600 + lvl * 95; n = min(3 + lvl * 2, 19); w = min(860, 140 + lvl * 80)
            for j in range(n):
                x = 540 - w / 2 + (w * (j + 0.5) / n)
                circ(ctx, x, y, 17 * kk, [RED, (0.3, 0.55, 0.9), GOLD, (0.25, 0.65, 0.45), (0.95, 0.5, 0.7)][(j + lvl) % 5])
            text(ctx, f"Nivel {lvl + 1}", 70, y, 24, (0.8, 0.8, 0.85), 'l', a=kk)
            age = t - (S[10] + 0.2 + (wt(10, 'gana') - S[10] - 0.2) * lvl / 10)
            if 0 < age < 0.9: coin(ctx, 960, y - age * 80, 22, 1 - age / 0.9)
        kb = eb(p(t, wt(10, 'bono'), wt(10, 'bono') + 0.4))
        if kb > 0:
            ctx.save(); pop_in(ctx, 540, 1610, kb); label(ctx, "Bono Red 10", 0, 0, 56, GOLD, BLK); ctx.restore()
        return
    # 11: Fondo comunidad + ganancia compartida
    if t < S[12] - 0.05:
        bg_dim(ctx)
        tg = wt(11, 'ganancia') - 0.2
        if t < tg:
            k = eb(p(t, S[11] - 0.05, S[11] + 0.35))
            ctx.save(); pop_in(ctx, 540, 1000, k)
            ctx.move_to(-230, -260); ctx.line_to(230, -260); ctx.line_to(200, 280); ctx.curve_to(180, 330, -180, 330, -200, 280); ctx.close_path()
            col(ctx, WHT, 0.18); ctx.fill_preserve(); col(ctx, WHT); ctx.set_line_width(8); ctx.stroke()
            lvl = p(t, S[11] + 0.3, tg)
            ctx.save(); ctx.move_to(-230, -260); ctx.line_to(230, -260); ctx.line_to(200, 280); ctx.curve_to(180, 330, -180, 330, -200, 280); ctx.close_path(); ctx.clip()
            ctx.rectangle(-300, 320 - 600 * lvl, 600, 700); col(ctx, GOLD); ctx.fill(); ctx.restore()
            text(ctx, "Fondo Comunidad", 0, -330, 52, WHT)
            ctx.restore()
            for j in range(7):
                x = 120 + j * 140; ka = eb(p(t, S[11] + 0.1 + j * 0.08, S[11] + 0.4 + j * 0.08))
                ctx.save(); pop_in(ctx, x, 420, ka); avatar(ctx, 0, 0, 48, SKINS[j % 4], (0.2, 0.15, 0.1), AV2[j % 6]); ctx.restore()
                ph = (t * 1.3 + j * 0.3) % 1
                if t > S[11] + 0.5: coin(ctx, lerp(x, 540, ph), lerp(480, 760, ph), 18, 1 - ph * 0.3)
        else:
            k = eb(p(t, tg, tg + 0.35))
            ctx.save(); pop_in(ctx, 540, 400, k); label(ctx, "Ganancia Compartida", 0, 0, 52, GOLD, BLK); ctx.restore()
            avatar(ctx, 540, 1250, 90, *PEDRO); text(ctx, "Pedro gana", 540, 1380, 36, WHT)
            J_AV(ctx, 300, 760, 90); text(ctx, "Juancito", 300, 890, 34, WHT)
            ksp = p(t, wt(11, 'mitad') - 0.2, wt(11, 'mitad') + 0.7)
            coin(ctx, 540, 1080, 60)
            if ksp > 0:
                q = eio(ksp)
                ctx.save(); ctx.translate(lerp(540, 300, q), lerp(1080, 960, q)); ctx.new_sub_path(); ctx.arc(0, 0, 60, math.pi / 2, 3 * math.pi / 2); ctx.close_path(); col(ctx, GOLD); ctx.fill(); ctx.restore()
                text(ctx, "50%", 300, 1030, 44, GOLD, a=p(ksp, 0.7, 1))
                text(ctx, "50%", 760, 1080, 44, GOLD, a=p(ksp, 0.7, 1))
        return
    # 12: Bono Lider
    if t < S[13] - 0.05:
        bg_dim(ctx)
        k = eb(p(t, S[12] - 0.05, S[12] + 0.35))
        ctx.save(); pop_in(ctx, 540, 430, k); J_AV(ctx, 0, 0, 90)
        col(ctx, GOLD); ctx.move_to(-60, -95); ctx.line_to(-60, -150); ctx.line_to(-30, -120); ctx.line_to(0, -165); ctx.line_to(30, -120); ctx.line_to(60, -150); ctx.line_to(60, -95); ctx.close_path(); ctx.fill()
        ctx.restore()
        badge(ctx, 540, 545, 'Max', 26)
        tg = wt(12, 'seis')
        for g in range(6):
            kk = eb(p(t, tg - 0.3 + g * 0.15, tg + g * 0.15))
            y = 680 + g * 140
            ctx.save(); pop_in(ctx, 540, y, kk)
            frr(ctx, -380, -52, 760, 104, 52, (0.2, 0.2, 0.23)); rr(ctx, -380, -52, 760, 104, 52); col(ctx, GOLD); ctx.set_line_width(4); ctx.stroke()
            text(ctx, f"Generación {g + 1}", -330, 0, 36, WHT, 'l')
            for j in range(4): circ(ctx, 130 + j * 60, 0, 22, [RED, (0.3, 0.55, 0.9), (0.25, 0.65, 0.45), (0.95, 0.5, 0.7)][j])
            ctx.restore()
        kb = eb(p(t, wt(12, 'líder'), wt(12, 'líder') + 0.4))
        if kb > 0: ctx.save(); pop_in(ctx, 540, 1600, kb); label(ctx, "Bono Líder", 0, 0, 56, GOLD, BLK); ctx.restore()
        return
    # 13: Residual
    if t < S[14] - 0.05:
        bg_dim(ctx)
        k = eb(p(t, S[13] - 0.05, S[13] + 0.35))
        ctx.save(); pop_in(ctx, 540, 900, k)
        ring(ctx, 0, 0, 330, (1, 1, 1), 10, 0.25)
        months = ['ENE', 'FEB', 'MAR', 'ABR', 'MAY', 'JUN', 'JUL', 'AGO', 'SEP', 'OCT', 'NOV', 'DIC']
        cur = p(t, S[13] + 0.2, E[13]) * 12
        for j, m in enumerate(months):
            a = -math.pi / 2 + j * math.pi / 6; x = math.cos(a) * 330; y = math.sin(a) * 330
            on = cur >= j
            circ(ctx, x, y, 56, RED if on else (0.25, 0.25, 0.28)); text(ctx, m, x, y, 26, WHT)
            age = cur - j
            if 0 < age < 1: coin(ctx, x * (1 - eo(age)), y * (1 - eo(age)), 26)
        coin(ctx, 0, 0, 110)
        ctx.restore()
        kb = eb(p(t, wt(13, 'residual'), wt(13, 'residual') + 0.4))
        if kb > 0: ctx.save(); pop_in(ctx, 540, 1430, kb); label(ctx, "Bono Residual", 0, 0, 56, GOLD, BLK); ctx.restore()
        return
    # 14: Retiros
    if t < S[15] - 0.05:
        bg_dim(ctx)
        tr = wt(14, 'retiran'); tb = wt(14, 'retiros')
        avatar(ctx, 300, 700, 100, *PEDRO); text(ctx, "Pedro retira", 300, 840, 34, WHT)
        frr(ctx, 620, 600, 300, 200, 26, (0.15, 0.6, 0.35)); text(ctx, "Banco", 770, 700, 40, WHT)
        for j in range(5):
            kk = p(t, tr + j * 0.12, tr + 0.6 + j * 0.12)
            if 0 < kk < 1: coin(ctx, lerp(400, 640, eio(kk)), 700 - math.sin(kk * math.pi) * 80, 26)
        J_AV(ctx, 540, 1250, 100); text(ctx, "Juancito", 540, 1390, 36, WHT)
        fly(ctx, 540, 760, 540, 1250, p(t, tb, tb + 0.7), 40, 60)
        k5 = eb(p(t, wt(14, '5%'), wt(14, '5%') + 0.4))
        if k5 > 0: ctx.save(); pop_in(ctx, 760, 1150, k5); circ(ctx, 0, 0, 80, GOLD); text(ctx, "5%", 0, 0, 52, BLK); ctx.restore()
        kb = eb(p(t, tb, tb + 0.4))
        if kb > 0: ctx.save(); pop_in(ctx, 540, 1560, kb); label(ctx, "Bono de Retiros", 0, 0, 56, GOLD, BLK); ctx.restore()
        return
    # 15: Mundial
    if t < S[16] - 0.05:
        bg_dim(ctx)
        k = eb(p(t, S[15] - 0.05, S[15] + 0.4))
        ctx.save(); pop_in(ctx, 540, 820, k)
        circ(ctx, 0, 0, 230, (0.2, 0.45, 0.85)); col(ctx, (0.3, 0.7, 0.4))
        for (x, y, r) in ((-80, -60, 80), (60, 40, 95), (-40, 120, 50), (120, -110, 45)): ctx.new_sub_path(); ctx.arc(x, y, r, 0, 6.3); ctx.fill()
        ctx.save(); ctx.new_sub_path(); ctx.arc(0, 0, 230, 0, 6.3); ctx.clip(); ctx.restore()
        ring(ctx, 0, 0, 230, WHT, 6)
        ctx.restore()
        k10 = eb(p(t, wt(15, '10%'), wt(15, '10%') + 0.4))
        if k10 > 0: ctx.save(); pop_in(ctx, 820, 620, k10); circ(ctx, 0, 0, 95, GOLD); text(ctx, "10%", 0, 0, 58, BLK); ctx.restore()
        t5 = wt(15, 'directos') - 0.3
        J_AV(ctx, 540, 1330, 95)
        for j in range(5):
            a = math.pi + (j + 0.5) * math.pi / 5; x = 540 + math.cos(a) * 280; y = 1330 - math.sin(a) * -200 + 90
            kk = eb(p(t, t5 + j * 0.12, t5 + 0.3 + j * 0.12))
            if kk > 0:
                ctx.save(); pop_in(ctx, x, y + 120, kk); avatar(ctx, 0, 0, 55, SKINS[j % 4], (0.2, 0.15, 0.1), AV2[j]); badge(ctx, 0, 75, 'Max', 22); ctx.restore()
        kb = eb(p(t, wt(15, 'mundial'), wt(15, 'mundial') + 0.4))
        if kb > 0: ctx.save(); pop_in(ctx, 540, 420, kb); label(ctx, "Bono Mundial", 0, 0, 56, GOLD, BLK); ctx.restore()
        return
    # 16: wallet
    if t < S[17] - 0.05:
        bg_dim(ctx)
        k = eo(p(t, S[16] - 0.05, S[16] + 0.35))
        t5 = wt(16, '5'); t20 = wt(16, '20'); tb = wt(16, 'billetera')
        def cont(c, sx, sy, sw, sh):
            c.rectangle(sx, sy, sw, sh); col(c, (0.07, 0.07, 0.08)); c.fill()
            text(c, "Mi Billetera", sx + sw / 2, sy + 100, 44, WHT)
            frr(c, sx + 40, sy + 170, sw - 80, 260, 30, RED)
            text(c, "Saldo de bonos", sx + 80, sy + 230, 30, WHT, 'l', bold=False)
            for j in range(6): circ(c, sx + 90 + j * 34, sy + 330, 12, WHT, 0.8)
            for j, (d, tt) in enumerate((("Día 5", t5), ("Día 20", t20))):
                kk = eb(p(t, tt - 0.1, tt + 0.3))
                c.save(); pop_in(c, sx + sw / 2 + (j - 0.5) * 320, sy + 600, kk)
                frr(c, -140, -110, 280, 220, 26, WHT); frr(c, -140, -110, 280, 70, 26, BLK); c.rectangle(-140, -60, 280, 20); col(c, BLK); c.fill()
                text(c, "PAGO", 0, -75, 26, WHT); text(c, d, 0, 40, 56, RED); c.restore()
            frr(c, sx + 40, sy + 860, sw - 80, 110, 55, (0.15, 0.7, 0.35)); text(c, "Retirar", sx + sw / 2, sy + 915, 40, WHT)
            tap(c, sx + sw / 2, sy + 915, p(t, tb - 0.2, tb + 0.3))
            if t > tb + 0.2:
                kc = eb(p(t, tb + 0.2, tb + 0.5)); c.save(); pop_in(c, sx + sw / 2, sy + 1100, kc); circ(c, 0, 0, 60, (0.15, 0.7, 0.35)); c.restore()
                check(c, sx + sw / 2, sy + 1100, 70, WHT, 10, p(t, tb + 0.3, tb + 0.6))
        phone_frame(ctx, cont, k, 540, 1300, 0.3)
        return
    # 17: 12 months later
    if t < S[18] - 0.05:
        tl = wt(17, 'juancito') - 0.2
        if t < tl:
            bg_dim(ctx)
            k = eb(p(t, S[17] - 0.05, S[17] + 0.35))
            ctx.save(); pop_in(ctx, 540, 900, k)
            text(ctx, "12", 0, -60, 260, GOLD); text(ctx, "MESES DESPUÉS", 0, 140, 72, WHT); ctx.restore()
        else:
            def ex(c):
                k = eb(p(t, tl, tl + 0.4))
                c.save(); pop_in(c, 300, 560, k)
                frr(c, -230, -180, 460, 360, 30, WHT); text(c, "Ingreso extra", 0, -125, 34, BLK)
                for j in range(6):
                    hh = 30 + j * 28 * eo(p(t, tl + 0.2 + j * 0.1, tl + 0.5 + j * 0.1))
                    frr(c, -190 + j * 65, 140 - hh, 48, hh, 8, RED if j == 5 else (0.3, 0.55, 0.9))
                c.restore()
                km = eb(p(t, wt(17, 'marketplace'), wt(17, 'marketplace') + 0.35))
                if km > 0:
                    c.save(); pop_in(c, 800, 860, km); frr(c, -220, -55, 440, 110, 55, (0.15, 0.7, 0.35)); text(c, "¡Nueva venta!", 0, 0, 38, WHT); c.restore()
            scene_room(ctx, t, 'happy', arm_up=1.2 * eo(p(t, tl, tl + 0.4)), extra=ex)
        return
    # 18: tareas diarias -> referidos de regalo
    if t < S[19] - 0.05:
        bg_dim(ctx)
        k = eb(p(t, S[18] - 0.05, S[18] + 0.35))
        ctx.save(); pop_in(ctx, 540, 720, k)
        card(ctx, 1, -400, -330, 800, 660)
        text(ctx, "Tareas Diarias", 0, -260, 50, BLK)
        for j in range(4):
            y = -150 + j * 110; kk = p(t, S[18] + 0.4 + j * 0.35, S[18] + 0.7 + j * 0.35)
            frr(ctx, -340, y - 40, 80, 80, 16, (0.15, 0.7, 0.35) if kk > 0 else (0.9, 0.9, 0.92))
            if kk > 0: check(ctx, -300, y, 50, WHT, 8, kk)
            text(ctx, ["Publica tu video", "Comparte en estados", "Sube a TikTok", "Responde mensajes"][j], -230, y, 34, BLK, 'l')
        ctx.restore()
        tg = wt(18, 'regala') - 0.3
        kg = eb(p(t, tg, tg + 0.4))
        if kg > 0:
            ctx.save(); pop_in(ctx, 540, 1350, kg)
            frr(ctx, -110, -60, 220, 160, 14, RED); ctx.rectangle(-20, -60, 40, 160); col(ctx, GOLD); ctx.fill()
            lid = eo(p(t, tg + 0.3, tg + 0.6))
            ctx.save(); ctx.translate(0, -60 - 60 * lid); ctx.rotate(-0.4 * lid); frr(ctx, -125, -40, 250, 50, 10, DRED); ctx.restore()
            ctx.restore()
            for j in range(5):
                kk = eo(p(t, tg + 0.5 + j * 0.12, tg + 0.9 + j * 0.12))
                if kk > 0:
                    a = math.pi + (j + 0.5) * math.pi / 5
                    x = 540 + math.cos(a) * 330 * kk; y = 1300 + math.sin(a) * 260 * kk
                    avatar(ctx, x, y, 50, SKINS[j % 4], (0.2, 0.15, 0.1), AV2[j])
            kr = eb(p(t, wt(18, 'referidos'), wt(18, 'referidos') + 0.4))
            if kr > 0: ctx.save(); pop_in(ctx, 540, 1580, kr); label(ctx, "Referidos de regalo", 0, 0, 46, GOLD, BLK); ctx.restore()
        return
    # 19: chat community
    if t < S[20] - 0.05:
        bg_dim(ctx)
        k = eo(p(t, S[19] - 0.05, S[19] + 0.35))
        def cont(c, sx, sy, sw, sh):
            c.rectangle(sx, sy, sw, sh); col(c, (0.96, 0.96, 0.97)); c.fill()
            c.rectangle(sx, sy, sw, 130); col(c, RED); c.fill(); text(c, "Chat Sumiago", sx + sw / 2, sy + 68, 40, WHT)
            chats = [("Pedro", "¡Vamos con todo!", PEDRO), ("Laura", "Gracias por invitarme", LAURA), ("Andrés", "¿Me ayudas con mi portada?", (SKINS[2], BLK, (0.25, 0.65, 0.45), 'short')),
                     ("Sofía", "¡Ya vendí mi primer producto!", (SKINS[0], (0.4, 0.2, 0.1), (0.95, 0.6, 0.15), 'long')), ("Carlos", "Nos vemos en la reunión", (SKINS[1], BLK, (0.55, 0.3, 0.85), 'cap'))]
            for j, (nm, msg, av) in enumerate(chats):
                kk = eb(p(t, S[19] + 0.3 + j * 0.3, S[19] + 0.6 + j * 0.3))
                y = sy + 170 + j * 170
                c.save(); pop_in(c, sx + sw / 2, y + 70, kk)
                frr(c, -sw / 2 + 25, -70, sw - 50, 150, 22, WHT)
                avatar(c, -sw / 2 + 100, 0, 50, *av)
                text(c, nm, -sw / 2 + 175, -22, 32, BLK, 'l'); text(c, msg, -sw / 2 + 175, 25, 26, (0.45, 0.45, 0.5), 'l', bold=False)
                circ(c, sw / 2 - 70, 0, 18, RED); c.restore()
        phone_frame(ctx, cont, k, 540, 1300, 0.3)
        for j in range(6):
            hk = t - wt(19, 'feliz') - j * 0.15
            if 0 < hk < 1.6: heart(ctx, 180 + j * 140, 1500 - hk * 400, 36, RED, 1 - hk / 1.6)
        return
    # 20: Juancito + Sumiago
    if t < S[21] - 0.05:
        t2 = wt(20, 'y')
        bg_dim(ctx)
        kj = eb(p(t, S[20] - 0.05, S[20] + 0.4))
        ctx.save(); pop_in(ctx, 330, 1350, kj); juancito(ctx, 0, 0, 1.0, 'happy', wave_arm=t * 6); ctx.restore()
        kl = eb(p(t, wt(20, 'sumiago') - 0.1, wt(20, 'sumiago') + 0.35))
        if kl > 0: ctx.save(); pop_in(ctx, 540, 520, kl); frr(ctx, -330, -120, 660, 240, 40, WHT); logo(ctx, 0, 0, 560, dark=True); ctx.restore()
        kh = eb(p(t, wt(20, 'usuario') - 0.1, wt(20, 'usuario') + 0.35))
        if kh > 0:
            ctx.save(); pop_in(ctx, 780, 1000, kh * (1 + 0.08 * math.sin(t * 8))); heart(ctx, 0, 0, 120, RED); ctx.restore()
        return
    # 21: CTA comment
    tc = wt(21, 'comenta'); E_ = E[21]
    bg_dim(ctx)
    k = eb(p(t, S[21] - 0.05, S[21] + 0.35)) * (1 - eo(p(t, E_ + 0.4, E_ + 0.7)))
    if k > 0:
        ctx.save(); pop_in(ctx, 540, 1000, k)
        frr(ctx, -440, -110, 880, 220, 110, WHT)
        J_AV(ctx, -330, 0, 70)
        s = "SUMIAGO"; n = int(len(s) * p(t, tc, tc + 0.6))
        text(ctx, s[:n] if n else "Escribe un comentario...", -230, 0, 60 if n else 36, BLK if n else (0.6, 0.6, 0.65), 'l')
        circ(ctx, 350, 0, 60, RED); col(ctx, WHT); ctx.move_to(325, -30); ctx.line_to(385, 0); ctx.line_to(325, 30); ctx.close_path(); ctx.fill()
        ctx.restore()
        tap(ctx, 890, 1000, p(t, tc + 0.7, tc + 1.1))
    kl = eo(p(t, E_ + 0.5, E_ + 1.0))
    if kl > 0:
        ctx.rectangle(0, 0, W, H); col(ctx, (0.05, 0.05, 0.06), 0.85 * kl); ctx.fill()
        ctx.save(); s2 = lerp(0.6, 1, eb(p(t, E_ + 0.6, E_ + 1.1))); pop_in(ctx, 540, 860, s2)
        logo(ctx, 0, 0, 640, kl); text(ctx, "sumiago.com", 0, 260, 80, WHT, a=kl); ctx.restore()

AV2 = [(0.95, 0.5, 0.3), (0.35, 0.6, 0.95), (0.7, 0.45, 0.9), (0.95, 0.75, 0.2), (0.3, 0.75, 0.55), (0.95, 0.4, 0.6)]

def tag(ctx, t):
    if t > E[21] + 0.5: return
    w = tw(ctx, "Historia de ejemplo", 26) + 40
    frr(ctx, W / 2 - w / 2, 1800, w, 52, 26, BLK, 0.55); text(ctx, "Historia de ejemplo", W / 2, 1826, 26, WHT, a=0.9)

def frame(t):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); ctx = cairo.Context(s)
    scene(ctx, t); tag(ctx, t); R.captions(ctx, t); s.flush(); return s

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        for tt in sys.argv[2:]: frame(float(tt)).write_to_png(f'st_{float(tt):06.1f}.png')
        sys.exit()
    if sys.argv[1] == 'info':
        print(json.dumps({'S': S, 'E': E, 'TOTAL': TOTAL})); sys.exit()
    f0, f1, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', out + '.tmp.mp4'], stdin=subprocess.PIPE)
    for fi in range(f0, f1): pr.stdin.write(bytes(frame(fi / FPS).get_data()))
    pr.stdin.close()
    if pr.wait() == 0: os.rename(out + '.tmp.mp4', out)
