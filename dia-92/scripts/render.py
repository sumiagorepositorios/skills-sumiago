"""Día 92 — "El tercer video" (Andrés y Carlos). 1080x1920, 30 fps.
python render.py test 1.0 2.5 ...  |  python render.py seg A B out.mp4"""
import sys, math, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import timing as T
from timing import EV, FPS, L

PJ = A + 'personajes'
def pj(n): return Image.open(os.path.join(PJ, n)).convert('RGBA')
AND_C, AND_A, CAR_C, CAR_A = pj('mateo-c.png'), pj('mateo-a.png'), pj('nico-c.png'), pj('nico-a.png')
def triste(im):
    im = im.copy(); d = ImageDraw.Draw(im); SK = im.getpixel((600, 372))
    d.rectangle([530, 395, 670, 445], fill=SK); d.arc([548, 412, 652, 482], 205, 335, fill=(110, 30, 30), width=9); return im
AND_T, CAR_T = triste(AND_C), triste(CAR_C)
MINIS = [pj(n + '-c.png') for n in ('camila', 'sofia', 'valeria', 'mateo', 'nico')]

def person(img, base, x, yb, s, f=0, talk_img=None, talk=False, bob=0.0, flip=False, a=1.0):
    im = sized(base, s, id(base))
    if talk and talk_img is not None and T.mouth(f) > 0.25: im = sized(talk_img, s, id(talk_img))
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * a)))
    img.alpha_composite(im, (int(x - im.width / 2), int(yb - im.height + bob)))

# ---------- objetos ----------
def phone_frame(img, cx, cy, w, h, scr=(246, 246, 249)):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], int(w * 0.12), fill=BLACK, outline=(140, 140, 150), width=max(3, int(w * 0.02)))
    r = [cx - w / 2 + w * 0.05, cy - h / 2 + h * 0.05, cx + w / 2 - w * 0.05, cy + h / 2 - h * 0.05]
    d.rounded_rectangle(r, int(w * 0.07), fill=scr); return r

def vcard(img, cx, cy, w, sumi=True, col=None, x_=0.0, glow_=0.0):
    """miniatura de video vertical (9:16)"""
    h = w * 1.6
    if glow_ > 0: glow(img, cx, cy, w * 0.7, RED, 150 * glow_, 30)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], int(w * 0.1), fill=col or (RED if sumi else LGRAY), outline=WHITE, width=max(2, int(w * 0.03)))
    if sumi:
        lg = LOGO.resize((int(w * 0.8), int(w * 0.8 / 3)), Image.LANCZOS)
        d.rounded_rectangle([cx - w * 0.44, cy - h * 0.36, cx + w * 0.44, cy - h * 0.36 + w * 0.34], int(w * 0.06), fill=WHITE)
        img.alpha_composite(lg, (int(cx - lg.width / 2), int(cy - h * 0.36 + w * 0.03))); d = ImageDraw.Draw(img)
    r = w * 0.17; d.ellipse([cx - r, cy - r + h * 0.08, cx + r, cy + r + h * 0.08], fill=(255, 255, 255, 230))
    d.polygon([(cx - r * 0.35, cy - r * 0.5 + h * 0.08), (cx - r * 0.35, cy + r * 0.5 + h * 0.08), (cx + r * 0.55, cy + h * 0.08)], fill=RED if sumi else GRAY)
    if x_ > 0:
        k = eback(x_); s = w * 0.35 * k
        d.line([(cx - s, cy - s), (cx + s, cy + s)], fill=BLACK, width=max(3, int(w * 0.09))); d.line([(cx + s, cy - s), (cx - s, cy + s)], fill=BLACK, width=max(3, int(w * 0.09)))

def car(d, cx, cy, w, col, sold=0.0):
    h = w * 0.42
    d.rounded_rectangle([cx - w * 0.5, cy - h * 0.15, cx + w * 0.5, cy + h * 0.45], int(w * 0.1), fill=col)
    d.polygon([(cx - w * 0.3, cy - h * 0.15), (cx - w * 0.18, cy - h * 0.6), (cx + w * 0.2, cy - h * 0.6), (cx + w * 0.34, cy - h * 0.15)], fill=col)
    d.polygon([(cx - w * 0.24, cy - h * 0.18), (cx - w * 0.15, cy - h * 0.52), (cx - w * 0.02, cy - h * 0.52), (cx - w * 0.02, cy - h * 0.18)], fill=(190, 225, 250))
    d.polygon([(cx + w * 0.03, cy - h * 0.18), (cx + w * 0.03, cy - h * 0.52), (cx + w * 0.17, cy - h * 0.52), (cx + w * 0.28, cy - h * 0.18)], fill=(190, 225, 250))
    for ox in (-0.3, 0.3):
        r = w * 0.12; d.ellipse([cx + ox * w - r, cy + h * 0.45 - r, cx + ox * w + r, cy + h * 0.45 + r], fill=BLACK); r2 = r * 0.45
        d.ellipse([cx + ox * w - r2, cy + h * 0.45 - r2, cx + ox * w + r2, cy + h * 0.45 + r2], fill=LGRAY)

