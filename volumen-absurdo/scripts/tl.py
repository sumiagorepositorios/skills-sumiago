"""Escenas, palabras y bloques de subtítulos -> dur.js (estilo palabra por palabra)."""
import json, re, sys, wave, os

G = json.load(open('guion.json', encoding='utf-8'))
SIN_VOZ = '--sin-voz' in sys.argv
PAUSA, INICIO, FINAL = 0.3, 0.3, 2.6
REEMPLAZOS = [(r'sesenta y seis', '66'), (r'noventa', '90'), (r'primer no duele', 'primer «no» duele'), (r'Comenta SUMIAGO', 'Comenta «SUMIAGO»')]

def sub(t):
    for a, b in REEMPLAZOS: t = re.sub(a, b, t)
    return t

def dur_voz(i, txt):
    p = f'vt/{i:02d}.wav'
    if not SIN_VOZ and os.path.exists(p):
        with wave.open(p) as w: return w.getnframes() / w.getframerate()
    return max(2.0, len(txt) / 15)

esc, words, chunks, t = [], [], [], 0.0
for i, e in enumerate(G['escenas']):
    v = dur_voz(i, e['voz'])
    ini = t
    vi = ini + (INICIO if i == 0 else 0.12)
    d = (vi - ini) + v + PAUSA + (FINAL if i == len(G['escenas']) - 1 else 0)
    esc.append({'id': e['id'], 'start': round(ini, 3), 'dur': round(d, 3), 'voz': round(vi, 3), 'vdur': round(v, 3)})
    ws = sub(e['voz']).split()
    # peso de cada palabra: letras + pausa si termina en puntuación
    pes = [len(w) + 2 + (6 if re.search(r'[.,:?]$', w) else 0) for w in ws]
    tot = sum(pes); tt = vi
    clave = set(e.get('clave', []))
    blq, cur, letras = [], [], 0
    for k, w in enumerate(ws):
        words.append({'t': round(tt, 3), 'w': w, 'k': 1 if w in clave else 0, 'c': len(chunks) + len(blq)})
        tt += v * pes[k] / tot
        cur.append(len(words) - 1); letras += len(w) + 1
        if letras > 24 or re.search(r'[.:?]$', w) or (re.search(r',$', w) and letras > 12):
            blq.append(cur); cur, letras = [], 0
    if cur: blq.append(cur)
    for b in blq:
        t0 = words[b[0]]['t']
        nb = words[b[-1] + 1]['t'] if b[-1] + 1 < len(words) else None
        chunks.append({'t0': t0, 'ws': b})
    t = ini + d

# fin de cada bloque = inicio del siguiente (o fin de la escena)
for k, c in enumerate(chunks):
    c['t1'] = chunks[k + 1]['t0'] if k + 1 < len(chunks) else esc[-1]['start'] + esc[-1]['dur']
total = esc[-1]['start'] + esc[-1]['dur']
open('dur.js', 'w', encoding='utf-8').write('window.ESC=' + json.dumps(esc, ensure_ascii=False) + ';\nwindow.WORDS=' + json.dumps(words, ensure_ascii=False)
    + ';\nwindow.CHUNKS=' + json.dumps(chunks, ensure_ascii=False) + f';\nwindow.TOTAL={total:.3f};\n')
print(f'{len(esc)} escenas, {len(chunks)} bloques, {total:.1f} s')
