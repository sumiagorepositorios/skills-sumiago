"""Reel 'Los 4 cuadros del dinero' estilo Sumiago (1080x1920, 30 fps).
python render.py test 1.0 2.5 ...  |  python render.py seg A B out.mp4"""
import sys, math, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import timing as T
from timing import EV, FPS

GRAYC = (95, 95, 108); LG2 = (160, 160, 170)
CARDS = {'emp': ('EMPLEADO', GRAYC), 'auto': ('AUTOEMPLEADO', LG2), 'due': ('DUEÑO DE NEGOCIO', RED), 'inv': ('INVERSIONISTA', BLACK)}
GRID = {'emp': (345, 760), 'due': (735, 760), 'auto': (345, 1150), 'inv': (735, 1150)}
CS = 360

def icon(d, kind, cx, cy, s, col=WHITE):
    if kind == 'emp':
        d.rounded_rectangle([cx - 70 * s, cy - 40 * s, cx + 70 * s, cy + 55 * s], 14 * s, fill=col)
        d.rounded_rectangle([cx - 28 * s, cy - 68 * s, cx + 28 * s, cy - 30 * s], 10 * s, outline=col, width=int(10 * s))
        d.rectangle([cx - 70 * s, cy - 2 * s, cx + 70 * s, cy + 6 * s], fill=(0, 0, 0, 60)); d.rectangle([cx - 10 * s, cy - 10 * s, cx + 10 * s, cy + 14 * s], fill=(200, 200, 200))
    elif kind == 'auto':
        d.rectangle([cx - 66 * s, cy - 10 * s, cx + 66 * s, cy + 60 * s], fill=col)
        for k in range(5):
            x0 = cx - 80 * s + k * 32 * s
            d.polygon([(x0, cy - 60 * s), (x0 + 32 * s, cy - 60 * s), (x0 + 32 * s, cy - 10 * s), (x0, cy - 10 * s)], fill=RED if k % 2 == 0 else col)
        d.rectangle([cx - 14 * s, cy + 12 * s, cx + 14 * s, cy + 60 * s], fill=(0, 0, 0, 90)); d.rectangle([cx - 54 * s, cy + 8 * s, cx - 26 * s, cy + 34 * s], fill=(0, 0, 0, 70))
    elif kind == 'due':
        d.rectangle([cx - 50 * s, cy - 75 * s, cx + 50 * s, cy + 60 * s], fill=col)
        for r in range(4):
            for c in range(3):
                x = cx - 36 * s + c * 28 * s; y = cy - 62 * s + r * 28 * s
                d.rectangle([x, y, x + 16 * s, y + 16 * s], fill=(0, 0, 0, 90))
        d.rectangle([cx - 12 * s, cy + 36 * s, cx + 12 * s, cy + 60 * s], fill=(0, 0, 0, 110))
    else:
        for k, hh in enumerate((30, 55, 80, 110)):
            x = cx - 70 * s + k * 38 * s; d.rectangle([x, cy + 60 * s - hh * s, x + 26 * s, cy + 60 * s], fill=col)
        d.line([(cx - 74 * s, cy + 10 * s), (cx - 20 * s, cy - 20 * s), (cx + 10 * s, cy - 6 * s), (cx + 66 * s, cy - 62 * s)], fill=RED, width=int(10 * s), joint='curve')
        d.polygon([(cx + 72 * s, cy - 70 * s), (cx + 40 * s, cy - 64 * s), (cx + 66 * s, cy - 38 * s)], fill=RED)

_cards = {}
def card_img(kind, s=CS):
    s = int(s)
    if (kind, s) not in _cards:
        lab, col = CARDS[kind]; k = s / CS
        im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, s - 1, s - 1], int(34 * k), fill=col + (255,), outline=lerpc(col, WHITE, 0.35) + (255,), width=max(2, int(6 * k)))
        d.rounded_rectangle([int(10 * k), int(10 * k), s - int(10 * k), int(s * 0.45)], int(26 * k), fill=(255, 255, 255, 22))
        icon(d, kind, s / 2, s * 0.42, 1.25 * k, WHITE if kind != 'auto' else WHITE)
        f = font(40 * k); tw = d.textlength(lab, font=f)
        if tw > s * 0.9: f = font(40 * k * s * 0.9 / tw); tw = d.textlength(lab, font=f)
        d.text(((s - tw) / 2, s * 0.76), lab, font=f, fill=WHITE)
        if len(_cards) > 200: _cards.clear()
        _cards[(kind, s)] = im
    return _cards[(kind, s)]

def card(img, kind, cx, cy, sc=1.0, a=1.0, gl=0.0, rot=0):
    if sc <= 0.02 or a <= 0.01: return
    if gl > 0: glow(img, cx, cy, CS * sc * 0.62, CARDS[kind][1] if kind != 'auto' else GRAYC, 150 * gl, 40)
    im = card_img(kind, CS * sc)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * a)))
    if rot: im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

def grid(img, t, pos=None, sc=None, a=None, gl=None, pop=None):
    for k in ('emp', 'due', 'auto', 'inv'):
        x, y = (pos or {}).get(k, GRID[k]); s = (sc or {}).get(k, 1.0)
        if pop: s *= eback(pr(t, pop + ['emp', 'due', 'auto', 'inv'].index(k) * 0.12, 0.35))
        card(img, k, x, y, s, (a or {}).get(k, 1.0), (gl or {}).get(k, 0.0))

