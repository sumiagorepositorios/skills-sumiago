# python3 portada.py -> out/portada-movil.jpg (1080x1920), out/portada-pc.jpg (1920x1080) y out/mini-pc.jpg (1280x720)
import base64,threading,http.server,os,io
from playwright.sync_api import sync_playwright
from PIL import Image
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
JS='''()=>{const {g,cvs,estado,cam,R,S,gl,fondo,rot,at,V,BETO,vPose,pose,logo,W,H,PC,RED}=X;g.setTransform(1,0,0,1,0,0);
estado(.2);V.visible=BETO.visible=true;V.scale.setScalar(1.9);V.position.set(-2.4,0,15.6);V.rotation.set(0,.3,0);vPose(V,1,{gesto:1});BETO.scale.setScalar(1.5);BETO.position.set(1.7,0,15.8);BETO.rotation.y=.25;pose(BETO,{a:2.6,b:2.6});
const d=PC?46:66,el=PC?.62:.7,az=.3;const o=PC?[-9.5,2.4,5]:[-.6,1.5,3];cam.position.set(o[0]+d*Math.cos(el)*Math.sin(az),o[1]+d*Math.sin(el),o[2]+d*Math.cos(el)*Math.cos(az));cam.lookAt(...o);cam.setViewOffset(W,H,0,PC?0:-H*.07,W,H);cam.updateMatrixWorld();R.render(S,cam);fondo(1);g.drawImage(gl,0,0,W,H);
const q=PC?g.createLinearGradient(0,0,W*.62,0):g.createLinearGradient(0,0,0,H*.45);q.addColorStop(0,'rgba(20,14,28,.72)');q.addColorStop(1,'rgba(20,14,28,0)');g.fillStyle=q;g.fillRect(0,0,W,H);
if(PC){rot('ESTE TERRENO',520,190,130,'#fff',1,900);rot('NO ES PARA',520,345,130,'#fff',1,900);rot('UNA SOLA CASA',520,500,130,'#ff9a3d',1,900);rot('12 × 25 m',520,680,110,'#ffd23f',1,900)}else{rot('ESTE TERRENO',540,220,124);rot('NO ES PARA',540,366,124);rot('UNA SOLA CASA',540,512,124,'#ff9a3d');rot('12 × 25 m',540,660,96,'#ffd23f')}
at(PC?520:540,PC?890:1800,PC?1:.8,()=>{g.fillStyle='#fff';g.beginPath();g.roundRect(-300,-98,600,196,98);g.fill();g.lineWidth=10;g.strokeStyle=RED;g.stroke();g.drawImage(logo(),-246,-82,492,164)});
return cvs.toDataURL('image/jpeg',.93)}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME') or None,args=['--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for f in('movil','pc'):
        pg=b.new_page();pg.on('pageerror',lambda e:print(e));pg.goto(f'http://127.0.0.1:{srv.server_port}/i.html?f={f}');pg.evaluate('window.ready')
        i=Image.open(io.BytesIO(base64.b64decode(pg.evaluate(JS).split(',')[1])));i.save(f'out/portada-{f}.jpg',quality=90)
        if f=='pc':i.resize((1280,720),Image.LANCZOS).save('out/mini-pc.jpg',quality=90)
    b.close()
