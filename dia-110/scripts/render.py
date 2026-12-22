import sys,base64,subprocess,json,time,threading,http.server,functools,os
from playwright.sync_api import sync_playwright
fmt,gs,mode=sys.argv[1:4]
H=functools.partial(type('Q',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:None}),directory='.')
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME') or None,args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda c:c.type=='error' and print(c.text))
    g.goto(f'http://127.0.0.1:{s.server_port}/i.html?f={fmt}&gs={gs}&nc={os.environ.get('SIN_TEXTO','')}');g.evaluate('window.ready')
    sh=lambda t:base64.b64decode(g.evaluate('t=>shot(t)',t).split(',')[1])
    if mode=='still':
        for t in map(float,sys.argv[4].split(',')):
            z=time.time();open(f's_{fmt}_{t:05.2f}.jpg','wb').write(sh(t));print(t,round(time.time()-z,2))
    else:
        a,e=int(sys.argv[4]),int(sys.argv[5]);o=f'seg_{fmt}_{a:05d}.mp4'
        f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=in_range=full:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','18','-r','30','tmp_'+o],stdin=subprocess.PIPE)
        for i in range(a,e):f.stdin.write(sh(i/30))
        f.stdin.close();assert f.wait()==0;os.rename('tmp_'+o,o);print('ok',o)
    b.close()
