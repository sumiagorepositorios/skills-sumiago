import sys, os, math, subprocess, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps
from base import W, H, FPS, BLACK, BOLD, MED, clamp, prog, eo, eio, back, font, text_layer, put, add_glow

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
U = os.path.join(RAIZ, "material") + os.sep
FR = os.path.join(os.getcwd(), "vframes") + os.sep
# Cuadros de los 3 videos del cliente (se extraen una sola vez en la carpeta de trabajo)
for _tag in ("fachada", "bodega", "ekos"):
    _d = FR + _tag
    if not glob.glob(_d + "/*.jpg"):
        os.makedirs(_d, exist_ok=True)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", U + f"video-{_tag}.mp4", "-vf", "fps=30,scale=1080:-2:flags=lanczos", "-q:v", "3", _d + "/%04d.jpg"], check=True)
AMBER = (236, 150, 58); CREAM = (244, 236, 222); DARK = (22, 20, 18); WHITE = (255, 255, 255); WA = (37, 211, 102)
_cache = {}

def img(n):
    if n not in _cache: _cache[n] = Image.open(U + n).convert("RGB")
    return _cache[n]

def cover(im, w=W, h=H, s=1.0, crop=True):
    r = max(w / im.width, h / im.height) * s
    im = im.resize((int(im.width * r + 0.5), int(im.height * r + 0.5)), Image.BILINEAR)
    if crop and s == 1.0:
        x, y = (im.width - w) // 2, (im.height - h) // 2; im = im.crop((x, y, x + w, y + h))
    return im

KB = {}
def kb(name, t, dur, z0=1.0, z1=1.12, dx=0.0, dy=0.0, src=None):
    """Ken Burns sobre una foto que cubre todo el cuadro."""
    if name not in KB: KB[name] = cover(src or img(name), W, H, 1.18)
    big = KB[name]; p = eio(clamp(t / dur)); z = z0 + (z1 - z0) * p
    ww, hh = W * 1.18 / z, H * 1.18 / z
    cx = big.width / 2 + dx * (p - 0.5) * (big.width - ww); cy = big.height / 2 + dy * (p - 0.5) * (big.height - hh)
    cx = min(max(cx, ww / 2), big.width - ww / 2); cy = min(max(cy, hh / 2), big.height - hh / 2)
    return big.resize((W, H), Image.BILINEAR, box=(cx - ww / 2, cy - hh / 2, cx + ww / 2, cy + hh / 2)).convert("RGBA")

BLURBG = {}
def fitblur(name, im, t, dur, z1=1.06, cy=None):
    """Imagen que no es 9:16: fondo desenfocado + imagen nítida a lo ancho."""
    if name not in BLURBG:
        BLURBG[name] = cover(im, W, H).filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.55))
    f = BLURBG[name].copy().convert("RGBA")
    z = 1 + (z1 - 1) * eio(clamp(t / dur)); w = int(W * z); h = int(im.height * w / im.width)
    put(f, im.resize((w, h), Image.BILINEAR).convert("RGBA"), W / 2, cy or H / 2)
    return f

def vframe(tag, t):
    fs = VF.setdefault(tag, sorted(glob.glob(FR + tag + "/*.jpg")))
    return Image.open(fs[min(len(fs) - 1, int(t * FPS))]).convert("RGB")
VF = {}

SH = {}
def tx(text, size, col=WHITE, path=BLACK):
    k = (text, size, col, path)
    if k not in SH:
        l = text_layer(text, size, col, path=path)
        pad = 40; c = Image.new("RGBA", (l.width + pad * 2, l.height + pad * 2), (0, 0, 0, 0))
        s = Image.new("RGBA", l.size, (0, 0, 0, 0)); s.putalpha(l.getchannel("A").point(lambda a: int(a * 0.75)))
        c.alpha_composite(s, (pad + 4, pad + 8)); c = c.filter(ImageFilter.GaussianBlur(9))
        c.alpha_composite(l, (pad, pad)); SH[k] = c
    return SH[k]

PL = {}
def pill(text, size, bg=AMBER, fg=DARK, padx=46, pady=24):
    k = (text, size, bg, fg)
    if k not in PL:
        f = font(BLACK, size); bb = f.getbbox(text); w = bb[2] - bb[0] + padx * 2; h = bb[3] - bb[1] + pady * 2
        im = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((30, 30, 30 + w, 30 + h), 22, fill=bg + (255,))
        im = add_glow(im, bg, 22, 0.5); d = ImageDraw.Draw(im)
        d.text((30 + padx - bb[0], 30 + pady - bb[1]), text, font=f, fill=fg + (255,)); PL[k] = im
    return PL[k]

