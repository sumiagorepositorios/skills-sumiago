# python3 portada.py -> out/portada-movil.jpg (1080x1920), out/portada-pc.jpg (1920x1080) y out/mini-pc.jpg (1280x720)
import base64,threading,http.server,os,io
from playwright.sync_api import sync_playwright
from PIL import Image
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
JS='''()=>{const {g,cvs,estado,cam,R,S,gl,fondo,rot,at,ficha,V,BETO,gafas,vPose,pose,logo,W,H,PC,RED}=X;g.setTransform(1,0,0,1,0,0);
estado(2.9);const {LO}=X;V.visible=BETO.visible=false;LO[0].parent.children.forEach(o=>o.visible=LO.includes(o));S.fog.near=900;S.fog.far=1000;
S.children.forEach(o=>{if(o.isHemisphereLight){o.intensity=2.15;o.color.set('#fff6ea');o.groundColor.set('#d9a58c')}if(o.isDirectionalLight&&o.castShadow){o.intensity=2;o.color.set('#ffe6c4');o.position.set(-10,34,30)}if(o.isPointLight)o.intensity=0});
[[0,-1,0],[4,0,0],[1,1,0],[5,-1,1],[6,0,1],[2,1,1],[3,-.5,2],[7,.5,2]].forEach(([k,x,f])=>{const o=LO[k];o.position.set(x*4.95,f*4.75,-f*3.4);o.rotation.set(0,-x*.12,0);o.userData.co.rotation.y=.2;o.userData.co.scale.setScalar(1)});
const P=(w,h,d,c,x,y,z)=>S.add(X.rbox(w,h,d,.18,c,x,y,z));P(15.9,1,5.4,'#e5322d',0,-.5,.6);P(15.5,5.05,3.9,'#ffe9c9',0,2.2,-3.7);P(15.8,.35,4.3,'#e5322d',0,4.6,-3.5);P(10.9,9.8,3.9,'#ffdcae',0,4.55,-7.1);P(11.2,.35,4.3,'#e5322d',0,9.35,-6.9);
const d=PC?28.5:44,el=.11,o=PC?[-6.9,7.3,0]:[0,11.1,0];cam.position.set(o[0],o[1]+d*Math.sin(el),o[2]+d*Math.cos(el));cam.lookAt(...o);cam.setViewOffset(W,H,0,0,W,H);cam.updateMatrixWorld();R.render(S,cam);fondo(2.9);g.drawImage(gl,0,0,W,H);
const q=PC?g.createLinearGradient(0,0,W*.62,0):g.createLinearGradient(0,0,0,H*.45);q.addColorStop(0,'rgba(40,16,70,.78)');q.addColorStop(1,'rgba(40,16,70,0)');g.fillStyle=q;g.fillRect(0,0,W,H);
if(PC){rot('8 RESTAURANTES',490,210,150,'#ffd23f',1,860);rot('SIN COCINAR',490,370,150,'#fff',1,860);rot('NADA',490,545,170,'#fff',1,860)}else{rot('8 RESTAURANTES',540,250,136,'#ffd23f',1,1000);rot('SIN COCINAR',540,410,150,'#fff',1,1000);rot('NADA',540,580,170,'#fff')}
at(PC?490:540,PC?880:1790,PC?1:.85,()=>{g.fillStyle='#fff';g.beginPath();g.roundRect(-300,-98,600,196,98);g.fill();g.lineWidth=10;g.strokeStyle=RED;g.stroke();g.drawImage(logo(),-246,-82,492,164)});
return cvs.toDataURL('image/jpeg',.93)}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME') or None,args=['--no-sandbox','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for f in('movil','pc'):
        pg=b.new_page();pg.on('pageerror',lambda e:print(e));pg.goto(f'http://127.0.0.1:{srv.server_port}/i.html?f={f}');pg.evaluate('window.ready')
        i=Image.open(io.BytesIO(base64.b64decode(pg.evaluate(JS).split(',')[1])));i.save(f'out/portada-{f}.jpg',quality=90)
        if f=='pc':i.resize((1280,720),Image.LANCZOS).save('out/mini-pc.jpg',quality=90)
    b.close()
