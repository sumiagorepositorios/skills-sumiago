"""Música (hecha por código, sin derechos de autor), efectos y voz con la música bajita cuando habla -> fx.wav.
Requiere dur.json y k.json (tl.py); usa vt/*.wav si existen."""
import numpy as np, wave, json, os
SR = 44100; D = json.load(open('dur.json')); KK = json.load(open('k.json'))
T = sum(D) + .3; N = int(SR * T); rng = np.random.default_rng(11)
starts = [sum(D[:i]) for i in range(len(D))]
S = lambda k, t: starts[k] + t / KK[k]
mus = np.zeros(N); sfx = np.zeros(N)
def add(b, t, x, g=1.0):
    i = int(t * SR); j = min(N, i + len(x))
    if i < N: b[i:j] += x[:j - i] * g
def env(n, a=.005, r=.1): t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / r)
f = lambda m: 440 * 2 ** ((m - 69) / 12)
# música: 96 bpm, tono menor, pad + bajo + bombo suave + hats + arpegio
beat = 60 / 96; bar = beat * 4; chords = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]
for b in range(int(T / bar) + 1):
    ch = chords[b % 4]; n = int(bar * SR); t = np.arange(n) / SR
    pad = sum(np.sin(2 * np.pi * f(m) * t) + .25 * np.sin(2 * np.pi * f(m) * 2.003 * t) for m in ch)
    add(mus, b * bar, pad * np.minimum(1, t / .5) * np.minimum(1, (bar - t) / .4) * .045)
    add(mus, b * bar, np.sin(2 * np.pi * f(ch[0] - 24) * t) * np.exp(-t / 1.4) * .13)
    for q in range(8):
        n2 = int(beat / 2 * SR); t2 = np.arange(n2) / SR; m = ch[q % 3] + 12
        add(mus, b * bar + q * beat / 2, np.sin(2 * np.pi * f(m) * t2) * env(n2, .003, .12) * .035)
for k in range(int(T / beat)):
    t = np.arange(int(.35 * SR)) / SR
    if k % 2 == 0: add(mus, k * beat, np.sin(2 * np.pi * (48 + 80 * np.exp(-t * 30)) * t) * np.exp(-t / .12) * .3)
    n = int(.05 * SR); add(mus, k * beat + beat / 2, np.diff(rng.standard_normal(n), prepend=0) * np.exp(-np.arange(n) / SR / .012) * .035)
def whoosh(d=.35):
    n = int(d * SR); t = np.arange(n) / SR; return np.convolve(rng.standard_normal(n), np.ones(30) / 30, 'same') * np.sin(np.pi * t / d) ** 2 * .6
def click(): n = int(.04 * SR); return rng.standard_normal(n) * env(n, .0005, .006) * .5
def tick(): n = int(.03 * SR); t = np.arange(n) / SR; return (np.sin(2 * np.pi * 2600 * t) + rng.standard_normal(n) * .5) * env(n, .0005, .005) * .18
def pop(fr=520): n = int(.18 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * fr * (1 + 2 * np.exp(-t * 40)) * t) * env(n, .002, .06) * .4
def hit(): n = int(1.2 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * (45 + 60 * np.exp(-t * 8)) * t) * np.exp(-t / .5) * .8 + rng.standard_normal(n) * np.exp(-t / .08) * .2
def ding(): n = int(1.0 * SR); t = np.arange(n) / SR; return sum(np.sin(2 * np.pi * fr * t) * np.exp(-t / .35) for fr in (1318, 1976)) * .18
def hum(d=1.5): n = int(d * SR); t = np.arange(n) / SR; return (np.sin(2 * np.pi * 110 * t) + .5 * np.sin(2 * np.pi * 220 * t)) * np.sin(np.pi * t / d) * .08
for s_ in starts[1:]: add(sfx, s_ - .18, whoosh(), .7)
for k, t0, n in ((2, .9, 14), (17, .4, 8), (18, .4, 7)):
    for q in range(n): add(sfx, S(k, t0 + q * .07), tick(), .7)          # tecleo
for k, t in ((2, 2.5), (11, 1.2), (17, 2.3), (17, 3.8), (18, 1.3)): add(sfx, S(k, t), click())
for k, t in ((0, .3), (0, .65), (0, 1), (0, 1.35), (0, 1.7), (0, 2.05), (1, .6), (1, 1.4), (6, .3), (6, .52), (6, .74), (6, .96), (6, 1.18), (7, 1.2), (7, 1.4), (7, 1.6), (7, 1.8), (7, 2.0),
             (8, .2), (8, .5), (8, .8), (8, 1.4), (8, 1.6), (10, .2), (10, .65), (10, 1.1), (10, 1.55), (12, .2), (12, .5), (12, .8), (13, .6), (13, 1.5), (13, 2.4), (15, .3), (15, 2.6), (16, .6), (16, 1), (16, 1.4), (19, .1), (19, .8), (19, 1.2)):
    add(sfx, S(k, t), pop(470 + (S(k, t) * 37) % 300))
add(sfx, S(3, .5), hum(1.6)); add(sfx, S(1, .8), hum(4))
for k in (0, 3, 9, 14, 16, 19): add(sfx, S(k, 0), hit(), .8)
for k, t in ((1, 5), (7, 4.6), (9, 1.4), (11, 1.4), (12, 3.4), (14, 1.2), (15, 3.4), (16, 3.2)): add(sfx, S(k, t), ding())
vo = np.zeros(N)
for i in range(len(D)):
    p = f'vt/{i:02d}.wav'
    if not os.path.exists(p): continue
    with wave.open(p) as w: x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float) / 32768; sr = w.getframerate()
    if sr != SR: x = np.interp(np.arange(int(len(x) * SR / sr)) * sr / SR, np.arange(len(x)), x)
    add(vo, starts[i] + .05, x / (np.abs(x).max() + 1e-9) * .9)
ev = np.convolve(np.abs(vo), np.ones(4410) / 4410, 'same'); mus *= 1 - .6 * np.clip(ev * 12, 0, 1)
fade = np.ones(N); e = int(starts[-1] * SR); fade[e:] = np.linspace(1, .25, N - e)
out = np.tanh((mus * fade * .42 + sfx * .5 + vo) * 1.2) * .8
with wave.open('fx.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.stack([out, out], 1) * 32767).astype('<i2').tobytes())
print('ok fx.wav', round(T, 1), 's')
