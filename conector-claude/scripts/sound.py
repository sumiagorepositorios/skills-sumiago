"""Música de fondo (generada, sin derechos), efectos sincronizados con eventos.json y voz (vt/NN.wav si existe) -> fx.wav"""
import json, os, re, wave
import numpy as np

SR = 44100
txt = open('dur.js', encoding='utf-8').read()
ESC = json.loads(re.search(r'ESC=(.*?);\n', txt).group(1))
TOTAL = float(re.search(r'TOTAL=([\d.]+)', txt).group(1))
EV = json.load(open('eventos.json'))
N = int((TOTAL + .5) * SR)
mus = np.zeros(N); fx = np.zeros(N); voz = np.zeros(N)
rng = np.random.default_rng(7)
t_ = lambda d: np.arange(int(d * SR)) / SR

def add(buf, t0, x, g=1.0):
    i = int(t0 * SR)
    if i >= N: return
    x = x[:N - i]; buf[i:i + len(x)] += x * g

# --- música: acordes suaves (Am F C G) + bajo + hi-hat suave, 100 bpm
BPM = 100; beat = 60 / BPM
acordes = [[220, 261.6, 329.6], [174.6, 220, 261.6], [261.6, 329.6, 392], [196, 246.9, 293.7]]
compas = 4 * beat
k = 0; t = 0.0
while t < TOTAL + compas:
    ch = acordes[k % 4]
    tt = t_(compas)
    env = np.minimum(1, tt / .4) * np.exp(-tt / 3.5)
    pad = sum(np.sin(2 * np.pi * f * tt) + .3 * np.sin(2 * np.pi * f * 2.003 * tt) for f in ch) * env * .05
    add(mus, t, pad)
    for b in range(4):
        tb = t_(beat * .9)
        bajo = np.sin(2 * np.pi * ch[0] / 2 * tb) * np.exp(-tb / .35) * .16
        add(mus, t + b * beat, bajo)
        kick = np.sin(2 * np.pi * (55 + 80 * np.exp(-t_(.25) / .03)) * t_(.25)) * np.exp(-t_(.25) / .08) * .35
        add(mus, t + b * beat, kick)
        hh = rng.standard_normal(int(.05 * SR)) * np.exp(-t_(.05) / .012) * .05
        add(mus, t + b * beat + beat / 2, hh)
    t += compas; k += 1

# --- efectos
def whoosh():
    d = .45; tt = t_(d); n = rng.standard_normal(len(tt))
    n = np.convolve(n, np.ones(12) / 12, 'same')
    return n * np.sin(np.pi * tt / d) ** 2 * .5
def click():
    tt = t_(.05); return (np.sin(2 * np.pi * 2200 * tt) * .5 + rng.standard_normal(len(tt)) * .3) * np.exp(-tt / .008) * .6
def key():
    tt = t_(.03); return rng.standard_normal(len(tt)) * np.exp(-tt / .005) * .22
def pop():
    tt = t_(.18); f = 500 + 900 * np.exp(-tt / .03); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / .06) * .5
def stamp():
    tt = t_(.5); return (np.sin(2 * np.pi * 70 * tt) * .9 + rng.standard_normal(len(tt)) * .4 * np.exp(-tt / .02)) * np.exp(-tt / .12) * .8
def ding():
    tt = t_(1.0); return (np.sin(2 * np.pi * 1318 * tt) + .5 * np.sin(2 * np.pi * 1976 * tt)) * np.exp(-tt / .35) * .25
SFX = {'whoosh': whoosh, 'click': click, 'key': key, 'pop': pop, 'stamp': stamp, 'ding': ding}
for e in EV:
    add(fx, e['t'], SFX[e['k']]())

# --- voz por escena
hay_voz = False
for i, e in enumerate(ESC):
    p = f'vt/{i:02d}.wav'
    if not os.path.exists(p): continue
    with wave.open(p) as w:
        sr, ch = w.getframerate(), w.getnchannels()
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
    if ch == 2: a = a.reshape(-1, 2).mean(1)
    if sr != SR: a = np.interp(np.arange(0, len(a), sr / SR), np.arange(len(a)), a)
    add(voz, e['voz'], a); hay_voz = True

# la música baja cuando habla el narrador
if hay_voz:
    envv = np.convolve(np.abs(voz), np.ones(4410) / 4410, 'same')
    duck = 1 - .55 * np.clip(envv / .05, 0, 1)
else:
    duck = 1
fin = np.clip((TOTAL - np.arange(N) / SR) / 1.5, 0, 1)
mix = mus * .55 * duck * fin + fx * .8 + voz * 1.0
mix = mix / max(1, np.abs(mix).max() / .95)
st = np.stack([mix, mix], 1)
with wave.open('fx.wav', 'w') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((st * 32767).astype(np.int16).tobytes())
print('fx.wav', round(TOTAL, 1), 's', 'con voz' if hay_voz else 'sin voz')
