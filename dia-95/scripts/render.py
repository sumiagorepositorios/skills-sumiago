import sys, os, json, math, random, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

AUD = sys.argv[1] if len(sys.argv) > 1 else '.'
OUTV = sys.argv[2] if len(sys.argv) > 2 else 'movil-silent.mp4'
W, H, FPS = 1080, 1920, 30
WHITE = (255, 255, 255); INK = (20, 20, 28); RED = (232, 38, 38); GOLD = (240, 186, 60); DGOLD = (196, 138, 30)
BLUE = (36, 76, 200); SKIN = (246, 205, 170); HAIR = (40, 28, 24); GRAY = (150, 150, 165); GREEN = (40, 190, 100)
F = '/usr/share/fonts/opentype/inter/InterDisplay-%s.otf'
_fc = {}
def font(w, s):
    k = (w, int(s))
    if k not in _fc: _fc[k] = ImageFont.truetype(F % w, max(6, int(s)))
    return _fc[k]

SEG = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'seg.json')))
SEG = [s.replace('dosis,', 'dosis,') for s in SEG]
KEY = {'droga', 'adicta.', 'dosis', 'mes.', 'libre.', 'ansiedad.', 'monedas.', 'lunes,', 'abstinencia:', 'miedo', 'años.', 'trabajar.',
       'sola', 'sumiago,', 'negocios.', 'comparte', 'varias,', 'estafas,', 'diferente.', 'sueños', 'después:', 'dinero.'}

def wav(path):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'])
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

GAP, START = 0.45, 0.4
T = []; t = START
for i in range(len(SEG)):
    a = wav(f'{AUD}/s{i+1}.wav'); d = len(a) / 16000; hop = 16000 // FPS
    rms = np.array([np.sqrt(np.mean(a[j:j + hop] ** 2)) for j in range(0, len(a) - hop, hop)] or [0])
    act = np.where(rms > max(0.01, rms.max() * 0.12))[0]
    s0 = act[0] / FPS if len(act) else 0; s1 = (act[-1] + 1) / FPS if len(act) else d
    T.append({'t0': t, 'dur': d, 's0': t + s0, 's1': t + s1, 'rms': rms})
    t += d + GAP
TOTAL = t + 1.4
json.dump([{k: v for k, v in x.items() if k != 'rms'} for x in T], open('tiempos.json', 'w'))

def peso(w):
    p = len(w) + 1.5
    if w.endswith('...'): p += 7
    elif w[-1] in ',:': p += 4
    elif w[-1] in '.!': p += 5
    return p
WORDS = []
for i, txt in enumerate(SEG):
    ws = txt.split(); ps = [peso(w) for w in ws]; tot = sum(ps); acc = 0
    for j, w in enumerate(ws):
        WORDS.append((i, j, w, T[i]['s0'] + (T[i]['s1'] - T[i]['s0']) * acc / tot)); acc += ps[j]
def wt(i, word, n=0):
    c = 0
    for w in WORDS:
        if w[0] == i and w[2].lower().strip('.,:!¡¿?…').startswith(word):
            if c == n: return w[3]
            c += 1
    return T[i]['s0']
def chunks(i):
    out = []; cur = []
    for w in [w for w in WORDS if w[0] == i]:
        cur.append(w)
        if len(cur) >= 4 or w[2][-1] in '.,:!' : out.append(cur); cur = []
    if cur: out.append(cur)
    return out
CH = [chunks(i) for i in range(len(SEG))]

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def inout(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def back(x):
    x = max(0, min(1, x)); c = 1.70158
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def lerp(a, b, x): return a + (b - a) * x
def lerpc(a, b, x): return tuple(int(lerp(a[k], b[k], x)) for k in range(len(a)))
def rr(d, box, r, fill=None, outline=None, width=0): d.rounded_rectangle([min(box[0], box[2]), min(box[1], box[3]), max(box[0], box[2]), max(box[1], box[3])], r, fill=fill, outline=outline, width=width)
def ctext(d, xy, s, f, fill, anchor='mm', stroke=0, sf=(0, 0, 0)): d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sf)

def text_img(txt, f, fill=WHITE, pad=0, bg=None, r=18, outline=None):
    b = f.getbbox(txt); tw, th = b[2] - b[0], b[3] - b[1]
    im = Image.new('RGBA', (tw + pad * 2 + 6, th + pad * 2 + 6), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if bg or outline: rr(d, (1, 1, im.width - 2, im.height - 2), r, bg, outline, 3 if outline else 0)
    d.text((pad - b[0] + 3, pad - b[1] + 3), txt, font=f, fill=fill); return im
def paste_scaled(base, im, cx, cy, s, alpha=1.0, rot=0):
    if s <= 0.01 or alpha <= 0.01: return
    w, h = max(1, int(im.width * s)), max(1, int(im.height * s)); im2 = im.resize((w, h), Image.LANCZOS)
    if rot: im2 = im2.rotate(rot, expand=True, resample=Image.BICUBIC)
    if alpha < 1: im2.putalpha(im2.getchannel('A').point(lambda v: int(v * alpha)))
    base.alpha_composite(im2, (int(cx - im2.width / 2), int(cy - im2.height / 2)))
def tag(txt, col=RED, size=64):
    return text_img(txt, font('Black', size), fill=WHITE, pad=18, bg=(0, 0, 0, 0), r=14)

def glow_tag(txt, col=RED, size=62):
    f = font('Black', size); b = f.getbbox(txt); w, h = b[2] - b[0] + 60, b[3] - b[1] + 44
    im = Image.new('RGBA', (w + 60, h + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    rr(d, (30, 30, 30 + w, 30 + h), 16, (20, 10, 14, 230))
    g = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).text((60 - b[0], 52 - b[1]), txt, font=f, fill=col + (255,))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(10))); im.alpha_composite(g)
    return im