# ---------- figuras (maniquí) ----------
def fig(img, x, yb, h, col, pose='down', brief=False, tie=None, a=1.0, crown=0.0, walk=0.0, phone=False, flip=False):
    if a <= 0.01: return
    lay = Image.new('RGBA', (int(h * 0.9), int(h * 1.15)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    cx = lay.width / 2; top = lay.height - h
    hr = h * 0.095; d.ellipse([cx - hr, top, cx + hr, top + 2 * hr], fill=col)
    sh = top + h * 0.22; hip = top + h * 0.58; tw = h * 0.15
    d.rounded_rectangle([cx - tw, sh, cx + tw, hip], int(h * 0.05), fill=col)
    lw = int(h * 0.075); dk = lerpc(col, (0, 0, 0), 0.25)
    sw = math.sin(walk * 6.28) * h * 0.08
    d.line([(cx - tw * 0.5, hip - 5), (cx - tw * 0.55 + sw, lay.height - lw / 2)], fill=dk, width=lw, joint='curve')
    d.line([(cx + tw * 0.5, hip - 5), (cx + tw * 0.55 - sw, lay.height - lw / 2)], fill=dk, width=lw, joint='curve')
    aw = int(h * 0.06); ly = sh + h * 0.04
    if pose == 'cross':
        d.rounded_rectangle([cx - tw - 8, ly + h * 0.1, cx + tw + 8, ly + h * 0.18], int(h * 0.04), fill=dk)
    else:
        d.line([(cx - tw - aw / 2, ly), (cx - tw - aw / 2 - sw * 0.4, hip + h * 0.02)], fill=dk, width=aw, joint='curve')
        if pose == 'point': d.line([(cx + tw + aw / 2, ly), (cx + tw + h * 0.22, ly - h * 0.16)], fill=dk, width=aw, joint='curve')
        elif pose == 'give': d.line([(cx + tw + aw / 2, ly), (cx + tw + h * 0.28, ly + h * 0.12)], fill=dk, width=aw, joint='curve')
        elif phone:
            d.line([(cx + tw + aw / 2, ly), (cx + tw + h * 0.05, ly + h * 0.14), (cx + tw - h * 0.02, ly - h * 0.02)], fill=dk, width=aw, joint='curve')
        else: d.line([(cx + tw + aw / 2, ly), (cx + tw + aw / 2 + sw * 0.4, hip + h * 0.02)], fill=dk, width=aw, joint='curve')
    if tie: d.polygon([(cx - h * 0.025, sh), (cx + h * 0.025, sh), (cx + h * 0.035, sh + h * 0.2), (cx, sh + h * 0.24), (cx - h * 0.035, sh + h * 0.2)], fill=tie)
    if brief:
        bx = cx - tw - aw / 2 - sw * 0.4; by = hip + h * 0.02
        d.rounded_rectangle([bx - h * 0.08, by, bx + h * 0.08, by + h * 0.11], 6, fill=(120, 70, 35)); d.arc([bx - h * 0.03, by - h * 0.03, bx + h * 0.03, by + h * 0.02], 180, 360, fill=(80, 45, 20), width=5)
    if phone:
        px, py = cx + tw - h * 0.04, ly - h * 0.12
        d.rounded_rectangle([px - h * 0.03, py - h * 0.06, px + h * 0.035, py + h * 0.06], 6, fill=(40, 120, 230), outline=BLACK, width=3)
    if crown > 0:
        k = eback(crown); cy0 = top - h * 0.02
        d.polygon([(cx - hr * k, cy0), (cx - hr * k, cy0 - hr * 0.8 * k), (cx - hr * 0.5 * k, cy0 - hr * 0.35 * k), (cx, cy0 - hr * k), (cx + hr * 0.5 * k, cy0 - hr * 0.35 * k), (cx + hr * k, cy0 - hr * 0.8 * k), (cx + hr * k, cy0)], fill=GOLD)
    if a < 1: lay.putalpha(lay.getchannel('A').point(lambda v: int(v * a)))
    if flip: lay = lay.transpose(Image.FLIP_LEFT_RIGHT)
    img.alpha_composite(lay, (int(x - lay.width / 2), int(yb - lay.height)))

TU = RED; GRIS = (150, 150, 160)
def mentor(img, x, yb=1900, h=560, pose='point', a=1.0, phone=False, walk=0.0):
    fig(img, x, yb, h, (40, 40, 48), pose, tie=RED, a=a, phone=phone, walk=walk, flip=(pose == 'point'))

def coinfall(img, t, a=1.0, seed=1, n=26, y0=-80):
    d = ImageDraw.Draw(img); rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(60, W - 60); sp = rnd.uniform(500, 900); ph = rnd.uniform(0, 3); r = rnd.uniform(24, 46)
        y = y0 + ((t + ph) * sp) % (H + 200)
        if a < 1 and rnd.random() > a: continue
        coin(d, x, y, r, math.cos(t * 4 + ph * 3))

def clock(d, cx, cy, r, t, sp=1.0, col=BLACK):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE, outline=col, width=max(3, int(r * 0.12)))
    for k in range(12):
        a = k * math.pi / 6; d.line([(cx + math.cos(a) * r * 0.75, cy + math.sin(a) * r * 0.75), (cx + math.cos(a) * r * 0.86, cy + math.sin(a) * r * 0.86)], fill=col, width=max(2, int(r * 0.05)))
    a1 = t * sp * 6 - math.pi / 2; a2 = t * sp * 0.5 - math.pi / 2
    d.line([(cx, cy), (cx + math.cos(a1) * r * 0.7, cy + math.sin(a1) * r * 0.7)], fill=col, width=max(2, int(r * 0.07)))
    d.line([(cx, cy), (cx + math.cos(a2) * r * 0.45, cy + math.sin(a2) * r * 0.45)], fill=RED, width=max(3, int(r * 0.1)))

def jar(img, cx, ytop, w, h, fill):
    d = ImageDraw.Draw(img)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle([cx - w / 2, ytop, cx + w / 2, ytop + h], 40, fill=(200, 215, 230, 90), outline=(120, 130, 145, 255), width=6)
    img.alpha_composite(lay); d = ImageDraw.Draw(img)
    nf = int(fill * 40)
    for k in range(nf):
        r = k // 5; c = k % 5
        coin(d, cx - w / 2 + 40 + c * (w - 80) / 4 + (r % 2) * 12, ytop + h - 40 - r * 30, 30, 1)
    d.rounded_rectangle([cx - w / 2 - 10, ytop - 22, cx + w / 2 + 10, ytop + 6], 10, fill=(120, 130, 145))

def panel(img, rect, col, r=40, outline=None):
    d = ImageDraw.Draw(img); d.rounded_rectangle(rect, r, fill=col, outline=outline, width=8 if outline else 0)

def morph_rect(k, a, b): return [lerp(a[i], b[i], k) for i in range(4)]
def card_rect(kind, sc=1.0, pos=None):
    x, y = pos or GRID[kind]; s = CS * sc / 2; return [x - s, y - s, x + s, y + s]
PAN = [50, 480, 1030, 1560]

# ---------- escenas ----------
def s0(img, f, t, lt):
    ca = 1 - pr(t, EV['cuatro'] - 0.3, 0.6)
    if ca > 0: coinfall(img, t, ca)
    mask_text(img, '¿DE DÓNDE SALE TU DINERO?', W / 2, 390, 62, WHITE, pr(lt, 0.3, 0.5), bar=BLACK)
    grid(img, t, pop=EV['cuatro'] - 0.25)

def s1(img, f, t, lt):
    mask_text(img, '¿DE DÓNDE SALE TU DINERO?', W / 2, 390, 62, WHITE, 1, bar=BLACK)
    pl = 1 + 0.03 * math.sin(t * 9)
    grid(img, t, sc={k: pl for k in GRID})
    k = eout(pr(lt, 0.0, 0.45)); mentor(img, lerp(1350, 900, k), walk=lt * 2 if k < 1 else 0)
    bubble(img, '?', 720, 1440, pr(t, EV['cual'], 0.3), size=110, fill=YEL)

def left_focus(t, k):
    pos = {'emp': (lerp(345, 540, k), lerp(760, 720, k)), 'auto': (lerp(345, 540, k), lerp(1150, 1190, k)),
           'due': (lerp(735, 1300, k), 760), 'inv': (lerp(735, 1300, k), 1150)}
    return pos

def s2(img, f, t, lt):
    k = ez(pr(t, EV['izq'] - 0.25, 0.6))
    mentor(img, lerp(900, 1400, ez(pr(lt, 0, 0.5))), pose='down')
    grid(img, t, pos=left_focus(t, k), sc={'emp': lerp(1, 1.05, k), 'auto': lerp(1, 1.05, k)}, a={'due': 1 - k, 'inv': 1 - k},
         gl={'emp': pr(t, EV['emp2'] - 0.1, 0.3) * (1 - pr(t, EV['auto2'] - 0.1, 0.3)), 'auto': pr(t, EV['auto2'] - 0.1, 0.3)})
    mask_text(img, 'LADO IZQUIERDO', W / 2, 390, 72, WHITE, pr(t, EV['izq'] - 0.1, 0.45), bar=GRAYC)
    # transformación: la tarjeta EMPLEADO se abre en la oficina
    m = pr(lt, T.durs[2] - 0.35, 0.35)
    if m > 0: panel(img, morph_rect(ez(m), card_rect('emp', 1.05, (540, 720)), PAN), lerpc(GRAYC, (236, 236, 241), ez(m)))

def office(img, t, lt, boss):
    panel(img, PAN, (236, 236, 241)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([110, 560, 600, 980], 20, fill=(70, 80, 100));
    for k in range(8):
        bx = 130 + k * 58; bh = 80 + (k * 37) % 170; d.rectangle([bx, 980 - bh, bx + 42, 980], fill=(45, 52, 68))
        for r in range(int(bh / 30)): d.rectangle([bx + 8, 980 - bh + 12 + r * 30, bx + 16, 980 - bh + 22 + r * 30], fill=YEL if (k + r) % 3 else (45, 52, 68))
    d.rectangle([350, 560, 360, 980], fill=(236, 236, 241)); d.rectangle([110, 765, 600, 775], fill=(236, 236, 241))
    clock(d, 820, 690, 95, t, 2.5)
    fig(img, 420, 1300, 560, GRIS)
    d = ImageDraw.Draw(img)
    d.rectangle([150, 1180, 930, 1230], fill=(130, 85, 50)); d.rectangle([180, 1230, 900, 1520], fill=(110, 70, 40))
    d.rounded_rectangle([330, 1060, 520, 1180], 12, fill=(60, 60, 70)); d.rectangle([345, 1072, 505, 1168], fill=(120, 190, 255))
    if boss > 0:
        fig(img, lerp(1250, 830, eout(boss)), 1540, 700, (60, 60, 70), 'cross', tie=RED)

def s3(img, f, t, lt):
    office(img, t, lt, pr(t, EV['jefe3'] - 0.5, 0.45))
    mask_text(img, 'EMPLEADO', W / 2, 390, 72, WHITE, pr(lt, 0.1, 0.45), bar=GRAYC)
    stamp(img, 'TRABAJA PARA UN JEFE', 540, 1420, pr(t, EV['jefe3'] + 0.1, 0.5), rot=-6, col=BLACK, size=60)

def store(img, t, lt):
    panel(img, PAN, (244, 240, 236)); d = ImageDraw.Draw(img)
    for k in range(10):
        x0 = 50 + k * 98; d.polygon([(x0, 560), (x0 + 98, 560), (x0 + 98, 700), (x0, 700)], fill=RED if k % 2 == 0 else WHITE)
        d.pieslice([x0, 650, x0 + 98, 750], 0, 180, fill=RED if k % 2 == 0 else WHITE)
    d.rounded_rectangle([340, 500, 740, 580], 18, fill=BLACK); txt_c(d, 540, 506, 'MI NEGOCIO', font(50), WHITE)
    for r in range(3):
        y = 800 + r * 120; d.rectangle([100, y + 70, 980, y + 82], fill=(150, 110, 70))
        for c in range(13): d.rounded_rectangle([110 + c * 66, y + 10, 160 + c * 66, y + 70], 8, fill=[RED, GRAYC, BLACK, LG2, YEL][(c + r) % 5])

def s4(img, f, t, lt):
    # la cámara pasa de la oficina a la tienda
    k = ez(pr(lt, 0, 0.5))
    if k < 1:
        o = Image.new('RGBA', (W, H), (0, 0, 0, 0)); office(o, t, lt, 1); img.alpha_composite(o, (int(-W * k), 0))
    s = Image.new('RGBA', (W, H), (0, 0, 0, 0)); store(s, t, lt)
    out = ez(pr(t, EV['nova'] - 0.2, 0.6)); back = ez(pr(t, EV['enferma'] - 0.3, 0.3))
    fig(s, lerp(540, -250, out), 1330, 560, GRIS, crown=pr(t, EV['propio'], 0.4) * (1 - out))
    d = ImageDraw.Draw(s); d.rectangle([90, 1180, 990, 1240], fill=(130, 85, 50)); d.rectangle([110, 1240, 970, 1540], fill=(110, 70, 40))
    zero = t > EV['nocobra'] - 0.1
    d.rounded_rectangle([700, 1060, 900, 1185], 14, fill=(50, 50, 58)); d.rectangle([720, 1075, 880, 1125], fill=(30, 30, 34))
    txt_c(d, 800, 1072, '$0' if zero else '$', font(44), RED if zero else GREEN)
    img.alpha_composite(s, (int(W * (1 - k)), 0))
    stamp(img, 'CERRADO', 540, 1000, pr(t, EV['nocobra'] - 0.05, 0.5), size=100)
    mask_text(img, 'AUTOEMPLEADO', W / 2, 390, 72, WHITE, pr(lt, 0.3, 0.45), bar=LG2)
    # se enferma: burbuja con el personaje en cama
    bp = pr(t, EV['enferma'] - 0.15, 0.35)
    if bp > 0:
        kk = eback(bp); cx, cy, r = 540, 1330, 260 * kk; d = ImageDraw.Draw(img)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE, outline=BLACK, width=8)
        if kk > 0.6:
            d.rounded_rectangle([cx - 200, cy + 10, cx + 200, cy + 90], 20, fill=(120, 160, 220)); d.ellipse([cx - 190, cy - 60, cx - 90, cy + 40], fill=GRIS)
            d.rounded_rectangle([cx - 100, cy - 20, cx + 190, cy + 40], 24, fill=WHITE, outline=(180, 180, 190), width=4)
            d.line([(cx - 110, cy - 70), (cx - 40, cy - 120)], fill=(200, 200, 210), width=12); d.ellipse([cx - 52, cy - 132, cx - 28, cy - 108], fill=RED)
            txt_c(d, cx + 90, cy - 170, 'SIN INGRESOS', font(42), RED)
    mask_text(img, '$0', W / 2, 1650, 110, WHITE, pr(t, EV['nogana'] - 0.1, 0.4), bar=RED)

MACH = (540, 1000)
def s5(img, f, t, lt):
    stop = pr(t, EV['paras'] - 0.1, 0.3)
    d = ImageDraw.Draw(img); cx, cy = MACH
    d.polygon([(cx - 170, 520), (cx + 170, 520), (cx + 60, 700), (cx - 60, 700)], fill=(205, 205, 212))
    d.rounded_rectangle([cx - 190, 700, cx + 190, 1000], 30, fill=(60, 60, 70))
    d.rounded_rectangle([cx - 140, 760, cx + 140, 880], 18, fill=(20, 20, 24))
    clock(d, cx - 80, 820, 40, t * (1 - stop), 3)
    d.line([(cx - 25, 820), (cx + 25, 820)], fill=WHITE, width=8); d.polygon([(cx + 25, 805), (cx + 45, 820), (cx + 25, 835)], fill=WHITE)
    coin(d, cx + 85, 820, 38, 1)
    d.ellipse([cx - 16, 915, cx + 16, 947], fill=RED if stop > 0.5 else GREEN)
    d.rectangle([cx - 40, 1000, cx + 40, 1040], fill=(60, 60, 70))
    fl = cl((t - T.L(5) - 0.4) / 1.6) * 0.7
    jar(img, cx, 1080, 300, 380, fl)
    d = ImageDraw.Draw(img)
    for side in (-1, 1):   # relojes que entran al embudo; monedas que salen
        for j in range(4):
            q = ((lt * 1.6 + j * 0.25 + (0.12 if side > 0 else 0)) % 1)
            tq = T.L(5) + (lt - q / 1.6)
            if stop > 0 and tq > EV['paras'] - 0.1: continue
            x = lerp(cx + side * 330, cx + side * 40, q); y = lerp(1180, 560, q) - 220 * math.sin(q * math.pi)
            clock(d, x, y, 34, t, 4)
        if stop <= 0:
            for j in range(3):
                q = (lt * 2 + j / 3) % 1; coin(d, cx, lerp(1040, 1380 - fl * 200, q), 26, math.cos(t * 8 + j))
    fig(img, 170, 1880, 540, TU, 'give', brief=True); fig(img, 910, 1880, 540, GRIS, 'give')
    mask_text(img, 'TIEMPO = DINERO', W / 2, 390, 72, WHITE, pr(t, EV['cambian5'] - 0.1, 0.45), bar=BLACK)
    stamp(img, 'SE DETIENE', 540, 1260, pr(t, EV['para5'] - 0.1, 0.5), size=90)

def right_focus(k):
    return {'due': (lerp(735, 540, k), lerp(760, 720, k)), 'inv': (lerp(735, 540, k), lerp(1150, 1190, k)),
            'emp': (lerp(345, -220, k), 760), 'auto': (lerp(345, -220, k), 1150)}

def s6(img, f, t, lt):
    k = ez(pr(t, EV['der6'] - 0.25, 0.6))
    grid(img, t, pos=right_focus(k), sc={'due': lerp(1, 1.05, k), 'inv': lerp(1, 1.05, k)}, a={'emp': 1 - k, 'auto': 1 - k},
         gl={'due': pr(t, EV['due6'] - 0.1, 0.3) * (1 - pr(t, EV['inv6'] - 0.1, 0.3)), 'inv': pr(t, EV['inv6'] - 0.1, 0.3)}, pop=T.L(6) - 0.3)
    mask_text(img, 'LADO DERECHO', W / 2, 390, 72, WHITE, pr(t, EV['der6'] - 0.1, 0.45), bar=RED)
    m = pr(lt, T.durs[6] - 0.35, 0.35)
    if m > 0: panel(img, morph_rect(ez(m), card_rect('due', 1.05, (540, 720)), PAN), lerpc(RED, (252, 236, 237), ez(m)))

def system(img, t, x0=0, y0=0, sc=1.0, workers=1.0, money=1.0, own_a=1.0):
    d = ImageDraw.Draw(img)
    def P(x, y): return (x0 + x * sc, y0 + y * sc)
    for (gx, gy, r, n, col, sp) in ((330, 700, 105, 10, RED, 1), (560, 640, 80, 8, BLACK, -1.3), (760, 720, 95, 9, GRAYC, 1.1)):
        X, Y = P(gx, gy); gear(d, X, Y, r * sc, n, t * sp * 1.4, col, 1, (252, 236, 237))
    X0, Y0 = P(200, 1120); X1, Y1 = P(830, 1180)
    d.rounded_rectangle([X0, Y0, X1, Y1], int(30 * sc), fill=(50, 50, 58))
    for k in range(9):
        xx = X0 + 35 * sc + k * 70 * sc; d.ellipse([xx - 16 * sc, Y0 + 14 * sc, xx + 16 * sc, Y0 + 46 * sc], fill=(150, 150, 160))
    for j in range(3):
        p = cl((workers - j * 0.25) / 0.4)
        if p > 0:
            wx, wy = P(390 + j * 150, 1120); fig(img, wx, wy - (1 - eback(p)) * 80 * sc, 330 * sc, GRIS, 'give', a=cl(p * 3))
    d = ImageDraw.Draw(img)
    if money > 0:
        for j in range(5):
            q = (t * 0.8 + j / 5) % 1; cxx, cyy = P(lerp(260, 840, q), 1100); coin(d, cxx, cyy, 22 * sc, math.cos(t * 6 + j))
    bx, by = P(910, 1130); bs = sc * (1 + 0.15 * money)
    d.ellipse([bx - 80 * bs, by - 70 * bs, bx + 80 * bs, by + 80 * bs], fill=(205, 160, 60)); d.polygon([(bx - 35 * bs, by - 70 * bs), (bx + 35 * bs, by - 70 * bs), (bx + 20 * bs, by - 100 * bs), (bx - 20 * bs, by - 100 * bs)], fill=(205, 160, 60))
    txt_c(d, bx, by - 50 * bs, '$', font(80 * bs), (120, 80, 10))
    ox, oy = P(150, 1500); fig(img, ox, oy, 560 * sc, TU, 'cross', a=own_a)

def s7(img, f, t, lt):
    panel(img, PAN, (252, 236, 237))
    system(img, t, workers=pr(t, EV['pers7'] - 0.1, 0.9), money=pr(t, EV['func7'] - 0.2, 0.3))
    mask_text(img, 'DUEÑO DE NEGOCIO', W / 2, 390, 66, WHITE, pr(lt, 0.15, 0.45), bar=RED)
    mask_text(img, 'TIENE UN SISTEMA', W / 2, 1610, 60, BLACK, pr(t, EV['sist7'] - 0.1, 0.45), bar=YEL)

def tree(img, t, x0=0, y0=0, sc=1.0, grow=1.0, coins=1.0, inv_a=1.0, pose='give', drop=0.0):
    d = ImageDraw.Draw(img)
    def P(x, y): return (x0 + x * sc, y0 + y * sc)
    px, py = P(700, 1380)
    if grow > 0:
        g = eout(grow); tx, ty = P(700, 1380 - 560 * g)
        d.rectangle([px - 18 * sc * g, ty + 100 * sc * g, px + 18 * sc * g, py], fill=(110, 70, 40))
        for ox, oy, r in ((0, 0, 170), (-130, 70, 120), (130, 70, 120), (0, 120, 140)):
            rr = r * sc * g; X, Y = tx + ox * sc * g, ty + oy * sc * g; d.ellipse([X - rr, Y - rr, X + rr, Y + rr], fill=(60, 170, 90))
        if coins > 0:
            for j, (ox, oy) in enumerate(((-90, -40), (40, -90), (110, 40), (-40, 70), (60, 140), (-150, 110), (150, 120), (0, 20))):
                if coins * 8 > j: coin(d, tx + ox * sc * g, ty + oy * sc * g, 26 * sc * eback(cl(coins * 8 - j)), math.cos(t * 4 + j))
    d.polygon([(px - 110 * sc, py - 100 * sc), (px + 110 * sc, py - 100 * sc), (px + 80 * sc, py + 40 * sc), (px - 80 * sc, py + 40 * sc)], fill=(70, 70, 80))
    d.rectangle([px - 120 * sc, py - 120 * sc, px + 120 * sc, py - 90 * sc], fill=(50, 50, 58))
    if 0 < drop < 1: coin(d, lerp(P(430, 0)[0], px, drop), P(0, lerp(1080, 1260, drop) - 160 * math.sin(drop * math.pi))[1], 34 * sc, math.cos(t * 9))
    ix, iy = P(300, 1560); fig(img, ix, iy, 640 * sc, (40, 40, 48), pose, tie=RED, a=inv_a)

def s8(img, f, t, lt):
    k = ez(pr(lt, 0, 0.5))   # paneo de la cámara a la derecha
    if k < 1:
        o = Image.new('RGBA', (W, H), (0, 0, 0, 0)); panel(o, PAN, (252, 236, 237)); system(o, t); img.alpha_composite(o, (int(-W * k), 0))
    s = Image.new('RGBA', (W, H), (0, 0, 0, 0)); panel(s, PAN, (238, 238, 243))
    tree(s, t, grow=pr(t, EV['trab8'] - 0.2, 0.7), coins=pr(t, EV['el8'] - 0.2, 0.6), pose='cross' if t > EV['el8'] else 'give', drop=pr(t, EV['pone8'], 0.5))
    img.alpha_composite(s, (int(W * (1 - k)), 0))
    mask_text(img, 'INVERSIONISTA', W / 2, 390, 70, WHITE, pr(lt, 0.4, 0.45), bar=BLACK)

def s9(img, f, t, lt):
    k = eout(pr(lt, 0, 0.5))
    for j, (x0, col) in enumerate(((60, (252, 236, 237)), (560, (238, 238, 243)))):
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); panel(lay, PAN, col, outline=RED if j == 0 else BLACK)
        fa = 1 - 0.8 * pr(t, EV['noest9'] - 0.2, 0.5)
        if j == 0: system(lay, t, workers=1, money=1, own_a=fa)
        else: tree(lay, t, grow=1, coins=1, inv_a=fa, pose='cross')
        lay = lay.crop(PAN).resize((460, 520), Image.BILINEAR)
        img.alpha_composite(lay, (x0, int(500 + (1 - k) * -700)))
    fl = cl((t - EV['sigue9'] + 0.2) / 2.0)
    jar(img, 540, 1250, 360, 420, fl * 0.95)
    d = ImageDraw.Draw(img)
    if t > EV['sigue9'] - 0.3:
        for j in range(8):
            q = (lt * 1.5 + j / 8) % 1; sx = 290 if j % 2 == 0 else 790
            coin(d, lerp(sx, 540, q), lerp(1000, 1260, q) - 120 * math.sin(q * math.pi), 26, math.cos(t * 7 + j))
    mask_text(img, 'EL DINERO SIGUE ENTRANDO', W / 2, 1700, 58, WHITE, pr(t, EV['sigue9'] - 0.1, 0.45), bar=RED)
    mask_text(img, 'DE ESTE LADO', W / 2, 380, 62, WHITE, pr(lt, 0.2, 0.45), bar=BLACK)

