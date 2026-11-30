"""Duración de escenas y subtítulos -> dur.js. Con voz usa vt/NN.wav; con --sin-voz estima por caracteres."""
import json, re, sys, wave, os

G = json.load(open('guion.json', encoding='utf-8'))
SIN_VOZ = '--sin-voz' in sys.argv
PAUSA = 0.25          # aire entre frases
INICIO = 0.35         # la voz empieza un poco después del primer cuadro
FINAL = 2.2           # logo al final

REEMPLAZOS = [
    (r'sumiago punto com, barra claude, barra mcp', 'sumiago.com/claude/mcp'),
    (r'sumiago punto com', 'sumiago.com'),
    (r'ochocientos mil pesos', '800.000 pesos'),
]

def texto_sub(t):
    for a, b in REEMPLAZOS:
        t = re.sub(a, b, t, flags=re.I)
    return t

def dur_voz(i, txt):
    p = f'vt/{i:02d}.wav'
    if not SIN_VOZ and os.path.exists(p):
        with wave.open(p) as w:
            return w.getnframes() / w.getframerate()
    return max(2.0, len(txt) / 15.5)

escenas, caps, t = [], [], INICIO
for i, e in enumerate(G['escenas']):
    v = dur_voz(i, e['voz'])
    d = v + PAUSA + (FINAL if i == len(G['escenas']) - 1 else 0)
    if i == 0: d += INICIO; ini = 0.0
    else: ini = t
    voz_ini = t if i else INICIO
    escenas.append({'id': e['id'], 'start': round(ini, 3), 'dur': round(d, 3), 'voz': round(voz_ini, 3), 'vdur': round(v, 3)})
    clave = [w.lower().strip('.,:¿?') for w in re.findall(r'\*([^*]+)\*', e['sub'])[0].split()] if '*' in e['sub'] else []
    palabras = texto_sub(e['voz']).split()
    # bloques de 2-3 palabras, tiempo proporcional a las letras
    bloques, b = [], []
    for w in palabras:
        b.append(w)
        if len(b) == 3 or (len(b) >= 2 and re.search(r'[.,:?]$', w)):
            bloques.append(b); b = []
    if b: bloques.append(b)
    tot = sum(len(' '.join(x)) for x in bloques)
    tt = voz_ini
    for x in bloques:
        dd = v * len(' '.join(x)) / tot
        caps.append({'t0': round(tt, 3), 't1': round(tt + dd, 3), 'w': x,
                     'hl': [k for k, w in enumerate(x) if w.lower().strip('.,:¿?') in clave]})
        tt += dd
    t = ini + d if i == 0 else t + d

total = escenas[-1]['start'] + escenas[-1]['dur']
open('dur.js', 'w', encoding='utf-8').write('window.ESC=' + json.dumps(escenas, ensure_ascii=False) + ';\nwindow.CAPS=' + json.dumps(caps, ensure_ascii=False) + f';\nwindow.TOTAL={total:.3f};\n')
print(f'{len(escenas)} escenas, {total:.1f} s')
