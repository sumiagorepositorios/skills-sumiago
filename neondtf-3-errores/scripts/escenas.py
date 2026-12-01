import sys, os, math, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from base import (W, H, FPS, BLACK, BOLD, MED, BG, CYAN, MAG, LIME, WHITE, RED, clamp, prog, eo, eio, back, font,
                    add_glow, text_layer, put, pill, bg_frame, flash, CHECK, logo, make_design, photo_bg, halftone, DS)
from base2 import tint, stamp, slam

TEMPO = 1.06
def V(x): return 0.15 + x / TEMPO
GRAY = (170, 175, 190)
GREEN = (60, 205, 95)

# ---------- diseños ----------
D = make_design()
P = 440  # tamaño del estampado en la camiseta
def sq(im): return im.resize((P, P), Image.LANCZOS)
pb = photo_bg(DS); WITHBG = pb.copy(); WITHBG.alpha_composite(D)
CLEAN = D
PIX = D.resize((44, 44), Image.BILINEAR).resize((DS, DS), Image.NEAREST)
ga = D.getchannel("A").filter(ImageFilter.MaxFilter(41)).filter(ImageFilter.GaussianBlur(38))
GL = Image.new("RGBA", D.size, MAG + (0,)); GL.putalpha(ga)
rng = np.random.default_rng(4)
noise = Image.fromarray((rng.random((DS // 8, DS // 8)) * 255).astype(np.uint8)).resize((DS, DS), Image.BICUBIC).filter(ImageFilter.GaussianBlur(6))
gaa = np.asarray(ga, np.float32) / 255; nz = np.asarray(noise, np.float32) / 255
blot = np.where((gaa * (0.55 + nz)) > 0.42, 235, 0).astype(np.uint8)
BL = Image.new("RGBA", D.size, (255, 150, 225, 0)); BL.putalpha(Image.fromarray(blot).filter(ImageFilter.GaussianBlur(1.5)))
BLOTCHY = Image.alpha_composite(BL, D)
HALF = Image.alpha_composite(halftone(GL, 15), D)
V_ = {k: np.asarray(sq(v)).copy() for k, v in dict(withbg=WITHBG, clean=CLEAN, pix=PIX, blotchy=BLOTCHY, half=HALF).items()}

# ---------- camiseta ----------
def make_shirt():
    sw, sh = 1000, 1060
    m = Image.new("L", (sw, sh), 0); d = ImageDraw.Draw(m)
    pts = [(300, 40), (400, 10), (440, 60), (500, 80), (560, 60), (600, 10), (700, 40), (990, 290), (850, 470), (790, 420), (790, 1050), (210, 1050), (210, 420), (150, 470), (10, 290)]
    d.polygon(pts, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(2))
    yy, xx = np.mgrid[0:sh, 0:sw].astype(np.float32)
    base = np.array([34, 35, 42], np.float32)
    shade = 1 + 0.18 * np.exp(-((xx - 500) ** 2) / (2 * 260 ** 2)) - 0.12 * (yy / sh)
    fold = 0.06 * np.sin(xx / 37 + yy / 90) * np.exp(-((yy - 750) ** 2) / (2 * 260 ** 2))
    rgb = np.clip(base[None, None, :] * (shade + fold)[..., None], 0, 255)
    rgb += rng.normal(0, 2.5, rgb.shape)
    im = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).convert("RGBA"); im.putalpha(m)
    dd = ImageDraw.Draw(im)
    dd.arc((400, -40, 600, 120), 20, 160, fill=(22, 22, 28, 255), width=16)
    return add_glow(im, CYAN, 40, 0.25)
SHIRT = make_shirt()
SCX, SCY = W / 2, 1060           # centro de la camiseta en pantalla
PCX, PCY = W / 2, 980            # centro del estampado

def print_layer(before, after=None, sl=0.0):
    arr = V_[before].copy()
    x = 0
    if after is not None and sl > 0:
        x = int(P * sl); arr[:, :x] = V_[after][:, :x]
    im = Image.fromarray(arr, "RGBA")
    if after is not None and 0 < sl < 1:
        ImageDraw.Draw(im).rectangle((x - 3, 0, x + 3, P), fill=(255, 255, 255, 255))
    return im

def draw_shirt(f, before, after=None, sl=0.0, a=1.0, scale_print=1.0):
    put(f, SHIRT, SCX, SCY, scale=0.95 + 0.05 * a, alpha=a)
    put(f, print_layer(before, after, sl), PCX, PCY, scale=scale_print * (0.95 + 0.05 * a), alpha=a)

def lens(f, tx, ty, lx, ly, a, zoom=3.0, r=200):
    if a <= 0: return
    rr = int(r / zoom)
    src = f.crop((int(tx - rr), int(ty - rr), int(tx + rr), int(ty + rr))).resize((2 * r, 2 * r), Image.NEAREST)
    m = Image.new("L", (2 * r, 2 * r), 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255)
    L = Image.new("RGBA", (2 * r + 80, 2 * r + 80), (0, 0, 0, 0)); L.paste(src, (40, 40), m)
    d = ImageDraw.Draw(L); d.ellipse((40, 40, 40 + 2 * r, 40 + 2 * r), outline=WHITE + (255,), width=12)
    ov = Image.new("RGBA", f.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.ellipse((tx - rr, ty - rr, tx + rr, ty + rr), outline=WHITE + (int(220 * a),), width=5)
    od.line([(tx, ty), (lx, ly)], fill=WHITE + (int(160 * a),), width=4)
    f.alpha_composite(ov)
    put(f, L, lx, ly, scale=0.3 + 0.7 * back(a), alpha=clamp(a * 2))

def header(f, t, kind, num, title, t0):
    a = prog(t, t0, t0 + 0.3)
    if kind == "err":
        put(f, pill(520, 110, RED, "ERROR #%d" % num, 60, tcolor=WHITE), W / 2, 260, scale=0.6 + 0.4 * back(a), alpha=clamp(a * 2))
        col = WHITE
    else:
        put(f, pill(520, 110, LIME, "SOLUCIÓN", 60), W / 2, 260, scale=0.6 + 0.4 * back(a), alpha=clamp(a * 2))
        col = LIME
    b = eo(prog(t, t0 + 0.25, t0 + 0.55))
    put(f, text_layer(title, 96, col, glow=(RED if kind == "err" else LIME), gr=24, gs=0.6), W / 2, 400 + (1 - b) * 30, alpha=b)

# ---------- billetes ----------
def bill():
    im = Image.new("RGBA", (230, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, 229, 119), 14, fill=(40, 150, 70, 255), outline=(150, 240, 170, 255), width=5)
    d.ellipse((80, 25, 150, 95), outline=(150, 240, 170, 255), width=5)
    fn = font(BLACK, 56); bb = fn.getbbox("$"); d.text((115 - (bb[0] + bb[2]) / 2, 60 - (bb[1] + bb[3]) / 2), "$", font=fn, fill=(200, 255, 210, 255))
    return im
BILL = bill()
BILLS = [(rng.uniform(80, W - 80), rng.uniform(-0.3, 0.7), rng.uniform(-60, 60), rng.uniform(0.7, 1.1)) for _ in range(10)]

# ---------- escenas ----------
def s1(t):  # 6.4
    f = bg_frame(t)
    if t > V(2.0):
        for (bx, ph, rot, sp) in BILLS:
            y = -100 + (t - V(2.0) + ph) * 700 * sp
            if -150 < y < H + 150:
                put(f, BILL.rotate(rot + t * 90 * (1 if rot > 0 else -1), expand=True, resample=Image.BILINEAR), bx + math.sin(t * 3 + rot) * 40, y, alpha=0.75)
    a = prog(t, 0.15, 0.5)
    put(f, text_layer("3 ERRORES", 190, RED, glow=RED, gr=56), W / 2, 450, scale=0.5 + 0.5 * back(a), alpha=clamp(a * 3))
    a = eo(prog(t, V(1.4), V(1.4) + 0.3))
    put(f, text_layer("que te hacen", 84, WHITE, path=BOLD), W / 2, 640, alpha=a)
    a = prog(t, V(2.0), V(2.0) + 0.35)
    put(f, text_layer("PERDER DINERO", 112, LIME, glow=LIME, gr=34), W / 2, 790, scale=0.6 + 0.4 * back(a), alpha=clamp(a * 2))
    a = eo(prog(t, V(3.0), V(3.0) + 0.3))
    put(f, text_layer("en DTF", 84, WHITE, path=BOLD), W / 2, 930, alpha=a)
    for k in range(3):
        a = prog(t, V(3.97) + k * 0.25, V(3.97) + k * 0.25 + 0.3)
        hot = k == 2
        p = pill(260, 150, RED if hot else None, "#%d" % (k + 1) if not hot else "#3 ??", 64, tcolor=WHITE, glow=hot, border=None if hot else (90, 96, 120))
        sc = (0.6 + 0.4 * back(a)) * (1 + (0.06 * math.sin(t * 9) if hot and a >= 1 else 0))
        put(f, p, W / 2 + (k - 1) * 310, 1250, scale=sc, alpha=clamp(a * 2))
    a = eo(prog(t, V(4.8), V(4.8) + 0.3))
    put(f, text_layer("El #3 casi nadie lo nota", 62, GRAY, path=MED), W / 2, 1440, alpha=a)
    flash(f, t, 0.2, RED, 0.5)
    return f

def s2(t):  # 7.5 error 1
    f = bg_frame(t + 7); tint(f, (110, 0, 20), 0.10)
    header(f, t, "err", 1, "FONDO PEGADO", 0.1)
    a = eo(prog(t, V(1.82) - 0.3, V(1.82)))
    draw_shirt(f, "withbg", a=a)
    slam(f, stamp("ESTO TAMBIÉN SE IMPRIME", RED, 50, -4), W / 2, 1310, t, V(3.0))
    for k, (txt, tt) in enumerate([("− FILM", 4.9), ("− TINTA", 5.5), ("− POLVO", 6.3)]):
        b = prog(t, V(tt), V(tt) + 0.3)
        put(f, pill(290, 100, RED, txt, 50, tcolor=WHITE), W / 2 + (k - 1) * 320, 1560, scale=0.5 + 0.5 * back(b), alpha=clamp(b * 2))
    flash(f, t, 0.15, RED, 0.4)
    return f

def s3(t):  # 5.2 sol 1
    f = bg_frame(t + 15); tint(f, (0, 60, 30), 0.08)
    header(f, t, "ok", 1, "QUITAR FONDO", 0.1)
    sl = eio(prog(t, V(1.9), V(1.9) + 0.8))
    draw_shirt(f, "withbg", "clean", sl)
    if t > V(1.75):
        put(f, pill(300, 100, MAG, "1 CLIC", 54, tcolor=WHITE), W / 2, 1420, scale=1 - 0.08 * (prog(t, V(1.85), V(1.9)) * (1 - prog(t, V(1.9), V(2.05)))), alpha=eo(prog(t, V(1.6), V(1.8))))
    a = prog(t, V(3.52), V(3.52) + 0.3)
    if a > 0:
        put(f, CHECK, W / 2 - 230, 1580, scale=0.7 * back(a))
        put(f, text_layer("con NEON DTF", 70, CYAN, glow=CYAN, gr=20, gs=0.9), W / 2 + 40, 1580, alpha=clamp(a * 2))
    flash(f, t, 0.15, LIME, 0.35)
    return f

def s4(t):  # 6.4 error 2
    f = bg_frame(t + 21); tint(f, (110, 0, 20), 0.10)
    header(f, t, "err", 2, "LOGO PIXELADO", 0.1)
    a = eo(prog(t, V(1.67) - 0.3, V(1.67)))
    draw_shirt(f, "pix", a=a)
    la = prog(t, V(4.07), V(4.07) + 0.4)
    lens(f, PCX - 110, PCY - 150, 790, 1420, la)
    slam(f, stamp("SE NOTA TODO", RED, 70, -5), 320, 1500, t, V(5.0))
    flash(f, t, 0.15, RED, 0.4)
    return f

def s5(t):  # 5.7 sol 2
    f = bg_frame(t + 27); tint(f, (0, 60, 30), 0.08)
    header(f, t, "ok", 2, "VECTORIZAR", 0.1)
    sl = eio(prog(t, V(1.16), V(1.16) + 0.8))
    sp = 1 + 0.18 * math.sin(max(0, t - V(3.9)) * 3.2) * prog(t, V(3.9), V(3.9) + 0.3)
    draw_shirt(f, "pix", "clean", sl, scale_print=sp)
    la = prog(t, V(2.55), V(2.55) + 0.4)
    lens(f, PCX - 110, PCY - 150, 790, 1420, la)
    a = prog(t, V(3.9), V(3.9) + 0.3)
    put(f, pill(560, 100, CYAN, "A CUALQUIER TAMAÑO", 44), 320, 1560, scale=0.6 + 0.4 * back(a), alpha=clamp(a * 2))
    flash(f, t, 0.15, LIME, 0.35)
    return f

def s6(t):  # 7.3 error 3
    f = bg_frame(t + 33); tint(f, (110, 0, 20), 0.10)
    header(f, t, "err", 3, "SIN SEMITONOS", 0.1)
    a = eo(prog(t, V(1.61) - 0.3, V(1.61)))
    draw_shirt(f, "blotchy", a=a)
    la = prog(t, V(4.11), V(4.11) + 0.4)
    lens(f, PCX - 170, PCY - 60, 790, 1420, la)
    slam(f, stamp("MANCHAS", RED, 76, -5), 300, 1420, t, V(4.8))
    slam(f, stamp("TACTO DURO", RED, 64, 4), 300, 1580, t, V(6.4))
    flash(f, t, 0.15, RED, 0.4)
    return f

def s7(t):  # 5.4 sol 3
    f = bg_frame(t + 41); tint(f, (0, 60, 30), 0.08)
    header(f, t, "ok", 3, "SEMITONOS", 0.1)
    sl = eio(prog(t, V(1.23), V(1.23) + 0.9))
    draw_shirt(f, "blotchy", "half", sl)
    la = prog(t, V(2.6), V(2.6) + 0.4)
    lens(f, PCX - 170, PCY - 60, 790, 1420, la)
    a = prog(t, V(3.85), V(3.85) + 0.3)
    put(f, pill(500, 100, LIME, "LISTO PARA DTF", 50), 320, 1560, scale=0.6 + 0.4 * back(a), alpha=clamp(a * 2))
    flash(f, t, 0.15, LIME, 0.35)
    return f

def s8(t):  # 7.9
    f = bg_frame(t + 47)
    put(f, text_layer("EVITA LOS 3 ERRORES", 96, WHITE), W / 2, 300, alpha=eo(prog(t, 0.1, 0.4)))
    for k, (txt, col) in enumerate([("Sin fondo pegado", CYAN), ("Nítido a cualquier tamaño", MAG), ("Semitonos listos", LIME)]):
        a = eo(prog(t, 0.4 + k * 0.45, 0.7 + k * 0.45)); y = 470 + k * 120
        put(f, CHECK, 200, y, scale=0.75 * a if a > 0 else 0.01, alpha=a)
        put(f, text_layer(txt, 54, col, path=BOLD), 260 + (1 - a) * 40, y, alpha=a, anchor="l")
    a = prog(t, V(2.2), V(2.2) + 0.3)
    put(f, text_layer("EN MENOS DE 3 MIN", 94, LIME, glow=LIME, gr=30), W / 2, 920, scale=0.6 + 0.4 * back(a), alpha=clamp(a * 2))
    n = int(round(16 * eo(prog(t, V(3.82), V(3.82) + 1.2))))
    if t > V(3.7):
        put(f, text_layer(str(n), 240, CYAN, glow=CYAN, gr=56, gs=1.3), W / 2 - 300, 1180, alpha=eo(prog(t, V(3.7), V(3.9))))
        put(f, text_layer("HERRAMIENTAS", 64, WHITE), W / 2 + 110, 1150, alpha=eo(prog(t, V(3.9), V(4.2))))
        put(f, text_layer("ONLINE", 64, WHITE), W / 2 + 110, 1235, alpha=eo(prog(t, V(3.9), V(4.2))))
    a = prog(t, V(6.03), V(6.03) + 0.35)
    put(f, pill(860, 150, LIME, "MUCHAS SON GRATIS", 74), W / 2, 1460, scale=0.6 + 0.4 * back(a), alpha=clamp(a * 2))
    flash(f, t, 0.15, CYAN, 0.4)
    return f

def bookmark(col=WHITE):
    im = Image.new("RGBA", (160, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(30, 20), (130, 20), (130, 180), (80, 135), (30, 180)], fill=col + (255,))
    return add_glow(im, col, 24, 0.8)
BM = bookmark(LIME)
LG = logo(170)
def s9(t):  # 6.4
    f = bg_frame(t + 55)
    a = prog(t, 0.1, 0.4)
    put(f, BM, W / 2, 330, scale=(0.5 + 0.5 * back(a)) * (1 + 0.05 * math.sin(t * 6)), alpha=clamp(a * 2))
    a = prog(t, 0.2, 0.55)
    put(f, text_layer("GUARDA ESTE VIDEO", 90, WHITE, glow=LIME, gr=26, gs=0.7), W / 2, 530, scale=0.6 + 0.4 * back(a), alpha=clamp(a * 2))
    a = prog(t, V(1.43), V(1.43) + 0.4)
    put(f, LG, W / 2, 790, scale=0.75 + 0.25 * back(a), alpha=clamp(a * 2))
    a = prog(t, V(2.0), V(2.0) + 0.35); pulse = 1 + 0.04 * math.sin(max(0, t - 2.4) * 6.5)
    put(f, pill(800, 170, MAG, "ENTRA HOY", 90, tcolor=WHITE), W / 2, 1010, scale=(0.6 + 0.4 * back(a)) * pulse, alpha=clamp(a * 2))
    a = eo(prog(t, V(3.4), V(3.4) + 0.3))
    put(f, text_layer("neondtf.store/herramientas", 62, CYAN, path=BOLD, glow=CYAN, gr=20, gs=1.0), W / 2, 1200 + (1 - a) * 30, alpha=a)
    a = eo(prog(t, V(4.6), V(4.6) + 0.3)); ay = 1430 + math.sin(t * 7) * 10
    put(f, text_layer("Link en el perfil", 66, LIME, glow=LIME, gr=20, gs=1.0), W / 2, ay, alpha=a)
    ar = Image.new("RGBA", (120, 120), (0, 0, 0, 0)); ImageDraw.Draw(ar).polygon([(30, 30), (90, 30), (60, 85)], fill=LIME + (255,))
    put(f, ar, W / 2, ay + 90, alpha=a)
    flash(f, t, 0.15, MAG, 0.4)
    return f

SCENES = [("01", 6.4, s1), ("02", 7.5, s2), ("03", 5.2, s3), ("04", 6.4, s4), ("05", 5.7, s5), ("06", 7.3, s6),
          ("07", 5.4, s7), ("08", 7.9, s8), ("09", 6.4, s9)]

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
        with Pool(2) as pool:
            for nm in pool.imap_unordered(render, range(len(SCENES))): print("done", nm, flush=True)
