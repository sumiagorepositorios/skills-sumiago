# python3 portada.py -> out/portada-movil.jpg (1080x1920), out/portada-pc.jpg (1920x1080) y out/mini-pc.jpg (1280x720)
import base64,threading,http.server,os,io
from playwright.sync_api import sync_playwright
from PIL import Image
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
H.extensions_map={**H.extensions_map,'.js':'text/javascript'}
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
JS='''()=>{const {cv,g,fondo,dr,per,tx,at,sh,rr,placa,tienda,rayos,ROSA,CARMEN,W,H,PC,INK,logo}=window.X,t=1.1;g.setTransform(1,0,0,1,0,0);
g.save();g.translate(W/2,PC?640:1070);const s=PC?1.05:1.08;g.scale(s,s);fondo('cielo',t,{ed:3});const d=PC?430:270,kx=PC?1.5:1;
g.save();g.beginPath();g.rect(-1500,-1300,1500,3000);g.clip();fondo('gris',t,{ed:3});g.restore();rayos(PC?480:280,-60,900,1,.5,'255,250,180');g.fillStyle='#fff';g.fillRect(-6,-1300,12,3000);
tienda(-d/kx,t,{c:'#2f7bc9',n:'TORTAS',ab:0,luz:0,s:PC?1.1:1});tienda(d/kx,t,{c:'#e0427f',n:'TORTAS',s:PC?1.1:1});
per({...CARMEN,x:-d,y:530,s:PC?1.05:.98,mood:'triste',tilt:.1,look:[.3,.2],L:[-60,-190],R:[60,-190]},t);per({...ROSA,x:d,y:530,s:PC?1.05:.98,mood:'risa',look:[-.2,0],L:[-70,-250],R:[70,-250],front:1,over:()=>dr('torta',0,-272,.66)},t);g.restore();
const T=(s,x,y,z,c,mw)=>tx(s,x,y,z,c,{st:'#1a1033',lw:32,mw});
if(PC){T('MISMA TORTA, MISMA CALLE',W/2,96,130,'#fff',1500);T('¿POR QUÉ UNA CERRÓ?',W/2,236,150,'#ffe600',1500);at(W/2,560,1,0,()=>{sh('#e5322d',()=>g.arc(0,0,170,0,7),14,'#fff');tx('7',0,-36,210,'#fff');tx('IDEAS',0,88,76,'#fff')});at(W/2,985,.8,0,()=>{sh('#fff',()=>rr(-270,-88,540,176,88),9,'#e5322d');g.drawImage(logo(),-222,-74,444,148)})}
else{T('MISMA TORTA,',540,230,170,'#fff',960);T('MISMA CALLE',540,390,170,'#fff',960);T('¿POR QUÉ UNA CERRÓ?',540,550,150,'#ffe600',980);at(540,900,1,0,()=>{sh('#e5322d',()=>g.arc(0,0,125,0,7),12,'#fff');tx('7',0,-28,160,'#fff');tx('IDEAS',0,66,58,'#fff')});at(540,1790,.95,0,()=>{sh('#fff',()=>rr(-270,-88,540,176,88),9,'#e5322d');g.drawImage(logo(),-222,-74,444,148)})}
return cv.toDataURL('image/jpeg',.93)}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME') or None,args=['--disable-accelerated-2d-canvas'])
    for f in('movil','pc'):
        pg=b.new_page();pg.on('pageerror',lambda e:print(e));pg.goto(f'http://127.0.0.1:{srv.server_port}/video.html?f={f}');pg.wait_for_function('window.listo')
        i=Image.open(io.BytesIO(base64.b64decode(pg.evaluate(JS).split(',')[1])));i.save(f'out/portada-{f}.jpg',quality=90)
        if f=='pc':i.resize((1280,720),Image.LANCZOS).save('out/mini-pc.jpg',quality=90)
    b.close()
