"""Portadas del día 103: 1080x1920 (Tareas/Reels), miniatura YouTube 1280x720 y 720x1280."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys
F = lambda n: ImageFont.truetype(sys.argv[1] if len(sys.argv) > 1 else '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf', int(n))
RED, BLK, WHT, YEL = (225, 6, 0), (17, 17, 17), (255, 255, 255), (255, 214, 0)
fr = Image.open('salida/still_33.png').convert('RGB'); logo = Image.open('logo-sumiago.png').convert('RGBA')
def centro(d, t, y, f, c, W):
    w = d.textlength(t, font=f); d.text(((W - w) / 2, y), t, font=f, fill=c)
def pastilla(d, t, cx, y, f, bg, fg):
    w = d.textlength(t, font=f); h = f.size * 1.45
    d.rounded_rectangle((cx - w / 2 - 34, y, cx + w / 2 + 34, y + h), radius=int(h / 2), fill=bg); d.text((cx - w / 2, y + h * 0.13), t, font=f, fill=fg)
# 9:16
im = fr.copy(); top = Image.new('RGB', (1080, 760), WHT); m = Image.linear_gradient('L').resize((1080, 760)).point(lambda v: 255 - v)
im.paste(top, (0, 0), Image.eval(m, lambda v: min(255, int(v * 1.6))))
d = ImageDraw.Draw(im)
centro(d, '¿POR QUÉ UNA', 70, F(118), BLK, 1080); centro(d, 'SE LLENA?', 200, F(150), RED, 1080)
pastilla(d, 'QR de fidelidad + sellos', 540, 380, F(62), YEL, BLK)
lw = 380; lg = logo.resize((lw, int(lw * logo.height / logo.width)))
d.rounded_rectangle((540 - lw / 2 - 24, 1780 - 16, 540 + lw / 2 + 24, 1780 + lg.height + 16), radius=26, fill=WHT); im.paste(lg, (540 - lw // 2, 1780), lg)
im.save('salida/portada-9x16.jpg', quality=88); im.resize((720, 1280), Image.LANCZOS).save('salida/yt-9x16.jpg', quality=88)
# 16:9 miniatura
th = Image.new('RGB', (1280, 720), WHT); bg = fr.resize((405, 720)); th.paste(bg, (875, 0))
d = ImageDraw.Draw(th)
d.text((60, 70), '¿POR QUÉ UNA', font=F(92), fill=BLK); d.text((60, 175), 'SE LLENA', font=F(130), fill=RED)
d.text((60, 315), 'y la otra no?', font=F(70), fill=BLK)
pastilla(d, 'QR de fidelidad + sellos', 60 + d.textlength('QR de fidelidad + sellos', font=F(52)) / 2 + 34, 440, F(52), YEL, BLK)
lw = 330; lg = logo.resize((lw, int(lw * logo.height / logo.width))); th.paste(lg, (60, 600), lg)
th.save('salida/yt-16x9.jpg', quality=88)
print('ok')