def pop(f, layer, x, y, t, t0, dur=0.35, alpha=1.0):
    a = prog(t, t0, t0 + dur)
    if a > 0: put(f, layer, x, y, scale=0.55 + 0.45 * back(a), alpha=clamp(a * 2.5) * alpha)

def rise(f, layer, x, y, t, t0, dur=0.35, alpha=1.0):
    a = eo(prog(t, t0, t0 + dur))
    if a > 0: put(f, layer, x, y + (1 - a) * 50, alpha=a * alpha)

def shade(f, top=0.0, bottom=0.55, y0=0.45):
    if ("sh", top, bottom, y0) not in SH:
        g = np.zeros((H, 1), np.float32); yy = np.arange(H) / H
        g[:, 0] = np.clip(top * (1 - yy / 0.3), 0, 1) + np.clip(bottom * (yy - y0) / (1 - y0), 0, 1)
        a = (np.clip(g, 0, 0.9) * 255).astype(np.uint8)
        m = Image.new("RGBA", (W, H), (0, 0, 0, 0)); m.putalpha(Image.fromarray(np.repeat(a, W, 1))); SH[("sh", top, bottom, y0)] = m
    f.alpha_composite(SH[("sh", top, bottom, y0)])

def flash(f, t, t0, d=0.2):
    a = 1 - prog(t, t0, t0 + d)
    if 0 < a < 1 or (t >= t0 and a == 1):
        w = Image.new("RGBA", (W, H), (255, 255, 255, int(200 * a))); f.alpha_composite(w)

# logo Arte en Piedra (blanco sobre gris del afiche de la línea de productos)
def _logo():
    im = img("linea-productos.jpg").crop((415, 70, 830, 180)); a = np.asarray(im.convert("L"), np.float32)
    al = np.clip((a - 120) / 90, 0, 1) * 255
    lg = Image.new("RGBA", im.size, (255, 255, 255, 0)); lg.putalpha(Image.fromarray(al.astype(np.uint8)))
    return lg.resize((im.width * 2, im.height * 2), Image.LANCZOS)
LOGO = _logo()