CARCOLS = [RED, (40, 90, 200), (240, 240, 245), BLACK, (120, 120, 130), (230, 160, 30), (30, 140, 90)]
def mcard(img, cx, cy, w, j, sold=0.0, a=1.0):
    d = ImageDraw.Draw(img); h = w * 1.05
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], int(w * 0.08), fill=WHITE, outline=(220, 220, 226), width=max(2, int(w * 0.02)))
    d.rounded_rectangle([cx - w * 0.44, cy - h * 0.44, cx + w * 0.44, cy + h * 0.1], int(w * 0.06), fill=(238, 238, 243))
    car(d, cx, cy - h * 0.16, w * 0.7, CARCOLS[j % len(CARCOLS)])
    d.rounded_rectangle([cx - w * 0.4, cy + h * 0.18, cx + w * 0.1, cy + h * 0.25], 4, fill=(60, 60, 70))
    d.rounded_rectangle([cx - w * 0.4, cy + h * 0.31, cx - w * 0.05, cy + h * 0.38], 4, fill=LGRAY)
    if sold > 0: stamp(img, 'VENDIDO', cx, cy, sold, rot=-14, col=GREEN, size=max(10, int(w * 0.2)))

def social(d, cx, cy, s, kind):
    cols = [(230, 30, 45), (220, 60, 140), (25, 25, 30), (40, 170, 90), (50, 100, 220)]
    d.rounded_rectangle([cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2], int(s * 0.25), fill=cols[kind % 5])
    if kind % 5 == 0: d.polygon([(cx - s * 0.15, cy - s * 0.2), (cx - s * 0.15, cy + s * 0.2), (cx + s * 0.22, cy)], fill=WHITE)
    elif kind % 5 == 1:
        d.rounded_rectangle([cx - s * 0.28, cy - s * 0.28, cx + s * 0.28, cy + s * 0.28], int(s * 0.12), outline=WHITE, width=max(2, int(s * 0.07)))
        d.ellipse([cx - s * 0.12, cy - s * 0.12, cx + s * 0.12, cy + s * 0.12], outline=WHITE, width=max(2, int(s * 0.07)))
    elif kind % 5 == 2:
        d.line([(cx + s * 0.05, cy - s * 0.25), (cx + s * 0.05, cy + s * 0.15)], fill=WHITE, width=max(2, int(s * 0.08)))
        d.ellipse([cx - s * 0.2, cy + s * 0.05, cx + s * 0.07, cy + s * 0.27], fill=WHITE)
        d.arc([cx + s * 0.02, cy - s * 0.3, cx + s * 0.3, cy - s * 0.05], 180, 300, fill=WHITE, width=max(2, int(s * 0.07)))
    elif kind % 5 == 3:
        d.ellipse([cx - s * 0.28, cy - s * 0.26, cx + s * 0.28, cy + s * 0.24], fill=WHITE); d.polygon([(cx - s * 0.2, cy + s * 0.12), (cx - s * 0.3, cy + s * 0.32), (cx - s * 0.02, cy + s * 0.2)], fill=WHITE)
    else:
        for k in range(3): d.ellipse([cx - s * 0.3 + k * s * 0.22, cy - s * 0.06, cx - s * 0.18 + k * s * 0.22, cy + s * 0.06], fill=WHITE)

def check(d, cx, cy, r, k=1.0):
    r *= k
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GREEN, outline=WHITE, width=max(2, int(r * 0.12)))
    d.line([(cx - r * 0.45, cy), (cx - r * 0.1, cy + r * 0.38), (cx + r * 0.5, cy - r * 0.38)], fill=WHITE, width=max(2, int(r * 0.24)), joint='curve')

def shake(t, hits, amp=14):
    dx = dy = 0
    for h in hits:
        q = t - h
        if 0 <= q < 0.25: a = amp * (1 - q / 0.25); dx += a * math.sin(q * 90); dy += a * math.cos(q * 70)
    return int(dx), int(dy)

def counter(img, cx, y, val, size, col=WHITE, bar=RED, pre='', suf=''):
    mask_text(img, f'{pre}{val}{suf}', cx, y, size, col, 1, bar=bar)

# ---------- escenas ----------
def s0(img, f, t, lt):
    person(img, AND_T, 540, H + 40, 0.72, bob=4 * math.sin(t * 2))
    d = ImageDraw.Draw(img)
    # barra del sueldo que se vacía con el arriendo (movimiento encadenado)
    p0 = eout(pr(lt, 0.2, 0.4)); drain = ez(pr(t, EV['arriendo'], 0.8))
    if p0 > 0:
        x0, y0, w = 120, 560, 840
        d.rounded_rectangle([x0, y0, x0 + w * p0, y0 + 90], 45, fill=(225, 225, 230))
        lvl = lerp(1.0, 0.08, drain); col = lerpc(GREEN, RED, drain)
        d.rounded_rectangle([x0, y0, x0 + max(90, w * lvl * p0), y0 + 90], 45, fill=col)
        txt_c(d, x0 + w / 2, y0 + 16, 'SUELDO', font(48), WHITE, 4, (0, 0, 0))
    hp = pr(t, EV['arriendo'] - 0.25, 0.35)
    if hp > 0:  # casita que se come las monedas
        k = eback(hp); hx, hy = 860, 820
        d.polygon([(hx - 110 * k, hy), (hx, hy - 90 * k), (hx + 110 * k, hy)], fill=RED); d.rectangle([hx - 85 * k, hy, hx + 85 * k, hy + 110 * k], fill=(60, 60, 70))
        d.rectangle([hx - 22 * k, hy + 45 * k, hx + 22 * k, hy + 110 * k], fill=YEL)
        txt_c(d, hx, hy + 120 * k, 'ARRIENDO', font(36 * k + 1), BLACK)
        for j in range(5):
            q = pr(t, EV['arriendo'] + j * 0.12, 0.45)
            if 0 < q < 1: coin(d, lerp(200 + j * 120, hx, ez(q)), lerp(605, hy + 40, ez(q)) - 120 * math.sin(q * math.pi), 26, 1)
    cp = pr(t, EV['mes'] - 0.2, 0.4)
    if cp > 0:  # calendario casi vacío: el mes apenas empieza
        k = eback(cp); cx, cy = 230, 860; w = 280 * k; h = 240 * k
        d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], 20, fill=WHITE, outline=BLACK, width=5)
        d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy - h / 2 + 50 * k], 20, fill=RED)
        for r in range(4):
            for c in range(5):
                x = cx - w / 2 + 25 * k + c * 50 * k; y = cy - h / 2 + 70 * k + r * 40 * k
                d.rectangle([x, y, x + 30 * k, y + 26 * k], fill=(225, 225, 230))
                if r == 0 and c < 3 and t > EV['mes'] + c * 0.15: d.line([(x, y), (x + 30 * k, y + 26 * k)], fill=RED, width=5); d.line([(x + 30 * k, y), (x, y + 26 * k)], fill=RED, width=5)
    mask_text(img, 'EL SUELDO NO ALCANZA', W / 2, 390, 74, WHITE, pr(lt, 0.15, 0.5), bar=BLACK)

