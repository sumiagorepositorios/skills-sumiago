#!/usr/bin/env python3
"""Sumiago · Tarea día 102 — "Vende sin inventario y sin salir en cámara" (Marketplace).
Uso (con la variable FISH_AUDIO_API_KEY o en ~/bt_agentes/.env):
  python3 render.py               -> 9:16 y 16:9 con voz Fish en ./salida/
  python3 render.py --publicar    -> además los copia a sumiago/app/uploads/tareas/videos-movil|videos-pc/dia-102.mp4
  python3 render.py --sin-voz     -> prueba sin voz (tiempos estimados)
  python3 render.py --frames      -> solo imágenes de prueba en ./salida/
Requiere: python3-pil y ffmpeg.
"""
import hashlib, json, math, os, shutil, subprocess, sys, urllib.request
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
SUMIAGO = AQUI if os.path.isdir(os.path.join(AQUI, 'assets')) else os.path.abspath(os.path.join(AQUI, '..', '..', '..'))  # en la skill: carpeta assets/ al lado
SALIDA = os.path.join(AQUI, 'salida')
ARG = sys.argv[1:]
FPS = 30
G = json.load(open(os.path.join(AQUI, 'guion.json'), encoding='utf-8'))
DIA = int(G['dia'])
RED, BLK, GRY, LGR, WHT, YEL, GRN = (220, 38, 38), (17, 17, 17), (113, 113, 122), (236, 236, 240), (255, 255, 255), (255, 214, 0), (22, 163, 74)
FONT = os.path.join(AQUI, 'fonts', 'Poppins-Bold.ttf')
_F = {}
def F(n):
    n = max(8, int(n))
    if n not in _F: _F[n] = ImageFont.truetype(FONT, n)
    return _F[n]

def mix(c, a):  # mezcla con blanco (fondo) según alfa
    return tuple(int(255 + (v - 255) * a) for v in c)
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3

# ---------------- voz ----------------
def env(k):
    if os.environ.get(k): return os.environ[k]
    for f in (os.path.expanduser('~/bt_agentes/.env'), '/home/binantrader/bt_agentes/.env'):
        try:
            for l in open(f, encoding='utf-8', errors='ignore'):
                a, _, v = l.strip().partition('=')
                if a.strip() == k: return v.strip().strip('"\'')
        except OSError: pass
    return ''

def duracion(f):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True)
    return float(r.stdout.strip() or 0)

def voz(texto, key, vid):
    d = os.path.join(SALIDA, 'voz'); os.makedirs(d, exist_ok=True)
    f = os.path.join(d, hashlib.md5((vid + texto).encode()).hexdigest() + '.mp3')
    if not os.path.exists(f):
        body = json.dumps({'text': texto, 'reference_id': vid, 'format': 'mp3'}).encode()
        err = None
        for modelo in ('s1', 's2.1-pro-free'):
            try:
                q = urllib.request.Request('https://api.fish.audio/v1/tts', body, {'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json', 'model': modelo, 'User-Agent': 'Sumiago'})
                open(f + '.tmp', 'wb').write(urllib.request.urlopen(q, timeout=120).read()); os.replace(f + '.tmp', f); break
            except Exception as e: err = e
        else: sys.exit(f'Fish Audio falló: {err}')
    return f

