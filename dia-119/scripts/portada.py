# python3 portada.py -> out/portada-movil.jpg (1080x1920), out/portada-pc.jpg (1920x1080) y out/mini-pc.jpg (1280x720)
import base64,threading,http.server,os,io
from playwright.sync_api import sync_playwright
from PIL import Image
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
H.extensions_map={**H.extensions_map,'.js':'text/javascript'}
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
JS='''async()=>{const {g,leo,tx,at,rr,rayos,logo,W,H,PC,BG}=window.X;const im=new Image();im.src='pan/02010.jpg';await im.decode();g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;
g.drawImage(BG[0],0,0,W,H);rayos(PC?1380:540,PC?480:860,PC?1100:1300,1,.6,'255,250,200',18);
const caja=(c,x,y,a,b,r)=>{g.save();g.shadowColor='rgba(20,10,50,.45)';g.shadowBlur=34;g.shadowOffsetY=14;g.fillStyle=c;g.beginPath();rr(x,y,a,b,r);g.fill();g.restore()};
const nav=(x,y,a,r)=>at(x,y,1,r,()=>{const h=a*.62,b=54;caja('#fff',-a/2-10,-h/2-b-10,a+20,h+b+20,30);g.save();g.beginPath();rr(-a/2,-h/2-b,a,h+b,22);g.clip();g.fillStyle='#e9edf7';g.fillRect(-a/2,-h/2-b,a,b);['#ff5f57','#febc2e','#28c840'].forEach((c,i)=>{g.fillStyle=c;g.beginPath();g.arc(-a/2+32+i*30,-h/2-b/2,10,0,7);g.fill()});const hh=a*852/1180;g.beginPath();g.rect(-a/2,-h/2,a,h);g.clip();g.drawImage(im,-a/2,-h/2-(hh-h)*.95,a,hh);g.restore()});
const T=(s,x,y,z,c,mw)=>tx(s,x,y,z,c,{st:'#1a1033',lw:34,mw});
const pill=(s,x,y,z,c,a)=>at(x,y,1,-.02,()=>{caja('#fff',-a/2-9,-z*.82-9,a+18,z*1.64+18,z);g.fillStyle=c;g.beginPath();rr(-a/2,-z*.82,a,z*1.64,z*.8);g.fill();tx(s,0,5,z,'#fff',{mw:a-60})});
const lo=(x,y,s)=>at(x,y,s,0,()=>{caja('#fff',-270,-88,540,176,88);g.drawImage(logo,-222,-74,444,148)});
if(PC){leo(1410,430,1.12,{boca:[.85,.85],ceja:.9,yaw:-.4,mira:[-.3,.1],L:{x:-300,y:360,m:'punta',r:-1.35},R:{x:285,y:280,m:'abierta',r:.3}},.1);T('CÓMO APARECER A',500,130,128,'#fff',860);T('90 MIL PERSONAS',500,290,190,'#ffe600',900);nav(480,830,700,-.03);pill('Incluso con cero seguidores',500,470,62,'#e8262b',900);lo(1410,968,.95)}
else{leo(540,790,1.18,{boca:[.85,.85],ceja:.9,yaw:.15,L:{x:-300,y:200,m:'abierta',r:-.35},R:{x:300,y:180,m:'punta',r:.12}},.1);T('CÓMO APARECER A',540,175,135,'#fff',940);T('90 MIL PERSONAS',540,335,190,'#ffe600',990);nav(540,1410,900,-.025);pill('Incluso con cero seguidores',540,1105,72,'#e8262b',960);lo(540,1792,1.05)}
return document.createElement('canvas')&&window.cvs()}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME') or None,args=['--disable-accelerated-2d-canvas'])
    for f in('movil','pc'):
        pg=b.new_page();pg.on('pageerror',lambda e:print(e));pg.goto(f'http://127.0.0.1:{srv.server_port}/video.html?f={f}');pg.wait_for_function('window.listo')
        i=Image.open(io.BytesIO(base64.b64decode(pg.evaluate(JS).split(',')[1])));i.save(f'out/portada-{f}.jpg',quality=92)
        if f=='pc':i.resize((1280,720),Image.LANCZOS).save('out/mini-pc.jpg',quality=90)
        else:i.resize((720,1280),Image.LANCZOS).save('out/mini-movil.jpg',quality=88)
    b.close()
