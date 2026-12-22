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
function person({shirt='#e10600',pants='#26324a',skin='#d99a6c',hair='#2a1a12',tie,hat}={}){const g=new T.Group();
 const leg=s=>{const l=G(box(.22,.72,.26,pants,0,-.34),box(.24,.12,.38,'#fff',0,-.66,.05));l.position.set(.15*s,.72,0);return l};const ll=leg(-1),rl=leg(1);
 const body=G(rbox(.68,.8,.42,.14,shirt,0,1.08));if(tie)body.add(box(.12,.5,.04,tie,0,1.18,.215),box(.3,.2,.03,'#fff',0,1.4,.2));
 const head=G(rbox(.56,.56,.52,.18,skin,0,0),box(.07,.1,.03,'#1a1210',-.13,.02,.265),box(.07,.1,.03,'#1a1210',.13,.02,.265));
 if(hat)head.add(cyl(.52,.52,.06,'#f2e2a8',0,.2),cyl(.27,.31,.34,'#f2e2a8',0,.38),cyl(.315,.325,.09,'#e10600',0,.27));else head.add(rbox(.62,.26,.58,.11,hair,0,.24,-.03));
 head.position.y=1.8;const mouth=box(.2,.05,.03,'#7a2a20',0,-.14,.265);head.add(mouth);
 const arm=s=>{const a=G(rbox(.2,.62,.22,.08,shirt,0,-.24),sph(.12,skin,0,-.6));a.position.set(.44*s,1.38,0);return a};const la=arm(-1),ra=arm(1);
 g.add(ll,rl,body,head,la,ra);Object.assign(g.userData,{la,ra,ll,rl,head,body,mouth});g.scale.setScalar(1.75);return g}
function phoneB(draw,h=7){const w=h*.5;const tx=new Tex(540,1080,draw);const g=G(rbox(w,h,.35,.17,'#15161a',0,h/2),plane(w*.93,h*.955,tx,0,h/2,.185));g.userData.tx=tx;return g}
function coin(){const c=cyl(.42,.42,.1,m('#ffc02e','#4a2f00'));c.add(cyl(.3,.3,.13,m('#ffdc6b','#4a2f00')));c.children[0].castShadow=false;return c}
// ---- mundo
const PI=Math.PI,LP=2*PI/TOT; // LP: frecuencia base, todo lo que se ve en la union usa multiplos para que el bucle sea exacto
const root=new T.Group();S.add(root);const B=i=>i?L[i].s-.2:-9,E=TOT+9;
const items=[];const add=(o,a,b,o2={})=>{root.add(o);items.push({o,r:[[a,b]],s:o.scale.x,y:o.position.y,...o2});return o};
const noSh=o=>{o.traverse(q=>{if(q.isMesh)q.castShadow=false});return o};
const disc=noSh(G(cyl(9,9,.4,'#ffffff',0,-.21,0,64),cyl(9.2,8.9,.9,RED,0,-.85,0,64),cyl(7.4,7.4,.02,'#ffe3df',0,0,0,64)));root.add(disc);
const strip=noSh(G(box(48,.4,9,'#ffffff',0,-.21,0),box(48.3,.9,9.3,RED,0,-.86,0),box(48,.02,2.4,'#ffd2cc',0,0,1.9)));root.add(strip);
// puertas
const noT=new Tex(512,512,(g,w)=>{g.fillStyle='#fff';g.beginPath();g.arc(w/2,w/2,250,0,7);g.fill();g.lineWidth=34;g.strokeStyle=RED;g.beginPath();g.arc(w/2,w/2,222,0,7);g.stroke();txt(g,'NO',w/2,w/2+14,250,RED)});
const sgT=(s,c)=>{const t=new Tex(900,210,(g,w,h)=>{rr(g,0,0,w,h,46,c||'#17181c');rr(g,14,14,w-28,h-28,36,'#fff');txt(g,s,w/2,h/2+8,s.length>8?112:124,c||'#17181c')});t.up(1);return t};
const TXS=[];
function door(name,col,wall='#ffffff'){const w=3.5,h=6.3;const glow=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:'#ffd64a'}));glow.position.set(0,h/2,-.12);
 const dk=m(col),lt=new T.MeshLambertMaterial({color:new T.Color(col).lerp(new T.Color('#fff'),.22)});
 const leaf=G(box(w,h,.2,dk,w/2,h/2,0),box(1.2,2.2,.08,lt,.95,4.55,.11),box(1.2,2.2,.08,lt,2.55,4.55,.11),box(1.2,2.3,.08,lt,.95,1.6,.11),box(1.2,2.3,.08,lt,2.55,1.6,.11),sph(.17,m('#ffc02e','#4a2f00'),w-.35,3,.26));leaf.position.x=-w/2;
 const no=new T.Mesh(new T.PlaneGeometry(2.9,2.9),noT.mat);no.position.set(w/2,4,.3);leaf.add(no);
 const g=G(glow,leaf,box(.4,h+.4,.6,wall,-w/2-.2,h/2+.2),box(.4,h+.4,.6,wall,w/2+.2,h/2+.2),box(w+.8,.4,.6,wall,0,h+.2),box(w+1,.16,1.2,'#d9dbe2',0,.02,.2));
 const t=sgT(name);TXS.push(t);if(name)g.add(plane(5.2,1.21,t,0,h+1.25,.1));no.visible=false;g.userData={leaf,no,glow};return g}
