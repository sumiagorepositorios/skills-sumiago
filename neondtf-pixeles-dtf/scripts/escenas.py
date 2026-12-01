import sys, os, math, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
from base import (W, H, FPS, BLACK, BOLD, MED, BG, CYAN, MAG, LIME, WHITE, RED, clamp, prog, eo, eio, back, font,
                    add_glow, text_layer, put, pill, bg_frame, flash, CHECK, logo)
from base2 import tint, stamp, slam
from base4 import D, draw_shirt, lens, PCX, PCY, P, BM

TEMPO = 1.06
def V(x): return 0.15 + x / TEMPO
GRAY = (170, 175, 190)

def row(f, items, cy, gap=24, alphas=None, scales=None):
    ws = [it.width for it in items]; tot = sum(ws) + gap * (len(items) - 1); x = W / 2 - tot / 2
    for k, it in enumerate(items):
        put(f, it, x + it.width / 2, cy, alpha=(alphas[k] if alphas else 1), scale=(scales[k] if scales else 1)); x += it.width + gap

# ---------- S1 ----------
MOS = np.asarray(D.resize((18, 18), Image.BILINEAR))
ORD = np.random.default_rng(9).permutation(18 * 18)
def s1(t):  # 6.3
    f = bg_frame(t)
    a = prog(t, 0.15, 0.5)
    put(f, text_layer("¿CUÁNTOS", 150, WHITE), W / 2, 330, scale=0.6 + 0.4 * back(a), alpha=clamp(a * 2))
    a = prog(t, V(0.9), V(0.9) + 0.35)
    put(f, text_layer("PÍXELES?", 190, CYAN, glow=CYAN, gr=46), W / 2, 500, scale=0.5 + 0.5 * back(a), alpha=clamp(a * 2))
    put(f, text_layer("necesita tu diseño para DTF", 58, GRAY, path=MED), W / 2, 650, alpha=eo(prog(t, V(2.2), V(2.5))))
    cell = 34; n = 18; ox = W / 2 - n * cell / 2; oy = 760
    g = Image.new("RGBA", (n * cell, n * cell), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    shown = int(len(ORD) * eio(prog(t, 0.4, V(4.0))))
    for k in ORD[:shown]:
        r_, c_ = divmod(int(k), n); px = MOS[r_, c_]
        if px[3] > 40:
            d.rounded_rectangle((c_ * cell + 2, r_ * cell + 2, c_ * cell + cell - 2, r_ * cell + cell - 2), 5, fill=(int(px[0]), int(px[1]), int(px[2]), 255))
        else:
            d.rounded_rectangle((c_ * cell + 2, r_ * cell + 2, c_ * cell + cell - 2, r_ * cell + cell - 2), 5, outline=(40, 44, 58, 255), width=2)
    put(f, g, W / 2, oy + n * cell / 2)
    a = prog(t, V(4.83), V(4.83) + 0.35)
    put(f, pill(700, 120, MAG, "TE ENSEÑO EL TRUCO", 54, tcolor=WHITE), W / 2, 1520, scale=0.6 + 0.4 * back(a), alpha=clamp(a * 2))
    flash(f, t, 0.2, CYAN, 0.5)
    return f

# ---------- S2 300 DPI ----------
def s2(t):  # 4.0
    f = bg_frame(t + 6)
    put(f, text_layer("LA REGLA", 70, GRAY, path=BOLD), W / 2, 280, alpha=eo(prog(t, 0.1, 0.4)))
    n = int(round(300 * eo(prog(t, 0.3, V(1.9)))))
    put(f, text_layer(str(n), 300, CYAN, glow=CYAN, gr=66, gs=1.4), W / 2, 480)
    put(f, text_layer("PUNTOS POR PULGADA", 80, WHITE), W / 2, 690, alpha=eo(prog(t, V(1.8), V(2.1))))
    put(f, text_layer("(300 DPI)", 56, GRAY, path=BOLD), W / 2, 780, alpha=eo(prog(t, V(2.4), V(2.7))))
    a = eo(prog(t, 0.3, 0.7))
    sz = 560; z = 1 + 2.5 * eio(prog(t, 1.2, 3.6))
    g = Image.new("RGBA", (sz + 60, sz + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    d.rectangle((30, 30, 30 + sz, 30 + sz), outline=LIME + (255,), width=6)
    step = 18 * z
    k = 0
    while 30 + k * step < 30 + sz:
        x = 30 + k * step
        d.line([(x, 30), (x, 30 + sz)], fill=(60, 70, 90, 255), width=1)
        d.line([(30, x), (30 + sz, x)], fill=(60, 70, 90, 255), width=1)
        k += 1
    for yy in range(int(sz / step) + 1):
        for xx in range(int(sz / step) + 1):
            cx, cy = 30 + xx * step + step / 2, 30 + yy * step + step / 2
            if cx < 30 + sz and cy < 30 + sz:
                r = max(1.5, step * 0.22); d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=CYAN + (200,))
    g = add_glow(g, LIME, 20, 0.5)
    put(f, g, W / 2, 1180, alpha=a)
    put(f, text_layer("1 pulgada = 2,54 cm", 58, LIME, path=BOLD), W / 2, 1530, alpha=eo(prog(t, 1.6, 1.9)))
    flash(f, t, 0.12, CYAN, 0.35)
    return f

# ---------- S3 fórmula ----------
def s3(t):  # 5.9
    f = bg_frame(t + 10)
    a = prog(t, 0.1, 0.4)
    put(f, pill(560, 120, LIME, "LA FÓRMULA", 64), W / 2, 300, scale=0.6 + 0.4 * back(a), alpha=clamp(a * 2))
    card = Image.new("RGBA", (980, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
    d.rounded_rectangle((40, 40, 940, 720), 50, fill=(18, 20, 26, 240), outline=CYAN + (255,), width=6)
    card = add_glow(card, CYAN, 36, 0.7)
    put(f, card, W / 2, 880, alpha=eo(prog(t, 0.3, 0.6)))
    toks1 = [("cm", WHITE, 1.23), ("÷", MAG, 2.1), ("2,54", WHITE, 2.6)]
    toks2 = [("×", MAG, 4.48), ("300", CYAN, 4.8)]
    for line, cy in [(toks1, 720), (toks2, 900)]:
        items = [text_layer(s, 130, c, glow=c if c != WHITE else None, gr=30, gs=0.7) for s, c, _ in line]
        als = [prog(t, V(tt), V(tt) + 0.3) for _, _, tt in line]
        row(f, items, cy, gap=40, alphas=[clamp(x * 2) for x in als], scales=[0.5 + 0.5 * back(x) for x in als])
    a = prog(t, V(5.2), V(5.2) + 0.35)
    put(f, text_layer("= PÍXELES", 130, LIME, glow=LIME, gr=34), W / 2, 1080, scale=0.5 + 0.5 * back(a), alpha=clamp(a * 2))
    put(f, text_layer("a 300 DPI", 56, GRAY, path=MED), W / 2, 1340, alpha=eo(prog(t, V(5.3), V(5.3) + 0.3)))
    flash(f, t, 0.12, LIME, 0.3)
    return f

# ---------- S4 pecho ----------
def s4(t):  # 6.5
    f = bg_frame(t + 16)
    a = prog(t, 0.1, 0.4)
    put(f, pill(620, 110, CYAN, "EJEMPLO: PECHO", 54), W / 2, 260, scale=0.6 + 0.4 * back(a), alpha=clamp(a * 2))
    draw_shirt(f, "clean", a=eo(prog(t, 0.1, 0.5)))
    ar = eio(prog(t, V(1.4), V(1.4) + 0.6))
    if ar > 0:
        g = Image.new("RGBA", (W, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
        x0, x1 = PCX - P / 2, PCX + P / 2; xm = (x0 + x1) / 2; hw = (x1 - x0) / 2 * ar
        d.line([(xm - hw, 80), (xm + hw, 80)], fill=LIME + (255,), width=8)
        for xx in (xm - hw, xm + hw):
            d.line([(xx, 50), (xx, 110)], fill=LIME + (255,), width=8)
        g = add_glow(g, LIME, 18, 0.8)
        put(f, g, W / 2, 740)
        put(f, pill(260, 96, LIME, "28 cm", 56), W / 2, 640, alpha=clamp(ar * 2))
    a = eo(prog(t, V(2.6), V(2.6) + 0.3))
    put(f, text_layer("28 ÷ 2,54 × 300", 84, WHITE), W / 2, 1300, alpha=a)
    n = int(round(3300 * eio(prog(t, V(3.4), V(5.2)))))
    if t > V(3.3):
        s = "≈ {:,} px".format(n).replace(",", ".")
        put(f, text_layer(s, 140, LIME, glow=LIME, gr=34), W / 2, 1470, alpha=eo(prog(t, V(3.3), V(3.5))))
    flash(f, t, 0.12, CYAN, 0.3)
    return f

# ---------- S5 tabla ----------
ROWS = [("BOLSILLO", "9 cm", 9, "1.060 px", 0.0, 2.53, CYAN), ("PECHO", "28 cm", 28, "3.300 px", -1, -1, LIME), ("ESPALDA", "35 cm", 35, "4.130 px", 4.03, 5.96, MAG)]
def s5(t):  # 7.9
    f = bg_frame(t + 23)
    put(f, text_layer("TAMAÑOS COMUNES", 84, WHITE), W / 2, 290, alpha=eo(prog(t, 0.05, 0.3)))
    for j, (lab, cm, cmv, px, t0, t1, col) in enumerate(ROWS):
        y = 560 + j * 330
        a = 1.0 if t0 < 0 else prog(t, V(t0), V(t0) + 0.35)
        if a <= 0: continue
        c = Image.new("RGBA", (980, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
        d.rounded_rectangle((40, 40, 940, 260), 40, fill=(18, 20, 26, 240), outline=col + (255,), width=5)
        d.text((90, 70), lab, font=font(BLACK, 64), fill=WHITE + (255,))
        d.text((90, 150), cm, font=font(BOLD, 52), fill=GRAY + (255,))
        bw = 420 * cmv / 35
        d.rounded_rectangle((90, 222, 90 + bw, 238), 8, fill=col + (255,))
        b = 1.0 if t1 < 0 else eo(prog(t, V(t1), V(t1) + 0.3))
        if b > 0:
            fn = font(BLACK, 96); bb = fn.getbbox(px)
            d.text((900 - bb[2], 150 - (bb[1] + bb[3]) / 2), px, font=fn, fill=col + (int(255 * b),))
        c = add_glow(c, col, 24, 0.4 if t0 >= 0 else 0.7)
        put(f, c, W / 2 - (1 - eo(a)) * 300, y, alpha=clamp(a * 2))
    flash(f, t, 0.12, CYAN, 0.3)
    return f

# ---------- S6 problema ----------
BOX = 700
TINY = D.resize((106, 106), Image.LANCZOS)
SMALL = D.resize((44, 44), Image.BILINEAR)
def s6(t):  # 6.2
    f = bg_frame(t + 31); tint(f, (110, 0, 20), 0.10)
    a = prog(t, 0.1, 0.4)
    put(f, pill(560, 110, RED, "EL PROBLEMA", 58, tcolor=WHITE), W / 2, 260, scale=0.6 + 0.4 * back(a), alpha=clamp(a * 2))
    g = Image.new("RGBA", (BOX + 40, BOX + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for k in range(0, BOX, 40):
        for (x0, y0, x1, y1) in [(20 + k, 20, 20 + k + 22, 20), (20 + k, 20 + BOX, 20 + k + 22, 20 + BOX), (20, 20 + k, 20, 20 + k + 22), (20 + BOX, 20 + k, 20 + BOX, 20 + k + 22)]:
            d.line([(x0, y0), (min(x1, 20 + BOX), min(y1, 20 + BOX))], fill=LIME + (255,), width=5)
    cx, cy = W / 2, 960
    put(f, g, cx, cy, alpha=eo(prog(t, 0.3, 0.6)))
    put(f, text_layer("NECESITAS 3.300 px", 60, LIME, path=BOLD), cx, cy - BOX / 2 - 60, alpha=eo(prog(t, 0.4, 0.7)))
    st = eio(prog(t, V(3.9), V(3.9) + 1.0))
    if st <= 0:
        a = prog(t, V(1.8), V(1.8) + 0.3)
        put(f, TINY, cx - BOX / 2 + 73, cy - BOX / 2 + 73, scale=0.5 + 0.5 * back(a), alpha=clamp(a * 2))
    else:
        s = int(106 + (BOX - 106) * st)
        im = SMALL.resize((s, s), Image.NEAREST)
        x = cx - BOX / 2 + 20 + s / 2; y = cy - BOX / 2 + 20 + s / 2
        put(f, im, x, y)
    a = eo(prog(t, V(2.4), V(2.4) + 0.3))
    put(f, text_layer("Logo del cliente: 500 px", 62, WHITE, path=BOLD), cx, cy + BOX / 2 + 70, alpha=a * (1 - prog(t, V(3.8), V(4.0))))
    slam(f, stamp("SE PIXELA", RED, 96, -5), cx, cy + BOX / 2 + 90, t, V(5.0))
    flash(f, t, 0.15, RED, 0.4)
    return f

# ---------- S7 solución ----------
def s7(t):  # 7.7
    f = bg_frame(t + 37); tint(f, (0, 60, 30), 0.08)
    a = prog(t, 0.1, 0.4)
    put(f, pill(620, 110, LIME, "CON NEON DTF", 58), W / 2, 260, scale=0.6 + 0.4 * back(a), alpha=clamp(a * 2))
    sl = eio(prog(t, V(1.2), V(1.2) + 0.9))
    sp = 1 + 0.16 * math.sin(max(0, t - V(4.6)) * 3.0) * prog(t, V(4.6), V(4.6) + 0.3) * (1 - prog(t, V(6.0), V(6.3)))
    draw_shirt(f, "pix", "clean", sl, scale_print=sp)
    la = prog(t, V(2.0), V(2.0) + 0.4) * (1 - prog(t, V(3.7), V(3.9)))
    lens(f, PCX - 110, PCY - 150, 790, 1420, la)
    for k, (txt, col, tt) in enumerate([("VECTORIZAR", CYAN, 1.2), ("MEJORAR IMAGEN", MAG, 2.6)]):
        b = prog(t, V(tt), V(tt) + 0.3) * (1 - prog(t, V(3.7), V(3.9)))
        put(f, pill(440, 96, col, txt, 44, tcolor=WHITE if col == MAG else (10, 10, 14)), 290 if k == 0 else 290, 1340 + k * 130, scale=0.6 + 0.4 * back(min(1, b * 2)) if b > 0 else 0.01, alpha=clamp(b * 2))
    b = prog(t, V(3.9), V(3.9) + 0.35)
    put(f, pill(860, 110, CYAN, "AL TAMAÑO QUE NECESITES", 50), W / 2, 1420, scale=0.6 + 0.4 * back(b), alpha=clamp(b * 2))
    slam(f, stamp("SIN PERDER CALIDAD", LIME, 70, -3), W / 2, 1580, t, V(6.1))
    flash(f, t, 0.15, LIME, 0.35)
    return f

# ---------- S8 guarda ----------
def s8(t):  # 5.9
    f = bg_frame(t + 45)
    a = prog(t, 0.1, 0.4)
    put(f, BM, W / 2, 280, scale=(0.5 + 0.5 * back(a)) * (1 + 0.05 * math.sin(t * 6)), alpha=clamp(a * 2))
    put(f, text_layer("GUARDA ESTA FÓRMULA", 88, WHITE, glow=LIME, gr=24, gs=0.6), W / 2, 470, alpha=eo(prog(t, 0.2, 0.5)))
    card = Image.new("RGBA", (980, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
    d.rounded_rectangle((40, 40, 940, 220), 40, fill=(18, 20, 26, 240), outline=LIME + (255,), width=6)
    fn = font(BLACK, 84); s = "cm ÷ 2,54 × 300 = px"; bb = fn.getbbox(s)
    d.text((490 - (bb[0] + bb[2]) / 2, 130 - (bb[1] + bb[3]) / 2), s, font=fn, fill=WHITE + (255,))
    card = add_glow(card, LIME, 30, 0.7)
    a = prog(t, 0.4, 0.75)
    put(f, card, W / 2, 680, scale=0.7 + 0.3 * back(a), alpha=clamp(a * 2))
    n = int(round(16 * eo(prog(t, V(2.0), V(2.0) + 1.0))))
    if t > V(1.9):
        put(f, text_layer(str(n), 220, CYAN, glow=CYAN, gr=50, gs=1.3), W / 2 - 300, 1000, alpha=eo(prog(t, V(1.9), V(2.1))))
        put(f, text_layer("HERRAMIENTAS", 64, WHITE), W / 2 + 110, 970, alpha=eo(prog(t, V(2.1), V(2.4))))
        put(f, text_layer("ONLINE", 64, WHITE), W / 2 + 110, 1050, alpha=eo(prog(t, V(2.1), V(2.4))))
    a = prog(t, V(3.97), V(3.97) + 0.35)
    put(f, pill(860, 150, LIME, "MUCHAS SON GRATIS", 74), W / 2, 1300, scale=0.6 + 0.4 * back(a), alpha=clamp(a * 2))
    flash(f, t, 0.15, LIME, 0.4)
    return f

LG = logo(170)
def s9(t):  # 5.6
    f = bg_frame(t + 51)
    a = prog(t, 0.0, 0.4)
    put(f, LG, W / 2, 400, scale=0.75 + 0.25 * back(a), alpha=clamp(a * 2))
    a = prog(t, V(0.0), V(0.0) + 0.35); pulse = 1 + 0.04 * math.sin(max(0, t - 0.6) * 6.5)
    put(f, pill(800, 170, MAG, "ENTRA HOY", 90, tcolor=WHITE), W / 2, 680, scale=(0.6 + 0.4 * back(a)) * pulse, alpha=clamp(a * 2))
    a = eo(prog(t, V(1.02), V(1.02) + 0.3))
    put(f, text_layer("neondtf.store/herramientas", 62, CYAN, path=BOLD, glow=CYAN, gr=20, gs=1.0), W / 2, 880 + (1 - a) * 30, alpha=a)
    put(f, text_layer("Tutoriales y 16 herramientas para tu taller", 48, GRAY, path=MED), W / 2, 980, alpha=eo(prog(t, V(1.6), V(1.9))))
    a = eo(prog(t, V(2.6), V(2.6) + 0.3)); ay = 1300 + math.sin(t * 7) * 10
    put(f, text_layer("Link en el perfil", 66, LIME, glow=LIME, gr=20, gs=1.0), W / 2, ay, alpha=a)
    ar = Image.new("RGBA", (120, 120), (0, 0, 0, 0)); ImageDraw.Draw(ar).polygon([(30, 30), (90, 30), (60, 85)], fill=LIME + (255,))
    put(f, ar, W / 2, ay + 90, alpha=a)
    flash(f, t, 0.15, MAG, 0.4)
    return f

SCENES = [("01", 6.3, s1), ("02", 4.0, s2), ("03", 5.9, s3), ("04", 6.5, s4), ("05", 7.9, s5), ("06", 6.2, s6),
          ("07", 7.7, s7), ("08", 5.9, s8), ("09", 5.6, s9)]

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
