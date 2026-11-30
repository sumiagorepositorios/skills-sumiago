"""Duración de cada escena según su voz (frase + 0,25 s), velocidad de la animación y subtítulos palabra por palabra.
Escribe dur.json, k.json, dur.js y caps.js (los lee anim.html). Sin voz (--sin-voz) estima ~14 letras por segundo."""
import json, os, subprocess, sys
BASE = [4.3, 5.6, 3.6, 6.1, 2.0, 6.1, 4.8, 5.4, 5.0, 2.6, 4.8, 3.1, 5.9, 3.9, 3.6, 4.8, 5.9, 5.1, 3.2, 3.2]  # la última (logo) va sin voz
g = json.load(open('guion.json', encoding='utf-8')); NV = len(g)
def dur(i):
    if '--sin-voz' in sys.argv or not os.path.exists(f'vt/{i:02d}.wav'): return len(g[i][0]) / 14
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'vt/{i:02d}.wav']))
vd = [dur(i) for i in range(NV)]
d = [round(max(v + 0.25, BASE[i] * 0.6), 2) for i, v in enumerate(vd)] + [BASE[-1]]
k = [round(min(1.8, max(.7, BASE[i] / d[i])), 3) for i in range(NV)] + [1]
caps = []
for i, (_, cap) in enumerate(g):
    ws = cap.split(); tot = sum(len(w) + 1 for w in ws); acc = 0; out = []
    for w in ws:
        h = w.startswith('*'); s = w.replace('*', '')
        out.append({'s': s, 'h': h, 't': round(0.05 + acc / tot * vd[i] * 0.97, 2)}); acc += len(s) + 1
    caps.append({'w': out})
json.dump(d, open('dur.json', 'w')); json.dump(k, open('k.json', 'w'))
open('dur.js', 'w').write('window.DUR=' + json.dumps(d) + ';window.K=' + json.dumps(k) + ';')
open('caps.js', 'w', encoding='utf-8').write('window.CAPS=' + json.dumps(caps, ensure_ascii=False) + ';')
print('total', round(sum(d), 1), 's')
