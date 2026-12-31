import base64,os,threading,http.server,functools
from playwright.sync_api import sync_playwright
H=functools.partial(type('Q',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:None}),directory='.')
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME'),args=['--no-sandbox','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for f,n in(('movil','Miniatura-Despierta-vertical'),('pc','Miniatura-Despierta-YouTube')):
        g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto(f'http://127.0.0.1:{s.server_port}/i.html?f={f}');g.evaluate('window.ready')
        open(n+'.jpg','wb').write(base64.b64decode(g.evaluate('PORT()').split(',')[1]))