const NO=(d,t,a)=>{const n=d.userData.no;n.visible=t>=a;if(n.visible){const k=out(p(t,a,.16));n.scale.setScalar(lerp(2.6,1,k)*(1+.12*Math.sin(PI*p(t,a+.16,.18))));n.rotation.z=.16}};
const open=(d,k)=>{d.userData.leaf.rotation.y=-1.95*k;d.userData.glow.visible=k>.001};
const walk=(q,ph,k=1)=>{const u=q.userData,s=Math.sin(ph)*.75*k;u.ll.rotation.x=s;u.rl.rotation.x=-s;u.la.rotation.x=-s;u.ra.rotation.x=s;q.position.y+=Math.abs(Math.cos(ph))*.12*k};
const rest=q=>{const u=q.userData;for(const k of['ll','rl','la','ra','head','body'])u[k].rotation.set(0,0,0);u.mouth.scale.set(1,1,1);u.la.rotation.z=-.1;u.ra.rotation.z=.1};
const HOP=(t,f=8,h=.6)=>Math.abs(Math.sin(t*f))*h;
const cheer=(q,t,h=.7)=>{const u=q.userData;u.mouth.scale.set(1.2,2.6,1);u.la.rotation.z=-2.6;u.ra.rotation.z=2.6;q.position.y+=HOP(t,8,h)};
const BR_={shirt:'#ffffff',pants:'#2f4fa8',hair:'#8a5a2c',skin:'#f0bd94'};
// S0 y S10 (misma toma: la puerta)
const d0=add(pos(door('FACEBOOK','#2f6fe0'),1.6,0,-.6,-.12),-9,B(1)),m0=add(pos(person(BR_),-2.1,0,2.2,2.3),-9,B(1));
for(const it of items)it.r.push([B(10),E]);
const coins=[];for(let i=0;i<70;i++){const c=coin();c.visible=false;c.scale.setScalar(1.15);root.add(c);coins.push({c,x:(rnd()-.5)*8.5,z:1+rnd()*6,d:rnd()*1.5,h:3+rnd()*4,r:rnd()*6})}
// S1
const d1=add(pos(door('TWITTER','#22b3f5'),-5,0,-1.4),B(1),B(2)),d2=add(pos(door('FACEBOOK','#2f6fe0'),5,0,-1.4),B(1),B(2)),m1=add(pos(person(BR_),-12,0,1.9),B(1),B(2));
// S2
const chat=(g,w,h,n,nm)=>{rr(g,0,0,w,h,60,'#e9f7ec');rr(g,0,0,w,180,[60,60,0,0],'#17b657');g.fillStyle='#fff';g.beginPath();g.arc(90,105,42,0,7);g.fill();txt(g,nm?'WhatsApp':'La app',160,108,62,'#fff','left');
 [['¡Hola!',0],['¿Te unes?',0],['¡Vamos!',1],['Mensajes gratis',0],['¡Listo!',1]].forEach(([s,r],i)=>{const k=cl(n-i);if(k<=0)return;const z=back(k);g.font=F(50);const bw=g.measureText(s).width+64,y=280+i*150;g.save();g.translate(r?w-30-bw/2:30+bw/2,y);g.scale(z,z);rr(g,-bw/2,-52,bw,104,34,r?'#17b657':'#fff');txt(g,s,0,4,50,r?'#fff':'#17181c');g.restore()})};
const p2=add(pos(phoneB(chat,8.4),0,0,-1.6),at(2,'unio')-.2,B(3),{d:5}),m2=add(pos(person(BR_),-3,0,2.2,.4),B(2),B(3)),j2=add(pos(person({shirt:'#17b657',pants:'#26324a',hair:'#1c120c'}),3,0,2.2,-.5),at(2,'unio')-.1,B(3),{d:4});
// S3 globo de personas
const TT=at(3,'y')-.12;const ND=900,gd=new T.InstancedMesh(new T.SphereGeometry(.15,10,8),new T.MeshBasicMaterial({color:'#fff'}),ND);gd.frustumCulled=false;const gG=G(sph(3.95,'#ff6a3d'),gd);gG.children[0].castShadow=true;add(pos(gG,0,5,0),B(3),TT,{d:4});
const gp=[];{const q=new T.Matrix4();for(let i=0;i<ND;i++){const y=1-2*(i+.5)/ND,r=Math.sqrt(1-y*y),a=i*2.39996;gp.push(y);q.makeTranslation(Math.cos(a)*r*4,y*4,Math.sin(a)*r*4);gd.setMatrixAt(i,q);gd.setColorAt(i,new T.Color('#fff'))}}
const d3=add(pos(door('WHATSAPP','#17b657'),1.6,0,-.8,-.12),TT,B(4),{d:4}),jefe=add(pos(person({shirt:'#23283a',pants:'#23283a',hair:'#1b1b1b',tie:RED}),-2.1,0,2.2,2.3),TT,B(4)),m3=add(pos(person(BR_),1.8,0,.9,-.4),at(3,'suya')-.2,B(4));
{const mal=G(rbox(1,.7,.3,.08,'#ffb400',0,-1,.1),box(.4,.1,.1,'#7a4a1c',0,-.6,.1));jefe.userData.la.add(mal)}
// S4
const cols4=['#2f6fe0','#8a4dff','#ff7a1f','#e10600'],d4=cols4.map((c,i)=>add(pos(door('',c),-9+i*6,0,-1.4),B(4),B(5))),m4=add(pos(person(BR_),-12,0,1.9,PI/2),B(4),B(5));
// S5 David
const phT=new Tex(800,980,(g,w,h)=>{rr(g,0,0,w,h,50,'#fff');g.save();g.beginPath();g.roundRect(28,28,w-56,w-56,34);g.clip();if(img.dav)g.drawImage(img.dav,28,28,w-56,w-56);g.restore();txt(g,'David Torres',w/2,838,86,RED);rr(g,w/2-165,898,330,14,0,'#ffcc00');rr(g,w/2-165,912,330,14,0,'#1f4fbf');rr(g,w/2-165,926,330,14,0,RED)});
const foto=add(pos(G(rbox(6,7.35,.3,.14,RED),plane(5.75,7.04,phT,0,0,.17)),0,5.4,0),B(5),B(6),{f:1});
const N15=15,blk=[];for(let i=0;i<N15;i++){const h=.26*(i+1);const c=i%2?'#ffffff':RED;const b=add(pos(box(.62,h,1.7,c),-4.4+i*.63,h/2,3.6),at(5,'quince')-.05+i*.085,B(6),{d:4});blk.push(b)}
const dav=add(pos(person({shirt:'#17181c',pants:'#2b2f3a',skin:'#f0bd94',hat:1}),-4.4,0,3.6,PI/2),at(5,'quince')-.15,B(6),{d:3});dav.scale.setScalar(1.3);items[items.length-1].s=1.3;
const lgT=new Tex(900,360,(g,w,h)=>{rr(g,0,0,w,h,60,'#fff');if(img.logo)g.drawImage(img.logo,60,50,780,260)});
const mkLogo=(w)=>G(rbox(w+.2,w*.4+.2,.3,.14,RED),plane(w,w*.4,lgT,0,0,.17));
const lg5=add(pos(mkLogo(5),2.6,9.6,0,-.12),at(5,'sumiago')-.12,B(6),{f:1});
// S6 red
const TF=at(6,'donde')-.15;const w6=G(sph(2.6,'#2aa8f2'));for(const[la,lo,s]of[[.5,.2,1.1],[-.35,.6,.95],[.6,1.9,1.2],[-.2,2.7,.8],[.3,3.6,1],[-.6,4.4,.8],[.7,5.1,.9],[-.1,5.5,.7]]){const q=sph(s,'#38b65a',Math.cos(la)*Math.sin(lo)*2.05,Math.sin(la)*2.05,Math.cos(la)*Math.cos(lo)*2.05);q.scale.set(1,1,1);w6.add(q)}
add(pos(w6,0,4,0),B(6),TF,{d:4});const lg6=add(pos(mkLogo(4.6),0,9.2,0),at(6,'red')-.1,TF,{f:1});
const sh=['#e10600','#ffffff','#ffb400','#2f6fc4','#2fa85a','#ff5a9c','#8a4dff','#12bfae'],ring=[];for(let i=0;i<8;i++){const a=i/8*2*PI+.4;const q=person({shirt:sh[i],hair:['#111','#5a3517','#2a1a12','#b9803a'][i%4],skin:['#d99a6c','#f0bd94','#7a4a2c'][i%3]});q.scale.setScalar(1.35);ring.push(add(pos(q,Math.cos(a)*6.3,0,Math.sin(a)*6.3,-a+PI/2),B(6)+.1+i*.05,TF,{d:3}))}
const arcs=ring.map((r,i)=>{const n=ring[(i+3)%8],a=r.position,b=n.position;const c=new T.QuadraticBezierCurve3(new T.Vector3(a.x,2.6,a.z),new T.Vector3((a.x+b.x)*.75,9,(a.z+b.z)*.75),new T.Vector3(b.x,2.6,b.z));const o=new T.Mesh(new T.TubeGeometry(c,30,.08,6),new T.MeshBasicMaterial({color:RED}));const s=sph(.3,m('#ffc02e','#4a2f00'));root.add(o,s);return{c,o,s,n:o.geometry.index.count,t0:at(6,'social')+i*.06}});
const scr6=(g,w,h,o)=>{rr(g,0,0,w,h,60,'#fff');g.save();g.beginPath();g.roundRect(0,0,w,h,60);g.clip();
 if(!o.m){for(let i=0;i<4;i++){const y=60+i*420-(o.t*620)%420;rr(g,40,y,w-80,390,34,['#c9d2e6','#d8cfe8','#cfe0dc','#e6d6cb'][(i+Math.floor(o.t*620/420))%4]);g.fillStyle='rgba(255,255,255,.75)';g.beginPath();g.arc(w/2,y+195,60,0,7);g.fill();g.fillStyle='#9aa0b4';g.beginPath();g.moveTo(w/2-20,y+160);g.lineTo(w/2+36,y+195);g.lineTo(w/2-20,y+230);g.fill()}
  if(o.x>0){g.strokeStyle=RED;g.lineWidth=70;g.lineCap='round';const a=cl(o.x*2),b=cl(o.x*2-1);g.beginPath();g.moveTo(80,260);g.lineTo(lerp(80,w-80,a),lerp(260,h-260,a));if(b>0){g.moveTo(w-80,260);g.lineTo(lerp(w-80,80,b),lerp(260,h-260,b))}g.stroke()}}
 else{rr(g,0,0,w,250,0,RED);rr(g,40,44,w-80,170,34,'#fff');g.drawImage(img.logo,75,64,390,130);[['Mi tienda','#ffb400'],['Mis clientes','#2aa8f2'],['Mis cursos','#8a4dff']].forEach(([s,c],i)=>{const k=back(cl(o.k*3-i*.6));if(k<=0)return;g.save();g.translate(w/2,340+i*130);g.scale(k,k);rr(g,-w/2+40,-54,w-80,108,30,c);txt(g,s,0,4,54);g.restore()});
  for(let i=0;i<5;i++){const z=(80+i*50)*out(cl(o.k*2-i*.18));rr(g,56+i*88,h-50-z,72,z,14,i==4?RED:'#ff9c94')}}
 g.restore()};
