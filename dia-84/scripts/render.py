"""Render del video del Día 84 ("¿Te atreverías?") en 1080x1920 a 30 fps, dibujado con cairo.
Si en la carpeta de trabajo hay un clip.mp4 (tu clip de apertura, con permiso para usarlo), se usa en la escena 0
y como miniatura del video de la escena 1; si no, se dibuja un recuadro "TU CLIP AQUÍ".
Uso (desde la carpeta de trabajo, donde están voice.wav y durs.json):
  python render.py test 2 10 20 ...      -> imágenes test_XX.jpg en esos segundos
  python render.py seg INI FIN salida.mp4  -> cuadros INI..FIN-1 en un mp4 sin sonido
  python render.py total                   -> número total de cuadros
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from motor import *
import motor as M

M.KEY.update({'millones', 'sumiago', 'ganar', 'rostro', 'marketplace', 'clasificados', 'virales', 'portada', 'marketing', 'ritmo', 'ingresos', 'éxito', 'únete'})
M.MOSTRAR.update({'dos': '2', 'cuatro': '4.000', 'mil': ''})
CLIP = 'clip.mp4'
OSC = (0.09, 0.09, 0.1)

class Clip:
    """lee cuadros de clip.mp4 en orden (rápido para 'seg'); si se pide un cuadro anterior, reabre"""
    def __init__(self, ruta): self.ruta, self.p, self.n, self.ult = ruta, None, -1, None
    def cuadro(self, f):
        if not os.path.exists(self.ruta): return None
        if self.p is None or f < self.n:
            if self.p: self.p.kill()
            self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(f / FPS), '-i', self.ruta, '-vf',
                f'fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-'],
                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL); self.n = f - 1
        while self.n < f:
            b = self.p.stdout.read(W * H * 4)
            if len(b) < W * H * 4: return self.ult
            self.n += 1; self.ult = b
        return self.ult
CL = Clip(CLIP)

def pinta_clip(c, f, x, y, w, h, r=0):
    b = CL.cuadro(f)
    c.save(); rrect(c, x, y, w, h, r); c.clip()
    if b is None:
        c.rectangle(x, y, w, h); fill(c, (0.22, 0.2, 0.24))
        text(c, 'TU CLIP AQUÍ', x + w / 2, y + h / 2, w * 0.08, BLANCO, 0.8, True, 'c', black=True)
        text(c, '(clip.mp4)', x + w / 2, y + h / 2 + w * 0.08, w * 0.05, GRIS, 0.8, True, 'c')
    else:
        s = cairo.ImageSurface.create_for_data(bytearray(b), cairo.FORMAT_RGB24, W, H)
        k = max(w / W, h / H); c.translate(x + (w - W * k) / 2, y + (h - H * k) / 2); c.scale(k, k); c.set_source_surface(s, 0, 0); c.paint()
    c.restore()

def fondo_rojo(c, t, i=0):
    c.set_source_rgb(0.05, 0.04, 0.05); c.paint()
    g = cairo.RadialGradient(W / 2, H * 0.95, 50, W / 2, H * 0.95, 1100)
    g.add_color_stop_rgba(0, 0.55, 0.03, 0.03, 0.85); g.add_color_stop_rgba(1, 0.2, 0.0, 0.0, 0)
    c.set_source(g); c.paint()
    c.set_source_rgba(1, 1, 1, 0.025); c.set_line_width(1)
    for k in range(0, W, 60): c.move_to(k, 0); c.line_to(k, H)
    for k in range(0, H, 60): c.move_to(0, k); c.line_to(W, k)
    c.stroke()
    if i >= 3: logo(c, W / 2, 110, 170, 0.9)

def yt_card(c, x, y, w, t, vistas, f):
    h = w * 1.45
    rrect(c, x, y, w, h, 30); fill(c, BLANCO)
    pinta_clip(c, f, x + 16, y + 16, w - 32, w * 0.95, 20)
    rrect(c, x + w / 2 - 45, y + w * 0.47 - 32, 90, 64, 16); fill(c, ROJO)
    c.move_to(x + w / 2 - 12, y + w * 0.47 - 16); c.line_to(x + w / 2 + 18, y + w * 0.47); c.line_to(x + w / 2 - 12, y + w * 0.47 + 16); c.close_path(); fill(c, BLANCO)
    circ(c, x + 50, y + w + 50, 24, NEGRO); c.move_to(x + 44, y + w + 40); c.line_to(x + 58, y + w + 50); c.line_to(x + 44, y + w + 60); fill(c, ROJO)
    text(c, 'Canal de bromas', x + 88, y + w + 46, 30, NEGRO, 1, True)
    text(c, 'Canal de YouTube · Shorts', x + 88, y + w + 78, 22, GRIS, 1, False)
    rrect(c, x + 40, y + w + 110, w - 80, 76, 38); fill(c, (0.94, 0.94, 0.95))
    text(c, f'{vistas:,}'.replace(',', '.') + ' vistas', x + w / 2, y + w + 160, 34, NEGRO, 1, True, 'c', black=True)

def e0(c, t, lt):
    pinta_clip(c, int(lt * FPS), 0, 0, W, H)

def e1(c, t, lt):
    f = int(lt * FPS) % int(9.5 * FPS)
    k1 = ease(ap(t, EV['supero1'], 0.8)); k2 = ease(ap(t, EV['millones1'], 0.6))
    v = int(lerp(0, 161114, k1)) if k2 == 0 else int(lerp(161114, 2000000, k2))
    y = lerp(300, 260, ease(ap(t, EV['millones1'], 0.5)))
    with pushed(c, W / 2, 900, back(ap(lt, 0, 0.45))): yt_card(c, 230, y, 620, t, v, f)
    if t >= EV['millones1']:
        with pushed(c, W / 2, 300, back(ap(t, EV['millones1'], 0.4))):
            rrect(c, W / 2 - 250, 240, 500, 110, 16); fill(c, ROJO); text(c, '+2 MILLONES', W / 2, 318, 64, BLANCO, 1, True, 'c', black=True)

def moneda(c, x, y, r, a=1.0):
    circ(c, x, y, r, (0.95, 0.72, 0.12), a); circ(c, x, y, r * 0.8, (1, 0.82, 0.2), a)
    text(c, '$', x, y + r * 0.38, r * 1.05, (0.75, 0.5, 0.05), a, True, 'c', black=True)

def e2(c, t, lt):
    rnd = np.random.default_rng(2)
    for k in range(22):
        x = rnd.uniform(60, W - 60); v = rnd.uniform(200, 420); y = (rnd.uniform(-400, 0) + lt * v) % (H + 200) - 100
        moneda(c, x, y, rnd.uniform(18, 34), 0.8)
    with pushed(c, W / 2, 720, back(ap(lt, 0, 0.5)) * (1 + 0.03 * math.sin(t * 5))):
        g = cairo.RadialGradient(W / 2, 720, 40, W / 2, 720, 330); g.add_color_stop_rgba(0, 1, 0.8, 0.2, 0.35); g.add_color_stop_rgba(1, 1, 0.8, 0.2, 0)
        c.set_source(g); c.paint(); moneda(c, W / 2, 720, 160)
    if t >= EV['pagar2'] - 0.3: text(c, 'YouTube le pudo pagar', W / 2, 1020, 48, BLANCO, ease(ap(t, EV['pagar2'] - 0.3, 0.3)), True, 'c')
    if t >= EV['cuatro2']:
        n = int(lerp(0, 4000, ease(ap(t, EV['cuatro2'], 0.8))))
        with pushed(c, W / 2, 1120, back(ap(t, EV['cuatro2'], 0.4))):
            text(c, f'${n:,} USD'.replace(',', '.'), W / 2, 1150, 110, AMAR, 1, True, 'c', black=True)

def camara(c, x, y, s, a=1.0):
    rrect(c, x - s, y - s * 0.6, s * 1.5, s * 1.2, s * 0.2); fill(c, (0.18, 0.18, 0.2), a)
    c.move_to(x + s * 0.5, y - s * 0.2); c.line_to(x + s, y - s * 0.5); c.line_to(x + s, y + s * 0.5); c.line_to(x + s * 0.5, y + s * 0.2); c.close_path(); fill(c, (0.18, 0.18, 0.2), a)
    circ(c, x - s * 0.25, y, s * 0.38, (0.3, 0.3, 0.33), a); circ(c, x - s * 0.25, y, s * 0.22, (0.12, 0.12, 0.13), a)

def e3(c, t, lt):
    text(c, '¿Y tú?', W / 2, 470, 120, BLANCO, ease(ap(lt, 0, 0.3)), True, 'c', black=True)
    if t >= EV['atrev3'] - 0.2: text(c, '¿Te atreverías a grabar algo así?', W / 2, 560, 44, AMAR, ease(ap(t, EV['atrev3'] - 0.2, 0.3)), True, 'c')
    camara(c, W / 2, 1000, 220)
    if t >= EV['grabar3']:
        q = ease(ap(t, EV['grabar3'], 0.3)); c.set_line_width(30); c.set_source_rgb(*ROJO); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(W / 2 - 230, 790); c.line_to(W / 2 - 230 + 460 * q, 790 + 420 * q); c.stroke()
        c.move_to(W / 2 + 230, 790); c.line_to(W / 2 + 230 - 460 * q, 790 + 420 * q); c.stroke()

def pildora(c, txt, y, p, col=BLANCO, tcol=NEGRO, size=36, x=W / 2):
    font(c, size, True, True); w = tw(c, txt) + 60
    with pushed(c, x, y, back(p), cl(p * 3)):
        rrect(c, x - w / 2, y - size * 0.95, w, size * 1.7, size * 0.85); fill(c, col)
        text(c, txt, x, y + size * 0.35, size, tcol, 1, True, 'c', black=True)

def e4(c, t, lt):
    camara(c, W / 2, 1000, 220, 0.6)
    c.set_line_width(30); c.set_source_rgb(*ROJO); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(W / 2 - 230, 790); c.line_to(W / 2 + 230, 1210); c.stroke(); c.move_to(W / 2 + 230, 790); c.line_to(W / 2 - 230, 1210); c.stroke()
    pildora(c, 'No tienes que hacerlo ;)', 1380, ap(t, EV['hacerlo4'] - 0.3, 0.4))

def e5(c, t, lt):
    with pushed(c, W / 2, 560, back(ap(t, EV['sumi5'] - 0.2, 0.45))):
        rrect(c, W / 2 - 300, 470, 600, 180, 40); fill(c, BLANCO); logo(c, W / 2, 560, 520)
    if t >= EV['ganar5'] - 0.2:
        with pushed(c, W / 2, 800, back(ap(t, EV['ganar5'] - 0.2, 0.4))): text(c, 'puedes GANAR', W / 2, 830, 96, AMAR, 1, True, 'c', black=True)
    if t >= EV['videos5'] - 0.4: pildora(c, 'Sin hacer este tipo de videos', 1020, ap(t, EV['videos5'] - 0.4, 0.4))
    if t >= EV['rostro5'] - 0.4: pildora(c, 'Sin mostrar tu rostro', 1160, ap(t, EV['rostro5'] - 0.4, 0.4))

FORMAS = [('Marketplace', 'Vende lo que ya no usas', 'market6'), ('Clasificados', 'Anuncia tu negocio', 'clasif6'),
          ('Videos virales', 'Comparte y crece', 'virales6'), ('Tu portada', 'Tu negocio en un link', 'portada6'),
          ('Gana con Marketing', 'Aprende a vender', 'marketing6')]
def icono(c, x, y, k):
    circ(c, x, y, 46, ROJO)
    if k == 0:  # bolsa
        rrect(c, x - 22, y - 12, 44, 36, 6); fill(c, BLANCO); c.new_sub_path(); c.arc(x, y - 12, 12, math.pi, 0); c.set_source_rgb(*BLANCO); c.set_line_width(5); c.stroke()
    elif k == 1:  # periódico
        rrect(c, x - 24, y - 20, 48, 40, 5); fill(c, BLANCO)
        for j in range(3): c.rectangle(x - 16, y - 10 + j * 10, 32, 4); fill(c, ROJO)
    elif k == 2:  # llama
        c.move_to(x, y - 28); c.curve_to(x + 30, y - 4, x + 22, y + 26, x, y + 26); c.curve_to(x - 22, y + 26, x - 30, y - 4, x, y - 28); fill(c, AMAR)
    elif k == 3:  # tarjeta
        rrect(c, x - 26, y - 18, 52, 36, 6); fill(c, BLANCO); circ(c, x - 12, y - 2, 7, ROJO); c.rectangle(x + 2, y - 6, 16, 4); fill(c, ROJO)
    else:  # birrete
        c.move_to(x - 30, y - 6); c.line_to(x, y - 20); c.line_to(x + 30, y - 6); c.line_to(x, y + 8); c.close_path(); fill(c, BLANCO)
        rrect(c, x - 16, y, 32, 18, 4); fill(c, BLANCO)

def e6(c, t, lt):
    text(c, 'Gana de diferentes formas', W / 2, 330, 54, BLANCO, ease(ap(lt, 0, 0.3)), True, 'c', black=True)
    c.rectangle(118, 460, 6, 1180); fill(c, (0.35, 0.33, 0.35))
    for k, (n, sub, e) in enumerate(FORMAS):
        tk = EV[e] - 0.25; y = 460 + k * 240
        on = t >= tk
        circ(c, 121, y + 100, 16, AMAR if on else (0.4, 0.4, 0.42))
        if not on: continue
        p = back(ap(t, tk, 0.4))
        with pushed(c, 560, y + 100, p):
            rrect(c, 170, y, 800, 200, 26); fill(c, BLANCO)
            rrect(c, 170, y, 800, 200, 26); c.set_source_rgb(*ROJO); c.set_line_width(5); c.stroke()
            icono(c, 270, y + 100, k)
            text(c, n, 345, y + 92, 44, NEGRO, 1, True, black=True); text(c, sub, 345, y + 140, 30, GRIS, 1, False)

def e7(c, t, lt):
    def scr(c, x, y, w, h):
        c.rectangle(x, y, w, h); fill(c, OSC); logo(c, x + w / 2, y + 110, 220)
        for k, (n, sub, e) in enumerate(FORMAS):
            rrect(c, x + 24, y + 200 + k * 110, w - 48, 90, 16); fill(c, (0.18, 0.18, 0.2)); text(c, n, x + 50, y + 255 + k * 110, 28, BLANCO, 1, True)
    telefono(c, W / 2, 1020, 460, 860, scr, True, ease(ap(lt, 0, 0.35)))
    if t >= EV['minutos7'] - 0.3:
        with pushed(c, 860, 560, back(ap(t, EV['minutos7'] - 0.3, 0.4))): circ(c, 860, 560, 100, AMAR); reloj(c, 860, 560, 80, t * 3, 1, AMAR)
    if t >= EV['ritmo7'] - 0.4: text(c, 'A tu propio ritmo', W / 2, 1560, 56, AMAR, ease(ap(t, EV['ritmo7'] - 0.4, 0.3)), True, 'c', black=True)

def e8(c, t, lt):
    tap = t >= EV['unete8'] - 0.15
    with pushed(c, W / 2, 900, back(ap(lt, 0, 0.45))):
        rrect(c, 180, 640, 720, 520, 30); fill(c, BLANCO)
        circ(c, W / 2, 760, 80, ROJO)
        text(c, '@tu_mentor', W / 2, 900, 48, NEGRO, 1, True, 'c', black=True)
        text(c, 'Te enseño a ganar con Sumiago', W / 2, 950, 28, GRIS, 1, True, 'c')
        rrect(c, 240, 980, 600, 64, 12); fill(c, (0.85, 0.9, 1.0)); text(c, 'sumiago.com/@tu_mentor', W / 2, 1024, 30, (0.2, 0.35, 0.85), 1, True, 'c')
        with pushed(c, W / 2, 1100, 0.94 if tap and ap(t, EV['unete8'] - 0.15, 0.2) < 1 else 1):
            rrect(c, 310, 1064, 460, 80, 40); fill(c, ROJO); text(c, 'ÚNETE', W / 2, 1118, 44, BLANCO, 1, True, 'c', black=True)
    if t >= EV['enlace8'] - 0.5:
        q = ease(ap(t, EV['enlace8'] - 0.5, 0.6)); x = lerp(900, 600, q); y = lerp(1500, 1140, q)
        circ(c, x, y, 34, PIEL, 0.95)
        if tap:
            r = ap(t, EV['unete8'] - 0.15, 0.5); c.new_sub_path(); c.arc(W / 2, 1104, 40 + r * 80, 0, 2 * math.pi); c.set_source_rgba(*BLANCO, 1 - r); c.set_line_width(6); c.stroke()

def e9(c, t, lt):
    with pushed(c, W / 2, 900, back(ap(lt, 0, 0.45))):
        rrect(c, 160, 620, 760, 600, 30); fill(c, (0.14, 0.12, 0.13))
        text(c, 'Tus primeros ingresos', W / 2, 700, 40, BLANCO, 1, True, 'c', black=True)
        for k in range(6):
            hh = 60 + k * 70; q = ease(ap(t, EV['facturar9'] + k * 0.15, 0.4))
            rrect(c, 220 + k * 110, 1180 - hh * q, 80, hh * q, 10); fill(c, AMAR if k == 5 else ROJO)
    for k, (v, x) in enumerate((('+ $25', 270), ('+ $40', W / 2), ('+ $60', 810))):
        tk = EV['ingresos9'] - 0.3 + k * 0.25
        if t >= tk: pildora(c, v, 1340 - ease(ap(t, tk, 0.6)) * 30, ap(t, tk, 0.35), (0.15, 0.7, 0.35), BLANCO, 38, x)

def e10(c, t, lt):
    p = back(ap(lt, 0, 0.45))
    text(c, 'LA PUERTA', W / 2, 520, 92, BLANCO, cl(p), True, 'c', black=True)
    abre = ease(ap(t, EV['puerta10'], 1.0))
    g = cairo.RadialGradient(W / 2, 980, 50, W / 2, 980, 520); g.add_color_stop_rgba(0, 1, 0.8, 0.3, 0.45 * abre); g.add_color_stop_rgba(1, 1, 0.8, 0.3, 0)
    c.set_source(g); c.paint()
    rrect(c, 330, 620, 420, 700, 16); fill(c, (1, 0.95, 0.8))
    logo(c, W / 2, 900, 320)
    text(c, 'Link en mi perfil', W / 2, 1060, 40, ROJO, 1, True, 'c', black=True)
    c.save(); c.translate(330, 620); c.scale(max(0.02, 1 - abre * 0.85), 1)
    rrect(c, 0, 0, 420, 700, 16); fill(c, ROJO); circ(c, 360, 360, 18, AMAR); c.restore()
    if t >= EV['exito10'] - 0.3: text(c, 'DEL ÉXITO', W / 2, 1440, 92, AMAR, ease(ap(t, EV['exito10'] - 0.3, 0.3)), True, 'c', black=True)

ESC = [e0, e1, e2, e3, e4, e5, e6, e7, e8, e9, e10]

if __name__ == '__main__':
    correr(ESC, fondo_rojo, lambda c, t: subs_progresivo(c, t, y=1700, size=48), marca_borrador=True)