def s10(img, f, t, lt):
    dim = 0.35 * pr(t, EV['camb10'], 0.6)
    grid(img, t, pop=T.L(10) - 0.25, a={'emp': 1 - dim, 'auto': 1 - dim},
         gl={'due': pr(t, EV['due10'] - 0.1, 0.3), 'inv': pr(t, EV['inv10'] - 0.1, 0.3)})
    d = ImageDraw.Draw(img)
    for y in range(1380, 1900, 40): d.line([(540, y), (540, y + 20)], fill=LG2, width=5)
    hp = pr(t, EV['horas10'] - 0.4, 0.3)
    if hp > 0:
        k = eback(hp) * (1 - pr(t, EV['horas10'] + 0.9, 0.3));
        if k > 0.02:
            clock(d, 345, 900, 150 * k, t, 12); d.line([(220, 780), (470, 1020)], fill=RED, width=int(18 * k) + 1); d.line([(470, 780), (220, 1020)], fill=RED, width=int(18 * k) + 1)
    wk = ez(pr(t, EV['camb10'] - 0.1, 1.2))
    fig(img, lerp(260, 640, wk), 1900, 500, TU, brief=True, walk=t * 1.6 if 0 < wk < 1 else 0)
    mentor(img, 920, h=520, pose='point' if t > EV['camb10'] else 'down')
    mask_text(img, 'CÁMBIATE DE LADO', W / 2, 390, 66, WHITE, pr(t, EV['camb10'] - 0.1, 0.45), bar=RED)

