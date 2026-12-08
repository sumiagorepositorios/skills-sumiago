import sys, os, json, math, random, subprocess, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

AUD = sys.argv[1] if len(sys.argv) > 1 else '.'          # carpeta con l1..l7.mp3
OUTV = sys.argv[2] if len(sys.argv) > 2 else 'movil-silent.mp4'
W, H, FPS = 1080, 1920, 30
RED = (225, 20, 27); DRED = (120, 6, 12); WHITE = (255, 255, 255); GRAY = (150, 150, 158); INK = (18, 18, 22)
F = '/usr/share/fonts/opentype/inter/InterDisplay-%s.otf'
_fc = {}
def font(w, s):
    k = (w, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(F % w, s)
    return _fc[k]

SPK = {'karla-sumiago': 'Karla Sumiago', 'locutor-sumiago': 'Locutor Sumiago', 'amanda-sensual': 'Amanda Sensual', 'sumiaga-cruela': 'Sumiaga Cruela'}
LINEAS = [
    ('karla-sumiago', 'Muchos me preguntan por la voz de mis videos.'),
    ('locutor-sumiago', 'Son los personajes de la biblioteca de Voces IA de Sumiago.com'),
    ('amanda-sensual', 'Y tu propia voz la puedes clonar. Se llama Voces IA.'),
    ('sumiaga-cruela', 'Si te gusta este tipo de contenido... ¡sígueme!'),
    ('locutor-sumiago', 'Nuestra red social de negocios, Sumiago, te enseña cómo hacer tareas diarias para que tengas resultados de ingresos, colocando tu sistema en semiautomático.'),
    ('karla-sumiago', 'dándote los videos listos: con el tema, el guion, la música y los efectos.'),
    ('sumiaga-cruela', 'Si deseas saber más de nuestra red social, comenta SUMIAGO o ve al enlace de mi perfil.'),
]
KEY = {'voz', 'videos', 'personajes', 'biblioteca', 'voces', 'ia', 'sumiago.com', 'propia', 'clonar', 'sígueme', 'negocios', 'sumiago',
       'tareas', 'diarias', 'ingresos', 'semiautomático', 'listos', 'tema', 'guion', 'música', 'efectos', 'enlace', 'perfil', 'contenido'}

# ---------- audio: tiempos y envolvente ----------
def wav(path):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'])
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

GAP, START = 0.38, 0.45
T = []; t = START; ENV = {}
for i in range(len(LINEAS)):
    a = wav(f'{AUD}/l{i+1}.wav'); d = len(a) / 16000
    hop = 16000 // FPS
    rms = np.array([np.sqrt(np.mean(a[j:j+hop] ** 2)) for j in range(0, len(a) - hop, hop)] or [0])
    act = np.where(rms > max(0.01, rms.max() * 0.12))[0]
    s0 = act[0] / FPS if len(act) else 0; s1 = (act[-1] + 1) / FPS if len(act) else d
    rmsn = np.clip(rms / (np.percentile(rms, 95) + 1e-6), 0, 1.2)
    T.append({'t0': t, 'dur': d, 's0': t + s0, 's1': t + s1, 'rms': rmsn})
    t += d + GAP
TOTAL = t + 1.6
json.dump([{k: v for k, v in x.items() if k != 'rms'} for x in T], open('tiempos.json', 'w'))

def peso(w):
    p = len(w) + 1.5
    if w.endswith('...'): p += 7
    elif w[-1] in ',:': p += 4
    elif w[-1] in '.!': p += 5
    return p

WORDS = []   # (linea, idx, palabra, t_ini)
for i, (spk, txt) in enumerate(LINEAS):
    ws = txt.split(); ps = [peso(w) for w in ws]; tot = sum(ps); acc = 0
    s0, s1 = T[i]['s0'], T[i]['s1']
    for j, w in enumerate(ws):
        WORDS.append((i, j, w, s0 + (s1 - s0) * acc / tot)); acc += ps[j]

def chunks(i):
    ws = [w for w in WORDS if w[0] == i]; out = []; cur = []
    for w in ws:
        cur.append(w)
        if len(cur) >= 4 or w[2][-1] in '.,:!' or w[2].endswith('...'):
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out
CH = [chunks(i) for i in range(len(LINEAS))]

def word_t(i, word):
    for w in WORDS:
        if w[0] == i and w[2].lower().strip('.,:!¡¿?').startswith(word): return w[3]
    return T[i]['s0']

# ---------- utilidades de dibujo ----------
def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def back(x):
    x = max(0, min(1, x)); c = 1.70158
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def rr(d, box, r, fill, outline=None, width=0): d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)

