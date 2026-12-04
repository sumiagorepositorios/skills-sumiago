"""voz + audio del clip de apertura (si hay clip.mp4) + música + efectos -> mix.wav"""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sonido import *

clip = None
if os.path.exists('clip.mp4'):  # audio original del clip durante la escena 0
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'clip.mp4', '-t', str(T.durs[0]), '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout
    clip = np.frombuffer(raw, np.int16).astype(np.float32) / 32768 * 0.9
    fo = int(0.4 * SR); clip[-fo:] *= np.linspace(1, 0, min(fo, len(clip)))

m = musica('tension', L(1), L(5)) + musica('pop', L(5) - 0.2)
add(sfx, riser(0.6), L(1) - 0.5, 0.3); add(sfx, thud(), L(1), 0.4)
for i in range(2, len(T.lines)): add(sfx, whoosh(), L(i) - 0.15, 0.3)
for k in range(14): add(sfx, click(), EV['supero1'] + k * 0.06, 0.15)
add(sfx, thud(), EV['millones1'], 0.4); add(sfx, ding(1568, 0.6), EV['millones1'], 0.25)
for k in range(12): add(sfx, coin(), L(2) + k * 0.2, 0.08)
add(sfx, cash(), EV['cuatro2'], 0.4)
add(sfx, pop(700), L(3), 0.3); add(sfx, thud(), EV['grabar3'], 0.4)
add(sfx, pop(1000), EV['hacerlo4'] - 0.3, 0.35)
add(sfx, ding(1318, 0.8), EV['sumi5'] - 0.2, 0.3); add(sfx, ding(1760, 0.6), EV['ganar5'] - 0.2, 0.3)
add(sfx, pop(900), EV['videos5'] - 0.4, 0.3); add(sfx, pop(1100), EV['rostro5'] - 0.4, 0.3)
for e in ('market6', 'clasif6', 'virales6', 'portada6', 'marketing6'): add(sfx, pop(1000), EV[e] - 0.25, 0.35)
add(sfx, pop(900), EV['minutos7'] - 0.3, 0.3)
for k in range(int(max(0, L(8) - EV['minutos7']) / 0.5)): add(sfx, click(), EV['minutos7'] + k * 0.5, 0.12)
add(sfx, click(), EV['unete8'] - 0.15, 0.5); add(sfx, ding(1568, 0.6), EV['unete8'], 0.3)
for k in range(6): add(sfx, pop(700 + k * 120), EV['facturar9'] + k * 0.15, 0.2)
for k in range(3): add(sfx, coin(), EV['ingresos9'] - 0.3 + k * 0.25, 0.3)
add(sfx, riser(1.0), EV['puerta10'] - 0.6, 0.25); add(sfx, ding(1046, 1.2), EV['exito10'] - 0.3, 0.3); add(sfx, ding(1568, 1.2), EV['exito10'] - 0.2, 0.2)
mezclar(m, extra=clip)
