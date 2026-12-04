"""Tiempos: líneas, palabras (alineadas a las pausas reales de la voz), subtítulos y eventos (EV).
guion.txt: una línea por escena. Formatos:
  texto                 -> voz por defecto
  X| texto              -> voz X (ver VOCES en voz.py)
  #PAUSA 9.5            -> escena sin voz de 9,5 s (por ejemplo un clip)
Si todavía no hay voice.wav / durs.json, usa tiempos ESTIMADOS (borrador sin voz) para revisar las escenas.
Los eventos se definen en eventos.py (E = {'nombre': (línea, 'palabra'), ...})."""
import json, wave, re, os, sys
import numpy as np

FPS = 30
AQUI = os.path.dirname(os.path.abspath(__file__))
GUION = os.path.join(AQUI, '..', 'guion.txt')
crudas = [l.strip() for l in open(GUION, encoding='utf-8').read().strip().split('\n') if l.strip()]
lines, voz, pausa = [], [], []
for l in crudas:
    if l.upper().startswith('#PAUSA'):
        lines.append(''); voz.append(None); pausa.append(float(l.split()[1])); continue
    m = re.match(r'^([A-Za-z0-9_]{1,12})\|\s*(.*)$', l)
    if m: voz.append(m.group(1)); lines.append(m.group(2))
    else: voz.append('N'); lines.append(l)
    pausa.append(None)

SR = 44100
BORRADOR = not (os.path.exists('durs.json') and os.path.exists('voice.wav'))
if BORRADOR:
    durs = [p if p is not None else len(l.split()) / 2.7 + 0.45 for l, p in zip(lines, pausa)]
    raw = np.zeros(int(sum(durs) * SR), np.float32)
else:
    durs = json.load(open('durs.json'))
    wf = wave.open('voice.wav'); SR = wf.getframerate()
    raw = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
starts = np.cumsum([0] + durs[:-1]).tolist()
TOTAL = sum(durs) + 1.6  # cola corta al final para el logo

HOP = SR // 100
env = np.array([np.sqrt(np.mean(raw[k * HOP:(k + 1) * HOP] ** 2)) for k in range(len(raw) // HOP)])
PUNT = r'[.,:;?!…]$'

def _pausas(i):
    """centros de silencios (>=0.12 s) dentro de la línea i, en segundos absolutos"""
    if BORRADOR: return []
    a, b = int(starts[i] * 100), int((starts[i] + durs[i] - 0.25) * 100)
    seg = env[a:b]
    if len(seg) < 20: return []
    thr = max(0.012, np.percentile(seg, 60) * 0.12)
    out, k = [], 0
    while k < len(seg):
        if seg[k] < thr:
            j = k
            while j < len(seg) and seg[j] < thr: j += 1
            if j - k >= 12 and k > 5 and j < len(seg) - 5: out.append((a + (k + j) / 2) / 100)
            k = j
        else: k += 1
    return out

words = []  # (ini, fin, palabra, línea)
for i, ln in enumerate(lines):
    if pausa[i] is not None: continue
    ws = ln.split(); t0 = starts[i]; t1 = starts[i] + durs[i] - 0.25
    fr, cur = [], []
    for w in ws:
        cur.append(w)
        if re.search(PUNT, w): fr.append(cur); cur = []
    if cur: fr.append(cur)
    pz = _pausas(i)
    tot = sum(len(w) + 1 for w in ws); acc = 0; cuts = []
    for f in fr[:-1]:
        acc += sum(len(w) + 1 for w in f); est = t0 + (t1 - t0) * acc / tot
        if pz:
            c = min(pz, key=lambda p: abs(p - est))
            cuts.append(c if abs(c - est) < 0.6 and (not cuts or c > cuts[-1]) else est)
        else: cuts.append(est)
    bounds = [t0] + cuts + [t1]
    for k, f in enumerate(fr):
        a, b = bounds[k], bounds[k + 1]
        if k > 0: a += 0.06
        if k < len(fr) - 1: b -= 0.06
        tt = sum(len(w) + 1 for w in f); x = a
        for w in f:
            d = (b - a) * (len(w) + 1) / tt; words.append((x, x + d, w, i)); x += d

def wt(i, sub, n=0):
    """momento en que se dice la palabra de la línea i que contiene `sub` (n = ocurrencia)"""
    c = 0
    for a, b, w, li in words:
        if li == i and sub.lower() in w.lower():
            if c == n: return a
            c += 1
    raise KeyError((i, sub))

def L(i, o=0.0): return starts[i] + o

def scene(t):
    for i in range(len(starts) - 1, -1, -1):
        if t >= starts[i]: return i, t - starts[i]
    return 0, t

# subtítulos: bloques de hasta 4 palabras, sin cruzar de una línea a otra
chunks, cur = [], []
for k, wd in enumerate(words):
    cur.append(wd)
    nxt = words[k + 1] if k + 1 < len(words) else None
    if len(cur) >= 4 or re.search(r'[.,?!:…]$', wd[2]) or nxt is None or nxt[3] != wd[3]: chunks.append(cur); cur = []

sys.path.insert(0, AQUI)
try:
    from eventos import E as _E
except ImportError:
    _E = {}
EV = {k: wt(*v) for k, v in _E.items()}
if __name__ == '__main__':
    for k, v in EV.items(): print(f'{k:10s} {v:6.2f}')
    print('total', round(TOTAL, 2), '(BORRADOR sin voz)' if BORRADOR else '')