def layer(): return Image.new('RGBA', (W, H), (0, 0, 0, 0))

def paste_scaled(base, im, cx, cy, s, alpha=1.0):
    if s <= 0.01 or alpha <= 0.01: return
    w, h = max(1, int(im.width * s)), max(1, int(im.height * s))
    im2 = im.resize((w, h), Image.LANCZOS)
    if alpha < 1:
        a = im2.getchannel('A').point(lambda v: int(v * alpha)); im2.putalpha(a)
    base.alpha_composite(im2, (int(cx - w / 2), int(cy - h / 2)))

def text_img(txt, f, fill=WHITE, pad=0, bg=None, r=22, stroke=0):
    b = f.getbbox(txt); tw, th = b[2] - b[0], b[3] - b[1]
    im = Image.new('RGBA', (tw + pad * 2 + 4, th + pad * 2 + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if bg: rr(d, (0, 0, im.width - 1, im.height - 1), r, bg)
    d.text((pad - b[0] + 2, pad - b[1] + 2), txt, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))
    return im

def circ_avatar(slug, size, ring=RED):
    a = Image.open(f'{slug}.png').convert('RGBA').resize((size, size), Image.LANCZOS)
    m = Image.new('L', (size, size), 0); ImageDraw.Draw(m).ellipse((0, 0, size - 1, size - 1), fill=255)
    out = Image.new('RGBA', (size + 16, size + 16), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
    d.ellipse((0, 0, size + 15, size + 15), fill=WHITE)
    a.putalpha(Image.fromarray(np.minimum(np.array(a.getchannel('A')), np.array(m))))
    out.alpha_composite(a, (8, 8)); return out
AV = {s: circ_avatar(s, 300) for s in SPK}
AVS = {s: circ_avatar(s, 170) for s in SPK}

# ---------- fondos por escena ----------
PAL = [((30, 4, 8), (8, 8, 10), (225, 20, 27)),      # 1 rojo oscuro
       ((150, 10, 18), (40, 2, 6), (255, 80, 80)),    # 2 rojo intenso
       ((70, 8, 40), (14, 4, 12), (230, 60, 120)),    # 3 vino
       ((10, 10, 12), (0, 0, 0), (225, 20, 27)),      # 4 negro
       ((60, 60, 68), (16, 16, 20), (200, 200, 210)), # 5 gris
       ((110, 8, 14), (16, 4, 6), (255, 160, 60)),    # 6 rojo/ámbar
       ((20, 20, 24), (90, 6, 12), (225, 20, 27))]    # 7 negro→rojo
def make_bg(top, bot, glow, seed):
    y = np.linspace(0, 1, H + 200)[:, None, None]
    g = np.array(top)[None, None] * (1 - y) + np.array(bot)[None, None] * y
    g = np.repeat(g, W + 200, axis=1)
    yy, xx = np.mgrid[0:H + 200, 0:W + 200]
    r = np.sqrt(((xx - (W + 200) / 2) / 700) ** 2 + ((yy - 700) / 900) ** 2)
    g += np.array(glow)[None, None] * np.clip(1 - r, 0, 1)[..., None] ** 2 * 0.45
    im = Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)).convert('RGBA')
    beams = layer().resize((W + 200, H + 200)); d = ImageDraw.Draw(beams); rnd = random.Random(seed)
    for k in range(5):
        x = rnd.randint(0, W + 200); s = rnd.randint(60, 160)
        d.polygon([(x - s / 2, 0), (x + s / 2, 0), (x + s * 2.2 + rnd.randint(-300, 300), H + 200), (x - s * 2.2 + rnd.randint(-300, 300), H + 200)], fill=(255, 255, 255, 14))
    im.alpha_composite(beams.filter(ImageFilter.GaussianBlur(30)))
    gd = ImageDraw.Draw(im)
    for yy2 in range(H - 260, H + 200, 46): gd.line([(0, yy2), (W + 200, yy2)], fill=(255, 255, 255, 10))
    return im
