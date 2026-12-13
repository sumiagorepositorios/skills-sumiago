"""Mezcla: voz + música de fondo bajita + efectos sincronizados -> mix.wav"""
import sys, numpy as np, wave, math
sys.argv = ['x', 'info']; sys.path.insert(0, '.')
import hormiga as J
SR = 44100; N = int(J.TOTAL * SR) + SR
rng = np.random.default_rng(3); sfx = np.zeros(N); voz = np.zeros(N)
S, E, wt = J.S, J.E, J.wt
def add(buf, sig, t, g=1.0):
    i = int(t * SR)
    if i < 0 or i >= N: return
    j = min(N, i + len(sig)); buf[i:j] += sig[:j - i] * g
def env(n, a, d): t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def pop(f0=500, f1=1100, dur=0.12):
    n = int(dur * SR); f = np.linspace(f0, f1, n); return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.04) * 0.5
def click(dur=0.02, g=0.4): n = int(dur * SR); return rng.standard_normal(n) * env(n, 0.0005, 0.004) * g
def ding(f=1320):
    n = int(0.9 * SR); t = np.arange(n) / SR; return (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 1.5 * t)) * env(n, 0.002, 0.25) * 0.25
def coin():
    n = int(0.35 * SR); t = np.arange(n) / SR; f = np.where(t < 0.07, 988, 1319)
    return np.sign(np.sin(2 * np.pi * f * t)) * 0.1 * env(n, 0.001, 0.12)
def whoosh(dur=0.45):
    n = int(dur * SR); x = rng.standard_normal(n); y = np.zeros(n); a = 0.0
    for k in range(n):
        c = 0.02 + 0.25 * math.sin(math.pi * k / n); a += c * (x[k] - a); y[k] = a
    return y * np.sin(np.linspace(0, np.pi, n)) ** 2 * 0.5
def boom():
    n = int(0.6 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * np.cumsum(np.linspace(90, 40, n)) / SR) * np.exp(-t / 0.18) * 0.5
def scurry(dur):
    n = int(dur * SR); x = rng.standard_normal(n) * 0.04
    m = (np.sin(2 * np.pi * 22 * np.arange(n) / SR) > 0.6).astype(float); return x * m * np.sin(np.linspace(0, np.pi, n))
