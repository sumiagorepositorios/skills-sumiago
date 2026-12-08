import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
W, H = 1080, 1920; FL = 1500

def grad(top, bot):
    y = np.linspace(0, 1, H)[:, None, None]
    g = np.array(top)[None, None] * (1 - y) + np.array(bot)[None, None] * y
    return Image.fromarray(np.repeat(g, W, axis=1).astype(np.uint8)).convert('RGBA')

def floor_tiles(d, col1, col2, y0=FL):
    d.rectangle((0, y0, W, H), fill=col1)
    for k in range(-12, 14):
        d.line([(W / 2 + k * 40, y0), (W / 2 + k * 160, H)], fill=col2, width=3)
    yy = y0; s = 20
    while yy < H: d.line([(0, yy), (W, yy)], fill=col2, width=3); s *= 1.35; yy += s

def window(d, x, y, w, h, sky_top, sky_bot, frame=(255, 255, 255), city=False, sun=None):
    im = grad(sky_top, sky_bot).crop((0, 0, int(w), int(h)))
    dd = ImageDraw.Draw(im)
    if sun: dd.ellipse((sun[0] - 50, sun[1] - 50, sun[0] + 50, sun[1] + 50), fill=(255, 236, 150))
    if city:
        rnd = random.Random(4); xx = 0
        while xx < w:
            bw = rnd.randint(50, 110); bh = rnd.randint(int(h * .25), int(h * .7))
            dd.rectangle((xx, h - bh, xx + bw, h), fill=(110, 130, 160))
            for wy in range(int(h - bh + 14), int(h), 26):
                for wx in range(xx + 10, xx + bw - 10, 22): dd.rectangle((wx, wy, wx + 10, wy + 12), fill=(240, 230, 170) if rnd.random() < .4 else (150, 170, 200))
            xx += bw + 6
    d._image.alpha_composite(im, (int(x), int(y)))
    d.rectangle((x - 14, y - 14, x + w + 14, y + h + 14), outline=frame, width=20)
    d.line([(x + w / 2, y), (x + w / 2, y + h)], fill=frame, width=12); d.line([(x, y + h / 2), (x + w, y + h / 2)], fill=frame, width=12)

def hospital(ward=False):
    im = grad((214, 238, 236), (186, 222, 220)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1180, W, 1210), fill=(120, 190, 186))          # franja pared
    d.rectangle((0, 1210, W, FL), fill=(200, 230, 228))
    window(d, 80, 600, 300, 400, (150, 205, 250), (215, 240, 255), sun=(220, 90))
    d.rounded_rectangle((850, 1000, 990, 1140), 20, fill=WHITE); d.rectangle((902, 1022, 938, 1118), fill=(232, 60, 60)); d.rectangle((872, 1052, 968, 1088), fill=(232, 60, 60))
    if ward:
        for x in (120, 960):
            for k in range(6): d.arc((x - 60 + k * 20, 520, x + k * 20, 1400), 250, 290, fill=(150, 200, 230), width=14)
    floor_tiles(d, (225, 230, 236), (200, 206, 214))
    return im
WHITE = (255, 255, 255)

def pharmacy():
    im = grad((230, 240, 255), (205, 220, 245)); d = ImageDraw.Draw(im)
    rnd = random.Random(2); cols = [(232, 60, 60), (60, 140, 230), (40, 180, 120), (250, 180, 50), (160, 90, 220)]
    for row in range(4):
        y = 620 + row * 190; d.rectangle((60, y + 120, W - 60, y + 140), fill=(160, 120, 80))
        x = 80
        while x < W - 120:
            w = rnd.randint(40, 70); h = rnd.randint(70, 115); c = rnd.choice(cols)
            d.rounded_rectangle((x, y + 120 - h, x + w, y + 120), 10, fill=c); d.rectangle((x + 8, y + 120 - h + 22, x + w - 8, y + 120 - h + 46), fill=WHITE)
            x += w + 14
    d.rounded_rectangle((300, 480, 780, 570), 20, fill=(40, 170, 110)); d.rectangle((520, 495, 560, 555), fill=WHITE); d.rectangle((495, 505, 585, 545), fill=WHITE)
    d.rectangle((0, 1380, W, FL), fill=(250, 250, 252)); d.rectangle((0, 1370, W, 1384), fill=(40, 170, 110))
    floor_tiles(d, (228, 232, 240), (205, 210, 222))
    return im