PHC = (540, 1020); PHW, PHH = 520, 980
def s1(img, f, t, lt):
    d = ImageDraw.Draw(img)
    k = eout(pr(lt, 0.0, 0.5))
    # ventana nocturna con luna
    oy = 1180; d.rounded_rectangle([700, 380 + oy, 1020, 620 + oy], 20, fill=(30, 40, 75)); d.ellipse([890, 410 + oy, 970, 490 + oy], fill=(250, 240, 200)); d.ellipse([870, 400 + oy, 945, 475 + oy], fill=(30, 40, 75))
    for sx, sy in ((740, 430 + oy), (800, 520 + oy), (980, 560 + oy), (850, 590 + oy)): d.ellipse([sx - 4, sy - 4, sx + 4, sy + 4], fill=WHITE)
    cy = PHC[1] + (1 - k) * 1300
    r = phone_frame(img, PHC[0], cy, PHW, PHH)
    # feed que se desplaza: la cámara sigue cada video hasta el de Sumiago
    sc = Image.new('RGBA', (int(r[2] - r[0]), int(r[3] - r[1])), (246, 246, 249, 255))
    times = [EV['video1'] - 1.5, EV['dos'] - 0.1, EV['tercero'] - 0.2]
    pos = 0.0
    for j, tj in enumerate([EV['video1'] - 0.3]):
        pass
    feed_t = cl((t - (L(1) + 0.4)) / (EV['video1'] - L(1) - 0.4))
    pos = ez(feed_t) * 3
    ch = sc.height; cw = sc.width
    for j in range(5):
        y = (j - pos) * ch * 0.82 + ch / 2
        if -ch < y < ch * 2:
            vcard(sc, cw / 2, y, cw * 0.62, sumi=(j == 3), col=None if j == 3 else [LGRAY, (200, 200, 210), (180, 185, 200)][j % 3])
    img.alpha_composite(sc, (int(r[0]), int(r[1])))
    # contador de videos de Sumiago de la semana (1º y 2º ignorados, 3º sí)
    for j in range(3):
        p = pr(t, [EV['tercero'] - 0.1, EV['tercero'] + 0.1, EV['tercero'] + 0.3][j], 0.35)
        if p <= 0: continue
        x = [170, 170, 910][j]; y = [720, 1080, 880][j]
        if j < 2: x = lerp(170, 170, 1);
        vcard(img, x, y, 150 * eback(p), x_=pr(t, EV['ignorado'] - 0.3 + j * 0.25, 0.3) if j < 2 else 0, glow_=1 if j == 2 else 0)
        d = ImageDraw.Draw(img); txt_c(d, x, y + 140, ['1.º', '2.º', '3.º'][j], font(44), RED if j == 2 else GRAY)
    mask_text(img, 'EL TERCER VIDEO', W / 2, 390, 74, WHITE, pr(t, EV['tercero'] - 0.2, 0.45), bar=RED)

def s2(img, f, t, lt):
    r = phone_frame(img, PHC[0], PHC[1], PHW, PHH); d = ImageDraw.Draw(img)
    vcard(img, PHC[0], PHC[1] - 120, (r[2] - r[0]) * 0.62)
    bp = pr(t, EV['regis'] - 0.6, 0.35); press = pr(t, EV['regis'], 0.15)
    if bp > 0:
        k = eback(bp); bc = lerpc(RED, GREEN, press); cx, cy = PHC[0], r[3] - 100
        d = ImageDraw.Draw(img); d.rounded_rectangle([cx - 190 * k, cy - 50 * k, cx + 190 * k, cy + 50 * k], 40, fill=bc)
        txt_c(d, cx, cy - 32 * k, '¡REGISTRADO!' if press > 0.5 else 'REGISTRARME', font(44 * k + 1), WHITE)
        q = pr(t, EV['regis'] - 0.45, 0.4); hx = cx + 70; hy = cy + lerp(260, 20, eout(q)) + 14 * math.sin(cl((t - EV['regis']) / 0.2) * math.pi)
        d.rounded_rectangle([hx - 26, hy, hx + 26, hy + 110], 24, fill=(240, 190, 150), outline=BLACK, width=4)
        d.rounded_rectangle([hx - 40, hy + 70, hx + 60, hy + 200], 34, fill=(240, 190, 150), outline=BLACK, width=4)
    bubble(img, '"Mira de qué se trata"', 540, 470, pr(t, EV['mira'] - 0.15, 0.3), size=54, fill=YEL)
    if t > EV['regis']: confetti(ImageDraw.Draw(img), PHC[0], r[3] - 100, t - EV['regis'])
    # transformación: la pantalla del teléfono se abre hacia adentro
    m = pr(lt, T.durs[2] - 0.35, 0.35)
    if m > 0:
        rr = morph_r(ez(m), r, [0, 0, W, H]); ImageDraw.Draw(img).rounded_rectangle(rr, int(lerp(40, 0, m)), fill=(250, 236, 237))

