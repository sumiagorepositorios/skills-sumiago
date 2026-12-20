# Graba la animación en tiempo real con la duración de cada voz. Uso: python3 rec.py v 720 1280  |  python3 rec.py h 1280 720
import json,sys,time,glob,shutil,subprocess,os
from playwright.sync_api import sync_playwright
n,w,h=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); A=os.path.abspath('.')
T=json.load(open('texto.json')); order=list(T)
dur={k:float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'vz/{k}.wav'])) for k in order}
out=f'{A}/rec-{n}'; shutil.rmtree(out,ignore_errors=True)
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':w,'height':h},record_video_dir=out,record_video_size={'width':w,'height':h})
    t0=time.time(); pg=ctx.new_page(); pg.goto('file://'+A+'/video.html'); pg.wait_for_timeout(1200)
    p0=pg.evaluate("performance.now()"); start=time.time()-t0
    pg.evaluate(f"window.TXT={json.dumps(T)};play({json.dumps(order)},{json.dumps(dur)})")
    pg.wait_for_function("window.DONE===true",timeout=300000,polling=200); log=pg.evaluate("LOG"); ctx.close(); b.close()
json.dump({'start':start,'p0':p0,'v':glob.glob(out+'/*.webm')[0],'log':log},open(f'{n}.json','w')); print('grabado',n)