def home():
    im = grad((252, 236, 210), (244, 214, 180)); d = ImageDraw.Draw(im)
    for x in range(0, W, 90): d.line([(x, 0), (x, FL)], fill=(246, 222, 192), width=30)
    d.rectangle((380, 520, 700, 760), fill=(120, 80, 50)); d.rectangle((400, 540, 680, 740), fill=(130, 190, 230)); d.polygon([(400, 740), (500, 620), (580, 700), (630, 650), (680, 740)], fill=(80, 160, 90))
    d.rounded_rectangle((60, 1180, 460, 1440), 40, fill=(200, 80, 70)); d.rounded_rectangle((40, 1260, 480, 1460), 40, fill=(220, 100, 90))
    d.line([(920, 1000), (920, 1490)], fill=(80, 60, 40), width=10); d.polygon([(850, 1000), (990, 1000), (950, 900), (890, 900)], fill=(250, 210, 120))
    d.rectangle((0, FL, W, H), fill=(170, 120, 80))
    for y in range(FL, H, 60): d.line([(0, y), (W, y)], fill=(150, 104, 68), width=4)
    return im

def kitchen(sky_top, sky_bot, wall, sun=None):
    im = grad(wall, tuple(max(0, c - 25) for c in wall)); d = ImageDraw.Draw(im)
    for y in range(900, 1480, 60):
        for x in range(0 if (y // 60) % 2 else -40, W, 80): d.rectangle((x + 3, y + 3, x + 77, y + 57), outline=tuple(max(0, c - 18) for c in wall), width=3)
    window(d, 110, 480, 380, 330, sky_top, sky_bot, sun=sun)
    d.rectangle((600, 900, 940, 920), fill=(150, 104, 68))
    for k, c in enumerate([(232, 60, 60), (60, 140, 230), (250, 180, 50)]): d.rounded_rectangle((620 + k * 100, 800, 690 + k * 100, 900), 14, fill=c)
    return im

def office(sky_top=(150, 200, 245), sky_bot=(210, 235, 255), tint=0):
    im = grad((210, 216, 228), (185, 192, 208)); d = ImageDraw.Draw(im)
    window(d, 80, 480, 920, 560, sky_top, sky_bot, frame=(90, 96, 110), city=True)
    d.rectangle((0, 1180, W, FL), fill=(160, 168, 185))
    for x in range(0, W, 270): d.rectangle((x, 1180, x + 10, FL), fill=(130, 138, 155))
    floor_tiles(d, (120, 128, 145), (105, 112, 128))
    if tint: im.alpha_composite(Image.new('RGBA', (W, H), (40, 20, 60, tint)))
    return im

def freedom():
    im = grad((90, 170, 250), (200, 235, 255)); d = ImageDraw.Draw(im)
    rays = Image.new('RGBA', (W, H), (0, 0, 0, 0)); rd = ImageDraw.Draw(rays)
    for k in range(14):
        a = k * math.pi / 7; rd.polygon([(W / 2, 520), (W / 2 + math.cos(a) * 2000, 520 + math.sin(a) * 2000), (W / 2 + math.cos(a + .15) * 2000, 520 + math.sin(a + .15) * 2000)], fill=(255, 255, 255, 40))
    im.alpha_composite(rays); d.ellipse((W / 2 - 120, 400, W / 2 + 120, 640), fill=(255, 236, 140))
    for cx, cy in ((180, 300), (860, 360)):
        for dx, r in ((0, 60), (60, 80), (130, 55)): d.ellipse((cx + dx - r, cy - r, cx + dx + r, cy + r), fill=WHITE)
    d.ellipse((-400, 1250, 700, 2300), fill=(90, 190, 100)); d.ellipse((300, 1300, 1500, 2300), fill=(70, 170, 90))
    return im

def social():
    im = grad((255, 245, 245), (255, 220, 222)); d = ImageDraw.Draw(im)
    for k in range(9):
        x = (k * 260) % 1180 - 60; y = 420 + (k * 380) % 1400
        d.rounded_rectangle((x, y, x + 200, y + 360), 34, outline=(245, 190, 195), width=8)
        d.ellipse((x + 70, y + 40, x + 130, y + 100), fill=(245, 200, 205))
    return im

def cta():
    im = grad((232, 38, 38), (130, 10, 30)); d = ImageDraw.Draw(im)
    for k in range(40):
        rnd = random.Random(k); x, y, s = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(16, 40)
        d.ellipse((x - s, y - s, x, y), fill=(255, 255, 255, 40)); d.ellipse((x, y - s, x + s, y), fill=(255, 255, 255, 40)); d.polygon([(x - s, y - s / 2), (x + s, y - s / 2), (x, y + s)], fill=(255, 255, 255, 40))
    return im

def all_bgs():
    return [hospital(), hospital(True), pharmacy(), home(),
            kitchen((150, 205, 250), (220, 240, 255), (250, 244, 228), sun=(120, 80)),
            kitchen((250, 170, 90), (255, 220, 150), (245, 228, 200), sun=(200, 260)),
            kitchen((40, 40, 90), (120, 70, 120), (200, 190, 200)),
            kitchen((255, 210, 120), (255, 240, 200), (252, 246, 226), sun=(80, 120)),
            office(), office((150, 200, 245), (210, 235, 255)), hospital(),
            freedom(), social(), cta()]
