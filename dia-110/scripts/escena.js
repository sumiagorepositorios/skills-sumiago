import * as T from 'three';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
const PC = window.FMT==='pc', W = PC?1920:1080, H = PC?1080:1920, GS = window.GS||0.75;
const TL = window.TLD, L = TL.l, TOT = TL.tot;
const nz=s=>s.toLowerCase().normalize('NFD').replace(/[^a-z0-9]/g,'');
const at=(i,w,k=0)=>{const q=L[i].w.filter(x=>nz(x.t)===nz(w))[k]; if(!q)throw 'no '+w; return q.s;};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), lerp=(a,b,t)=>a+(b-a)*t;
const p=(t,a,d)=>cl((t-a)/d), io=x=>x*x*(3-2*x), out=x=>1-Math.pow(1-x,3);
const back=x=>{const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const RED='#e10600';
const rnd=(()=>{let s=7;return()=>{s=(s*16807)%2147483647;return s/2147483647}})();
// ---- render
const gl=document.createElement('canvas');
const R=new T.WebGLRenderer({canvas:gl,antialias:true,alpha:true,preserveDrawingBuffer:true});
R.setSize(W*GS,H*GS,false);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;
R.toneMapping=T.NoToneMapping;
const S=new T.Scene();
const cam=new T.PerspectiveCamera(30,W/H,1,400);
const hemi=new T.HemisphereLight('#ffffff','#7a6a72',1.75);S.add(hemi);
const sun=new T.DirectionalLight('#fff3e2',2.5);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);
const setSh=r=>{const c=sun.shadow.camera;if(c.right===r)return;c.left=-r;c.right=r;c.top=r;c.bottom=-r;c.near=1;c.far=120;c.updateProjectionMatrix()};
sun.shadow.bias=-0.0006;sun.shadow.normalBias=.04;sun.position.set(18,34,22);S.add(sun);S.add(sun.target);
const spot=new T.SpotLight('#ffe9c8',0,60,.16,.5,0);S.add(spot);S.add(spot.target);
// ---- mats
const M={};const m=(c,e)=>{const k=c+(e||'');return M[k]||(M[k]=new T.MeshLambertMaterial({color:c,...(e?{emissive:e}:{})}))};
const glass=new T.MeshLambertMaterial({color:'#8fb6cf',emissive:'#1d3342'});
const box=(w,h,d,c,x=0,y=0,z=0)=>{const o=new T.Mesh(new T.BoxGeometry(w,h,d),typeof c==='string'?m(c):c);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;return o};
const rbox=(w,h,d,r,c,x=0,y=0,z=0)=>{const o=new T.Mesh(new RoundedBoxGeometry(w,h,d,3,r),typeof c==='string'?m(c):c);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;return o};
const cyl=(r1,r2,h,c,x=0,y=0,z=0,n=20)=>{const o=new T.Mesh(new T.CylinderGeometry(r1,r2,h,n),typeof c==='string'?m(c):c);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;return o};
const sph=(r,c,x=0,y=0,z=0)=>{const o=new T.Mesh(new T.SphereGeometry(r,18,14),typeof c==='string'?m(c):c);o.position.set(x,y,z);o.castShadow=true;return o};
const G=(...a)=>{const g=new T.Group();a.forEach(x=>x&&g.add(x));return g};
const pos=(o,x,y,z,ry=0)=>{o.position.set(x,y,z);o.rotation.y=ry;return o};
// ---- canvas textures
const cv=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const F=(s,f='P')=>`${s}px ${f}`;
function rr(g,x,y,w,h,r,c){g.beginPath();g.roundRect(x,y,w,h,r);if(c){g.fillStyle=c;g.fill()}}
function txt(g,s,x,y,sz,c='#fff',al='center'){g.font=F(sz);g.textAlign=al;g.textBaseline='middle';g.fillStyle=c;g.fillText(s,x,y)}
class Tex{constructor(w,h,draw){this.c=cv(w,h);this.g=this.c.getContext('2d');this.t=new T.CanvasTexture(this.c);this.t.colorSpace=T.SRGBColorSpace;this.t.anisotropy=4;this.d=draw;this.k=null;this.mat=new T.MeshBasicMaterial({map:this.t,transparent:true})}
 up(k,...a){if(k===this.k)return;this.k=k;this.g.clearRect(0,0,this.c.width,this.c.height);this.d(this.g,this.c.width,this.c.height,...a);this.t.needsUpdate=true}}
const plane=(w,h,tex,x=0,y=0,z=0)=>{const o=new T.Mesh(new T.PlaneGeometry(w,h),tex.mat);o.position.set(x,y,z);return o};
const img={};
// ---- props
function win(w,h,x,y,z,ry=0){const g=G(box(w,h,.08,'#1d2530'),box(w-.14,h-.14,.1,glass),box(.05,h,.12,'#1d2530'));g.children.forEach(o=>o.castShadow=false);return pos(g,x,y,z,ry)}
function hip(w,d,h,c,y){const q=new T.Mesh(new T.CylinderGeometry(.18,.7071,1,4,1),m(c));q.rotation.y=Math.PI/4;const g=G(q);g.scale.set(w,h,d);g.position.y=y+h/2;q.castShadow=q.receiveShadow=true;return g}
function gable(w,d,h,c,y){const s=new T.Shape([new T.Vector2(-w/2,0),new T.Vector2(w/2,0),new T.Vector2(0,h)]);const o=new T.Mesh(new T.ExtrudeGeometry(s,{depth:d,bevelEnabled:false}),m(c));o.position.set(0,y,-d/2);o.castShadow=o.receiveShadow=true;return o}
function tree(x,z,s=1){const g=G(cyl(.12,.16,1,'#6b4326',0,.5),sph(.75,'#2f8b3a',0,1.5),sph(.55,'#38a046',.45,1.25,.2),sph(.5,'#277a32',-.4,1.2,-.2));g.scale.setScalar(s);return pos(g,x,0,z)}
function bush(x,z,s=.35){return sph(s,'#2f8b3a',x,s*.5,z)}
function casa(roof='#c4452a',wall='#f0dcb4'){const g=G(box(6.4,.2,5.2,'#b9b9bd',0,.1),box(5.6,2.6,4.4,wall,0,1.5),hip(7,5.8,1.7,roof,2.75),
 box(7,.12,5.8,'#f6f3ec',0,2.78),box(1,1.9,.14,'#8d4f22',0,1.15,2.22),sph(.06,'#ffcf4a',.35,1.15,2.32),box(1.6,.12,1.2,'#b9b9bd',0,.1,2.9),box(1.7,.12,1.1,roof,0,2.25,2.6),
 win(1.2,1,-1.8,1.6,2.22),win(1.2,1,1.8,1.6,2.22),win(1.2,1,2.82,1.6,.8,Math.PI/2),win(1.2,1,2.82,1.6,-1,Math.PI/2),win(1.2,1,-2.82,1.6,0,Math.PI/2),
 box(.6,1.3,.6,'#a83a22',1.6,3.9,-.9));return g}
function apto(){const g=G(box(6,.25,5,'#a9adb5',0,.12));for(let f=0;f<5;f++){const y=.25+f*1.45;g.add(box(5.4,1.35,4.4,f%2?'#23538a':'#eef0f3',0,y+.7),box(5.7,.1,4.7,'#c8ccd3',0,y+1.4));
 for(const x of[-1.75,0,1.75]){g.add(win(1,.85,x,y+.72,2.22))}for(const z of[-1.2,.9])g.add(win(1,.85,2.72,y+.72,z,Math.PI/2),win(1,.85,-2.72,y+.72,z,Math.PI/2));
 if(f)g.add(box(1.7,.08,.8,'#c8ccd3',0,y+.02,2.6),box(1.7,.4,.05,'#1d2530',0,y+.25,2.98))}
 g.add(box(1.4,1.1,.2,'#7a4a24',0,.8,2.28),cyl(.5,.5,.8,'#23538a',1.6,7.95,-1),box(1.6,.7,1.3,'#dfe2e7',-1.2,7.9,-.6));return g}
function fence(w,d,c='#ffffff'){const g=new T.Group();const n=Math.round(w/.8);for(let i=0;i<=n;i++){const x=-w/2+i*w/n;g.add(box(.1,.75,.1,c,x,.38,-d/2));if(Math.abs(x)>1)g.add(box(.1,.75,.1,c,x,.38,d/2))}const k=Math.round(d/.8);for(let i=0;i<=k;i++){const z=-d/2+i*d/k;g.add(box(.1,.75,.1,c,-w/2,.38,z),box(.1,.75,.1,c,w/2,.38,z))}
 for(const y of[.3,.58]){g.add(box(w,.07,.05,c,0,y,-d/2),box(.05,.07,d,c,-w/2,y,0),box(.05,.07,d,c,w/2,y,0),box(w/2-1,.07,.05,c,-w/4-.5,y,d/2),box(w/2-1,.07,.05,c,w/4+.5,y,d/2))}return g}
