"""Cada escena dura su frase + 0,2 s (mínimo 55 % del tiempo de diseño) y su animación se acelera o frena para caber.
Escribe dur.json, k.json y dur.js (los lee anim.html)."""
import json, subprocess
BASE = [3.1, 1.8, 4.8, 3.6, 2.7, 5.8, 2.8, 1.6, 2.4, 1.6, 3.8, 2.5, 2.8, 1.7, 4.1, 1.6, 4.6, 2.0, 5.0, 2.6, 3.5, 2.5, 1.6, 2.4, 4.5, 3.6, 2.8, 4.3, 3.4, 3.2]  # la 29 (logo) va sin voz
NV = len(BASE) - 1
vd = [float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'vt/{i:02d}.wav'])) for i in range(NV)]
d = [round(max(v + 0.2, BASE[i] * 0.55), 2) for i, v in enumerate(vd)] + [BASE[-1]]
k = [round(min(1.85, max(.75, BASE[i] / d[i])), 3) for i in range(NV)] + [1]
json.dump(d, open('dur.json', 'w')); json.dump(k, open('k.json', 'w'))
open('dur.js', 'w').write('window.DUR=' + json.dumps(d) + ';window.K=' + json.dumps(k) + ';')
print(d, k, round(sum(d), 2))