# ---------------- layout ----------------
class L:
    def __init__(s, W, H):
        s.W, s.H, s.v = W, H, H > W
        if s.v:
            s.cap = (40, 110, W - 40, 330); s.cs = 64
            s.area = (90, 400, 990, 1440); s.masc = (600, 1870, 440); s.pie = 1860
        else:
            s.cap = (60, 50, W - 60, 230); s.cs = 60
            s.area = (110, 270, 1230, 1050); s.masc = (1330, 1075, 760); s.pie = 1040
        ax0, ay0, ax1, ay1 = s.area
        s.s = min((ax1 - ax0) / 900, (ay1 - ay0) / 1000)
        s.ox = ax0 + ((ax1 - ax0) - 900 * s.s) / 2; s.oy = ay0 + ((ay1 - ay0) - 1000 * s.s) / 2
        s.bg = Image.new('RGB', (W, H), WHT)
        d = ImageDraw.Draw(s.bg)
        for y in range(0, H, 36):
            for x in range(0, W, 36): d.ellipse((x + 16, y + 16, x + 19, y + 19), fill=(232, 232, 236))
        s.mascotas = {}
        for k in ('frontal', 'pulgar', 'tres4'):
            m = Image.open(os.path.join(SUMIAGO, 'assets/videos-virales/mascota-%s.png' % k)).convert('RGBA')
            m = m.crop(m.getbbox()); h = s.masc[2]
            s.mascotas[k] = m.resize((int(m.width * h / m.height), h), Image.LANCZOS)
        s.logo = Image.open(os.path.join(SUMIAGO, 'assets/img/logo-sumiago.png')).convert('RGBA')
    def P(s, x, y): return (s.ox + x * s.s, s.oy + y * s.s)
    def R(s, x0, y0, x1, y1, dy=0): a = s.P(x0, y0); b = s.P(x1, y1); return (a[0], a[1] + dy, b[0], b[1] + dy)

def rr(d, box, r, fill, outline=None, w=0):
    x0, y0, x1, y1 = box
    if x1 - x0 < 2 or y1 - y0 < 2: return
    r = int(max(0, min(r, (x1 - x0) / 2 - 1, (y1 - y0) / 2 - 1)))  # Pillow 10.2 falla si el radio pasa de la mitad
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=w)

def texto_hl(d, cx, y, txt, size, a, maxw):
    """Texto centrado con *resaltado* en rojo; parte en 2 líneas si no cabe."""
    f = F(size)
    partes = []  # (palabra, resaltada, pegada a la anterior)
    trozos = txt.split('*')
    for i, p in enumerate(trozos):
        for j, w in enumerate(p.split(' ')):
            if w: partes.append((w, i % 2 == 1, j == 0 and i > 0 and bool(partes) and not trozos[i - 1].endswith(' ')))
    lineas, cur = [], []
    for w in partes:
        prueba = cur + [w]
        if cur and not w[2] and d.textlength(' '.join(x for x, _, _ in prueba), font=f) > maxw: lineas.append(cur); cur = [w]
        else: cur = prueba
    if cur: lineas.append(cur)
    for li, ln in enumerate(lineas):
        sp = d.textlength(' ', font=f)
        tot = sum(d.textlength(w, font=f) for w, _, _ in ln) + sp * sum(1 for k, (_, _, g) in enumerate(ln) if k and not g); x = cx - tot / 2
        for k, (w, hl, g) in enumerate(ln):
            if k and not g: x += sp
            d.text((x, y + li * size * 1.18), w, font=f, fill=mix(RED if hl else BLK, a)); x += d.textlength(w, font=f)

def pop(t, t0): e = ease((t - t0) / 0.35); return e, (1 - e) * 40

# ---------------- íconos ----------------
def x_roja(d, L, cx, cy, r, a):
    x, y = L.P(cx, cy); r *= L.s
    d.ellipse((x - r, y - r, x + r, y + r), fill=mix(RED, a))
    k = r * 0.45; w = max(3, int(r * 0.18))
    d.line((x - k, y - k, x + k, y + k), fill=WHT, width=w); d.line((x - k, y + k, x + k, y - k), fill=WHT, width=w)
def check(d, L, cx, cy, r, a, col=GRN):
    x, y = L.P(cx, cy); r *= L.s
    d.ellipse((x - r, y - r, x + r, y + r), fill=mix(col, a)); w = max(3, int(r * 0.2))
    d.line((x - r * .45, y, x - r * .1, y + r * .38, x + r * .5, y - r * .38), fill=WHT, width=w, joint='curve')
def termo(d, L, cx, top, h, a):
    s = L.s; x, y = L.P(cx, top); w = h * 0.34 * s; hh = h * s
    rr(d, (x - w / 2, y + hh * .14, x + w / 2, y + hh), int(w * .25), mix((63, 63, 70), a))
    rr(d, (x - w * .42, y, x + w * .42, y + hh * .17), int(w * .12), mix(RED, a))
    rr(d, (x - w / 2, y + hh * .45, x + w / 2, y + hh * .6), 0, mix((161, 161, 170), a))