function terreno(){const g=G(fence(9,8,'#c98b4a'));for(let i=0;i<22;i++)g.add(bush((rnd()-.5)*8,(rnd()-.5)*7,.12+rnd()*.14));g.add(tree(-3.2,-2.6,1.1),tree(3.3,-2.8,.9));
 const x=box(6.4,.03,5,'#e3c48c',0,.03);const a=G(x);for(const s of[-1,1]){a.add(box(6.4,.05,.1,'#fff',0,.05,2.5*s),box(.1,.05,5,'#fff',3.2*s,.05,0))}g.add(a);return g}
function finca(){const h=casa('#8a5a2e','#ffffff');h.scale.setScalar(.72);pos(h,-1.7,0,-1.2);const g=G(h,fence(9.4,8.4));for(let r=0;r<4;r++)for(let i=0;i<5;i++){g.add(bush(1.6+r*.75,-3+i*.9,.3),sph(.07,'#e10600',1.6+r*.75+.18,.36,-3+i*.9+.2))}
 for(const[x,z]of[[-3.7,2.4],[3.5,2.6],[-3.9,-3.4]]){const q=G(cyl(.1,.16,2.8,'#8a6238',0,1.4));for(let i=0;i<7;i++){const l=box(1.5,.05,.32,'#2f9a43',.7,0,0);const k=G(l);k.rotation.y=i*.9;k.rotation.z=-.35;k.position.y=2.8;q.add(k)}g.add(pos(q,x,0,z))}return g}
function pent(){const g=G(box(5,.25,5,'#8f949e',0,.12));for(let f=0;f<6;f++){const y=.25+f*1.02;g.add(box(4,.92,4,'#2b313c',0,y+.48),box(4.02,.6,3.5,glass,0,y+.5),box(3.5,.6,4.02,glass,0,y+.5),box(4.2,.1,4.2,'#e8eaee',0,y+.98))}
 const y=6.4;g.add(box(5,.22,5,'#ffffff',0,y),box(2.8,1.3,2.4,'#fff',-.7,y+.75,-1),box(2.82,.9,1.9,glass,-.7,y+.75,-1),box(2.3,.9,2.42,glass,-.7,y+.75,-1),box(3.3,.16,2.9,'#e10600',-.7,y+1.48,-1),box(2.6,.12,1.3,'#38c6f0',.6,y+.12,1.4),box(1,.12,.4,'#ffcf4a',-1.6,y+.3,1.3),box(1,.12,.4,'#ffcf4a',-1.6,y+.3,2));for(const s of[-1,1])g.add(box(5,.5,.05,glass,0,y+.35,2.48*s),box(.05,.5,5,glass,2.48*s,y+.35,0));return g}
function cow(){return G(box(1.1,.6,.55,'#fff',0,.75),box(.4,.35,.57,'#1b1b1b',.2,.85),box(.25,.3,.57,'#1b1b1b',-.35,.7),box(.4,.4,.4,'#fff',.72,.98),box(.16,.22,.42,'#f3a6a0',.93,.9),...[[-.4,-.18],[-.4,.18],[.4,-.18],[.4,.18]].map(([x,z])=>box(.14,.5,.14,'#eee',x,.25,z)))}
function granja(){const b=G(box(4,2.4,4.4,'#b3211a',0,1.2),gable(4.5,4.9,1.7,'#5a2520',2.4),box(1.7,1.8,.1,'#fff',0,.95,2.22),box(1.5,1.6,.12,'#8e1712',0,.9,2.24),box(.1,2.1,.14,'#fff',0,.95,2.26),win(.8,.7,0,3,2.48));
 const s=G(cyl(.9,.9,4,'#cfd4db',0,2),sph(.9,'#9aa1ab',0,4));return G(pos(b,-1.2,0,-1.2),pos(s,2.2,0,-2),fence(9.4,8.4),pos(cow(),2.4,0,1.2,.5),pos(cow(),-2.6,0,2.4,-2.4),pos(cow(),.7,0,2.7,2.6),cyl(.5,.5,.7,'#e2b64c',3.4,.5,-.2))}
function mansion(){return G(box(8,.2,6.4,'#c9ccd2',0,.1),box(5.6,2.2,4.4,'#fff',-.6,1.3,-.4),box(6.2,.18,5,'#2b2f36',-.6,2.48,-.4),box(4,1.9,3.8,'#fff',.6,3.5,-.6),box(4.8,.18,4.6,'#2b2f36',.6,4.55,-.6),box(3,1.3,.1,glass,.6,3.5,1.32),box(1.2,1.9,3.82,'#a8652f',-1,3.5,-.58),
 box(2.6,1.5,.1,glass,.8,1.3,1.82),box(1.1,1.9,.12,'#8d4f22',-1.6,1.15,1.83),win(.9,1.2,-2.7,1.35,1.82),box(1.8,.1,1.6,'#2b2f36',-1.6,2.35,2.4),box(2.6,.14,1.7,'#38c6f0',2.2,.22,2.5),box(2.9,.1,2,'#fff',2.2,.2,2.5),win(1.2,1,2.62,3.5,-.6,Math.PI/2),win(1.2,1,2.22,1.3,-.6,Math.PI/2),tree(-4.4,1.6,.9),tree(4.4,-1.6,1.1))}
function person({shirt='#e10600',pants='#26324a',skin='#d99a6c',hair='#2a1a12',phone=true}={}){const g=new T.Group();const legs=G(box(.22,.7,.26,pants,-.15,.35),box(.22,.7,.26,pants,.15,.35),box(.24,.12,.36,'#fff',-.15,.06,.05),box(.24,.12,.36,'#fff',.15,.06,.05));
 const body=rbox(.68,.8,.42,.14,shirt,0,1.08);const head=G(rbox(.56,.56,.52,.18,skin,0,0),rbox(.62,.26,.58,.11,hair,0,.24,-.03),box(.07,.1,.03,'#1a1210',-.13,.02,.265),box(.07,.1,.03,'#1a1210',.13,.02,.265));head.position.y=1.8;const mouth=box(.2,.05,.03,'#7a2a20',0,-.14,.265);head.add(mouth);
 const arm=s=>{const a=G(rbox(.2,.62,.22,.08,shirt,0,-.24),sph(.12,skin,0,-.6));a.position.set(.44*s,1.38,0);return a};const la=arm(-1),ra=arm(1);if(phone){const f=G(box(.2,.38,.05,'#111'),box(.17,.33,.06,m('#ffffff','#bfe6ff')));f.position.set(0,-.66,.1);ra.add(f);g.userData.ph=f}
 g.add(legs,body,head,la,ra);Object.assign(g.userData,{la,ra,head,body,mouth});g.scale.setScalar(1.15);return g}
function signB(){const tx=new Tex(512,320,(g,w,h,s)=>{rr(g,6,6,w-12,h-12,26,s?'#0f9d4a':RED);g.lineWidth=10;g.strokeStyle='#fff';g.beginPath();g.roundRect(20,20,w-40,h-40,18);g.stroke();if(s)txt(g,'VENDIDA',w/2,h/2+6,96);else{txt(g,'SE',w/2,95,84);txt(g,'VENDE',w/2,205,118)}});tx.up('v',0);
 const b=plane(2.4,1.5,tx,0,2.1,.08);const k=G(box(2.44,1.54,.12,'#fff',0,2.1),b);const g=G(box(.12,1.6,.12,'#8d5a2c',-.8,.7),box(.12,1.6,.12,'#8d5a2c',.8,.7),k);g.userData={tx,k};return g}