NODES = [(540, 800, 0, None)]
for i, (ang) in enumerate((-150, -30, 210, 30, 90)):
    pass
L1 = [(300, 680), (780, 680), (330, 980), (750, 980)]
L2 = [(150, 600), (420, 560), (660, 560), (930, 600), (170, 1080), (420, 1130), (660, 1130), (910, 1080)]
def s11(img, f, t, lt):
    k = ez(pr(lt, 0, 0.5)); rect = morph_rect(k, card_rect('due', 1.0), [60, 470, 1020, 1240])
    d = ImageDraw.Draw(img)
    d.rounded_rectangle(rect, 40, fill=lerpc(RED, (252, 236, 237), k), outline=RED, width=8)
    if k >= 1:
        d.rounded_rectangle([340, 440, 740, 500], 20, fill=RED); txt_c(d, 540, 444, 'DUEÑO DE NEGOCIO', font(40), WHITE)
        g0 = EV['red11'] - 0.2
        nodes = [((540, 820), None, g0)] + [(p, (540, 820), g0 + 0.3 + j * 0.15) for j, p in enumerate(L1)] + [(p, L1[j // 2], g0 + 1.0 + j * 0.12) for j, p in enumerate(L2)]
        for (p, parent, tg) in nodes:
            q = pr(t, tg, 0.3)
            if parent and q > 0: d.line([parent, (lerp(parent[0], p[0], q), lerp(parent[1], p[1], q))], fill=RED if t > EV['const11'] else LG2, width=8)
        for (p, parent, tg) in nodes:
            q = pr(t, tg + 0.2, 0.3)
            if q <= 0: continue
            r = (54 if parent is None else 38) * eback(q); lit = t > EV['const11'] + (0 if parent is None else 0.3 + (abs(p[0] - 540) / 1000))
            if lit: glow(img, p[0], p[1], r * 1.3, RED, 90, 18); d = ImageDraw.Draw(img)
            d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=RED if (parent is None or lit) else WHITE, outline=BLACK, width=5)
    fig(img, 300, 1900, 440, TU, brief=True); mentor(img, 820, h=440, pose='point')
    chip(img, 'MEDIO TIEMPO', 540, 1300, pr(t, EV['medio11'] - 0.1, 0.35), col=WHITE, tc=BLACK, size=48, edge=BLACK)
    sp = pr(t, EV['sin11'] - 0.1, 0.35)
    chip(img, 'SIN DEJAR TU TRABAJO', 540, 1400, sp, col=RED, tc=WHITE, size=48, edge=BLACK)

def s12(img, f, t, lt):
    hi = pr(t, EV['cuadro12'] - 0.1, 0.4)
    grid(img, t, a={'emp': 1 - 0.5 * hi, 'auto': 1 - 0.5 * hi, 'inv': 1 - 0.5 * hi}, gl={'due': hi})
    d = ImageDraw.Draw(img)
    st = pr(t, EV['cuanto12'] - 0.3, 0.8); fade = 1 - 0.7 * hi
    n = int(st * 14)
    for j in range(n):
        y = 1300 - j * 26
        d.ellipse([285, y - 18, 405, y + 18], fill=lerpc(WHITE, GOLD, fade), outline=lerpc(WHITE, (190, 140, 20), fade), width=4)
    if t > EV['sale12'] - 0.1:
        for j in range(14):
            q = ((t - EV['sale12']) * 0.9 + j / 14) % 1
            x = 735 + math.sin(j * 2.3) * 120 * q; y = 760 - q * 700
            coin(d, x, y, 30, math.cos(t * 7 + j))
    mask_text(img, '¿DE QUÉ CUADRO SALE?', W / 2, 1450, 66, WHITE, pr(t, EV['cuadro12'] - 0.2, 0.45), bar=BLACK)

def s13(img, f, t, lt):
    grid(img, t, pos={k: (lerp(v[0], 540 + (v[0] - 540) * 0.5, 1), 540 + (v[1] - 955) * 0.5) for k, v in GRID.items()}, sc={k: 0.5 for k in GRID}, pop=T.L(13) - 0.2)
    d = ImageDraw.Draw(img)
    for y in range(1100, 1900, 40): d.line([(560, y), (560, y + 20)], fill=LG2, width=5)
    for j in range(3):
        c = lerpc(GRIS, TU, pr(t, EV['listo13'] - 0.3 + j * 0.22, 0.25))
        fig(img, 150 + j * 140, 1900, 480, c, brief=False)
    mentor(img, 820, h=540, pose='down', phone=True)
    pp = pr(t, EV['comp13'], 0.9)
    if 0 < pp < 1:
        x = lerp(780, 300, ez(pp)); y = lerp(1450, 1300, pp) - 160 * math.sin(pp * math.pi)
        d = ImageDraw.Draw(img); d.polygon([(x - 50, y), (x + 40, y - 30), (x + 10, y + 34)], fill=WHITE, outline=BLACK); d.line([(x + 40, y - 30), (x - 10, y + 10)], fill=BLACK, width=3)
    mask_text(img, 'COMPÁRTELO', W / 2, 1000, 72, WHITE, pr(t, EV['comp13'] - 0.1, 0.45), bar=RED)

def s14(img, f, t, lt):
    lk = pr(lt, 0.1, 0.5)
    if lk > 0:
        k = eback(lk); lg = LOGO.resize((int(640 * k), int(213 * k)), Image.LANCZOS); img.alpha_composite(lg, (int(W / 2 - lg.width / 2), int(470 - lg.height / 2)))
    cp = pr(t, EV['neg14'] - 0.2, 0.4)
    card(img, 'due', 540, 790, 0.62 * eback(cp), gl=pr(t, EV['hecho14'] - 0.2, 0.3))
    hp = pr(t, EV['hecho14'] - 0.1, 0.35)
    if hp > 0:
        k = eback(hp); d = ImageDraw.Draw(img); cx, cy = 640, 690
        d.ellipse([cx - 40 * k, cy - 40 * k, cx + 40 * k, cy + 40 * k], fill=GREEN, outline=WHITE, width=5)
        d.line([(cx - 18 * k, cy), (cx - 4 * k, cy + 16 * k), (cx + 20 * k, cy - 16 * k)], fill=WHITE, width=9)
    mp = eout(pr(lt, 0.0, 0.5)); m = masc(f, t, 0.6); put(img, m, (W - m.width) / 2, H - m.height + 30 + (1 - mp) * 900)
    cm = pr(t, EV['com14'] - 0.1, 0.35)
    if cm > 0:
        k = eback(cm) * (1 + 0.04 * math.sin(t * 9)); d = ImageDraw.Draw(img); cx, cy = 290, 1180
        d.rounded_rectangle([cx - 230 * k, cy - 62 * k, cx + 230 * k, cy + 62 * k], 40, fill=WHITE, outline=BLACK, width=6)
        d.polygon([(cx - 150 * k, cy + 55 * k), (cx - 110 * k, cy + 55 * k), (cx - 170 * k, cy + 110 * k)], fill=BLACK)
        hx, hy = cx - 160 * k, cy
        d.ellipse([hx - 30 * k, hy - 30 * k, hx + 30 * k, hy + 30 * k], fill=RED)
        q = 13 * k; d.ellipse([hx - 2 * q, hy - 1.4 * q, hx, hy + 0.6 * q], fill=WHITE); d.ellipse([hx, hy - 1.4 * q, hx + 2 * q, hy + 0.6 * q], fill=WHITE); d.polygon([(hx - 1.9 * q, hy), (hx + 1.9 * q, hy), (hx, hy + 2 * q)], fill=WHITE)
        txt_c(d, cx + 30 * k, cy - 36 * k, 'SUMIAGO', font(58 * k), RED)
    tp = pr(t, EV['sumi14'] + 0.4, 0.35)
    if tp > 0:
        k = eback(tp); d = ImageDraw.Draw(img); cx, cy = 860, 1330
        d.rounded_rectangle([cx - 110 * k, cy - 50 * k, cx + 110 * k, cy + 50 * k], 40, fill=GREEN)
        for j in range(3):
            yy = cy - 12 * abs(math.sin(t * 6 + j)) * k; d.ellipse([cx - 60 * k + j * 60 * k - 14 * k, yy - 14 * k, cx - 60 * k + j * 60 * k + 14 * k, yy + 14 * k], fill=WHITE)
    mask_text(img, 'COMENTA SUMIAGO', W / 2, 1000 - 20, 66, WHITE, pr(t, EV['sumi14'] - 0.1, 0.45), bar=RED)

def shake(t, hits, amp=18):
    dx = dy = 0
    for h in hits:
        q = t - h
        if 0 <= q < 0.25: a = amp * (1 - q / 0.25); dx += a * math.sin(q * 90); dy += a * math.cos(q * 70)
    return int(dx), int(dy)

SC = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]
def frame(fn):
    t = fn / FPS; i, lt = T.scene(t)
    img = BG_W.copy(); SC[i](img, fn, t, lt)
    dx, dy = shake(t, [EV['nocobra'], EV['nogana'], EV['para5']], 14)
    if dx or dy: o = BG_W.copy(); o.paste(img, (dx, dy)); img = o
    caption(img, t)
    return img.convert('RGB')

if __name__ == '__main__':
    if sys.argv[1] == 'test':
        for s in sys.argv[2:]: frame(int(float(s) * FPS)).save(f'test_{float(s):05.2f}.jpg', quality=85)
    else:
        a, b, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', out + '.tmp.mp4'], stdin=subprocess.PIPE)
        for fn in range(a, b): p.stdin.write(frame(fn).tobytes())
        p.stdin.close(); p.wait()
        if p.returncode == 0: os.rename(out + '.tmp.mp4', out)
