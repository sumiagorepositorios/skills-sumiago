# python3 portada.py -> out/portada-movil.jpg (1080x1920), out/portada-pc.jpg (1920x1080) y out/mini-pc.jpg (1280x720)
import base64,threading,http.server,os,io
from playwright.sync_api import sync_playwright
from PIL import Image
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
JS='''()=>{const {g,cvs,estado,cam,R,S,gl,fondo,tx,at,ANA,SAUL,letrero,logo,W,H,PC,RED,T1,vis}=X;g.setTransform(1,0,0,1,0,0);
estado(T1+1.2);vis(ANA,1,1.5);vis(SAUL,1,1.5);letrero.visible=true;letrero.scale.setScalar(1.35);letrero.position.set(4.2,0,7.4);ANA.position.set(-2.2,0,8.6);SAUL.position.set(-4.2,0,8.6);ANA.rotation.y=SAUL.rotation.y=.35;ANA.userData.b2.rotation.set(0,0,2.6);ANA.userData.cab.rotation.set(0,0,0);SAUL.userData.b1.rotation.set(0,0,-2.6);SAUL.userData.cab.rotation.set(0,0,0);
const d=PC?39:55,el=.72,az=.4;cam.position.set(d*Math.cos(el)*Math.sin(az),1+d*Math.sin(el),1+d*Math.cos(el)*Math.cos(az));cam.lookAt(0,1,1);cam.setViewOffset(W,H,PC?-W*.235:-W*.05,PC?-H*.0:-H*.1,W,H);cam.updateMatrixWorld();R.render(S,cam);fondo(1);g.drawImage(gl,0,0,W,H);
const T=(s,x,y,sz,c,mx)=>{g.font=`700 ${sz}px Poppins`;const m=g.measureText(s).width;if(m>mx)sz*=mx/m;g.font=`700 ${sz}px Poppins`;g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.lineWidth=36;g.strokeStyle='#1b1430';g.strokeText(s,x,y);g.fillStyle=c;g.fillText(s,x,y)};
const cx=PC?480:540,y=PC?210:230,mx=PC?820:960;T('¿VENDES TU CASA?',cx,y,150,'#ffe14d',mx);T('NO PUBLIQUES SOLO',cx,y+140,130,'#fff',mx);
at(cx,y+(PC?300:290),1,()=>{g.fillStyle=RED;g.beginPath();g.roundRect(-330,-72,660,144,72);g.fill();g.lineWidth=10;g.strokeStyle='#fff';g.stroke();tx('LA FACHADA',0,5,94,'#fff')},-.025);
at(cx,PC?860:1740,1,()=>{g.fillStyle='#fff';g.beginPath();g.roundRect(-300,-98,600,196,98);g.fill();g.lineWidth=10;g.strokeStyle=RED;g.stroke();g.drawImage(logo(),-246,-82,492,164)});
return cvs.toDataURL('image/jpeg',.93)}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME') or None,args=['--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for f in('movil','pc'):
        pg=b.new_page();pg.on('pageerror',lambda e:print(e));pg.goto(f'http://127.0.0.1:{srv.server_port}/i.html?f={f}');pg.evaluate('window.ready')
        i=Image.open(io.BytesIO(base64.b64decode(pg.evaluate(JS).split(',')[1])));i.save(f'out/portada-{f}.jpg',quality=90)
        if f=='pc':i.resize((1280,720),Image.LANCZOS).save('out/mini-pc.jpg',quality=90)
    b.close()
