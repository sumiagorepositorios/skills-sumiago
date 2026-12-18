"""Mezcla: voz (voz/vNN.wav en el inicio de cada escena) + música alegre sintetizada + tijeras y campanitas."""
import json, subprocess, wave, numpy as np
info = json.loads(subprocess.check_output(['python3', 'render.py', 'info']))
SR = 44100; T = info['TOTAL']; n = int(T * SR); out = np.zeros(n)
def lee(f):
    with wave.open(f) as w: return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
voz = np.zeros(n)
for i, (k, t0, t1) in enumerate(info['escenas']):
    v = lee(f'voz/v{i:02d}.wav'); a = int(t0 * SR); voz[a:a + len(v)] += v[:n - a]
# música: acordes I-V-vi-IV con bajo y marimba, 104 bpm
t = np.arange(n) / SR; bpm = 104; beat = 60 / bpm
notas = [[60, 64, 67], [67, 71, 74], [69, 72, 76], [65, 69, 72]]
f = lambda m: 440 * 2 ** ((m - 69) / 12)
mus = np.zeros(n)
for b in range(int(T / beat) + 1):
    ac = notas[(b // 4) % 4]; s0 = int(b * beat * SR); L = int(beat * SR * 0.9)
    if s0 >= n: break
    tt = np.arange(min(L, n - s0)) / SR; env = np.exp(-tt * 5)
    m = ac[(b * 2) % 3] + (12 if b % 2 else 0)
    mus[s0:s0 + len(tt)] += 0.22 * np.sin(2 * np.pi * f(m) * tt) * env + 0.08 * np.sin(4 * np.pi * f(m) * tt) * env
    if b % 2 == 0: mus[s0:s0 + len(tt)] += 0.25 * np.sin(2 * np.pi * f(ac[0] - 24) * tt) * np.exp(-tt * 3)
    kk = min(int(0.05 * SR), n - s0); mus[s0:s0 + kk] += 0.25 * np.sin(2 * np.pi * 60 * np.arange(kk) / SR) * np.exp(-np.arange(kk) / SR * 60)
# tijeras (ruido corto filtrado) cada medio segundo
rng = np.random.default_rng(1); sfx = np.zeros(n)
for k in np.arange(0.6, T - 1, 0.55):
    a = int(k * SR); L = int(0.04 * SR); z = rng.standard_normal(L) * np.exp(-np.arange(L) / SR * 90)
    z = np.diff(np.concatenate([[0], z])); sfx[a:a + L] += 0.12 * z
def ding(at, fr=1318, v=0.35):
    a = int(at * SR); L = min(int(0.7 * SR), n - a); tt = np.arange(L) / SR
    sfx[a:a + L] += v * (np.sin(2 * np.pi * fr * tt) + 0.4 * np.sin(2 * np.pi * fr * 2.01 * tt)) * np.exp(-tt * 6)
E = {k: (t0, t1) for k, t0, t1 in info['escenas']}
s0, s1 = E['sellos']; d = (s1 - s0 - 0.4) * 0.85 / 5
for j in range(5): ding(s0 + j * d + 0.05, 1046 + j * 130, 0.3)
ding(E['feliz'][0] + 0.3, 1568, 0.4); ding(E['recordar'][0] + 0.4, 1760, 0.35); ding(E['recordar'][0] + 1.5, 1760, 0.3); ding(E['like'][0] + 0.1, 1318, 0.45)
# mezcla con la música bajando cuando habla
envv = np.convolve(np.abs(voz), np.ones(4410) / 4410, 'same'); duck = 1 - 0.65 * np.clip(envv / 0.04, 0, 1)
mix = voz * 1.0 + mus * 0.32 * duck + sfx * 0.7
fade = np.ones(n); fl = int(1.2 * SR); fade[-fl:] = np.linspace(1, 0, fl); mix *= fade
mix /= max(1e-6, np.abs(mix).max()) / 0.92
with wave.open('salida/mix.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('ok', T)
