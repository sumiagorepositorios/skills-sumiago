"""Línea de tiempo: frases seguidas, papeles al viento, inscripción, perfil publicado, "2 meses después", segunda llamada y logo.
Escribe tl.json / tl.js con subtítulos y la boca de cada personaje cuadro a cuadro."""
import json, wave, numpy as np, re
g = json.load(open('dialogo.json', encoding='utf-8')); W = json.load(open('palabras.json', encoding='utf-8'))
FPS = 30
def dur(i):
    with wave.open(f'vt/{i:02d}.wav') as w: return w.getnframes() / w.getframerate()
ev = []; t = 0.4
for i in range(18):
    ev.append({'i': i, 'who': g[i][0], 's': round(t, 2), 'd': round(dur(i), 2)})
    t += dur(i) + (0.35 if i != 16 else 0.15)
app = t + 1.0; pub = app + 3.6; meses = pub + 2.6; t = meses + 2.6
for i in (18, 19):
    ev.append({'i': i, 'who': g[i][0], 's': round(t, 2), 'd': round(dur(i), 2)}); t += dur(i) + 0.4
cierre = t + 0.4; total = cierre + 3.8
caps = []
for e in ev:
    sw = g[e['i']][1].split(); aw = [x for x in W[str(e['i'])] if x[0].strip()]
    n, m = len(sw), len(aw)
    times = [(aw[min(m - 1, round(k * m / n))][1] if m else k * e['d'] / n) for k in range(n)]
    k = 0
    while k < n:
        j = k + 1
        while j < n and j - k < 3 and not re.search(r'[.,?!:]$', sw[j - 1]): j += 1
        caps.append({'who': e['who'], 't': round(e['s'] + times[k], 2), 'txt': ' '.join(sw[k:j])}); k = j
for a, b in zip(caps, caps[1:]): a['e'] = b['t'] if b['t'] - a['t'] < 2.5 else a['t'] + 2.2
caps[-1]['e'] = caps[-1]['t'] + 1.6
N = int(total * FPS) + 2; boca = {'ella': np.zeros(N), 'el': np.zeros(N)}
for e in ev:
    with wave.open(f"vt/{e['i']:02d}.wav") as w: x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float) / 32768; sr = w.getframerate()
    hop = sr // FPS
    for f in range(len(x) // hop):
        fi = int(e['s'] * FPS) + f
        if fi < N: boca[e['who']][fi] = np.sqrt(np.mean(x[f * hop:(f + 1) * hop] ** 2))
for k in boca:
    b = boca[k]; b = np.clip(b / (np.percentile(b[b > 0], 90) + 1e-9), 0, 1); boca[k] = [round(float(v), 2) for v in b]
tl = {'ev': ev, 'caps': caps, 'app': round(app, 2), 'pub': round(pub, 2), 'meses': round(meses, 2), 'cierre': round(cierre, 2), 'total': round(total, 2), 'boca': boca}
json.dump(tl, open('tl.json', 'w'), ensure_ascii=False)
open('tl.js', 'w').write('window.TL=' + json.dumps(tl, ensure_ascii=False) + ';')
print('total', round(total, 2), 'app', round(app, 2), 'pub', round(pub, 2), 'cierre', round(cierre, 2))
