import {T,PI,rnd,cv,std,ropa,cab,luz,box,rbox,cyl,sph,cap,tor,lat,G,pos,esc,per,pose} from './base.js';
import {salon,tex,plano,neon} from './salon.js';
const PC=new URLSearchParams(location.search).get('f')==='pc';const W=PC?1920:1080,H=PC?1080:1920,GW=PC?1600:900,GH=PC?900:1600,TL=window.TLD,L={};TL.L.forEach(l=>L[l.c]=l);const TOT=TL.dur;
const nz=s=>s.toLowerCase().normalize('NFD').replace(/[^a-z0-9]/g,'');
const w=(c,p,n=0)=>{const q=L[c].w.filter(x=>nz(x[0])===nz(p))[n];if(!q)throw'falta '+c+' '+p;return q[1]},A=c=>L[c].a;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),le=(a,b,k)=>a+(b-a)*k,io=x=>x*x*(3-2*x),p=(t,a,d)=>cl((t-a)/d),pi=(t,a,d)=>io(p(t,a,d)),back=x=>{const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)},pop=(t,a,d=.38)=>t<a?0:back(p(t,a,d));
const RED='#e10600';
const cgl=document.createElement('canvas');const R=new T.WebGLRenderer({canvas:cgl,antialias:true,preserveDrawingBuffer:true});R.setSize(GW,GH,false);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;R.toneMapping=T.ACESFilmicToneMapping;
const S=new T.Scene(),cam=new T.PerspectiveCamera(50,W/H,.1,80),root=new T.Group();S.add(root);S.add(cam);
// HDRI propio: un salón de paneles de luz
{const E=new T.Scene();const q=(w,h,c,k,x,y,z)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(k),side:2}));m.position.set(x,y,z);m.lookAt(0,0,0);E.add(m)};E.background=new T.Color('#3a2c2a');q(5,3,'#ffe2c0',5,0,5,0);q(4,3,'#bcd4ff',4.5,0,1.5,-6);q(1.2,4,'#ffd0a0',6,-5,1,1);q(1.2,4,'#ffc4d2',4.5,5,1,1);q(5,2,'#ffe9d8',1.8,0,1,6);q(12,12,'#4a2c1c',1,0,-4,0);S.environment=new T.PMREMGenerator(R).fromScene(E,.03).texture}
const O=salon(root);
const sol=new T.DirectionalLight('#fff',3);sol.castShadow=true;sol.shadow.mapSize.set(1024,1024);Object.assign(sol.shadow.camera,{left:-7,right:7,top:7,bottom:-7,near:1,far:32});sol.shadow.bias=-.0008;sol.shadow.normalBias=.03;root.add(sol,sol.target);
const fre=new T.DirectionalLight('#ffe6d2',1);fre.position.set(1.2,2.6,8);root.add(fre);const cal=new T.PointLight('#ffb36a',10,9,1.6);cal.position.set(0,3.6,-1.5);root.add(cal);const ros=new T.PointLight('#ff5b93',6,6,1.7);ros.position.set(0,3.9,-6);root.add(ros);const tel=new T.PointLight('#a9ccff',0,3,1.6);root.add(tel);
S.fog=new T.FogExp2('#6d7890',.018);
// reflejo real del piso: se dibuja la escena en espejo a baja resolución
const RT=new T.WebGLRenderTarget(PC?320:180,PC?180:320),uR={rf:{value:RT.texture},tam:{value:new T.Vector2(GW,GH)},kr:{value:.6}};
O.piso.material.onBeforeCompile=s=>{Object.assign(s.uniforms,uR);s.fragmentShader='uniform sampler2D rf;uniform vec2 tam;uniform float kr;\n'+s.fragmentShader.replace('#include <opaque_fragment>',`vec2 sc=gl_FragCoord.xy/tam;sc+=normal.xz*.012;vec3 q=vec3(0.);for(int i=-1;i<2;i++)for(int j=-1;j<2;j++)q+=texture2D(rf,sc+vec2(float(i)*.006,float(j)*.011*(.4+roughnessFactor))).rgb;q/=9.;float fr=.16+.84*pow(1.-clamp(dot(normalize(vViewPosition),normal),0.,1.),3.);outgoingLight+=q*fr*kr*(1.15-roughnessFactor*.7);
#include <opaque_fragment>`)};
// ---- elenco
const rosa=per({top:'#fff4ec',pan:'#2b3350',piel:'#cf8f66',pelo:'#2a140c',est:'mono',mandil:'#e2525a',labio:'#c22f3c'});
const DEF=[['Juanita',{top:'#f2b134',falda:'#2f4f8a',piel:'#8f5636',pelo:'#17100d',est:'rizos'}],['Claudia',{top:'#3f7fc1',pan:'#2c3a5c',piel:'#e6b08c',pelo:'#6b3a1e',est:'largo'}],['María',{top:'#3c9a72',falda:'#f0e2cf',piel:'#d9a27a',pelo:'#3a2016',est:'bob',labio:'#b8455a'}],['Elena',{top:'#8d5bb0',pan:'#23262f',piel:'#c98d64',pelo:'#1a100c',est:'cola'}],['Sofía',{top:'#e8743b',falda:'#5c2f3f',piel:'#f0c3a2',pelo:'#b3763a',est:'largo'}],
['a1',{top:'#e36a9a',pan:'#33456b',piel:'#a9683f',pelo:'#1c100b',est:'cola'}],['a2',{top:'#49b0b8',falda:'#f4efe6',piel:'#e2a983',pelo:'#7d2f1c',est:'bob'}],['a3',{top:'#f4efe6',falda:'#c9433f',piel:'#d59b74',pelo:'#4a2715',est:'mono'}],['a4',{top:'#b7c94a',pan:'#3a3f55',piel:'#c08560',pelo:'#c9c2bd',est:'bob'}]];
const C=DEF.map(d=>per(d[1]));const ES=[['#2a1710','largo','#e0a882'],['#7a3b1d','cola','#c98a62'],['#14100f','bob','#9a5f3c'],['#c08a45','mono','#efc4a4'],['#1a0f0c','rizos','#7d4a2e']].map(([pelo,est,piel])=>per({top:'#2a2c33',pan:'#2a2c33',mandil:'#e2525a',pelo,est,piel}));
const EL=[rosa,...C,...ES];EL.forEach(q=>root.add(q));
const pon=(q,x,z,ry,o={})=>{q.visible=true;q.scale.setScalar(1);pose(q,{t:TT,...o});q.position.x=x;q.position.z=z;q.rotation.y=ry;return q};
const sentada=(q,i,o={})=>{const e=O.est[i];return pon(q,e.x+Math.sin(e.ry)*.0,e.z,e.ry,{sit:.5,l:[.55,.1,.75],r:[.55,.1,.75],...o})};
const detras=(q,i,o={})=>{const e=O.est[i];return pon(q,e.x-Math.sin(e.ry)*.62+(o.dx||0),e.z-Math.cos(e.ry)*.62,e.ry,o)};
let TT=0;
// ---- utilería
const NEG=std('#17181b',.3,.3),LAT=std('#d9a441',.24,1);const U=[];const util=o=>{root.add(o);U.push(o);return o};
const mano=(q,lado,o)=>{q.userData[lado].userData.h.add(o);U.push(o);return o};
const secadora=()=>G(cyl(.05,.06,.2,std('#e2525a',.25),0,0,.06).rotateX(PI/2),cyl(.035,.045,.07,NEG,0,0,.19).rotateX(PI/2),cap(.024,.12,NEG,0,-.1,0));
const sec=mano(rosa,'r',secadora());sec.position.set(0,-.08,.05);sec.rotation.x=1.2;const tij=mano(rosa,'r',G(cap(.008,.16,std('#dfe3ea',.12,1),.012,-.12,.02),cap(.008,.16,std('#dfe3ea',.12,1),-.012,-.12,.02),tor(.022,.006,NEG,.02,-.02,.02),tor(.022,.006,NEG,-.02,-.02,.02)));tij.position.y=-.05;
const secE=ES.map((e,i)=>{if(i%2)return null;const s=mano(e,'r',secadora());s.position.set(0,-.08,.05);s.rotation.x=1.2;return s});
const celM=q=>{const f=G(rbox(.13,.25,.016,.012,NEG),new T.Mesh(new T.PlaneGeometry(.115,.23),new T.MeshBasicMaterial({color:'#dcebff',toneMapped:false})).translateZ(.0095));f.rotation.set(-1.2,0,0);f.position.set(0,-.09,.07);return mano(q,'r',f)};
const celR=celM(rosa),celC=C.map(celM);
const mesaU=util(G(rbox(1.35,.06,.62,.025,std('#f8efe8',.1),0,.82,0),cyl(.03,.03,.8,LAT,-.58,.41,.2,10),cyl(.03,.03,.8,LAT,.58,.41,.2,10),cyl(.03,.03,.8,LAT,-.58,.41,-.2,10),cyl(.03,.03,.8,LAT,.58,.41,-.2,10)));['#e10600','#ff5a9c','#8a4dff','#12a59a','#ffb400','#f2f2f2'].forEach((c,i)=>mesaU.add(cyl(.032,.036,.075,std(c,.08),-.52+i*.085,.89,-.2,16),cyl(.013,.017,.07,NEG,-.52+i*.085,.96,-.2,12)));
const lamp=G(rbox(.3,.05,.2,.02,std('#fff',.2),0,.16,0),rbox(.03,.16,.2,.01,std('#fff',.2),-.14,.08,0),box(.24,.01,.14,luz('#9b6bff',3.5),0,.13,0));lamp.position.set(.42,.85,-.12);mesaU.add(lamp);
const taburete=[0,1].map(()=>util(G(cyl(.2,.2,.09,std('#1d5a4c',.6),0,.46,0),cyl(.03,.03,.42,LAT,0,.22,0),cyl(.17,.19,.03,LAT,0,.02,0))));
// tarjeta de sellos, QR, celular
const F=(z,f='P',b='')=>`${b} ${z}px ${f}`;const rr=(g,x,y,w,h,r,c)=>{g.beginPath();g.roundRect(x,y,w,h,r);if(c){g.fillStyle=c;g.fill()}};
const tt=(g,s,x,y,z,c='#fff',al='center',f='P')=>{g.font=F(z,f);g.textAlign=al;g.textBaseline='middle';g.fillStyle=c;g.fillText(s,x,y)};
const EMO=(g,e,x,y,s)=>{g.font=`${s}px "Noto Color Emoji"`;g.textAlign='center';g.textBaseline='middle';g.fillStyle='#000';g.fillText(e,x,y)};
const QR=(()=>{const d=document.createElement('div');new QRCode(d,{text:'https://sumiago.com',width:512,height:512,correctLevel:QRCode.CorrectLevel.M});return d.querySelector('canvas')})();
const logo=new Image();const gancho=new Image();
const flor=(g,x,y,r,c)=>{g.fillStyle=c;for(let i=0;i<6;i++){g.beginPath();g.ellipse(x+Math.cos(i*PI/3)*r*.55,y+Math.sin(i*PI/3)*r*.55,r*.5,r*.3,i*PI/3,0,7);g.fill()}g.fillStyle='#fff';g.beginPath();g.arc(x,y,r*.24,0,7);g.fill()};
const dT=(g,W,H,n,k,q=1)=>{const gr=g.createLinearGradient(0,0,W,H);gr.addColorStop(0,'#26282f');gr.addColorStop(1,'#0e0f13');rr(g,0,0,W,H,60,gr);rr(g,0,0,W,H*.3,[60,60,0,0],RED);flor(g,95,H*.15,52,'#ffd3dc');tt(g,'Salón Rosa',168,H*.125,64,'#fff','left');tt(g,'Tarjeta de sellos',168,H*.215,34,'#ffd5d2','left');tt(g,(n<5&&k>0?n+1:n)+'/5',W-60,H*.15,76,'#fff','right');
 for(let i=0;i<5;i++){const x=W*(.13+.185*i),y=H*.525,r=74;g.lineWidth=5;if(i<n||(i===n&&k>0)){const s=i<n?1:k;g.save();g.translate(x,y);g.scale(s,s);g.rotate(-.12);g.fillStyle=RED;g.beginPath();g.arc(0,0,r,0,7);g.fill();g.strokeStyle='#ff9d96';g.beginPath();g.arc(0,0,r-11,0,7);g.stroke();flor(g,0,0,40,'#fff');g.fillStyle=RED;g.beginPath();g.arc(0,0,9,0,7);g.fill();g.restore()}else{g.strokeStyle=i===4?'#ffb400':'#686b75';g.setLineDash([14,11]);g.beginPath();g.arc(x,y,r,0,7);g.stroke();g.setLineDash([]);tt(g,i===4?'★':String(i+1),x,y+4,50,i===4?'#ffb400':'#7c7f89')}}
 tt(g,n>=5?'¡Ganaste! Reclama tu premio':'Premio a los 5 sellos:',W/2,H*.79,40,n>=5?'#ffc42e':'#aeb1ba');tt(g,'secado o pintada de uñas',W/2,H*.89,46,'#fff')};
