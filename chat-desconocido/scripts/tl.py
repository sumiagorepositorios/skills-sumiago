"""Línea de tiempo del Día 75: frases seguidas, desconexión, 'tres meses después' y cierre.
Escribe tl.json (lo lee anim.html como tl.js) y la boca de cada personaje cuadro a cuadro."""
import json, wave, numpy as np, re
g = json.load(open('dialogo.json', encoding='utf-8')); W = json.load(open('palabras.json', encoding='utf-8'))
FPS = 30
def dur(i):
    with wave.open(f'vt/{i:02d}.wav') as w: return w.getnframes() / w.getframerate()
ev = []; t = 0.5
for i in range(14):
    ev.append({'i': i, 'who': g[i][0], 's': round(t, 2), 'd': round(dur(i), 2)}); t += dur(i) + (0.45 if g[i][0] == 'ella' else 0.3)
t -= 0.3; disc = t                    # el chico se corta a media frase
t += 1.8; ev.append({'i': 14, 'who': 'ella', 's': round(t, 2), 'd': round(dur(14), 2)}); t += dur(14) + 0.6
meses = t; t += 2.4
final = t; t += 0.6; ev.append({'i': 15, 'who': 'ella', 's': round(t, 2), 'd': round(dur(15), 2)}); t += dur(15) + 1.6
cierre = t; total = t + 3.4
# subtítulos: palabras del guion con los tiempos del reconocimiento de voz
caps = []
for e in ev:
    sw = g[e['i']][1].split(); aw = [x for x in W[str(e['i'])] if x[0].strip()]
    n, m = len(sw), len(aw)
    times = [(aw[min(m - 1, round(k * m / n))][1] if m else k * e['d'] / n) for k in range(n)]
    k = 0
    while k < n:
        j = k + 1
        while j < n and j - k < 3 and not re.search(r'[.,?!]$', sw[j - 1]): j += 1
        caps.append({'who': e['who'], 't': round(e['s'] + times[k], 2), 'txt': ' '.join(sw[k:j])}); k = j
for a, b in zip(caps, caps[1:]): a['e'] = b['t'] if b['t'] - a['t'] < 2.5 else a['t'] + 2.2
caps[-1]['e'] = caps[-1]['t'] + 2
# boca: volumen de cada voz por cuadro
N = int(total * FPS) + 2; boca = {'ella': np.zeros(N), 'el': np.zeros(N)}
for e in ev:
    with wave.open(f"vt/{e['i']:02d}.wav") as w: x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float) / 32768; sr = w.getframerate()
    hop = sr // FPS
    for f in range(len(x) // hop):
        v = np.sqrt(np.mean(x[f * hop:(f + 1) * hop] ** 2)); fi = int((e['s']) * FPS) + f
        if fi < N: boca[e['who']][fi] = v
for k in boca:
    b = boca[k]; b = np.clip(b / (np.percentile(b[b > 0], 90) + 1e-9), 0, 1); boca[k] = [round(float(v), 2) for v in b]
tl = {'ev': ev, 'caps': caps, 'disc': round(disc, 2), 'meses': round(meses, 2), 'final': round(final, 2), 'cierre': round(cierre, 2), 'total': round(total, 2), 'boca': boca}
json.dump(tl, open('tl.json', 'w'), ensure_ascii=False)
open('tl.js', 'w').write('window.TL=' + json.dumps(tl, ensure_ascii=False) + ';')
print('total', round(total, 2), 'disc', round(disc, 2), 'meses', round(meses, 2), 'cierre', round(cierre, 2), len(caps), 'subtítulos')