function phoneB(draw,h=7){const w=h*.5;const tx=new Tex(540,1080,draw);const g=G(rbox(w,h,.35,.17,'#15161a',0,h/2),plane(w*.93,h*.955,tx,0,h/2,.185));g.userData.tx=tx;return g}
function coin(){const c=cyl(.42,.42,.1,m('#ffc02e','#4a2f00'));c.add(cyl(.3,.3,.13,m('#ffdc6b','#4a2f00')));c.children[0].castShadow=false;return c}
function car(){const w=(x,z)=>{const q=cyl(.42,.42,.3,'#16171a',x,.42,z);q.rotation.x=Math.PI/2;q.add(cyl(.2,.2,.32,'#d5d9df'));return q};return G(rbox(4.2,.8,1.9,.22,RED,0,.85),rbox(2.3,.8,1.65,.25,'#1f2732',-.2,1.5),rbox(1.9,.12,1.6,.05,RED,-.2,1.93),w(-1.3,.9),w(1.3,.9),w(-1.3,-.9),w(1.3,-.9),box(.08,.22,.4,m('#fff','#ccc'),2.1,.95,.6),box(.08,.22,.4,m('#fff','#ccc'),2.1,.95,-.6))}
function moto(){const w=x=>{const q=new T.Mesh(new T.TorusGeometry(.46,.14,10,22),m('#16171a'));q.position.set(x,.6,0);q.castShadow=true;q.add(cyl(.08,.08,.3,'#ccc'));return q};const f=box(.1,1.2,.1,'#c9ced6',.86,1.05,0);f.rotation.z=.35;return G(w(-1),w(1.05),rbox(1,.42,.42,.15,'#ffb400',.15,1.25),rbox(1,.2,.42,.08,'#1b1b1b',-.65,1.2),rbox(.6,.5,.4,.1,'#5b616b',0,.7),f,box(.1,.1,1,'#1b1b1b',.6,1.68,0),sph(.18,m('#fff','#bbb'),.85,1.5,0),box(1,.1,.1,'#c9ced6',-.6,.62,.2))}
function nevera(){return G(rbox(1.7,3.4,1.5,.12,'#dfe4ea',0,1.75),box(1.6,.05,.05,'#8b929c',0,2.35,.76),box(.1,.7,.12,'#6b727c',.55,2.85,.8),box(.1,1.2,.12,'#6b727c',.55,1.55,.8),box(.5,.35,.04,RED,-.35,2.8,.77))}
// ---- world
const root=new T.Group();S.add(root);
const grassT=(()=>{const c=cv(256,256),g=c.getContext('2d');g.fillStyle='#7fae45';g.fillRect(0,0,256,256);for(let i=0;i<900;i++){g.fillStyle=['#76a53f','#89b84d','#6f9d3a'][i%3];g.globalAlpha=.35;g.beginPath();g.arc(rnd()*256,rnd()*256,2+rnd()*9,0,7);g.fill()}const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(3,3);return t})();
const gm=new T.MeshLambertMaterial({map:grassT});
const slab=G();{const g=box(14,.4,13,gm,0,-.2,-.5);slab.add(g,box(14.3,.9,13.3,'#7a4a2a',0,-.86,-.5),box(14.3,.42,1.6,'#c4c6cb',0,-.19,6.8),box(14.3,.36,4,'#3b3e46',0,-.22,9.6),box(14.3,.9,5.7,'#24262c',0,-.86,8.7));for(let i=0;i<5;i++)slab.add(box(1.5,.02,.16,'#fff',-5.6+i*2.8,-.03,9.6))}
slab.traverse(o=>{if(o.isMesh)o.castShadow=false});root.add(slab);
const disc=G(cyl(24,24,.4,'#f3ece8',0,-.25,0,64),cyl(24.3,23.5,1.2,'#d40c04',0,-1,0,64),cyl(6.2,6.2,.1,gm,0,.02,0,48));for(const r of[10,14,18,22]){const q=new T.Mesh(new T.RingGeometry(r-.06,r+.06,80),m('#ff7a70'));q.rotation.x=-Math.PI/2;q.position.y=-.03;disc.add(q)}disc.traverse(o=>{o.castShadow=false});root.add(disc);
// items con entrada y salida
const items=[];const add=(o,a,b,o2={})=>{root.add(o);items.push({o,a,b,s:o.scale.x,y:o.position.y,...o2});return o};
const B=i=>L[i].s-.1; // inicio de escena
// S0/S1
const TYPES=[[casa(),-9,at(1,'apartamento')],[apto(),at(1,'apartamento'),at(1,'terreno')],[terreno(),at(1,'terreno'),at(1,'finca')],[finca(),at(1,'finca'),at(1,'penthouse')],[pent(),at(1,'penthouse'),at(1,'granja')],[granja(),at(1,'granja'),at(1,'tu')]];
TYPES.forEach(([o,a,b],i)=>add(o,a-.12,b-.12,{d:i?5:0}));
const own=add(pos(person({shirt:'#3d6fb6',phone:false}),2.5,0,4.9,.35),-9,B(2));
const sg=add(pos(signB(),-2,0,4.9,.12),-9,at(1,'casa')-.1);
add(tree(5.6,-4.6,1.3),-9,at(1,'apartamento')-.15);add(tree(-5.7,-4.4,1.1),-9,at(1,'apartamento')-.15);add(tree(5.8,1,1),-9,at(1,'apartamento')-.15);
const calT=new Tex(420,420,(g,w,h,a,b)=>{rr(g,0,0,w,h,40,'#fff');rr(g,0,0,w,130,[40,40,0,0],RED);for(const x of[110,310])rr(g,x-14,-6,28,56,14,'#2b2f36');txt(g,a,w/2,86,62);txt(g,b,w/2,280,b.length>2?150:210,'#17181c')});
const mkCal=()=>{const g=G(rbox(2.6,2.6,.3,.14,'#d9dbe0'),plane(2.56,2.56,calT,0,0,.17));return g};
const cal=add(pos(mkCal(),3.6,5.2,1.2,.25),-9,at(0,'precio')-.3,{f:1});
const tagT=new Tex(560,300,(g,w,h,x)=>{g.fillStyle='#ffc02e';g.beginPath();g.moveTo(90,10);g.lineTo(w-10,10);g.lineTo(w-10,h-10);g.lineTo(90,h-10);g.lineTo(8,h/2);g.closePath();g.fill();g.fillStyle='#1b1b1b';g.beginPath();g.arc(82,h/2,20,0,7);g.fill();txt(g,'PRECIO',w/2+48,h/2+6,104,'#1b1b1b');if(x>0){g.strokeStyle=RED;g.lineWidth=34;g.lineCap='round';g.beginPath();g.moveTo(60,40);g.lineTo(lerp(60,w-50,Math.min(1,x*2)),lerp(40,h-40,Math.min(1,x*2)));if(x>.5){g.moveTo(w-50,40);g.lineTo(lerp(w-50,60,x*2-1),lerp(40,h-40,x*2-1))}g.stroke()}});
const tag=add(pos(G(plane(4.6,2.46,tagT)),.4,6.6,3,.1),at(0,'precio')-.25,at(0,'es',1)+.0,{f:1});
// alcance
const reach=new T.Mesh(new T.RingGeometry(.94,1,64),new T.MeshBasicMaterial({color:RED,transparent:true,opacity:.9,side:2}));reach.rotation.x=-Math.PI/2;reach.position.set(0,.06,0);root.add(reach);
const reachF=new T.Mesh(new T.CircleGeometry(1,64),new T.MeshBasicMaterial({color:RED,transparent:true,opacity:.25}));reachF.rotation.x=-Math.PI/2;reachF.position.set(0,.05,0);root.add(reachF);
const cont=[[1.7,.6],[-1.6,1],[.5,-1.8]].map(([x,z],i)=>add(pos(person({shirt:['#ffb400','#fff','#38a046'][i],hair:['#5a3517','#111','#2a1a12'][i]}),x,0,z,Math.atan2(-x,-z)),at(1,'llegas')+i*.13,B(2)));
const ghosts=[];for(let i=0;i<16;i++){const a=i/16*6.283+.2,r=5+(i%2)*.9;const q=person({shirt:'#6f737c',pants:'#4d5058',skin:'#8d9098',hair:'#3a3c42',phone:false});ghosts.push(add(pos(q,Math.cos(a)*r,0,Math.sin(a)*r-.3,-a+1.57),at(1,'donde')+i*.025,B(2)))}
// S2 ejercito
const h2=add(casa(),B(2),B(3)+.05,{d:4});const sg2=add(pos(signB(),-2.4,0,4.3,.1),B(2)+.15,B(3)+.05);
const N=430,arm=[];{let i=0,r=7.2;while(i<N){const n=Math.floor(6.283*r/1.42);for(let k=0;k<n&&i<N;k++,i++){const a=k/n*6.283+r;arm.push({x:Math.cos(a)*(r+(rnd()-.5)*.3),z:Math.sin(a)*(r+(rnd()-.5)*.3),r,j:rnd()})}r+=1.55}}
const inst=(geo,mt,cols)=>{const q=new T.InstancedMesh(geo,mt,N);q.castShadow=true;q.frustumCulled=false;if(cols)arm.forEach((_,i)=>q.setColorAt(i,new T.Color(cols[Math.floor(rnd()*cols.length)])));root.add(q);return q};
const wm=()=>new T.MeshLambertMaterial({color:'#fff'});
const A={legs:inst(new T.BoxGeometry(.5,.7,.3).translate(0,.35,0),wm(),['#26324a','#3a3f4a','#1f2024','#4a3a2c']),body:inst(new RoundedBoxGeometry(.72,.85,.46,2,.14).translate(0,1.1,0),wm(),['#e10600','#ffffff','#e10600','#f2f2f2','#ffb400','#2f6fc4','#2fa85a','#ff5a4f']),head:inst(new RoundedBoxGeometry(.56,.56,.52,2,.18).translate(0,1.82,0),wm(),['#d99a6c','#f0bd94','#a86b42','#7a4a2c','#e4ab7e']),hair:inst(new RoundedBoxGeometry(.62,.28,.58,2,.11).translate(0,2.06,-.03),wm(),['#2a1a12','#111','#5a3517','#b9803a']),ph:inst(new T.BoxGeometry(.3,.5,.06).translate(.42,1.55,.42),new T.MeshBasicMaterial({color:'#dff3ff'}))};
A.hair.castShadow=A.ph.castShadow=false;
const cardT=new Tex(300,360,(g,w,h)=>{rr(g,0,0,w,h,30,'#fff');rr(g,16,16,w-32,210,20,'#a9dcf5');rr(g,16,176,w-32,50,[0,0,20,20],'#7fae45');rr(g,90,120,120,80,4,'#f0dcb4');g.fillStyle='#c4452a';g.beginPath();g.moveTo(70,124);g.lineTo(150,60);g.lineTo(230,124);g.fill();rr(g,136,155,28,45,3,'#8d4f22');txt(g,'SE VENDE',w/2,268,46,RED);rr(g,50,306,w-100,24,12,'#d5d7dc')});cardT.up(1);
const mkCard=()=>{const q=new T.Sprite(new T.SpriteMaterial({map:cardT.t,transparent:true}));q.scale.set(1.5,1.8,1);return q};
const fly=[];for(let i=0;i<46;i++){const q=mkCard();q.visible=false;root.add(q);fly.push(q)}
// S3 Pablo
const PB={shirt:'#ffb400',pants:'#23314d',hair:'#1c120c'};
const pab=add(pos(person(PB),0,0,4.9,.1),B(3),B(4)+.05,{d:4});
const h3=add(pos(casa(),-1.5,0,-1),B(3)+.1,B(4)+.05,{d:5});
const cloud=G(sph(1.5,'#fff',-2.2,0,0),sph(1.9,'#fff',0,-.2,.1),sph(1.5,'#fff',2.2,0,0),sph(1.3,'#fff',1.1,.1,1.2),sph(1.3,'#fff',-1.1,.1,1.2),sph(1.2,'#fff',3.4,-.1,0),sph(1.2,'#fff',-3.4,-.1,0));cloud.scale.set(1.05,.55,1.05);
const dm=mansion();dm.scale.setScalar(.78);dm.position.y=.62;const dream=add(pos(G(cloud,dm),1.2,7.6,-1.5,-.15),at(3,'quiere'),B(4)+.05,{f:1});
const dots=[[.6,3.6,4.2,.2],[.9,4.5,3.4,.3],[1.2,5.5,2.4,.42]].map(([x,y,z,r],i)=>add(sph(r,'#fff',x,y,z),at(3,'quiere')-.25+i*.1,B(4)+.05,{f:1}));
const bars=[0,1,2,3].map(i=>add(pos(box(.8,1+i*.85,.8,i==3?RED:'#ffffff',0,(1+i*.85)/2),2.6+i*1.05,0,3.2),at(3,'muy')+i*.12,at(3,'quiere'),{d:3}));
// S4
const site=(col,glyph,name)=>(g,w,h,st)=>{rr(g,0,0,w,h,60,'#f3f4f6');rr(g,0,0,w,190,[60,60,0,0],col);g.fillStyle='#fff';g.beginPath();g.arc(100,112,46,0,7);g.fill();g.fillStyle=col;if(glyph){g.beginPath();g.moveTo(68,112);g.lineTo(100,82);g.lineTo(132,112);g.fill();g.fillRect(78,110,44,30)}else{g.beginPath();g.arc(100,112,24,0,7);g.fill()}rr(g,170,90,310,44,22,'rgba(255,255,255,.55)');
 rr(g,36,230,w-72,520,34,'#fff');g.drawImage(cardT.c,16,16,268,210,56,250,w-112,340);txt(g,'Casa de Pablo',60,632,42,'#17181c','left');rr(g,60,672,260,22,11,'#d5d7dc');rr(g,60,708,180,22,11,'#e3e5e9');
 rr(g,36,790,w-72,220,34,'#fff');txt(g,'0',w/2,862,110,'#9aa0aa');txt(g,'interesados',w/2,956,48,'#9aa0aa')};
