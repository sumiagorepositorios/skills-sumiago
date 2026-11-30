"""Dibuja el video cuadro por cuadro con Chrome (Playwright) desde anim.html.
Uso:  python scripts/shoot.py full          -> video_tmp.mp4 (sin sonido)
      python scripts/shoot.py test 2.3,19.5 -> t00.jpg, t01.jpg ...
      python scripts/shoot.py part A B out.mp4  -> solo de A a B segundos (para dividir en varias ventanas)
Corre desde la carpeta de trabajo (con anim.html, dur.js, caps.js y logo-sumiago.png)."""
import sys, os, shutil, subprocess, asyncio
from playwright.async_api import async_playwright
mode = sys.argv[1]; FPS = 30
AQUI = os.path.dirname(os.path.abspath(__file__))
for a, b in ((os.path.join(AQUI, 'anim.html'), 'anim.html'), (os.path.join(AQUI, '..', 'assets', 'logo-sumiago.png'), 'logo-sumiago.png')):
    if os.path.exists(a) and os.path.abspath(a) != os.path.abspath(b): shutil.copy(a, b)
CHROME = os.environ.get('CHROME')
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME, args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto('file://' + os.path.abspath('anim.html').replace(os.sep, '/')); await pg.wait_for_timeout(500)
        total = await pg.evaluate('TOTAL')
        if mode == 'test':
            for i, t in enumerate(float(x) for x in sys.argv[2].split(',')):
                await pg.evaluate(f'render({t})'); await pg.screenshot(path=f't{i:02d}.jpg', type='jpeg', quality=80)
            print('total', total); await b.close(); return
        a, z, out = (0, total, 'video_tmp.mp4') if mode == 'full' else (float(sys.argv[2]), min(total, float(sys.argv[3])), sys.argv[4])
        tmp = out[:-4] + '.part.mp4'
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                               '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
        for f in range(round(a * FPS), round(z * FPS)):
            await pg.evaluate(f'render({f / FPS})'); ff.stdin.write(await pg.screenshot(type='jpeg', quality=92))
        ff.stdin.close(); ff.wait()
        if ff.returncode == 0: os.replace(tmp, out)
        print(out, 'rc', ff.returncode); await b.close()
asyncio.run(main())