# ---------- personajes y objetos ----------
def man(d, x, y, s=1.0, mood='ok', shirt=BLUE, hair=HAIR, sweat=0, arm='down', grip=None, tie=False, old=0, t=0, look=0):
    # x,y = pies (centro)
    bw, bh = 150 * s, 330 * s
    hx, hy = x, y - bh - 62 * s
    # cuerpo
    rr(d, (x - bw / 2, y - bh, x + bw / 2, y), int(60 * s), shirt)
    if tie:
        d.polygon([(x - 46 * s, y - bh + 6), (x, y - bh + 70 * s), (x + 46 * s, y - bh + 6)], fill=WHITE)
        d.polygon([(x - 10 * s, y - bh + 30 * s), (x + 10 * s, y - bh + 30 * s), (x + 14 * s, y - bh + 170 * s), (x, y - bh + 190 * s), (x - 14 * s, y - bh + 170 * s)], fill=(200, 20, 30))
    # cuello
    rr(d, (hx - 22 * s, hy + 40 * s, hx + 22 * s, hy + 74 * s), int(10 * s), lerpc(SKIN, (230, 190, 160), .3))
    # cabeza
    d.ellipse((hx - 52 * s, hy - 58 * s, hx + 52 * s, hy + 58 * s), fill=SKIN)
    hc = lerpc(hair, (210, 210, 215), old)
    d.chord((hx - 56 * s, hy - 64 * s, hx + 56 * s, hy + 30 * s), 180, 360, fill=hc)
    d.polygon([(hx - 56 * s, hy - 18 * s), (hx - 20 * s, hy - 40 * s), (hx + 56 * s, hy - 18 * s), (hx + 56 * s, hy - 30 * s), (hx - 56 * s, hy - 30 * s)], fill=hc)
    ex = look * 6 * s
    for k in (-1, 1):
        if mood == 'happy':
            d.arc((hx + k * 22 * s - 10 * s + ex, hy - 4 * s, hx + k * 22 * s + 10 * s + ex, hy + 12 * s), 200, 340, fill=INK, width=int(5 * s))
        else:
            d.ellipse((hx + k * 22 * s - 6 * s + ex, hy - 2 * s, hx + k * 22 * s + 6 * s + ex, hy + 12 * s), fill=INK)
        if mood in ('sad', 'worried'):
            d.line([(hx + k * 22 * s - 12 * s, hy - 14 * s + (k * 5 * s if mood == 'sad' else -k * 5 * s)), (hx + k * 22 * s + 12 * s, hy - 14 * s - (k * 5 * s if mood == 'sad' else -k * 5 * s))], fill=INK, width=int(4 * s))
    if mood == 'happy': d.chord((hx - 20 * s, hy + 14 * s, hx + 20 * s, hy + 40 * s), 0, 180, fill=(170, 40, 50))
    elif mood == 'ok': d.arc((hx - 16 * s, hy + 12 * s, hx + 16 * s, hy + 32 * s), 20, 160, fill=INK, width=int(5 * s))
    elif mood == 'sad': d.arc((hx - 16 * s, hy + 26 * s, hx + 16 * s, hy + 44 * s), 200, 340, fill=INK, width=int(5 * s))
    else: d.line([(hx - 14 * s, hy + 30 * s), (hx + 14 * s, hy + 30 * s + math.sin(t * 20) * 2)], fill=INK, width=int(5 * s))
    if old > 0.5:
        for k in (-1, 1): d.line([(hx + k * 34 * s, hy + 20 * s), (hx + k * 40 * s, hy + 32 * s)], fill=(190, 150, 130), width=int(3 * s))
    if sweat > 0:
        for k in range(int(sweat)):
            yy = hy - 30 * s + ((t * 60 + k * 37) % 60) * s
            d.ellipse((hx + 60 * s + k * 14 * s, yy, hx + 74 * s + k * 14 * s, yy + 20 * s), fill=(110, 190, 255))
    # brazos
    if arm == 'hand':   # mano extendida al frente (derecha)
        d.line([(x + bw / 2 - 20 * s, y - bh + 90 * s), (x + bw / 2 + 90 * s, y - bh + 150 * s)], fill=shirt, width=int(44 * s))
        d.ellipse((x + bw / 2 + 60 * s, y - bh + 125 * s, x + bw / 2 + 150 * s, y - bh + 175 * s), fill=SKIN)
        return (x + bw / 2 + 105 * s, y - bh + 140 * s)
    if arm == 'grip' and grip:
        d.line([(x + bw / 2 - 20 * s, y - bh + 90 * s), grip], fill=shirt, width=int(42 * s))
        d.ellipse((grip[0] - 24 * s, grip[1] - 24 * s, grip[0] + 24 * s, grip[1] + 24 * s), fill=SKIN)
        return grip
    hand = (x + bw / 2 - 6 * s, y - bh + 230 * s)
    d.line([(x + bw / 2 - 20 * s, y - bh + 90 * s), hand], fill=lerpc(shirt, (0, 0, 0), .15), width=int(40 * s))
    d.ellipse((hand[0] - 22 * s, hand[1] - 22 * s, hand[0] + 22 * s, hand[1] + 22 * s), fill=SKIN)
    return hand