WH = whoosh()
for s0, f in J.SCENES[1:]: add(sfx, WH, s0 - 0.1, 0.7)
# L0-1 pirámide
for k in range(18): add(sfx, click(0.02, 0.25), S[0] + 0.2 + k * 0.17)
add(sfx, boom(), wt(0, '547') - 0.05, 0.8); add(sfx, ding(1175), wt(0, '547'))
add(sfx, pop(300, 700, 0.2), S[1] - 0.05)
# L2-3 café
add(sfx, coin(), S[2] + 0.85); add(sfx, pop(500, 1000), wt(2, 'día'))
for k in range(4): add(sfx, coin(), S[3] + 0.7 + k * 0.55, 0.6)
for k in range(12): add(sfx, click(0.015, 0.2), S[3] + 0.3 + k * (wt(3, 'exactamente') - S[3] - 0.3) / 12)
add(sfx, ding(1568), wt(3, 'exactamente'))
# L4-5 mesa
for it in J.ITEMS: add(sfx, pop(500, 1100), J.item_t(it) + 0.05)
add(sfx, ding(1320), wt(4, 'baratas'))
add(sfx, boom(), wt(5, 'hormiga') - 0.2, 0.6); add(sfx, scurry(E[5] - wt(5, 'hormiga')), wt(5, 'hormiga'), 1.0)
add(sfx, pop(300, 200, 0.3), wt(5, 'sueldo'))
# L6 like
add(sfx, pop(400, 900), wt(6, 'like') - 0.2); add(sfx, click(0.03, 0.7), wt(6, 'like') + 0.2); add(sfx, ding(1760), wt(6, 'like') + 0.25)
# L7 calendario
for k in range(24): add(sfx, coin(), wt(7, '5') + k * (wt(7, 'año') - wt(7, '5')) / 24, 0.25)
add(sfx, ding(1568), wt(7, 'año'))
for j in range(5): add(sfx, pop(700, 1200, 0.08), wt(7, 'recuerdas') + j * 0.12, 0.6)
# L8 café X
add(sfx, boom(), wt(8, 'dejar') - 0.1, 0.5); add(sfx, WH, wt(8, 'claro') - 0.1, 0.8); add(sfx, ding(1320), wt(8, 'claro') + 0.2)
# L9-10 banco
add(sfx, click(0.03, 0.6), wt(9, 'abre')); add(sfx, pop(400, 900), S[9])
for k in range(10): add(sfx, click(0.012, 0.25), wt(9, 'súmalos') + k * 0.08)
add(sfx, ding(1568), wt(9, 'súmalos') + 0.9)
for n in range(len(J.BANK)): add(sfx, pop(800 if n in J.KEEP else 300, 1300 if n in J.KEEP else 200, 0.08), wt(10, 'decide') + n * 0.1 + 0.1, 0.5)
# L11-13
add(sfx, ding(1320), wt(11, 'sumiago'))
for j in range(10): add(sfx, coin(), wt(11, 'ingresos') + 0.4 + j * 0.22, 0.4)
add(sfx, WH, S[12], 0.6); add(sfx, ding(1760), wt(12, 'nómada'))
for k in range(7): add(sfx, click(0.012, 0.3), wt(13, 'comenta') + 0.1 + k * 0.07)
add(sfx, click(0.03, 0.7), wt(13, 'comenta') + 0.75); add(sfx, boom(), E[13] + 0.6, 0.6); add(sfx, ding(1320), E[13] + 0.7)
# voz
for i in range(len(J.L)):
    a, sr = J.wavdata(f'{J.VOZ}/l{i:02d}.wav'); add(voz, a, S[i])
# música (lo-fi suave)
bpm = 92; beat = 60 / bpm; mus = np.zeros(N)
chords = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]
for b in range(int(J.TOTAL / beat) + 2):
    t0 = b * beat; ch = chords[(b // 4) % 4]
    if b % 4 == 0:
        n = int(4 * beat * SR); tt = np.arange(n) / SR
        pad = sum(np.sin(2 * np.pi * 440 * 2 ** ((m - 69) / 12) * tt) + 0.3 * np.sin(2 * np.pi * 880 * 2 ** ((m - 69) / 12) * tt) for m in ch)
        e = np.minimum(1, tt / 0.3) * np.minimum(1, (4 * beat - tt) / 0.3); add(mus, pad * e * 0.05, t0)
        bn = int(beat * SR); tb = np.arange(bn) / SR
        bass = np.sin(2 * np.pi * 440 * 2 ** ((ch[0] - 12 - 69) / 12) * tb) * np.exp(-tb / 0.4) * 0.18
        for q in (0, 2): add(mus, bass, t0 + q * beat)
    kn = int(0.25 * SR); tk = np.arange(kn) / SR
    add(mus, np.sin(2 * np.pi * np.cumsum(np.linspace(120, 45, kn)) / SR) * np.exp(-tk / 0.08) * 0.3, t0)
    hn = int(0.05 * SR); add(mus, rng.standard_normal(hn) * np.exp(-np.arange(hn) / SR / 0.012) * 0.04, t0 + beat / 2)
fade = np.minimum(1, np.arange(N) / SR / 1.0) * np.minimum(1, (N / SR - np.arange(N) / SR) / 1.5)
mix = voz * 1.0 + mus * 0.28 * fade + sfx * 0.8
mix = mix / max(1e-6, np.abs(mix).max()) * 0.92
w = wave.open('mix.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close(); print('ok', N / SR)
