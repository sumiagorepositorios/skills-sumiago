"""Agrega las pausas dramáticas al final de cada línea (para que el video dure 1:03) y guarda la duración hablada real.
Correr después de voz.py. Crea vo/pNN.wav, voice.wav, durs.json y spoken.json."""
import json, subprocess
EXTRA = [.6, 0, .6, .6, .6, .6, 1.2, 1.2, .6, 1.4, 1.0, 1.6, 1.0, 0]
dur = lambda f: float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
durs, spoken = [], []
for i, e in enumerate(EXTRA):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'vo/{i:02d}.wav', '-af', f'apad=pad_dur={e}', '-ac', '1', '-ar', '44100', f'vo/p{i:02d}.wav'], check=True)
    durs.append(dur(f'vo/p{i:02d}.wav')); spoken.append(dur(f'vo/{i:02d}.wav') - 0.2)
json.dump(durs, open('durs.json', 'w')); json.dump(spoken, open('spoken.json', 'w'))
open('lst.txt', 'w').write(''.join(f"file 'vo/p{i:02d}.wav'\n" for i in range(len(durs))))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'lst.txt', '-c', 'copy', 'voice.wav'], check=True)
print('voice.wav', round(sum(durs), 2), 's')