def morph_r(k, a, b): return [lerp(a[i], b[i], k) for i in range(4)]

def s3(img, f, t, lt):
    img.paste((250, 236, 237, 255), (0, 0, W, H))
    lp = pr(t, EV['adentro'] - 0.2, 0.4) * (1 - pr(t, EV['gente'] - 0.3, 0.3))
    if lp > 0:
        k = eback(lp); lg = LOGO.resize((int(700 * k) + 1, int(233 * k) + 1), Image.LANCZOS); img.alpha_composite(lg, (int(W / 2 - lg.width / 2), int(1000 - lg.height / 2)))
    d = ImageDraw.Draw(img)
    # muro de videos de Sumiago subiendo (mucha gente)
    n = int(cl(pr(t, EV['gente'] - 0.3, 1.4)) * 15)
    for j in range(n):
        c = j % 5; rr = j // 5; x = 140 + c * 200; y0 = 640 + rr * 330
        q = eout(pr(t, EV['gente'] - 0.3 + j * 0.09, 0.4)); y = y0 + (1 - q) * 600 - (t - EV['gente']) * 30
        vcard(img, x, y, 150)
        im = sized(MINIS[j % 5], 0.09, 'mini%d' % (j % 5)); img.alpha_composite(im, (int(x - im.width / 2 + 40), int(y + 60)))
    # se gana por todos lados: estallidos de monedas desde las 4 esquinas (encadenados)
    d = ImageDraw.Draw(img)
    for j, (ox, oy) in enumerate(((60, 560), (1020, 560), (60, 1860), (1020, 1860))):
        dt = t - (EV['gana'] + j * 0.15)
        if 0 < dt < 1.6:
            rnd = random.Random(j)
            for k in range(10):
                vx = (540 - ox) * rnd.uniform(0.5, 1.3); vy = (1100 - oy) * rnd.uniform(0.5, 1.3) - rnd.uniform(200, 600)
                x = ox + vx * dt; y = oy + vy * dt + 700 * dt * dt
                coin(d, x, y, 30, math.cos(t * 8 + k))
    mask_text(img, 'SE GANA POR TODOS LADOS', W / 2, 390, 66, WHITE, pr(t, EV['gana'] - 0.15, 0.45), bar=RED)

def toggle(d, cx, cy, on):
    d.rounded_rectangle([cx - 90, cy - 46, cx + 90, cy + 46], 46, fill=lerpc(LGRAY, GREEN, on))
    x = lerp(cx - 44, cx + 44, ez(on)); d.ellipse([x - 38, cy - 38, x + 38, cy + 38], fill=WHITE)

def s4(img, f, t, lt):
    d = ImageDraw.Draw(img)
    # nuevas cuentas: tarjetas de perfil que aparecen una tras otra
    for j in range(4):
        p = pr(t, EV['cuentas'] - 0.1 + j * 0.16, 0.35)
        if p <= 0: continue
        k = eback(p); x = 160 + j * 253; y = 560
        d.rounded_rectangle([x - 110 * k, y - 80 * k, x + 110 * k, y + 80 * k], 26, fill=WHITE, outline=(220, 220, 226), width=4)
        social(d, x - 50 * k, y - 18 * k, 70 * k, j); d.ellipse([x + 10 * k, y - 50 * k, x + 80 * k, y + 20 * k], fill=(230, 230, 236))
        txt_c(d, x, y + 28 * k, 'NUEVA', font(30 * k + 1), RED)
    # lista de tareas diarias con check encadenado
    tp = pr(t, EV['tareas'] - 0.2, 0.4)
    if tp > 0:
        x0, y0 = 120, 720; k = eout(tp)
        d.rounded_rectangle([x0, y0, x0 + 560, y0 + 470 * k], 30, fill=WHITE, outline=BLACK, width=5)
        d.rounded_rectangle([x0, y0, x0 + 560, y0 + 80], 30, fill=RED); txt_c(d, x0 + 280, y0 + 12, 'TAREAS DIARIAS', font(44), WHITE)
        for j, lab in enumerate(('Sube un video', 'Comparte un artículo', 'Responde mensajes', 'Aprende algo nuevo')):
            yy = y0 + 110 + j * 88
            if yy > y0 + 470 * k - 40: continue
            d.rounded_rectangle([x0 + 30, yy, x0 + 90, yy + 60], 12, outline=GRAY, width=5)
            d.text((x0 + 110, yy + 6), lab, font=font(38), fill=BLACK)
            q = pr(t, EV['una'] - 0.2 + j * 0.35, 0.3)
            if q > 0: check(d, x0 + 60, yy + 30, 34, eback(q))
    person(img, AND_C, 870, H + 60, 0.62, bob=-abs(math.sin(t * 3)) * 6)
    sp = pr(t, EV['semi'] - 0.4, 0.4)
    if sp > 0:
        d = ImageDraw.Draw(img); k = eback(sp); cx, cy = 400, 1330
        d.rounded_rectangle([cx - 320 * k, cy - 60 * k, cx + 320 * k, cy + 60 * k], 40, fill=BLACK)
        txt_c(d, cx, cy - 34 * k, 'MODO SEMIAUTOMÁTICO', font(42 * k + 1), WHITE)
        if k > 0.9: toggle(d, cx + 0, cy + 130, pr(t, EV['semi'], 0.3)); txt_c(d, cx, cy + 190, 'ACTIVADO' if t > EV['semi'] + 0.2 else '', font(36), GREEN)
    mask_text(img, 'UNA TAREA CADA DÍA', W / 2, 390, 70, WHITE, pr(t, EV['tareas'] - 0.15, 0.45), bar=RED)

