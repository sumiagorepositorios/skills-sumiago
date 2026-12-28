// Barrio, terreno 12 x 25 m, local, casitas, vaca Pancha y utilidades de dibujo con contorno
import * as BGU from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import {T,m,box,rbox,cyl,sph,G,pos,cv,Tex,plane,gable} from './props.js';
import {cap} from './per.js';
const PI=Math.PI,LIN='#3a2a33';
let s0=11;const rn=()=>{s0=(s0*16807)%2147483647;return s0/2147483647};
const mv=new T.MeshLambertMaterial({vertexColors:true}),ml=new T.LineBasicMaterial({color:LIN,transparent:true,opacity:.72});
// une todas las piezas de un grupo en una sola malla con líneas de contorno
function fus(g){g.updateMatrixWorld(true);const inv=g.matrixWorld.clone().invert(),A=[],E=[],otros=[];
 g.traverse(o=>{if(!o.isMesh)return;if(o.material.map||o.material.transparent){otros.push(o);return}const M=inv.clone().multiply(o.matrixWorld);let q=o.geometry.index?o.geometry.toNonIndexed():o.geometry.clone();for(const k of Object.keys(q.attributes))if(k!=='position'&&k!=='normal')q.deleteAttribute(k);q.applyMatrix4(M);const n=q.attributes.position.count,c=new Float32Array(n*3),k=o.material.color;for(let i=0;i<n;i++)c.set([k.r,k.g,k.b],i*3);q.setAttribute('color',new T.BufferAttribute(c,3));q.morphAttributes={};A.push(q);
  if(/Box|Extrude|Cylinder/.test(o.geometry.type)&&!/Rounded/.test(o.geometry.constructor.name)&&!o.userData.sl){const e=new T.EdgesGeometry(o.geometry,30);e.applyMatrix4(M);E.push(e)}});
 const r=new T.Group();r.position.copy(g.position);r.quaternion.copy(g.quaternion);r.scale.copy(g.scale);const me=new T.Mesh(BGU.mergeGeometries(A),mv);me.castShadow=me.receiveShadow=true;r.add(me);if(E.length)r.add(new T.LineSegments(BGU.mergeGeometries(E),ml));
 for(const o of otros){const M=inv.clone().multiply(o.matrixWorld),k=o.clone();M.decompose(k.position,k.quaternion,k.scale);r.add(k)}return r}
// contorno de caricatura para personajes
const mh=new T.MeshBasicMaterial({color:LIN,side:T.BackSide});
function hull(g,th=.028){const L=[];g.traverse(o=>o.isMesh&&!o.material.map&&!o.userData.nh&&L.push(o));for(const o of L){let q=o.geometry.clone();for(const k of Object.keys(q.attributes))if(k!=='position')q.deleteAttribute(k);q=BGU.mergeVertices(q,1e-3);q.computeVertexNormals();const p=q.attributes.position,n=q.attributes.normal,s=o.scale;for(let i=0;i<p.count;i++)p.setXYZ(i,p.getX(i)+n.getX(i)*th/s.x,p.getY(i)+n.getY(i)*th/s.y,p.getZ(i)+n.getZ(i)*th/s.z);const h=new T.Mesh(q,mh);h.userData.nh=1;o.add(h)}return g}
// ---------- texturas pintadas ----------
function suelo(w,d,px,base,man,ex){const c=cv(Math.round(w*px),Math.round(d*px)),g=c.getContext('2d'),W=c.width,H=c.height;g.fillStyle=base;g.fillRect(0,0,W,H);
 for(let i=0;i<w*d*.5;i++){const x=rn()*W,y=rn()*H,r=(1+rn()*2.4)*px*.8,q=g.createRadialGradient(x,y,0,x,y,r),k=man[i%man.length];q.addColorStop(0,k);q.addColorStop(.55,k+(k.length===7?'aa':''));q.addColorStop(1,k.slice(0,7)+'00');g.globalAlpha=.2;g.fillStyle=q;g.beginPath();g.arc(x,y,r,0,7);g.fill()}
 g.globalAlpha=1;ex&&ex(g,W,H,px);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;const o=new T.Mesh(new T.PlaneGeometry(w,d),new T.MeshLambertMaterial({map:t}));o.rotation.x=-PI/2;o.receiveShadow=true;return o}