const p6=add(pos(phoneB(scr6,8.6),0,0,-1.2),TF,B(7),{d:5}),m6=add(pos(person({shirt:'#ffb400',hair:'#111'}),-2.9,0,2.4,.5),TF,B(7)),n6=add(pos(person({shirt:'#2f6fc4',skin:'#a86b42',hair:'#111'}),2.9,0,2.4,-.5),at(6,'entras',1)-.05,B(7),{d:4});
// S7 tienda y mundo digital
const tieT=new Tex(700,170,(g,w,h)=>{rr(g,0,0,w,h,30,'#fff');txt(g,'MI NEGOCIO',w/2,h/2+6,100,RED)});
function tienda(){const g=G(box(4.4,3.6,3,'#ffe2b0',0,1.8),box(1.2,2.3,.12,'#8a4dff',-1.2,1.15,1.52),box(1.9,1.5,.12,'#8fdcff',.9,1.7,1.52),box(2.1,.16,.3,'#fff',.9,.88,1.6),box(4.8,.3,3.3,RED,0,3.7),plane(4,.97,tieT,0,4.5,1.2),box(.12,.6,.12,'#555',-1.5,4,1.1),box(.12,.6,.12,'#555',1.5,4,1.1));for(let i=0;i<8;i++){const a=box(.6,.1,1.2,i%2?'#ffffff':RED,-2.1+i*.6,2.95,2);a.rotation.x=.45;g.add(a)}for(let i=0;i<3;i++)g.add(sph(.2,['#ffb400','#38b65a','#e10600'][i],.4+i*.5,1.15,1.7));return g}
const ti=add(pos(tienda(),-2.5,0,0,.3),B(7),B(8),{d:4});
const scr7=(g,w,h,k)=>{rr(g,0,0,w,h,60,'#fff');g.save();g.beginPath();g.roundRect(0,0,w,h,60);g.clip();if(k<=0){rr(g,0,0,w,h,0,'#cfd4e2');txt(g,'...',w/2,h/2,120,'#fff')}else{rr(g,0,0,w,250,0,RED);rr(g,40,44,w-80,170,34,'#fff');g.drawImage(img.logo,75,64,390,130);rr(g,40,290,w-80,330,30,'#c7efff');rr(g,130,420,280,200,0,'#ffe2b0');for(let i=0;i<7;i++)rr(g,116+i*44,380,44,70,[0,0,20,20],i%2?'#fff':RED);rr(g,170,500,80,120,0,'#8a4dff');rr(g,290,490,90,70,8,'#8fdcff');txt(g,'Mi negocio',w/2,690,66,'#17181c');for(let i=0;i<5;i++)txt(g,'★',110+i*80,775,70,'#ffb400');const z=1+.05*Math.sin(k*30);g.save();g.translate(w/2,920);g.scale(z,z);rr(g,-210,-66,420,132,50,'#17b657');txt(g,'EN LÍNEA',0,5,74);g.restore()}g.restore()};
const p7=add(pos(phoneB(scr7,7.4),2.5,0,-.4,-.25),at(7,'con')-.2,B(8),{d:5}),m7=add(pos(person({shirt:'#e10600',hair:'#5a3517',skin:'#f0bd94'}),0,0,4.2,0),B(7),B(8));
const cab=[0,1,2].map(i=>{const c=new T.QuadraticBezierCurve3(new T.Vector3(-2.3,5,.4),new T.Vector3(0,8.4+i*1.1,.5),new T.Vector3(2.4,7,0));const o=new T.Mesh(new T.TubeGeometry(c,30,.09,6),new T.MeshBasicMaterial({color:['#ffffff',RED,'#ffc02e'][i]}));const s=[0,1].map(()=>sph(.28,m('#fff','#999')));root.add(o,...s);return{c,o,s,n:o.geometry.index.count}});
// S8 tareas y regalo
const TG=at(8,'para')-.15;const chkT=new Tex(700,800,(g,w,h,n)=>{rr(g,0,0,w,h,60,'#fff');rr(g,0,0,w,170,[60,60,0,0],RED);txt(g,'TAREAS DIARIAS',w/2,92,74);['Descarga el video','Publícalo','Compártelo'].forEach((s,i)=>{const y=290+i*185,k=cl(n-i);rr(g,50,y-55,110,110,28,k>0?'#17b657':'#e3e6ee');if(k>0){g.strokeStyle='#fff';g.lineWidth=20;g.lineCap='round';g.beginPath();g.moveTo(80,y+2);g.lineTo(100,y+24);if(k>.4)g.lineTo(100+36*cl((k-.4)/.6),y+24-50*cl((k-.4)/.6));g.stroke()}txt(g,s,190,y+4,s.length>12?52:62,'#17181c','left')})});
const chk=add(pos(G(rbox(6,6.86,.4,.18,'#c9ccd6'),plane(5.8,6.63,chkT,0,0,.22)),1.2,6.4,-1.4,-.08),B(8),TG,{d:4});
const caja=G(box(3.4,2.4,3.4,RED,0,1.2),box(.6,2.42,3.44,'#fff',0,1.2),box(3.44,2.42,.6,'#fff',0,1.2)),tapa=G(box(3.7,.5,3.7,RED,0,0),box(.62,.52,3.74,'#fff'),box(3.74,.52,.62,'#fff'),sph(.5,'#fff',-.45,.5),sph(.5,'#fff',.45,.5));tapa.position.y=2.6;caja.add(tapa);add(pos(caja,0,0,0,.4),TG,B(9),{d:5});
const refs=[];for(let i=0;i<7;i++){const q=person({shirt:sh[i],hair:['#111','#5a3517','#2a1a12','#b9803a'][i%4],skin:['#d99a6c','#f0bd94','#7a4a2c'][i%3]});q.scale.setScalar(1.3);q.visible=false;root.add(q);const a=-.15+i*(PI+.3)/6;refs.push({q,x:Math.cos(a)*4.3,z:Math.sin(a)*4.6-.2+.6})}
// S9 perfil y like
const TL9=at(9,'y')-.15;const perf=(g,w,h,o)=>{rr(g,0,0,w,h,60,'#fff');rr(g,0,0,w,300,[60,60,0,0],RED);g.fillStyle='#fff';g.beginPath();g.arc(w/2,300,122,0,7);g.fill();g.save();g.beginPath();g.arc(w/2,300,108,0,7);g.clip();g.fillStyle='#ffd9d5';g.fillRect(w/2-120,180,240,240);g.drawImage(img.masc,190,20,820,820,w/2-108,192,216,216);g.restore();txt(g,'Mi perfil',w/2,490,64,'#17181c');const z=1+.06*Math.sin(o.t*11);g.save();g.translate(w/2,620);g.scale(z,z);rr(g,-230,-66,460,132,60,RED);txt(g,'sumiago.com',0,5,58);g.restore();for(let i=0;i<6;i++)rr(g,40+(i%3)*158,740+Math.floor(i/3)*158,144,144,22,sh[(i*3+2)%8])};
const p9=add(pos(phoneB(perf,9),0,0,-.8),B(9),TL9,{d:5});const fle=G(cyl(.22,.22,1.4,'#ffc02e',0,1.5),cyl(0,.75,1.1,'#ffc02e',0,0));fle.children[1].rotation.x=PI;const fl9=add(pos(fle,3.1,3.9,1.2),at(9,'enlace')-.1,TL9,{});fl9.rotation.z=-1.1;
const heartS=new T.Shape();heartS.moveTo(0,-1);heartS.bezierCurveTo(-1.9,.3,-1.1,1.5,0,.65);heartS.bezierCurveTo(1.1,1.5,1.9,.3,0,-1);const hgeo=new T.ExtrudeGeometry(heartS,{depth:.35,bevelSize:.12,bevelThickness:.12,bevelSegments:3});hgeo.center();const hm=m('#ff1f1a','#5a0000');
const heart=add(pos(G(new T.Mesh(hgeo,hm)),.9,6,-.5),at(9,'gusta')-.2,B(10),{});heart.scale.setScalar(2.3);items[items.length-1].s=2.3;
const hs=[];for(let i=0;i<34;i++){const q=new T.Mesh(hgeo,hm);q.visible=false;root.add(q);hs.push({q,x:(rnd()-.5)*10,z:(rnd()-.5)*4+2,d:rnd()*.8,v:4+rnd()*3,s:.25+rnd()*.3})}
let mas8,mas9;
const cg=new T.PlaneGeometry(.3,.46),cm=['#e10600','#ffc02e','#fff','#2fa85a','#38a6f0'].map(c=>new T.MeshBasicMaterial({color:c,side:2}));const conf=[];const CT=[[at(4,'cambia')+.1,9,B(5)],[at(5,'sumiago'),1,B(6)],[at(7,'nueva'),0,B(8)],[at(8,'regale'),0,B(9)]];
for(let i=0;i<110;i++){const q=new T.Mesh(cg,cm[i%5]);q.visible=false;root.add(q);conf.push({q,x:(rnd()-.5)*11,z:(rnd()-.5)*8+1,v:9+rnd()*8,r:rnd()*9,d:rnd()*.3})}
// ---- camara: [t, giro, altura, distancia, x,y,z]
const C0=[.3,.13,28,-.1,3.7,.3];
const K=[[0,...C0],[at(0,'no')+.15,.12,.12,24.5,.5,3.9,0],[at(0,'hombre'),-.12,.14,26,.2,3.8,0],[at(0,'compro'),-.2,.2,29,.2,3.9,0],[at(0,'mil'),.15,.3,33,.2,3.6,.5],[L[0].e+.1,.3,.34,34,.2,3.6,.5],
[at(1,'brian'),.3,.12,24,-10.6,3,1],[at(1,'puerta'),.1,.14,27,-5.6,3.9,0],[at(1,'no')+.2,-.05,.12,26,-5.4,3.9,0],[at(1,'toco',1),.15,.18,31,-1,3.8,0],[at(1,'facebook'),.05,.14,27,4.4,3.9,0],[L[1].e+.1,-.12,.13,25.5,4.5,3.9,0],
[at(2,'rindio'),-.3,.12,19,-2.6,2.7,2],[at(2,'jamas')+.3,-.1,.14,21,-2.2,2.9,2],[at(2,'aplicacion'),.2,.2,32,0,4,0],[at(2,'whatsapp'),0,.13,30,0,4.1,0],[L[2].e+.1,-.1,.12,29,0,4.1,0],
[at(3,'usaban'),.2,.3,36,0,4.5,0],[at(3,'personas'),-.15,.22,33,0,4.7,0],[TT+.1,-.2,.2,33,0,4.4,0],[at(3,'cerro'),.3,.14,28,-.1,3.7,.3],[at(3,'suya')+.2,.05,.12,26,.3,3.7,.3],[L[3].e+.1,-.05,.12,25,.4,3.7,.3],
[at(4,'un'),.3,.16,29,-8.5,3.6,0],[at(4,'te'),.1,.16,29,-1.5,3.6,0],[at(4,'cambia')+.1,-.15,.16,28,8.2,3.6,0],[L[4].e+.15,.05,.12,25,8.8,3.6,0],
[at(5,'david')+.1,.2,.06,29,0,5,0],[at(5,'venezuela'),-.15,.08,26,0,5.2,0],[at(5,'peor'),-.1,.12,29,0,5,0],[at(5,'tardo'),.15,.18,36,0,5.2,1],[L[5].e+.15,.0,.14,37,0,5.4,1],
[at(6,'negocios'),.35,.35,46,0,4,0],[TF,.8,.4,46,0,4,0],[at(6,'no'),.25,.18,33,0,4.2,0],[at(6,'tiempo'),.05,.13,29,0,4.2,0],[at(6,'hacer'),-.15,.16,32,0,4.2,0],[L[6].e+.1,-.3,.18,33,0,4.2,0],
[at(7,'negocio'),.1,.22,29,-1.6,3,0],[at(7,'mundo'),-.1,.2,37,0,4.4,0],[L[7].e+.1,.15,.18,35,.1,4.4,0],
[at(8,'sumiago'),.2,.14,33,0,4.2,0],[at(8,'diarias'),-.05,.12,30,.3,4.4,0],[TG+.4,.15,.3,33,0,3.4,0],[at(8,'regale'),.25,.36,37,0,2.8,.5],[L[8].e+.1,-.1,.34,38,0,2.8,.8],
[at(9,'visita'),.25,.15,34,0,4.5,0],[at(9,'perfil'),-.08,.12,31,.2,4.5,0],[at(9,'gusta'),.15,.16,35,0,4.4,0],[at(9,'like')+.1,-.05,.13,32,0,4.6,0],[L[9].e+.1,-.1,.13,33,0,4.6,0],
[at(10,'recuerda')+.1,-.35,.24,37,0,3.9,.3],[at(10,'cierren'),-.05,.18,32,0,3.8,.3],[TOT,...C0]];
function camAt(t){let i=0;while(i<K.length-2&&K[i+1][0]<=t)i++;const a=K[i],b=K[i+1],u=io(cl((t-a[0])/(b[0]-a[0])));let[,az,el,d,x,y,z]=a.map((v,j)=>lerp(v,b[j],u));d*=PC?.78:1.1;az+=.02*Math.sin(t*LP*9);
 let sk=0;for(const s of SHK){const k=t-s;if(k>=0&&k<.3)sk=.22*(1-k/.3)*Math.sin(k*70)}
 cam.position.set(x+Math.sin(az)*Math.cos(el)*d,y+Math.sin(el)*d+sk,z+Math.cos(az)*Math.cos(el)*d);cam.lookAt(x,y+sk,z);const gw=W*GS,gh=H*GS;cam.setViewOffset(gw,gh,PC?-gw*.18:0,PC?-gh*.02:-gh*.1,gw,gh)}
