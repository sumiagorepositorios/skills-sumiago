#!/usr/bin/env python3
"""Portada 9:16 (Facebook/Instagram) y miniatura 16:9 (YouTube) del día 102."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R
from PIL import Image, ImageDraw

def hacer(W, H):
    L = R.L(W, H); im = L.bg.copy(); d = ImageDraw.Draw(im)
    if L.v:
        t1, t2, ty, sz = 'VENDE SIN', 'INVENTARIO', 110, 150
    else:
        t1, t2, ty, sz = 'VENDE SIN', 'INVENTARIO', 70, 120
    for i, (t, c) in enumerate(((t1, R.BLK), (t2, R.RED))):
        f = R.F(sz); w = d.textlength(t, font=f)
        x = (W - w) / 2 if L.v else 90
        d.text((x, ty + i * sz * 1.05), t, font=f, fill=c)
    sub = 'y sin salir en cámara'; f = R.F(64 if L.v else 56); w = d.textlength(sub, font=f)
    sx = (W - w) / 2 if L.v else 90; sy = ty + sz * 2.2
    d.rounded_rectangle((sx - 30, sy - 12, sx + w + 30, sy + 92 if L.v else sy + 82), radius=50, fill=R.YEL)
    d.text((sx, sy), sub, font=f, fill=R.BLK)
    # filas con íconos tachados
    filas = [('Sin productos', 'termo'), ('Sin inventario', 'caja'), ('Sin cámara', 'camara')]
    for i, (txt, ic) in enumerate(filas):
        if L.v: x0, y0, s, wbox = 120, 640 + i * 190, 1.0, 640
        else: x0, y0, s, wbox = 90, 470 + i * 165, 0.85, 560
        d.rounded_rectangle((x0, y0, x0 + wbox * s, y0 + 150 * s), radius=int(36 * s), fill=R.LGR)
        cx, cy = x0 + 85 * s, y0 + 75 * s
        if ic == 'termo':
            ww = 40 * s; d.rounded_rectangle((cx - ww / 2, cy - 45 * s, cx + ww / 2, cy + 55 * s), radius=int(10 * s), fill=(63, 63, 70)); d.rounded_rectangle((cx - ww * .42, cy - 60 * s, cx + ww * .42, cy - 42 * s), radius=4, fill=R.RED)
        elif ic == 'caja':
            d.rectangle((cx - 45 * s, cy - 20 * s, cx + 45 * s, cy + 45 * s), fill=(180, 130, 80))
        else:
            d.rounded_rectangle((cx - 50 * s, cy - 30 * s, cx + 50 * s, cy + 40 * s), radius=int(12 * s), fill=R.BLK); d.ellipse((cx - 20 * s, cy - 15 * s, cx + 20 * s, cy + 25 * s), fill=R.WHT)
        r = 26 * s; xr, yr = cx + 42 * s, cy + 40 * s
        d.ellipse((xr - r, yr - r, xr + r, yr + r), fill=R.RED); k = r * .45
        d.line((xr - k, yr - k, xr + k, yr + k), fill=R.WHT, width=int(6 * s)); d.line((xr - k, yr + k, xr + k, yr - k), fill=R.WHT, width=int(6 * s))
        d.text((x0 + 170 * s, y0 + 40 * s), txt, font=R.F(64 * s), fill=R.BLK)
    m = L.mascotas['pulgar']
    if L.v: h = 620; m = m.resize((int(m.width * h / m.height), h)); im.paste(m, (W - m.width - 20, H - h - 60), m)
    else: h = 900; m = m.resize((int(m.width * h / m.height), h)); im.paste(m, (W - m.width - 60, H - h + 40), m)
    lg = L.logo; lw = 360 if L.v else 330; lg = lg.resize((lw, int(lw * lg.height / lg.width)))
    lx, ly = (60, H - lg.height - 90) if L.v else (W - lw - 80, 40)
    d.rounded_rectangle((lx - 20, ly - 14, lx + lw + 20, ly + lg.height + 14), radius=24, fill=R.WHT); im.paste(lg, (lx, ly), lg)
    f = R.F(56 if L.v else 48); t = 'Marketplace Sumiago'
    if L.v: d.text((60, H - lg.height - 190), t, font=f, fill=R.RED)
    return im

if __name__ == '__main__':
    raiz = R.SUMIAGO
    v = hacer(1080, 1920); os.makedirs(os.path.join(raiz, 'assets/tareas/videos-movil/portadas'), exist_ok=True)
    v.save(os.path.join(raiz, 'assets/tareas/videos-movil/portadas/dia-%d.jpg' % R.DIA), quality=88)
    h = hacer(1920, 1080).resize((1280, 720), Image.LANCZOS); h.save(os.path.join(raiz, 'cron/yt/tareas-dia-%d.jpg' % R.DIA), quality=88)
    v.resize((720, 1280), Image.LANCZOS).save(os.path.join(raiz, 'cron/yt/tareas-dia-%d-9x16.jpg' % R.DIA), quality=88)
    print('Portadas listas')
