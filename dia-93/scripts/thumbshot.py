import asyncio,os
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await (p.chromium.launch(executable_path=os.environ['CHROME']) if os.environ.get('CHROME') else p.chromium.launch())
        for n,vp in (('thumb_movil',(1080,1920)),('thumb_pc',(1920,1080))):
            pg=await br.new_page(viewport={'width':vp[0],'height':vp[1]}); await pg.goto('file://'+os.path.abspath(n+'.html')); await pg.wait_for_timeout(300)
            await pg.screenshot(path=n+'.jpg',type='jpeg',quality=92)
        await br.close()
asyncio.run(main())