BG = [make_bg(*p, i) for i, p in enumerate(PAL)]
rnd = random.Random(7)
PART = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1.5, 4), rnd.uniform(8, 30), rnd.uniform(0, 6.28)) for _ in range(70)]

# ---------- iconos ----------
def ic_mic(d, cx, cy, s, col=WHITE):
    rr(d, (cx - 38 * s, cy - 95 * s, cx + 38 * s, cy + 25 * s), int(38 * s), col)
    d.arc((cx - 62 * s, cy - 45 * s, cx + 62 * s, cy + 65 * s), 0, 180, fill=col, width=int(10 * s))
    d.line([(cx, cy + 65 * s), (cx, cy + 105 * s)], fill=col, width=int(10 * s))
    d.line([(cx - 40 * s, cy + 105 * s), (cx + 40 * s, cy + 105 * s)], fill=col, width=int(10 * s))
def ic_check(d, cx, cy, s, col=WHITE):
    d.line([(cx - 22 * s, cy), (cx - 6 * s, cy + 16 * s), (cx + 24 * s, cy - 18 * s)], fill=col, width=int(9 * s), joint='curve')
def ic_note(d, cx, cy, s, col):
    d.ellipse((cx - 40 * s, cy + 20 * s, cx - 4 * s, cy + 50 * s), fill=col); d.ellipse((cx + 20 * s, cy + 6 * s, cx + 56 * s, cy + 36 * s), fill=col)
    d.line([(cx - 6 * s, cy + 35 * s), (cx - 6 * s, cy - 45 * s)], fill=col, width=int(9 * s)); d.line([(cx + 54 * s, cy + 21 * s), (cx + 54 * s, cy - 59 * s)], fill=col, width=int(9 * s))
    d.polygon([(cx - 10 * s, cy - 50 * s), (cx + 58 * s, cy - 64 * s), (cx + 58 * s, cy - 44 * s), (cx - 10 * s, cy - 30 * s)], fill=col)
def ic_doc(d, cx, cy, s, col):
    rr(d, (cx - 42 * s, cy - 55 * s, cx + 42 * s, cy + 55 * s), int(10 * s), None, col, int(8 * s))
    for k in range(4): d.line([(cx - 25 * s, cy - 28 * s + k * 20 * s), (cx + (25 - 15 * (k == 3)) * s, cy - 28 * s + k * 20 * s)], fill=col, width=int(7 * s))
def ic_spark(d, cx, cy, s, col):
    for r_, w_ in ((58, 0.22), (30, 0.18)):
        pts = []
        for k in range(8):
            ang = k * math.pi / 4; rad = r_ * s if k % 2 == 0 else r_ * s * w_
            pts.append((cx + math.cos(ang) * rad, cy + math.sin(ang) * rad))
        d.polygon(pts, fill=col); cx += 40 * s; cy -= 40 * s
def ic_bulb(d, cx, cy, s, col):
    d.ellipse((cx - 40 * s, cy - 60 * s, cx + 40 * s, cy + 20 * s), fill=col)
    rr(d, (cx - 20 * s, cy + 10 * s, cx + 20 * s, cy + 50 * s), int(6 * s), col)
    d.line([(cx - 22 * s, cy + 30 * s), (cx + 22 * s, cy + 30 * s)], fill=WHITE, width=int(5 * s))

def wave(d, cx, cy, wdt, hgt, n, t, amp, col, seed=0):
    bw = wdt / n
    for k in range(n):
        v = 0.25 + 0.75 * abs(math.sin(t * 7 + k * 0.7 + seed)) * (0.5 + 0.5 * math.sin(k * 0.37 + t * 3))
        v *= (0.35 + 0.65 * amp) * (1 - abs(k - n / 2) / (n / 2) * 0.6)
        x = cx - wdt / 2 + k * bw + bw / 2; hh = max(6, hgt * v)
        rr(d, (x - bw * 0.3, cy - hh / 2, x + bw * 0.3, cy + hh / 2), int(bw * 0.3), col)

# ---------- escenas ----------
def env_at(i, t):
    x = T[i]; k = int((t - x['t0']) * FPS)
    return float(x['rms'][k]) if 0 <= k < len(x['rms']) else 0.0

def scene_of(t):
    for i in range(len(T) - 1, -1, -1):
        if t >= T[i]['t0'] - 0.2: return i
    return 0

def bubble(txt, f=None):
    f = f or font('Bold', 46)
    return text_img(txt, f, fill=INK, pad=30, bg=(255, 255, 255, 245), r=34)
