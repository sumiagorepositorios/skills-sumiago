"""voz + música suave (generada por código) + efectos sincronizados con los mismos eventos del render -> mix.wav"""
import numpy as np, wave, math
import timing as T
from timing import EV, L, durs
SR = 44100; TOTAL = T.TOTAL; N = int(TOTAL * SR)
rng = np.random.default_rng(3)
def env(n, a=0.005, r=None):
    e = np.ones(n); na = max(1, int(a * SR)); e[:na] = np.linspace(0, 1, na)
    if r: e *= np.exp(-np.arange(n) / (r * SR))
    return e
def sine(f, d): t = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * f * t)
def add(buf, x, t, g=1.0):
    i = int(t * SR); j = min(len(buf), i + len(x))
    if 0 <= i < len(buf): buf[i:j] += x[:j - i] * g
def note(m): return 440 * 2 ** ((m - 69) / 12)
# ---- música: progresión que pasa de menor (pesimista) a mayor (positivo) ----
bpm = 104; beat = 60 / bpm; bar = beat * 4
music = np.zeros(N)
sad = [(57, [57, 60, 64]), (53, [53, 57, 60]), (52, [52, 55, 59]), (57, [57, 60, 64])]   # Am F Em Am
happy = [(48, [48, 52, 55]), (55, [55, 59, 62]), (57, [57, 60, 64]), (53, [53, 57, 60])]  # C G Am F
for b in range(int(TOTAL / bar) + 2):
    t0 = b * bar
    prog = happy
    root, ch = prog[b % 4]
    pad = sum(sine(note(m + 12), bar) + 0.5 * sine(note(m + 12) * 1.004, bar) for m in ch)
    add(music, pad * env(len(pad), 0.4) * 0.03, t0)
    for k in range(8):
        if k in (0, 3, 4, 6):
            x = sine(note(root - 12), beat * 0.45); x = np.tanh(2 * x) * env(len(x), 0.005, 0.16); add(music, x * 0.13, t0 + k * beat / 2)
    arp = ch + [ch[1] + 12]
    if prog is happy:
        for k in range(16):
            if k % 2 == 0 or k in (7, 13):
                x = sine(note(arp[k % 4] + 24), 0.25) * env(int(0.25 * SR), 0.002, 0.07); add(music, x * 0.045, t0 + k * beat / 4)
    for k in range(4):
        n = int(0.25 * SR); tt = np.arange(n) / SR; fr = 50 + 90 * np.exp(-tt * 35)
        add(music, np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt * 9) * 0.3, t0 + k * beat)
        if k in (1, 3):
            n = int(0.16 * SR); add(music, rng.normal(0, 1, n) * np.exp(-np.arange(n) / (0.04 * SR)) * 0.05, t0 + k * beat)
    for k in range(8):
        n = int(0.05 * SR); hh = np.diff(rng.normal(0, 1, n), prepend=0) * np.exp(-np.arange(n) / (0.012 * SR)); add(music, hh * 0.04, t0 + k * beat / 2)
music = np.tanh(music * 1.5) / 1.5
fi = int(0.6 * SR); music[:fi] *= np.linspace(0, 1, fi); fo = int(1.2 * SR); music[N - fo:] *= np.linspace(1, 0, fo)
wf = wave.open('voice.wav'); v = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
voice = np.zeros(N); voice[:min(N, len(v))] = v[:N]
win = int(0.05 * SR); en = np.sqrt(np.convolve(voice ** 2, np.ones(win) / win, 'same'))
duck = 1 - 0.6 * np.clip(en / 0.05, 0, 1); duck = np.convolve(duck, np.ones(int(0.15 * SR)) / int(0.15 * SR), 'same')
music *= duck * 0.32          # música bajita
# ---- efectos ----
sfx = np.zeros(N)
def lp_noise(d, c0=0.02, c1=0.5):
    n = int(d * SR); x = rng.normal(0, 1, n); out = np.zeros(n); a = 0.0
    for i in range(n):
        c = c0 + c1 * math.sin(math.pi * i / n) ** 2; a += c * (x[i] - a); out[i] = a
    return out
WH = lp_noise(0.4) * np.sin(np.pi * np.arange(int(0.4 * SR)) / int(0.4 * SR)) * 0.9
def pop(f=900):
    n = int(0.09 * SR); tt = np.arange(n) / SR; fr = f * np.exp(-tt * 18); return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt * 40)