def iv_bag(d, x, y, s=1.0, level=0.8, label=True, drip_t=None):
    # x,y = centro superior de la bolsa
    w, h = 160 * s, 230 * s
    d.line([(x, y - 40 * s), (x, y)], fill=(200, 200, 210), width=int(6 * s))
    d.ellipse((x - 14 * s, y - 56 * s, x + 14 * s, y - 28 * s), outline=(200, 200, 210), width=int(5 * s))
    rr(d, (x - w / 2, y, x + w / 2, y + h), int(34 * s), (245, 245, 250, 230), (210, 210, 220), int(4 * s))
    lv = max(0, min(1, level)); top = y + h - (h - 20 * s) * lv
    if lv > 0.01: rr(d, (x - w / 2 + 8 * s, top, x + w / 2 - 8 * s, y + h - 8 * s), int(26 * s), GOLD)
    if label:
        rr(d, (x - w / 2 + 16 * s, y + 30 * s, x + w / 2 - 16 * s, y + 96 * s), int(8 * s), WHITE)
        ctext(d, (x, y + 52 * s), 'SUELDO', font('Black', 26 * s), RED)
        ctext(d, (x, y + 80 * s), '1 DOSIS AL MES', font('Bold', 14 * s), INK)
    rr(d, (x - 22 * s, y + h, x + 22 * s, y + h + 50 * s), int(8 * s), (220, 220, 228))
    if drip_t is not None:
        yy = y + h + 50 * s + (drip_t % 1) * 60 * s
        d.ellipse((x - 7 * s, yy, x + 7 * s, yy + 16 * s), fill=GOLD)
    return (x, y + h + 50 * s)

def stand(d, x, y0, y1):
    d.line([(x, y0), (x, y1)], fill=(170, 170, 185), width=10)
    d.line([(x - 70, y1), (x + 70, y1)], fill=(170, 170, 185), width=10)
    for k in (-60, 0, 60): d.ellipse((x + k - 12, y1 - 4, x + k + 12, y1 + 16), fill=(120, 120, 130))

def tube(d, a, b, sag=120, col=(230, 230, 240), t=None):
    pts = []
    for k in range(31):
        u = k / 30; x = lerp(a[0], b[0], u); y = lerp(a[1], b[1], u) + math.sin(u * math.pi) * sag
        pts.append((x, y))
    d.line(pts, fill=col, width=6, joint='curve')
    if t is not None:
        for k in range(4):
            u = ((t * 0.6 + k / 4) % 1); i = int(u * 30); d.ellipse((pts[i][0] - 7, pts[i][1] - 7, pts[i][0] + 7, pts[i][1] + 7), fill=GOLD)

def coin(d, x, y, r=34, a=255):
    d.ellipse((x - r, y - r, x + r, y + r), fill=DGOLD + (a,)); d.ellipse((x - r * .8, y - r * .8, x + r * .8, y + r * .8), fill=GOLD + (a,))
    ctext(d, (x, y + 2), '$', font('Black', r * 1.1), DGOLD + (a,))

def calendar(base, x, y, label, num, s=1.0, p=1.0):
    c = Image.new('RGBA', (220, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    rr(d, (0, 0, 219, 239), 22, WHITE); rr(d, (0, 0, 219, 70), 22, RED); d.rectangle((0, 40, 219, 70), fill=RED)
    ctext(d, (110, 38), label, font('Black', 30), WHITE)
    ctext(d, (110, 155), str(num), font('Black', 110 if len(str(num)) < 3 else 70), INK)
    paste_scaled(base, c, x, y, s * p)

def bill(name, paid=0.0):
    c = Image.new('RGBA', (230, 280), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    rr(d, (0, 0, 229, 279), 16, WHITE)
    rr(d, (20, 20, 170, 56), 8, RED); ctext(d, (95, 39), name, font('Black', 22), WHITE)
    for k in range(5): d.line([(24, 90 + k * 30), (205 - (k % 2) * 50, 90 + k * 30)], fill=(200, 200, 210), width=8)
    if paid > 0:
        st = text_img('PAGADO', font('Black', 34), fill=(40, 170, 90), pad=10, outline=(40, 170, 90), r=10)
        paste_scaled(c, st, 115, 230, 1.6 - 0.6 * ease(paid), ease(paid), rot=-12)
    return c
BILLS = ['ARRIENDO', 'LUZ', 'AGUA', 'TARJETA']

def jar(d, x, y, level, s=1.0):
    w, h = 260 * s, 380 * s
    ctext(d, (x, y - h - 30 * s), 'TU SUELDO', font('Black', 34 * s), INK)
    rr(d, (x - w / 2 - 10 * s, y - h - 14 * s, x + w / 2 + 10 * s, y - h + 10 * s), int(8 * s), (120, 90, 60))
    rr(d, (x - w / 2, y - h, x + w / 2, y), int(26 * s), (255, 255, 255, 40), (230, 230, 240, 200), int(5 * s))
    lv = max(0, min(1, level))
    if lv > 0.005:
        top = y - (h - 20 * s) * lv
        rr(d, (x - w / 2 + 10 * s, top, x + w / 2 - 10 * s, y - 10 * s), int(18 * s), GOLD)
        for yy in range(int(top) + 14, int(y - 16 * s), int(26 * s)):
            for xx in range(int(x - w / 2 + 26 * s), int(x + w / 2 - 20 * s), int(34 * s)):
                d.ellipse((xx - 12 * s, yy - 7 * s, xx + 12 * s, yy + 7 * s), outline=DGOLD, width=2)

def desk(d, x, y):
    rr(d, (x - 330, y, x + 330, y + 30), 8, (120, 82, 50))
    d.line([(x - 290, y + 30), (x - 290, y + 330)], fill=(100, 68, 40), width=18); d.line([(x + 290, y + 30), (x + 290, y + 330)], fill=(100, 68, 40), width=18)

def heart(d, x, y, s, col, a=255):
    d.ellipse((x - s, y - s, x, y), fill=col + (a,)); d.ellipse((x, y - s, x + s, y), fill=col + (a,))
    d.polygon([(x - s * 0.98, y - s / 2 + 4), (x + s * 0.98, y - s / 2 + 4), (x, y + s * 0.95)], fill=col + (a,))

# ---------- fondos ----------
def make_bg(glow, seed):
    y, x = np.mgrid[0:H, 0:W]
    base = np.zeros((H, W, 3)); top = np.array((14, 12, 30)); bot = np.array((10, 8, 18))
    base += top * (1 - y[..., None] / H) + bot * (y[..., None] / H)
    r = np.sqrt(((x - W / 2) / 650) ** 2 + ((y - 820) / 760) ** 2)
    base += np.array(glow)[None, None] * np.clip(1 - r, 0, 1)[..., None] ** 2 * 0.55
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert('RGBA')
GLOWS = [(120, 80, 40), (70, 50, 110), (110, 70, 40), (60, 70, 120), (110, 80, 40), (90, 50, 100), (140, 30, 50),
         (90, 80, 40), (120, 30, 60), (60, 60, 110), (80, 60, 120), (40, 110, 80), (140, 30, 40), (120, 40, 80)]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fondos
ORDER = [0, 1, 2, 3, 'A', 4, 5, 6, 7, 8, 9, 'B', 10, 11, 12, 13]
IDX = {k: n for n, k in enumerate(ORDER)}
_bg = fondos.all_bgs()
BG = [_bg[k] if isinstance(k, int) else {'A': fondos.home(), 'B': fondos.office((250, 150, 90), (255, 210, 150), 70)}[k] for k in ORDER]
rnd = random.Random(3)
DUST = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1.5, 3.5), rnd.uniform(6, 20), rnd.uniform(0, 6)) for _ in range(60)]