# mundo amplio: la cámara sigue el video de Andrés hasta el teléfono de Carlos
WX_AND, WX_EST, WX_CAR = 300, 1500, 2700
def s5(img, f, t, lt):
    tv = ez(pr(t, L(5) + 0.2, EV['vende'] - L(5) - 0.4))
    vx = lerp(WX_AND + 160, WX_CAR - 150, tv); vy = 1060 - 260 * math.sin(tv * math.pi)
    lag = ez(pr(t, L(5) + 0.1, EV['vende'] - L(5) - 0.2)); cam = lerp(WX_AND + 160, WX_CAR - 150, lag) - 540
    cam = cl(cam, 0, WX_CAR + 300 - W)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for j in range(12):  # piso con líneas (paralaje)
        x = j * 340 - cam; d.rectangle([x, 1700, x + 200, 1712], fill=(215, 215, 222))
    person(lay, AND_C, WX_AND - cam, 1790, 0.55)
    d = ImageDraw.Draw(lay)
    ex = WX_EST - cam; ring = pr(t, EV['estado'] - 0.4, 0.4)
    d.ellipse([ex - 170, 880, ex + 170, 1220], outline=lerpc(LGRAY, GREEN, ring), width=18)
    d.rounded_rectangle([ex - 190, 1260, ex + 190, 1340], 30, fill=GREEN); txt_c(d, ex, 1272, 'ESTADO', font(46), WHITE)
    person(lay, CAR_T if t > EV['vende'] else CAR_C, WX_CAR - cam + 140, 1790, 0.46)
    pr_ = phone_frame(lay, WX_CAR - cam - 150, 1060, 230, 420)
    if tv >= 1: vcard(lay, WX_CAR - cam - 150, 1060, 130)
    img.alpha_composite(lay)
    if lt < EV['vende'] - L(5) + 0.3:
        if tv < 1: vcard(img, vx - cam, vy, 160, glow_=0.6)
    # Carlos y su negocio de carros usados (entran encadenados)
    if t > EV['vende'] - 0.2:
        k = eout(pr(t, EV['vende'] - 0.2, 0.5)); d = ImageDraw.Draw(img)
        for j in range(3):
            q = eout(pr(t, EV['vende'] - 0.2 + j * 0.15, 0.4)); x = 170 + j * 260; y = 700 + (1 - q) * -900
            y += 20; car(d, x, y, 230, CARCOLS[j]); d.rounded_rectangle([x - 70, y - 160, x + 70, y - 110], 10, fill=YEL); txt_c(d, x, y - 158, 'SE VENDE', font(28), BLACK)
            if t > EV['desesp']:
                for c in range(6): d.line([(x - 100 + c * 40, y - 60), (x - 80 + c * 40, y - 40)], fill=(200, 200, 205), width=3)
        mask_text(img, 'CARLOS · CARROS USADOS', W / 2, 390, 62, WHITE, pr(t, EV['usados'] - 0.3, 0.45), bar=BLACK)
        stamp(img, '0 VENTAS', 420, 1330, pr(t, EV['desesp'] - 0.1, 0.5), size=96)

def chat_bubble(img, s, x, y, p, col=(220, 248, 198), right=False, size=46):
    if p <= 0: return
    d = ImageDraw.Draw(img); k = eback(p); f = font(size * k + 1); tw = d.textlength(s, font=f)
    x0 = x - tw - 50 * k if right else x; d.rounded_rectangle([x0, y - 40 * k, x0 + tw + 50 * k, y + 40 * k], 28, fill=col, outline=(200, 200, 200), width=3)
    d.text((x0 + 25 * k, y - size * 0.68 * k), s, font=f, fill=BLACK)

