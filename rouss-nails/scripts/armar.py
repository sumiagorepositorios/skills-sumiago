"""Arma el video de socio 9:16 a partir de config.json, las fotos/videos de material/ y la voz de vo/.
Uso:  python scripts/armar.py            (desde tu carpeta de trabajo, después de voz.py)
      python scripts/armar.py prueba     (guarda prueba.jpg con un cuadro de cada escena, sin voz)
Salida: out/<nombre>.mp4  (1080x1920, 30 fps)
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = json.load(open(os.path.join(RAIZ, "config.json"), encoding="utf-8"))
MAT = os.path.join(RAIZ, "material")
FON = os.path.join(RAIZ, "fonts")
W, H, FPS = 1080, 1920, 30
ORO = tuple(CFG.get("color", [233, 196, 106])); BLANCO = (255, 255, 255); NEGRO = (10, 10, 10); ROJO = (214, 18, 32)
PRUEBA = len(sys.argv) > 1 and sys.argv[1] == "prueba"
os.makedirs("out", exist_ok=True)

_F = {}
def F(n, s):
    k = (n, s)
    if k not in _F: _F[k] = ImageFont.truetype(os.path.join(FON, n), s)
    return _F[k]
BLACK, BOLD, MED = "InterDisplay-Black.otf", "Poppins-Bold.ttf", "Poppins-Medium.ttf"
def ease(x): x = max(0., min(1., x)); return 1 - (1 - x) ** 3
def back(x): x = max(0., min(1., x)); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))

# ---------- fondos ----------
def cubrir(im, w=W, h=H):
    r = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * r + .5), int(im.height * r + .5)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))

class Foto:
    """Foto con zoom lento (Ken Burns). ajuste 'entero': la foto completa sobre su propio fondo desenfocado."""
    def __init__(self, ruta, entero):
        im = Image.open(ruta).convert("RGB"); self.entero = entero
        if entero:
            self.fondo = cubrir(im).filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * .5))
            r = W * .92 / im.width; self.im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
            if self.im.height > H * .86: r = H * .86 / self.im.height; self.im = self.im.resize((int(self.im.width * r), int(self.im.height * r)), Image.LANCZOS)
        else:
            self.big = cubrir(im, int(W * 1.15), int(H * 1.15))
    def cuadro(self, t, d):
        p = ease(t / d)
        if self.entero:
            f = self.fondo.copy(); z = 1 + .05 * p
            im = self.im.resize((int(self.im.width * z), int(self.im.height * z)), Image.BILINEAR)
            f.paste(im, ((W - im.width) // 2, (H - im.height) // 2)); return f
        z = 1.0 + .12 * p; ww, hh = W * 1.15 / z, H * 1.15 / z; cx, cy = self.big.width / 2, self.big.height / 2
        return self.big.resize((W, H), Image.BILINEAR, box=(cx - ww / 2, cy - hh / 2, cx + ww / 2, cy + hh / 2))

class Video:
    """Clip del cliente: se recorta a 9:16 y se lee cuadro a cuadro."""
    def __init__(self, ruta, d):
        self.p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-stream_loop", "-1", "-i", ruta, "-t", str(d + 1),
            "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        self.ult = Image.new("RGB", (W, H))
    def cuadro(self, t, d):
        b = self.p.stdout.read(W * H * 3)
        if len(b) == W * H * 3: self.ult = Image.frombytes("RGB", (W, H), b)
        return self.ult.copy()

# ---------- capas ----------
SOMBRA = Image.new("L", (1, H))
for y in range(H): SOMBRA.putpixel((0, y), int(255 * max(0, (.38 - y / H) / .38) * .75 + 255 * max(0, (y / H - .62) / .38) * .8))
SOMBRA = SOMBRA.resize((W, H))
NEGRA = Image.new("RGB", (W, H), (0, 0, 0))

def texto(d, xy, s, f, col, a=1.0, sw=0, anchor="ma"):
    if a <= 0: return
    c = tuple(int(v * a) for v in col) if a < 1 else col
    d.text(xy, s, font=f, fill=c, anchor=anchor, stroke_width=sw, stroke_fill=(0, 0, 0))

def titulo(f, t, lineas):
    d = ImageDraw.Draw(f); y = 190
    for i, (s, fnt, col) in enumerate([(lineas[0], F(BOLD, 34), ORO), (lineas[1], F(BLACK, 92), BLANCO), (lineas[2], F(BLACK, 118), ORO)][:len(lineas)]):
        if not s: continue
        a = ease((t - .15 - i * .18) / .4)
        if a > 0: texto(d, (W / 2, y + (1 - a) * 30), s, fnt, col, a, 2 if i else 0)
        y += fnt.size * 1.12 + 6

def subtitulos(f, t, texto_voz, t0, dvoz):
    """Frases cortas en mayúsculas, sincronizadas por largo con la voz."""
    pal = texto_voz.upper().replace("¿", "").split(); grupos, g = [], []
    for w in pal:
        g.append(w)
        if len(g) >= 4 or w[-1] in ".,:?!": grupos.append(" ".join(g).strip(".,:")); g = []
    if g: grupos.append(" ".join(g))
    tot = sum(len(x) for x in grupos) or 1; tt = t - t0
    if tt < 0 or tt > dvoz + .2: return
    acc = 0
    for x in grupos:
        dd = dvoz * len(x) / tot
        if acc <= tt < acc + dd + .05:
            ImageDraw.Draw(f).text((W / 2, H - 330), x, font=F(BOLD, 58), fill=BLANCO, anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0)); return
        acc += dd

def escena_portada(t, d, ruta):
    f = ESC_PORT_BG.copy(); dr = ImageDraw.Draw(f)
    a = ease(t / .45)
    texto(dr, (W / 2, 330 + (1 - a) * 30), "¿QUIERES UNA", F(BLACK, 96), BLANCO, a, 2)
    texto(dr, (W / 2, 440 + (1 - a) * 30), "PORTADA ASÍ?", F(BLACK, 112), ORO, a, 2)
    tarjeta = Image.open(ruta).convert("RGB"); r = 760 / tarjeta.width; tarjeta = tarjeta.resize((760, int(tarjeta.height * r)), Image.LANCZOS)
    s = back((t - .3) / .55)
    if s > 0:
        tj = tarjeta.resize((max(1, int(tarjeta.width * s)), max(1, int(tarjeta.height * s))))
        x, y = (W - tj.width) // 2, 640 + (tarjeta.height - tj.height) // 2
        dr.rounded_rectangle((x - 10, y - 10, x + tj.width + 10, y + tj.height + 10), 36, fill=ORO); f.paste(tj, (x, y))
    a2 = ease((t - .9) / .4); yb = 640 + tarjeta.height + 70
    if a2 > 0:
        url = CFG["portada"]; fw = dr.textlength(url, font=F(BOLD, 46))
        dr.rounded_rectangle((W / 2 - fw / 2 - 40, yb, W / 2 + fw / 2 + 40, yb + 92), 46, fill=tuple(int(v * a2) for v in ROJO))
        texto(dr, (W / 2, yb + 18), url, F(BOLD, 46), BLANCO, a2)
    return f

LOGO = Image.open(os.path.join(RAIZ, "assets", "logo-sumiago.png")).convert("RGBA")
LOGO = LOGO.resize((620, int(LOGO.height * 620 / LOGO.width)), Image.LANCZOS)
def cierre(t, d):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    g = np.exp(-(((xx - W / 2) ** 2) / (2 * 700 ** 2) + ((yy - 760) ** 2) / (2 * 900 ** 2)))
    base = np.dstack([40 + 175 * g, 4 + 14 * g, 4 + 14 * g])
    f = Image.fromarray(base.clip(0, 255).astype(np.uint8)); dr = ImageDraw.Draw(f)
    for k in range(3):  # anillos que se abren
        r = 300 + ((t * 220 + k * 260) % 780); a = max(0, 1 - (r - 300) / 780)
        dr.ellipse((W / 2 - r * 1.3, 780 - r * .45, W / 2 + r * 1.3, 780 + r * .45), outline=(int(120 + 100 * a), int(40 * a), int(40 * a)), width=3)
    s = back(t / .6)
    if s > 0:
        cw, ch = int(780 * s), int(300 * s)
        dr.rounded_rectangle((W / 2 - cw / 2, 640 - ch / 2, W / 2 + cw / 2, 640 + ch / 2), int(40 * s), fill=BLANCO)
        lg = LOGO.resize((max(1, int(LOGO.width * s)), max(1, int(LOGO.height * s)))); f.paste(lg, (int(W / 2 - lg.width / 2), int(640 - lg.height / 2)), lg)
    a = ease((t - .5) / .4); texto(dr, (W / 2, 880), "sumiago.com", F(BLACK, 110), BLANCO, a, 3)
    a = ease((t - .8) / .4)
    texto(dr, (W / 2, 1030), "LA RED SOCIAL INTERNACIONAL", F(BOLD, 40), ORO, a); texto(dr, (W / 2, 1082), "PARA IMPULSAR TU NEGOCIO", F(BOLD, 40), ORO, a)
    a = ease((t - 1.3) / .4)
    if a > 0:
        dr.rounded_rectangle((W / 2 - 400, 1230, W / 2 + 400, 1370), 28, fill=tuple(int(v * a) for v in (60, 16, 16)), outline=tuple(int(v * a) for v in (130, 60, 60)), width=2)
        texto(dr, (W / 2, 1250), "Mira la portada de " + CFG["negocio"], F(MED, 34), (220, 210, 210), a)
        texto(dr, (W / 2, 1300), CFG["portada"], F(BOLD, 46), BLANCO, a)
    return f

# ---------- montaje ----------
escenas = CFG["escenas"]; n = len(escenas)
voces = [f"vo/{i:02d}.wav" for i in range(n + 1)]
if not PRUEBA:
    for v in voces:
        if not os.path.isfile(v): sys.exit(f"Falta {v}: corre primero scripts/voz.py")
dv = [dur(v) if os.path.isfile(v) else 3.0 for v in voces]
DUR = [max(2.6, dv[i] + .6) for i in range(n)] + [max(5.0, dv[n] + 1.2)]
ESC_PORT_BG = None

def fuente(i):
    e = escenas[i]; ruta = os.path.join(MAT, e["media"])
    if e.get("tipo") == "portada": return None
    if ruta.lower().endswith((".mp4", ".mov", ".m4v", ".webm")): return Video(ruta, DUR[i])
    return Foto(ruta, e.get("ajuste") == "entero")

def cuadro(i, t, src, prev=None):
    e = escenas[i] if i < n else None
    if i == n: f = cierre(t, DUR[i])
    elif e.get("tipo") == "portada": f = escena_portada(t, DUR[i], os.path.join(MAT, e["media"]))
    else:
        f = src.cuadro(t, DUR[i])
        if e.get("titulo"): f = Image.composite(NEGRA, f, SOMBRA); titulo(f, t, e["titulo"])
        else: f = Image.composite(NEGRA, f, SOMBRA.point(lambda v: v // 2))
        subtitulos(f, t, e["voz"], .25, dv[i])
    if prev is not None and t < .3: f = Image.blend(prev, f, t / .3)  # fundido entre escenas
    return f

ult = None
for i, e in enumerate(escenas):  # fondo de la escena portada: la última foto, desenfocada
    if e.get("tipo") != "portada" and not e["media"].lower().endswith((".mp4", ".mov", ".m4v", ".webm")):
        ult = os.path.join(MAT, e["media"])
ESC_PORT_BG = cubrir(Image.open(ult).convert("RGB")).filter(ImageFilter.GaussianBlur(34)).point(lambda v: int(v * .4)) if ult else Image.new("RGB", (W, H), (20, 20, 20))

if PRUEBA:
    tiles = []
    for i in range(n + 1):
        src = fuente(i) if i < n else None
        if isinstance(src, Video):
            for _ in range(int(DUR[i] * .6 * FPS)): src.cuadro(0, 1)
        tiles.append(cuadro(i, DUR[i] * .6, src).resize((270, 480)))
    hoja = Image.new("RGB", (270 * len(tiles), 480))
    for k, im in enumerate(tiles): hoja.paste(im, (270 * k, 0))
    hoja.save("prueba.jpg", quality=85); sys.exit("Listo: prueba.jpg")

enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "out/video_mudo.mp4"], stdin=subprocess.PIPE)
prev = None
for i in range(n + 1):
    src = fuente(i) if i < n else None; last = None
    for k in range(int(round(DUR[i] * FPS))):
        last = cuadro(i, k / FPS, src, prev); enc.stdin.write(last.tobytes())
    prev = last; print(f"escena {i + 1}/{n + 1}")
enc.stdin.close(); enc.wait()

# ---------- audio: voz + música suave que baja cuando hablan ----------
SR = 44100; TOT = sum(DUR); N = int(TOT * SR); t = np.arange(N) / SR
acordes = [(220, 261.6, 329.6), (174.6, 220, 261.6), (196, 246.9, 293.7), (164.8, 207.7, 246.9)]
mus = np.zeros(N)
for c in range(int(TOT / 2) + 1):
    a, b = int(c * 2 * SR), min(N, int((c * 2 + 2.3) * SR)); tt = t[a:b] - c * 2
    env = np.minimum(1, tt / .3) * np.clip((2.3 - tt) / .4, 0, 1)
    for fr in acordes[c % 4]: mus[a:b] += np.sin(2 * np.pi * fr * tt) * env * .05
    for q in range(4):
        p = a + int(q * .5 * SR); L = int(.1 * SR)
        if p + L < N: mus[p:p + L] += np.sin(2 * np.pi * 55 * np.arange(L) / SR) * np.exp(-np.arange(L) / SR * 25) * .25
mus *= np.minimum(1, t / 1.0) * np.clip((TOT - t) / 2.0, 0, 1)
np.clip(mus, -1, 1).astype(np.float32).tofile("out/musica.f32")
ins, fl, st = [], [], 0
for i in range(n + 1):
    ins += ["-i", voces[i]]; ms = int((st + .25) * 1000); fl.append(f"[{i + 1}:a]adelay={ms}|{ms}[v{i}]"); st += DUR[i]
fl.append("".join(f"[v{i}]" for i in range(n + 1)) + f"amix=inputs={n + 1}:normalize=0,volume=1.5,asplit[vk][vm]")
fl.append("[0:a]aformat=channel_layouts=stereo[m];[m][vk]sidechaincompress=threshold=0.03:ratio=6:attack=10:release=300[md];[md][vm]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]")
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "out/musica.f32", *ins,
    "-filter_complex", ";".join(fl), "-map", "[a]", "-t", str(TOT), "out/audio.wav"], check=True)
salida = f"out/{CFG['nombre']}.mp4"
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", "out/video_mudo.mp4", "-i", "out/audio.wav", "-map", "0:v", "-map", "1:a",
    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", salida], check=True)
print("Listo:", salida)