def caja(d, L, cx, cy, r, a):
    x, y = L.P(cx, cy); r *= L.s
    d.rectangle((x - r * .6, y - r * .3, x + r * .6, y + r * .6), fill=mix((180, 130, 80), a))
    d.polygon([(x - r * .6, y - r * .3), (x - r * .3, y - r * .65), (x + r * .3, y - r * .65), (x + r * .6, y - r * .3)], fill=mix((205, 160, 110), a))
def camara(d, L, cx, cy, r, a):
    x, y = L.P(cx, cy); r *= L.s
    rr(d, (x - r * .7, y - r * .4, x + r * .7, y + r * .5), int(r * .15), mix(BLK, a))
    d.rectangle((x - r * .25, y - r * .55, x + r * .25, y - r * .4), fill=mix(BLK, a))
    d.ellipse((x - r * .28, y - r * .23, x + r * .28, y + r * .33), fill=mix(WHT, a))
    d.ellipse((x - r * .16, y - r * .11, x + r * .16, y + r * .21), fill=mix(BLK, a))
def lupa(d, L, cx, cy, r, a, col=GRY):
    x, y = L.P(cx, cy); r *= L.s; w = max(3, int(r * .22))
    d.ellipse((x - r * .6, y - r * .6, x + r * .3, y + r * .3), outline=mix(col, a), width=w)
    d.line((x + r * .2, y + r * .2, x + r * .65, y + r * .65), fill=mix(col, a), width=w)
def chip(d, L, x0, y0, txt, size, bg, fg, a, dy=0, icon=None):
    f = F(size * L.s); x, y = L.P(x0, y0); w = d.textlength(txt, font=f)
    pad = size * .5 * L.s; ic = size * 1.1 * L.s if icon else 0
    rr(d, (x, y + dy, x + w + pad * 2 + ic, y + dy + size * 1.55 * L.s), int(size * .78 * L.s), mix(bg, a))
    d.text((x + pad + ic, y + dy + size * .2 * L.s), txt, font=f, fill=mix(fg, a))
    if icon: icon((x + pad + ic / 2 - L.ox) / L.s - 6, (y + dy + size * .78 * L.s - L.oy) / L.s, size * .5, a)

# ---------------- escenas ----------------
def e_gancho(d, L, t, D):
    filas = [('Sin productos', lambda cx, cy, a: termo(d, L, cx, cy - 75, 150, a)),
             ('Sin inventario', lambda cx, cy, a: caja(d, L, cx, cy, 90, a)),
             ('Sin salir en cámara', lambda cx, cy, a: camara(d, L, cx, cy, 90, a))]
    for i, (txt, ic) in enumerate(filas):
        a, dy = pop(t, D * (0.06 + i * 0.16)); yy = 150 + i * 260
        if a <= 0: continue
        cx, cy = 150, yy + dy / L.s
        rr(d, L.R(40, yy - 110, 860, yy + 110, dy), int(40 * L.s), mix(LGR, a))
        ic(cx, cy, a); x_roja(d, L, cx + 60, cy + 60, 34, a)
        d.text(L.P(290, yy - 48 + dy / L.s), txt, font=F(70 * L.s), fill=mix(BLK, a))
    a, dy = pop(t, D * 0.62)
    if a > 0: chip(d, L, 165, 860, 'Quédate hasta el final', 52, YEL, BLK, a, dy)