const p1=add(pos(phoneB(site('#1877e0',0),6.6),-2.15,0,0,.16),at(4,'azul')-.75,B(5)+.05,{d:4});const p2=add(pos(phoneB(site('#f5c400',1),6.6),2.15,0,-.3,-.16),at(4,'amarillo')-.75,B(5)+.05,{d:4});p1.userData.tx.up(1);p2.userData.tx.up(1);
const pab4=add(pos(person(PB),0,0,4,0),B(4),B(5)+.05,{d:3});
const cal4=add(pos(mkCal(),0,8.6,1.4,0),at(4,'pasan')-.1,at(4,'nadie')+.05,{f:1});cal4.scale.setScalar(.8);items[items.length-1].s=.95;
// S5 telefono feed
const feed=(g,w,h,t)=>{rr(g,0,0,w,h,60,'#e9ebef');g.save();g.beginPath();g.roundRect(0,0,w,h,60);g.clip();
 const sc=t.sc;const cols=['#9ccfe8','#c9b6e6','#f0c79a','#a9d8a2'];for(let i=0;i<5;i++){const y=130+i*760-sc;if(y>h||y<-760)continue;rr(g,24,y,w-48,730,30,'#fff');g.fillStyle='#c9ccd3';g.beginPath();g.arc(84,y+62,34,0,7);g.fill();rr(g,136,y+36,220,22,11,'#c9ccd3');rr(g,136,y+72,140,18,9,'#dfe1e6');
  if(i<4){rr(g,24,y+120,w-48,480,0,cols[i]);g.fillStyle='rgba(255,255,255,.6)';g.beginPath();g.arc(w/2,y+350,90,0,7);g.fill()}
  else{const q=g.createLinearGradient(0,y+120,0,y+600);q.addColorStop(0,'#3a0605');q.addColorStop(1,'#a30a06');g.fillStyle=q;g.fillRect(24,y+120,w-48,480);rr(g,60,y+165,w-120,170,28,'#fff');g.drawImage(img.logo,84,y+176,w-168,(w-168)/3);g.fillStyle='#fff';g.beginPath();g.arc(w/2,y+470,72*(1+.08*Math.sin(t.t*9)),0,7);g.fill();g.fillStyle=RED;g.beginPath();g.moveTo(w/2-22,y+434);g.lineTo(w/2+42,y+470);g.lineTo(w/2-22,y+506);g.fill()}
  rr(g,60,y+632,120,30,15,'#dfe1e6');rr(g,220,y+632,120,30,15,'#dfe1e6')}
 rr(g,0,0,w,110,0,'#fff');rr(g,40,40,250,36,18,'#c9ccd3');g.fillStyle='#c9ccd3';g.beginPath();g.arc(w-70,58,26,0,7);g.fill();
 if(t.pub>0){g.fillStyle='#fff';g.globalAlpha=Math.min(1,t.pub*3);g.fillRect(0,0,w,h);rr(g,0,0,w,170,0,RED);txt(g,'Sumiago Marketplace',w/2,104,42);rr(g,40,210,w-80,560,34,'#f3f4f6');g.drawImage(cardT.c,16,16,268,210,60,230,w-120,360);txt(g,'Casa de Pablo',64,650,46,'#17181c','left');rr(g,64,690,250,24,12,'#d5d7dc');const k=t.ok;rr(g,40,820,w-80,140,40,k?'#0f9d4a':RED);txt(g,k?'¡PUBLICADA!':'PUBLICAR',w/2,894,62);g.globalAlpha=1}
 g.restore()};
const p5=add(pos(phoneB(feed,8.6),0,0,-.6,-.05),B(5),B(6)+.05,{d:5});const pab5=add(pos(person(PB),2.75,0,3.3,-2.6),B(5)+.1,B(6)+.05,{d:3});
const moon=add(pos(G(sph(.9,m('#fff6d8','#b9a670'))),-4.6,8.3,-6),B(5)+.1,B(6)+.05,{f:1});
// S6 panel dropshipping
const panT=new Tex(900,900,(g,w,h,on,pc)=>{rr(g,0,0,w,h,70,'#fff');txt(g,'Dropshipping',60,120,76,'#17181c','left');rr(g,w-240,64,180,104,52,on>.5?RED:'#c3c7cf');g.fillStyle='#fff';g.beginPath();g.arc(lerp(w-188,w-112,on),116,42,0,7);g.fill();
 txt(g,'Comisión para quien te ayude',60,212,41,'#7b818c','left');g.globalAlpha=.25+.75*on;txt(g,pc.toFixed(0)+'%',w/2,450,320,RED);rr(g,90,690,w-180,32,16,'#e3e5e9');const x=lerp(90,w-90,(pc-3)/7);rr(g,90,690,Math.max(32,x-90),32,16,RED);g.fillStyle='#fff';g.strokeStyle=RED;g.lineWidth=14;g.beginPath();g.arc(x,706,40,0,7);g.fill();g.stroke();txt(g,'3%',100,800,54,'#7b818c');txt(g,'10%',w-110,800,54,'#7b818c');g.globalAlpha=1});
