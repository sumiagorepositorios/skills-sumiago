# python3 portada.py -> out/portada-movil.jpg (1080x1920), out/portada-pc.jpg (1920x1080) y out/mini-pc.jpg (1280x720)
import base64,threading,http.server,os,io
from playwright.sync_api import sync_playwright
from PIL import Image
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
H.extensions_map={**H.extensions_map,'.js':'text/javascript'}
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
JS='''async()=>{const {g,leo,termo,T,at,rayos,logo,W,H,PC,BG,pill,cab,caja,regalo,AM,VE,BL}=window.X;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.drawImage(BG[0],0,0,W,H);rayos(PC?1300:540,PC?520:1000,PC?1200:1400,1,.5);
const lo=(x,y,s)=>at(x,y,s,0,()=>{caja('#fff',-270,-88,540,176,88);g.drawImage(logo,-222,-74,444,148)}),L={x:-300,y:350,m:'punta',r:-1.35},R={x:285,y:280,m:'abierta',r:.3};
if(PC){leo(1590,430,1.08,{boca:[.85,.85],ceja:.9,yaw:-.5,mira:[-.5,.1],L,R},.1);termo(1130,860,.86,.4,{esc:0,n:5,c:5});[[985,150],[1290,130],[960,330],[1300,320]].forEach(([x,y],i)=>cab(i+2,x,y,1.25));T('REFERIDOS',470,190,200,BL,860);T('GRATIS',470,400,260,AM,860);pill('Así se llena el termómetro',470,600,56,'#e8262b',1,-.02,'#fff',800);lo(470,860,1.25)}
else{leo(740,880,1.1,{boca:[.85,.85],ceja:.9,yaw:-.5,mira:[-.5,.1],L,R:{x:270,y:260,m:'abierta',r:.3}},.1);termo(235,1450,.98,.4,{esc:0,n:5,c:5});[[95,560],[400,560],[400,730]].forEach(([x,y],i)=>cab(i+2,x,y,1.25));T('REFERIDOS',540,190,190,BL,980);T('GRATIS',540,400,250,AM,980);pill('Así se llena el termómetro',540,1640,62,'#e8262b',1,-.02,'#fff',860);lo(730,1440,1.0)}
return window.cvs()}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME') or None,args=['--disable-accelerated-2d-canvas'])
    for f in('movil','pc'):
        pg=b.new_page();pg.on('pageerror',lambda e:print(e));pg.goto(f'http://127.0.0.1:{srv.server_port}/video.html?f={f}');pg.wait_for_function('window.listo')
        i=Image.open(io.BytesIO(base64.b64decode(pg.evaluate(JS).split(',')[1])));i.save(f'out/portada-{f}.jpg',quality=92)
        if f=='pc':i.resize((1280,720),Image.LANCZOS).save('out/mini-pc.jpg',quality=90)
        else:i.resize((720,1280),Image.LANCZOS).save('out/mini-movil.jpg',quality=88)
    b.close()