def e_biblioteca(d, L, t, D):
    a, dy = pop(t, 0.1)
    rr(d, L.R(0, 20, 900, 140, dy), int(28 * L.s), mix(BLK, a))
    d.text(L.P(40, 46 + dy / L.s), 'Biblioteca de anuncios', font=F(54 * L.s), fill=mix(WHT, a))
    a2, dy2 = pop(t, D * 0.3)
    if a2 > 0:
        chip(d, L, 0, 180, 'Colombia', 40, RED, WHT, a2, dy2); chip(d, L, 270, 180, 'Todos los anuncios', 40, LGR, BLK, a2, dy2)
    a3, dy3 = pop(t, D * 0.45)
    if a3 > 0:
        rr(d, L.R(0, 300, 900, 410, dy3), int(55 * L.s), mix(WHT, a3), outline=mix((212, 212, 216), a3), w=max(2, int(4 * L.s)))
        lupa(d, L, 70, 355 + dy3 / L.s, 44, a3)
        n = int(len('termos') * ease((t - D * 0.5) / (D * 0.15)))
        d.text(L.P(130, 325 + dy3 / L.s), 'termos'[:n] + ('|' if int(t * 3) % 2 else ''), font=F(56 * L.s), fill=mix(BLK, a3))
    for i in range(3):
        a4, dy4 = pop(t, D * (0.68 + i * 0.08))
        if a4 <= 0: continue
        x0 = i * 310
        rr(d, L.R(x0, 470, x0 + 280, 960, dy4), int(26 * L.s), mix(WHT, a4), outline=mix((212, 212, 216), a4), w=max(2, int(3 * L.s)))
        rr(d, L.R(x0 + 20, 490, x0 + 260, 760, dy4), int(18 * L.s), mix(LGR, a4))
        termo(d, L, x0 + 140, 515 + dy4 / L.s, 220, a4)
        d.text(L.P(x0 + 24, 785 + dy4 / L.s), 'Anuncio', font=F(36 * L.s), fill=mix(BLK, a4))
        chip(d, L, x0 + 20, 860, 'Activo', 28, (220, 252, 231), GRN, a4, dy4)

def mes(d, L, x0, txt, sub, a, dy, col):
    rr(d, L.R(x0, 120, x0 + 330, 470, dy), int(34 * L.s), mix(WHT, a), outline=mix((212, 212, 216), a), w=max(2, int(4 * L.s)))
    rr(d, L.R(x0, 120, x0 + 330, 230, dy), int(34 * L.s), mix(col, a))
    f = F(50 * L.s); w = d.textlength(txt, font=f); x, y = L.P(x0 + 165, 145)
    d.text((x - w / 2, y + dy), txt, font=f, fill=mix(WHT, a))
    f = F(40 * L.s)
    for i, ln in enumerate(sub.split('\n')):
        w = d.textlength(ln, font=f); x, y = L.P(x0 + 165, 280 + i * 55)
        d.text((x - w / 2, y + dy), ln, font=f, fill=mix(BLK, a))

def e_temporada(d, L, t, D):
    a, dy = pop(t, 0.15); mes(d, L, 40, 'DICIEMBRE', 'Navidad\n(ya cierra)', a, dy, BLK)
    a2, dy2 = pop(t, D * 0.38)
    if a2 > 0:
        x, y = L.P(410, 295); k = 50 * L.s
        d.polygon([(x - k * .4, y - k * .6), (x + k * .6, y), (x - k * .4, y + k * .6)], fill=mix(RED, a2))
        mes(d, L, 530, 'ENERO', 'Temporada\nescolar', a2, dy2, RED)
    for i, txt in enumerate(['Kits escolares', 'Juegos didácticos']):
        a3, dy3 = pop(t, D * (0.6 + i * 0.13))
        if a3 > 0:
            rr(d, L.R(120, 580 + i * 170, 780, 710 + i * 170, dy3), int(40 * L.s), mix(LGR, a3))
            check(d, L, 190, 645 + i * 170 + dy3 / L.s, 40, a3)
            d.text(L.P(260, 610 + i * 170 + dy3 / L.s), txt, font=F(56 * L.s), fill=mix(BLK, a3))