const tT=tex(1000,640,dT),tar=util(G(rbox(3.12,2.0,.06,.028,std('#17181c',.2,.4)),plano(3.12,2.0,tT,0,0,.034)));const ponT=(n,k=0)=>tT.up(n+'_'+k.toFixed(2),n,k);
const cT=tex(620,860,(g,W,H)=>{rr(g,0,0,W,H,40,'#fff');rr(g,0,0,W,150,[40,40,0,0],RED);tt(g,'Escanea y gana',W/2,80,66);g.drawImage(QR,90,195,440,440);rr(g,40,675,W-80,145,28,'#17181c');tt(g,'5 sellos =',W/2,722,42,'#ffc42e');tt(g,'secado o uñas gratis',W/2,778,46)});
const cartel=util(G(rbox(.62,.86,.025,.012,std('#f7f2ec',.25)),plano(.6,.835,cT,0,0,.0145),rbox(.5,.035,.24,.012,LAT,0,-.44,.02)));
const imp=util(G(rbox(1.3,.5,.75,.09,std('#eceef2',.25)),rbox(1.0,.06,.1,.02,NEG,0,.06,.36),sph(.03,luz('#22e06a',4),.5,.13,.375)));
const regalo=util(new T.Group());{const r1=std('#f4e9e0',.35),ci=std('#e10600',.3);const b=G(rbox(.9,.7,.9,.04,r1,0,.35,0),box(.92,.71,.13,ci,0,.35,0),box(.13,.71,.92,ci,0,.35,0)),t=new T.Group();t.add(rbox(1,.16,1,.04,r1,0,.08,0),box(1.02,.17,.14,ci,0,.08,0),box(.14,.17,1.02,ci,0,.08,0));for(const s of[-1,1]){const l=esc(tor(.13,.035,ci,s*.13,.26,0),1.2,.8,1);l.rotation.z=s*.5;t.add(l)}t.position.y=.7;regalo.add(b,t);regalo.userData.t=t}
const pSec=util(esc(secadora(),4,4,4)),pEs=util(G(cyl(.15,.17,.34,std('#e10600',.07),0,.17,0),cyl(.06,.08,.34,NEG,0,.5,0)));
const chispas=util(new T.Group());const CH=[];for(let i=0;i<60;i++){const o=new T.Mesh(new T.PlaneGeometry(.05,.09),new T.MeshStandardMaterial({color:['#e10600','#ffb400','#fff','#ff7aa8','#2f9d80'][i%5],roughness:.4,side:2}));chispas.add(o);CH.push([(rnd()-.5)*4,2+rnd()*2.6,(rnd()-.5)*2.6,rnd()*6,rnd()])}
const aire=util(new T.Group());for(let i=0;i<14;i++){const o=sph(.006,new T.MeshBasicMaterial({color:'#ffe9d2',transparent:true,opacity:.4}),0,0,0,8);aire.add(o)}
const pelitos=util(new T.Group());for(let i=0;i<16;i++)pelitos.add(cap(.004,.05,cab('#6b3a1e'),0,0,0));
// celular grande
const barra=(g,W,s,c=RED)=>{rr(g,0,0,W,150,[54,54,0,0],c);tt(g,s,W/2,88,50)};
const btn=(g,s,y,c,k=1,W=600)=>{g.save();g.translate(W/2,y);g.scale(k,k);rr(g,-245,-56,490,112,36,c);tt(g,s,0,4,46);g.restore()};
const campo=(g,s,v,y)=>{tt(g,s,55,y-62,32,'#777','left');rr(g,45,y-38,510,84,20,'#f0f0f3');tt(g,v,75,y+5,38,'#17181c','left')};
const vid=(g,x,y,W,H,k)=>{g.save();rr(g,x,y,W,H,0);g.clip();if(gancho.complete&&gancho.width)g.drawImage(gancho,0,gancho.height*.06,gancho.width,gancho.width*H/W,x,y,W,H);g.restore()};
const FE=[['#2f6fc4','#86c5ff','🏖️'],['#e8743b','#ffd08a','🍕'],['#3c9a72','#c4f0b8','⚽'],['#8d5bb0','#ffc1e6','🐶']];
const PAN={feed:(g,W,H,o)=>{const y=-o.s*H;for(let i=0;i<4;i++){const Y=y+i*H;if(Y<-H||Y>H)continue;const q=g.createLinearGradient(0,Y,0,Y+H);q.addColorStop(0,FE[i][0]);q.addColorStop(1,FE[i][1]);g.fillStyle=q;g.fillRect(0,Y,W,H);EMO(g,FE[i][2],W/2,Y+H/2,250)}const Y=y+4*H;if(Y<H){vid(g,0,Y,W,H);}for(let i=0;i<5;i++){const Y=y+i*H;['♥','✉','➤'].forEach((s,j)=>tt(g,s,W-58,Y+H*.55+j*125,70))}},
 oferta:(g,W,H,o)=>{g.fillStyle='#fff';g.fillRect(0,0,W,H);rr(g,0,0,W,430,0,RED);g.fillStyle='#fff';rr(g,70,120,W-140,190,36,'#fff');const a=logo.width/logo.height,lw=Math.min(400,140*a);g.drawImage(logo,W/2-lw/2,215-lw/a/2,lw,lw/a);tt(g,'Red social de negocios',W/2,368,40);if(o.k>0){g.save();g.translate(W/2,700);g.scale(o.k,o.k);tt(g,'¿No tienes',0,-115,82,'#17181c');tt(g,'clientas en',0,-20,82,'#17181c');tt(g,'tu salón?',0,75,82,RED);g.restore()}if(o.j>0)btn(g,'Haz lo siguiente',1010,'#17181c',o.j)},
 registro:(g,W,H,o)=>{g.fillStyle='#fff';g.fillRect(0,0,W,H);barra(g,W,'Crear cuenta');campo(g,'Nombre','Rosa Medina',330);campo(g,'Correo','rosa@ejemplo.com',510);campo(g,'País','Colombia',690);btn(g,o.ok?'✓ ¡Lista!':'Registrarme',900,o.ok?'#16a34a':RED,o.w)},
 portada:(g,W,H,o)=>{g.fillStyle='#fff6f3';g.fillRect(0,0,W,H);const q=g.createLinearGradient(0,0,W,400);q.addColorStop(0,'#ff8fb0');q.addColorStop(1,RED);g.fillStyle=q;g.fillRect(0,0,W,330*o.k);g.save();g.translate(W/2,330);g.scale(o.k,o.k);g.fillStyle='#fff';g.beginPath();g.arc(0,0,122,0,7);g.fill();g.fillStyle='#ffe3ea';g.beginPath();g.arc(0,0,108,0,7);g.fill();flor(g,0,0,84,RED);g.restore();if(o.k>.5){tt(g,'Salón Rosa',W/2,520,72,'#17181c');tt(g,'Cabello y uñas',W/2,590,40,'#777')}['Agendar cita','WhatsApp','Servicios'].forEach((s,i)=>{if(o.b>i)btn(g,s,720+i*140,['#17181c','#16a34a',RED][i],Math.min(1,o.b-i))})},
 fiel:(g,W,H,o)=>{g.fillStyle='#fff';g.fillRect(0,0,W,H);barra(g,W,'QR Fidelidad','#17181c');rr(g,40,215,520,250,34,o.on>.5?'#ffe7e5':'#f0f0f3');tt(g,'Activar',75,300,58,'#17181c','left');tt(g,'QR Fidelidad',75,372,44,'#555','left');const x=400;rr(g,x,290,130,74,37,o.on>.5?RED:'#b9bbc3');g.fillStyle='#fff';g.beginPath();g.arc(x+37+56*o.on,327,30,0,7);g.fill();if(o.on>.5){tt(g,'Sellos para ganar',W/2,560,42,'#555');tt(g,'5',W/2,665,150,RED);tt(g,'Premio',W/2,800,42,'#555');rr(g,40,840,520,150,28,'#f0f0f3');tt(g,'Secado o',W/2,887,46,'#17181c');tt(g,'pintada de uñas',W/2,945,46,'#17181c')}},
 escaneo:(g,W,H,o)=>{g.fillStyle='#17181c';g.fillRect(0,0,W,H);rr(g,95,330,410,410,30,'#fff');g.drawImage(QR,130,365,340,340);g.strokeStyle=o.ok?'#22e06a':'#ffc42e';g.lineWidth=16;g.lineCap='round';const a=60,b=290,s=480,q=90;for(const[x,y,i,j]of[[a,b,1,1],[a+s,b,-1,1],[a,b+s,1,-1],[a+s,b+s,-1,-1]]){g.beginPath();g.moveTo(x+i*q,y);g.lineTo(x,y);g.lineTo(x,y+j*q);g.stroke()}if(!o.ok){g.fillStyle='rgba(225,6,0,.85)';g.fillRect(70,310+440*(.5+.5*Math.sin(TT*7)),460,9)}tt(g,o.ok?'¡Visita registrada!':'Escaneando…',W/2,900,54,o.ok?'#22e06a':'#fff')}};
