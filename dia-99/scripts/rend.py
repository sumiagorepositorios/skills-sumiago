import sys,asyncio,subprocess,os
import os
PAGE=os.environ.get('PAGE','video.html'); VP={'width':1920,'height':1080} if 'pc' in PAGE else {'width':1080,'height':1920}
from playwright.async_api import async_playwright
a,b,out=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3]
FPS=30; n0=round(a*FPS); n1=round(b*FPS)
async def main():
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-r',str(FPS),out+'.tmp.mp4'],stdin=subprocess.PIPE)
    async with async_playwright() as p:
        br=await (p.chromium.launch(executable_path=os.environ['CHROME']) if os.environ.get('CHROME') else p.chromium.launch()); pg=await br.new_page(viewport=VP)
        await pg.goto('file://'+os.path.abspath(PAGE))
        for n in range(n0,n1):
            await pg.evaluate(f'render({n/FPS})')
            ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
        await br.close()
    ff.stdin.close()
    if ff.wait()==0: os.replace(out+'.tmp.mp4',out)
asyncio.run(main())
