import json, subprocess, sys
A = sys.argv[1]; T = json.load(open('tiempos.json'))
tot = T[-1]['t0'] + T[-1]['dur'] + 1.4
args = ['ffmpeg', '-v', 'error', '-y']; fil = []
for i, x in enumerate(T):
    args += ['-i', f'{A}/s{i+1}.wav']; ms = int(x['t0'] * 1000)
    fil.append(f'[{i}]aresample=44100,aformat=channel_layouts=mono,adelay={ms}|{ms}[v{i}]')
n = len(T); args += ['-stream_loop', '-1', '-i', 'musica-suave.mp3']
fil.append(f'[{n}]atrim=0:{tot:.2f},aresample=44100,aformat=channel_layouts=mono,volume=0.55,afade=t=out:st={tot-1.5:.2f}:d=1.5[mus]')
fil.append(''.join(f'[v{i}]' for i in range(n)) + f'amix=inputs={n}:normalize=0:duration=longest,apad=whole_dur={tot:.2f},asplit=2[voz][sc]')
fil.append('[mus][sc]sidechaincompress=threshold=0.05:ratio=3:attack=20:release=400[duck]')
fil.append(f'[voz][duck]amix=inputs=2:normalize=0:duration=first,atrim=0:{tot:.2f},loudnorm=I=-15:TP=-1.5:LRA=9[out]')
subprocess.check_call(args + ['-filter_complex', ';'.join(fil), '-map', '[out]', '-ar', '44100', 'final.wav'])