const cTx=tex(600,1200,(g,W,H,f,o)=>{g.save();rr(g,0,0,W,H,54);g.clip();PAN[f](g,W,H,o);g.restore();rr(g,W/2-75,22,150,34,17,'#000')});
const cel=util(G(rbox(1.3,2.52,.11,.05,std('#1b1c21',.18,.75)),plano(1.2,2.4,cTx,0,0,.058)));
const pant=(f,o)=>cTx.up(f+JSON.stringify(o),f,o);
// objetos delante de la cámara
const frente=(o,x,y,d,s=1,rx=0,ry=0,rz=0)=>{o.visible=true;x*=.45;y*=.45;d*=.45;s*=.45;const v=new T.Vector3(x,y,-d).applyQuaternion(cam.quaternion).add(cam.position);o.position.copy(v);o.quaternion.copy(cam.quaternion).multiply(new T.Quaternion().setFromEuler(new T.Euler(rx,ry,rz)));o.scale.setScalar(Math.max(.001,s))};
// ---- cámara: [inicio, pos0,pos1, mira0,mira1, fov]
const V=w,TO=[
[0,[.25,1.75,6.2],[.1,1.6,2.2],[0,1.9,-6],[0,1.35,-3],50],
[V('servicios','hacía')-.1,[-.1,1.75,4.5],[-.35,1.68,4.2],[-1.86,1.4,.9],[-1.86,1.38,.9],42],
[V('servicios','cortes')-.1,[-.3,1.8,4.4],[-.55,1.7,4.0],[-1.86,1.4,.9],[-1.86,1.4,.9],42],
[V('servicios','uñas')-.1,[.75,1.85,2.9],[.5,1.72,2.6],[.2,1.32,-.4],[.2,1.3,-.4],42],
[A('unavez')-.15,[.2,1.7,1.0],[.35,1.65,-1.8],[.35,1.4,-8],[.2,1.35,-12],46],
[V('unavez','por')-.1,[.1,1.5,.6],[0,1.45,-.1],[0,1.45,-3],[0,1.52,-3],38],
[A('falta')-.15,[-.4,1.5,2.2],[-.1,1.5,1.5],[0,1.45,-3],[0,1.55,-3],44],
[A('scroll')-.18,[-.35,1.45,3.3],[-.75,1.38,2.75],[-2.05,1.05,1.2],[-2.05,1.08,1.2],40],
[V('scroll','redes')-.15,[-.3,1.6,3],[-.3,1.6,3],[-1,1.4,0],[-1,1.4,0],44],
[A('pasos')-.18,[.4,1.6,4.4],[.1,1.6,4],[0,1.7,-3],[0,1.7,-3],46],
[V('pasos','imprime')-.25,[.2,1.9,-.9],[.4,1.8,-1.4],[1.75,1.5,-5],[1.8,1.5,-5],42],
[A('uso')-.15,[.8,1.85,2.8],[.5,1.72,2.5],[.2,1.22,-.4],[.2,1.2,-.4],42],
[V('uso','secado')-.2,[-.1,1.75,4.3],[-.3,1.68,4.1],[-1.86,1.25,.9],[-1.86,1.25,.9],42],
[V('uso','dile')-.12,[-1.0,1.8,-1.9],[-.85,1.72,-2.1],[1.72,1.22,-5],[1.72,1.22,-5],46],
[V('uso','ya')-.2,[0,1.6,2.4],[0,1.6,2.2],[0,1.02,-3],[0,1.02,-3],44],
[V('premio','le')-.15,[0,1.5,2.6],[0,1.5,2.3],[0,1.3,-2],[0,1.35,-2],44],
[V('premio','y')-.15,[-.2,1.6,1.7],[0,1.55,1.3],[.1,.95,-4],[.1,.95,-4],44],
[A('crece')-.15,[0,1.9,4.6],[0,1.8,4.1],[0,1.25,-2],[0,1.3,-2],46],
[V('crece','juanita')-.12,[0,1.65,3.0],[0,1.6,2.7],[0,1.32,-2],[0,1.34,-2],44],
[V('crece','claudia')-.12,[.1,1.6,2.2],[0,1.55,1.9],[0,1.36,-2],[0,1.36,-2],42],
[V('crece','maria')-.15,[-.1,1.6,2.2],[0,1.55,1.9],[0,1.36,-2],[0,1.36,-2],42],
[A('lleno')-.18,[.5,2.9,8.6],[0,2.2,6.6],[0,1.1,-2],[0,1.2,-2],60],
[A('razon')-.18,[.2,1.6,1.7],[0,1.55,1.4],[0,1.25,-2],[0,1.25,-2],42],
[V('razon','y')-.15,[-.25,1.55,1.1],[0,1.5,.8],[0,1.66,-2],[0,1.7,-2],44],
[V('razon','porque')-.15,[.3,1.65,-4.2],[.1,1.6,-5.4],[-.4,.9,-12],[-.3,.75,-12],46],
[A('cta')-.18,[.3,2.0,6.6],[0,1.85,6.0],[0,1.2,-2],[0,1.25,-2],58]];
const toma=t=>{let i=0;while(i+1<TO.length&&t>=TO[i+1][0])i++;return i};
// ---- ánimo de la luz: 0 lluvia gris, 1 tarde dorada
const animo=t=>t>V('servicios','hacía')-.1&&t<A('unavez')-.15?.72:t<A('pasos')-.18?0:t<A('uso')-.15?.45:t>=V('razon','porque')-.15&&t<A('cta')-.18?.3:1;
const col=(a,b,k)=>new T.Color(a).lerp(new T.Color(b),k);
function luces(t){const k=animo(t),s0=t<.2?1:1;sol.color.copy(col('#9dbcf2','#ffc27d',k));sol.intensity=le(2.1,5.2,k);sol.position.set(le(-3,-4,k),le(7,6.2,k),-15);sol.target.position.set(1,0,0);fre.intensity=le(1.5,2.0,k);fre.color.copy(col('#b9c6e2','#ffe6d2',k));cal.intensity=le(3.2,15,k);ros.intensity=le(5,6,k);S.environmentIntensity=le(.62,1.0,k);O.bomb.emissiveIntensity=le(1.3,4.2,k);O.led.emissiveIntensity=le(.9,2.6,k);O.llu.visible=k<.4;O.cielo.material.color.copy(col('#48566f','#ffc58c',k));S.fog.color.copy(col('#55627a','#ffcf9e',k));S.fog.density=le(.03,.016,k);O.vol.uniforms.k.value=le(.2,.19,k);O.vol.uniforms.c.value.copy(col('#a3c1ff','#ffb768',k));O.asf.roughness=le(.12,.5,k);O.ventA.emissiveIntensity=le(1.5,.5,k);R.toneMappingExposure=le(.95,.84,k);tel.intensity=0;uR.kr.value=le(.95,.6,k)}
const conf=(t,a,z=-1.4)=>{if(t<a||t>a+3.4)return;chispas.visible=true;chispas.position.set(0,0,0);const d=t-a;chispas.children.forEach((o,i)=>{const[x,y,zz,f,v]=CH[i];o.position.set(x+Math.sin(d*2+f)*.2,y+1.1-d*(.9+v*.6),z+zz);o.rotation.set(d*4+f,d*3*v+f,f)})};
const globos=[];const chip=(s,x,y,a,o={})=>globos.push({s,x,y,a,...o});
const m3=new T.Vector3(),proy=(x,y,z)=>{m3.set(x,y,z).project(cam);return[(m3.x*.5+.5)*W,(-m3.y*.5+.5)*H]};
function acto(t){EL.forEach(q=>q.visible=false);U.forEach(q=>q.visible=false);O.puerta.rotation.y=0;O.est.forEach(e=>e.si.visible=true);globos.length=0;
 const T1=TO.map(x=>x[0]),i=toma(t),d=t-T1[i];const u=(c)=>c;
 const uNas=(cl_,s1=1)=>{mesaU.visible=true;mesaU.position.set(0,0,-.35);taburete.forEach((q,j)=>{q.visible=true;q.position.set(j?-.05:.05,0,j?-1.0:.42)});
  pon(rosa,-.02,-.98,0,{sit:.52,l:[.82,-.12,.72],r:[.85+Math.sin(t*9)*.03,-.12+Math.sin(t*7)*.04,.7],baja:.3,animo:.6});pon(cl_,.62,-.32,-1.5,{sit:.52,l:[1.05,.1,.5],r:[1.05,-.1,.45],animo:.9,mira:.4});taburete[1].position.set(-.02,0,-.98);taburete[0].position.set(.62,0,-.32)};
 const peinar=(c,modo)=>{const s=O.est[2];sentada(c,2,{animo:.9,viento:modo==='sec'?.55:0});rosa.visible=true;pon(rosa,s.x+.8,s.z-.22,-.95,{l:[1.2,.0,.75],r:[1.62+Math.sin(t*(modo==='sec'?3:10))*.09,.0+Math.sin(t*3)*.08,.75],baja:.12,animo:.7});if(modo==='sec'){sec.visible=true;aire.visible=true;aire.children.forEach((o,j)=>{const f=(t*1.7+j/14)%1;o.position.set(s.x-.2+f*.75,1.42-f*.2+Math.sin(j*2.4)*.1,s.z-.1+f*.3+Math.cos(j*3)*.09);o.rotation.y=1.1;o.scale.set(1,1,9)})}else{tij.visible=true;pelitos.visible=true;pelitos.children.forEach((o,j)=>{const f=(t*1.1+j/16)%1;o.position.set(s.x+Math.sin(j*4)*.24,1.25-f*f*1.1,s.z+Math.cos(j*2.3)*.22);o.rotation.set(j+t*5,j,t*4)})}};
 if(i===0){pon(rosa,.0,-2.6,0,{animo:-1,l:[.35,-.25,1.5],r:[.45,-.25,1.45],baja:.14,mira:-.25*Math.sin(t*.9)})}
 else if(i===1)peinar(C[1],'sec');else if(i===2)peinar(C[4],'tij');else if(i===3)uNas(C[2]);
 else if(i===4){const c=[1,4,2];c.forEach((n,j)=>{const f=d*1.35-j*1.45+1.1;let z=-4.2-f*1.15,x=.42;if(z<-8.3){x=.42-(-8.3-z)*.3}const an=z<-8.3?PI+.3:PI;if(z<-2.2)pon(C[n],x,Math.max(z,-15.4),an,{walk:t*8+j*2,animo:.3})});O.puerta.rotation.y=1.25*pi(t,T1[4]-.1,.5);pon(rosa,-.95,-4.7,-2.55+.2*Math.sin(t),{animo:-1,r:[1.9,.45,.5+Math.sin(t*8)*.25*(d<3?1:0)],l:[0,.1,.2]})}
 else if(i===5){pon(rosa,0,-3,0,{animo:-1,l:[.25,.75,1.3],r:[.25,.75,1.3],lado:.1*Math.sin(t*2),habla:0});}
 else if(i===6){pon(rosa,-.0,-3.6,0,{animo:t>V('falta','tarjeta')?.4:-1,l:[0,.12,.2],r:[0,.12,.2],baja:-.05})}
 else if(i===7){sentada(rosa,2,{animo:-1,r:[.95,.0,1.15+.07*Math.sin(t*5)],l:[.45,.1,.6],baja:.32,lado:.12});celR.visible=true;tel.position.set(-1.9,1.25,1.65);tel.intensity=.42+.1*Math.sin(t*6)}
 else if(i===10){O.est;pon(rosa,1.35,-5.35,.35,{animo:1,l:[.95,-.05,.6],r:[.95,-.05,.6],baja:.15,mira:.3});cartel.visible=true;cartel.scale.setScalar(.92);const k=pi(t,V('pasos','qr')-.35,.45);imp.visible=true;imp.position.set(2.3,1.3,-5.05);imp.rotation.y=-.35;cartel.position.set(2.18,1.42+pi(t,T1[10],.9)*.55+k*.0,-4.72-k*.1);cartel.rotation.set(-.08,-.35,0)}
 else if(i===11)uNas(C[0]);else if(i===12)peinar(C[1],'sec');
 else if(i===13){cartel.visible=true;cartel.scale.setScalar(.72);cartel.position.set(2.12,1.42,-4.95);cartel.rotation.set(-.08,-.62,0);pon(rosa,2.55,-6.0,-.6,{animo:1,habla:.5+.5*Math.sin(t*14),r:[.75,.55,.9],l:[.1,.12,.3],mira:.2});const q=pon(C[1],.72,-4.75,1.75,{r:[1.25,-.05,.35],l:[0,.1,.2],animo:.9});celC[1].visible=true}
 else if(i===14){pon(C[1],-.55,-2.7,.12,{animo:1,l:[2.6,.5,.4],r:[.2,.2,1.2]});pon(rosa,.55,-2.9,-.12,{animo:1,l:[.5,-.1,1.6],r:[.5,-.1,1.6]})}
 else if(i===15){pon(C[1],-.72,-2.1,.25,{animo:1,l:[2.6,.5,.4],r:[2.6,.5,.4],alt:Math.abs(Math.sin(t*6))*.07});pon(rosa,.75,-2.2,-.3,{animo:1,l:[.9,-.1,.5],r:[.6,.3,.7]});regalo.visible=true;const e=pop(t,T1[15],.4);regalo.position.set(0,.0,-1.55);regalo.scale.setScalar(.78*e+.001);const ab=pi(t,V('premio','secado')-.4,.4);regalo.userData.t.position.set(.55*ab,.7+.5*ab-.95*ab*ab,-.1-.4*ab);regalo.userData.t.rotation.z=-1.3*ab;const a1=pop(t,V('premio','secado')-.1),a2=pop(t,V('premio','pintada')-.1);if(a1>0){pSec.visible=true;pSec.scale.setScalar(2.1*a1);pSec.position.set(-.2,1.18+Math.sin(t*3)*.03,-1.4);pSec.rotation.set(.1,-1.1+Math.sin(t*2)*.2,.1)}if(a2>0){pEs.visible=true;pEs.scale.setScalar(.75*a2);pEs.position.set(.27,.86+Math.sin(t*3+1)*.03,-1.4);pEs.rotation.y=t}conf(t,V('premio','secado')-.1)}
 else if(i===16){const e=pi(t,T1[16],1.2);pon(C[1],-.15-.2*e,-4.6+1.7*e,.1,{walk:e<1?t*8:null,animo:1,l:[.1,.12,.2],r:[.4,.5,.4]});pon(C[5],.5,-4.9+1.9*e,-.05,{walk:e<1?t*8+1:null,animo:1,l:e<1?[0,.12,.2]:[.4,.4,.4],r:e<1?[0,.12,.2]:[2.5,.4,.3+.3*Math.sin(t*9)]});O.puerta.rotation.y=1.25*(1-pi(t,T1[16]+.7,.5))}
 else if(i===17){[[0,-1.0,-2.2],[1,1.0,-2.2],[2,-.52,-1.3],[3,.52,-1.3],[4,0,-2.8]].forEach(([n,x,z],j)=>{const k=pop(t,T1[17]+.25+j*.2);if(k>0){pon(C[n],x,z,-x*.18,{animo:1,r:j%2?[2.5,.35,.3+.3*Math.sin(t*8+j)]:[.1,.2,.4],l:[0,.15,.3]});C[n].scale.setScalar(k)}})}
 else if(i>=18&&i<=20){const n=i-18,am=[[5,6],[7],[8]][n],x0=am.length>1?0:-.42;pon(C[n],x0,-1.75,am.length>1?0:.12,{animo:1,l:[.2,.55,.6],r:[.2,.55,.6]});am.forEach((q,j)=>{const x=am.length>1?(j?.8:-.8):.45,k=pop(t,T1[i]+.55+j*.25);if(k>0){pon(C[q],x,-2.0,-x*.2,{animo:1,r:[2.5,.4,.3+.35*Math.sin(t*9+j)],l:[0,.15,.3]});C[q].scale.setScalar(k)}})}
 else if(i===21||i===25){[0,1,2,3,4].forEach(j=>{sentada(C[j],j,{animo:1,viento:j%2?0:.5});const e=O.est[j];pon(ES[j],e.x-e.s*.6,e.z-.34,e.s*.95,{l:[1.2,.0,.75],r:[1.6+Math.sin(t*(j%2?9:3.2)+j)*.09,.0,.75],baja:.12,animo:.8});if(secE[j])secE[j].visible=true});if(i===21){pon(rosa,.05,.9+.6*pi(t,T1[21],2.5),.0,{walk:d<2?t*7:null,animo:1,l:[.2,.7,.9],r:[.2,.7,.9],lado:.08*Math.sin(t*2)});pon(C[5],.85,-4.6,-.2,{animo:.8});pon(C[7],1.3,-5.2,-.3,{animo:.8,r:[.9,0,1]});pon(C[8],.2,-6.0,0,{animo:.8})}else{pon(rosa,0,1.5,0,{animo:1,l:[.15,.35,.5],r:[2.55,.4,.25+.35*Math.sin(t*8)],habla:t<TOT-.5?.4+.4*Math.sin(t*15):0});conf(t,V('cta','haz')-.1,1.4)}}
 else if(i===22){pon(rosa,-.5,-1.95,.55,{animo:1,l:[1.0,-.1,.35],r:[1.0,.05,.35]});pon(C[4],.52,-1.95,-.55,{animo:1,l:[.95,.05,.7],r:[.95,-.05,.7]});regalo.visible=true;regalo.scale.setScalar(.36);regalo.position.set(0,1.02+Math.sin(t*3)*.02,-1.62);regalo.rotation.y=.4;regalo.userData.t.position.set(0,.7,0);regalo.userData.t.rotation.z=0;conf(t,V('razon','regales'))}
 else if(i===23){pon(C[2],0,-2,.1,{animo:.8,l:[.1,.12,.3],r:[1.35,-.42,1.85],mira:.2,baja:-.14})}
 else if(i===24){const k=t>V('razon','saben')-.2?1:0;const g=pi(t,V('razon','saben')-.2,.5);const z=-6.4-1.5*pi(t,T1[24]-.3,1.6);pon(C[4],.2,z,PI-(PI*.9)*g,{walk:!k?t*8:null,animo:k?-.6:.3,l:[0,.12,.2],r:[k?1.0:0,.0,k?1.2:.2],baja:k?.2:0});celC[4].visible=!!k;O.puerta.rotation.y=1.3}
}
function delante(t){const i=toma(t),T0=TO[i][0];
 if(i===6){const a=V('falta','tarjeta')-.35,k=pop(t,a,.6);if(k>0){ponT(0);frente(tar,0,-.06+Math.sin(t*2)*.03,4.6,.58*k,-.06,.22*Math.sin(t*1.3)+(1-p(t,a,.7))*2.4,0)}}
 if(i===8){const a=V('scroll','redes')-.15,s0=A('oferta')-.1;const k=back(p(t,a,.45));if(t<s0){let s=0;[.45,.8,1.15,1.5].forEach(x=>s+=pi(t,a+x,.26));pant('feed',{s:+s.toFixed(3)})}else pant('oferta',{k:+pop(t,V('oferta','si')-.1).toFixed(2),j:+pop(t,V('oferta','haz')-.1).toFixed(2)});frente(cel,0,(PC?.12:.1)-(1-k)*2.6,3.5,.82+.03*pi(t,s0,5),-.03,.1*Math.sin(t*.9),0)}
 if(i===9){let f,o;const b=V('pasos','crea')-.12,c=V('pasos','activa')-.12;if(t<b){const r=V('pasos','regístrate');f='registro';o={ok:t>r+.25,w:+(1-.1*Math.sin(PI*p(t,r,.3))).toFixed(2)}}else if(t<c){f='portada';o={k:+back(p(t,b,.35)).toFixed(2),b:+(3*p(t,b+.5,.8)).toFixed(2)}}else{f='fiel';o={on:+pi(t,V('pasos','fidelidad')-.45,.25).toFixed(2)}}pant(f,o);const g=x=>t<x-.12||t>x+.5?0:Math.sin(PI*p(t,x-.12,.6));frente(cel,PC?1.05:0,PC?-.02:.1,3.6,(PC?.92:.76)*back(p(t,T0,.4)),-.03,.1*Math.sin(t)+.55*(g(b)+g(c)),0)}
 if(i===13){const a=V('uso','escanee')-.25,k=pop(t,a,.35);if(k>0){pant('escaneo',{ok:t>V('uso','qr')+.25,z:Math.round(t*30)});frente(cel,.5,-.02,4.2,.5*k,0,-.22,-.04)}}
 if(i===14){const a=V('uso','sello')-.12;ponT(0,t<a?0:le(2.2,1,p(t,a,.14)));frente(tar,0,-.23+(t>a&&t<a+.2?.02*Math.sin(t*90):0),3.4,.41*back(p(t,T0,.35)),-.12,.1*Math.sin(t*1.6),0)}
 if(i===14&&t>=A('premio')-.1){const a=A('premio')-.05;const n=Math.min(5,1+Math.floor(p(t,a,.95)*4.001));const f=(p(t,a,.95)*4)%1;ponT(n,n<5?Math.min(1,.3+f):0)}
 if(i===16){const a=V('premio','otro')-.05;const k=back(p(t,T0+.9,.4));if(t>T0+.9){ponT(1,t<a?0:le(2.2,1,p(t,a,.14)));frente(tar,0,-.23,3.4,.41*k,-.12,.1*Math.sin(t*1.6),0)}}
 if(i===24){const a=V('razon','perderán')-.1,k=pop(t,V('razon','saben'),.35);if(k>0){ponT(4,0);const f=p(t,a+.15,.8);frente(tar,0,-.23,3.4,.41*k,-.12,.08*Math.sin(t*2),t>a?.05*Math.sin(t*34)*(1-f):0)}}
 if(i===25){ponT(5);const a=V('cta','ve')-.1,k=pop(t,a,.45)*(1-pi(t,V('cta','haz')-.25,.3));if(k>.01){frente(tar,0,-.5+Math.sin(t*2)*.02,3.7,.5*k,-.1,.12*Math.sin(t*1.5),0)}}
}
// ---- 2D
const CV=document.createElement('canvas');CV.width=W;CV.height=H;const g=CV.getContext('2d');const BW=PC?320:180,BH=PC?180:320,bl=cv(BW,BH),bg=bl.getContext('2d'),b2=cv(BW,BH),bh=b2.getContext('2d');const gra=cv(270,480);{const q=gra.getContext('2d'),d=q.createImageData(270,480);for(let i=0;i<d.data.length;i+=4){const v=rnd()*255|0;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}q.putImageData(d,0,0)}
const TI=[[0,V('servicios','rosa')-.1,['SIEMPRE','VACÍO'],1],[V('servicios','hacía')-.1,V('servicios','cortes')-.1,['SECADOS']],[V('servicios','cortes')-.1,V('servicios','uñas')-.1,['CORTES']],[V('servicios','uñas')-.1,A('unavez')-.15,['UÑAS','ACRÍLICAS']],[V('unavez','una')-.1,V('unavez','por')-.1,['UNA SOLA VEZ'],1],[V('unavez','nada')-.4,A('falta')-.15,['NADA','QUE PERDER'],1],[V('falta','gancho')-.15,A('scroll')-.18,['LE FALTABA','UN GANCHO'],1],[V('pasos','enlace')-.2,V('pasos','crea')-.12,['1. REGÍSTRATE']],[V('pasos','crea')-.1,V('pasos','activa')-.12,['2. TU PORTADA']],[V('pasos','activa')-.1,V('pasos','imprime')-.25,['3. FIDELIDAD']],[V('pasos','imprime')-.2,A('uso')-.15,['4. IMPRIME','TU QR']],[V('uso','ya')-.1,A('premio')-.12,['+1 SELLO'],1],[A('premio')-.08,V('premio','le')-.15,['5 SELLOS'],1],[V('premio','le')-.1,V('premio','y')-.15,['¡PREMIO!'],1],[V('premio','trae')-.1,A('crece')-.15,['TRAE AMIGA =','+1 SELLO'],1],[V('crece','cinco')-.2,V('crece','juanita')-.12,['5 CLIENTAS']],[V('crece','juanita')-.1,V('crece','claudia')-.12,['JUANITA','+2 AMIGAS']],[V('crece','claudia')-.1,V('crece','maria')-.15,['CLAUDIA','+1 PRIMA']],[V('crece','maria')-.1,A('lleno')-.18,['MARÍA','+1 VECINA']],[V('lleno','cinco')-.15,A('razon')-.18,['5 ESTILISTAS'],1],[V('razon','piensan',1)-.1,V('razon','porque')-.15,['PIENSAN','EN TI'],1],[V('razon','perderán')-.1,A('cta')-.18,['–1 SELLO'],1],[A('cta')-.1,V('cta','ve')-.12,['¿TIENES','UN SALÓN?']],[V('cta','ve')-.1,99,['ENLACE EN','MI PERFIL'],1]];
function titulo(t){const q=TI.find(x=>t>=x[0]&&t<x[1]);if(!q)return;const[a,z,l,r]=q;l.forEach((s,j)=>{const k=a===0?1:back(p(t,a+j*.08,.28));if(k<=0)return;g.save();let f=132;g.font=F(f,'AB');const m=g.measureText(s).width;if(m>930)f*=930/m;const pz=PC?.72:1,i9=toma(t)===9;if(PC)i9?g.translate(610,470):g.translate(W/2,l.length>1?92+j*102:125);else g.translate(W/2,l.length>1?262+j*140:i9?236:310);g.scale(k*(PC&&i9?1:pz),k*(PC&&i9?1:pz));g.font=F(f,'AB');g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';const U_=j===l.length-1;g.shadowColor='rgba(0,0,0,.55)';g.shadowBlur=26;g.shadowOffsetY=6;if(U_&&r){const w_=g.measureText(s).width;rr(g,-w_/2-34,-74,w_+68,144,26,RED);g.shadowBlur=0;g.shadowOffsetY=0}g.fillStyle='#fff';g.fillText(s,0,4);g.restore()})}
const BLO=[];for(const l of TL.L){let b=[];const f=()=>{if(b.length)BLO.push(b);b=[]};for(const x of l.w){b.push(x);const n=b.map(q=>q[0]).join(' ').length;if(/[.,:?!]$/.test(x[0])&&n>9||n>17)f()}f()}
const Lm={siago:1};
function subs(t){const i=BLO.findIndex((b,j)=>t>=b[0][1]-.06&&t<Math.min((BLO[j+1]||[[0,99]])[0][1]-.06,b[b.length-1][2]+.5));if(i<0)return;const b=BLO[i];g.save();let f=PC?62:74;g.font=F(f);const E=20,an=()=>b.map(x=>g.measureText(x[0]).width);let m=an(),tot=m.reduce((a,x)=>a+x+E,-E);if(tot>880){f*=880/tot;g.font=F(f);m=an();tot=m.reduce((a,x)=>a+x+E,-E)}let x=W/2-tot/2;const y=PC?968:1465,k=.9+.1*back(p(t,b[0][1]-.06,.16));g.translate(W/2,y);g.scale(k,k);g.translate(-W/2,-y);g.textBaseline='middle';g.textAlign='left';b.forEach((q,j)=>{const on=t>=q[1]-.03&&(j===b.length-1||t<b[j+1][1]-.03);g.lineJoin='round';g.lineWidth=17;g.strokeStyle='rgba(12,8,10,.9)';g.strokeText(q[0],x,y);g.fillStyle=on?'#ffc42e':'#fff';g.fillText(q[0],x,y);x+=m[j]+E});g.restore()}
function componer(t){const k=animo(t);g.globalCompositeOperation='source-over';g.globalAlpha=1;g.imageSmoothingQuality='high';g.drawImage(cgl,0,0,W,H);
 // bloom
 bg.globalCompositeOperation='source-over';bg.filter='none';bg.drawImage(cgl,0,0,BW,BH);bg.globalCompositeOperation='multiply';bg.drawImage(cgl,0,0,BW,BH);bg.drawImage(cgl,0,0,BW,BH);const f=toma(t);const pan=f===8||f===9;
 bh.globalCompositeOperation='source-over';bh.filter='blur(3px)';bh.drawImage(bl,0,0);bh.globalCompositeOperation='lighter';bh.filter='blur(11px)';bh.drawImage(bl,0,0);bh.filter='none';
 g.globalCompositeOperation='screen';g.globalAlpha=pan?.14:le(.5,.36,k);g.drawImage(b2,0,0,W,H);
 // color
 g.globalAlpha=1;g.globalCompositeOperation='soft-light';const q=g.createLinearGradient(0,0,0,H);if(k>.4){q.addColorStop(0,'rgba(255,190,120,.30)');q.addColorStop(1,'rgba(70,20,60,.32)')}else{q.addColorStop(0,'rgba(90,130,210,.34)');q.addColorStop(1,'rgba(10,20,60,.5)')}g.fillStyle=q;g.fillRect(0,0,W,H);
 g.globalCompositeOperation='multiply';const v=g.createRadialGradient(W/2,H*.48,PC?560:500,W/2,H*.48,PC?1260:1230);v.addColorStop(0,'#fff');v.addColorStop(1,k>.4?'#8d6f6c':'#4f566c');g.fillStyle=v;g.fillRect(0,0,W,H);
 g.globalCompositeOperation='overlay';g.globalAlpha=.05;const n=Math.round(t*30);g.drawImage(gra,-((n*37)%200),-((n*61)%300),(PC?H:W)+200+(PC?W-H:0),(PC?W:H)+300);g.globalAlpha=1;g.globalCompositeOperation='source-over';
 const h=g.createLinearGradient(0,0,0,H*.29);h.addColorStop(0,'rgba(8,5,10,.5)');h.addColorStop(1,'rgba(8,5,10,0)');g.fillStyle=h;g.fillRect(0,0,W,H*.29)}
function extra(t){const i=toma(t);if(PC){g.save();g.translate(W/2-540*.5625,0);g.scale(.5625,.5625)}const W0=PC?1080:W;
 if(i===23){const a=V('razon','ponerse')-.2,k=pop(t,a,.35);if(k>0){g.save();const x=W0/2,y=650;for(const[X,Y,r]of[[560,880,17],[520,835,27]]){g.fillStyle='#fff';g.beginPath();g.arc(X+90,Y,r*k,0,7);g.fill()}g.translate(x,y);g.scale(k,k);rr(g,-310,-165,620,300,120,'#fff');flor(g,-185,-15,82,RED);tt(g,t<V('razon','piensan',1)-.1?'Quiero':'Salón',75,-60,76,'#17181c');tt(g,t<V('razon','piensan',1)-.1?'verme bella':'Rosa',75,35,t<V('razon','piensan',1)-.1?58:92,RED);g.restore()}}
 if(i===25&&t>V('cta','regístrate')-.15&&t<V('cta','haz')-.2){const k=pop(t,V('cta','regístrate')-.15,.35);g.save();g.translate(W0/2,585);g.scale(k,k);rr(g,-330,-62,660,124,62,'#fff');tt(g,'sumiago.com',0,5,76,RED);g.restore()}
 if(i===9||i===10||i===25){g.save();g.shadowColor='#000';g.shadowBlur=8;tt(g,'QR Fidelidad requiere membresía de Sumiago',W0/2,PC?1845:1600,PC?46:34,'rgba(255,255,255,.92)','center','Pm');g.restore()}if(PC)g.restore()}
function cuadro(t){TT=t;const i=toma(t),q=TO[i],z=(TO[i+1]||[TOT])[0],k=(t-q[0])/(z-q[0]);const e=i===0?io(k):k;const m=(a,b)=>new T.Vector3(...a).lerp(new T.Vector3(...b),e);cam.position.copy(m(q[1],q[2]));cam.position.x+=Math.sin(t*.8)*.012;cam.position.y+=Math.sin(t*1.1)*.01;cam.fov=q[5];cam.updateProjectionMatrix();cam.lookAt(m(q[3],q[4]));cam.updateMatrixWorld();
 luces(t);acto(t);O.anim(t);
 O.piso.visible=false;O.vg.visible=false;O.pol.visible=false;root.scale.y=-1;R.setRenderTarget(RT);R.render(S,cam);R.setRenderTarget(null);root.scale.y=1;O.piso.visible=O.vg.visible=O.pol.visible=true;
 delante(t);R.render(S,cam);componer(t);if(!window.NC){extra(t);titulo(t);subs(t)}}
const carga=(m,s)=>new Promise(r=>{m.onload=r;m.onerror=r;m.src=s});
window.ready=(async()=>{await Promise.all([carga(logo,'logo-color.png'),carga(gancho,'gancho.jpg'),document.fonts.load('40px P'),document.fonts.load('40px AB'),document.fonts.load('40px Pm')]);await document.fonts.ready;cT.up(1);cuadro(1);return 1})();
window.shot=t=>{cuadro(t);return CV.toDataURL('image/jpeg',.93)};