const pan=add(pos(G(rbox(6.4,6.4,.5,.24,'#d0d3da',0,3.5),plane(6.3,6.3,panT,0,3.5,.27)),0,0,-.6,0),B(6),B(7)+.05,{d:5});const pab6=add(pos(person(PB),-2.7,0,3.4,.5),B(6)+.1,B(7)+.05,{d:3});const hel6=[0,1].map(i=>add(pos(person({shirt:['#2f6fc4','#e10600'][i],hair:['#5a3517','#111'][i],skin:['#f0bd94','#a86b42'][i]}),1.7+i*1.5,0,3.7-i*.6,-.4),at(6,'quien')+i*.18,B(7)+.05,{d:4}));
const coins=[];for(let i=0;i<34;i++){const c=coin();c.visible=false;root.add(c);coins.push({c,x:(rnd()-.5)*10,z:1.4+rnd()*4,d:rnd()*1.9,r:rnd()*6})}
// S7 red
const h7=casa();h7.scale.setScalar(.8);add(h7,B(7),B(8)+.05,{d:4});items[items.length-1].s=.8;
const NN=12,ring=[];const sh=['#e10600','#fff','#ffb400','#2f6fc4','#2fa85a','#ff5a4f'];for(let i=0;i<NN;i++){const a=i/NN*6.283+1.3,r=8.2;const q=person({shirt:sh[i%6],hair:['#111','#5a3517','#2a1a12','#b9803a'][i%4],skin:['#d99a6c','#f0bd94','#7a4a2c'][i%3]});const x=Math.cos(a)*r,z=Math.sin(a)*r;const e=G(cyl(1.05,1.15,.4,'#fff',0,.2),q);q.position.y=.4;q.rotation.y=-a+Math.PI/2;add(pos(e,x,0,z),B(7)+.1+i*.05,B(8)+.05,{d:3});ring.push({x,z,q})}
const arcs=[];const mkArc=(a,b,t0,h=4)=>{const c=new T.QuadraticBezierCurve3(new T.Vector3(...a),new T.Vector3((a[0]+b[0])/2,Math.max(a[1],b[1])+h,(a[2]+b[2])/2),new T.Vector3(...b));const o=new T.Mesh(new T.TubeGeometry(c,24,.07,6),new T.MeshBasicMaterial({color:'#ff3b30'}));const n=o.geometry.index.count;const s=mkCard();s.scale.set(1.3,1.56,1);root.add(o,s);arcs.push({c,o,n,s,t0})};
ring.forEach((r,i)=>mkArc([0,3.4,0],[r.x,2.4,r.z],at(7,'comparten')+i*.07));ring.forEach((r,i)=>{const n=ring[(i+1)%NN];mkArc([r.x,2.4,r.z],[n.x,2.4,n.z],at(7,'celular')-.1+i*.07,1.6)});
// S8
const h8=add(pos(casa(),0,0,-.8),B(8),at(8,'estrena')-.1,{d:3});const sg8=add(pos(signB(),-2.7,0,4.4,.15),B(8)+.1,at(8,'estrena')-.1,{d:3});const cal8=add(pos(mkCal(),2.7,6.6,1.6,-.15),at(8,'en')-.15,at(8,'pablo')+.1,{f:1});
const man=add(pos(mansion(),0,0,-1.2),at(8,'estrena')-.05,B(9)+.05,{d:7});const pab8=add(pos(person({...PB,phone:false}),1.6,0,5,-.1),B(8)+.1,B(9)+.05,{d:3});
const conf=[];const cg=new T.PlaneGeometry(.26,.4);const cm=['#e10600','#ffc02e','#fff','#2fa85a','#38a6f0'].map(c=>new T.MeshBasicMaterial({color:c,side:2}));for(let i=0;i<130;i++){const q=new T.Mesh(cg,cm[i%5]);q.visible=false;root.add(q);conf.push({q,x:(rnd()-.5)*11,z:(rnd()-.5)*10+1,v:7+rnd()*8,r:rnd()*9,d:rnd()*.35})}
// S9
const com=(g,w,h,o)=>{rr(g,0,0,w,h,60,'#fff');g.save();g.beginPath();g.roundRect(0,0,w,h,60);g.clip();
 if(o.m===0){const q=g.createLinearGradient(0,0,0,560);q.addColorStop(0,'#3a0605');q.addColorStop(1,'#c40a05');g.fillStyle=q;g.fillRect(0,0,w,500);g.drawImage(cardT.c,170,120,200,240);txt(g,'Comentarios',44,570,46,'#17181c','left');for(let i=0;i<2;i++){g.fillStyle='#d5d7dc';g.beginPath();g.arc(76,660+i*110,34,0,7);g.fill();rr(g,130,640+i*110,300-i*70,40,20,'#eceef1')}
  rr(g,30,890,w-60,120,60,'#f0f1f4');g.lineWidth=6;g.strokeStyle=RED;g.stroke();txt(g,o.s,70,952,60,RED,'left')}
 else{rr(g,0,0,w,300,0,RED);g.fillStyle='#fff';g.beginPath();g.arc(w/2,300,112,0,7);g.fill();g.drawImage(img.masc,190,20,820,820,w/2-96,206,192,192);txt(g,'@sumiagolatam',w/2,466,50,'#17181c');const k=1+.05*Math.sin(o.t*11);g.save();g.translate(w/2,590);g.scale(k,k);rr(g,-220,-52,440,104,52,RED);txt(g,'sumiago.com',0,4,54);g.restore();
  rr(g,40,700,w-80,300,34,'#f3f4f6');txt(g,'Publica tu',w/2,775,50,'#17181c');txt(g,'inmueble',w/2,835,50,'#17181c');if(o.g){const z=back(cl(o.g));g.save();g.translate(w/2,926);g.scale(z,z);rr(g,-170,-46,340,92,26,'#0f9d4a');txt(g,'GRATIS',0,4,68);g.restore()}}
 g.restore()};
const p9=add(pos(phoneB(com,9),0,0,-.4,0),B(9),B(10)+.05,{d:5});const m9=(tx=>{const q=new T.Sprite(new T.SpriteMaterial({map:tx,transparent:true}));q.center.set(.5,0);return q});
const mini=add(pos(casa(),-4.4,0,-3.4,.3),at(9,'inmueble')-.5,B(10)+.05,{d:5});mini.scale.setScalar(.55);items[items.length-1].s=.55;const mini2=add(pos(apto(),4.4,0,-3.4,-.3),at(9,'inmueble')-.3,B(10)+.05,{d:5});mini2.scale.setScalar(.55);items[items.length-1].s=.55;
let masc9,masc10;
// S10
const E10=TOT+9;const ca=add(pos(car(),0,0,4,-.35),at(10,'carro')-.2,E10,{d:7}),mo=add(pos(moto(),-2.6,0,.4,-.5),at(10,'moto')-.2,E10,{d:7}),ne=add(pos(nevera(),2.4,0,-.4,-.25),at(10,'nevera')-.2,E10,{d:7});
const heartS=new T.Shape();heartS.moveTo(0,-1);heartS.bezierCurveTo(-1.9,.3,-1.1,1.5,0,.65);heartS.bezierCurveTo(1.1,1.5,1.9,.3,0,-1);const hgeo=new T.ExtrudeGeometry(heartS,{depth:.35,bevelSize:.12,bevelThickness:.12,bevelSegments:3});hgeo.center();const hm=m('#ff1f1a','#5a0000');
const heart=add(pos(G(new T.Mesh(hgeo,hm)),0,7.8,1),at(10,'dale')-.1,E10,{f:1});heart.scale.setScalar(1.5);items[items.length-1].s=1.5;
const hs=[];for(let i=0;i<30;i++){const q=new T.Mesh(hgeo,hm);q.visible=false;root.add(q);hs.push({q,x:(rnd()-.5)*9,z:(rnd()-.5)*4+2,d:rnd()*.9,v:4+rnd()*3,s:.2+rnd()*.25})}
// ---- camara: [t, az, el, dist, x,y,z]
const K=[[0,.75,.42,27,.2,2.2,1.5],[.7,.45,.44,38,.5,2.8,1],[at(0,'quizas')-.1,.3,.4,37,.5,3,1],[at(0,'es',1)-.15,.12,.36,35,.5,3,1.4],[at(0,'vendiendo'),.35,.26,13,2.5,1.5,4.9],[L[0].e+.05,.45,.24,12,2.5,1.5,4.9],
[at(1,'casa')+.35,.55,.5,38,0,2.6,0],[at(1,'granja')+.5,-.5,.46,40,0,3,0],[at(1,'llegas'),-.2,.62,27,0,.8,.3],[L[1].e,.05,.7,44,0,.6,0],
[at(2,'imagina'),.25,.42,44,0,2.4,1],[at(2,'personas'),.45,.55,72,0,1,0],[at(2,'tiempo'),.85,.62,100,0,0,0],[at(2,'quedate'),.95,.6,98,0,0,0],[L[2].e+.05,1.15,.5,82,0,1,0],
[at(3,'pablo')-.1,.12,.2,16,0,1.7,4.9],[at(3,'trabajo'),.2,.28,24,.9,2.2,3.5],[at(3,'mudarse'),-.12,.24,44,.3,5,0],[L[3].e,-.28,.26,41,.4,5.2,0],
[at(4,'casa'),-.3,.24,32,-1,3.4,0],[at(4,'azul')+.3,-.18,.2,29,-1.2,3.5,0],[at(4,'amarillo')+.3,.2,.2,31,.9,3.5,0],[at(4,'dos'),.05,.24,43,0,4.6,0],[at(4,'nadie'),-.05,.2,30,0,3,2],[L[4].e,-.1,.17,22,0,2,3.4],
[at(5,'noche')+.3,.3,.22,45,0,4.6,0],[at(5,'video'),.1,.16,36,0,4.5,0],[at(5,'este')+.3,.02,.12,25,0,4.4,0],[at(5,'publica'),-.1,.15,34,0,4.4,0],[L[5].e,-.25,.2,38,0,4.4,0],
[at(6,'truco'),-.35,.24,41,0,3.6,0],[at(6,'dropshipping'),-.05,.14,33,0,3.7,0],[at(6,'diez')+.3,.05,.14,34,0,3.6,0],[L[6].e,.3,.26,42,.2,3.2,.6],
[at(7,'todos')+.2,.3,.5,64,0,1.8,0],[at(7,'redes')+.3,.75,.62,72,0,1.2,0],[at(7,'celular')-.1,1.25,.5,66,0,1.4,0],[L[7].e,1.7,.42,62,0,1.6,0],
[at(8,'resultado')+.1,.5,.3,36,0,3,.5],[at(8,'mes'),.25,.26,35,.2,3.6,.8],[at(8,'vendida')+.1,.02,.2,25,-.8,2.4,2.5],[at(8,'pablo'),.1,.24,34,0,3,1],[at(8,'casa'),-.35,.36,42,0,2.7,0],[L[8].e+.05,-.5,.34,40,0,2.7,0],
[at(9,'inmueble'),.25,.26,46,0,4.6,0],[at(9,'comenta')+.2,.06,.14,35,0,4.3,0],[at(9,'informacion'),0,.12,33,0,4.2,0],[at(9,'enlace'),-.08,.14,35,0,4.7,0],[L[9].e,-.16,.14,33,0,4.7,0],
[at(10,'carro')+.1,.4,.3,25,0,1.6,3],[at(10,'nevera')+.3,-.1,.3,29,0,1.9,1],[at(10,'video')+.2,-.3,.28,33,0,2.8,1],[at(10,'like'),0,.24,42,0,4.6,1],[TOT+.1,.12,.24,44,0,4.6,1]];
function camAt(t){let i=0;while(i<K.length-2&&K[i+1][0]<=t)i++;const a=K[i],b=K[i+1],u=io(cl((t-a[0])/(b[0]-a[0])));const v=a.map((x,j)=>lerp(x,b[j],u));let[,az,el,d,x,y,z]=v;d*=PC?.7:1.06;az+=.02*Math.sin(t*.9);
 cam.position.set(x+Math.sin(az)*Math.cos(el)*d,y+Math.sin(el)*d,z+Math.cos(az)*Math.cos(el)*d);cam.lookAt(x,y,z);const gw=W*GS,gh=H*GS;cam.setViewOffset(gw,gh,PC?-gw*.17:0,PC?0:-gh*.085,gw,gh)}
