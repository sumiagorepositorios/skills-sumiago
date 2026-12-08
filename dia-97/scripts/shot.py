import sys,asyncio,os
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await (p.chromium.launch(executable_path=os.environ['CHROME']) if os.environ.get('CHROME') else p.chromium.launch()); pg=await br.new_page(viewport={'width':1080,'height':1920})
        msgs=[]; pg.on('console',lambda m: msgs.append(m.text)); pg.on('pageerror',lambda e: msgs.append('ERR '+str(e)))
        await pg.goto('file://'+os.path.abspath('video.html'))
        for a in sys.argv[1:]:
            await pg.evaluate(f'render({float(a)})'); await pg.screenshot(path=f'test_{float(a):05.2f}.jpg',type='jpeg',quality=80)
        print(msgs[:5]); await br.close()
asyncio.run(main())