def e_comision(d, L, t, D):
    a, dy = pop(t, 0.1)
    rr(d, L.R(140, 20, 760, 800, dy), int(40 * L.s), mix(WHT, a), outline=mix((212, 212, 216), a), w=max(2, int(4 * L.s)))
    rr(d, L.R(170, 50, 730, 400, dy), int(28 * L.s), mix(LGR, a))
    termo(d, L, 450, 80 + dy / L.s, 290, a)
    d.text(L.P(180, 420 + dy / L.s), 'Termo de acero 1 L', font=F(46 * L.s), fill=mix(BLK, a))
    d.text(L.P(180, 480 + dy / L.s), 'COP 45.000', font=F(54 * L.s), fill=mix(RED, a))
    a2, dy2 = pop(t, D * 0.32)
    if a2 > 0: chip(d, L, 180, 565, 'Gana comisión 10 %', 40, (220, 252, 231), GRN, a2, dy2)
    a3, dy3 = pop(t, D * 0.5)
    if a3 > 0:
        rr(d, L.R(180, 670, 720, 770, dy3), int(30 * L.s), mix(RED, a3))
        f = F(44 * L.s); w = d.textlength('Compartir enlace', font=f); x, y = L.P(450, 690)
        d.text((x - w / 2, y + dy3), 'Compartir enlace', font=f, fill=mix(WHT, a3))
    a4, _ = pop(t, D * 0.7)
    if a4 > 0:
        b = math.sin(t * 5) * 12 * L.s; x, y = L.P(770, 180); r = 85 * L.s
        d.ellipse((x - r, y - r + b, x + r, y + r + b), fill=mix(YEL, a4))
        f = F(56 * L.s); w = d.textlength('+10%', font=f); d.text((x - w / 2, y - 38 * L.s + b), '+10%', font=f, fill=mix(BLK, a4))
        chip(d, L, 160, 860, 'Sin comprar inventario', 48, BLK, WHT, a4)

def e_ia(d, L, t, D):
    a, dy = pop(t, 0.1)
    rr(d, L.R(280, 10, 640, 760, dy), int(56 * L.s), mix(BLK, a))
    rr(d, L.R(305, 60, 615, 735, dy), int(34 * L.s), mix(WHT, a))
    p = ease((t - D * 0.35) / (D * 0.35))
    x0, y0, x1, y1 = L.R(330, 110, 590, 520, dy)
    rr(d, (x0, y0, x1, y1), int(22 * L.s), mix(LGR, a))
    if p > 0:
        yy = y0 + (y1 - y0) * p
        d.rectangle((x0, y0, x1, yy), fill=mix((254, 226, 226), a))
        if p >= 1: termo(d, L, 460, 150 + dy / L.s, 330, a)
    f = F(40 * L.s); txt = '¡Listo!' if p >= 1 else 'Creando…'
    w = d.textlength(txt, font=f); x, y = L.P(460, 560); d.text((x - w / 2, y + dy), txt, font=f, fill=mix(GRN if p >= 1 else GRY, a))
    a2, dy2 = pop(t, D * 0.2)
    if a2 > 0:
        x, y = L.P(460, 660); r = 46 * L.s; g = (math.sin(t * 6) + 1) * 6 * L.s
        d.ellipse((x - r - g, y - r - g + dy2, x + r + g, y + r + g + dy2), fill=mix((254, 202, 202), a2))
        d.ellipse((x - r, y - r + dy2, x + r, y + r + dy2), fill=mix(RED, a2))
        f = F(40 * L.s); w = d.textlength('IA', font=f); d.text((x - w / 2, y - 27 * L.s + dy2), 'IA', font=f, fill=WHT)
    a3, dy3 = pop(t, D * 0.05)
    if a3 > 0:
        camara(d, L, 110, 870 + dy3 / L.s, 95, a3); x_roja(d, L, 165, 920 + dy3 / L.s, 32, a3)
        d.text(L.P(240, 830 + dy3 / L.s), 'Sin salir en cámara', font=F(58 * L.s), fill=mix(BLK, a3))

