# python3 portada.py -> out/portada-movil.jpg (1080x1920), out/portada-pc.jpg (1920x1080) y out/mini-pc.jpg (1280x720)
import base64,threading,http.server,os,io
from playwright.sync_api import sync_playwright
from PIL import Image
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
H.extensions_map={**H.extensions_map,'.js':'text/javascript'}
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
JS='''()=>{const {B,cv,g,S,foto,pz,cel,tx,at,sh,rr,placa,rayos,W,H,PC,INK,logo}=window.X,t=1.1;g.setTransform(1,0,0,1,0,0);
g.save();g.translate(W/2,PC?620:1130);const s=PC?1:1.16;g.scale(s,s);foto('face','agua',t,PC?250:300);
if(PC){rayos(430,-60,900,1,.6,'255,250,190');pz('insta',240/1.5,400,560,-.05);pz('menu',670/1.5,400,520,.05);pz('tiktok',530/1.5,415,560,.02);pz('face',400/1.5,440,800,0)}
else{rayos(0,0,900,1,.6,'255,250,190');pz('line',-330,330,520,-.05);pz('tiktok',330,330,520,.05);pz('insta',-195,370,590,-.03);pz('menu',205,370,560,.03);pz('face',0,420,790,0)}g.restore();
const T=(s,x,y,z,c,mw)=>tx(s,x,y,z,c,{st:'#1a1033',lw:32,mw});
if(PC){T('ACERCAN EL CELULAR',500,170,150,'#fff',860);T('¡Y TE ENCUENTRAN!',500,340,170,'#ffe600',860);at(500,530,1,-.02,()=>{sh('#e5322d',()=>rr(-400,-68,800,136,68),10,'#fff');tx('TARJETA NFC + QR',0,5,84,'#fff')});tx('Para restaurantes, salones, uñas y gimnasios',500,680,50,'#fff',{f:'Baloo',st:'#1a1033',lw:14,mw:860});at(500,880,1.15,0,()=>{sh('#fff',()=>rr(-270,-88,540,176,88),9,'#e5322d');g.drawImage(logo(),-222,-74,444,148)})}
else{T('ACERCAN EL CELULAR',540,230,160,'#fff',970);T('¡Y TE ENCUENTRAN!',540,400,190,'#ffe600',970);at(540,570,1,-.02,()=>{sh('#e5322d',()=>rr(-380,-62,760,124,62),9,'#fff');tx('TARJETA NFC + QR',0,5,80,'#fff')});at(540,1770,1.1,0,()=>{sh('#fff',()=>rr(-270,-88,540,176,88),9,'#e5322d');g.drawImage(logo(),-222,-74,444,148)})}
return cv.toDataURL('image/jpeg',.93)}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME') or None,args=['--disable-accelerated-2d-canvas'])
    for f in('movil','pc'):
        pg=b.new_page();pg.on('pageerror',lambda e:print(e));pg.goto(f'http://127.0.0.1:{srv.server_port}/video.html?f={f}');pg.wait_for_function('window.listo')
        i=Image.open(io.BytesIO(base64.b64decode(pg.evaluate(JS).split(',')[1])));i.save(f'out/portada-{f}.jpg',quality=90)
        if f=='pc':i.resize((1280,720),Image.LANCZOS).save('out/mini-pc.jpg',quality=90)
    b.close()
