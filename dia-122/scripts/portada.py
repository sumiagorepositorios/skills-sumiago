# python3 portada.py -> out/portada-movil.jpg (1080x1920), out/portada-pc.jpg (1920x1080) y out/mini-pc.jpg (1280x720)
import base64,threading,http.server,os,io
from playwright.sync_api import sync_playwright
from PIL import Image
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
JS='''()=>{const {g,cvs,estado,cam,R,S,gl,fondo,rot,at,ficha,V,BETO,gafas,vPose,pose,logo,W,H,PC,RED}=X;g.setTransform(1,0,0,1,0,0);
estado(2.9);BETO.visible=true;BETO.scale.setScalar(1.05);BETO.position.set(PC?4.1:3,.05,9.4);BETO.rotation.y=-.2;pose(BETO,{a:2.6,b:2.6});V.scale.setScalar(1.35);
const d=PC?19:23,el=.17,az=.12,o=PC?[-1.5,3.1,7]:[.7,3.7,7];cam.position.set(o[0]+d*Math.cos(el)*Math.sin(az),o[1]+d*Math.sin(el),o[2]+d*Math.cos(el)*Math.cos(az));cam.lookAt(...o);cam.setViewOffset(W,H,0,0,W,H);cam.updateMatrixWorld();R.render(S,cam);fondo(3.3);g.drawImage(gl,0,0,W,H);
const q=PC?g.createLinearGradient(0,0,W*.62,0):g.createLinearGradient(0,0,0,H*.45);q.addColorStop(0,'rgba(40,16,70,.78)');q.addColorStop(1,'rgba(40,16,70,0)');g.fillStyle=q;g.fillRect(0,0,W,H);
if(PC){rot('8 RESTAURANTES',560,210,150,'#ffd23f',1,960);rot('SIN COCINAR',560,385,150,'#fff',1,960);rot('NADA',560,560,170,'#fff',1,960)}else{rot('8 RESTAURANTES',540,250,136,'#ffd23f',1,1000);rot('SIN COCINAR',540,410,150,'#fff',1,1000);rot('NADA',540,580,170,'#fff')}
at(PC?560:540,PC?880:1790,PC?1:.85,()=>{g.fillStyle='#fff';g.beginPath();g.roundRect(-300,-98,600,196,98);g.fill();g.lineWidth=10;g.strokeStyle=RED;g.stroke();g.drawImage(logo(),-246,-82,492,164)});
return cvs.toDataURL('image/jpeg',.93)}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME') or None,args=['--no-sandbox','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for f in('movil','pc'):
        pg=b.new_page();pg.on('pageerror',lambda e:print(e));pg.goto(f'http://127.0.0.1:{srv.server_port}/i.html?f={f}');pg.evaluate('window.ready')
        i=Image.open(io.BytesIO(base64.b64decode(pg.evaluate(JS).split(',')[1])));i.save(f'out/portada-{f}.jpg',quality=90)
        if f=='pc':i.resize((1280,720),Image.LANCZOS).save('out/mini-pc.jpg',quality=90)
    b.close()
