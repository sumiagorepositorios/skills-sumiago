"""voz + música suave + efectos sincronizados con los eventos del render -> mix.wav"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sonido import *

m = musica('lofi', 0, None, 0.85, False)
for i in range(1, len(T.lines)): add(sfx, whoosh(), L(i) - 0.15, 0.2)
for k in range(5): add(sfx, pop(800 + k * 60), L(0, 0.8 + k * 0.45), 0.15)
add(sfx, ding(1318, 0.6), EV['minuto0'] - 0.2, 0.2)
add(sfx, click(), EV['dash1'] - 0.2, 0.3); add(sfx, click(), EV['copia1'], 0.45); add(sfx, ding(1568, 0.6), EV['copia1'] + 0.1, 0.22)
for e in ('redes2', 'estados2', 'whats2'): add(sfx, pop(1000), EV[e] - 0.05, 0.25)
add(sfx, click(), EV['abre3'] - 0.1, 0.4)
add(sfx, pop(900), EV['formulario4'] - 0.4, 0.25)
for e, n in (('nombre4', 11), ('correo4', 16), ('whats4', 16)):
    for k in range(n): add(sfx, click(), EV[e] - 0.15 + k * 0.045, 0.06)
add(sfx, click(), L(5) - 0.45, 0.4)
add(sfx, whoosh(), EV['cae5'] - 0.2, 0.3); add(sfx, thud(), EV['cae5'] + 0.35, 0.3); add(sfx, ding(1318, 0.8), EV['cae5'] + 0.4, 0.22)
for e in ('etiqueta5', 'correo5', 'hoy5'): add(sfx, pop(1100), EV[e] - 0.1, 0.2)
add(sfx, vibra(0.5), EV['aviso6'] - 0.5, 0.35); add(sfx, msg(), EV['aviso6'] - 0.45, 0.3)
add(sfx, click(), EV['tunnels7'] - 0.3, 0.4); add(sfx, thud(), EV['tunnels7'] + 0.2, 0.25)
add(sfx, click(), EV['toca8'] + 0.35, 0.45); add(sfx, msg(), EV['mensaje8'] - 0.2, 0.3)
add(sfx, whoosh(), EV['arrastra9'] + 0.1, 0.25); add(sfx, pop(900), EV['contactado9'], 0.25); add(sfx, pop(1050), EV['interesado9'] + 0.1, 0.25)
add(sfx, click(), EV['menu9'] - 0.1, 0.4); add(sfx, pop(1100), EV['menu9'] + 0.6, 0.22)
for k in range(3): add(sfx, pop(850 + k * 120), EV['registra10'] - 0.2 + k * 0.25, 0.22)
add(sfx, riser(0.5), EV['activo10'] - 0.5, 0.18); add(sfx, confeti(), EV['activo10'] + 0.2, 0.3); add(sfx, ding(1568, 1.0), EV['activo10'] + 0.2, 0.22)
for k in range(20): add(sfx, click(), EV['nota11'] + k * 0.085, 0.05)
add(sfx, click(), EV['seguim11'] + 0.4, 0.4); add(sfx, pop(1100), EV['hoy11'] - 0.3, 0.3)
add(sfx, ding(1046, 1.0), L(12, 0.1), 0.22); add(sfx, ding(1568, 1.2), EV['respuesta12'] - 0.3, 0.25); add(sfx, ding(2093, 1.2), EV['respuesta12'] - 0.22, 0.18)
mezclar(m, vol_musica=0.24)