def s6(img, f, t, lt):
    r = phone_frame(img, 540, 900, 600, 1000, scr=(236, 229, 221)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([r[0], r[1], r[2], r[1] + 100], 30, fill=(30, 120, 90)); txt_c(d, 540, r[1] + 22, 'Andrés', font(44), WHITE)
    # el video del Marketplace en el estado
    vp = pr(lt, 0.1, 0.4)
    if vp > 0:
        x, y = 540, r[1] + 360; w = 320 * eback(vp)
        d.rounded_rectangle([x - w / 2, y - w * 0.7, x + w / 2, y + w * 0.7], 24, fill=WHITE, outline=RED, width=6)
        if w > 100:
            txt_c(d, x, y - w * 0.62, 'MARKETPLACE', font(w * 0.11), RED)
            for j in range(4): mcard(img, x - w * 0.22 + (j % 2) * w * 0.44, y - w * 0.18 + (j // 2) * w * 0.48, w * 0.4, j)
    chat_bubble(img, 'Parcero, ¿eso qué es? 🤔'.replace(' 🤔', ''), 860, r[3] - 230, pr(t, EV['parcero'] - 0.15, 0.3), right=True)
    tp = pr(t, EV['escribio'] - 0.3, 0.3) * (1 - pr(t, EV['parcero'] - 0.15, 0.1))
    if tp > 0:
        d = ImageDraw.Draw(img); cx, cy = 760, r[3] - 230
        d.rounded_rectangle([cx - 90, cy - 36, cx + 90, cy + 36], 30, fill=WHITE)
        for j in range(3): yy = cy - 10 * abs(math.sin(t * 7 + j)); d.ellipse([cx - 52 + j * 52 - 12, yy - 12, cx - 52 + j * 52 + 12, yy + 12], fill=GRAY)
    person(img, CAR_C, 900, H + 80, 0.5, f, CAR_A, talk=(t > EV['parcero'] - 0.1), flip=True)
    mask_text(img, 'MARKETPLACE SUMIAGO', W / 2, 330, 62, WHITE, pr(t, EV['market'] - 0.2, 0.45), bar=RED)

RING = [(540 + math.cos(a) * 360, 1060 + math.sin(a) * 360) for a in [k * 2 * math.pi / 6 - math.pi / 2 for k in range(6)]]
def s7(img, f, t, lt):
    d = ImageDraw.Draw(img)
    cp = pr(lt, 0.1, 0.4)
    # la comunidad aparece alrededor; líneas de compartir encadenadas
    for j, (x, y) in enumerate(RING):
        q = pr(t, EV['comunidad'] - 0.2 + j * 0.12, 0.35)
        if q <= 0: continue
        lq = pr(t, EV['comunidad'] + j * 0.12, 0.35)
        d.line([(540, 1060), (lerp(540, x, lq), lerp(1060, y, lq))], fill=RED, width=7)
        im = sized(MINIS[j % 5], 0.17, 'mn%d' % (j % 5)); img.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2 + (1 - eback(q)) * 60))); d = ImageDraw.Draw(img)
        if t > EV['comision'] + j * 0.1: coin(d, x + 70, y - 70, 26, math.cos(t * 6 + j))
    if cp > 0: mcard(img, 540, 1060, 300 * eback(cp), 0)
    # comisión que tú eliges: deslizador
    sp = pr(t, EV['comision'] - 0.2, 0.4)
    if sp > 0:
        d = ImageDraw.Draw(img); k = eout(sp); x0, x1, y = 180, 900, 1600
        d.rounded_rectangle([x0, y - 14, x0 + (x1 - x0) * k, y + 14], 14, fill=(220, 220, 226))
        v = lerp(0.15, 0.55, ez(pr(t, EV['eliges'] - 0.3, 0.8))) if t > EV['eliges'] - 0.3 else 0.15
        x = x0 + (x1 - x0) * v; d.rounded_rectangle([x0, y - 14, x, y + 14], 14, fill=RED); d.ellipse([x - 34, y - 34, x + 34, y + 34], fill=WHITE, outline=RED, width=8)
        txt_c(d, 540, y + 50, 'COMISIÓN: TÚ LA ELIGES', font(46), BLACK)
    mask_text(img, 'DROPSHIPPING', W / 2, 390, 84, WHITE, pr(t, EV['drop'] - 0.15, 0.45), bar=RED)

def s8(img, f, t, lt):
    # transformación: la tarjeta del carro crece y se vuelve la vitrina con los 40 carros
    k = ez(pr(lt, 0.0, 0.5)); r0 = [540 - 150, 1060 - 158, 540 + 150, 1060 + 158]; r1 = [60, 560, 1020, 1700]
    rr = morph_r(k, r0, r1); d = ImageDraw.Draw(img)
    d.rounded_rectangle(rr, 30, fill=lerpc(WHITE, (246, 246, 249), k), outline=(220, 220, 226), width=5)
    if k < 1: mcard(img, 540, 1060, 300 * (1 - k) + 1, 0)
    f0 = EV['registro8'] + 0.3; f1 = EV['cuarenta'] + 0.3; n = int(round(ez(cl((t - f0) / (f1 - f0))) * 40))
    for j in range(n):
        c = j % 5; rw = j // 5; mcard(img, 160 + c * 190, 660 + rw * 135, 120, j + 1)
    d = ImageDraw.Draw(img)
    for j, (lab, ev) in enumerate((('REGISTRADO', 'registro8'), ('MEMBRESÍA ANUAL', 'membresia'))):
        q = pr(t, EV[ev] - 0.1, 0.35)
        if q > 0: chip(img, lab, [300, 760][j], 1790, q, col=[BLACK, RED][j], size=40, edge=GOLD if j else BLACK)
    if n > 0:
        mask_text(img, f'{n} CARROS', W / 2, 390, 90, WHITE, pr(t, f0, 0.4), bar=RED)