// ---- etiquetas
const LB=[[.15,at(0,'quizas')-.1,'¿MESES EN VENTA?'],[at(0,'no')-.05,at(0,'es',1)-.1,'NO ES EL PRECIO'],[at(0,'estas'),L[0].e+.1,'ESTÁS VENDIENDO SOLO'],
[at(1,'casa'),at(1,'apartamento')-.12,'CASA'],[at(1,'apartamento')-.1,at(1,'terreno')-.12,'APARTAMENTO'],[at(1,'terreno')-.1,at(1,'finca')-.12,'TERRENO'],[at(1,'finca')-.1,at(1,'penthouse')-.12,'FINCA'],[at(1,'penthouse')-.1,at(1,'granja')-.12,'PENTHOUSE'],[at(1,'granja')-.1,at(1,'tu')-.1,'GRANJA'],[at(1,'llegas'),L[1].e+.1,'SOLO TUS CONTACTOS'],
[at(2,'ejercito'),at(2,'quedate')-.15,'UN EJÉRCITO VENDIENDO'],[at(2,'quedate'),L[2].e+.1,'QUÉDATE HASTA EL FINAL'],
[at(3,'pablo'),at(3,'quiere')-.1,'ÉL ES PABLO'],[at(3,'quiere'),L[3].e+.1,'SU META: UNA ZONA MEJOR'],
[at(4,'casa'),at(4,'pasan')-.1,'DOS PÁGINAS, NADIE AYUDA'],[at(4,'pasan'),L[4].e+.1,'2 MESES: 0 INTERESADOS'],
[at(5,'noche'),at(5,'entonces')-.1,'UNA NOCHE…'],[at(5,'publica'),L[5].e+.1,'PUBLICA EN SUMIAGO'],
[at(6,'aqui'),at(6,'activa')-.1,'EL TRUCO'],[at(6,'activa'),at(6,'quien')-.1,'TÚ ELIGES: 3% A 10%'],[at(6,'quien'),L[6].e+.1,'TE AYUDAN A VENDER'],
[at(7,'todos'),at(7,'la')-.1,'TODOS QUIEREN VENDERLA'],[at(7,'comparten'),at(7,'grupos')-.15,'EN SUS REDES'],[at(7,'grupos'),at(7,'celular')-.15,'GRUPOS DE COMPRA Y VENTA'],[at(7,'celular'),L[7].e+.1,'DE CELULAR EN CELULAR'],
[at(8,'menos'),at(8,'vendida')-.1,'MENOS DE 1 MES'],[at(8,'vendida'),at(8,'pablo')+.1,'¡VENDIDA!'],[at(8,'estrena'),L[8].e+.1,'CASA NUEVA'],
[at(9,'vendes'),at(9,'comenta')-.1,'¿VENDES O BUSCAS?'],[at(9,'comenta'),at(9,'entra')-.15,'COMENTA: SUMIAGO'],[at(9,'entra'),at(9,'publica')-.1,'ENLACE EN MI PERFIL'],[at(9,'publica'),L[9].e+.1,'PUBLICA GRATIS'],
[at(10,'carro')-.05,at(10,'mandale')-.1,'TAMBIÉN SE VENDE AQUÍ'],[at(10,'mandale'),at(10,'si')-.1,'ENVÍASELO A ESE AMIGO'],[at(10,'gusto'),TOT+1,'DALE LIKE']];
const KEY=new Set(['meses','precio','solo','casa','apartamento','terreno','finca','penthouse','granja','contactos','ejercito','compartiendo','quedate','gratis','pablo','mejor','azul','amarillo','nadie','facebook','video','sumiago','truco','dropshipping','tres','diez','ciento','todos','redes','grupos','celular','menos','mes','vendida','nueva','comenta','enlace','perfil','carro','moto','nevera','mandale','like']);
// trozos de subtitulo
const CH=[];L.forEach((l,li)=>{let c=[];const push=()=>{if(c.length){CH.push({w:c,l:li});c=[]}};l.w.forEach(w=>{const n=[...c,w].map(x=>x.t).join(' ').length;if(c.length&&n>(PC?20:22))push();c.push(w);if(/[.?!]$/.test(w.t)||/[,:]$/.test(w.t)&&c.map(x=>x.t).join(' ').length>8)push()});push()});
CH.forEach((c,i)=>{c.a=c.w[0].s-.06;c.b=CH[i+1]?Math.min(CH[i+1].w[0].s-.06,(CH[i+1].l!==c.l?L[c.l].e+.12:99)):L[c.l].e+.6});
const O=document.createElement('canvas');O.width=W;O.height=H;document.body.appendChild(O);const g=O.getContext('2d');
const BG=[[-9,'#c9f3ff','#2ba8f5'],[at(0,'estas')-.1,'#b9a8ff','#5a3fe0'],[at(1,'casa')-.1,'#ffe9a6','#ff9f1c'],[at(1,'apartamento')-.12,'#b5efff','#1f9dff'],[at(1,'terreno')-.12,'#ffd9b8','#ff7a45'],[at(1,'finca')-.12,'#ffd3e6','#ff5c9d'],[at(1,'penthouse')-.12,'#dcc9ff','#7d4dff'],[at(1,'granja')-.12,'#b5fff3','#0fb8ad'],[at(1,'llegas')-.1,'#d5ddff','#6b82f7'],
[B(2),'#fff6bd','#ffc400'],[at(2,'quedate')-.1,'#ffe0b0','#ff8f1f'],[B(3),'#c4f5ff','#1cb4e8'],[at(3,'quiere')-.1,'#ffd6ec','#f76bb0'],[B(4),'#ffdfc4','#ff8352'],[at(4,'pasan')-.1,'#c7d3f5','#6680d1'],[B(5),'#9b8cff','#3b2bc2'],[at(5,'entonces')-.1,'#8fd0ff','#2f62e0'],[B(6),'#ffc9e4','#ff4f9f'],[at(6,'quien')-.1,'#d9c6ff','#8a55f7'],
[B(7),'#bff7ff','#05aed0'],[at(7,'celular')-.1,'#fff0ad','#ffb81f'],[B(8),'#ffd9c2','#ff7f50'],[at(8,'vendida')-.1,'#fff3b0','#ffc21a'],[at(8,'estrena')-.1,'#bfefff','#2f9bff'],[B(9),'#e2d0ff','#8b5cf6'],[at(9,'entra')-.1,'#b8fff0','#12bfae'],[B(10),'#ffeab0','#ffa42e'],[at(10,'mandale')-.1,'#c2f0ff','#2aa8f2'],[at(10,'si')-.1,'#ffd6e4','#ff6a9c']];
const bx=W*(PC?.67:.5),by=H*(PC?.5:.58),BR=Math.hypot(W,H);
const paint=(b,t)=>{const r=g.createRadialGradient(bx,by,40,bx,by,H*(PC?1.05:.66));r.addColorStop(0,b[1]);r.addColorStop(1,b[2]);g.fillStyle=r;g.fillRect(0,0,W,H);
 g.save();g.translate(bx,by);g.rotate(t*.12);g.fillStyle='rgba(255,255,255,.10)';for(let i=0;i<12;i++){g.rotate(Math.PI/6);g.beginPath();g.moveTo(0,0);g.lineTo(BR,-BR*.13);g.lineTo(BR,BR*.13);g.fill()}g.restore();
 g.fillStyle='rgba(255,255,255,.16)';for(let i=0;i<9;i++){const x=(i*.137+.06)*W*1.0,y=H*(1-((i*.31+t*(.03+.008*(i%4)))%1.2))+40;g.beginPath();g.arc(x,y,22+(i%4)*20,0,7);g.fill()}};