const at=(o,x,y,z)=>{o.position.set(x,y,z);return o};
const motas=(n,cs,r)=>(g,W,H,px)=>{for(let i=0;i<n;i++){g.fillStyle=cs[i%cs.length];g.globalAlpha=.55;g.beginPath();g.ellipse(rn()*W,rn()*H,r*px*(.4+rn()),r*px*(.3+rn()*.6),rn()*3,0,7);g.fill()}g.globalAlpha=1};
const rejilla=(a,b,c,tr)=>(g,W,H,px)=>{g.strokeStyle=c;g.lineWidth=px*.05;for(let y=0,i=0;y<H;y+=b*px,i++){g.beginPath();g.moveTo(0,y);g.lineTo(W,y);g.stroke();for(let x=(tr&&i%2?a/2:0)*px;x<W;x+=a*px){g.beginPath();g.moveTo(x,y);g.lineTo(x,y+b*px);g.stroke()}}};
// ---------- piezas ----------
const VID='#9ed3ee',VI2='#d9f1fb',CR='#fbf1dc';
function ven(w,h,x,y,z,ry=0,fr='#ffffff'){const g=G(box(w+.2,h+.2,.1,fr),box(w,h,.13,VID),box(w*.22,h*.98,.135,VI2,-w*.18),box(.07,h,.17,fr),box(w,.07,.17,fr),box(w+.36,.12,.28,fr,0,-h/2-.12,.06));return pos(g,x,y,z,ry)}
function pta(w,h,x,y,z,c='#7a4326',ry=0){return pos(G(box(w+.22,h+.12,.1,'#fff',0,h/2+.05),box(w,h,.16,c,0,h/2),box(w*.7,h*.32,.19,'#5d311b',0,h*.7),box(w*.7,h*.32,.19,'#5d311b',0,h*.28),sph(.06,'#ffcf4a',w*.36,h*.5,.13)),x,y,z,ry)}
function techoP(w,d,y,c='#cf8270',p=CR){return G(box(w,.12,d,c,0,y+.06),box(w+.24,.5,.22,p,0,y+.2,d/2),box(w+.24,.5,.22,p,0,y+.2,-d/2),box(.22,.5,d,p,w/2,y+.2),box(.22,.5,d,p,-w/2,y+.2))}
function tinaco(x,y,z,s=1){const g=G(box(1.3,.4,1.3,'#e7dccb',0,.2),cyl(.52,.56,1.3,'#33343f',0,1.05),cyl(.6,.6,.1,'#43444f',0,.75),cyl(.6,.6,.1,'#43444f',0,1.1),cyl(.6,.6,.1,'#43444f',0,1.45),cyl(.28,.5,.22,'#33343f',0,1.8),cyl(.24,.24,.12,'#43444f',0,1.95));g.scale.setScalar(s);return pos(g,x,y,z)}
const trag=(x,y,z)=>G(box(1.1,.14,.8,'#fff',x,y,z),box(.94,.17,.64,VI2,x,y,z));
function maceta(x,y,z,s=1){const g=G(cyl(.24,.17,.36,'#c8643c',0,.18),sph(.36,'#3d9950',0,.66),sph(.24,'#52b562',.16,.88,.06));g.scale.setScalar(s);return pos(g,x,y,z)}
function arbol(x,z,s=1){const g=G(cyl(.16,.26,1.7,'#80502f',0,.85),sph(1.15,'#3f9a4c',0,2.5),sph(.85,'#4fae58',.75,2.15,.35),sph(.8,'#37893f',-.7,2.1,-.1),sph(.7,'#5cba62',.1,3.1,.3));g.scale.setScalar(s);return pos(g,x,0,z)}
const baran=(w,x,y,z,ry=0,c='#fff',h=.75,n=.28)=>{const g=G(box(w,.08,.1,c,0,h),box(w,.06,.08,c,0,.08));for(let i=0,k=Math.max(2,Math.round(w/n));i<=k;i++){const b=box(.055,h,.055,c,-w/2+i*w/k,h/2);b.userData.sl=1;g.add(b)}return pos(g,x,y,z,ry)};
function toldo(w,x,y,z){const g=new T.Group(),n=Math.round(w/.36);for(let i=0;i<n;i++){const b=box(w/n,.07,1.25,i%2?'#fff4e2':'#e5322d',-w/2+(i+.5)*w/n,0,0);g.add(b,box(w/n,.3,.05,i%2?'#fff4e2':'#e5322d',-w/2+(i+.5)*w/n,-.16,.62))}g.children.forEach(o=>o.userData.sl=1);const q=G(g);g.rotation.x=.45;return pos(q,x,y,z)}
const letreroT=new Tex(1024,150,(g,a,b)=>{g.fillStyle='#0f7d6c';g.fillRect(0,0,a,b);g.lineWidth=10;g.strokeStyle='#ffe9b0';g.strokeRect(12,12,a-24,b-24);g.font='104px AB';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#fff';g.fillText('DONDE PANCHA',a/2,b/2+6)});
// local 9 x 6 (primer piso) y casa con terraza (segundo piso); origen: centro del local
function local1(){const g=G(box(9,3.1,6,'#f6dfa8',0,1.55),box(9.06,.55,6.06,'#b5573f',0,.27),box(9.2,.22,6.2,CR,0,3.1),
 box(2.7,1.7,.12,'#2f3b4a',-2.6,1.55,3),box(2.5,1.5,.16,VID,-2.6,1.55,3),box(.6,1.5,.17,VI2,-3.1,1.55,3),box(2.3,1.7,.12,'#2f3b4a',2.2,1.55,3),box(2.1,1.5,.16,VID,2.2,1.55,3),box(.5,1.5,.17,VI2,1.8,1.55,3),box(1.5,2.4,.12,'#2f3b4a',-.1,1.2,3),box(.62,2.15,.17,VI2,-.45,1.15,3),box(.62,2.15,.17,VID,.25,1.15,3),box(1.7,.1,.9,'#8a5a3a',-.1,.06,3.5),
 ...[-3.3,-2.7,-2.1].map((x,i)=>box(.4,.5,.18,['#e5322d','#ffb300','#2f7bff'][i],x,1.1,3.02)),toldo(2.9,-2.6,2.55,3.55),toldo(2.5,2.2,2.55,3.55),box(5.2,.78,.18,'#0b5b4f',-.1,3.1,3.15),plane(5,.73,letreroT,-.1,3.1,3.26),maceta(-1.15,0,3.45,.95),maceta(.95,0,3.45,.95),pta(.95,2.1,3.85,0,3,'#7a4326'),
 ven(1.2,1,4.52,1.8,.6,PI/2),ven(1.1,1,-1.8,1.8,-3.02,PI),pta(1,2.1,1.6,0,-3.02,'#7a4326',PI));return fus(g)}
const terr=()=>suelo(8.7,2.7,60,'#ecc9a4',['#e2b48a','#f6dcc0'],rejilla(.55,.55,'#c99c78'));
function local2(){const g=G(box(8.8,2.7,3.1,'#f0a063',0,1.45,-1.35),box(8.86,.4,3.16,'#cf7a42',0,.3,-1.35),(()=>{const q=techoP(8.8,3.1,2.85);q.position.z=-1.35;return q})(),tinaco(2.6,2.95,-1.6,.95),trag(-2.2,3,-1.6),pta(1.05,2.1,.2,.1,.2),ven(1.5,1.2,-2.6,1.65,.22),ven(1.4,1.2,2.8,1.65,.22),ven(1.2,1,4.42,1.6,-1.4,PI/2),ven(1.3,1,-2.2,1.6,-2.92,PI),ven(1.3,1,2.2,1.6,-2.92,PI),
 baran(8.8,0,.12,2.92),baran(2.7,4.4,.12,1.6,PI/2),baran(2.7,-4.4,.12,1.6,PI/2),
 // pérgola y mesa
 ...[[-4.1,.5],[-1.2,.5],[-4.1,2.6],[-1.2,2.6]].map(([x,z])=>box(.14,2.2,.14,'#9b6238',x,1.2,z)),...[0,1,2,3,4,5,6].map(i=>box(.12,.12,2.7,'#b0713f',-4.15+i*.5,2.4,1.55)),box(3.3,.14,.14,'#9b6238',-2.65,2.28,.5),box(3.3,.14,.14,'#9b6238',-2.65,2.28,2.6),
 cyl(.6,.6,.07,'#fff',-2.7,.85,1.6),cyl(.06,.06,.75,'#777',-2.7,.45,1.6),box(.45,.08,.45,'#fff',-3.65,.55,1.6),box(.08,.6,.45,'#fff',-3.86,.85,1.6),box(.45,.08,.45,'#fff',-1.75,.55,1.6),box(.08,.6,.45,'#fff',-1.54,.85,1.6),
 maceta(1.2,.12,2.5,.9),maceta(3.9,.12,2.4,1),maceta(3.9,.12,.6,.9));const r=fus(g);r.add(at(terr(),0,.13,1.55));return r}
function casita(c,p){const g=G(box(3.96,5.5,5,c,0,2.75),box(4,.5,5.04,'#b98a72',0,.25),box(4.06,.16,5.1,CR,0,2.75),techoP(3.96,5,5.5),tinaco(.9,5.6,-1.2,.82),trag(-.9,5.66,.6),pta(1,2.1,-.95,0,2.5,p),box(1.4,.1,.7,p,-.95,2.35,2.8),ven(1.1,1,.95,1.55,2.52),pta(1.05,1.9,-.95,2.95,2.5,'#8fc9e6'),box(1.8,.12,.8,CR,-.95,2.86,2.9),baran(1.7,-.95,2.9,3.24,0,'#2d3038',.7,.22),baran(.7,-1.8,2.9,2.9,PI/2,'#2d3038',.7,.22),baran(.7,-.1,2.9,2.9,PI/2,'#2d3038',.7,.22),ven(1.1,1.1,.95,4.2,2.52),ven(1.2,1.1,-.8,4.2,-2.52,PI),ven(1,1,.95,1.6,-2.52,PI),box(1,.12,.6,'#e7e2d8',-.95,.06,2.8),maceta(-.1,0,2.85,.75));return fus(g)}
function casota(){const W=9.6,D=15;return fus(G(box(W,3.3,D,'#f3d9a0',0,1.65),box(W+.06,.6,D+.06,'#a87d50',0,.3),techoP(W,D,3.3,'#cb7c69'),pta(1.3,2.3,0,0,D/2,'#5b3018'),box(1.9,.14,.9,CR,0,2.55,D/2+.4),ven(1.5,1.3,-3.4,1.8,D/2),ven(1.5,1.3,-1.75+.2,1.8,D/2).translateX(-.0),ven(1.5,1.3,1.9,1.8,D/2),ven(1.5,1.3,3.7,1.8,D/2),trag(-2,3.45,2),trag(2,3.45,-2),tinaco(2.8,3.4,3.6),ven(1.3,1,W/2,1.8,3,PI/2),ven(1.3,1,W/2,1.8,-3,PI/2)))}
const escoba=()=>G((()=>{const o=cyl(.05,.05,1.9,'#d9a441',0,1.2);return o})(),box(.55,.4,.18,'#e5322d',0,.22));
const cubo=()=>G(cyl(.3,.22,.5,'#2f6fe0',0,.25),cyl(.26,.26,.04,'#7fb6ff',0,.5));
function jardin(){const g=G(box(8,.75,1,'#a8553f',0,.38),box(7.7,.1,.75,'#5d3b26',0,.76));for(let i=0;i<7;i++)g.add(sph(.42,i%2?'#3d9950':'#52b562',-3.3+i*1.1,1.05));return fus(g)}
// ---------- vecinos y calle ----------
function barrio(){const g=new T.Group(),f=new T.Group();
 // vecino izquierdo (alto) y derecho (bajo, con jardín)
 f.add(pos(G(box(11,5.6,23,'#f1c274',0,2.8),techoP(11,23,5.6,'#cd8573','#f7dca0'),trag(2,5.75,3),trag(-2,5.75,-4),tinaco(-2,5.7,6),ven(1.4,1.2,3.6,1.7,11.5),ven(1.4,1.2,3.6,4.2,11.5),ven(1.4,1.2,.6,4.2,11.5),pta(1.2,2.2,.6,0,11.5)),-11.9,0,.6));
 f.add(pos(G(box(11,3,19,'#9ed8cf',0,1.5),box(11.2,.24,19.2,'#e6e0d6',0,3.1),baran(11,0,3.2,9.5),baran(19,-5.5,3.2,0,PI/2),ven(1.8,1.2,-3.2,1.6,9.5),ven(1,1.1,-.4,1.6,9.5),pta(1.1,2.1,2.2,0,9.5),maceta(-4.4,3.2,7),maceta(-4.4,3.2,3.4),box(.07,1.6,.07,'#555',-3.6,4,-1),box(.07,1.6,.07,'#555',2.6,4,-1),box(6.2,.04,.04,'#555',-.5,4.75,-1),...['#2f6fe0','#fff','#e5322d','#fff','#ffb300','#17a86b','#fff'].map((c,i)=>box(.62,.85,.04,c,-3+i*.82,4.3,-1))),12.1,0,-1.2));
 f.add(baran(10.6,12.1,0,12.2,0,'#3a4350',.9),pos(G(sph(.7,'#3d9950',0,.4),sph(.5,'#52b562',.8,.3,.3)),9,0,10.4),pos(sph(.6,'#3d9950'),14,.4,10.6));
 // muros del lote
 f.add(box(.3,2.3,25,'#b3aca2',-6.2,1.15,0),box(.3,2.3,25,'#b3aca2',6.2,1.15,0),box(12.7,2.5,.3,'#b0664c',0,1.25,-12.65),box(.42,.14,25,'#d6cfc4',-6.2,2.36,0),box(.42,.14,25,'#d6cfc4',6.2,2.36,0),box(12.9,.14,.42,'#d6cfc4',0,2.56,-12.65));
 // atrás
 f.add(pos(G(box(20,7,13,'#cfc8bd',0,3.5),techoP(20,13,7,'#a7adb6','#e2ddd2'),trag(-3,7.15,1),trag(3,7.15,-2),trag(6,7.15,3)),6,0,-27),pos(G(box(12,5,11,'#e8a08c',0,2.5),techoP(12,11,5),tinaco(2,5,1),ven(1.3,1.1,-3,3.4,5.5),ven(1.3,1.1,1,3.4,5.5)),-14,0,-27));
 const C=['#f3c98b','#9fc9e0','#e9a59a','#b9d6a6','#f0e0b8','#c9b7dd'];let k=0;for(const x of[-46,-34,-23,23.5,35,47])for(const z of[1,-26,-46]){const h=3+((k*7)%4)*1.1,w=9.6,d=z===1?19:14;f.add(pos(G(box(w,h,d,C[k%6],0,h/2),techoP(w,d,h,k%3?'#cf8a78':'#a9afb8'),tinaco(-2,h,2+k%3),trag(2,h+.15,-1),ven(1.3,1.1,-2.6,1.7,d/2),ven(1.3,1.1,2.8,1.7,d/2),pta(1.1,2.1,0,0,d/2),...(h>5?[ven(1.3,1.1,-2.6,h-1.6,d/2),ven(1.3,1.1,2.6,h-1.6,d/2)]:[])),x+(z<0?3:0),0,z===1?0:z));k++}
 for(const x of[-14,0,13])f.add(pos(G(box(12,4.4,12,C[(k++)%6],0,2.2),techoP(12,12,4.4)),x,0,-47));
 for(const[x,z,s]of[[-9,-16.5,1.15],[-3.5,-17,.95],[-15,-17,1.05],[17,-15,1.1],[21,-13,.9],[-19.5,12,.8],[18.8,11,.85],[-27,-14,1.2],[30,-15,1.2],[40,-15,1]])f.add(arbol(x,z,s));
 g.add(fus(f));
 g.add(at(suelo(140,110,9,'#79b860',['#5fa04c','#93cc74','#6cb055']),0,-.06,-32));
 g.add(at(suelo(120,2.4,24,'#d9d5cc',['#c3beb4','#ece9e2'],rejilla(1.6,2.4,'#aaa59b')),0,.02,13.75),at(suelo(120,9,14,'#5b5e6b',['#4d505d','#6b6e7b']),0,-.02,19.4),at(suelo(120,3,20,'#d9d5cc',['#c3beb4','#ece9e2'],rejilla(1.6,3,'#aaa59b')),0,.02,25.4));
 const r=new T.Group();for(let i=0;i<22;i++){const b=box(2.4,.02,.18,'#fff',-55+i*5,.0,19.4);b.userData.sl=1;r.add(b)}r.add(box(120,.14,.22,'#c4bfb4',0,.03,14.95));const rr=fus(r);rr.children[0].castShadow=false;g.add(rr);
 // farol
 g.add(fus(G(cyl(.09,.13,6,'#454a56',15.2,3,14.6),box(1.4,.1,.16,'#454a56',14.6,6,14.6),box(.5,.16,.3,'#ffe9a0',14,5.92,14.6))));return g}
// ---------- vaca ----------
function vaca(){const N='#3b2a33',B='#fffaf2',R='#f6a6a8',g=new T.Group(),cu=new T.Group(),cb=new T.Group(),E=(r,c,x,y,z,a=1,b=1,d=1)=>{const o=sph(r,c,x,y,z);o.scale.set(a,b,d);return o};
 cu.add(E(.72,B,0,1.02,0,1,.9,1.28),E(.4,N,.5,1.25,-.25,.62,.8,1),E(.36,N,-.5,1.05,.3,.62,.9,1),E(.3,N,-.2,1.56,-.42,1.1,.45,1),E(.24,R,0,.48,-.3,1.1,.7,1));
 const patas=[[-.36,.52],[.36,.52],[-.36,-.52],[.36,-.52]].map(([x,z])=>{const q=G(cap(.17,.26,B,0,-.2),cyl(.19,.2,.17,N,0,-.46));q.position.set(x,.56,z);return q});
 const cola=G(cap(.05,.6,B,0,-.32),E(.13,N,0,-.72,0,1,1.4,1));cola.position.set(0,1.32,-.86);cola.rotation.x=.5;
 // cabeza
 cb.add(E(.56,B,0,0,0,1,1,.92),E(.3,N,.34,.2,.12,.75,1.05,1),E(.38,R,0,-.26,.36,1.12,.72,.8),E(.05,'#b85a66',-.15,-.2,.655,1,1.2,.5),E(.05,'#b85a66',.15,-.2,.655,1,1.2,.5));
 const ojos=[-1,1].map(s=>{const o=G(E(.17,'#fff',0,0,0,.9,1.1,.55),E(.095,'#1c1220',0,0,.07,1,1.15,.5),E(.034,'#fff',.03,.05,.12,1,1,.5));o.children[1].userData.nh=o.children[2].userData.nh=1;o.position.set(s*.22,.14,.45);return o});
 const cej=[-1,1].map(s=>{const o=rbox(.26,.06,.06,.025,N,s*.23,.42,.45);return o});const boca=new T.Mesh(new T.TorusGeometry(.13,.028,8,16,PI),m('#8a2f3c'));boca.rotation.z=PI;boca.position.set(0,-.33,.665);boca.userData.nh=1;
 const lengua=E(.09,'#e5516a',0,-.42,.64,1,1.2,.5);lengua.visible=false;
 const oreja=s=>{const o=G(E(.2,B,s*.2,0,0,1.3,.55,.4),E(.12,R,s*.22,0,.06,1.2,.5,.3));o.position.set(s*.46,.24,0);o.rotation.z=s*-.15;return o};
 const cue=s=>{const o=cyl(.02,.1,.3,'#ead9a8',s*.27,.6,0);o.rotation.z=s*-.35;return o};
 cb.add(...ojos,...cej,boca,lengua,oreja(-1),oreja(1),cue(-1),cue(1),sph(.17,N,0,.55,.14));cb.position.set(0,1.62,.82);
 const col=new T.Mesh(new T.TorusGeometry(.42,.075,10,24),m('#e5322d'));col.position.set(0,1.28,.68);col.rotation.x=.75;const cam=G(E(.15,'#ffc22e',0,1.0,1.02),E(.05,'#7a4a00',0,.88,1.08));
 cu.add(col,cam);g.add(cu,...patas,cola,cb);hull(g,.026);g.userData={cu,patas,cola,cb,ojos,cej,boca,lengua};return g}
// gesto: 0 feliz, 1 susto, 2 triste/bravo, 3 guiño
function vPose(g,t,{walk=0,gesto=0,look=0,tilt=0,habla=0,cola=1}={}){const u=g.userData;u.patas.forEach((p,i)=>{p.rotation.x=walk?Math.sin(walk*2*PI+(i%3?PI:0))*.6:0});u.cola.rotation.set(.5,0,Math.sin(t*6)*.5*cola);u.cb.rotation.set(tilt+Math.sin(t*2.2)*.03,look,Math.sin(t*1.7)*.05);u.cu.scale.y=1+Math.sin(t*4)*.012;
 const par=(t%2.7)<.12?.12:1;u.ojos.forEach((o,i)=>{const e=gesto===1?1.3:1;o.scale.set(e,(gesto===3&&i===1?.14:par*e),1)});u.cej.forEach((c,i)=>{const s=i?1:-1;c.rotation.z=gesto===2?s*-.45:gesto===1?s*-.2:s*-.1;c.position.y=gesto===1?.56:gesto===2?.4:.45});
 const b=u.boca;b.rotation.z=gesto===2?0:PI;b.position.y=gesto===2?-.45:-.33;const h=habla?Math.abs(Math.sin(t*11))*.9+.35:1;b.scale.set(gesto===1?.6:1,gesto===1?.9:h,1);u.lengua.visible=gesto===0&&habla&&h>.85}
function moto(){const ru=x=>{const o=new T.Mesh(new T.TorusGeometry(.55,.15,10,26),m('#23242c'));o.position.set(x,.68,0);return G(o,cyl(.22,.22,.2,'#cfd4dc',x,.68,0).rotateX(PI/2),box(.9,.06,.06,'#cfd4dc',x,.68),box(.06,.9,.06,'#cfd4dc',x,.68))},ho=box(.1,1.35,.34,'#cfd4dc',1.02,1.2);ho.rotation.z=.32;const g=G(ru(-1.15),ru(1.25),box(1.1,.5,.42,'#5a5f6b',-.05,.75),rbox(1.15,.5,.55,.2,'#e5322d',.3,1.4),rbox(1.35,.2,.5,.09,'#2a2b33',-.75,1.42),rbox(.7,.3,.4,.12,'#e5322d',-1.15,1.18),ho,box(.08,.08,1.15,'#2a2b33',.75,1.95),sph(.22,'#ffe9a0',1.02,1.62),box(1.2,.12,.14,'#cfd4dc',-.7,.55,.3));hull(g,.03);return g}
function articulos(){const g=G(rbox(3,.7,1.2,.15,'#2f7bff',-.5,.6,-.6),rbox(3,1.2,.4,.15,'#2f7bff',-.5,1.1,-1.1),rbox(.4,1,1.2,.12,'#2465d8',-1.95,.85,-.6),rbox(.4,1,1.2,.12,'#2465d8',.95,.85,-.6),box(1.2,.9,.9,'#d6a05e',1.9,.45,.8),box(.25,.92,.92,'#f3d9a0',1.9,.46,.8),rbox(.7,1.3,.12,.06,'#23242c',-1.7,.75,1),box(.58,1.1,.14,'#8fe0ff',-1.7,.75,1),cyl(.3,.34,.1,'#444',2.3,.05,-.7),cyl(.05,.05,2.3,'#444',2.3,1.2,-.7),cyl(.35,.6,.6,'#ffcf4a',2.3,2.5,-.7),box(1.5,.95,.1,'#23242c',.1,.55,1.2),box(1.36,.8,.12,'#ff8a5c',.1,.56,1.2));hull(g,.028);return g}
export {fus,hull,suelo,at,motas,rejilla,ven,pta,techoP,tinaco,maceta,arbol,baran,local1,local2,casita,casota,escoba,cubo,jardin,barrio,vaca,vPose,moto,articulos,letreroT,rn};