def scene_of(t):
    for i in range(len(T) - 1, -1, -1):
        if t >= T[i]['t0'] - 0.15: return i
    return 0

FLOOR = 1500

# ---------- escenas ----------
def sc(i, t, im):
    d = ImageDraw.Draw(im); lt = t - T[i]['t0']; S = T[i]; k_ = ORDER[i]
    if k_ == 0:  # droga
        x = 470; hand = man(d, x, FLOOR, 1.15, 'ok', t=t)
        stand(d, 720, 560, FLOOR); bot = iv_bag(d, 720, 600, 1.15, 0.85, drip_t=t * 1.5)
        tube(d, bot, hand, 140, t=t)
        if t > wt(IDX[0], 'droga') - .1: paste_scaled(im, glow_tag('DROGA'), 260, 640, back((t - wt(IDX[0], 'droga') + .1) / .35))
        if t > wt(IDX[0], 'adictiva') - .1: paste_scaled(im, glow_tag('ADICTIVA', (255, 170, 40), 50), 260, 780, back((t - wt(IDX[0], 'adictiva') + .1) / .35))
    elif k_ == 1:  # mayoría
        cols = [(200, 60, 60), (140, 60, 200), BLUE, (220, 140, 40), (40, 160, 90)]
        for k in range(5):
            p = back((lt - k * 0.18) / 0.4)
            if p <= 0: continue
            x = 140 + k * 200; yy = FLOOR + (1 - p) * 300
            hand = man(d, x, yy, 0.62, 'ok', shirt=cols[k], t=t)
            stand(d, x + 80, 820 + (1 - p) * 300, yy); bt = iv_bag(d, x + 80, 840 + (1 - p) * 300, 0.55, 0.8)
            tube(d, bt, hand, 50)
        if t > wt(IDX[1], 'adicta') - .1:
            paste_scaled(im, glow_tag('ADICTOS', RED, 70), W / 2, 600, back((t - wt(IDX[1], 'adicta') + .1) / .35))
    elif k_ == 2:  # dosis justa
        hand = man(d, 430, FLOOR, 1.15, 'ok', arm='hand', t=t)
        dx, dy = hand[0] + 10, 640 + math.sin(t * 2) * 10
        d.ellipse((dx - 60, dy - 140, dx + 60, dy - 20), fill=(200, 30, 40))
        d.polygon([(dx - 45, dy - 30), (dx + 45, dy - 30), (dx + 10, dy + 260), (dx - 10, dy + 260)], fill=(240, 240, 248))
        d.polygon([(dx - 38, dy + 40), (dx + 38, dy + 40), (dx + 8, dy + 250), (dx - 8, dy + 250)], fill=GOLD)
        n = int(max(0, (t - wt(IDX[2], 'dosis')) / 0.35)) if t > wt(IDX[2], 'dosis') else 0
        for k in range(min(n, 4)):
            q = min(1, (t - wt(IDX[2], 'dosis') - k * 0.35) / 0.35)
            cy = lerp(dy + 270, hand[1] - 20 - k * 22, ease(q)); coin(d, hand[0] + (k % 2) * 24 - 12, cy, 30)
        if t > wt(IDX[2], 'vez') - .1:
            calendar(im, 860, 1050, 'CADA MES', '1x', 1.0, back((t - wt(IDX[2], 'vez') + .1) / .35))
    elif k_ == 3:  # cuentas
        man(d, W / 2, FLOOR, 1.15, 'ok' if t < wt(IDX[3], 'nunca') else 'sad', t=t)
        pos = [(190, 700), (890, 680), (200, 1120), (880, 1100)]
        tp = wt(IDX[3], 'pagar')
        for k, nm in enumerate(BILLS):
            p = back((lt - k * 0.12) / 0.4); paid = (t - tp - k * 0.25) / 0.3
            paste_scaled(im, bill(nm, max(0, min(1, paid))), pos[k][0], pos[k][1] + math.sin(t * 2 + k) * 10, 0.95 * p, rot=(-6 + k * 4))
        if t > wt(IDX[3], 'libre') - .1:
            q = (t - wt(IDX[3], 'libre') + .1)
            lb = text_img('LIBRE', font('Black', 110), fill=WHITE, pad=26, bg=(40, 40, 60, 230), r=26)
            paste_scaled(im, lb, W / 2, 470, back(q / .35))
            if q > .35:
                u = ease((q - .35) / .25); d.line([(W / 2 - 210, 520), (W / 2 - 210 + 420 * u, 420)], fill=RED, width=18)
    elif k_ in (4, 5, 6):  # frasco se vacía
        lv0 = {4: 1.0, 5: 0.75, 6: 0.32}[k_]; lv1 = {4: 0.78, 5: 0.35, 6: 0.03}[k_]
        u = inout(lt / max(1, S['dur'])); lv = lerp(lv0, lv1, u)
        mood = {4: 'happy', 5: 'worried', 6: 'sad'}[k_]
        desk_y = FLOOR - 20
        rr(d, (0, desk_y, W, desk_y + 40), 0, (170, 118, 72)); d.rectangle((0, desk_y + 40, W, H), fill=(140, 96, 58))
        jar(d, 330, desk_y, lv, 1.1)
        man(d, 760, FLOOR + 60, 1.05, mood, sweat=(0, 2, 3)[k_ - 4], t=t, look=-1)
        days = {4: (1, 7), 5: (15, 19), 6: (28, 30)}[k_]; dn = int(lerp(days[0], days[1], u) + 0.5)
        calendar(im, 860, 640, 'DÍA', dn, 1.0, back(lt / .3))
        if k_ == 5 and t > wt(IDX[5], 'ansiedad') - .1:
            paste_scaled(im, glow_tag('ANSIEDAD'), 330, 560, back((t - wt(IDX[5], 'ansiedad') + .1) / .35))
        if k_ == 6:
            for k in range(3):
                q = (lt * 0.8 + k * 0.33) % 1
                coin(d, 560 + k * 30, 900 + q * 400, 22, int(255 * (1 - q)))
            if t > wt(IDX[6], 'monedas') - .1:
                paste_scaled(im, glow_tag('CONTANDO MONEDAS', (255, 186, 60), 58), W / 2, 1720, back((t - wt(IDX[6], 'monedas') + .1) / .35))
    elif k_ == 7:  # siguiente dosis
        desk_y = FLOOR - 20
        rr(d, (0, desk_y, W, desk_y + 40), 0, (170, 118, 72)); d.rectangle((0, desk_y + 40, W, H), fill=(140, 96, 58))
        u = ease((t - wt(IDX[7], 'dosis')) / 0.9) if t > wt(IDX[7], 'dosis') else 0
        jar(d, 330, desk_y, lerp(0.03, 1.0, u), 1.1)
        if 0 < u < 1:
            for k in range(6):
                q = (lt * 2 + k / 6) % 1; coin(d, 300 + (k % 3) * 30, 560 + q * 500, 24)
        man(d, 760, FLOOR + 60 - abs(math.sin(t * 6)) * 30 * (t > wt(IDX[7], 'feliz')), 1.05, 'happy' if u > .5 else 'sad', t=t, look=-1)
        calendar(im, 860, 640, 'LUNES' if t > wt(IDX[7], 'lunes') - .2 else 'DÍA', 1, 1.0, back(lt / .3))
    elif k_ == 8:  # abstinencia
        tj = wt(IDX[8], 'jefe'); th = wt(IDX[8], 'horario'); ts = wt(IDX[8], 'sueldo')
        stand(d, 640, 560, FLOOR); bot = iv_bag(d, 640, 600, 1.05, 0.25)
        grip = (640, 1000 + math.sin(t * 25) * 3)
        shake = math.sin(t * 30) * 4 * (t < tj)
        mx = 470 if t > tj - .2 else 470
        hand = man(d, 470 + shake, FLOOR, 1.1, 'worried', sweat=2, arm='grip', grip=grip, t=t)
        tube(d, bot, (640, 900), 10)
        if t < tj - .2:
            paste_scaled(im, glow_tag('ABSTINENCIA', RED, 66), W / 2, 1640, back((t - wt(IDX[8], 'abstinencia') + .1) / .35))
        if t > tj - .2:
            q = t - tj + .2; bx = lerp(-200, 190, ease(q / .4))
            man(d, bx, FLOOR, 1.1, 'sad', shirt=(40, 40, 48), tie=True, t=t)
            b = text_img('¡A TRABAJAR!', font('Black', 44), fill=WHITE, pad=16, bg=RED, r=14)
            paste_scaled(im, b, bx + 30, 760, back((q - .3) / .3), rot=6)
        if t > th - .1:
            q = t - th + .1; cx, cy = 880, 1250; p = back(q / .35)
            if p > 0:
                rr_ = 100 * p; d.ellipse((cx - rr_, cy - rr_, cx + rr_, cy + rr_), fill=WHITE, outline=INK, width=6)
                a = t * 8; d.line([(cx, cy), (cx + math.cos(a) * 70 * p, cy + math.sin(a) * 70 * p)], fill=INK, width=8)
                a2 = t * 0.8; d.line([(cx, cy), (cx + math.cos(a2) * 45 * p, cy + math.sin(a2) * 45 * p)], fill=RED, width=10)
        if t > ts - .1:
            q = t - ts + .1
            paste_scaled(im, glow_tag('NO ALCANZA', (255, 186, 60), 62), W / 2, 1640, back(q / .35))
    elif k_ == 9:  # años
        u = inout(lt / max(1, S['dur'])); yr = int(lerp(2026, 2046, u))
        desk(d, 470, 1240)
        rr(d, (330, 1080, 560, 1240), 12, (50, 50, 60)); rr(d, (345, 1095, 545, 1225), 8, (90, 140, 230))
        man(d, 470, FLOOR + 40, 1.0, 'sad', old=u, t=t, shirt=lerpc(BLUE, (70, 90, 150), u))
        stand(d, 820, 760, 1560); iv_bag(d, 820, 800, 0.9, 0.5)
        calendar(im, 230, 700, 'AÑO', yr, 1.0, 1)
        for k in range(3):
            q = (lt * 1.5 + k / 3) % 1
            pg = Image.new('RGBA', (220, 240), (0, 0, 0, 0)); rr(ImageDraw.Draw(pg), (0, 0, 219, 239), 22, (255, 255, 255, 200))
            paste_scaled(im, pg, 230 + q * 260, 700 + q * 300, 1 - q * .5, 1 - q, rot=q * 50)
    elif k_ == 10:  # problema
        tt = wt(IDX[10], 'trabajar'); td = wt(IDX[10], 'depender')
        if t < td - .2:
            desk(d, W / 2, 1240)
            man(d, W / 2 - 170, FLOOR + 40, 1.0, 'ok', old=1, t=t)
            X = W / 2 + 130
            rr(d, (X - 160, 1040, X + 160, 1240), 14, (40, 150, 80))
            ctext(d, (X, 1110), 'TRABAJAR', font('Black', 44), WHITE)
            if t > tt - .1:
                p = ease((t - tt + .1) / .3); d.line([(X - 40, 1180), (X - 10, 1210), (X - 10 + 60 * p, 1210 - 60 * p)], fill=WHITE, width=12)
        else:
            q = t - td + .2
            stand(d, W / 2, 560, FLOOR)
            d.line([(W / 2 - 260, 560), (W / 2 + 260, 560)], fill=(170, 170, 185), width=10)
            iv_bag(d, W / 2 - 220, 600, 0.95, 0.7)
            for k, xx in enumerate((W / 2, W / 2 + 220)):
                rr(d, (xx - 76, 600, xx + 76, 820), 30, None, (230, 190, 80), 5)
                ctext(d, (xx, 710), '?', font('Black', 90), (230, 190, 80, int(150 + 100 * math.sin(t * 4 + k))))
            man(d, W / 2 - 250, FLOOR + 40, 1.0, 'worried', old=1, t=t)
            if t > wt(IDX[10], 'sola') - .1:
                paste_scaled(im, glow_tag('UNA SOLA DOSIS', RED, 62), W / 2, 1680, back((t - wt(IDX[10], 'sola') + .1) / .35))
    elif k_ == 11:  # varias sin riesgos
        tv = wt(IDX[11], 'varias'); tr = wt(IDX[11], 'riesgos')
        if t < tv - .25:
            stand(d, W / 2, 560, FLOOR); bot = iv_bag(d, W / 2, 600, 1.05, 0.6)
            u = ease((t - wt(IDX[11], 'dejar')) / .5)
            sx, sy = W / 2, 1050
            d.line([bot, (sx, sy - 40)], fill=(230, 230, 240), width=6)
            if u < 1: d.line([(sx, sy + 40), (sx, FLOOR - 100)], fill=(230, 230, 240), width=6)
            ang = math.sin(t * 14) * 18
            for k in (-1, 1):
                a = math.radians(ang * k + 90 + k * 25)
                d.line([(sx, sy), (sx + math.cos(a) * -200, sy + math.sin(a) * -200)], fill=(220, 220, 230), width=14)
                hx2, hy2 = sx + math.cos(a) * 110, sy + math.sin(a) * 110
                d.ellipse((hx2 - 55, hy2 - 40, hx2 + 55, hy2 + 40), outline=RED, width=16)
        else:
            q = t - tv + .25
            labels = ['NEGOCIO', 'TAREAS', 'VENTAS']
            for k in range(3):
                p = back((q - k * .15) / .35); x = 220 + k * 320
                if p <= 0: continue
                c = Image.new('RGBA', (240, 340), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
                rr(dc, (40, 20, 200, 250), 34, (245, 245, 250, 230), (210, 210, 220), 4)
                rr(dc, (48, 110, 192, 242), 26, (60, 200, 120))
                ctext(dc, (120, 70), labels[k], font('Black', 28), INK)
                ctext(dc, (120, 300), f'Ingreso {k + 1}', font('Black', 32), INK)
                paste_scaled(im, c, x, 780 + math.sin(t * 2 + k) * 10, p * 1.25)
            if t > tr - .2:
                for k, s in enumerate(('SIN RIESGOS', 'SIN TRAMPAS', 'SIN ESTAFAS')):
                    tk = [tr, wt(IDX[11], 'trampas'), wt(IDX[11], 'estafas')][k]
                    p = back((t - tk + .15) / .3)
                    if p <= 0: continue
                    c = Image.new('RGBA', (760, 120), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
                    rr(dc, (0, 0, 759, 119), 30, (255, 255, 255, 240))
                    dc.ellipse((22, 18, 106, 102), fill=GREEN)
                    dc.line([(44, 60), (60, 78), (88, 42)], fill=WHITE, width=10)
                    ctext(dc, (430, 60), s, font('Black', 54), INK)
                    paste_scaled(im, c, W / 2, 1180 + k * 150, p)
    elif k_ == 12:  # comenta SUMIAGO
        tc = wt(IDX[12], 'comenta')
        c = Image.new('RGBA', (820, 300), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
        rr(dc, (0, 0, 819, 220), 40, WHITE); dc.polygon([(90, 210), (180, 210), (70, 290)], fill=WHITE)
        dc.ellipse((40, 70, 120, 150), fill=RED); ctext(dc, (80, 112), 'S', font('Black', 56), WHITE)
        n = int(max(0, min(7, (t - tc - .1) / 0.08))); txt = 'SUMIAGO'[:n] + ('|' if int(t * 3) % 2 and n < 7 else '')
        dc.text((150, 52), txt, font=font('Black', 120), fill=INK)
        paste_scaled(im, c, W / 2, 800, back((t - tc + .2) / .4))
        if t > wt(IDX[12], 'red') - .2:
            p = back((t - wt(IDX[12], 'red') + .2) / .35)
            paste_scaled(im, text_img('RED SOCIAL', font('Black', 84), fill=INK), W / 2, 1150, p)
            paste_scaled(im, text_img('DE NEGOCIOS', font('Black', 84), pad=16, bg=RED, r=18), W / 2, 1260, back((t - wt(IDX[12], 'red') + .05) / .35))
    elif k_ == 13:  # CTA
        c = Image.new('RGBA', (620, 200), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
        rr(dc, (0, 0, 619, 160), 36, WHITE); dc.polygon([(70, 150), (150, 150), (60, 200)], fill=WHITE)
        dc.ellipse((36, 40, 116, 120), fill=RED); ctext(dc, (76, 82), 'S', font('Black', 52), WHITE)
        dc.text((140, 30), 'SUMIAGO', font=font('Black', 90), fill=INK)
        paste_scaled(im, c, W / 2, 640, back(lt / .4))
        tg = wt(IDX[13], 'gusta'); ts = wt(IDX[13], 'sígueme'); tc = wt(IDX[13], 'comparte')
        if t > tg - .2:
            p = back((t - tg + .2) / .3); heart(d, 330, 1060, 90 * p, RED)
            for k in range(6):
                q = (t - tg - k * .15)
                if 0 < q < 1.4: heart(d, 330 + math.sin(k * 2 + q * 4) * 60, 1000 - q * 380, 26, RED, int(255 * (1 - q / 1.4)))
        if t > ts - .2:
            b = text_img('SIGUIENDO', font('Black', 50), fill=WHITE, pad=22, bg=(60, 60, 72), r=20)
            paste_scaled(im, b, 680, 1040, back((t - ts + .2) / .3))
        if t > tc - .2:
            q = t - tc + .2
            b = glow_tag('COMPARTE', (255, 196, 60), 72); paste_scaled(im, b, W / 2, 1330, back(q / .35))
            px, py = lerp(700, 1000, ease((q % 1.4) / 1.4)), lerp(1500, 1150, ease((q % 1.4) / 1.4))
            d.polygon([(px, py), (px - 110, py + 30), (px - 60, py + 50), (px - 50, py + 100)], fill=WHITE)
    elif k_ == 'A':  # promesa de cada mes
        man(d, 420, FLOOR, 1.15, 'ok', t=t, look=1)
        meses = ['ENE', 'FEB', 'MAR', 'ABR', 'MAY', 'JUN', 'JUL', 'AGO']
        n = int(lt / 0.42)
        for j in range(2):
            m = n - j
            if m < 0: continue
            q = (lt - m * 0.42) / 0.42 if j == 0 else 1
            cal = Image.new('RGBA', (300, 320), (0, 0, 0, 0)); dc = ImageDraw.Draw(cal)
            rr(dc, (0, 0, 299, 319), 26, WHITE); rr(dc, (0, 0, 299, 90), 26, RED); dc.rectangle((0, 50, 299, 90), fill=RED)
            ctext(dc, (150, 48), meses[m % 8], font('Black', 44), WHITE); ctext(dc, (150, 210), '1', font('Black', 140), INK)
            if j == 1: paste_scaled(im, cal, 830 + ease(min(1, (lt - (n) * 0.42) / 0.42)) * 300, 760 - ease(min(1, (lt - n * 0.42) / 0.42)) * 200, 1, 1 - ease(min(1, (lt - n * 0.42) / 0.42)), rot=-30 * ease(min(1, (lt - n * 0.42) / 0.42)))
            else: paste_scaled(im, cal, 830, 760, back(q / .5) if n == 0 else 1)
        if t > wt(i, 'próximo') - .2:
            q = t - wt(i, 'próximo') + .2
            bb = Image.new('RGBA', (560, 260), (0, 0, 0, 0)); db = ImageDraw.Draw(bb)
            rr(db, (0, 0, 559, 200), 50, WHITE); db.ellipse((70, 205, 105, 240), fill=WHITE); db.ellipse((40, 238, 62, 258), fill=WHITE)
            ctext(db, (280, 72), 'Este mes sí', font('Black', 58), INK); ctext(db, (280, 142), 'va a ser diferente…', font('Bold', 40), (90, 90, 110))
            paste_scaled(im, bb, 750, 1110, back(q / .4) * .9)
            if t > wt(i, 'diferente') + .3:
                st = text_img('MENTIRA', font('Black', 64), fill=RED, pad=14, outline=RED, r=12)
                paste_scaled(im, st, 760, 1090, 1.6 - .6 * ease((t - wt(i, 'diferente') - .3) / .2), ease((t - wt(i, 'diferente') - .3) / .2), rot=-14)
    elif k_ == 'B':  # sueños para después
        man(d, 300, FLOOR, 1.1, 'sad', old=.6, t=t, look=1)
        cx, cy = 680, 900
        for j, (dx, dy, r_) in enumerate(((-260, 260, 22), (-220, 200, 34))):
            d.ellipse((cx + dx - r_, cy + dy - r_, cx + dx + r_, cy + dy + r_), fill=(255, 255, 255, 230))
        bub = Image.new('RGBA', (560, 420), (0, 0, 0, 0)); db = ImageDraw.Draw(bub)
        for (x0, y0, r_) in ((150, 150, 120), (300, 120, 140), (430, 170, 110), (220, 270, 120), (380, 280, 120)): db.ellipse((x0 - r_, y0 - r_, x0 + r_, y0 + r_), fill=WHITE)
        # sueños: casa, playa, avión
        db.polygon([(120, 230), (190, 170), (260, 230)], fill=RED); db.rectangle((140, 230, 240, 300), fill=(250, 180, 60)); db.rectangle((180, 255, 205, 300), fill=(120, 80, 50))
        db.ellipse((300, 90, 360, 150), fill=(255, 210, 80)); db.line([(400, 300), (420, 180)], fill=(120, 80, 50), width=12)
        for a in range(5): db.line([(420, 180), (420 + math.cos(a * 1.2 + 3.6) * 70, 180 + math.sin(a * 1.2 + 3.6) * 50)], fill=(40, 160, 80), width=14)
        db.polygon([(300, 250), (380, 230), (300, 290)], fill=(60, 140, 230))
        fade = ease((t - wt(i, 'después')) / 1.2) if t > wt(i, 'después') else 0
        g = bub.convert('LA').convert('RGBA'); bub = Image.blend(bub, g, fade)
        paste_scaled(im, bub, cx, cy - 40, back(lt / .45), 1 - .45 * fade)
        tags = [('después', 'DESPUÉS'), ('tiempo', 'CUANDO HAYA TIEMPO'), ('dinero', 'CUANDO HAYA DINERO')]
        for j, (w_, lab) in enumerate(tags):
            if t > wt(i, w_) - .1:
                paste_scaled(im, glow_tag(lab, (255, 186, 60) if j else RED, 50 if j else 62), W / 2 + 170, 1240 + j * 130, back((t - wt(i, w_) + .1) / .35))

def caption(t, im):
    i = scene_of(t)
    if t > T[-1]['s1'] + .6: return
    chs = CH[i]
    for n, ch in enumerate(chs):
        if t >= ch[0][3] - .05 and (n == len(chs) - 1 or t < chs[n + 1][0][3] - .05):
            f = font('Bold', 70); parts = []
            for w in ch:
                if t < w[3] - .03: break
                k = w[2].lower().strip('¡¿"'); hl = k in KEY or k.rstrip('.,') in {x.rstrip('.,:') for x in KEY}
                cur = (w is [x for x in ch if t >= x[3] - .03][-1])
                col = WHITE if (cur or hl) else (170, 170, 185)
                parts.append((text_img(w[2], f, fill=col, pad=8 if hl else 0, outline=(110, 150, 255) if hl else None, r=8), ease((t - w[3] + .03) / .12)))
            rows = [[]]; rw = [0]
            for p in parts:
                if rw[-1] + p[0].width + 16 > W - 140 and rows[-1]: rows.append([]); rw.append(0)
                rows[-1].append(p); rw[-1] += p[0].width + 16
            bh = 84 * len(rows) + 40; bwid = max(rw) + 60
            band = Image.new('RGBA', (int(bwid), int(bh)), (0, 0, 0, 0)); rr(ImageDraw.Draw(band), (0, 0, band.width - 1, band.height - 1), 30, (12, 12, 22, 190))
            im.alpha_composite(band, (int((W - bwid) / 2), int(330 - 42 - 20 + 6)))
            for r_, row in enumerate(rows):
                x = (W - (rw[r_] - 16)) / 2; y = 330 + r_ * 84
                for ti, pp in row:
                    paste_scaled(im, ti, x + ti.width / 2, y + 14 * (1 - pp), 1, pp); x += ti.width + 16
            return

def frame(n):
    t = n / FPS; i = scene_of(t); lt = t - (T[i]['t0'] - .15)
    im = BG[i].copy(); d = ImageDraw.Draw(im)
    for (x, y, s, sp, ph) in DUST:
        yy = (y - t * sp) % H; a = int(70 + 60 * math.sin(t * 2 + ph)); d.ellipse((x - s, yy - s, x + s, yy + s), fill=(255, 255, 255, max(0, a // 2)))
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sc(i, t, L)
    z = 1 + 0.025 * min(1, lt / max(1, T[i]['dur']))
    if lt < .35 and i > 0:
        q = ease(lt / .35); z *= (1.08 - .08 * q)
        L.putalpha(L.getchannel('A').point(lambda v: int(v * q)))
    if abs(z - 1) > .001:
        L2 = L.resize((int(W * z), int(H * z)), Image.BILINEAR); L = L2.crop((int((L2.width - W) / 2), int((L2.height - H) / 2), int((L2.width - W) / 2) + W, int((L2.height - H) / 2) + H))
    im.alpha_composite(L)
    vg = VIG; im.alpha_composite(vg)
    caption(t, im)
    q = t - (T[-1]['s1'] + .6)
    if q > 0:
        im.alpha_composite(Image.new('RGBA', (W, H), (8, 8, 14, int(255 * ease(q / .4)))))
        paste_scaled(im, text_img('sumiago', font('Black', 150)), W / 2, 880, back(q / .45))
        paste_scaled(im, text_img('RED SOCIAL DE NEGOCIOS', font('Black', 46), pad=14, bg=RED, r=18), W / 2, 1020, back((q - .15) / .45))
    return im.convert('RGB')

yy, xx = np.mgrid[0:H, 0:W]
_r = np.sqrt(((xx - W / 2) / (W * .75)) ** 2 + ((yy - H / 2) / (H * .62)) ** 2)
VIG = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), (np.clip(_r - .7, 0, 1) * 200).clip(0, 90).astype(np.uint8)]), 'RGBA')

if __name__ == '__main__':
    N = int(TOTAL * FPS)
    if len(sys.argv) > 3:
        for s in sys.argv[3].split(','): frame(int(float(s) * FPS)).save(f'prev_{s}.jpg', quality=80)
        sys.exit()
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', OUTV], stdin=subprocess.PIPE)
    for n in range(N): p.stdin.write(frame(n).tobytes())
    p.stdin.close(); p.wait(); print('frames', N, 'dur', TOTAL)
