"""Filma el video escena por escena.
Uso: python render.py full          (todas las escenas)
     python render.py full 11 12    (solo esas escenas)
     python render.py preview 6:0.5 (cuadro de prueba prev_6_0.5.jpg)
"""
import json, subprocess, sys, os
from playwright.sync_api import sync_playwright

D = os.getcwd().replace("\\", "/")
lines = open(f"{D}/guion.txt", encoding="utf-8").read().strip().split("\n")
durs = [float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{D}/l{i+1}.mp3"]).decode().split()[0]) for i in range(len(lines))]
LEAD, GAP, TAIL = 0.1, 0.18, 1.2
scenes, t = [], 0.0
for i, d in enumerate(durs):
    sd = LEAD + d + (TAIL if i == len(durs) - 1 else GAP)
    scenes.append([round(t, 3), round(sd, 3)])
    t += sd
TOTAL = t
subs = [l.strip().replace("dnsmanager punto redcore360 punto com", "dnsmanager.redcore360.com").replace("sumiago punto com", "sumiago.com") for l in lines]
subs[-1] = "Si deseas hacer videos como este para tu negocio, empresa,|o crearlos para vendérselos a clientes,|visita el enlace de mi perfil, sumiago.com,|y te enseño cómo hacerlos dentro."
json.dump({"scenes": scenes, "total": TOTAL}, open(f"{D}/timing.json", "w"))

mode = sys.argv[1]
FPS = 30
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get("CHROME") or None)
    pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto("file:///" + D.lstrip("/") + "/video.html")
    pg.wait_for_timeout(500)
    pg.evaluate("([s,u])=>setup(s,u)", [scenes, subs])
    if mode == "preview":
        for k, frac in [(int(a), float(c)) for a, c in (x.split(":") for x in sys.argv[2:])]:
            tt = scenes[k][0] + scenes[k][1] * frac
            pg.evaluate(f"render({tt})")
            pg.screenshot(path=f"{D}/prev_{k}_{frac}.jpg", type="jpeg", quality=80)
    else:
        os.makedirs(f"{D}/sc", exist_ok=True)
        for k, (st, sd) in enumerate(scenes):
            n = round(sd * FPS)
            tmp = f"{D}/sc/tmp_{k}.mp4"
            ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                                   "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
            for f in range(n):
                pg.evaluate(f"render({st + f / FPS})")
                ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
            ff.stdin.close()
            if ff.wait() == 0:
                os.rename(tmp, f"{D}/sc/s{k}.mp4")
            print("scene", k, n, flush=True)
    b.close()
print("total", TOTAL)