# ---------- escenas ----------
PLAIN = None
def s1(t):  # ¿Paredes aburridas? -> pared de piedra
    global PLAIN
    if PLAIN is None:
        rng = np.random.default_rng(3); n = rng.normal(0, 4, (H // 4, W // 4)).astype(np.float32)
        n = np.asarray(Image.fromarray(n).resize((W, H), Image.BICUBIC)); b = np.dstack([224 + n, 222 + n, 216 + n])
        PLAIN = Image.fromarray(np.clip(b, 0, 255).astype(np.uint8)).convert("RGBA")
    stone = kb("s1", max(0, t - 1.6), 3.0, 1.12, 1.0, src=img("pared-beige.jpg"))
    f = PLAIN.copy()
    rise(f, tx("¿TUS PAREDES", 104, (60, 58, 56)), W / 2, 820, t, 0.05)
    rise(f, tx("SE VEN ABURRIDAS?", 92, (60, 58, 56)), W / 2, 950, t, 0.25)
    p = eio(prog(t, 1.7, 2.35))
    if p > 0:
        x = int(W * p); m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle((0, 0, x, H), fill=255)
        f.paste(stone, (0, 0), m)
        if p < 1:
            e = Image.new("RGBA", (60, H), AMBER + (255,)); e = add_glow(e, AMBER, 30, 0.8); put(f, e, x, H / 2)
    if t > 2.0:
        shade(f, 0.0, 0.75, 0.35)
        pop(f, tx("DALES VIDA", 130), W / 2, 1300, t, 2.2)
        pop(f, pill("CON PIEDRA", 96), W / 2, 1470, t, 2.45)
    return f

def s2(t):  # Somos Arte en Piedra, fabricantes
    f = fitblur("fach", vframe("fachada", t), t, 7.2, 1.0, cy=1000)
    shade(f, 0.7, 0.8, 0.5)
    pop(f, LOGO, W / 2, 230, t, 0.15, 0.45)
    pop(f, pill("FABRICANTES", 104), W / 2, 420, t, 1.4)
    rise(f, tx("Del molde a tu pared", 82), W / 2, 1560, t, 2.9)
    pop(f, pill("SIN INTERMEDIARIOS", 70, CREAM, DARK), W / 2, 1720, t, 4.4)
    return f

def s3(t):  # inventario listo
    f = cover(vframe("bodega", t), W, H).convert("RGBA")
    shade(f, 0.0, 0.85, 0.4); flash(f, t, 0)
    pop(f, tx("INVENTARIO", 140), W / 2, 1330, t, 0.15)
    pop(f, pill("LISTO PARA DESPACHO", 76), W / 2, 1500, t, 0.9)
    return f

def s4(t):  # Ekos
    f = cover(vframe("ekos", t), W, H).convert("RGBA")
    d = ImageDraw.Draw(f); band = Image.new("RGBA", (W, 640), DARK + (235,)); f.alpha_composite(band, (0, H - 640))
    put(f, Image.new("RGBA", (W, 8), AMBER + (255,)), W / 2, H - 640)
    pop(f, tx("EKOS", 170, AMBER), W / 2, 1400, t, 0.2)
    pop(f, pill("LA MÁS VENDIDA", 62, CREAM, DARK), W / 2, 1530, t, 1.0)
    rise(f, tx("Elegancia y diseño rústico", 62, WHITE, BOLD), W / 2, 1640, t, 3.1)
    for i, (nm, c, t0) in enumerate([("DARK", (40, 40, 42), 5.45), ("BEIGE", (214, 196, 160), 6.25), ("GRIS", (150, 152, 156), 6.75)]):
        pop(f, pill(nm, 54, c, WHITE if i == 0 else DARK, 36, 18), W / 2 + (i - 1) * 300, 1780, t, t0)
    return f

def s5(t):  # Listón, Quebracho, Irregular
    if t < 3.55:
        lu = img("linea-productos.jpg").crop((40, 680, 1240, 1140))
        f = fitblur("line", lu, t, 3.5, 1.08, cy=880)
        shade(f, 0.5, 0.75, 0.55)
        rise(f, tx("TAMBIÉN TENEMOS", 76), W / 2, 330, t, 0.05)
        pop(f, pill("LISTÓN BEIGE", 80, (220, 198, 168), DARK), W / 2, 1380, t, 1.3)
        pop(f, pill("QUEBRACHO CAFÉ", 80, (150, 96, 70), WHITE), W / 2, 1560, t, 2.3)
    else:
        u = t - 3.55
        f = fitblur("irr", img("irregular-rock.jpg").crop((0, 200, 1280, 1520)), u, 1.75, 1.08, cy=880)
        flash(f, u, 0); shade(f, 0, 0.7, 0.55)
        pop(f, pill("IRREGULAR ROCK", 88), W / 2, 1650, u, 0.05)
    return f

SPACES = [(0.0, "fachada.jpg", "FACHADAS", 0.0, 0.3), (1.25, "bano.jpg", "BAÑOS", 0.6, 0.0),
          (2.1, "cocina.jpg", "COCINAS", 0.0, 0.2), (2.8, "barra.jpg", "BARRAS", 0.0, -0.3),
          (3.4, "muro-jardin.jpg", "MUROS DE JARDÍN", 0.4, 0.0)]
def s6(t):  # espacios
    k = max(i for i, s in enumerate(SPACES) if t >= s[0]); t0, n, lab, dx, dy = SPACES[k]
    end = SPACES[k + 1][0] if k + 1 < len(SPACES) else 9.0
    f = kb(n, t - t0, end - t0, 1.03, 1.15, dx, dy); flash(f, t, t0, 0.15)
    shade(f, 0.0, 0.7, 0.5)
    if t > 5.0: f.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(130 * prog(t, 5.0, 5.3)))))
    pop(f, pill(lab, 92), W / 2, 1450, t, t0 + 0.05, 0.25)
    if t > 5.0:
        pop(f, tx("¡SE VE", 120), W / 2, 680, t, 5.15)
        pop(f, tx("ESPECTACULAR!", 120, AMBER), W / 2, 830, t, 5.45)
        rise(f, tx("en cualquier espacio", 66, WHITE, BOLD), W / 2, 960, t, 6.3)
    return f

TILES = [("detalle-beige.jpg", (0, 300, 720, 1000)), ("pared-mixta.jpg", (100, 500, 800, 1200)),
         ("pared-roja.jpg", (300, 150, 1300, 1150)), ("pared-cafe.jpg", (0, 300, 440, 740))]
TL = []
def s7(t):  # otro color
    if not TL:
        for n, b in TILES: TL.append(ImageOps.fit(img(n).crop(b), (500, 620), Image.LANCZOS).convert("RGBA"))
    f = Image.new("RGBA", (W, H), DARK + (255,))
    for i, tl in enumerate(TL):
        x = W / 2 + (-260 if i % 2 == 0 else 260); y = 960 + (-322 if i < 2 else 322)
        pop(f, tl, x, y, t, 0.2 + 0.22 * i, 0.4)
    shade(f, 0.85, 0.85, 0.6)
    pop(f, tx("¿OTRO COLOR?", 120), W / 2, 190, t, 0.1)
    pop(f, pill("TE LO FABRICAMOS", 82), W / 2, 1700, t, 1.7)
    rise(f, tx("a tu gusto", 76, WHITE, BOLD), W / 2, 1810, t, 2.4)
    rise(f, tx("*Aplican términos y condiciones", 34, (200, 200, 200), MED), W / 2, 1885, t, 2.6)
    return f