QB = [bubble('¿Qué voz usas?'), bubble('¿Cómo pones esa voz?'), bubble('¿Dónde la consigo?')]

def card(slug, name):
    c = Image.new('RGBA', (400, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    rr(d, (0, 0, 399, 419), 40, (255, 255, 255, 240))
    a = AVS[slug]; c.alpha_composite(a, ((400 - a.width) // 2, 40))
    f = font('ExtraBold', 38); n1, n2 = name.split(' ', 1)
    for k, s in enumerate((n1, n2)):
        b = f.getbbox(s); d.text(((400 - (b[2] - b[0])) / 2, 255 + k * 50), s, font=f, fill=RED if k else INK)
    return c
CARDS = [card(s, SPK[s]) for s in ('locutor-sumiago', 'sumiaga-cruela', 'amanda-sensual', 'karla-sumiago')]

def tile(lbl, icon, col):
    c = Image.new('RGBA', (420, 380), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    rr(d, (0, 0, 419, 379), 44, (255, 255, 255, 245))
    d.ellipse((130, 40, 290, 200), fill=col)
    icon(d, 210, 125, 1.0, WHITE)
    f = font('Black', 54); b = f.getbbox(lbl); d.text(((420 - (b[2] - b[0])) / 2, 250), lbl, font=f, fill=INK)
    return c
TILES = [tile('TEMA', ic_bulb, (255, 150, 30)), tile('GUION', ic_doc, RED), tile('MÚSICA', ic_note, (120, 60, 200)), tile('EFECTOS', ic_spark, (20, 150, 230))]

def draw_scene(i, t, im):
    d = ImageDraw.Draw(im); lt = t - T[i]['t0']; amp = env_at(i, t)
    if i == 0:
        pos = [(330, 640), (700, 820), (360, 1000)]
        for k, b in enumerate(QB):
            p = back((lt - 0.15 - k * 0.45) / 0.35); fl = math.sin(t * 2 + k) * 10
            paste_scaled(im, b, pos[k][0], pos[k][1] + fl, p)
        wave(d, W / 2, 1180, 700, 140, 30, t, amp, (255, 255, 255, 200))
    elif i == 1:
        f = font('Black', 72); ti = text_img('BIBLIOTECA', f); ti2 = text_img('DE VOCES IA', f, fill=WHITE, pad=16, bg=RED, r=18)
        p = ease(lt / 0.4); paste_scaled(im, ti, W / 2, 560 - 40 * (1 - p), 1, p); paste_scaled(im, ti2, W / 2, 660, back((lt - 0.2) / 0.4))
        pos = [(300, 900), (780, 900), (300, 1250), (780, 1250)]
        for k, c in enumerate(CARDS):
            p = back((lt - 0.4 - k * 0.32) / 0.4); fl = math.sin(t * 2.4 + k * 1.3) * 8
            paste_scaled(im, c, pos[k][0], pos[k][1] + fl, p * 0.82)
        ts = word_t(1, 'sumiago')
        if t > ts - 0.1:
            pill = text_img('sumiago.com', font('Black', 50), fill=WHITE, pad=20, bg=INK, r=34)
            paste_scaled(im, pill, W / 2, 455, back((t - ts + 0.1) / 0.35))
    elif i == 2:
        tc = word_t(2, 'se') if True else 0
        tse = [w[3] for w in WORDS if w[0] == 2 and w[2] == 'Se'][0]
        if t < tse - 0.15:
            p = back(lt / 0.4)
            ic = layer(); dd = ImageDraw.Draw(ic)
            dd.ellipse((W / 2 - 330 - 120, 850 - 120, W / 2 - 330 + 120, 850 + 120), fill=(255, 255, 255, 40))
            ic_mic(dd, W / 2 - 330, 840, 1.15)
            ax = W / 2 - 150; dd.polygon([(ax, 830), (ax + 90, 830), (ax + 90, 805), (ax + 140, 850), (ax + 90, 895), (ax + 90, 870), (ax, 870)], fill=(255, 255, 255, 230))
            wave(dd, W / 2 + 230, 850, 360, 220, 18, t, max(amp, .4), (110, 255, 160, 255))
            im.alpha_composite(ic.resize((int(W * p), int(H * p))) if False else ic)
            chip = text_img('TU PROPIA VOZ', font('Black', 60), fill=WHITE, pad=24, bg=RED, r=30)
            paste_scaled(im, chip, W / 2, 1100, back((t - word_t(2, 'propia') + .05) / .35))
            chip2 = text_img('CLÓNALA', font('Black', 84), fill=INK, pad=26, bg=WHITE, r=30)
            paste_scaled(im, chip2, W / 2, 1270, back((t - word_t(2, 'clonar') + .05) / .35))
        else:
            q = t - tse + 0.15
            c = Image.new('RGBA', (820, 600), (0, 0, 0, 0)); dd = ImageDraw.Draw(c)
            rr(dd, (0, 0, 819, 599), 60, (255, 255, 255, 245))
            ic_mic(dd, 410, 190, 1.0, RED)
            f = font('Black', 120); b = f.getbbox('VOCES IA'); dd.text(((820 - b[2] + b[0]) / 2, 330), 'VOCES IA', font=f, fill=INK)
            f2 = font('Bold', 44); s = 'en Sumiago.com'; b = f2.getbbox(s); dd.text(((820 - b[2] + b[0]) / 2, 490), s, font=f2, fill=RED)
            paste_scaled(im, c, W / 2, 960 + math.sin(t * 2) * 8, back(q / 0.45) * (1 + 0.03 * amp))
    elif i == 3:
        ts = word_t(3, 'sígueme') if False else [w[3] for w in WORDS if w[0] == 3 and 'sígueme' in w[2]][0]
        c = Image.new('RGBA', (840, 420), (0, 0, 0, 0)); dd = ImageDraw.Draw(c)
        rr(dd, (0, 0, 839, 419), 50, (28, 28, 32, 240), (255, 255, 255, 40), 3)
        c.alpha_composite(AVS['sumiaga-cruela'], (40, 40))
        dd.text((250, 70), 'Sumiago', font=font('Black', 64), fill=WHITE)
        dd.text((250, 150), '@sumiago', font=font('Bold', 40), fill=GRAY)
        on = t > ts
        rr(dd, (60, 280, 780, 380), 50, (70, 70, 76) if on else RED)
        lbl = '✓ SIGUIENDO' if False else ('SIGUIENDO' if on else '+ SEGUIR')
        f = font('Black', 54); b = f.getbbox(lbl); dd.text((420 - (b[2] - b[0]) / 2, 300), lbl, font=f, fill=WHITE)
        paste_scaled(im, c, W / 2, 900, back(lt / 0.45))
        # dedo / toque
        if ts - 0.6 < t < ts + 0.6:
            q = (t - ts + 0.6) / 1.2; rr_ = 30 + 120 * max(0, (t - ts) / 0.6)
            d.ellipse((W / 2 - rr_, 1020 - rr_, W / 2 + rr_, 1020 + rr_), outline=(255, 255, 255, int(255 * max(0, 1 - max(0, t - ts) / 0.6))), width=8)
            d.ellipse((W / 2 - 30, 1020 - 30, W / 2 + 30, 1020 + 30), fill=(255, 255, 255, 200))
        if t > ts:
            for k in range(9):
                q = (t - ts - k * 0.12)
                if 0 < q < 1.6:
                    x = W / 2 + math.sin(k * 2.1) * 300 + math.sin(q * 5 + k) * 30; y = 1100 - q * 520
                    s = 34 + (k % 3) * 10; a = int(255 * (1 - q / 1.6))
                    d.ellipse((x - s, y - s, x, y), fill=RED + (a,)); d.ellipse((x, y - s, x + s, y), fill=RED + (a,))
                    d.polygon([(x - s, y - s / 2), (x + s, y - s / 2), (x, y + s * 0.9)], fill=RED + (a,))
    elif i == 4:
        tt = word_t(4, 'tareas'); ti = word_t(4, 'ingresos'); tsa = word_t(4, 'semiautom')
        if t < tt - 0.2:     # red social de negocios
            q = lt
            hd = text_img('RED SOCIAL', font('Black', 84)); hd2 = text_img('DE NEGOCIOS', font('Black', 84), pad=14, bg=RED, r=18)
            paste_scaled(im, hd, W / 2, 560, back(q / .4)); paste_scaled(im, hd2, W / 2, 670, back((q - .15) / .4))
            nodes = [(W / 2, 1000)] + [(W / 2 + math.cos(k * 1.047 + t * .3) * 300, 1000 + math.sin(k * 1.047 + t * .3) * 260) for k in range(6)]
            for k, n in enumerate(nodes[1:]):
                p = ease((q - .3 - k * .1) / .3)
                if p > 0: d.line([nodes[0], (nodes[0][0] + (n[0] - nodes[0][0]) * p, nodes[0][1] + (n[1] - nodes[0][1]) * p)], fill=(255, 255, 255, 120), width=6)
            for k, n in enumerate(nodes[1:]):
                p = back((q - .5 - k * .1) / .3)
                if p > 0:
                    s = 60 * p; d.ellipse((n[0] - s, n[1] - s, n[0] + s, n[1] + s), fill=WHITE)
                    d.ellipse((n[0] - s * .35, n[1] - s * .6, n[0] + s * .35, n[1] + s * .1), fill=GRAY); d.pieslice((n[0] - s * .65, n[1] + s * .05, n[0] + s * .65, n[1] + s * 1.2), 180, 360, fill=GRAY)
            s = 95 * back(q / .4); d.ellipse((W / 2 - s, 1000 - s, W / 2 + s, 1000 + s), fill=RED)
            if s > 5:
                f = font('Black', int(110 * s / 95) or 1); b = f.getbbox('S'); d.text((W / 2 - (b[2] + b[0]) / 2, 1000 - (b[3] + b[1]) / 2), 'S', font=f, fill=WHITE)
        elif t < ti - 0.2:   # tareas diarias
            q = t - tt + 0.2
            hd = text_img('TAREAS DIARIAS', font('Black', 82), pad=18, bg=RED, r=20); paste_scaled(im, hd, W / 2, 560, back(q / .4))
            for k in range(4):
                p = back((q - .2 - k * .22) / .35)
                c = Image.new('RGBA', (780, 150), (0, 0, 0, 0)); dd = ImageDraw.Draw(c)
                rr(dd, (0, 0, 779, 149), 34, (255, 255, 255, 240))
                done = q > .5 + k * .3
                dd.ellipse((30, 30, 120, 120), fill=(40, 180, 90) if done else (220, 220, 226))
                if done: ic_check(dd, 75, 75, 1.1)
                dd.text((150, 42), f'Día {k + 1}', font=font('Black', 56), fill=INK)
                dd.text((420, 55), ['Video del día', 'Publica', 'Comparte', 'Responde'][k], font=font('Bold', 44), fill=GRAY)
                paste_scaled(im, c, W / 2, 780 + k * 175, p)
        elif t < tsa - 0.25:  # ingresos
            q = t - ti + 0.2
            hd = text_img('RESULTADOS', font('Black', 84)); hd2 = text_img('DE INGRESOS', font('Black', 84), pad=14, bg=(40, 180, 90), r=18)
            paste_scaled(im, hd, W / 2, 560, back(q / .4)); paste_scaled(im, hd2, W / 2, 670, back((q - .15) / .4))
            base = 1380
            for k in range(6):
                hh = (120 + k * 85) * ease((q - .2 - k * .08) / .45); x = 200 + k * 140
                rr(d, (x, base - hh, x + 100, base), 18, (255, 255, 255, 235) if k < 5 else (40, 220, 110, 255))
            p = ease((q - .5) / .6)
            d.line([(250, 1180), (250 + 700 * p, 1180 - 420 * p)], fill=(40, 220, 110), width=14)
            if p > .02:
                x2, y2 = 250 + 700 * p, 1180 - 420 * p
                d.polygon([(x2 + 30, y2 - 18), (x2 - 30, y2 - 10), (x2 + 5, y2 + 40)], fill=(40, 220, 110))
        else:  # semiautomático
            q = t - tsa + 0.25
            hd = text_img('TU SISTEMA EN', font('Black', 72)); paste_scaled(im, hd, W / 2, 620, back(q / .4))
            hd2 = text_img('SEMIAUTOMÁTICO', font('Black', 92), pad=16, bg=RED, r=20); paste_scaled(im, hd2, W / 2, 740, back((q - .15) / .4))
            on = ease((q - .45) / .3)
            cx, cy = W / 2, 1060
            col = tuple(int(90 + (c - 90) * on) for c in (40, 200, 100))
            rr(d, (cx - 200, cy - 100, cx + 200, cy + 100), 100, col)
            kx = cx - 100 + 200 * on; d.ellipse((kx - 82, cy - 82, kx + 82, cy + 82), fill=WHITE)
            lb = text_img('ACTIVADO' if on > .5 else 'APAGADO', font('Black', 56), fill=WHITE); paste_scaled(im, lb, cx, cy + 170, 1)
    elif i == 5:
        hd = text_img('VIDEOS LISTOS', font('Black', 86), pad=18, bg=RED, r=20); paste_scaled(im, hd, W / 2, 560, back(lt / .4))
        keys = ['tema', 'guion', 'música', 'efectos']; pos = [(300, 860), (780, 860), (300, 1220), (780, 1220)]
        for k, tl in enumerate(TILES):
            tk = word_t(5, keys[k]); p = back((t - tk + 0.12) / .35)
            fl = math.sin(t * 2.6 + k) * 8
            paste_scaled(im, tl, pos[k][0], pos[k][1] + fl, p * 0.88)
    elif i == 6:
        tc = word_t(6, 'comenta'); te = word_t(6, 'enlace')
        # burbuja de comentario
        p = back((t - tc + .2) / .4)
        c = Image.new('RGBA', (840, 300), (0, 0, 0, 0)); dd = ImageDraw.Draw(c)
        rr(dd, (0, 0, 839, 250), 50, (255, 255, 255, 245)); dd.polygon([(120, 240), (220, 240), (110, 300)], fill=(255, 255, 255, 245))
        dd.text((50, 40), 'Comenta:', font=font('Bold', 44), fill=GRAY)
        n = int(max(0, min(7, (t - tc - 0.1) / 0.09))); txt = 'SUMIAGO'[:n] + ('|' if int(t * 3) % 2 and n < 7 else '')
        dd.text((50, 100), txt, font=font('Black', 110), fill=RED)
        if t < tc - 0.2:
            hd = text_img('¿QUIERES', font('Black', 96)); hd2 = text_img('SABER MÁS?', font('Black', 96), pad=16, bg=RED, r=20)
            paste_scaled(im, hd, W / 2, 800, back(lt / .4)); paste_scaled(im, hd2, W / 2, 930, back((lt - .15) / .4))
        else:
            paste_scaled(im, c, W / 2, 820, p)
        if t > te - 0.15:
            q = t - te + 0.15; pul = 1 + 0.05 * math.sin(t * 8)
            pill = text_img('ENLACE EN MI PERFIL', font('Black', 70), fill=WHITE, pad=30, bg=RED, r=48)
            paste_scaled(im, pill, W / 2, 1180, back(q / .4) * pul)
            ay = 1300 + math.sin(t * 6) * 14
            d.polygon([(W / 2 - 40, ay), (W / 2 + 40, ay), (W / 2, ay + 50)], fill=WHITE)

def draw_caption(t, im):
    i = scene_of(t)
    if t > T[-1]['s1'] + 0.6: return
    for ch in CH[i]:
        nxt = ch[-1][3]
        if t >= ch[0][3] - 0.05 and (ch is CH[i][-1] or t < CH[i][CH[i].index(ch) + 1][0][3] - 0.05):
            vis = [w for w in ch if t >= w[3] - 0.04]
            f = font('ExtraBold', 70); parts = []; x = 0
            for w in vis:
                k = w[2].lower().strip('.,:!¡¿?')
                hl = k in KEY or k.rstrip('.') in KEY
                ti = text_img(w[2], f, fill=WHITE, pad=12 if hl else 0, bg=RED if hl else None, r=14, stroke=0 if hl else 2)
                pp = ease((t - w[3] + 0.04) / 0.12)
                parts.append((ti, pp, hl))
            # salto de línea si excede
            rows = [[]]; rw = [0]
            for p in parts:
                if rw[-1] + p[0].width + 18 > W - 120 and rows[-1]: rows.append([]); rw.append(0)
                rows[-1].append(p); rw[-1] += p[0].width + 18
            for r_, row in enumerate(rows):
                x = (W - (rw[r_] - 18)) / 2; y = 300 + r_ * 100
                for ti, pp, hl in row:
                    paste_scaled(im, ti, x + ti.width / 2, y + 20 * (1 - pp), 0.85 + 0.15 * pp, pp)
                    x += ti.width + 18
            return

CHIP = text_img('SUMIAGO · VOCES IA', font('Black', 34), fill=WHITE, pad=18, bg=(225, 20, 27, 230), r=28)

def draw_speaker(t, im):
    i = scene_of(t); spk = LINEAS[i][0]; amp = env_at(i, t); lt = t - T[i]['t0'] + 0.2
    d = ImageDraw.Draw(im); cx, cy = W / 2, 1640
    p = back(lt / 0.35)
    for k in range(3):
        r_ = 165 + k * 22 + amp * 40 * (k + 1) / 3
        d.ellipse((cx - r_, cy - r_, cx + r_, cy + r_), outline=(255, 255, 255, int(120 * amp / (k + 1))), width=5)
    paste_scaled(im, AV[spk], cx, cy - amp * 10, 0.9 * p * (1 + 0.05 * amp))
    nm = text_img(SPK[spk], font('Black', 40), fill=INK, pad=16, bg=WHITE, r=26)
    paste_scaled(im, nm, cx, cy + 175, p)
    wave(d, cx - 330, cy, 180, 90, 9, t, amp, (255, 255, 255, 220), 1)
    wave(d, cx + 330, cy, 180, 90, 9, t, amp, (255, 255, 255, 220), 2)

def end_card(t, im):
    q = t - (T[-1]['s1'] + 0.6)
    if q <= 0: return
    ov = Image.new('RGBA', (W, H), (10, 10, 12, int(255 * ease(q / .4)))); im.alpha_composite(ov)
    lg = text_img('sumiago', font('Black', 160), fill=WHITE); paste_scaled(im, lg, W / 2, 860, back(q / .45))
    s2 = text_img('RED SOCIAL DE NEGOCIOS', font('Black', 48), fill=WHITE, pad=16, bg=RED, r=22); paste_scaled(im, s2, W / 2, 1010, back((q - .15) / .45))
    s3 = text_img('Comenta SUMIAGO · Enlace en mi perfil', font('Bold', 42), fill=(220, 220, 226)); paste_scaled(im, s3, W / 2, 1120, ease((q - .3) / .4))

def frame(n):
    t = n / FPS; i = scene_of(t); st = T[i]['t0'] - 0.2; lt = t - st
    bg = BG[i]; ox = 100 + math.sin(t * 0.4) * 60; oy = 100 + math.cos(t * 0.3) * 60
    zoom = 1.0 + 0.04 * (lt / max(1, T[i]['dur']))
    im = bg.crop((int(ox), int(oy), int(ox) + W, int(oy) + H))
    if zoom > 1: im = im.resize((int(W * zoom), int(H * zoom))).crop((int(W * (zoom - 1) / 2), int(H * (zoom - 1) / 2), int(W * (zoom - 1) / 2) + W, int(H * (zoom - 1) / 2) + H))
    im = im.copy(); d = ImageDraw.Draw(im)
    for (x, y, s, sp, ph) in PART:
        yy = (y - t * sp) % H; a = int(90 + 80 * math.sin(t * 2 + ph))
        d.ellipse((x - s, yy - s, x + s, yy + s), fill=(255, 255, 255, max(0, a)))
    sc = layer(); draw_scene(i, t, sc)
    # transición: entra deslizando + zoom
    if lt < 0.3 and i > 0:
        q = ease(lt / 0.3); sc = sc.resize((int(W * (1.15 - .15 * q)), int(H * (1.15 - .15 * q))))
        off = layer(); off.alpha_composite(sc, (int((W - sc.width) / 2 + 160 * (1 - q)), int((H - sc.height) / 2))); sc = off
    im.alpha_composite(sc)
    if lt < 0.18 and i > 0: im.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(90 * (1 - lt / .18)))))
    paste_scaled(im, CHIP, W / 2, 150, 1)
    draw_caption(t, im)
    if t < T[-1]['s1'] + 0.8: draw_speaker(t, im)
    end_card(t, im)
    return im.convert('RGB')

if __name__ == '__main__':
    N = int(TOTAL * FPS)
    if len(sys.argv) > 3:
        for s in sys.argv[3].split(','): frame(int(float(s) * FPS)).save(f'prev_{s}.jpg', quality=80)
        sys.exit()
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', OUTV], stdin=subprocess.PIPE)
    for n in range(N):
        p.stdin.write(frame(n).tobytes())
    p.stdin.close(); p.wait(); print('frames', N, 'dur', TOTAL)
