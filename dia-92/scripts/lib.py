"""Motor común del reel del Día 92 (1080x1920, 30 fps).
Uso:  python render.py test 1.0 5.0 ...   -> test_XX.jpg
      python render.py seg A B out.mp4    -> cuadros [A,B) codificados
"""
import sys, math, random, subprocess, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import timing as T
from timing import FPS

W, H = 1080, 1920
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets') + os.sep
def _fuente():
    for p in (os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fonts', 'Poppins-Bold.ttf'),
              '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf', 'C:/Windows/Fonts/Poppins-Bold.ttf', 'C:/Windows/Fonts/arialbd.ttf'):
        if os.path.isfile(p): return p
    return 'arialbd.ttf'
FB = _fuente()
_fc = {}
def font(s):
    s = int(s)
    if s not in _fc: _fc[s] = ImageFont.truetype(FB, s)
    return _fc[s]
RED = (230, 30, 45); DRED = (120, 10, 15); BLACK = (22, 22, 28); GRAY = (70, 70, 80); LGRAY = (150, 150, 160)
WHITE = (255, 255, 255); YEL = (255, 210, 63); GREEN = (60, 200, 110); GOLD = (240, 190, 40)

def cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def ez(x): x = cl(x); return x * x * (3 - 2 * x)
def eout(x): x = cl(x); return 1 - (1 - x) ** 3
def eback(x):
    x = cl(x); c = 1.9; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def pr(t, t0, d): return cl((t - t0) / d)
def lerp(a, b, k): return a + (b - a) * k
def lerpc(a, b, k): return tuple(int(lerp(x, y, k)) for x, y in zip(a, b))

def vgrad(c0, c1):
    y = np.linspace(0, 1, H)[:, None, None]
    a = (np.array(c0) * (1 - y) + np.array(c1) * y).astype(np.uint8)
    return Image.fromarray(np.repeat(a, W, axis=1)).convert('RGBA')
BG_W = vgrad((255, 255, 255), (236, 236, 241))
BG_G = vgrad((236, 236, 240), (196, 196, 204))

