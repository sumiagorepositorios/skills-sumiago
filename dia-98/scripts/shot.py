"""Prueba de cuadros: python shot.py 2.5 10 18  -> prueba.jpg"""
import sys, os, asyncio
from playwright.async_api import async_playwright
from PIL import Image
ts = [float(x) for x in sys.argv[1:]]
async def main():
    async with async_playwright() as p:
        br = await (p.chromium.launch(executable_path=os.environ['CHROME']) if os.environ.get('CHROME') else p.chromium.launch())
        pg = await br.new_page(viewport={'width': 1080, 'height': 1920}); await pg.goto('file://' + os.path.abspath('video.html'))
        ims = []
        for k, t in enumerate(ts):
            await pg.evaluate(f'render({t})'); await pg.screenshot(path=f'_s{k}.png'); ims.append(Image.open(f'_s{k}.png').convert('RGB').resize((360, 640))); os.remove(f'_s{k}.png')
        await br.close()
    c = Image.new('RGB', (360 * len(ims), 640))
    for k, im in enumerate(ims): c.paste(im, (k * 360, 0))
    c.save('prueba.jpg', quality=85)
asyncio.run(main())
