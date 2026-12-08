import json, subprocess, sys, os
WHOOSH = os.environ.get('WHOOSH') == '1'   # sin whoosh por defecto
A = sys.argv[1]; T = json.load(open('tiempos.json')); S = ''
tot = T[-1]['t0'] + T[-1]['dur'] + 1.6
args = ['ffmpeg', '-v', 'error', '-y']; fil = []; n = 0
for i, x in enumerate(T):
    args += ['-i', f'{A}/l{i+1}.wav']; ms = int(x['t0'] * 1000)
    fil.append(f'[{n}]aresample=44100,aformat=channel_layouts=mono,volume=1.6,adelay={ms}|{ms}[v{i}]'); n += 1
args += ['-stream_loop', '-1', '-i', S + 'musica-suave.mp3']; mi = n; n += 1
fil.append(f'[{mi}]atrim=0:{tot:.2f},aresample=44100,aformat=channel_layouts=mono,volume=0.55,afade=t=out:st={tot-1.5:.2f}:d=1.5[mus]')
wl = []
for i, x in enumerate(T[1:] if WHOOSH else [], 1):
    args += ['-i', S + 'whoosh.mp3']; ms = int(max(0, x['t0'] - 0.3) * 1000)
    fil.append(f'[{n}]aresample=44100,aformat=channel_layouts=mono,volume=0.45,adelay={ms}|{ms}[w{i}]'); wl.append(f'[w{i}]'); n += 1
fil.append(''.join(f'[v{i}]' for i in range(len(T))) + f'amix=inputs={len(T)}:normalize=0:duration=longest,apad=whole_dur={tot:.2f},asplit=2[voz][sc]')
fil.append('[mus][sc]sidechaincompress=threshold=0.05:ratio=3:attack=20:release=400[duck]')
fil.append('[voz][duck]' + ''.join(wl) + f'amix=inputs={2+len(wl)}:normalize=0:duration=first,atrim=0:{tot:.2f},loudnorm=I=-15:TP=-1.5:LRA=9[out]')
subprocess.check_call(args + ['-filter_complex', ';'.join(fil), '-map', '[out]', '-ar', '44100', 'final.wav'])