TEX = None
def s8(t):  # 32 piezas = 1 m2
    global TEX
    if TEX is None: TEX = ImageOps.fit(img("pared-cafe.jpg").crop((0, 300, 440, 1300)), (840, 840)).convert("RGBA")
    f = Image.new("RGBA", (W, H), DARK + (255,))
    x0, y0, S = 120, 520, 840
    d = ImageDraw.Draw(f); d.rectangle((x0 - 6, y0 - 6, x0 + S + 6, y0 + S + 6), outline=AMBER + (255,), width=6)
    n = min(32, int(prog(t, 0.3, 2.6) * 32 + 0.999)) if t > 0.3 else 0
    for i in range(n):
        r, c = divmod(i, 4); sh = 105 if r % 2 else 0; w = S / 4
        bx = x0 + c * w - sh * (r % 2) + (0 if r % 2 == 0 else 0); by = y0 + r * S / 8
        box = (int(c * w), int(r * S / 8), int(c * w + w), int(r * S / 8 + S / 8))
        f.alpha_composite(TEX.crop(box), (x0 + box[0], y0 + box[1]))
        ImageDraw.Draw(f).rectangle((x0 + box[0], y0 + box[1], x0 + box[2] - 1, y0 + box[3] - 1), outline=(10, 10, 10, 255), width=3)
    put(f, tx(f"{n}", 200, AMBER), W / 2 - 150, 1600)
    put(f, tx("PIEZAS", 90), W / 2 + 160, 1615)
    rise(f, tx("= 1 m²", 140), W / 2, 330, t, 2.4)
    rise(f, tx("CON SOLO", 70, CREAM, BOLD), W / 2, 200, t, 0.05)
    return f

def s9(t):  # el lujo
    f = fitblur("lujo", img("el-lujo.jpg").crop((0, 0, 1280, 1300)), t, 3.4, 1.07, cy=H / 2)
    shade(f, 0, 0.4, 0.7); flash(f, t, 0)
    return f

def s10(t):  # CTA
    f = fitblur("cta", img("linea-productos.jpg").crop((0, 640, 1280, 1180)), 0, 1, 1.0, cy=1050)
    shade(f, 0.6, 0.6, 0.6)
    pop(f, LOGO, W / 2, 330, t, 0.1, 0.45)
    rise(f, tx("ESCRÍBENOS", 110), W / 2, 560, t, 0.2)
    pulse = 1 + 0.04 * math.sin(max(0, t - 1.5) * 5)
    a = prog(t, 0.8, 1.2)
    if a > 0: put(f, pill("WhatsApp  311 750 8997", 78, WA, WHITE, 50, 30), W / 2, 1450, scale=(0.55 + 0.45 * back(a)) * pulse, alpha=clamp(a * 2.5))
    rise(f, tx("Transforma tu espacio", 84), W / 2, 1640, t, 5.2)
    pop(f, pill("HOY", 84), W / 2, 1790, t, 6.2)
    return f

DURS = [4.3, 7.2, 3.6, 8.0, 5.3, 9.0, 4.9, 4.2, 3.4, 8.5]
SCENES = [(f"{i + 1:02d}", d, fn) for i, (d, fn) in enumerate(zip(DURS, [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]))]

def render(idx):
    name, dur, fn = SCENES[idx]
    OUTD = os.path.join(os.getcwd(), "out"); os.makedirs(OUTD, exist_ok=True); out = os.path.join(OUTD, f"{name}.mp4"); tmp = out.replace(".mp4", ".tmp.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for k in range(int(round(dur * FPS))):
        p.stdin.write(fn(k / FPS).convert("RGB").tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, out)
    return name

if __name__ == "__main__":
    if sys.argv[1] == "preview":
        ims = []
        for spec in sys.argv[2:]:
            i, t = spec.split("@"); ims.append(SCENES[int(i)][2](float(t)).convert("RGB").resize((360, 640)))
        c = Image.new("RGB", (360 * len(ims), 640))
        for k, im in enumerate(ims): c.paste(im, (k * 360, 0))
        c.save("prueba.jpg", quality=88)
    else:
        from multiprocessing import Pool
        with Pool(4) as pool:
            for nm in pool.imap_unordered(render, range(len(SCENES))): print("done", nm, flush=True)
