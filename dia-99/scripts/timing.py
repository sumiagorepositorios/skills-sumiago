"""Tiempos: líneas, palabras (alineadas a las pausas reales de la voz) y escenas."""
import json, wave, re, os
import numpy as np

FPS = 30
GUION = 'guion.txt' if os.path.isfile('guion.txt') else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'guion.txt')
lines = [l for l in open(GUION, encoding='utf-8').read().strip().split('\n') if l.strip()]
durs = json.load(open('durs.json'))
starts = np.cumsum([0] + durs[:-1]).tolist()
TOTAL = sum(durs) + 1.0  # cola corta al final

wf = wave.open('voice.wav'); SR = wf.getframerate()
raw = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
HOP = SR // 100
env = np.array([np.sqrt(np.mean(raw[k * HOP:(k + 1) * HOP] ** 2)) for k in range(len(raw) // HOP)])

def _pausas(i):
    """centros de silencios (>=0.12 s) dentro de la línea i, en segundos absolutos"""
    a, b = int(starts[i] * 100), int((starts[i] + durs[i] - 0.3) * 100)
    seg = env[a:b]; thr = max(0.012, np.percentile(seg, 60) * 0.12)
    out, k = [], 0
    while k < len(seg):
        if seg[k] < thr:
            j = k
            while j < len(seg) and seg[j] < thr: j += 1
            if j - k >= 12 and k > 5 and j < len(seg) - 5: out.append((a + (k + j) / 2) / 100)
            k = j
        else: k += 1
    return out

SPOKEN = {}
def WL(w): return len(SPOKEN.get(w.strip('.,:;?!¿¡'), w))
words = []  # (ini, fin, palabra, línea)
for i, ln in enumerate(lines):
    ws = ln.split(); t0 = starts[i]; t1 = starts[i] + durs[i] - 0.3
    # frases separadas por puntuación
    fr, cur = [], []
    for w in ws:
        cur.append(w)
        if re.search(r'[.,:;?!]$', w): fr.append(cur); cur = []
    if cur: fr.append(cur)
    pz = _pausas(i)
    cuts = []
    if len(fr) > 1 and pz:
        tot = sum(WL(w) + 1 for w in ws); acc = 0
        for f in fr[:-1]:
            acc += sum(WL(w) + 1 for w in f); est = t0 + (t1 - t0) * acc / tot
            c = min(pz, key=lambda p: abs(p - est))
            cuts.append(c if abs(c - est) < 0.6 and (not cuts or c > cuts[-1]) else est)
    else:
        tot = sum(WL(w) + 1 for w in ws); acc = 0
        for f in fr[:-1]:
            acc += sum(WL(w) + 1 for w in f); cuts.append(t0 + (t1 - t0) * acc / tot)
    bounds = [t0] + cuts + [t1]
    for k, f in enumerate(fr):
        a, b = bounds[k], bounds[k + 1]
        if k > 0: a += 0.06
        if k < len(fr) - 1: b -= 0.06
        tt = sum(WL(w) + 1 for w in f); x = a
        for w in f:
            d = (b - a) * (WL(w) + 1) / tt; words.append((x, x + d, w, i)); x += d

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

# subtítulos: bloques de hasta 4 palabras
chunks, cur = [], []
for wd in words:
    cur.append(wd)
    if len(cur) >= 4 or wd[2][-1] in '.,?!:' or wd is words[-1]: chunks.append(cur); cur = []

if __name__ == '__main__':
    print('total', TOTAL)