const SHK=[at(0,'no')+.16,at(1,'no')+.16,at(1,'tambien')+.16,at(4,'no')+.16,at(10,'cierren')+.3];
// ---- rotulos
const LB=[[at(0,'no'),at(0,'y')-.1,'NO LO CONTRATARON'],[at(0,'cuatro')-.1,at(0,'por')-.1,'4 AÑOS DESPUÉS'],[at(1,'brian')-.1,at(1,'en')-.1,'INGENIERO SIN EMPLEO'],[at(1,'en'),at(1,'twitter')-.1,'2009: BUSCA TRABAJO'],[at(1,'no'),at(1,'toco',1)-.1,'PRIMER NO'],[at(1,'tambien'),L[1].e+.2,'SEGUNDO NO'],
[at(2,'jamas'),at(2,'se',1)-.1,'NO SE RINDIÓ'],[at(2,'amigo')-.1,at(2,'se',2)-.1,'JAN, SU AMIGO'],[at(2,'whatsapp'),L[2].e+.25,'NACE UN GIGANTE'],[at(3,'termino'),L[3].e+.2,'LA MISMA QUE DIJO NO'],[at(4,'cambia'),L[4].e+.2,'¡SIGUIENTE PUERTA!'],
[at(5,'venezuela')-.1,at(5,'quince')-.15,'FUNDADOR DE SUMIAGO'],[at(6,'red')-.1,TF,'RED SOCIAL DE NEGOCIOS'],[at(6,'perder'),at(6,'entras',1)-.1,'PERDER EL TIEMPO: NO'],[at(6,'hacer'),L[6].e+.2,'HACER NEGOCIOS: SÍ'],
[at(7,'negocio')-.1,at(7,'con')-.1,'TU NEGOCIO DE SIEMPRE'],[at(7,'mundo'),L[7].e+.2,'+ MUNDO DIGITAL'],[at(8,'no'),at(8,'haz')-.1,'¡NO TE RINDAS!'],[at(8,'haz'),TG,'CADA DÍA CUENTA'],[at(8,'sistema'),L[8].e+.2,'REFERIDOS DE REGALO'],
[at(9,'enlace')-.1,TL9,'SUMIAGO.COM'],[at(9,'dale')-.1,L[9].e+.2,'¿TE GUSTÓ?']];
const mil=n=>Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.');
const BN=[[at(0,'por')-.05,L[0].e+.3,t=>'$'+mil(19e9*io(p(t,at(0,'por')-.05,1.3))),19],[at(3,'usaban'),TT,t=>mil(45e7*io(p(t,at(3,'usaban'),1.75))),11],[at(5,'quince')-.05,B(6)+.05,t=>{const n=Math.max(1,Math.round(15*p(t,at(5,'quince')-.05,1.3)));return n+(n>1?' AÑOS':' AÑO')},8]];
const KEY=new Set(['facebook','no','hombre','compro','empresa','diecinueve','millones','dolares','brian','acton','2009','twitter','jamas','amigo','whatsapp','cuatrocientos','cincuenta','puerta','suya','cambia','david','torres','venezuela','peor','quince','sumiago','negocios','internacional','tiempo','provecho','negocio','digital','nueva','era','rindas','tareas','referidos','comenzar','enlace','perfil','like','recuerda','cierren']);
const CH=[];L.forEach((l,li)=>{let c=[];const push=()=>{if(c.length){CH.push({w:c,l:li});c=[]}};l.w.forEach(w=>{const n=[...c,w].map(x=>x.t).join(' ').length;if(c.length&&n>(PC?19:20))push();c.push(w);if(/[.?!:]$/.test(w.t)||/[,]$/.test(w.t)&&c.map(x=>x.t).join(' ').length>8)push()});push()});
CH.forEach((c,i)=>{c.a=c.w[0].s-.06;c.b=CH[i+1]?Math.min(CH[i+1].w[0].s-.06,(CH[i+1].l!==c.l?L[c.l].e+.25:99)):TOT+1});
const O=document.createElement('canvas');O.width=W;O.height=H;document.body.appendChild(O);const g=O.getContext('2d');
const SKY=['#d2f5ff','#27aef7'];
const BG=[[-9,...SKY],[at(0,'cuatro')-.1,'#fff4b8','#ffbe0b'],[B(1),'#ffd9c2','#ff7a45'],[at(1,'toco',1)-.1,'#ffd0e4','#ff5c9d'],[B(2),'#dcf0ff','#4d8dff'],[at(2,'unio')-.1,'#d6ffdf','#3ccf72'],[B(3),'#fff0b0','#ffb000'],[TT,'#c4fff4','#10bfae'],[B(4),'#e6d6ff','#8b5cf6'],[at(4,'cambia')-.05,'#fff6bd','#ffc400'],[B(5),'#ffe08a','#ff9d1c'],[at(5,'quince')-.1,'#c8f1ff','#2a9df5'],[B(6),'#ffd6ea','#f7569e'],[TF,'#dfe3f7','#8391d6'],[at(6,'entras',1)-.1,'#c2ffe9','#14c08a'],[B(7),'#ffe6bf','#ff8f2e'],[at(7,'mundo')-.1,'#d9ceff','#7a52f5'],[B(8),'#c4f8ff','#08b4d6'],[TG,'#fff3ad','#ffbf1a'],[B(9),'#e8d6ff','#9a5cf5'],[TL9,'#ffd9e6','#ff6f9f'],[B(10),...SKY]];
const bx=W*(PC?.68:.5),by=H*(PC?.52:.6),BR=Math.hypot(W,H);
const paint=(b,t)=>{const r=g.createRadialGradient(bx,by,40,bx,by,H*(PC?1.05:.68));r.addColorStop(0,b[1]);r.addColorStop(1,b[2]);g.fillStyle=r;g.fillRect(0,0,W,H);
 g.save();g.translate(bx,by);g.rotate(t/TOT*15*PI/6);g.fillStyle='rgba(255,255,255,.13)';for(let i=0;i<12;i++){g.rotate(PI/6);g.beginPath();g.moveTo(0,0);g.lineTo(BR,-BR*.13);g.lineTo(BR,BR*.13);g.fill()}g.restore();
 g.fillStyle='rgba(255,255,255,.2)';for(let i=0;i<9;i++){const x=(i*.137+.06)*W,y=H*1.1-((i*.31+t/TOT*1.2*(2+i%3))%1.2)*H*1.1;g.beginPath();g.arc(x,y,22+(i%4)*20,0,7);g.fill()}};
