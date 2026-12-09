"""Voz + música suave hecha por código + efectos (whoosh y pop en cada escena, dings en el cierre) -> mix.wav"""
import numpy as np, wave, math
import timing as T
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
bpm = 100; beat = 60 / bpm; bar = beat * 4
music = np.zeros(N)
prog = [(45, [57, 60, 64, 67]), (41, [53, 57, 60, 64]), (48, [55, 60, 64, 67]), (43, [55, 59, 62, 65])]  # Am7 Fmaj7 C G7
for b in range(int(TOTAL / bar) + 2):
    t0 = b * bar; root, ch = prog[b % 4]
    pad = sum(sine(note(m), bar) + 0.5 * sine(note(m) * 1.004, bar) for m in ch)
    add(music, pad * env(len(pad), 0.5) * 0.022, t0)
    for k in (0, 3, 4, 6):
        x = sine(note(root), beat * 0.45); x = np.tanh(2 * x) * env(len(x), 0.005, 0.16); add(music, x * 0.12, t0 + k * beat / 2)
    for k in range(16):
        if k % 2 == 0 or k in (7, 13):
            x = sine(note(ch[k % 4] + 12), 0.25) * env(int(0.25 * SR), 0.002, 0.07); add(music, x * 0.035, t0 + k * beat / 4)
    for k in range(4):
        n = int(0.25 * SR); tt = np.arange(n) / SR; fr = 50 + 90 * np.exp(-tt * 35)
        add(music, np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt * 9) * 0.28, t0 + k * beat)
        if k in (1, 3):
            n = int(0.16 * SR); add(music, rng.normal(0, 1, n) * np.exp(-np.arange(n) / (0.04 * SR)) * 0.05, t0 + k * beat)
    for k in range(8):
        n = int(0.05 * SR); hh = np.diff(rng.normal(0, 1, n), prepend=0) * np.exp(-np.arange(n) / (0.012 * SR)); add(music, hh * 0.035, t0 + k * beat / 2)
music = np.tanh(music * 1.5) / 1.5
fi = int(0.5 * SR); music[:fi] *= np.linspace(0, 1, fi); fo = int(1.0 * SR); music[N - fo:] *= np.linspace(1, 0, fo)
wf = wave.open('voice.wav'); v = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
voice = np.zeros(N); voice[:min(N, len(v))] = v[:N]
win = int(0.05 * SR); en = np.sqrt(np.convolve(voice ** 2, np.ones(win) / win, 'same'))
duck = 1 - 0.6 * np.clip(en / 0.05, 0, 1); duck = np.convolve(duck, np.ones(int(0.15 * SR)) / int(0.15 * SR), 'same')
music *= duck * 0.3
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
n = len(T.durs)
for i in range(n):
    if i: add(sfx, WH, T.L(i) - 0.15, 0.25)
    add(sfx, pop(850 + 40 * (i % 4)), T.L(i) + 0.25, 0.3)
add(sfx, ding(1318, 0.9), T.L(n - 1) + 0.1, 0.25); add(sfx, ding(1760, 0.9), T.L(n - 1) + 0.2, 0.18)
mix = voice + music + sfx * 0.8
mix /= max(1.0, np.abs(mix).max() / 0.95)
w = wave.open('mix.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
print('mix.wav', round(N / SR, 1))