def ding(f=1320, d=0.7): x = sine(f, d) + 0.4 * sine(f * 2.01, d); return x * env(len(x), 0.002, 0.2)
def coin(): return np.concatenate([sine(1975, 0.07) * env(int(0.07 * SR), 0.002, 0.03), sine(2637, 0.22) * env(int(0.22 * SR), 0.002, 0.08)])
def thud():
    n = int(0.35 * SR); tt = np.arange(n) / SR; fr = 120 * np.exp(-tt * 8) + 40
    return (np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt * 10) + rng.normal(0, 1, n) * np.exp(-tt * 40) * 0.4)
def riser(d=1.2):
    n = int(d * SR); tt = np.arange(n) / SR; fr = 200 + 1400 * (tt / d) ** 2
    return (np.sin(2 * np.pi * np.cumsum(fr) / SR) * 0.3 + lp_noise(d, 0.05, 0.3) * 0.7) * (tt / d) ** 1.5
def sad_tone(): x = sine(220, 0.6) * 0.5 + sine(207.6, 0.6) * 0.5; return x * env(len(x), 0.01, 0.3)
def click(): n = int(0.03 * SR); return rng.normal(0, 1, n) * np.exp(-np.arange(n) / (0.004 * SR))
for i in range(1, len(durs)): add(sfx, WH, L(i) - 0.12, 0.18)
add(sfx, thud(), EV['ventas0'], 0.35); add(sfx, sad_tone(), EV['ventas0'] + 0.1, 0.2)
add(sfx, ding(1318, 0.6), EV['extra1'], 0.25)
for k in range(3): add(sfx, pop(700 + k * 100), L(2, 0.8) + k * 0.55, 0.25)
add(sfx, thud(), EV['nadie'] - 0.2, 0.35); add(sfx, pop(1200), EV['precio'] - 0.15, 0.3); add(sfx, WH[:int(0.25 * SR)], EV['desap'], 0.25)
add(sfx, thud(), EV['cuentas'] - 0.4, 0.35); add(sfx, sad_tone(), EV['cuentas'], 0.25)
add(sfx, riser(1.2), EV['cien'] - 1.2, 0.25)
for k in range(20): add(sfx, pop(600 + k * 40), EV['cien'] - 0.4 + k * 0.055, 0.1)
add(sfx, ding(1046, 1.2), EV['sumi6'], 0.3); add(sfx, ding(1568, 1.2), EV['sumi6'] + 0.1, 0.2)
for k in range(10): add(sfx, click(), EV['internac'] - 0.4 + k * 0.1, 0.12)
add(sfx, pop(900), EV['market'] - 0.2, 0.3)
for k in range(6): add(sfx, pop(700 + k * 90), EV['comunidad'] - 0.2 + k * 0.12, 0.2)
for k in range(5): add(sfx, coin(), EV['comision'] + k * 0.1, 0.1)
add(sfx, ding(1760, 0.8), EV['whats'] - 0.3, 0.3)
add(sfx, click(), EV['gratis8'] + 0.4, 0.5); add(sfx, ding(1568, 1.0), EV['gratis8'] + 0.45, 0.3)
for k in range(8): add(sfx, coin(), EV['primer'] + 0.2 + k * 0.08, 0.1)
add(sfx, riser(0.8), EV['mejor'] - 0.8, 0.25); add(sfx, ding(2093, 1.0), EV['mejor'], 0.3); add(sfx, thud(), EV['negocio9'] - 0.2, 0.3)
for k in range(3): add(sfx, ding(1318 + k * 150, 0.4), EV['tareas'] + 0.2 + k * 0.45, 0.2)
for k in range(10): add(sfx, coin(), EV['comisiones'] + k * 0.12, 0.1)
for k, e in enumerate(('regis', 'membresia')): add(sfx, pop(900 + k * 200), EV[e] - 0.2, 0.35)
add(sfx, ding(1760, 0.8), EV['membresia'] + 0.4, 0.3)
for k in range(12): add(sfx, click(), EV['anio'] - 0.3 + k * 0.13, 0.12)
add(sfx, thud(), EV['mismo'] + 0.9, 0.0)
add(sfx, riser(1.0), L(13) - 0.9, 0.25); add(sfx, ding(1046, 1.4), L(13, 0.1), 0.3); add(sfx, ding(1568, 1.4), L(13, 0.2), 0.25)
add(sfx, pop(1100), EV['crear'] - 0.2, 0.4); add(sfx, ding(1760, 1.0), EV['espero'], 0.3)
mix = voice + music + sfx * 0.8
mix /= max(1.0, np.abs(mix).max() / 0.95)
w = wave.open('mix.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
print('mix.wav', round(N / SR, 1))
