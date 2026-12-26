# python3 portada.py -> out/portada-movil.jpg (1080x1920), out/portada-pc.jpg (1920x1080) y out/mini-pc.jpg (1280x720)
import base64,threading,http.server,os,io
from playwright.sync_api import sync_playwright
from PIL import Image
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
H.extensions_map={**H.extensions_map,'.js':'text/javascript'}
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
JS='''()=>{const {g,cielo,pasto,per,tx,at,sh,rr,ci,rayos,LEO,MIA,PAPA,MAMA,W,H,PC,INK,chispas,logo}=X,t=1.3;g.setTransform(1,0,0,1,0,0);g.save();
const o={st:'#1a1033',lw:PC?30:34};
if(PC){g.translate(1370,600);g.scale(.98,.98);cielo('#1fb5ff','#ffe9a3',t,[0,-330]);pasto(200);g.translate(-0,0)}else{g.translate(540,1130);g.fillStyle='#1fb5ff';g.fillRect(-540,-1130,1080,200);g.save();g.scale(1.2,1.2);cielo('#1fb5ff','#ffe9a3',t,[0,-350]);pasto(170);g.restore()}
if(PC){g.save();g.fillStyle='#58c4ff';g.restore()}
const X0=[-330,0,330],Y=[-150,-200,-150],y0=PC?-10:0;['#e5322d','#2f7bff','#8e5cff'].forEach((c,i)=>at(X0[i],Y[i]+y0,1.25,0,()=>{rayos(0,0,300,1+i,.7,'255,240,130');sh('#8a4b22',()=>rr(-98,-140,196,268,[98,98,8,8]));sh(c,()=>rr(-78,-118,156,240,[78,78,4,4]),5);tx(i+1,0,-20,150,'#fff',{st:INK,lw:16})}));
per({...PAPA,x:-370,y:430,s:1.12,look:[.6,0],mood:'risa',R:[100,-300]},t);per({...MAMA,x:370,y:430,s:1.06,look:[-.6,0],mood:'risa',L:[-100,-300]},t);
per({...LEO,x:-135,y:470,s:1.12,look:[.1,-.3],mood:'wow',moch:1,R:[75,-330],L:[-125,-395]},t);per({...MIA,x:135,y:470,s:1.1,look:[-.1,-.3],mood:'risa',moch:1,L:[-75,-330],R:[125,-395]},t);
g.restore();
if(PC){tx('3 DECISIONES',470,250,210,'#ffe600',{...o,mw:850});tx('ANTES DE LOS 18',470,410,170,'#fff',{...o,mw:850});at(470,590,1,-.02,()=>{sh('#e5322d',()=>rr(-400,-70,800,140,70),10,'#fff');tx('DE 12 A 17 AÑOS',0,6,92,'#fff')});tx('Con permiso de papá o mamá',470,730,64,'#fff',{st:'#1a1033',lw:18,f:'Baloo',mw:800});at(470,900,1,0,()=>{sh('#fff',()=>rr(-270,-88,540,176,88),9,'#e5322d');g.drawImage(logo(),-222,-74,444,148)})}
else{tx('3 DECISIONES',540,300,230,'#ffe600',{...o,mw:960});tx('ANTES DE LOS 18',540,470,190,'#fff',{...o,mw:960});at(540,620,1,-.02,()=>{sh('#e5322d',()=>rr(-370,-62,740,124,62),9,'#fff');tx('DE 12 A 17 AÑOS',0,5,84,'#fff')});tx('Con permiso de papá o mamá',540,738,58,'#fff',{st:'#1a1033',lw:18,f:'Baloo'});at(540,1700,1,0,()=>{sh('#fff',()=>rr(-300,-98,600,196,98),10,'#e5322d');g.drawImage(logo(),-246,-82,492,164)})}
return X.cv.toDataURL('image/jpeg',.93)}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME') or None,args=['--disable-accelerated-2d-canvas'])
    for f in('movil','pc'):
        pg=b.new_page();pg.on('pageerror',lambda e:print(e));pg.goto(f'http://127.0.0.1:{srv.server_port}/video.html?f={f}');pg.wait_for_function('window.listo')
        i=Image.open(io.BytesIO(base64.b64decode(pg.evaluate(JS).split(',')[1])));i.save(f'out/portada-{f}.jpg',quality=90)
        if f=='pc':i.resize((1280,720),Image.LANCZOS).save('out/mini-pc.jpg',quality=90)
    b.close()
