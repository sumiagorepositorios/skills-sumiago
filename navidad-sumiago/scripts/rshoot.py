import sys, os, subprocess, asyncio
from playwright.async_api import async_playwright
a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path=os.environ.get("CHROME"),args=["--allow-file-access-from-files"])
        pg=await br.new_page(viewport={"width":1080,"height":1920})
        await pg.goto("file://"+os.path.abspath("anim.html")); await pg.wait_for_timeout(500)
        ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","image2pipe","-framerate","30","-c:v","mjpeg","-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","tmp_"+out],stdin=subprocess.PIPE)
        for f in range(a,b):
            await pg.evaluate(f"render({f/30})"); ff.stdin.write(await pg.screenshot(type="jpeg",quality=92))
        ff.stdin.close(); ff.wait(); await br.close()
        if ff.returncode==0: os.replace("tmp_"+out,out)
asyncio.run(main())