function bg(t){let i=BG.length-1;while(BG[i][0]>t)i--;const k=(t-BG[i][0])/.38;if(k<1&&i>0){paint(BG[i-1],t);g.save();g.beginPath();g.arc(bx,by,BR*io(cl(k)),0,7);g.clip();paint(BG[i],t);g.restore()}else paint(BG[i],t)}
function sub(t){const cx=PC?W*.245:W/2,cy=PC?H*.4:H*.16;const c=CH.find(c=>t>=c.a&&t<c.b);const fs=PC?66:74;
 if(c){g.font=F(fs);const sp=g.measureText(' ').width*1.2;let ws=c.w.map(w=>g.measureText(w.t).width),tw=ws.reduce((a,b)=>a+b,0)+sp*(ws.length-1);const mx=PC?W*.42:W*.86;const k=Math.min(1,mx/tw);const e=back(p(t,c.a,.16));const fo=t>TOT-.12?1-p(t,TOT-.12,.12):1;g.save();g.translate(cx,cy);g.scale(k*lerp(.8,1,e),k*lerp(.8,1,e));g.globalAlpha=p(t,c.a,.08)*fo;
  rr(g,-tw/2-38,-fs*.8,tw+76,fs*1.6,28,'#ffffff');let x=-tw/2;c.w.forEach((w,i)=>{const on=p(t,w.s-.05,.12);const key=KEY.has(nz(w.t));g.save();g.translate(x+ws[i]/2,4+(1-on)*14);const cur=t>=w.s-.05&&t<(c.w[i+1]?c.w[i+1].s-.05:c.b);const z=cur?1+.06*Math.sin(PI*p(t,w.s-.05,.22)):1;g.scale(z,z);g.globalAlpha=(.2+.8*on)*fo;txt(g,w.t,0,0,fs,key&&on>0?RED:'#17131c');g.restore();x+=ws[i]+sp});g.restore()}
 const yl=cy+(PC?124:132);
 const n=BN.find(l=>t>=l[0]&&t<l[1]);if(n){const f=n[3]>12?(PC?84:96):(PC?124:142),e=back(p(t,n[0],.25)),s=n[2](t);g.save();g.translate(cx,yl+(PC?26:32));g.scale(e,e);g.font=F(f);g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.lineWidth=26;g.strokeStyle='#fff';g.strokeText(s,0,0);g.fillStyle=RED;g.fillText(s,0,0);g.restore()}
 const l=!n&&LB.find(l=>t>=l[0]&&t<l[1]);if(l){const f=PC?50:54,a=out(p(t,l[0],.25)),z=1-p(t,l[1]-.1,.1);g.save();g.globalAlpha=a*z;g.font=F(f);const w=g.measureText(l[2]).width;rr(g,cx-w/2-32,yl-f*.82,w+64,f*1.62,18,RED);g.beginPath();g.rect(cx-w/2-32,yl-f*.82,(w+64)*a,f*1.62);g.clip();txt(g,l[2],cx,yl+3,f,'#fff');g.restore()}}
