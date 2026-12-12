import cairocffi as cairo, math, json, subprocess, sys, random, wave, os
W, H, FPS = 1080, 1920, 30
_sc = cairo.Context.scale
def _safe_scale(self, sx, sy=None):
    sy = sx if sy is None else sy
    sx = sx if abs(sx) > 1e-4 else 1e-4; sy = sy if abs(sy) > 1e-4 else 1e-4
    _sc(self, sx, sy)
cairo.Context.scale = _safe_scale
RED = (0.87, 0.12, 0.16); DRED = (0.62, 0.06, 0.09); BLK = (0.07, 0.07, 0.08)
WHT = (1, 1, 1); GRY = (0.55, 0.56, 0.6); GOLD = (1.0, 0.76, 0.1)
FONT = "Fira Sans"
VOZ = 'voz'
L = json.load(open('guion.json'))

# ---------------- timing ----------------
def wavdur(f):
    w = wave.open(f); return w.getnframes() / w.getframerate()
DUR = [wavdur(f'{VOZ}/l{i:02d}.wav') for i in range(len(L))]
S = []; t = 0.5
for i, d in enumerate(DUR):
    S.append(t); t += d + (0.45 if i in (8, 9) else 0.32)
E = [S[i] + DUR[i] for i in range(len(L))]
TOTAL = E[-1] + 2.6

WORDS = []  # per line: list of (word, start)
for i, l in enumerate(L):
    ws = l['t'].split()
    wt = [len(w) + (4 if w[-1] in ',.:?' else 0) + 2 for w in ws]
    tot = sum(wt); c = 0; out = []
    for w, k in zip(ws, wt):
        out.append((w, S[i] + DUR[i] * c / tot)); c += k
    WORDS.append(out)

def wt(i, sub, n=0):
    k = 0
    for w, s in WORDS[i]:
        if sub in w.lower():
            if k == n: return s
            k += 1
    return S[i]

def clamp(x, a=0, b=1): return max(a, min(b, x))
def p(t, a, b): return clamp((t - a) / (b - a)) if b != a else float(t >= a)
def eo(x): return 1 - (1 - x) ** 3
def eio(x): return 3 * x * x - 2 * x * x * x
def eb(x):
    if x <= 0: return 0
    if x >= 1: return 1
    c1 = 1.9; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def lerp(a, b, k): return a + (b - a) * k

# ---------------- drawing helpers ----------------
def col(ctx, c, a=1.0):
    ctx.set_source_rgba(c[0], c[1], c[2], (c[3] if len(c) > 3 else 1) * a)
