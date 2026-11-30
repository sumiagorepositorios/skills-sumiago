"""Cuadros del video con Chrome (Playwright).
  python shoot.py test 1,5,9            -> test_*.jpg (móvil)
  python shoot.py full [pc] salida.mp4  -> video sin audio + eventos.json
"""
import json, os, subprocess, sys
from playwright.sync_api import sync_playwright

FPS = 30
CHROME = os.environ.get('CHROME', '/usr/bin/google-chrome')
modo = sys.argv[1]
pc = 'pc' in sys.argv
W, H = (1920, 1080) if pc else (1080, 1920)
url = 'file://' + os.path.abspath('anim.html') + f'?w={W}&h={H}'

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME, args=['--allow-file-access-from-files', '--disable-web-security'])
    pg = b.new_page(viewport={'width': W, 'height': H})
    pg.goto(url); pg.wait_for_timeout(800)
    total = pg.evaluate('TOTAL')
    if modo == 'test':
        for t in [float(x) for x in sys.argv[2].split(',')]:
            pg.evaluate(f'render({t})'); pg.wait_for_timeout(60)
            pg.screenshot(path=f'test_{"pc_" if pc else ""}{t:05.1f}.jpg', type='jpeg', quality=80)
    else:
        out = sys.argv[-1]
        json.dump(pg.evaluate('EVENTS'), open('eventos.json', 'w'))
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-i', '-',
                               '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        n = int(total * FPS)
        for i in range(n):
            pg.evaluate(f'render({i / FPS})')
            ff.stdin.write(pg.screenshot(type='jpeg', quality=90))
            if i % 150 == 0: print(f'{i}/{n}', flush=True)
        ff.stdin.close(); ff.wait()
    b.close()
print('ok', total)