def s9(img, f, t, lt):
    # alejamiento: los carros salen disparados hacia la comunidad
    d = ImageDraw.Draw(img); z = ez(pr(lt, 0, 0.6)); sc = lerp(1, 0.7, z)
    for j in range(40):
        c = j % 5; rw = j // 5; bx = 540 + (160 + c * 190 - 540) * sc; by = 1060 + (660 + rw * 135 - 1130) * sc
        q = pr(t, EV['compart'] - 0.3 + (j % 10) * 0.08 + (j // 10) * 0.25, 0.7)
        ang = j * 2.4; tx = 540 + math.cos(ang) * 620; ty = 1100 + math.sin(ang) * 760
        mcard(img, lerp(bx, tx, ez(q)), lerp(by, ty, ez(q)), 120 * sc * (1 - 0.3 * q), j + 1)
    for j in range(10):
        a = j * 2 * math.pi / 10; x = 540 + math.cos(a) * 430; y = 1100 + math.sin(a) * 560
        q = pr(t, EV['compart'] - 0.4 + j * 0.06, 0.4)
        if q > 0:
            im = sized(MINIS[j % 5], 0.15 * eback(q), 'mx%d' % (j % 5)); img.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))
    d = ImageDraw.Draw(img)
    if t > EV['partes'] - 0.2:
        for j in range(10):
            a = j * 2 * math.pi / 10; x = 540 + math.cos(a) * 430; y = 1100 + math.sin(a) * 560; q = ((t - EV['partes']) * 1.5 + j * 0.1) % 1
            social(d, x + math.cos(a) * 160 * q, y + math.sin(a) * 160 * q - 60, 50, j)
    mask_text(img, 'LOS DROPSHIPPEROS COMPARTEN', W / 2, 390, 56, WHITE, pr(t, EV['compart'] - 0.3, 0.45), bar=BLACK)