const spr=(q,t,a,b,h,x,z)=>{q.visible=t>=a&&t<b;if(q.visible){const k=Math.max(.01,back(p(t,a,.35)))*(1-io(p(t,b-.2,.2))+.001);q.position.set(x,.02+HOP(t,5,.15),z);q.scale.set(h*k*(1199/1312)*(1+.02*Math.sin(t*10)),h*k,1)}};
function frame(t){
 for(const it of items){it.o.visible=false;for(const[a,b]of it.r)if(t>=a&&t<b){const i=a<0?1:p(t,a,.38),o=p(t,b-.2,.2);if(i<=0)continue;it.o.visible=true;it.o.scale.setScalar(it.s*Math.max(.01,a<0?1:back(i))*Math.max(.01,1-io(o)));it.o.position.y=it.y+(it.d?it.d*Math.pow(1-out(i),1.4):0)+(it.f?.15*Math.sin(t*2.2):0)}}
 const st=(t>=B(1)&&t<B(2))||(t>=B(4)&&t<B(5));strip.visible=st;disc.visible=!st;
 let sx=t>=B(1)&&t<B(2)?m1.position.x:st?m4.position.x:0;setSh(14);
 // S0 / S10
 {const fin=t>B(1)+1;rest(m0);m0.position.x=-2.1;m0.position.z=2.2;const u=m0.userData;
  const kn=-1.75+.22*Math.sin(t*LP*150);u.ra.rotation.x=kn;
  if(!fin){NO(d0,t,at(0,'no'));const s=io(p(t,at(0,'quiso'),.4))*(1-p(t,at(0,'cuatro'),.25));u.ra.rotation.x=lerp(kn,0,io(p(t,at(0,'no'),.3)));u.head.rotation.x=.5*s;u.body.rotation.x=.1*s;
   const o=out(p(t,at(0,'compro')-.05,.5));open(d0,o);if(t>at(0,'compro')-.1)d0.userData.no.visible=false;if(t>at(0,'compro')){m0.rotation.y=lerp(2.3,.5,io(p(t,at(0,'compro'),.4)));cheer(m0,t-at(0,'compro'),.8)}else m0.rotation.y=2.3}
  else{m0.rotation.y=2.3;d0.userData.no.visible=false;const c=at(10,'cierren');const k=p(t,c+.05,.25);open(d0,.85*(1-k*k)*(t<c+.3?1:0));const w=1-p(t,B(10),c-.15-B(10));m0.position.x=-2.1-3.2*w;m0.position.z=2.2+1.6*w;if(w>0)walk(m0,t*11,1);u.ra.rotation.x=lerp(u.ra.rotation.x,kn,io(p(t,c+.35,.3)));if(t<c+.35&&w<=0)u.ra.rotation.x=0}}
 coins.forEach(c=>{const k=t-at(0,'compro')-.15-c.d;c.c.visible=k>0&&t<B(1)+.0;if(c.c.visible){const f=cl(k/.9);c.c.position.set(lerp(1.6,c.x,f),Math.max(.1,2+c.h*Math.sin(f*PI)*1.1-2*f),lerp(-.4,c.z,f));c.c.rotation.set(f<1?c.r+t*8:0,c.r+(f<1?t*3:0),0)}});
 // S1
 if(m1.visible){rest(m1);const a=at(1,'la')-.05,b=at(1,'toco',1)-.35,c=at(1,'de',1);const x=t<b?lerp(-11,-6.9,p(t,B(1),a-B(1))):lerp(-6.9,3.1,io(p(t,b,c-b)));m1.position.x=x;const mv=t<a||(t>b&&t<c);m1.rotation.y=mv?PI/2:2.6;if(t<at(1,'en')){m1.rotation.y=lerp(.3,PI/2,p(t,at(1,'acton')+.3,.3));if(t<at(1,'acton')+.3)m1.position.x=-11}
  if(t>at(1,'acton')+.6&&t<a)m1.position.x=lerp(-11,-6.9,io(p(t,at(1,'acton')+.6,a-at(1,'acton')-.6)));
  const go=(t>at(1,'acton')+.6&&t<a)||(t>b&&t<c);if(go)walk(m1,t*13,1);const u=m1.userData;if(t<at(1,'acton')+.3){u.ra.rotation.z=2.4+.4*Math.sin(t*13)}else if(!go){const n=t<b?at(1,'no'):at(1,'tambien');u.ra.rotation.x=t<n?-1.75+.3*Math.sin(t*26):0;if(t>n)u.head.rotation.x=.5}
  NO(d1,t,at(1,'no'));NO(d2,t,at(1,'tambien'));open(d1,0);open(d2,0);if(PC){const k=1-io(p(m1.position.x,-3.6,2));d1.visible=k>.01;d1.scale.setScalar(Math.max(.01,k))}}
 // S2
 if(m2.visible){rest(m2);const u=m2.userData,n=at(2,'jamas');if(t<n){u.head.rotation.x=.45}else if(t<at(2,'unio')){u.head.rotation.y=.6*Math.sin((t-n)*13);u.ra.rotation.z=.1;u.la.rotation.z=-.1}else{u.ra.rotation.x=-1.2;m2.rotation.y=.8}if(t>at(2,'whatsapp')-.1)cheer(m2,t)}
 if(j2.visible){rest(j2);j2.userData.la.rotation.z=-2.2+.3*Math.sin(t*12);if(t>at(2,'whatsapp')-.1)cheer(j2,t+.2);const n=(t-at(2,'aplicacion'))/.36,nm=t>at(2,'whatsapp')-.1;p2.userData.tx.up(Math.min(5,n).toFixed(1)+nm,n,nm)}
 // S3
 if(gG.visible){gG.rotation.y=t*.7;const k=p(t,at(3,'usaban'),1.8);for(let i=0;i<ND;i++){gd.setColorAt(i,CB[(gp[i]+1)/2<k*1.02?1:0])}gd.instanceColor.needsUpdate=true}
 if(jefe.visible){rest(jefe);const u=jefe.userData;const kn=t>at(3,'cerro')&&t<at(3,'suya');u.ra.rotation.x=kn?-1.75+.3*Math.sin(t*26):0;const x=p(t,TT,.7);jefe.position.x=lerp(-4.6,-2.1,x);if(x<1)walk(jefe,t*12);d3.userData.no.visible=false;open(d3,out(p(t,at(3,'suya')-.15,.45)));if(m3.visible){rest(m3);m3.userData.ra.rotation.z=2.4+.4*Math.sin(t*13)}}
 // S4
 if(m4.visible){rest(m4);const a=B(4),b=at(4,'puerta')-.05;const k=p(t,a,b-a);m4.position.x=lerp(-12.5,7.1,k);m4.rotation.y=k<1?PI/2:2.4;if(k<1)walk(m4,t*17,1.2);[at(4,'no'),at(4,'no',1),at(4,'frena')].forEach((q,i)=>{NO(d4[i],t,q);open(d4[i],0)});if(PC)d4.forEach(d=>{const k=1-io(p(m4.position.x-d.position.x,1.6,1.6));if(k<.01)d.visible=false;d.scale.multiplyScalar(Math.max(.01,k))});d4[3].scale.setScalar(Math.max(.01,d4[3].scale.x));d4[3].userData.no.visible=false;open(d4[3],out(p(t,at(4,'cambia')-.05,.45)));if(k>=1){m4.rotation.y=.4;cheer(m4,t,.8)}}
 // S5
 if(foto.visible){const k=io(p(t,at(5,'quince')-.2,.4));const s=foto.scale.x*lerp(1,.62,k);foto.scale.setScalar(s);foto.position.x=lerp(0,-2.5,k);foto.position.y+=lerp(0,2.9,k);foto.position.z=lerp(0,-1,k);foto.rotation.y=.25*Math.sin((t-B(5))*1.3)*(1-k)+PI*2*(1-out(p(t,B(5),.7)))+.12*k;
  if(dav.visible){rest(dav);const f=p(t,at(5,'quince')+.05,1.4)*(N15-1),i=Math.floor(f),r=f-i;dav.position.x=-4.4+f*.63;dav.position.y=.26*(i+1+(r>.3?1:0))+Math.sin(r*PI)*.35;if(f<N15-1)walk(dav,t*15);else{dav.rotation.y=0;dav.position.y=.26*N15;cheer(dav,t,.5)}if(f<N15-1)dav.rotation.y=PI/2}}
 // S6
 w6.rotation.y=t*.9;arcs.forEach(a=>{const k=p(t,a.t0,.45);a.o.visible=a.s.visible=k>0&&t<TF-.1;a.o.geometry.setDrawRange(0,Math.floor(a.n/36*io(k))*36);if(a.s.visible)a.s.position.copy(a.c.getPoint(((t-a.t0)/.9)%1))});
 ring.forEach((q,i)=>{if(q.visible){rest(q);q.userData.ra.rotation.z=2.3+.4*Math.sin(t*12+i);q.position.y+=HOP(t+i*.3,7,.35)}});
 if(p6.visible){const e=at(6,'entras',1)-.1;const o={m:t>e?1:0,t:t-TF,x:p(t,at(6,'perder'),.45),k:p(t,e+.1,1.4)};p6.userData.tx.up(t,o);p6.rotation.y=2*PI*io(p(t,e-.15,.5));rest(m6);const u=m6.userData;if(o.m)cheer(m6,t,.6);else{u.ra.rotation.x=-1.3;u.head.rotation.x=.5}if(n6.visible){rest(n6);cheer(n6,t+.2,.6)}}
 // S7
 {const c0=at(7,'con')+.05;cab.forEach((c,i)=>{const k=p(t,c0+i*.1,.5),v=k>0&&t<B(8)-.1;c.o.visible=v;c.o.geometry.setDrawRange(0,Math.floor(c.n/36*io(k))*36);c.s.forEach((s,j)=>{s.visible=v&&k>=.9;if(s.visible)s.position.copy(c.c.getPoint(((t-c0)*1.1+i*.3+j*.5)%1))})});if(p7.visible){const k=t>at(7,'mundo')+.15?t-at(7,'mundo'):0;p7.userData.tx.up(k,k)}if(m7.visible){rest(m7);if(t>at(7,'digital'))cheer(m7,t,.8);else m7.userData.la.rotation.z=-1.7}}
 // S8
 if(chk.visible){const n=(p(t,at(8,'haz'),.25)+p(t,at(8,'tareas'),.25)+p(t,at(8,'diarias'),.25));chkT.up(n.toFixed(2),n)}
 {const o=at(8,'regale')-.1,k=p(t,o,.5);tapa.position.set(2.2*k,2.6+4*Math.sin(k*2.2),-3*k);tapa.rotation.z=-2*k;if(t<o)caja.rotation.z=.05*Math.sin(t*40)*p(t,at(8,'tambien'),.3);refs.forEach((r,i)=>{const a=o+.05+i*.09,f=p(t,a,.5);r.q.visible=f>0&&t<B(9);if(r.q.visible){rest(r.q);const z=1.3*Math.max(.01,out(f))*(1-io(p(t,B(9)-.2,.2))+.001);r.q.scale.setScalar(z);r.q.position.set(r.x*f,Math.sin(f*PI)*4+(1-f)*2,r.z*f);r.q.rotation.y=(1-f)*6;if(f>=1)cheer(r.q,t+i*.2,.45)}})}
 spr(mas8,t,B(8),TG,4.4,-2.7,3);
 // S9
 if(p9.visible){p9.userData.tx.up(t,{t});p9.rotation.y=2*PI*(1-out(p(t,B(9),.6)))}if(fl9.visible){fl9.position.x=3.2+.35*Math.sin(t*10);fl9.position.y=3.95}
 if(heart.visible){heart.scale.multiplyScalar(1+.12*Math.max(0,Math.sin(t*9)));heart.rotation.y=.35*Math.sin(t*3)}
 hs.forEach(h=>{const k=t-at(9,'dale')+.1-h.d*.6;h.q.visible=k>0&&k<1.6&&t<B(10);if(h.q.visible){h.q.position.set(h.x+Math.sin(k*4+h.d*9)*.4,.5+h.v*k*1.2,h.z);h.q.scale.setScalar(h.s*Math.sin(cl(k/1.6)*PI)+.001);h.q.rotation.y=k*3}});
 spr(mas9,t,TL9,B(10),5,-2.6,3);
 {const c=CT.find(c=>t>=c[0]&&t<c[2]-.05);conf.forEach(q=>{const k=c?t-c[0]-q.d:-1;q.q.visible=k>0&&k<2.6;if(q.q.visible){q.q.position.set(c[1]+q.x*(.3+out(cl(k/1.2))*.9),1+q.v*k*1.5-6.2*k*k,q.z+1);q.q.rotation.set(q.r+k*7,k*5,q.r)}})}
 sun.position.set(sx+16,30,24);sun.target.position.set(sx,0,0);
 camAt(t);R.render(S,cam);g.globalAlpha=1;bg(t);g.drawImage(gl,0,0,W,H);
 if(PC&&!window.NC){const lw=330;rr(g,W*.245-lw/2-30,H*.1,lw+60,146,34,'#fff');g.drawImage(img.logo,W*.245-lw/2,H*.1+18,lw,lw/3)}
 if(!window.NC)sub(t)}
const CB=[new T.Color('#ffffff'),new T.Color('#ffe000')];
window.ready=(async()=>{const ld=(k,s)=>new Promise(r=>{const i=new Image();i.onload=()=>{img[k]=i;r()};i.src=s});await Promise.all([ld('logo','logo-color.png'),ld('masc','mascota-pulgar.png'),ld('dav','david.jpg'),document.fonts.load('40px P')]);
 noT.up(1);phT.up(1);lgT.up(1);tieT.up(1);TXS.forEach(x=>{x.k=null;x.up(1)});
 const tx=new T.Texture(img.masc);tx.colorSpace=T.SRGBColorSpace;tx.needsUpdate=true;const mk=()=>{const q=new T.Sprite(new T.SpriteMaterial({map:tx,transparent:true}));q.center.set(.5,0);root.add(q);return q};mas8=mk();mas9=mk();return true})();
window.shot=t=>{frame(t);return O.toDataURL('image/jpeg',.93)};