function bg(t){let i=BG.length-1;while(BG[i][0]>t)i--;const k=(t-BG[i][0])/.38;if(k<1&&i>0){paint(BG[i-1],t);g.save();g.beginPath();g.arc(bx,by,BR*io(cl(k)),0,7);g.clip();paint(BG[i],t);g.restore()}else paint(BG[i],t)}
function sub(t){const cx=PC?W*.245:W/2,cy=PC?H*.42:H*.165;const c=CH.find(c=>t>=c.a&&t<c.b);const fs=PC?62:68;
 if(c){g.font=F(fs);const sp=g.measureText(' ').width*1.2;let ws=c.w.map(w=>g.measureText(w.t).width),tw=ws.reduce((a,b)=>a+b,0)+sp*(ws.length-1);const mx=PC?W*.44:W*.86;const k=Math.min(1,mx/tw);const e=back(p(t,c.a,.16));g.save();g.translate(cx,cy);g.scale(k*lerp(.8,1,e),k*lerp(.8,1,e));g.globalAlpha=p(t,c.a,.08);
  rr(g,-tw/2-34,-fs*.78,tw+68,fs*1.56,24,'rgba(18,14,24,.9)');let x=-tw/2;c.w.forEach((w,i)=>{const on=p(t,w.s-.05,.12);const key=KEY.has(nz(w.t));g.save();g.translate(x+ws[i]/2,3+(1-on)*14);const cur=t>=w.s-.05&&t<(c.w[i+1]?c.w[i+1].s-.05:c.b);const z=cur?1+.05*Math.sin(Math.PI*p(t,w.s-.05,.22)):1;g.scale(z,z);g.globalAlpha=.22+.78*on;txt(g,w.t,0,0,fs,key&&on>0?'#ff5247':'#fff');g.restore();x+=ws[i]+sp});g.restore()}
 const l=LB.find(l=>t>=l[0]&&t<l[1]);if(l){const f=PC?50:52,a=out(p(t,l[0],.25)),z=1-p(t,l[1]-.1,.1);g.save();g.globalAlpha=a*z;g.font=F(f);const w=g.measureText(l[2]).width;const y=cy+(PC?118:122);rr(g,cx-w/2-30,y-f*.82,w+60,f*1.6,16,RED);g.beginPath();g.rect(cx-w/2-30,y-f*.82,(w+60)*a,f*1.6);g.clip();txt(g,l[2],cx,y+3,f,'#fff');g.restore()}
}
const v3=new T.Vector3();const proj=(x,y,z)=>{v3.set(x,y,z).project(cam);return[(v3.x+1)/2*W,(1-v3.y)/2*H]};
const HOP=(t,f=7,h=.5)=>Math.abs(Math.sin(t*f))*h;
const mt=new T.Matrix4(),qt=new T.Quaternion(),e3=new T.Euler(),sc=new T.Vector3(),ps=new T.Vector3();
function frame(t){
 for(const it of items){const i=it.a<-1?1:p(t,it.a,it.d>=4||it.f?.42:.34),o=p(t,it.b-.2,.2);it.o.visible=t>=it.a&&t<it.b&&i>0;if(!it.o.visible)continue;const s=it.s*(it.a<-1?1:Math.max(.01,back(i)))*Math.max(.01,1-io(o));it.o.scale.setScalar(s);it.o.position.y=it.y+(it.d?it.d*Math.pow(1-out(i),1.4):0)+(it.f?.18*Math.sin(t*2.2+it.o.position.x):0)}
 const crowd=(t>=B(2)-.05&&t<B(3))||(t>=B(7)&&t<B(8));slab.visible=!crowd;disc.visible=crowd;disc.scale.setScalar(t<B(3)?lerp(.5,1,out(p(t,B(2)-.05,.8))):.46*lerp(.8,1,out(p(t,B(7),.4))));
 setSh(t>=B(2)&&t<B(3)?25:14);
 // luz
 const alone=io(p(t,at(0,'estas'),.4))*(1-io(p(t,L[0].e,.25)));const sad=io(p(t,at(4,'nadie')-.2,.4))*(1-io(p(t,L[4].e,.2)));const night=io(p(t,B(5),.3))*(1-io(p(t,B(6)-.1,.3)));const dk=Math.max(alone,sad*.8);
 hemi.intensity=lerp(1.75,.55,dk)*lerp(1,.6,night);sun.intensity=lerp(2.5,.4,dk)*lerp(1,.4,night);sun.color.set(night>.5?'#bcd0ff':'#fff3e2');hemi.color.set(night>.5?'#c7d3ff':'#ffffff');
 const sp=alone>0?[2.5,4.9]:[0,4];spot.position.set(sp[0]+1.5,14,sp[1]+3);spot.target.position.set(sp[0],0,sp[1]);spot.intensity=5*dk;
 // S0
 if(t<B(1)+1){const n=1+Math.floor(cl((t-.25)/1.5)*4.99);calT.up('m'+n,'MES',''+n);const fr=(cl((t-.25)/1.5)*4.99)%1;cal.rotation.x=t<1.75?-.35*Math.pow(1-fr,3):0;tagT.up(Math.round(p(t,at(0,'precio')-.05,.4)*12),p(t,at(0,'precio')-.05,.4))}
 if(PC&&alone>.02)sg.visible=false;
 const u=own.userData;own.position.x=2.5;own.position.z=4.9;own.rotation.y=.35;u.head.rotation.set(0,.5*Math.sin(t*2.4)*(1-alone),0);u.la.rotation.z=-.1;u.ra.rotation.z=.1;if(alone>0||t>at(0,'estas')){u.head.rotation.x=.24*alone;u.la.rotation.z=-.1;u.mouth.scale.x=.7}
 if(t>L[0].e){const k=io(p(t,at(1,'granja')+.35,.55));own.position.x=lerp(5.7,0,k);own.position.z=lerp(5.2,0,k);if(t<at(1,'granja')){own.position.x=5.7;own.position.z=5.2}u.ra.rotation.z=1.9+.4*Math.sin(t*14)*(t<at(1,'tu')?1:0);if(t>at(1,'llegas'))u.ra.rotation.z=.15;own.rotation.y=t>at(1,'tu')?0:-.4;own.position.y=t>at(1,'tu')?0:HOP(t,8,.2)}
 {const k=p(t,at(1,'llegas')-.05,.5);const on=k>0&&t<B(2);reach.visible=reachF.visible=on;const r=on?3*back(k)*(1+.03*Math.sin(t*9)):1;reach.scale.setScalar(Math.max(.01,r));reachF.scale.setScalar(Math.max(.01,r))}
 // S2
 const s2=t>=B(2)&&t<B(3);for(const k in A)A[k].visible=s2;if(s2){const t0=at(2,'ejercito')-.35,tc=at(2,'compartiendo'),o=1-io(p(t,B(3)-.2,.2));arm.forEach((a,i)=>{const s=Math.max(.0001,back(p(t,t0+(a.r-7)*.085+a.j*.18,.32)))*o*1.12;const hop=t>tc?Math.max(0,Math.sin((t*7)-a.r*.55+a.j))*.55:0;ps.set(a.x,hop,a.z);e3.set(0,Math.atan2(-a.x,-a.z)+(a.j-.5)*.5,0);qt.setFromEuler(e3);sc.setScalar(s);mt.compose(ps,qt,sc);for(const k in A)if(k!=='ph')A[k].setMatrixAt(i,mt);sc.setScalar(t>tc-.2+(a.r-7)*.03?s*1.15:.0001);mt.compose(ps,qt,sc);A.ph.setMatrixAt(i,mt)});for(const k in A)A[k].instanceMatrix.needsUpdate=true}
 fly.forEach((q,i)=>{const a=arm[(i*37)%N];const d=at(2,'compartiendo')+(i%12)*.13;const k=((t-d)/1.5);q.visible=s2&&k>0&&t<B(3)-.15;if(q.visible){const f=k%1;q.position.set(lerp(0,a.x,out(f)),3+Math.sin(f*3.14)*8,lerp(0,a.z,out(f)));const z=Math.sin(Math.min(1,f*1.05)*3.14)*2.3;q.scale.set(z,z*1.2,1)}});
 // S3
 {const w=pab.userData;const up=p(t,at(3,'bien'),.3)*(1-p(t,at(3,'quiere')+.2,.3));w.la.rotation.z=-.1-2.6*up;w.ra.rotation.z=.1+2.6*up;pab.position.y+=HOP(t,9,.35)*up;w.head.rotation.x=-.4*p(t,at(3,'quiere'),.3);if(t<at(3,'le'))w.ra.rotation.z=2.3+.5*Math.sin(t*13);w.ph.visible=false}
 // S4
 {const w=pab4.userData;const k=p(t,at(4,'pasan'),.6);w.head.rotation.x=lerp(-.25,.5,k);w.head.rotation.y=(1-k)*(t<at(4,'amarillo')-.6?-.7:.7);pab4.rotation.y=lerp(2.9,0,io(p(t,at(4,'pasan')-.2,.5)));w.ra.rotation.x=-1.2*(1-k);if(t>B(4)&&t<B(5)+.1){const d=1+Math.round(59*p(t,at(4,'pasan'),1.15));calT.up('d'+d,'DÍA',''+d)}}
 // S5
 if(t>B(5)-.05&&t<B(6)+.1){const a=at(5,'bajando')-.1,b=at(5,'video')+.05;let x=cl((t-a)/(b-a))*4,f=Math.floor(x);const s=(Math.min(4,f+io(cl((x-f)*1.6))))*760;const pb=p(t,at(5,'entonces')+.05,.5);const st={sc:s,t,pub:pb,ok:t>at(5,'publica')+.45};p5.userData.tx.up(t,st);const w=pab5.userData;w.ra.rotation.x=-1.9+.5*Math.sin(t*11)*(t<b?1:0);if(st.ok){w.la.rotation.x=w.ra.rotation.x=-2.7;pab5.position.y+=HOP(t,9,.4)}else w.la.rotation.x=0;w.ph.visible=false}
 // S6
 if(t>B(6)-.05&&t<B(7)+.1){const on=io(p(t,at(6,'activa')+.12,.22)),pc=lerp(3,10,io(p(t,at(6,'tres')+.1,.75)));panT.up(on.toFixed(2)+pc.toFixed(2),on,pc);const w=pab6.userData;w.ph.visible=false;w.ra.rotation.z=2.2+.25*Math.sin(t*8);hel6.forEach((h,i)=>{h.position.y+=HOP(t+i*.2,8,.45);h.userData.ra.rotation.z=2.5})}
 coins.forEach(c=>{const a=at(6,'diez')+c.d,k=t-a;c.c.visible=k>0&&t<B(7)-.05;if(c.c.visible){c.c.position.set(c.x,Math.max(.12,11-13*k*k*.6-k*2),c.z);c.c.rotation.set(c.c.position.y>.13?c.r+t*7:0,t*3+c.r,0)}});
 // S7
 arcs.forEach((a,i)=>{const k=p(t,a.t0,.5);a.o.visible=k>0&&t<B(8)-.05&&(i<NN?t<at(7,'celular')+.1:true);a.o.geometry.setDrawRange(0,Math.floor(a.n/36*io(k))*36);const f=(t-a.t0)/.8;a.s.visible=a.o.visible;if(a.o.visible){a.s.position.copy(a.c.getPoint(f<1?io(cl(f)):(f%1)));a.s.position.y+=.5}});ring.forEach((r,i)=>{const w=r.q.userData;const h=t>at(7,'comparten')+i*.07+.4;r.q.position.y=.4+(h?HOP(t+i*.3,7,.4):0);w.ra.rotation.x=h?-1.5:-.6});
 // S8
 if(t>B(8)-.05&&t<B(9)){const d=Math.round(lerp(1,27,p(t,at(8,'en'),.75)));calT.up('e'+d,'DÍA',''+d);const s=p(t,at(8,'vendida')-.12,.35);sg8.userData.k.rotation.y=s*Math.PI*2;sg8.userData.tx.up(s>.4?'s':'v',s>.4);const w=pab8.userData,j=t>at(8,'vendida');w.la.rotation.z=j?-2.7:-.1;w.ra.rotation.z=j?2.7:.1;if(j)pab8.position.y+=HOP(t,8,.8)}
 conf.forEach(c=>{const k=t-at(8,'vendida')-c.d;c.q.visible=k>0&&k<2.6&&t<B(9);if(c.q.visible){c.q.position.set(c.x*(.3+out(cl(k/1.2))*.9),2+c.v*k*1.5-6.2*k*k,c.z+1);c.q.rotation.set(c.r+k*7,k*5,c.r)}});
 // S9
 if(t>B(9)-.05&&t<B(10)+.1){const n=Math.floor(p(t,at(9,'sumiago')-.2,.5)*7.01);const md=t>at(9,'entra')-.1?1:0;const o={m:md,t,s:'SUMIAGO'.slice(0,n)+(Math.floor(t*4)%2?'|':''),g:p(t,at(9,'gratis')-.25,.3)};p9.userData.tx.up(md?t:o.s,o);p9.rotation.y=Math.PI*2*io(p(t,at(9,'o',1)-.05,.45))}
 const spr=(q,a,b,h,x,z)=>{if(!q)return;q.visible=t>=a&&t<b;if(q.visible){const k=Math.max(.01,back(p(t,a,.35)));q.position.set(x,.02+HOP(t,5,.12),z);q.scale.set(h*k*(1199/1312)*(1+.02*Math.sin(t*10)),h*k,1)}};spr(masc9,at(9,'comenta')-.1,B(10),4.3,2.55,3.8);spr(masc10,at(10,'mandale')-.1,TOT+5,5,-3,5);
 hs.forEach(h=>{const k=t-at(10,'dale')-h.d;h.q.visible=k>0&&k<2;if(h.q.visible){h.q.position.set(h.x+Math.sin(k*4+h.d*9)*.4,1+h.v*k,h.z);h.q.scale.setScalar(h.s*Math.sin(cl(k/2)*3.14));h.q.rotation.y=k*3}});if(heart.visible)heart.scale.multiplyScalar(1+.12*Math.max(0,Math.sin(t*9)));
 camAt(t);R.render(S,cam);g.globalAlpha=1;bg(t);g.drawImage(gl,0,0,W,H);
 if(PC&&!window.NC){const lw=300;rr(g,W*.245-lw/2-30,H*.1,lw+60,136,30,'#fff');g.drawImage(img.logo,W*.245-lw/2,H*.1+18,lw,lw/3)}
 if(!window.NC&&t>B(3)&&t<L[8].e){{const x=PC?W*.245:W/2,y=PC?H*.93:H*.885;g.globalAlpha=.75;rr(g,x-175,y-28,350,54,27,'#0a0507');g.globalAlpha=.9;txt(g,'Historia de ejemplo',x,y+2,28,'#fff')};g.globalAlpha=1}
 if(!window.NC)sub(t);
 // cierre
 const c=out(p(t,at(10,'like')+.05,.4));if(c>0){const w=PC?760:840,h=PC?400:440,x=(PC?W*.67:W/2),y=lerp(H+300,PC?H*.8:H*.72,c);if(PC){const s=.72;g.save();g.translate(x,y);g.scale(s,s);g.translate(-x,-y);}rr(g,x-w/2,y-h/2,w,h,54,'#fff');g.drawImage(img.logo,x-300,y-h/2+30,600,200);rr(g,x-w/2+50,y+h/2-150,w-100,110,55,RED);txt(g,'Publica gratis: enlace en mi perfil',x,y+h/2-93,PC?37:41);if(PC)g.restore()}
 const f=1-p(t,0,.12);
}
window.ready=(async()=>{const ld=(k,s)=>new Promise(r=>{const i=new Image();i.onload=()=>{img[k]=i;r()};i.src=s});await Promise.all([ld('logo','logo-color.png'),ld('masc','mascota-pulgar.png'),document.fonts.load('40px P')]);
 // repintar texturas estaticas con la fuente cargada
 [cardT].forEach(x=>{x.k=null;x.up(1)});for(const q of[p1,p2]){q.userData.tx.k=null;q.userData.tx.up(1)}for(const q of[sg,sg2,sg8]){q.userData.tx.k=null;q.userData.tx.up('v',0)}
 const tx=new T.Texture(img.masc);tx.colorSpace=T.SRGBColorSpace;tx.needsUpdate=true;masc9=m9(tx);masc10=m9(tx);root.add(masc9,masc10);return true})();
window.shot=t=>{frame(t);return O.toDataURL('image/jpeg',.93)};