def ringing_phone(img, cx, cy, s, t):
    a = math.sin(t * 40) * 8
    lay = Image.new('RGBA', (int(400 * s), int(700 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    w, h = lay.size; d.rounded_rectangle([20, 20, w - 20, h - 20], int(50 * s), fill=BLACK)
    d.rounded_rectangle([40, 60, w - 40, h - 60], int(36 * s), fill=(30, 120, 90))
    txt_c(d, w / 2, h * 0.2, 'LLAMADA', font(48 * s), WHITE); txt_c(d, w / 2, h * 0.28, 'ENTRANTE', font(48 * s), WHITE)
    d.ellipse([w / 2 - 70 * s, h * 0.6, w / 2 + 70 * s, h * 0.6 + 140 * s], fill=GREEN)
    lay = lay.rotate(a, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))
    d = ImageDraw.Draw(img)
    for k in range(3):
        q = (t * 1.5 + k / 3) % 1; r = 200 * s + q * 220 * s
        d.arc([cx - r, cy - r, cx + r, cy + r], -40, 40, fill=lerpc(GREEN, WHITE, q), width=10); d.arc([cx - r, cy - r, cx + r, cy + r], 140, 220, fill=lerpc(GREEN, WHITE, q), width=10)

def s10(img, f, t, lt):
    # transformación: un carro se vuelve el teléfono que suena
    k = ez(pr(lt, 0, 0.5)); d = ImageDraw.Draw(img)
    if k < 1: mcard(img, lerp(540, 300, k), lerp(1100, 900, k), 220 * (1 - k) + 1, 1)
    if k > 0.4: ringing_phone(img, 300, 900, lerp(0.3, 0.8, ez((k - 0.4) / 0.6)), t)
    n = int(lerp(0, 10, ez(pr(t, EV['diez'] - 0.2, 0.8)))) if t > EV['diez'] - 0.2 else 0
    if n > 0: mask_text(img, f'+{n} LLAMADAS', 760, 700, 72, WHITE, pr(t, EV['diez'] - 0.2, 0.35), bar=GREEN)
    if n > 0: mask_text(img, 'AL DÍA', 760, 800, 56, BLACK, pr(t, EV['llamadas'], 0.35))
    for j in range(5):  # ventas de la semana: sellos VENDIDO encadenados
        q = pr(t, EV['tres'] - 0.2 + j * 0.22, 0.3)
        if q > 0: mcard(img, 140 + j * 200, 1430, 180, j, sold=pr(t, EV['tres'] + j * 0.22, 0.4) if j < 5 else 0)
    mask_text(img, '3 A 5 VENTAS POR SEMANA', W / 2, 1620, 64, WHITE, pr(t, EV['ventas'] - 0.2, 0.45), bar=RED)
    person(img, CAR_C, 800, 1330, 0.3, bob=-abs(math.sin(t * 6)) * 12 if t > EV['ventas'] else 0)

def s11(img, f, t, lt):
    # todo regresa a un solo video en el teléfono de Andrés
    k = ez(pr(lt, 0, 0.7)); d = ImageDraw.Draw(img)
    for j in range(8):
        a = j * 0.8; x = lerp(540 + math.cos(a) * 520, 540, k); y = lerp(1000 + math.sin(a) * 700, 1000, k)
        if k < 1: mcard(img, x, y, 150 * (1 - k) + 1, j)
    r = phone_frame(img, 540, 1000, lerp(200, 480, k), lerp(380, 900, k))
    vcard(img, 540, 960, (r[2] - r[0]) * 0.6, glow_=pr(t, EV['video11'], 0.3))
    tp = pr(t, EV['tarea'] - 0.2, 0.35)
    if tp > 0: chip(img, 'TAREA DEL DÍA', 540, 1560, tp, col=GREEN, tc=WHITE, size=52, edge=BLACK); check(ImageDraw.Draw(img), 720, 1300, 60, eback(tp))
    person(img, AND_C, 900, H + 40, 0.42)
    mask_text(img, 'TODO EMPEZÓ CON UN VIDEO', W / 2, 390, 64, WHITE, pr(t, EV['empezo'] - 0.2, 0.45), bar=BLACK)

def s12(img, f, t, lt):
    d = ImageDraw.Draw(img)
    r = phone_frame(img, 540, 920, 460, 820)
    sc = BG_W.crop((0, 0, W, H)).resize((int(r[2] - r[0]), int(r[3] - r[1])))
    vcard(img, 540, 880, 260, glow_=0.5)
    d = ImageDraw.Draw(img); txt_c(d, 540, r[3] - 120, 'ESTE VIDEO', font(46), RED)
    # dos botones: ignorar o ser el próximo
    for j, (lab, col, ev) in enumerate((('IGNORAR', LGRAY, 'ignorar'), ('SER EL PRÓXIMO ANDRÉS', RED, 'proximo'))):
        q = pr(t, EV[ev] - 0.3, 0.35)
        if q <= 0: continue
        k = eback(q) * (1 + (0.05 * math.sin(t * 9) if j == 1 and t > EV['proximo'] + 0.3 else 0)); y = 1440 + j * 170
        f_ = font(50 * k + 1); tw = d.textlength(lab, font=f_)
        d.rounded_rectangle([540 - tw / 2 - 50, y - 60 * k, 540 + tw / 2 + 50, y + 60 * k], 50, fill=col)
        txt_c(d, 540, y - 34 * k, lab, f_, WHITE)
    if t > EV['proximo'] + 0.2:   # el cursor elige el botón rojo
        q = pr(t, EV['proximo'] + 0.2, 0.5); x = lerp(900, 700, ez(q)); y = lerp(1900, 1630, ez(q))
        d.polygon([(x, y), (x, y + 70), (x + 18, y + 54), (x + 32, y + 84), (x + 44, y + 78), (x + 30, y + 48), (x + 54, y + 48)], fill=WHITE, outline=BLACK)
    mask_text(img, 'AHORA MISMO', W / 2, 390, 74, WHITE, pr(t, EV['viendo'] - 0.6, 0.45), bar=BLACK)

def s13(img, f, t, lt):
    lk = pr(lt, 0.05, 0.45)
    if lk > 0:
        k = eback(lk); lg = LOGO.resize((int(640 * k), int(213 * k)), Image.LANCZOS); img.alpha_composite(lg, (int(W / 2 - lg.width / 2), int(470 - lg.height / 2)))
    mp = eout(pr(lt, 0.0, 0.5)); m = masc(f, t, 0.6); put(img, m, (W - m.width) / 2, H - m.height + 30 + (1 - mp) * 900)
    cm = pr(t, EV['comenta'] - 0.1, 0.35)
    if cm > 0:
        k = eback(cm) * (1 + 0.04 * math.sin(t * 9)); d = ImageDraw.Draw(img); cx, cy = 300, 1100
        d.rounded_rectangle([cx - 230 * k, cy - 62 * k, cx + 230 * k, cy + 62 * k], 40, fill=WHITE, outline=BLACK, width=6)
        d.polygon([(cx - 150 * k, cy + 55 * k), (cx - 110 * k, cy + 55 * k), (cx - 170 * k, cy + 110 * k)], fill=BLACK)
        hx, hy = cx - 160 * k, cy; d.ellipse([hx - 30 * k, hy - 30 * k, hx + 30 * k, hy + 30 * k], fill=RED)
        q = 13 * k; d.ellipse([hx - 2 * q, hy - 1.4 * q, hx, hy + 0.6 * q], fill=WHITE); d.ellipse([hx, hy - 1.4 * q, hx + 2 * q, hy + 0.6 * q], fill=WHITE); d.polygon([(hx - 1.9 * q, hy), (hx + 1.9 * q, hy), (hx, hy + 2 * q)], fill=WHITE)
        txt_c(d, cx + 30 * k, cy - 36 * k, 'SUMIAGO', font(58 * k), RED)
    lp = pr(t, EV['perfil'] - 0.1, 0.35)
    if lp > 0:
        k = eback(lp); d = ImageDraw.Draw(img); cx, cy = 780, 960
        d.rounded_rectangle([cx - 200 * k, cy - 55 * k, cx + 200 * k, cy + 55 * k], 40, fill=BLACK)
        txt_c(d, cx, cy - 30 * k, 'ENLACE EN PERFIL', font(38 * k + 1), WHITE)
        ay = cy - 90 - 20 * abs(math.sin(t * 6)); d.polygon([(cx, ay - 50), (cx - 36, ay), (cx + 36, ay)], fill=RED); d.rectangle([cx - 12, ay, cx + 12, ay + 40], fill=RED)
    mask_text(img, 'COMENTA SUMIAGO', W / 2, 700, 72, WHITE, pr(t, EV['comenta'] + 0.3, 0.45), bar=RED)

SC = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
def frame(fn):
    t = fn / FPS; i, lt = T.scene(t)
    img = BG_W.copy(); SC[i](img, fn, t, lt)
    dx, dy = shake(t, [EV['desesp'], EV['regis']])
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
