# python3 render.py still movil 1 5 20   -> salida/movil-*.jpg   |   python3 render.py video movil video-movil.mp4   (movil = 9:16, pc = 16:9)
import sys,os,subprocess,threading,http.server
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
H.extensions_map={**H.extensions_map,'.js':'text/javascript','.json':'application/json'}
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
modo,f,*a=sys.argv[1:];W,H_=(1920,1080) if f=='pc' else (1080,1920)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME') or None);g=b.new_page(viewport=dict(width=W,height=H_));g.on('pageerror',lambda e:print('ERROR',e))
    g.goto(f'http://127.0.0.1:{srv.server_port}/video.html?f={f}');g.wait_for_function('window.listo',timeout=20000)
    if modo=='still':
        os.makedirs('salida',exist_ok=True)
        for t in a:g.evaluate(f'frame({t})');g.screenshot(path=f'salida/{f}-{float(t):06.2f}.jpg',type='jpeg',quality=88)
    else:
        n=int(g.evaluate('DUR')*30);ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-i','mix.wav','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',a[0]],stdin=subprocess.PIPE)
        for i in range(n):g.evaluate(f'frame({i/30})');ff.stdin.write(g.screenshot(type='jpeg',quality=92))
        ff.stdin.close();ff.wait();print(a[0],n,'cuadros')
    b.close()
