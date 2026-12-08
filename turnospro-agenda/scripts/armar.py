"""Arma el video completo después de voz.py:  python armar.py nombre   -> nombre.mp4 (9:16)"""
import json, os, subprocess, sys
nombre = sys.argv[1] if len(sys.argv) > 1 else 'video'
py = sys.executable
for s in ('export.py', 'mix.py', 'page.py'): subprocess.run([py, s], check=True)
total = json.load(open('timing.json'))['total']; mitad = round(total / 2 * 30) / 30
ps = [subprocess.Popen([py, 'rend.py', str(a), str(b), f]) for a, b, f in ((0, mitad, 'p1.mp4'), (mitad, total, 'p2.mp4'))]
if any(p.wait() for p in ps): sys.exit('Falló el render')
open('partes.txt', 'w').write("file 'p1.mp4'\nfile 'p2.mp4'\n")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'partes.txt', '-c', 'copy', 'mudo.mp4'], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'mudo.mp4', '-i', 'mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', nombre + '.mp4'], check=True)
print('Listo:', nombre + '.mp4')
