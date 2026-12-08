# Limpia los audios de Voces IA: quita silencios, colas raras y zumbidos del final, y baja el ruido.
# Uso: python limpiar.py   (lee l1.mp3 … l7.mp3 y crea l1.wav … l7.wav)
import subprocess, numpy as np
for i in range(1, 8):
    src = f'l{i}.mp3'
    a = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', src, '-ac', '1', '-ar', '24000', '-f', 's16le', '-']), np.int16).astype(float) / 32768
    hop = 1200; r = np.array([np.sqrt(np.mean(a[j:j + hop] ** 2)) for j in range(0, len(a) - hop, hop)])
    on = r > 0.025; segs = []; k = 0
    while k < len(on):
        if on[k]:
            s = k
            while k < len(on) and on[k]: k += 1
            segs.append([s, k])
        else: k += 1
    def basura(sg, prev):
        n = sg[1] - sg[0]; m = r[sg[0]:sg[1]].max(); gap = sg[0] - prev[1]
        return (n <= 3 and gap >= 1) or (m < 0.06 and gap >= 3)
    while len(segs) > 1 and basura(segs[-1], segs[-2]): segs.pop()
    st = max(0, segs[0][0] * 0.05 - 0.04); en = segs[-1][1] * 0.05 + 0.06
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af',
        f'atrim={st:.3f}:{en:.3f},asetpts=PTS-STARTPTS,highpass=f=70,afftdn=nr=10:nf=-45,agate=threshold=0.02:ratio=4:attack=5:release=120,afade=t=in:d=0.02,afade=t=out:st={en - st - 0.07:.3f}:d=0.07',
        '-ar', '44100', '-c:a', 'pcm_s16le', f'l{i}.wav'])
    print(f'l{i}: {st:.2f}-{en:.2f} s')