def e_prueba(d, L, t, D):
    filas = [('Termo', 3, 0.12), ('Kit escolar', 12, 0.24)]
    for i, (nom, n, t0) in enumerate(filas):
        a, dy = pop(t, D * t0); y0 = 30 + i * 230
        if a <= 0: continue
        rr(d, L.R(0, y0, 900, y0 + 190, dy), int(36 * L.s), mix(LGR, a))
        d.text(L.P(40, y0 + 60 + dy / L.s), nom, font=F(56 * L.s), fill=mix(BLK, a))
        k = max(0, min(n, int(n * ease((t - D * (t0 + .05)) / (D * .2)))))
        chip(d, L, 520, y0 + 50, f'{k} mensajes', 42, (37, 211, 102), WHT, a, dy)
    a2, dy2 = pop(t, D * 0.42)
    if a2 > 0: chip(d, L, 640, 458, '¡Ganador!', 36, YEL, BLK, a2, dy2)
    a3, dy3 = pop(t, D * 0.55)
    if a3 > 0:
        rr(d, L.R(0, 520, 900, 690, dy3), int(36 * L.s), mix(BLK, a3))
        d.text(L.P(40, 565 + dy3 / L.s), 'Prueba con poco y luego invierte', font=F(46 * L.s), fill=mix(WHT, a3))
    a4, dy4 = pop(t, D * 0.78)
    if a4 > 0:
        rr(d, L.R(120, 760, 780, 900, dy4), int(40 * L.s), mix((254, 226, 226), a4))
        x_roja(d, L, 190, 830 + dy4 / L.s, 42, a4)
        d.text(L.P(260, 795 + dy4 / L.s), 'Promocionar = caro', font=F(54 * L.s), fill=mix(RED, a4))

def e_cierre(d, L, t, D, im):
    a, dy = pop(t, 0.05)
    lw = int(560 * L.s); lg = L.logo.resize((lw, int(lw * L.logo.height / L.logo.width)), Image.LANCZOS)
    if a > 0.05:
        x, y = L.P(450, 40); lg2 = lg.copy(); lg2.putalpha(lg.getchannel('A').point(lambda v: int(v * a)))
        im.paste(lg2, (int(x - lw / 2), int(y + dy)), lg2)
    a2, dy2 = pop(t, D * 0.2)
    if a2 > 0:
        rr(d, L.R(70, 380, 830, 540, dy2), int(80 * L.s), mix(RED, a2))
        f = F(48 * L.s); txt = 'Visita el enlace de mi perfil'; w = d.textlength(txt, font=f); x, y = L.P(450, 428)
        d.text((x - w / 2, y + dy2), txt, font=f, fill=mix(WHT, a2))
        b = abs(math.sin(t * 4)) * 30 * L.s; x, y = L.P(450, 640); k = 90 * L.s
        d.polygon([(x, y - k - b), (x + k, y - b), (x + k * .4, y - b), (x + k * .4, y + k * 1.2 - b), (x - k * .4, y + k * 1.2 - b), (x - k * .4, y - b), (x - k, y - b)], fill=mix(BLK, a2))

ESC = {'gancho': e_gancho, 'biblioteca': e_biblioteca, 'temporada': e_temporada, 'comision': e_comision, 'ia': e_ia, 'prueba': e_prueba}
MASC = {'gancho': 'frontal', 'cierre': 'pulgar'}

def frame(L, esc, t, D):
    im = L.bg.copy(); d = ImageDraw.Draw(im)
    subs = esc['sub']; k = min(len(subs) - 1, int(t / D * len(subs))); t0 = k * D / len(subs)
    a, dy = pop(t, t0)
    x0, y0, x1, _ = L.cap
    texto_hl(d, (x0 + x1) / 2, y0 + dy, subs[k], L.cs, a, x1 - x0)
    if esc['tipo'] == 'cierre': e_cierre(d, L, t, D, im)
    else: ESC[esc['tipo']](d, L, t, D)
    m = L.mascotas[MASC.get(esc['tipo'], 'tres4')]
    bx, by, _ = L.masc; b = int(math.sin(t * 2.2) * 8)
    im.paste(m, (int(bx), int(by - m.height + b)), m)
    f = F(30 if L.v else 26); txt = '@sumiagolatam  ·  sumiago.com'
    d.text((40 if L.v else 60, L.pie - 10), txt, font=f, fill=(161, 161, 170))
    return im

def tiempos(key):
    D, audios = [], []
    for e in G['escenas']:
        if key:
            f = voz(e['voz'], key, G['voz']); audios.append(f); D.append(duracion(f) + 0.45)
        else:
            audios.append(None); D.append(len(e['voz'].split()) / 2.6 + 0.45)
    D[-1] += 1.0
    return D, audios

def render(W, H, D, nombre):
    Lx = L(W, H); out = os.path.join(SALIDA, nombre)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for e, dur in zip(G['escenas'], D):
        for i in range(int(round(dur * FPS))): ff.stdin.write(frame(Lx, e, i / FPS, dur).tobytes())
    ff.stdin.close()
    if ff.wait(): sys.exit('ffmpeg falló')
    return out

