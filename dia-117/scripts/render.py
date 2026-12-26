# python3 render.py still movil|pc t1 t2 ...   |  python3 render.py video movil|pc cuadro_ini cuadro_fin salida.mp4
import sys,base64,subprocess,threading,functools,http.server,time,os
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
H.extensions_map={**H.extensions_map,'.js':'text/javascript'}
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
modo,f=sys.argv[1:3];FPS=30
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME') or None,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-accelerated-2d-canvas']);pg=b.new_page()
    pg.on('console',lambda m:m.type=='error' and print('JS',m.text[:300]));pg.on('pageerror',lambda e:print('JS',e))
    pg.goto(f'http://127.0.0.1:{srv.server_port}/video.html?f={f}');pg.wait_for_function('window.listo||window.err',timeout=20000)
    if pg.evaluate('window.err||0'):sys.exit(pg.evaluate('window.err'))
    fr=lambda t:base64.b64decode(pg.evaluate('t=>frame(t)',t).split(',')[1])
    if modo=='still':
        os.makedirs('salida',exist_ok=True)
        if os.environ.get('SIN_SUB'):pg.evaluate('window.SINSUB=1')
        ts=[float(x) for x in sys.argv[3:]] or [z-.35 for z in pg.evaluate('planos.map(p=>p.z)')]
        for t in ts:a=time.time();open(f'salida/{f}-{t:06.2f}.jpg','wb').write(fr(t));print(round(t,2),round(time.time()-a,2),'s',flush=True)
    else:
        a,z,out=int(sys.argv[3]),int(sys.argv[4]),sys.argv[5];tmp=out[:-4]+'.tmp.mp4'
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-vf','scale=in_range=pc:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','19','-g','60',tmp],stdin=subprocess.PIPE)
        for i in range(a,z):
            ff.stdin.write(fr(i/FPS))
            if i%100==0:print(f,i,flush=True)
        ff.stdin.close()
        if ff.wait()==0:os.replace(tmp,out)
    b.close()