def rr(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()
def frr(ctx, x, y, w, h, r, c, a=1):
    rr(ctx, x, y, w, h, r); col(ctx, c, a); ctx.fill()
def circ(ctx, x, y, r, c, a=1):
    ctx.new_sub_path(); ctx.arc(x, y, r, 0, 2 * math.pi); col(ctx, c, a); ctx.fill()
def ring(ctx, x, y, r, c, lw, a=1):
    ctx.new_sub_path(); ctx.arc(x, y, r, 0, 2 * math.pi); col(ctx, c, a); ctx.set_line_width(lw); ctx.stroke()
def font(ctx, size, bold=True):
    ctx.select_font_face(FONT, 0, 1 if bold else 0); ctx.set_font_size(size)
def tw(ctx, s, size, bold=True):
    font(ctx, size, bold); return ctx.text_extents(s)[4]
def text(ctx, s, x, y, size, c=WHT, align='c', bold=True, a=1):
    font(ctx, size, bold); w = ctx.text_extents(s)[4]
    xx = x - w / 2 if align == 'c' else (x - w if align == 'r' else x)
    ctx.move_to(xx, y + size * 0.35); col(ctx, c, a); ctx.show_text(s)
    return w
def star_path(ctx, cx, cy, R, r=None):
    r = r or R * 0.45
    for k in range(10):
        ang = -math.pi / 2 + k * math.pi / 5; rad = R if k % 2 == 0 else r
        x, y = cx + rad * math.cos(ang), cy + rad * math.sin(ang)
        (ctx.move_to if k == 0 else ctx.line_to)(x, y)
    ctx.close_path()
def star(ctx, cx, cy, R, c, a=1):
    star_path(ctx, cx, cy, R); col(ctx, c, a); ctx.fill()
def heart(ctx, x, y, s, c, a=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 0.35); ctx.curve_to(-1.2, -0.4, -0.5, -1.2, 0, -0.5)
    ctx.curve_to(0.5, -1.2, 1.2, -0.4, 0, 0.35); ctx.close_path()
    col(ctx, c, a); ctx.fill(); ctx.restore()
def scissors(ctx, x, y, s, c=WHT, a=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    col(ctx, c, a); ctx.set_line_width(0.13); ctx.set_line_cap(1)
    for sg in (-1, 1):
        ctx.move_to(sg * 0.18, 0.15); ctx.line_to(-sg * 0.45, -0.75); ctx.stroke()
        ctx.new_sub_path(); ctx.arc(sg * 0.32, 0.45, 0.2, 0, 2 * math.pi); ctx.stroke()
    ctx.restore()
def check(ctx, x, y, s, c=WHT, lw=10, k=1):
    col(ctx, c); ctx.set_line_width(lw); ctx.set_line_cap(1); ctx.set_line_join(1)
    pts = [(-0.45, 0), (-0.12, 0.33), (0.5, -0.35)]
    ctx.move_to(x + pts[0][0] * s, y + pts[0][1] * s)
    if k < 0.4:
        q = k / 0.4; ctx.line_to(x + lerp(pts[0][0], pts[1][0], q) * s, y + lerp(pts[0][1], pts[1][1], q) * s)
    else:
        ctx.line_to(x + pts[1][0] * s, y + pts[1][1] * s); q = (k - 0.4) / 0.6
        ctx.line_to(x + lerp(pts[1][0], pts[2][0], q) * s, y + lerp(pts[1][1], pts[2][1], q) * s)
    ctx.stroke()
def tap(ctx, x, y, k):
    # k in 0..1 (ripple)
    if k <= 0 or k >= 1: return
    ring(ctx, x, y, 20 + 50 * eo(k), WHT, 6, 1 - k)
    circ(ctx, x, y, 26, WHT, 0.85 * (1 - k * 0.7))
def thumbs(ctx, x, y, s, c=WHT):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    frr(ctx, -0.55, -0.05, 0.28, 0.75, 0.08, c)
    frr(ctx, -0.2, -0.1, 0.75, 0.8, 0.18, c)
    ctx.save(); ctx.translate(-0.1, -0.05); ctx.rotate(-0.35)
    frr(ctx, 0, -0.7, 0.3, 0.75, 0.15, c); ctx.restore()
    ctx.restore()

# ---------------- people ----------------
SKINS = [(0.96, 0.8, 0.66), (0.78, 0.56, 0.4), (0.55, 0.36, 0.24), (0.98, 0.86, 0.74)]
def person(ctx, x, yf, sc, shirt, pants, skin, hair, style='short', phase=None, face=1, wave_arm=0, stripes=None, arm_up=0):
    ctx.save(); ctx.translate(x, yf); ctx.scale(sc * face, sc)
    sw = math.sin(phase) * 0.45 if phase is not None else 0
    bob = abs(math.sin(phase)) * -6 if phase is not None else 0
    ctx.translate(0, bob)
    for sg, a in ((1, sw), (-1, -sw)):
        ctx.save(); ctx.translate(sg * 17, -150); ctx.rotate(a)
        frr(ctx, -18, 0, 36, 150, 15, pants)
        frr(ctx, -20, 132, 50, 22, 10, BLK)
        ctx.restore()
    # back arm
    ctx.save(); ctx.translate(-50, -285); ctx.rotate(0.12 - sw * 0.6)
    frr(ctx, -15, 0, 30, 140, 15, shirt); circ(ctx, 0, 140, 16, skin); ctx.restore()
    frr(ctx, -58, -310, 116, 175, 44, shirt)
    if stripes:
        ctx.save(); rr(ctx, -58, -310, 116, 175, 44); ctx.clip()
        for yy in range(-290, -130, 32):
            ctx.rectangle(-60, yy, 120, 13); col(ctx, stripes); ctx.fill()
        ctx.restore()
    if style == 'apron':
        frr(ctx, -46, -270, 92, 150, 16, BLK)
        frr(ctx, -18, -235, 36, 30, 6, (0.25, 0.25, 0.27))
    # front arm
    ctx.save(); ctx.translate(50, -285)
    if wave_arm:
        ctx.rotate(-2.4 + math.sin(wave_arm) * 0.35)
    elif arm_up:
        ctx.rotate(-arm_up)
    else:
        ctx.rotate(-0.12 + sw * 0.6)
    frr(ctx, -15, 0, 30, 140, 15, shirt); circ(ctx, 0, 140, 16, skin); ctx.restore()
    frr(ctx, -16, -330, 32, 30, 8, skin)
    head(ctx, 0, -360, skin, hair, style)
    ctx.restore()
def head(ctx, x, y, skin, hair, style):
    if style == 'afro':
        circ(ctx, x, y - 18, 66, hair)
    if style == 'long':
        frr(ctx, x - 52, y - 40, 104, 120, 40, hair)
    circ(ctx, x, y, 47, skin)
    circ(ctx, x - 44, y + 4, 10, skin); circ(ctx, x + 44, y + 4, 10, skin)
    if style in ('short', 'long', 'cap', 'afro2'):
        ctx.new_sub_path(); ctx.arc(x, y - 6, 48, math.pi * 1.05, math.pi * 1.95); ctx.close_path(); col(ctx, hair); ctx.fill()
    if style == 'cap':
        ctx.new_sub_path(); ctx.arc(x, y - 10, 50, math.pi, 2 * math.pi); ctx.close_path(); col(ctx, hair); ctx.fill()
        frr(ctx, x - 5, y - 18, 70, 14, 7, hair)
    if style == 'gray':
        ctx.new_sub_path(); ctx.arc(x - 40, y - 5, 16, 0, 2 * math.pi); col(ctx, (0.85, 0.85, 0.85)); ctx.fill()
        ctx.new_sub_path(); ctx.arc(x + 40, y - 5, 16, 0, 2 * math.pi); ctx.fill()
        for sg in (-1, 1): ring(ctx, x + sg * 18, y - 4, 13, BLK, 4)
    if style in ('beard', 'apron'):
        ctx.move_to(x - 46, y); ctx.curve_to(x - 46, y + 70, x - 20, y + 95, x, y + 95)
        ctx.curve_to(x + 20, y + 95, x + 46, y + 70, x + 46, y); ctx.line_to(x + 30, y + 10)
        ctx.curve_to(x + 20, y + 35, x - 20, y + 35, x - 30, y + 10); ctx.close_path(); col(ctx, (0.12, 0.1, 0.09)); ctx.fill()
        frr(ctx, x - 22, y + 22, 44, 9, 4, (0.12, 0.1, 0.09))
    circ(ctx, x - 16, y - 4, 5, BLK); circ(ctx, x + 16, y - 4, 5, BLK)
    if style not in ('beard', 'apron'):
        ctx.new_sub_path(); ctx.arc(x, y + 14, 14, 0.2, math.pi - 0.2); col(ctx, (0.3, 0.12, 0.1)); ctx.set_line_width(4); ctx.stroke()

CROWD = [  # shirt, pants, skin, hair, style, stripes
    ((0.95, 0.55, 0.15), (0.2, 0.22, 0.3), SKINS[1], (0.15, 0.1, 0.08), 'afro', None),
    ((0.98, 0.8, 0.2), (0.15, 0.15, 0.2), SKINS[0], (0.35, 0.2, 0.1), 'short', (0.95, 0.65, 0.1)),
    ((0.85, 0.15, 0.2), (0.25, 0.25, 0.3), SKINS[3], (0.95, 0.8, 0.4), 'long', None),
    ((0.3, 0.55, 0.9), (0.15, 0.15, 0.2), SKINS[2], (0.1, 0.1, 0.1), 'cap', None),
    ((0.95, 0.55, 0.75), (0.2, 0.2, 0.25), SKINS[1], (0.1, 0.08, 0.06), 'short', None),
    ((0.95, 0.5, 0.2), (0.35, 0.25, 0.2), SKINS[0], (0.8, 0.8, 0.8), 'gray', None),
    ((0.3, 0.75, 0.6), (0.15, 0.15, 0.2), SKINS[2], (0.1, 0.08, 0.06), 'afro2', None),
]

# ---------------- clouds / exterior ----------------
CLOUDS = [(100, 180, 1.0), (760, 120, 0.8), (1300, 260, 1.1), (-400, 300, 0.9), (420, 330, 0.7), (1800, 150, 0.9), (-900, 200, 1.0)]
def cloud(ctx, x, y, s, a=0.95):
    for dx, dy, r in ((0, 0, 40), (45, -18, 50), (95, 0, 38), (45, 12, 40)):
        circ(ctx, x + dx * s, y + dy * s, r * s, WHT, a)

def facade(ctx, ox, t, full=True, chair_client=False):
    ctx.save(); ctx.translate(ox, 0)
    frr(ctx, 30, 600, 1020, 40, 6, (0.2, 0.2, 0.22))
    ctx.rectangle(40, 636, 1000, 560); col(ctx, (0.97, 0.94, 0.86)); ctx.fill()
    ctx.save(); ctx.rectangle(40, 636, 1000, 560); ctx.clip()
    col(ctx, (0.6, 0.5, 0.35), 0.10); ctx.set_line_width(2)
    for k in range(-20, 30):
        ctx.move_to(40 + k * 50, 636); ctx.line_to(40 + k * 50 + 560, 1196); ctx.stroke()
        ctx.move_to(40 + k * 50, 1196); ctx.line_to(40 + k * 50 + 560, 636); ctx.stroke()
    ctx.restore()
    # arch window
    ctx.new_sub_path(); ctx.arc(870, 790, 85, math.pi, 2 * math.pi); ctx.line_to(955, 1060); ctx.line_to(785, 1060); ctx.close_path()
    col(ctx, (0.78, 0.88, 0.95)); ctx.fill_preserve(); col(ctx, (0.85, 0.68, 0.3)); ctx.set_line_width(10); ctx.stroke()
    # posts + sign
    for px in (440, 640):
        ctx.rectangle(px - 4, 390, 8, 80); col(ctx, BLK); ctx.fill()
    frr(ctx, 320, 455, 440, 120, 14, BLK)
    frr(ctx, 330, 465, 420, 100, 10, RED)
    rr(ctx, 340, 475, 400, 80, 8); col(ctx, WHT, 0.7); ctx.set_line_width(3); ctx.stroke()
    text(ctx, "BARBERÍA", 540, 515, 66, WHT)
    # lamp
    ctx.rectangle(338, 636, 4, 60); col(ctx, BLK); ctx.fill()
    ctx.new_sub_path(); ctx.arc(340, 728, 46, math.pi, 2 * math.pi); ctx.close_path(); col(ctx, RED); ctx.fill()
    circ(ctx, 340, 732, 12, (1, 0.95, 0.7))
    # clock
    circ(ctx, 190, 790, 62, BLK); circ(ctx, 190, 790, 54, WHT)
    for k in range(12):
        a = k * math.pi / 6; circ(ctx, 190 + 44 * math.cos(a), 790 + 44 * math.sin(a), 3, BLK)
    col(ctx, BLK); ctx.set_line_width(6); ctx.set_line_cap(1)
    a1 = t * 0.4; a2 = t * 4.8
    ctx.move_to(190, 790); ctx.line_to(190 + 28 * math.sin(a1), 790 - 28 * math.cos(a1)); ctx.stroke()
    ctx.set_line_width(4); ctx.move_to(190, 790); ctx.line_to(190 + 42 * math.sin(a2), 790 - 42 * math.cos(a2)); ctx.stroke()
    # price board
    frr(ctx, 50, 880, 130, 175, 10, BLK)
    text(ctx, "PRECIOS", 115, 908, 24, WHT)
    for k in range(4):
        frr(ctx, 66, 940 + k * 26, 60, 9, 4, (0.6, 0.6, 0.6)); frr(ctx, 136, 940 + k * 26, 28, 9, 4, RED)
    # sofa
    frr(ctx, 200, 905, 400, 160, 30, RED)
    for k in range(5): circ(ctx, 250 + k * 75, 960, 6, DRED)
    frr(ctx, 190, 1040, 420, 90, 24, DRED)
    frr(ctx, 170, 960, 60, 170, 24, RED); frr(ctx, 570, 960, 60, 170, 24, RED)
    frr(ctx, 200, 1128, 16, 40, 4, BLK); frr(ctx, 585, 1128, 16, 40, 4, BLK)
    # chair
    frr(ctx, 660, 650, 80, 55, 20, DRED)
    frr(ctx, 625, 690, 150, 320, 40, RED)
    if chair_client:
        cs = SKINS[2]
        circ(ctx, 700, 665, 62, (0.12, 0.08, 0.06))
        circ(ctx, 700, 690, 46, cs); circ(ctx, 655, 694, 10, cs); circ(ctx, 745, 694, 10, cs)
        circ(ctx, 684, 686, 5, BLK); circ(ctx, 716, 686, 5, BLK)
        ctx.new_sub_path(); ctx.arc(700, 704, 13, 0.2, math.pi - 0.2); col(ctx, (0.3, 0.12, 0.1)); ctx.set_line_width(4); ctx.stroke()
        frr(ctx, 640, 745, 120, 210, 40, (0.2, 0.45, 0.85))
        frr(ctx, 600, 970, 200, 55, 24, (0.15, 0.17, 0.25))
    frr(ctx, 590, 900, 50, 25, 10, BLK); frr(ctx, 760, 900, 50, 25, 10, BLK)
    frr(ctx, 590, 990, 220, 70, 25, DRED)
    ctx.rectangle(685, 1060, 30, 110); col(ctx, (0.6, 0.62, 0.66)); ctx.fill()
    ctx.save(); ctx.translate(700, 1175); ctx.scale(95, 18); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); col(ctx, (0.35, 0.36, 0.4)); ctx.fill()
    # barber pole
    frr(ctx, 960, 655, 44, 250, 20, WHT)
    ctx.save(); rr(ctx, 960, 655, 44, 250, 20); ctx.clip()
    col(ctx, RED); ctx.set_line_width(14)
    off = (t * 40) % 50
    for k in range(-2, 10):
        y0 = 640 + k * 50 + off; ctx.move_to(950, y0); ctx.line_to(1014, y0 + 40); ctx.stroke()
    ctx.restore()
    circ(ctx, 982, 650, 24, BLK); circ(ctx, 982, 910, 24, BLK)
    # plant
    for k, (dx, a) in enumerate(((-30, -0.6), (0, 0), (30, 0.6), (-15, -0.3), (15, 0.3))):
        ctx.save(); ctx.translate(1010 + dx * 0.3, 1100); ctx.rotate(a + math.sin(t * 1.5 + k) * 0.04)
        ctx.scale(18, 70); ctx.arc(0, -1, 1, 0, 2 * math.pi); ctx.restore(); col(ctx, (0.2, 0.55, 0.3)); ctx.fill()
    frr(ctx, 985, 1095, 52, 85, 8, (0.75, 0.4, 0.25))
    # checker
    for k in range(35):
        ctx.rectangle(40 + k * 30, 1180, 30, 18 if k % 2 == 0 else 18)
        col(ctx, BLK if k % 2 == 0 else WHT); ctx.fill()
        ctx.rectangle(40 + k * 30, 1198, 30, 18); col(ctx, WHT if k % 2 == 0 else BLK); ctx.fill()
    ctx.restore()

def exterior(ctx, t, z=1.0, cx=540, cy=960, sy=960, draw_people=None, neighbors=False, chair_client=False):
    ctx.save()
    ctx.translate(540, sy); ctx.scale(z, z); ctx.translate(-cx, -cy)
    g = cairo.LinearGradient(0, -400, 0, 1220)
    g.add_color_stop_rgb(0, 0.45, 0.72, 0.93); g.add_color_stop_rgb(1, 0.78, 0.9, 0.98)
    ctx.rectangle(-2000, -1500, 5000, 2720); ctx.set_source(g); ctx.fill()
    for (x, y, s) in CLOUDS:
        xx = (x + t * 18 + 1200) % 3400 - 1200
        cloud(ctx, xx, y, s)
    # far buildings
    random.seed(4)
    for k in range(-14, 26):
        bx = k * 110; bh = 250 + random.random() * 300
        ctx.rectangle(bx, 1200 - bh - 80, 100, bh + 80); col(ctx, (0.8, 0.86, 0.93)); ctx.fill()
        for wy in range(int(1200 - bh - 50), 1150, 60):
            for wx in (15, 55):
                ctx.rectangle(bx + wx, wy, 26, 30); col(ctx, (0.92, 0.95, 0.99)); ctx.fill()
    for ox in ((-1100, 0, 1100) if neighbors else (0,)):
        facade(ctx, ox, t, chair_client=(chair_client and ox == 0))
    ctx.rectangle(-2000, 1216, 5000, 80); col(ctx, (0.86, 0.87, 0.89)); ctx.fill()
    ctx.rectangle(-2000, 1290, 5000, 14); col(ctx, (0.7, 0.71, 0.74)); ctx.fill()
    g2 = cairo.LinearGradient(0, 1304, 0, 2600)
    g2.add_color_stop_rgb(0, 0.24, 0.26, 0.3); g2.add_color_stop_rgb(1, 0.12, 0.13, 0.16)
    ctx.rectangle(-2000, 1304, 5000, 2600); ctx.set_source(g2); ctx.fill()
    for k in range(-15, 30):
        ctx.rectangle(k * 160, 1500, 80, 10); col(ctx, (0.95, 0.9, 0.72)); ctx.fill()
    if draw_people: draw_people(ctx)
    ctx.restore()

_BG = {}
def dim_bg(ctx, t):
    if 'bg' not in _BG:
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
        exterior(c, 0, z=0.62, cx=540, cy=900, sy=1000, neighbors=True)
        c.rectangle(0, 0, W, H); c.set_source_rgba(0.17, 0.26, 0.35, 0.62); c.fill()
        _BG['bg'] = s
    ctx.set_source_surface(_BG['bg'], 0, 0); ctx.paint()

def barber(ctx, x=880, phase=None, arm_up=0, wave_arm=0, face=-1):
    person(ctx, x, 1214, 1.0, WHT, BLK, SKINS[0], BLK, 'apron', phase=phase, face=face, arm_up=arm_up, wave_arm=wave_arm)

# ---------------- phone ----------------
PX, PY, PW, PH = 165, 290, 750, 1340
def phone_frame(ctx, content, k=1.0, fx=None, fy=None, fs=0.15, a=1.0):
    ctx.save()
    if k < 1:
        cx0, cy0 = PX + PW / 2, PY + PH / 2
        s = lerp(fs, 1, k); cx = lerp(fx, cx0, k); cy = lerp(fy, cy0, k)
        ctx.translate(cx, cy); ctx.scale(s, s); ctx.translate(-cx0, -cy0)
    ctx.push_group()
    frr(ctx, PX - 4, PY - 4, PW + 8, PH + 8, 64, (0.0, 0.0, 0.0), 0.35)
    frr(ctx, PX, PY, PW, PH, 60, (0.04, 0.04, 0.05))
    rr(ctx, PX + 1, PY + 1, PW - 2, PH - 2, 59); col(ctx, (0.3, 0.32, 0.36)); ctx.set_line_width(3); ctx.stroke()
    sx, sy, sw, sh = PX + 18, PY + 18, PW - 36, PH - 36
    ctx.save(); rr(ctx, sx, sy, sw, sh, 44); ctx.clip()
    ctx.rectangle(sx, sy, sw, sh); col(ctx, (0.07, 0.07, 0.08)); ctx.fill()
    content(ctx, sx, sy, sw, sh)
    ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()

def ig_header(ctx, sx, sy, sw, title, count):
    g = cairo.LinearGradient(sx, 0, sx + sw, 0)
    g.add_color_stop_rgb(0, 0.51, 0.22, 0.78); g.add_color_stop_rgb(0.55, 0.9, 0.2, 0.45); g.add_color_stop_rgb(1, 0.98, 0.62, 0.2)
    ctx.rectangle(sx, sy, sw, 120); ctx.set_source(g); ctx.fill()
    text(ctx, title, sx + 36, sy + 66, 40, WHT, 'l')
    if count:
        circ(ctx, sx + sw - 70, sy + 66, 34, RED); ring(ctx, sx + sw - 70, sy + 66, 34, WHT, 4)
        text(ctx, str(count), sx + sw - 70, sy + 66, 30, WHT)

QS = ["¿Cuánto cuesta?", "¿Precio?", "¿Cuánto sale?", "¿Qué horas tienes?", "¿A qué hora?", "¿Cuánto cuesta?", "¿Hay cupo hoy?", "¿Precio del fade?", "¿Atiendes mañana?", "¿Cuánto cuesta?"]
AV = [(0.95, 0.5, 0.3), (0.35, 0.6, 0.95), (0.7, 0.45, 0.9), (0.95, 0.75, 0.2), (0.3, 0.75, 0.55), (0.95, 0.4, 0.6)]

def portada(ctx, sx, sy, sw, sh, t, scroll=0, rating=False, tapk=-1):
    ctx.save(); ctx.translate(0, -scroll)
    g = cairo.LinearGradient(0, sy, 0, sy + 260)
    g.add_color_stop_rgb(0, 0.55, 0.05, 0.08); g.add_color_stop_rgb(1, 0.1, 0.04, 0.05)
    ctx.rectangle(sx, sy, sw, 260); ctx.set_source(g); ctx.fill()
    cx = sx + sw / 2
    circ(ctx, cx, sy + 230, 82, BLK); ring(ctx, cx, sy + 230, 82, RED, 6)
    scissors(ctx, cx, sy + 225, 60)
    text(ctx, "Barbería Pro", cx, sy + 360, 46, WHT)
    text(ctx, "sumiago.com/@barberiapro", cx, sy + 412, 26, (0.75, 0.75, 0.78), bold=False)
    if rating:
        for k in range(5): star(ctx, cx - 120 + k * 48, sy + 462, 20, GOLD)
        text(ctx, "4.9 (128)", cx + 150, sy + 462, 26, WHT, 'l')
    by = sy + (510 if rating else 470)
    for k, lab in enumerate(("Llamar", "Cómo llegar", "WhatsApp")):
        bx = sx + 30 + k * (sw - 60) / 3
        frr(ctx, bx + 6, by, (sw - 60) / 3 - 12, 70, 18, (0.16, 0.16, 0.18))
        text(ctx, lab, bx + (sw - 60) / 6, by + 35, 24, WHT if k < 2 else (0.4, 0.9, 0.5))
    frr(ctx, cx - 150, by + 95, 300, 56, 28, RED)
    text(ctx, "Reserva al instante", cx, by + 123, 24, WHT)
    yy = by + 190
    text(ctx, "SERVICIOS", sx + 40, yy, 24, (0.65, 0.65, 0.7), 'l'); yy += 40
    for k, (n, d, pr) in enumerate((("Low fade", "30 minutos", "$60"), ("Corte clásico", "30 minutos", "$40"), ("Barba", "20 minutos", "$25"))):
        sel = tapk == k
        frr(ctx, sx + 30, yy, sw - 60, 120, 20, (0.14, 0.14, 0.16))
        if sel:
            rr(ctx, sx + 30, yy, sw - 60, 120, 20); col(ctx, RED); ctx.set_line_width(5); ctx.stroke()
        frr(ctx, sx + 50, yy + 15, 90, 90, 14, (0.25, 0.25, 0.28)); scissors(ctx, sx + 95, yy + 58, 34, (0.8, 0.8, 0.8))
        text(ctx, n, sx + 165, yy + 45, 32, WHT, 'l'); text(ctx, d, sx + 165, yy + 85, 24, (0.6, 0.6, 0.65), 'l', bold=False)
        text(ctx, pr, sx + sw - 60, yy + 60, 34, GOLD, 'r')
        yy += 140
    if rating:
        text(ctx, "RESEÑAS", sx + 40, yy + 10, 24, (0.65, 0.65, 0.7), 'l'); yy += 50
        for k, (nm, cm) in enumerate((("Carlos M.", "Excelente corte, muy recomendado"), ("Andrés R.", "Puntual y muy profesional"), ("Luis P.", "El mejor fade del barrio"))):
            frr(ctx, sx + 30, yy, sw - 60, 140, 20, (0.14, 0.14, 0.16))
            circ(ctx, sx + 85, yy + 50, 28, AV[k + 1]); text(ctx, nm[0], sx + 85, yy + 50, 28, WHT)
            text(ctx, nm, sx + 130, yy + 40, 28, WHT, 'l')
            for j in range(5): star(ctx, sx + 140 + j * 32, yy + 80, 13, GOLD)
            text(ctx, cm, sx + 60, yy + 118, 24, (0.8, 0.8, 0.83), 'l', bold=False)
            yy += 160
    ctx.restore()

# ---------------- captions ----------------
HL = ('instagram', 'link', 'reseña', 'estrellas', 'portada', 'like', 'promo', '50%', 'gratis', 'mensaje', 'enlace', 'google')
CHUNKS = []
for i in range(len(L)):
    ch = []; cur = []
    for j, (w, s) in enumerate(WORDS[i]):
        cur.append(j)
        if w[-1] in ',.:?' or len(cur) >= 4:
            ch.append(cur); cur = []
    if cur: ch.append(cur)
    CHUNKS.append(ch)

def captions(ctx, t):
    li = None
    for i in range(len(L)):
        if S[i] - 0.05 <= t < (S[i + 1] - 0.05 if i + 1 < len(L) else E[i] + 0.6):
            li = i
    if li is None or t > E[li] + 0.45: return
    ws = WORDS[li]
    wi = max([j for j, (w, s) in enumerate(ws) if s <= t] or [0])
    chunk = next(c for c in CHUNKS[li] if wi in c)
    shown = [j for j in chunk if j <= wi]
    size = 66
    widths = [tw(ctx, ws[j][0], size) for j in shown]
    gap = 20; total = sum(widths) + gap * (len(shown) - 1)
    x = W / 2 - total / 2; y = 150
    for j, w in zip(shown, widths):
        word = ws[j][0]; age = t - ws[j][1]
        k = eb(p(age, 0, 0.18)); a = p(age, 0, 0.08)
        hl = any(h in word.lower() for h in HL)
        ctx.save(); ctx.translate(x + w / 2, y); ctx.scale(lerp(0.6, 1, k), lerp(0.6, 1, k))
        if hl:
            frr(ctx, -w / 2 - 10, -44, w + 20, 88, 12, RED, 0.9 * a)
            rr(ctx, -w / 2 - 10, -44, w + 20, 88, 12); col(ctx, WHT, 0.8 * a); ctx.set_line_width(3); ctx.stroke()
        font(ctx, size); ctx.move_to(-w / 2, size * 0.35); ctx.text_path(word)
        col(ctx, BLK, 0.55 * a); ctx.set_line_width(9); ctx.set_line_join(1); ctx.stroke()
        text(ctx, word, 0, 0, size, WHT, a=a)
        ctx.restore()
        x += w + gap

# ---------------- nav bar ----------------
NAV_ON = [0, S[1] + 1.2, S[4] + 0.2, S[6], S[11] + DUR[11] * 0.45]
def nav(ctx, t):
    w, h = 600, 100; x = W / 2 - w / 2; y = 1715
    frr(ctx, x, y, w, h, 50, (0.07, 0.07, 0.08), 0.92)
    rr(ctx, x, y, w, h, 50); col(ctx, (0.35, 0.35, 0.38)); ctx.set_line_width(2); ctx.stroke()
    for k in range(5):
        cx = x + 80 + k * 110; cy = y + 50
        on = t >= NAV_ON[k]; pk = p(t, NAV_ON[k], NAV_ON[k] + 0.35)
        s = 1 + 0.35 * math.sin(pk * math.pi)
        ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
        c = WHT if on else (0.4, 0.4, 0.43)
        if on:
            circ(ctx, 0, 0, 36, RED, 0.25); ring(ctx, 0, 0, 36, RED, 4)
        col(ctx, c); ctx.set_line_width(4); ctx.set_line_join(1); ctx.set_line_cap(1)
        if k == 0:
            ctx.move_to(-18, -2); ctx.line_to(0, -18); ctx.line_to(18, -2); ctx.line_to(18, 17); ctx.line_to(-18, 17); ctx.close_path(); ctx.stroke()
        elif k == 1:
            rr(ctx, -17, -17, 34, 34, 10); ctx.stroke(); ctx.new_sub_path(); ctx.arc(0, 0, 8, 0, 6.3); ctx.stroke(); circ(ctx, 10, -10, 2.5, c)
        elif k == 2:
            for sg in (-1, 1):
                ctx.save(); ctx.translate(sg * 8, -sg * 8); ctx.rotate(-math.pi / 4); rr(ctx, -13, -7, 26, 14, 7); ctx.restore(); col(ctx, c); ctx.stroke()
        elif k == 3:
            star_path(ctx, 0, 0, 19); ctx.stroke()
        else:
            wob = math.sin(pk * math.pi * 6) * 0.4 * (1 - pk)
            ctx.rotate(wob)
            ctx.move_to(-14, 10); ctx.curve_to(-14, -20, 14, -20, 14, 10); ctx.line_to(17, 12); ctx.line_to(-17, 12); ctx.close_path(); ctx.stroke()
            circ(ctx, 0, 17, 4, c)
        ctx.restore()

# ---------------- confetti ----------------
random.seed(9)
CONF = [(random.uniform(0, W), random.uniform(-600, 0), random.uniform(250, 520), random.uniform(0, 6), random.choice([RED, GOLD, (0.3, 0.7, 1), (0.3, 0.85, 0.5), WHT, (0.95, 0.5, 0.8)])) for _ in range(140)]
def confetti(ctx, t0, t):
    dt = t - t0
    if dt < 0: return
    for (x, y, v, r, c) in CONF:
        yy = y + v * dt; xx = x + math.sin(dt * 2 + r) * 30
        if yy > H: continue
        ctx.save(); ctx.translate(xx, yy); ctx.rotate(r + dt * 3); ctx.rectangle(-7, -4, 14, 8); col(ctx, c); ctx.fill(); ctx.restore()

# ---------------- scenes ----------------
def scene(ctx, t):
    # A: opening
    if t < S[1] - 0.1:
        def ppl(c):
            barber(c, 880, arm_up=0)
            wx = lerp(-150, 1250, p(t, 0.6, S[1]))
            person(c, wx, 1290, 0.95, (0.98, 0.8, 0.2), (0.15, 0.15, 0.2), SKINS[0], (0.35, 0.2, 0.1), 'short', phase=t * 9, stripes=(0.95, 0.62, 0.1))
        exterior(ctx, t, draw_people=ppl)
        cut = wt(0, 'barb')
        kc = p(t, cut, cut + 0.6)
        col(ctx, RED)
        if kc <= 0:
            ctx.set_line_width(26); ctx.move_to(-20, 1010); ctx.curve_to(300, 1060, 780, 1060, 1100, 1010); ctx.stroke()
        else:
            ctx.set_line_width(26)
            ctx.move_to(-20, 1010); ctx.curve_to(200, 1040 + 80 * kc, 450, 1060 + 140 * kc, 560, 1040 + 170 * eo(kc)); ctx.stroke()
            ctx.move_to(1100, 1010); ctx.curve_to(900, 1040 + 80 * kc, 680, 1060 + 140 * kc, 600, 1040 + 170 * eo(kc)); ctx.stroke()
        ks = eb(p(t, 0.3, 0.75)) * (1 - p(t, cut + 0.5, cut + 0.8))
        if ks > 0:
            ctx.save(); ctx.translate(580, 1040); ctx.scale(ks, ks); ctx.rotate(math.sin(t * 14) * 0.25 if t < cut + 0.2 else 0)
            circ(ctx, 0, 0, 80, BLK); ring(ctx, 0, 0, 80, GOLD, 6); scissors(ctx, 0, 0, 70, GOLD); ctx.restore()
        # "?" nobody knows
        kq = eb(p(t, wt(0, 'nadie'), wt(0, 'nadie') + 0.3)) * (1 - p(t, S[1] - 0.5, S[1] - 0.2))
        if kq > 0:
            ctx.save(); ctx.translate(880, 720); ctx.scale(kq, kq); circ(ctx, 0, 0, 52, WHT); text(ctx, "?", 0, 0, 70, RED); ctx.restore()
        return
    # B: instagram in the shop
    if t < S[3] - 0.05:
        zk = eio(p(t, S[1] - 0.1, S[1] + 0.6))
        z = lerp(1, 1.55, zk); cx = lerp(540, 720, zk); cy = lerp(960, 900, zk); sy = lerp(960, 1000, zk)
        def ppl(c):
            aup = eo(p(t, S[1] + 0.3, S[1] + 0.7)) * 2.6
            person(c, 880, 1214, 1.0, WHT, BLK, SKINS[0], BLK, 'apron', face=-1, arm_up=aup)
            if t > S[1] + 0.5:
                kk = eo(p(t, S[1] + 0.3, S[1] + 0.7))
                pxp = lerp(820, 835, kk); pyp = lerp(1000, 845, kk)
                frr(c, pxp - 34, pyp - 60, 68, 120, 12, BLK); frr(c, pxp - 28, pyp - 52, 56, 104, 8, (0.25, 0.3, 0.4))
        exterior(ctx, t, z, cx, cy, sy, draw_people=ppl, chair_client=True)
        fl = p(t, S[1] + 1.15, S[1] + 1.5)
        if 0 < fl < 1:
            ctx.rectangle(0, 0, W, H); col(ctx, WHT, 0.8 * (1 - fl)); ctx.fill()
        ki = eb(p(t, S[1] + 1.2, S[1] + 1.6))
        if ki > 0:
            ctx.save(); ctx.translate(860, 420); ctx.scale(ki, ki); ctx.rotate((1 - ki) * 0.6)
            g = cairo.LinearGradient(-80, 80, 80, -80)
            g.add_color_stop_rgb(0, 0.98, 0.75, 0.2); g.add_color_stop_rgb(0.5, 0.92, 0.2, 0.45); g.add_color_stop_rgb(1, 0.5, 0.22, 0.8)
            rr(ctx, -85, -85, 170, 170, 44); ctx.set_source(g); ctx.fill()
            col(ctx, WHT); ctx.set_line_width(12); rr(ctx, -50, -50, 100, 100, 30); ctx.stroke()
            ctx.new_sub_path(); ctx.arc(0, 0, 24, 0, 6.3); ctx.stroke(); circ(ctx, 30, -30, 7, WHT)
            ctx.restore()
            for k in range(6):
                hk = (t - S[1] - 1.4 - k * 0.25)
                if 0 < hk < 1.6:
                    heart(ctx, 860 + math.sin(hk * 4 + k) * 60 + (k - 3) * 25, 330 - hk * 260, 34, (0.95, 0.25, 0.4), 1 - hk / 1.6)
        # message bubbles
        for k in range(3):
            kb = eb(p(t, S[2] + 0.5 + k * 0.3, S[2] + 0.8 + k * 0.3))
            if kb > 0:
                bpos = [(220, 560), (360, 400), (500, 620)][k]
                ctx.save(); ctx.translate(*bpos); ctx.scale(kb, kb)
                frr(ctx, -80, -50, 160, 100, 40, WHT); ctx.move_to(-40, 40); ctx.line_to(-70, 80); ctx.line_to(-5, 45); ctx.close_path(); col(ctx, WHT); ctx.fill()
                for j in range(3): circ(ctx, -36 + j * 36, 0, 10, (0.6, 0.6, 0.65) if (int(t * 4) + j) % 3 else RED)
                ctx.restore()
        return
    # C: instagram questions
    if t < S[4] - 0.05:
        dim_bg(ctx, t)
        k = eo(p(t, S[3] - 0.05, S[3] + 0.4))
        n = int(clamp((t - S[3] - 0.3) / 0.38, 0, 10)) if t > S[3] + 0.3 else 0
        cnt = [0, 3, 9, 17, 24, 38, 52, 67, 80, 96, 96][n]
        def cont(c, sx, sy, sw, sh):
            ig_header(c, sx, sy, sw, "Instagram", cnt)
            for j in range(n):
                age = t - (S[3] + 0.3 + j * 0.38); kb = eb(p(age, 0, 0.25))
                yy = sy + 170 + j * 105
                c.save(); c.translate(sx + 40, yy); c.scale(kb, kb)
                circ(c, 32, 0, 30, AV[j % 6]); text(c, "•", 32, 0, 30, WHT)
                wq = tw(c, QS[j], 32)
                frr(c, 82, -36, wq + 50, 72, 26, (0.18, 0.18, 0.21)); text(c, QS[j], 107, 0, 32, WHT, 'l')
                c.restore()
        phone_frame(ctx, cont, k, 860, 420, 0.22)
        return
    # D: link -> services -> hour -> booked
    if t < S[5] - 0.05:
        dim_bg(ctx, t)
        t1 = wt(4, 'donde'); t2 = wt(4, 'eligen'); t3 = wt(4, 'reservan')
        def cont(c, sx, sy, sw, sh):
            if t < t1:
                ig_header(c, sx, sy, sw, "barberiapro", 0)
                cx = sx + sw / 2
                circ(c, sx + 120, sy + 260, 80, BLK); ring(c, sx + 120, sy + 260, 80, RED, 6); scissors(c, sx + 120, sy + 255, 56)
                for j, (nn, lb) in enumerate((("128", "posts"), ("4.5K", "seguidores"), ("210", "seguidos"))):
                    text(c, nn, sx + 300 + j * 140, sy + 245, 36, WHT); text(c, lb, sx + 300 + j * 140, sy + 290, 22, (0.7, 0.7, 0.72), bold=False)
                text(c, "Barbería Pro", sx + 50, sy + 395, 36, WHT, 'l')
                text(c, "Cortes, fades y barba", sx + 50, sy + 445, 28, (0.8, 0.8, 0.82), 'l', bold=False)
                kl = eb(p(t, wt(4, 'link'), wt(4, 'link') + 0.3))
                c.save(); c.translate(sx + 50, sy + 505); c.scale(lerp(0.6, 1, kl), lerp(0.6, 1, kl))
                frr(c, 0, -30, 420, 60, 30, RED, kl); text(c, "sumiago.com/@barberiapro", 20, 0, 26, WHT, 'l', a=kl); c.restore()
                for j in range(9):
                    gx = sx + (j % 3) * (sw / 3); gy = sy + 600 + (j // 3) * (sw / 3)
                    c.rectangle(gx + 3, gy + 3, sw / 3 - 6, sw / 3 - 6); col(c, (0.2 + 0.05 * (j % 3), 0.2, 0.24)); c.fill()
                    scissors(c, gx + sw / 6, gy + sw / 6, 50, (0.5, 0.5, 0.55))
                tap(c, sx + 260, sy + 505, p(t, t1 - 0.45, t1 - 0.05))
            elif t < t2:
                kk = eo(p(t, t1, t1 + 0.35))
                c.save(); c.translate(0, (1 - kk) * 300); portada(c, sx, sy, sw, sh, t, tapk=0 if t > t2 - 0.45 else -1); c.restore()
                tap(c, sx + 300, sy + 810, p(t, t2 - 0.45, t2 - 0.05))
            elif t < t3:
                c.rectangle(sx, sy, sw, sh); col(c, (0.07, 0.07, 0.08)); c.fill()
                text(c, "Elige tu hora", sx + sw / 2, sy + 110, 40, WHT)
                text(c, "Sábado · Low fade", sx + sw / 2, sy + 165, 26, (0.7, 0.7, 0.72), bold=False)
                hrs = ["2:00 p. m.", "2:30 p. m.", "3:00 p. m.", "3:30 p. m.", "4:00 p. m.", "4:30 p. m.", "5:00 p. m.", "5:30 p. m.", "6:00 p. m.", "6:30 p. m.", "7:00 p. m.", "7:30 p. m."]
                for j, hh in enumerate(hrs):
                    ka = eb(p(t, t2 + j * 0.04, t2 + 0.25 + j * 0.04))
                    gx = sx + 40 + (j % 3) * ((sw - 80) / 3); gy = sy + 240 + (j // 3) * 130
                    sel = j == 4 and t > t3 - 0.45
                    c.save(); c.translate(gx + (sw - 80) / 6, gy + 55); c.scale(ka, ka)
                    frr(c, -(sw - 80) / 6 + 8, -50, (sw - 80) / 3 - 16, 100, 16, RED if sel else (0.15, 0.15, 0.17))
                    text(c, hh, 0, -12, 28, WHT); text(c, "Disponible", 0, 24, 20, WHT if sel else (0.85, 0.65, 0.2), bold=False)
                    c.restore()
                tap(c, sx + sw / 2, sy + 535, p(t, t3 - 0.45, t3 - 0.05))
            else:
                c.rectangle(sx, sy, sw, sh); col(c, (0.07, 0.07, 0.08)); c.fill()
                kc = eb(p(t, t3, t3 + 0.4))
                c.save(); c.translate(sx + sw / 2, sy + 330); c.scale(kc, kc); circ(c, 0, 0, 90, RED); c.restore()
                check(c, sx + sw / 2, sy + 330, 110, WHT, 18, p(t, t3 + 0.2, t3 + 0.6))
                text(c, "Reserva confirmada", sx + sw / 2, sy + 490, 44, WHT, a=p(t, t3 + 0.2, t3 + 0.5))
                text(c, "Tu cita quedó registrada", sx + sw / 2, sy + 545, 26, (0.7, 0.7, 0.72), bold=False, a=p(t, t3 + 0.2, t3 + 0.5))
                rows = (("Servicio", "Low fade"), ("Fecha", "Sábado 4:00 p. m."), ("Precio", "$60"), ("Negocio", "Barbería Pro"))
                for j, (a1, b1) in enumerate(rows):
                    ka = p(t, t3 + 0.35 + j * 0.1, t3 + 0.6 + j * 0.1)
                    yy = sy + 640 + j * 95
                    frr(c, sx + 40, yy, sw - 80, 80, 14, (0.14, 0.14, 0.16), ka)
                    text(c, a1, sx + 70, yy + 40, 26, (0.65, 0.65, 0.7), 'l', bold=False, a=ka); text(c, b1, sx + sw - 70, yy + 40, 28, WHT, 'r', a=ka)
        phone_frame(ctx, cont)
        return
    # E: maps
    if t < S[6] - 0.05:
        dim_bg(ctx, t)
        k = eo(p(t, S[5] - 0.05, S[5] + 0.35))
        def cont(c, sx, sy, sw, sh):
            c.rectangle(sx, sy, sw, sh); col(c, (0.93, 0.94, 0.95)); c.fill()
            for (gx, gy, gw, gh) in ((sx + 60, sy + 330, 160, 170), (sx + 430, sy + 700, 200, 150), (sx + 480, sy + 260, 140, 120)):
                c.rectangle(gx, gy, gw, gh); col(c, (0.75, 0.9, 0.75)); c.fill()
            col(c, WHT); c.set_line_width(36)
            for xx in (sx + 260, sx + 420): c.move_to(xx, sy); c.line_to(xx, sy + sh); c.stroke()
            for yy in (sy + 560, sy + 900, sy + 300): c.move_to(sx, yy); c.line_to(sx + sw, yy); c.stroke()
            c.rectangle(sx, sy, sw, 130); col(c, (0.06, 0.4, 0.35)); c.fill()
            text(c, "Maps", sx + 40, sy + 72, 40, WHT, 'l')
            frr(c, sx + 30, sy + 160, sw - 60, 80, 40, WHT); rr(c, sx + 30, sy + 160, sw - 60, 80, 40); col(c, (0.75, 0.75, 0.78)); c.set_line_width(3); c.stroke()
            ring(c, sx + 80, sy + 200, 13, (0.4, 0.4, 0.45), 4); frr(c, sx + 115, sy + 192, 240, 16, 8, (0.8, 0.8, 0.83))
            dk = eb(p(t, S[5] + 0.2, S[5] + 0.7))
            py = lerp(sy + 200, sy + 640, dk)
            c.save(); c.translate(sx + 340, py)
            c.move_to(0, 0); c.curve_to(-60, -70, -55, -140, 0, -140); c.curve_to(55, -140, 60, -70, 0, 0); col(c, RED); c.fill()
            circ(c, 0, -95, 20, WHT); c.restore()
            frr(c, sx, sy + sh - 330, sw, 330, 40, WHT)
            text(c, "Barbería Pro", sx + 50, sy + sh - 250, 38, (0.15, 0.15, 0.17), 'l')
            frr(c, sx + 50, sy + sh - 200, 300, 18, 9, (0.85, 0.85, 0.88))
            for j in range(5): star(c, sx + 80 + j * 70, sy + sh - 110, 30, (0.82, 0.82, 0.85))
            text(c, "Sin reseñas", sx + 460, sy + sh - 110, 28, (0.55, 0.55, 0.6), 'l', bold=False)
            kq = eb(p(t, wt(5, 'no'), wt(5, 'no') + 0.35))
            if kq > 0:
                c.save(); c.translate(sx + 560, sy + 470); c.scale(kq, kq); c.rotate(math.sin(t * 6) * 0.15)
                circ(c, 0, 0, 70, (0.15, 0.15, 0.17)); text(c, "?", 0, 0, 90, WHT); c.restore()
        phone_frame(ctx, cont)
        return
    # F: leave a review
    if t < S[7] - 0.05:
        dim_bg(ctx, t)
        ts = wt(6, 'reseña'); te = wt(6, 'estrellas'); tc = wt(6, 'comentario'); tv = wt(6, 'otros')
        def cont(c, sx, sy, sw, sh):
            c.rectangle(sx, sy, sw, sh); col(c, (0.09, 0.09, 0.1)); c.fill()
            text(c, "Califica tu visita", sx + sw / 2, sy + 110, 42, WHT)
            circ(c, sx + sw / 2, sy + 250, 70, BLK); ring(c, sx + sw / 2, sy + 250, 70, RED, 5); scissors(c, sx + sw / 2, sy + 246, 48)
            text(c, "Barbería Pro", sx + sw / 2, sy + 370, 34, WHT)
            for j in range(5):
                kf = eb(p(t, ts + 0.2 + j * 0.18, ts + 0.45 + j * 0.18))
                x = sx + sw / 2 - 240 + j * 120
                star(c, x, sy + 490, 50, (0.3, 0.3, 0.33))
                if kf > 0: star(c, x, sy + 490, 50 * kf, GOLD)
            frr(c, sx + 40, sy + 600, sw - 80, 230, 20, (0.15, 0.15, 0.17))
            rr(c, sx + 40, sy + 600, sw - 80, 230, 20); col(c, (0.4, 0.55, 0.9)); c.set_line_width(3); c.stroke()
            msg = "¡Excelente corte, muy recomendado!"
            nch = int(len(msg) * p(t, tc - 0.2, tc + 1.0))
            s1 = msg[:nch]
            text(c, s1[:19], sx + 70, sy + 660, 32, WHT, 'l', bold=False)
            text(c, s1[19:], sx + 70, sy + 710, 32, WHT, 'l', bold=False)
            if int(t * 3) % 2 and nch < len(msg): frr(c, sx + 70 + tw(c, s1[19:] if nch > 19 else s1, 32, False), sy + (690 if nch > 19 else 640), 4, 40, 2, WHT)
            pb = t > tv - 0.3
            frr(c, sx + 40, sy + 880, sw - 80, 100, 24, RED)
            text(c, "Publicar reseña", sx + sw / 2, sy + 930, 34, WHT)
            tap(c, sx + sw / 2, sy + 930, p(t, tv - 0.5, tv - 0.1))
            if pb:
                kp = eb(p(t, tv - 0.1, tv + 0.3))
                c.save(); c.translate(sx + sw / 2, sy + 1110); c.scale(kp, kp)
                frr(c, -260, -70, 520, 140, 30, (0.16, 0.16, 0.18))
                for j in range(4):
                    circ(c, -190 + j * 55, 0, 30, AV[j]); ring(c, -190 + j * 55, 0, 30, (0.16, 0.16, 0.18), 5)
                text(c, "la están viendo", 110, 0, 28, WHT)
                c.restore()
        phone_frame(ctx, cont)
        return
    # G: appear in google + portada with stars
    if t < S[8] - 0.05:
        dim_bg(ctx, t)
        tp = wt(7, 'portada') - 0.5
        def cont(c, sx, sy, sw, sh):
            if t < tp:
                c.rectangle(sx, sy, sw, sh); col(c, (0.97, 0.97, 0.98)); c.fill()
                frr(c, sx + 30, sy + 70, sw - 60, 90, 45, WHT); rr(c, sx + 30, sy + 70, sw - 60, 90, 45); col(c, (0.8, 0.8, 0.83)); c.set_line_width(3); c.stroke()
                q = "barbería cerca"; nch = int(len(q) * p(t, S[7] + 0.1, wt(7, 'busca') + 0.6))
                text(c, q[:nch], sx + 80, sy + 115, 32, (0.2, 0.2, 0.22), 'l', bold=False)
                res = [("Barbería Pro", 5, "4.9 (128)", True), ("Barbería El Corte", 3, "3.6 (12)", False), ("Estilo Urbano", 2, "2.8 (5)", False)]
                for j, (nm, st, rt, top) in enumerate(res):
                    ka = eb(p(t, wt(7, 'apareces') - 0.1 + (0 if top else 0.25 + j * 0.15), wt(7, 'apareces') + 0.25 + (0 if top else 0.25 + j * 0.15)))
                    yy = sy + 220 + j * 260
                    c.save(); c.translate(sx + sw / 2, yy + 115); c.scale(ka, ka)
                    frr(c, -sw / 2 + 30, -115, sw - 60, 230, 24, WHT)
                    rr(c, -sw / 2 + 30, -115, sw - 60, 230, 24); col(c, RED if top else (0.85, 0.85, 0.88)); c.set_line_width(5 if top else 2); c.stroke()
                    text(c, nm, -sw / 2 + 70, -60, 36, (0.1, 0.1, 0.12), 'l')
                    for k2 in range(5):
                        kst = eb(p(t, wt(7, 'estrellas') + k2 * 0.1, wt(7, 'estrellas') + 0.3 + k2 * 0.1)) if top else 1
                        star(c, -sw / 2 + 90 + k2 * 46, -5, 19, (0.85, 0.85, 0.88))
                        if k2 < st and kst > 0: star(c, -sw / 2 + 90 + k2 * 46, -5, 19 * kst, GOLD)
                    text(c, rt, -sw / 2 + 330, -5, 28, (0.4, 0.4, 0.45), 'l', bold=False)
                    if top:
                        text(c, "“Excelente corte, muy recomendado”", -sw / 2 + 70, 60, 24, (0.35, 0.35, 0.4), 'l', bold=False, a=p(t, wt(7, 'comentarios'), wt(7, 'comentarios') + 0.3))
                    c.restore()
            else:
                kk = eo(p(t, tp, tp + 0.35))
                c.save(); c.translate(0, (1 - kk) * 400)
                portada(c, sx, sy, sw, sh, t, scroll=lerp(0, 620, eio(p(t, tp + 0.6, tp + 1.8))), rating=True)
                c.restore()
        phone_frame(ctx, cont)
        return
    # H: client who never came back
    if t < S[9] - 0.05:
        kz = eo(p(t, S[8] - 0.05, S[8] + 0.4))
        tl = wt(8, 'nunca') - 0.2
        def ppl(c):
            barber(c, 880)
            if t < tl:
                person(c, 420, 1250, 0.95, (0.95, 0.5, 0.2), (0.35, 0.25, 0.2), SKINS[0], (0.8, 0.8, 0.8), 'gray')
            else:
                xx = lerp(420, -200, p(t, tl, tl + 1.6))
                person(c, xx, 1250, 0.95, (0.95, 0.5, 0.2), (0.35, 0.25, 0.2), SKINS[0], (0.8, 0.8, 0.8), 'gray', phase=t * 9, face=-1)
        exterior(ctx, t, lerp(0.7, 1, kz), 540, 960, 960, draw_people=ppl, neighbors=kz < 0.99)
        kp = eb(p(t, wt(8, 'vino'), wt(8, 'vino') + 0.3))
        if kp > 0:
            ctx.save(); ctx.translate(140, 700); ctx.scale(kp, kp)
            circ(ctx, 0, 0, 62, WHT); ctx.move_to(0, 40); ctx.curve_to(-38, -5, -35, -45, 0, -45); ctx.curve_to(35, -45, 38, -5, 0, 40); col(ctx, RED); ctx.fill(); circ(ctx, 0, -15, 12, WHT)
            ctx.restore()
        return
    # I: like
    if t < S[10] - 0.05:
        dim_bg(ctx, t)
        tl = wt(9, 'like'); tsg = wt(9, 'sigamos')
        k = eb(p(t, S[9] - 0.05, S[9] + 0.4)); out = eo(p(t, tsg + 0.2, tsg + 0.6))
        ctx.save(); ctx.translate(540 - out * 1100, 900); ctx.scale(k, k)
        frr(ctx, -360, -380, 720, 760, 60, WHT)
        pulse = 1 + 0.06 * math.sin(t * 8) if t < tl else 1 + 0.25 * math.sin(p(t, tl, tl + 0.35) * math.pi)
        ctx.save(); ctx.scale(pulse, pulse)
        circ(ctx, 0, -60, 190, RED); thumbs(ctx, 10, -40, 170, WHT); ctx.restore()
        liked = t > tl
        frr(ctx, -230, 200, 460, 110, 55, RED if liked else (0.92, 0.92, 0.94))
        text(ctx, "¡Me gusta!" if liked else "Dale like", 0, 255, 44, WHT if liked else (0.2, 0.2, 0.22))
        tap(ctx, 60, 255, p(t, tl - 0.15, tl + 0.3))
        ctx.restore()
        for j in range(10):
            hk = t - tl - j * 0.08
            if 0 < hk < 1.4:
                heart(ctx, 540 + math.sin(j * 2.1) * 260 * eo(hk / 1.4), 860 - 520 * eo(hk / 1.4), 40, RED if j % 2 else (0.98, 0.45, 0.55), 1 - hk / 1.4)
        return
    # J: loyalty promo
    if t < S[11] - 0.05:
        dim_bg(ctx, t)
        k = eo(p(t, S[10] - 0.05, S[10] + 0.4))
        t5 = wt(10, '50%'); t10 = wt(10, 'gratis'); t6 = wt(10, 'diez') if False else wt(10, '10')
        ctx.save(); ctx.translate(540, 960 + (1 - k) * 1200)
        frr(ctx, -440, -560, 880, 1120, 50, WHT)
        rr(ctx, -440, -560, 880, 200, 50); ctx.save(); ctx.clip(); ctx.rectangle(-440, -560, 880, 200); col(ctx, RED); ctx.fill(); ctx.restore()
        ctx.rectangle(-440, -410, 880, 50); col(ctx, RED); ctx.fill()
        text(ctx, "QR Fidelidad", -380, -490, 56, WHT, 'l'); text(ctx, "Barbería Pro", -380, -420, 32, WHT, 'l', bold=False)
        random.seed(3)
        for qy in range(15):
            for qx in range(15):
                if random.random() < 0.5 or (qx < 4 and qy < 4) or (qx > 10 and qy < 4) or (qx < 4 and qy > 10):
                    ctx.rectangle(-150 + qx * 20, -320 + qy * 20, 20, 20); col(ctx, BLK); ctx.fill()
        for (fx, fy) in ((0, 0), (11, 0), (0, 11)):
            ctx.rectangle(-150 + fx * 20, -320 + fy * 20, 80, 80); col(ctx, BLK); ctx.fill()
            ctx.rectangle(-150 + fx * 20 + 15, -320 + fy * 20 + 15, 50, 50); col(ctx, WHT); ctx.fill()
            ctx.rectangle(-150 + fx * 20 + 27, -320 + fy * 20 + 27, 26, 26); col(ctx, BLK); ctx.fill()
        times = [lerp(S[10] + 0.6, t5 - 0.1, j / 4) for j in range(5)] + [lerp(t5 + 0.6, t10 - 0.1, j / 4) for j in range(5)]
        for j in range(10):
            cx = -320 + (j % 5) * 160; cy = 90 + (j // 5) * 190
            ring(ctx, cx, cy, 62, (0.8, 0.8, 0.83), 5)
            text(ctx, str(j + 1), cx, cy, 34, (0.75, 0.75, 0.78))
            ks = eb(p(t, times[j], times[j] + 0.3))
            if ks > 0:
                ctx.save(); ctx.translate(cx, cy); ctx.scale(ks, ks); ctx.rotate((1 - ks) * 1.5)
                circ(ctx, 0, 0, 62, RED if j not in (4, 9) else (GOLD if j == 4 else (0.15, 0.7, 0.35)))
                if j == 4: text(ctx, "50%", 0, 0, 40, BLK)
                elif j == 9: text(ctx, "GRATIS", 0, 0, 26, WHT)
                else: scissors(ctx, 0, 2, 50)
                ctx.restore()
        kb = eb(p(t, t5, t5 + 0.35))
        if kb > 0:
            ctx.save(); ctx.translate(0, 400); ctx.scale(kb, kb)
            text(ctx, "5º corte: 50% de regalo", 0, 0, 40, (0.15, 0.15, 0.17)); ctx.restore()
        kb2 = eb(p(t, t10, t10 + 0.35))
        if kb2 > 0:
            ctx.save(); ctx.translate(0, 475); ctx.scale(kb2, kb2)
            text(ctx, "10 cortes: ¡1 gratis!", 0, 0, 40, RED); ctx.restore()
        ctx.restore()
        if t > t10: confetti(ctx, t10, t)
        return
    # K: calendar + reminder message
    if t < S[12] - 0.05:
        dim_bg(ctx, t)
        tm = wt(11, 'llega') - 0.1
        k = eo(p(t, S[11] - 0.05, S[11] + 0.35))
        out = eo(p(t, tm, tm + 0.35))
        ctx.save(); ctx.translate(540, 820 + (1 - k) * 1200 - out * 1300)
        frr(ctx, -440, -380, 880, 760, 40, WHT)
        rr(ctx, -440, -380, 880, 140, 40); ctx.save(); ctx.clip(); ctx.rectangle(-440, -380, 880, 140); col(ctx, RED); ctx.fill(); ctx.restore()
        for j, d in enumerate("LMXJVS"): text(ctx, d, -365 + j * 146, -310, 48, WHT)
        nd = int(24 * p(t, S[11] + 0.3, tm - 0.1))
        for j in range(24):
            cx = -365 + (j % 6) * 146; cy = -170 + (j // 6) * 140
            frr(ctx, cx - 60, cy - 55, 120, 110, 16, (0.94, 0.94, 0.96))
            text(ctx, str(j + 1), cx, cy, 34, (0.4, 0.4, 0.45))
            if j < nd:
                col(ctx, RED, 0.8); ctx.set_line_width(8); ctx.set_line_cap(1)
                ctx.move_to(cx - 35, cy - 35); ctx.line_to(cx + 35, cy + 35); ctx.move_to(cx + 35, cy - 35); ctx.line_to(cx - 35, cy + 35); ctx.stroke()
        ctx.restore()
        if t < tm + 0.3:
            ca = 1 - out
            circ(ctx, 540, 1350, 70, WHT, ca); ring(ctx, 540, 1350, 70, BLK, 6, ca)
            col(ctx, BLK, ca); ctx.set_line_width(6); a2 = t * 14
            ctx.move_to(540, 1350); ctx.line_to(540 + 50 * math.sin(a2), 1350 - 50 * math.cos(a2)); ctx.stroke()
        if t > tm:
            kp = eo(p(t, tm, tm + 0.45))
            def cont(c, sx, sy, sw, sh):
                g = cairo.LinearGradient(0, sy, 0, sy + sh); g.add_color_stop_rgb(0, 0.25, 0.1, 0.12); g.add_color_stop_rgb(1, 0.06, 0.06, 0.08)
                c.rectangle(sx, sy, sw, sh); c.set_source(g); c.fill()
                text(c, "9:41", sx + sw / 2, sy + 260, 120, WHT, bold=False)
                text(c, "sábado, 14 de noviembre", sx + sw / 2, sy + 360, 30, (0.85, 0.85, 0.88), bold=False)
                kn = eb(p(t, tm + 0.4, tm + 0.75))
                c.save(); c.translate(sx + sw / 2, sy + 560); c.scale(kn, kn)
                frr(c, -sw / 2 + 30, -110, sw - 60, 220, 30, (0.95, 0.95, 0.97), 0.96)
                circ(c, -sw / 2 + 100, -40, 40, RED); scissors(c, -sw / 2 + 100, -42, 30)
                text(c, "Barbería Pro", -sw / 2 + 165, -55, 30, (0.1, 0.1, 0.12), 'l')
                text(c, "ahora", sw / 2 - 60, -55, 24, (0.5, 0.5, 0.55), 'r', bold=False)
                text(c, "¡Te extrañamos! Reserva otra vez", -sw / 2 + 60, 25, 28, (0.2, 0.2, 0.22), 'l', bold=False)
                text(c, "tu corte con un toque.", -sw / 2 + 60, 68, 28, (0.2, 0.2, 0.22), 'l', bold=False)
                c.restore()
            phone_frame(ctx, cont, kp, 540, 2200, 0.5)
        return
    # L/M: crowd, success, CTA
    tcf = S[13]
    def ppl(c):
        barber(c, 900, wave_arm=t * 6 if t > S[12] + 0.5 else 0)
        for j, (sh, pa, sk, hr, stl, stp) in enumerate(CROWD):
            t0 = S[12] - 0.05 + j * 0.14
            kx = eo(p(t, t0, t0 + 0.7))
            x = lerp(-250 - j * 60, 120 + j * 100, kx)
            bounce = 0
            if t > wt(12, 'regresan'):
                bounce = -abs(math.sin((t - wt(12, 'regresan')) * 7 + j)) * 30 * (1 - p(t, wt(12, 'regresan') + 1.4, wt(12, 'regresan') + 2))
            person(c, x, 1260 + (j % 2) * 30 + bounce, 0.85, sh, pa, sk, hr, stl, phase=(t * 9 if kx < 1 else None), stripes=stp)
    kz = eo(p(t, S[12] - 0.05, S[12] + 0.4))
    exterior(ctx, t, lerp(0.75, 1, kz), 540, 960, 960, draw_people=ppl, neighbors=kz < 0.99)
    ks = eb(p(t, wt(12, 'opinan') - 0.1, wt(12, 'opinan') + 0.3))
    if ks > 0:
        ctx.save(); ctx.translate(540, 370); ctx.scale(ks, ks)
        frr(ctx, -200, -48, 400, 96, 48, BLK); rr(ctx, -200, -48, 400, 96, 48); col(ctx, GOLD); ctx.set_line_width(4); ctx.stroke()
        for j in range(5):
            kk = eb(p(t, wt(12, 'opinan') + 0.1 + j * 0.1, wt(12, 'opinan') + 0.35 + j * 0.1))
            star(ctx, -150 + j * 75, 0, 30, (0.35, 0.35, 0.38)); star(ctx, -150 + j * 75, 0, 30 * kk, GOLD)
        ctx.restore()
    confetti(ctx, tcf, t)
    if t > S[14] - 0.1:
        tk = wt(14, 'clic'); te_ = E[14]
        kc = eb(p(t, S[14] - 0.1, S[14] + 0.35)) * (1 - eo(p(t, te_ + 0.5, te_ + 0.8)))
        if kc > 0:
            ctx.save(); ctx.translate(540, 1440); ctx.scale(kc, kc)
            pk = 1 + 0.12 * math.sin(p(t, tk, tk + 0.3) * math.pi)
            ctx.scale(pk, pk)
            frr(ctx, -330, -75, 660, 150, 75, WHT); rr(ctx, -330, -75, 660, 150, 75); col(ctx, BLK); ctx.set_line_width(5); ctx.stroke()
            circ(ctx, -245, 0, 34, RED)
            text(ctx, "LINK EN MI PERFIL", 40, 0, 52, BLK)
            ctx.restore()
            tap(ctx, 620, 1460, p(t, tk - 0.1, tk + 0.35))
        kl = eo(p(t, te_ + 0.6, te_ + 1.1))
        if kl > 0:
            ctx.rectangle(0, 0, W, H); col(ctx, (0.05, 0.05, 0.06), 0.85 * kl); ctx.fill()
            ctx.save(); ctx.translate(540, 900); s = lerp(0.6, 1, eb(p(t, te_ + 0.7, te_ + 1.2))); ctx.scale(s, s)
            if LOGO is not None:
                lw = LOGO.get_width(); lh = LOGO.get_height(); sc = 520 / max(lw, lh)
                ctx.save(); ctx.scale(sc, sc); ctx.set_source_surface(LOGO, -lw / 2, -lh / 2 - 60 / sc); ctx.paint_with_alpha(kl); ctx.restore()
            text(ctx, "sumiago.com", 0, 330, 80, WHT, a=kl)
            ctx.restore()

LOGO = None
if os.path.exists('logo.png'):
    LOGO = cairo.ImageSurface.create_from_png('logo.png')

def frame(t):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); ctx = cairo.Context(s)
    scene(ctx, t)
    if t < E[14] + 0.6: nav(ctx, t)
    captions(ctx, t)
    s.flush(); return s

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        for tt in sys.argv[2:]:
            frame(float(tt)).write_to_png(f'./st_{float(tt):05.1f}.png')
        sys.exit()
    if sys.argv[1] == 'info':
        print(json.dumps({'S': S, 'E': E, 'TOTAL': TOTAL})); sys.exit()
    f0, f1, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', out + '.tmp.mp4'], stdin=subprocess.PIPE)
    for fi in range(f0, f1):
        pr.stdin.write(bytes(frame(fi / FPS).get_data()))
    pr.stdin.close(); rc = pr.wait()
    if rc == 0: os.rename(out + '.tmp.mp4', out)
