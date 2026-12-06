"""Sonido común: música hecha por código, voz con "ducking" y efectos. Copia idéntica en cada skill.
Uso en audio.py:
    from sonido import *
    m = musica('lofi')                      # o 'pop', 'triste', 'tension'; puedes sumar tramos
    add(sfx, pop(900), EV['algo'], 0.3)     # efectos en sfx
    mezclar(m)                              # crea mix.wav
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, wave, math
import timing as T
from timing import EV, L

SR = 44100; TOTAL = T.TOTAL; N = int(TOTAL * SR)
rng = np.random.default_rng(7)
def env(n, a=0.005, r=None):
    e = np.ones(n); na = max(1, int(a * SR)); e[:na] = np.linspace(0, 1, na)
    if r: e *= np.exp(-np.arange(n) / (r * SR))
    return e
def sine(f, d): t = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * f * t)
def add(buf, x, t, g=1.0):
    i = int(t * SR); j = min(len(buf), i + len(x))
    if 0 <= i < len(buf): buf[i:j] += x[:j - i] * g
def note(m): return 440 * 2 ** ((m - 69) / 12)

PROGS = {
    'lofi': (90, [(45, [57, 60, 64, 67]), (50, [57, 62, 65, 69]), (43, [55, 59, 62, 65]), (48, [55, 60, 64, 71])]),  # Am7 Dm7 G7 Cmaj7
    'pop': (104, [(48, [60, 64, 67]), (43, [55, 59, 62]), (45, [57, 60, 64]), (41, [53, 57, 60])]),                # C G Am F
    'triste': (70, [(45, [57, 60, 64]), (41, [53, 57, 60]), (40, [52, 55, 59]), (45, [57, 60, 64])]),              # Am F Em Am
    'tension': (100, [(38, [50, 53, 57]), (38, [50, 53, 57]), (34, [46, 50, 53]), (36, [48, 52, 55])]),            # Dm Dm Bb C
}

def musica(estilo='lofi', desde=0.0, hasta=None, vol=1.0, bateria=True):
    """música (arreglo de largo N) con el estilo dado entre `desde` y `hasta` (segundos), con entrada y salida suaves"""
    bpm, prog = PROGS[estilo]; beat = 60 / bpm; bar = beat * 4; hasta = TOTAL if hasta is None else min(hasta, TOTAL)
    m = np.zeros(N); b = 0
    while desde + b * bar < hasta:
        t0 = desde + b * bar; root, ch = prog[b % 4]
        for k, n_ in enumerate(ch):
            x = (sine(note(n_), bar * 0.9) + 0.3 * sine(note(n_) * 2, bar * 0.9)) * env(int(bar * 0.9 * SR), 0.01, 0.9)
            add(m, x * 0.03, t0 + k * 0.012); add(m, x * 0.018, t0 + beat * 2.5 + k * 0.012)
        for k in (0, 1.5, 2.5):
            x = np.tanh(2 * sine(note(root), beat * 0.8)) * env(int(beat * 0.8 * SR), 0.005, 0.25); add(m, x * 0.12, t0 + k * beat)
        if bateria:
            for k in (0, 2.5):
                n = int(0.3 * SR); tt = np.arange(n) / SR; fr = 45 + 100 * np.exp(-tt * 30)
                add(m, np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt * 8) * 0.35, t0 + k * beat)
            for k in (1, 3):
                n = int(0.2 * SR); add(m, rng.normal(0, 1, n) * np.exp(-np.arange(n) / (0.05 * SR)) * 0.06, t0 + k * beat)
            for k in range(8):
                n = int(0.04 * SR); hh = np.diff(rng.normal(0, 1, n), prepend=0) * np.exp(-np.arange(n) / (0.01 * SR))
                add(m, hh * (0.035 if k % 2 == 0 else 0.02), t0 + k * beat / 2 + (0.03 if k % 2 else 0))
        b += 1
    i0, i1 = int(desde * SR), min(N, int(hasta * SR)); m[:i0] = 0; m[i1:] = 0
    fi = min(int(0.5 * SR), i1 - i0); m[i0:i0 + fi] *= np.linspace(0, 1, fi)
    fo = min(int(1.2 * SR), i1 - i0); m[i1 - fo:i1] *= np.linspace(1, 0, fo)
    return np.tanh(m * 1.4) / 1.4 * vol

# ---- efectos ----
sfx = np.zeros(N)
def lp_noise(d, c0=0.02, c1=0.5):
    n = int(d * SR); x = rng.normal(0, 1, n); out = np.zeros(n); a = 0.0
    for i in range(n):
        c = c0 + c1 * math.sin(math.pi * i / n) ** 2; a += c * (x[i] - a); out[i] = a
    return out
WH = lp_noise(0.4) * np.sin(np.pi * np.arange(int(0.4 * SR)) / int(0.4 * SR)) * 0.9
def whoosh(): return WH
def pop(f=900):
    n = int(0.09 * SR); tt = np.arange(n) / SR; fr = f * np.exp(-tt * 18); return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt * 40)
def ding(f=1320, d=0.7): x = sine(f, d) + 0.4 * sine(f * 2.01, d); return x * env(len(x), 0.002, 0.2)
def thud():
    n = int(0.35 * SR); tt = np.arange(n) / SR; fr = 120 * np.exp(-tt * 8) + 40
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt * 10) + rng.normal(0, 1, n) * np.exp(-tt * 40) * 0.4
def click(): n = int(0.03 * SR); return rng.normal(0, 1, n) * np.exp(-np.arange(n) / (0.004 * SR))
def buzz(d=0.5):  # máquina de cortar
    tt = np.arange(int(d * SR)) / SR; x = np.sign(np.sin(2 * np.pi * 120 * tt)) * 0.5 + rng.normal(0, 0.3, len(tt))
    return x * env(len(tt), 0.02) * np.minimum(1, (d - tt) * 20)
def vibra(d=0.35):  # celular vibrando
    tt = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * 160 * tt) * (np.sin(2 * np.pi * 25 * tt) > 0) * env(len(tt), 0.01)
def msg(): return np.concatenate([sine(1568, 0.06) * env(int(0.06 * SR), 0.002, 0.03), sine(2093, 0.15) * env(int(0.15 * SR), 0.002, 0.05)])
def tijera(): return click() * 0.8
def sad_tone(): x = sine(220, 0.6) * 0.5 + sine(207.6, 0.6) * 0.5; return x * env(len(x), 0.01, 0.3)
def cash(): return np.concatenate([sine(2637, 0.08) * env(int(0.08 * SR), 0.002, 0.03), sine(3136, 0.3) * env(int(0.3 * SR), 0.002, 0.1)])
def coin(): return np.concatenate([sine(1975, 0.07) * env(int(0.07 * SR), 0.002, 0.03), sine(2637, 0.22) * env(int(0.22 * SR), 0.002, 0.08)])
def riser(d=1.2):
    n = int(d * SR); tt = np.arange(n) / SR; fr = 200 + 1400 * (tt / d) ** 2
    return (np.sin(2 * np.pi * np.cumsum(fr) / SR) * 0.3 + lp_noise(d, 0.05, 0.3) * 0.7) * (tt / d) ** 1.5
def knock():  # golpe en una puerta
    out = np.zeros(int(0.5 * SR))
    for k in range(3):
        n = int(0.08 * SR); tt = np.arange(n) / SR
        x = np.sin(2 * np.pi * 140 * tt) * np.exp(-tt * 50) + rng.normal(0, 1, n) * np.exp(-tt * 90) * 0.5
        out[int(k * 0.15 * SR):int(k * 0.15 * SR) + n] += x
    return out
def grillos(d=3.0):
    tt = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * 4200 * tt) * (np.sin(2 * np.pi * 18 * tt) > 0.6) * (np.sin(2 * np.pi * 0.7 * tt) > 0) * 0.3
def confeti():
    out = np.zeros(int(0.8 * SR))
    for k in range(14): add(out, pop(1200 + rng.integers(0, 900)), rng.uniform(0, 0.6), 0.4)
    return out

def mezclar(music, salida='mix.wav', vol_musica=0.34, extra=None):
    """mezcla voz (si existe) + música con ducking + sfx (+ extra, p. ej. el audio de un clip)"""
    voice = np.zeros(N)
    if not T.BORRADOR:
        wf = wave.open('voice.wav'); v = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
        voice[:min(N, len(v))] = v[:N]
    win = int(0.05 * SR); en = np.sqrt(np.convolve(voice ** 2, np.ones(win) / win, 'same'))
    duck = 1 - 0.6 * np.clip(en / 0.05, 0, 1); duck = np.convolve(duck, np.ones(int(0.15 * SR)) / int(0.15 * SR), 'same')
    mix = voice + music * duck * vol_musica + sfx * 0.8
    if extra is not None: mix[:len(extra)] += extra[:N]
    mix /= max(1.0, np.abs(mix).max() / 0.95)
    w = wave.open(salida, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
    print(salida, round(N / SR, 1), '(BORRADOR sin voz)' if T.BORRADOR else '')