def txt_c(d, cx, y, s, f, fill, stroke=0, sf=WHITE):
    w = d.textlength(s, font=f); d.text((cx - w / 2, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sf)

# ---------- texto revelado desde una máscara ----------
def mask_text(img, s, cx, y, size, col, p, bar=None, pad=26):
    """barra que entra de izquierda a derecha y luego el texto sube desde abajo, recortado por la barra"""
    if p <= 0: return
    f = font(size); d0 = ImageDraw.Draw(img)
    tw = d0.textlength(s, font=f); asc, desc = f.getmetrics(); th = asc + desc
    bw, bh = int(tw + pad * 2), int(th + pad * 0.6)
    x0, y0 = int(cx - bw / 2), int(y)
    if bar:
        kb = eout(p * 1.8)
        lay = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
        ImageDraw.Draw(lay).rounded_rectangle([0, 0, int(bw * kb), bh - 1], 18, fill=bar + (255,))
        img.alpha_composite(lay, (x0, y0))
    kt = eout((p - (0.25 if bar else 0)) / 0.75)
    if kt <= 0: return
    lay = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.text((pad, (1 - kt) * bh * 1.05 + pad * 0.15), s, font=f, fill=col)
    img.alpha_composite(lay, (x0, y0))

def bubble(img, s, cx, cy, p, tail=None, size=54, fill=WHITE, tc=BLACK, edge=BLACK):
    if p <= 0: return
    k = eback(p); f = font(size)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    tw = d.textlength(s, font=f); bw, bh = tw + 80, size + 60
    box = [cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2]
    if tail: d.polygon([(cx - 30, cy + bh / 2 - 6), (cx + 30, cy + bh / 2 - 6), tail], fill=fill, outline=edge)
    d.rounded_rectangle(box, 40, fill=fill, outline=edge, width=6)
    if tail: d.polygon([(cx - 24, cy + bh / 2 - 8), (cx + 24, cy + bh / 2 - 8), (tail[0] * 0.9 + cx * 0.1, tail[1] * 0.9 + (cy + bh / 2) * 0.1)], fill=fill)
    txt_c(d, cx, cy - size * 0.68, s, f, tc)
    if k != 1:
        sw = max(2, int(W * k)); sh = max(2, int(H * k))
        lay = lay.resize((sw, sh), Image.BILINEAR)
        out = Image.new('RGBA', (W, H), (0, 0, 0, 0)); out.alpha_composite(lay, (int(cx - cx * k), int(cy - cy * k))); lay = out
    img.alpha_composite(lay)

def glow(img, cx, cy, r, col, a=120, blur=30):
    r = int(r); s = 2 * r + 4 * blur
    lay = Image.new('RGBA', (s, s), (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse([2 * blur, 2 * blur, 2 * blur + 2 * r, 2 * blur + 2 * r], fill=col + (int(a),))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(blur)), (int(cx - s / 2), int(cy - s / 2)))

# ---------- personajes ----------
def load(n): return Image.open(A + n).convert('RGBA')
MASC = load('mascota-frontal.png'); PULG = load('mascota-pulgar.png')
src = np.array(MASC)
mx0, my0, mx1, my1 = 545, 333, 656, 392
patch = src[my0:my1, mx0:mx1].copy()
diff = np.abs(patch[..., :3].astype(int) - np.array([235, 170, 110])).sum(-1)
mmask = cv2.morphologyEx((diff > 120).astype(np.uint8) * 255, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
patch[..., 3] = np.minimum(patch[..., 3], mmask)
bm = np.zeros(src.shape[:2], np.uint8); bm[my0:my1, mx0:mx1] = cv2.dilate(mmask, np.ones((7, 7), np.uint8))
c2 = src.copy(); inp = cv2.inpaint(cv2.cvtColor(src[..., :3], cv2.COLOR_RGB2BGR), bm, 7, cv2.INPAINT_TELEA)
c2[..., :3] = cv2.cvtColor(inp, cv2.COLOR_BGR2RGB)
CLOSED = Image.fromarray(c2); ImageDraw.Draw(CLOSED).arc([566, 335, 636, 370], 20, 160, fill=(90, 35, 25), width=6)
BLINK = Image.new('RGBA', MASC.size, (0, 0, 0, 0)); d = ImageDraw.Draw(BLINK)
for x0, x1 in ((500, 570), (635, 703)):
    d.rectangle([x0 - 3, 258, x1 + 3, 322], fill=(232, 168, 108, 255)); d.line([(x0, 300), (x1, 300)], fill=(60, 30, 20), width=7)
PATCH = Image.fromarray(patch)

_sc = {}
def sized(im, s, key):
    s = round(s / 0.01) * 0.01; k = (key, s)
    if k not in _sc:
        if len(_sc) > 300: _sc.clear()
        _sc[k] = im.resize((max(2, int(im.width * s)), max(2, int(im.height * s))), Image.LANCZOS)
    return _sc[k]

def masc(f, t, s, talk=True):
    s = round(s / 0.01) * 0.01
    b = sized(CLOSED, s, 'c').copy()
    mo = T.mouth(f) if talk else 0
    if mo > 0.05:
        pt = sized(PATCH, s, 'p'); ph = max(2, int(pt.height * (0.3 + 0.7 * mo)))
        b.alpha_composite(pt.resize((pt.width, ph), Image.LANCZOS), (int(mx0 * s), int(my0 * s)))
    if (t % 3.7) < 0.13: b.alpha_composite(sized(BLINK, s, 'b'))
    return b

def put(img, im, x, y, rot=0, sy=1.0):
    if sy != 1.0: im = im.resize((im.width, max(2, int(im.height * sy))), Image.BILINEAR); y += im.height / sy - im.height
    if rot:
        w0, h0 = im.size; im = im.rotate(rot, expand=True, resample=Image.BICUBIC); x -= (im.width - w0) / 2; y -= (im.height - h0) / 2
    img.alpha_composite(im, (int(x), int(y)))

LOGO = load('logo-color.png')

# ---------- piezas ----------
def cloud(d, cx, cy, s, col):
    for ox, oy, r in ((-110, 20, 80), (0, -20, 110), (110, 20, 85), (-50, 50, 75), (60, 55, 75)):
        d.ellipse([cx + (ox - r) * s, cy + (oy - r) * s, cx + (ox + r) * s, cy + (oy + r) * s], fill=col)

def rain(d, cx, cy, t, s=1.0):
    rnd = random.Random(5)
    for k in range(26):
        x = cx + (rnd.random() - 0.5) * 300 * s; sp = 900 + rnd.random() * 300; ph = rnd.random()
        y = cy + 60 * s + ((t * sp + ph * 500) % (420 * s))
        d.line([(x, y), (x - 6, y + 34 * s)], fill=(110, 140, 190), width=5)

def door(img, x, y, w, h, op, t):
    """op 0 = cerrada, 1 = abierta con luz"""
    d = ImageDraw.Draw(img)
    d.rectangle([x - 16, y - 16, x + w + 16, y + h], fill=(90, 60, 40))
    if op > 0.02:
        glow(img, x + w / 2, y + h / 2, w * 0.7, (255, 225, 140), 170 * op, 40); d = ImageDraw.Draw(img)
        d.rectangle([x, y, x + w, y + h], fill=lerpc((60, 50, 40), (255, 244, 205), op))
    else: d.rectangle([x, y, x + w, y + h], fill=(60, 50, 40))
    dw = w * (1 - 0.82 * op)
    d.polygon([(x, y), (x + dw, y + 18 * op), (x + dw, y + h - 18 * op), (x, y + h)], fill=(150, 100, 60), outline=(100, 65, 40))
    d.ellipse([x + dw - 34, y + h / 2 - 12, x + dw - 10, y + h / 2 + 12], fill=GOLD)

def phone(d, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], 50, fill=BLACK, outline=(140, 140, 150), width=8)
    d.rounded_rectangle([x + 18, y + 40, x + w - 18, y + h - 40], 30, fill=(246, 246, 249))
    return (x + 18, y + 40, x + w - 18, y + h - 40)

def gear(d, cx, cy, r, teeth, ang, col, th=1.0, hole=(255, 255, 255)):
    n = teeth * 2; pts = []
    for k in range(n * 4):
        a = ang + 2 * math.pi * k / (n * 4); seg = (k // 2) % 4
        rr = r + (r * 0.18 * th if seg in (0, 1) and (k // 4) % 2 == 0 else 0)
        pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
    d.polygon(pts, fill=col); d.ellipse([cx - r * 0.35, cy - r * 0.35, cx + r * 0.35, cy + r * 0.35], fill=hole)

def wheel(d, cx, cy, r, ang, k_coin=0.0):
    tire = lerpc(RED, GOLD, k_coin); rim = lerpc(WHITE, (255, 225, 120), k_coin)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=lerpc(BLACK, (200, 150, 30), k_coin))
    d.ellipse([cx - r * 0.86, cy - r * 0.86, cx + r * 0.86, cy + r * 0.86], fill=tire)
    d.ellipse([cx - r * 0.68, cy - r * 0.68, cx + r * 0.68, cy + r * 0.68], fill=rim)
    sk = 1 - k_coin
    if sk > 0.05:
        for j in range(6):
            a = ang + j * math.pi / 3
            d.line([(cx, cy), (cx + math.cos(a) * r * 0.66, cy + math.sin(a) * r * 0.66)], fill=lerpc(rim, GRAY, sk), width=max(1, int(12 * sk)))
        d.ellipse([cx - r * 0.18, cy - r * 0.18, cx + r * 0.18, cy + r * 0.18], fill=lerpc(rim, RED, sk))
    if k_coin > 0.5: txt_c(d, cx, cy - r * 0.62, '$', font(r * 0.95), lerpc(rim, (160, 105, 10), (k_coin - 0.5) * 2))

def coin(d, x, y, r=40, sx=1.0):
    w = max(3, r * abs(sx))
    d.ellipse([x - w, y - r, x + w, y + r], fill=GOLD, outline=(190, 140, 20), width=5)
    if abs(sx) > 0.4: txt_c(d, x, y - r * 0.78, '$', font(r * 1.2), (150, 100, 10))

CONF = [(random.Random(k).uniform(-900, 900), random.Random(k + 99).uniform(-1500, -500), [RED, YEL, BLACK, (255, 255, 255), GREEN][k % 5], random.Random(k + 7).uniform(-12, 12)) for k in range(60)]
def confetti(d, ox, oy, dt):
    if dt < 0 or dt > 2.6: return
    for vx, vy, c, rs in CONF:
        x = ox + vx * dt; y = oy + vy * dt + 1300 * dt * dt
        if y > H + 30: continue
        a = rs * dt; s = 14
        pts = [(x + math.cos(a + q) * s * (1 if j % 2 else 0.5), y + math.sin(a + q) * s * (1 if j % 2 else 0.5)) for j, q in enumerate((0, 1.57, 3.14, 4.71))]
        d.polygon(pts, fill=c)

def chip(img, s, cx, cy, p, col=BLACK, tc=WHITE, size=56, edge=RED):
    if p <= 0: return
    d = ImageDraw.Draw(img); f = font(size); tw = d.textlength(s, font=f)
    x = cx + (1 - eout(p)) * 900
    d.rounded_rectangle([x - tw / 2 - 40, cy - size / 2 - 26, x + tw / 2 + 40, cy + size / 2 + 34], 36, fill=col, outline=edge, width=6)
    txt_c(d, x, cy - size / 2 - 6, s, f, tc)

def stamp(img, s, cx, cy, p, rot=-12, col=RED, size=110):
    if p <= 0: return
    k = lerp(2.4, 1.0, eout(p / 0.5)); a = int(255 * cl(p / 0.2))
    f = font(size); tw = ImageDraw.Draw(img).textlength(s, font=f)
    lay = Image.new('RGBA', (int(tw + 120), size + 110), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([8, 8, lay.width - 8, lay.height - 8], 26, outline=col + (a,), width=14)
    d.text((60, 30), s, font=f, fill=col + (a,))
    lay = lay.rotate(rot, expand=True, resample=Image.BICUBIC)
    lay = lay.resize((int(lay.width * k), int(lay.height * k)), Image.BILINEAR)
    img.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))

# rayos de sol (prerender)
RAYS = Image.new('RGBA', (1500, 1500), (0, 0, 0, 0)); d = ImageDraw.Draw(RAYS)
for k in range(16):
    a0 = 2 * math.pi * k / 16; a1 = a0 + 0.12
    d.polygon([(750, 750), (750 + math.cos(a0) * 750, 750 + math.sin(a0) * 750), (750 + math.cos(a1) * 750, 750 + math.sin(a1) * 750)], fill=(255, 210, 63, 70))
RAYS = RAYS.filter(ImageFilter.GaussianBlur(4))

def caption(img, t):
    d = ImageDraw.Draw(img)
    for ch in T.chunks:
        if ch[0][0] <= t < ch[-1][1] + 0.05 or (ch is T.chunks[-1] and t >= ch[0][0]):
            line = ' '.join(w[2] for w in ch); ff = font(62); tw = d.textlength(line, font=ff)
            if tw > W - 110: ff = font(62 * (W - 110) / tw); tw = d.textlength(line, font=ff)
            x = (W - tw) / 2
            for (a, b, w, _) in ch:
                d.text((x, 232), w, font=ff, fill=RED if a <= t < b + 0.02 else (25, 25, 30), stroke_width=6, stroke_fill=WHITE)
                x += d.textlength(w + ' ', font=ff)
            return