def audio(D, audios):
    out = os.path.join(SALIDA, 'audio.m4a'); tot = sum(D)
    ins, fil = [], []
    for i, (f, dur) in enumerate(zip(audios, D)):
        ins += ['-i', f] if f else ['-f', 'lavfi', '-t', f'{dur:.3f}', '-i', 'anullsrc=r=44100:cl=mono']
        fil.append(f'[{i}]aresample=44100,aformat=channel_layouts=mono,apad=whole_dur={dur:.3f},atrim=0:{dur:.3f}[v{i}]')
    n = len(D)
    # música propia sintetizada (acordes C-G-Am-F con pulso suave), sin derechos
    def nota(fr): return f'sin(2*PI*{fr}*t)'
    acordes = [(261.63, 329.63, 392.0), (196.0, 246.94, 293.66), (220.0, 261.63, 329.63), (174.61, 220.0, 261.63)]
    expr = '+'.join(f'if(between(mod(t\\,8)\\,{2*i}\\,{2*i+2})\\,{"+".join(nota(x) for x in c)}\\,0)' for i, c in enumerate(acordes))
    ins += ['-f', 'lavfi', '-t', f'{tot:.3f}', '-i', f"aevalsrc=0.06*({expr})*(0.55+0.45*exp(-4*mod(t\\,0.5))):s=44100"]
    fil.append(''.join(f'[v{i}]' for i in range(n)) + f'concat=n={n}:v=0:a=1[voz]')
    fil.append(f'[{n}]afade=t=in:d=1,afade=t=out:st={tot-2:.3f}:d=2,volume=0.55[mus]')
    fil.append('[voz][mus]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', ';'.join(fil), '-map', '[a]', '-c:a', 'aac', '-b:a', '160k', out], check=True)
    return out

def main():
    for x in ('ffmpeg', 'ffprobe'):
        if not shutil.which(x): sys.exit('Falta ffmpeg: apt-get install -y ffmpeg')
    os.makedirs(SALIDA, exist_ok=True)
    if '--frames' in ARG:
        D, _ = tiempos('')
        for W, H, tag in ((1080, 1920, 'v'), (1920, 1080, 'h')):
            Lx = L(W, H)
            for i, (e, dur) in enumerate(zip(G['escenas'], D)):
                frame(Lx, e, dur * 0.92, dur).save(os.path.join(SALIDA, f'f{tag}{i}.jpg'), quality=85)
        print('Frames en', SALIDA); return
    key = '' if '--sin-voz' in ARG else env('FISH_AUDIO_API_KEY')
    if not key and '--sin-voz' not in ARG: sys.exit('No encontré FISH_AUDIO_API_KEY en ~/bt_agentes/.env (o usa --sin-voz)')
    D, audios = tiempos(key)
    print('Duración: %.1f s' % sum(D), flush=True)
    a = audio(D, audios)
    for W, H, tipo in ((1080, 1920, 'movil'), (1920, 1080, 'pc')):
        v = render(W, H, D, f'video-{tipo}.mp4')
        final = os.path.join(SALIDA, f'dia-{DIA}-{tipo}.mp4')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', v, '-i', a, '-map', '0:v', '-map', '1:a', '-c', 'copy', '-shortest', '-movflags', '+faststart', final], check=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '2.5', '-i', final, '-frames:v', '1', '-q:v', '3', final[:-4] + '.jpg'], check=True)
        print('Listo:', final, flush=True)
        if '--publicar' in ARG:
            dst = os.path.join(SUMIAGO, 'app/uploads/tareas', 'videos-' + tipo); os.makedirs(dst, exist_ok=True)
            shutil.copy(final, os.path.join(dst, f'dia-{DIA}.mp4')); shutil.copy(final[:-4] + '.jpg', os.path.join(dst, f'dia-{DIA}.jpg'))
            print('Publicado en Tareas Diarias:', os.path.join(dst, f'dia-{DIA}.mp4'), flush=True)

if __name__ == '__main__':
    main()
