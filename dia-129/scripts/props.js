// Maquetas de inmuebles y utilidades 3D (base del Día 110)
import * as T from 'three';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
const RED='#e10600';const rnd=(()=>{let s=7;return()=>{s=(s*16807)%2147483647;return s/2147483647}})();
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
function phoneB(draw,h=7){const w=h*.5;const tx=new Tex(540,1080,draw);const g=G(rbox(w,h,.35,.17,'#15161a',0,h/2),plane(w*.93,h*.955,tx,0,h/2,.185));g.userData.tx=tx;return g}
function coin(){const c=cyl(.42,.42,.1,m('#ffc02e','#4a2f00'));c.add(cyl(.3,.3,.13,m('#ffdc6b','#4a2f00')));c.children[0].castShadow=false;return c}
function car(){const w=(x,z)=>{const q=cyl(.42,.42,.3,'#16171a',x,.42,z);q.rotation.x=Math.PI/2;q.add(cyl(.2,.2,.32,'#d5d9df'));return q};return G(rbox(4.2,.8,1.9,.22,RED,0,.85),rbox(2.3,.8,1.65,.25,'#1f2732',-.2,1.5),rbox(1.9,.12,1.6,.05,RED,-.2,1.93),w(-1.3,.9),w(1.3,.9),w(-1.3,-.9),w(1.3,-.9),box(.08,.22,.4,m('#fff','#ccc'),2.1,.95,.6),box(.08,.22,.4,m('#fff','#ccc'),2.1,.95,-.6))}

export {T,m,box,rbox,cyl,sph,G,pos,cv,rr,txt,Tex,plane,win,tree,bush,gable,apto,terreno,finca,pent,granja,phoneB,coin,car,glass,rnd,RED};
