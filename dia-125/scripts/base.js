import * as T from 'three';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
export {T};export const PI=Math.PI;
let sd=11;export const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
export const cv=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const tx=(c,srgb,r)=>{const t=new T.CanvasTexture(c);if(srgb)t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;if(r){t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(...r)}return t};
// ---- texturas PBR procedurales (color + relieve + rugosidad)
function ruido(w,h,n,f){const c=cv(w,h),g=c.getContext('2d');g.fillStyle='#808080';g.fillRect(0,0,w,h);for(let i=0;i<n;i++)f(g,i);return c}
export const tela=()=>tx(ruido(128,128,1,g=>{for(let y=0;y<128;y+=4)for(let x=0;x<128;x+=4){const v=(x/4+y/4)%2?150:95;g.fillStyle=`rgb(${v},${v},${v})`;g.fillRect(x,y,4,4)}}),0,[7,7]);
export const pelos=()=>tx(ruido(256,64,420,g=>{const v=40+rnd()*190|0;g.fillStyle=`rgba(${v},${v},${v},.6)`;g.fillRect(rnd()*256,0,1+rnd()*2.5,64)}),0,[3,1]);
export const yeso=()=>tx(ruido(512,512,2600,g=>{const v=100+rnd()*70|0,r=3+rnd()*20;g.fillStyle=`rgba(${v},${v},${v},.13)`;g.beginPath();g.ellipse(rnd()*512,rnd()*512,r*2,r*.6,rnd()*3,0,7);g.fill()}),0,[3,2]);
export function piso(){const N=1024,c=cv(N,N),b=cv(N,N),r=cv(N,N),g=c.getContext('2d'),h=b.getContext('2d'),q=r.getContext('2d');
 h.fillStyle='#fff';h.fillRect(0,0,N,N);q.fillStyle='#555';q.fillRect(0,0,N,N);
 const A=8,W=N/A;for(let i=0;i<A;i++){let y=-rnd()*300;while(y<N){const L=300+rnd()*260,k=.78+rnd()*.42,x=i*W;g.fillStyle=`rgb(${148*k|0},${96*k|0},${60*k|0})`;g.fillRect(x,y,W,L);
  for(let j=0;j<46;j++){g.strokeStyle=`rgba(${40+rnd()*40|0},${20+rnd()*18|0},8,${.05+rnd()*.13})`;g.lineWidth=.6+rnd()*1.8;const px=x+rnd()*W;g.beginPath();g.moveTo(px,y);g.bezierCurveTo(px+rnd()*12-6,y+L*.3,px+rnd()*12-6,y+L*.6,px+rnd()*8-4,y+L);g.stroke()}
  g.fillStyle='rgba(20,8,2,.75)';g.fillRect(x,y+L-3,W,3);g.fillRect(x,y,2.5,L);h.fillStyle='#222';h.fillRect(x,y+L-4,W,4);h.fillRect(x,y,4,L);y+=L}}
 for(let i=0;i<500;i++){const v=60+rnd()*110|0;q.fillStyle=`rgba(${v},${v},${v},.16)`;q.beginPath();q.ellipse(rnd()*N,rnd()*N,8+rnd()*46,4+rnd()*20,rnd()*3,0,7);q.fill()}
 return{map:tx(c,1,[2,4]),bump:tx(b,0,[2,4]),rou:tx(r,0,[2,3])}}
export function ladrillo(){const c=cv(512,512),b=cv(512,512),g=c.getContext('2d'),h=b.getContext('2d');g.fillStyle='#8f8076';g.fillRect(0,0,512,512);h.fillStyle='#444';h.fillRect(0,0,512,512);
 for(let y=0;y<16;y++)for(let x=-1;x<8;x++){const k=.75+rnd()*.5,X=x*64+(y%2)*32;g.fillStyle=`rgb(${150*k|0},${82*k|0},${66*k|0})`;g.fillRect(X+2,y*32+2,60,28);const v=170+rnd()*80|0;h.fillStyle=`rgb(${v},${v},${v})`;h.fillRect(X+2,y*32+2,60,28)}
 return{map:tx(c,1,[2,2]),bump:tx(b,0,[2,2])}}
// ---- materiales
const TE=tela(),PE=pelos();const K={};
export const std=(c,r=.6,me=0,o={})=>{const k=c+r+'_'+me+JSON.stringify(o);return K[k]||(K[k]=new T.MeshStandardMaterial({color:c,roughness:r,metalness:me,...o}))};
export const ropa=c=>K['r'+c]||(K['r'+c]=new T.MeshStandardMaterial({color:c,roughness:.86,bumpMap:TE,bumpScale:1.2}));
export const cab=c=>K['h'+c]||(K['h'+c]=new T.MeshStandardMaterial({color:c,roughness:.42,bumpMap:PE,bumpScale:4,side:2}));
export const luz=(c,k=2)=>K['l'+c+k]||(K['l'+c+k]=new T.MeshStandardMaterial({color:'#000',emissive:c,emissiveIntensity:k}));
const mm=c=>typeof c==='string'?std(c):c;
const mk=(ge,c,x,y,z)=>{const o=new T.Mesh(ge,mm(c));o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;return o};
export const box=(w,h,d,c,x=0,y=0,z=0)=>mk(new T.BoxGeometry(w,h,d),c,x,y,z);
export const rbox=(w,h,d,r,c,x=0,y=0,z=0)=>mk(new RoundedBoxGeometry(w,h,d,4,r),c,x,y,z);
export const cyl=(a,b,h,c,x=0,y=0,z=0,n=24)=>mk(new T.CylinderGeometry(a,b,h,n),c,x,y,z);
export const sph=(r,c,x=0,y=0,z=0,n=22)=>mk(new T.SphereGeometry(r,n,Math.round(n*.75)),c,x,y,z);
export const cap=(r,l,c,x=0,y=0,z=0)=>mk(new T.CapsuleGeometry(r,l,6,14),c,x,y,z);
export const tor=(R,r,c,x=0,y=0,z=0,a=PI*2)=>mk(new T.TorusGeometry(R,r,12,48,a),c,x,y,z);
export const lat=(P,c,x=0,y=0,z=0,a=0,l=PI*2)=>mk(new T.LatheGeometry(P.map(p=>new T.Vector2(...p)),28,a,l),c,x,y,z);
export const G=(...a)=>{const g=new T.Group();a.forEach(x=>x&&g.add(x));return g};
export const pos=(o,x,y,z,ry=0)=>{o.position.set(x,y,z);o.rotation.y=ry;return o};
export const esc=(o,x,y,z)=>{o.scale.set(x,y,z);return o};
// ---- personaje: articulado en hombro, codo, cadera y rodilla
export function per({top='#c9433f',falda,pan='#2b3350',piel='#d79a72',pelo='#23130d',est='largo',mandil,labio='#a8323a',aretes='#e2b45a'}={}){const g=new T.Group(),SK=std(piel,.5),HA=cab(pelo),TO=ropa(top);
 const pierna=s=>{const h=new T.Group(),k=new T.Group();h.position.set(s*.095,.84,0);if(falda){const f=cap(.112,.3,ropa(falda),0,-.17);f.visible=false;h.add(f);h.userData.f=f}h.add(cap(.083,.3,falda?SK:ropa(pan),0,-.19));k.position.y=-.4;k.add(cap(.062,.28,falda?SK:ropa(pan),0,-.17),esc(rbox(.13,.1,.27,.045,std('#f3ece6',.35),0,-.385,.05),1,1,1));h.add(k);h.userData.k=k;return h};
 const L=pierna(-1),Rr=pierna(1);
 const cu=new T.Group();cu.position.y=.8;
 cu.add(esc(lat([[0,-.06],[.17,-.05],[.19,.05],[.145,.2],[.16,.34],[.185,.44],[.15,.53],[.065,.575],[0,.58]],TO),1,1,.74));
 let fal=null;if(falda){fal=esc(lat([[.16,.16],[.2,.03],[.255,-.16],[.3,-.36],[.29,-.365],[.15,.1]],ropa(falda)),1,1,.85);cu.add(fal)}
 if(mandil){cu.add(esc(lat([[.163,.3],[.158,.2],[.2,.05],[.262,-.15],[.285,-.3]],K['m'+mandil]||(K['m'+mandil]=new T.MeshStandardMaterial({color:mandil,roughness:.8,bumpMap:TE,bumpScale:1.2,side:2})),0,0,0,-1.35,2.7),1.03,1,.84),rbox(.2,.22,.03,.012,ropa(mandil),0,.36,.128),rbox(.15,.1,.02,.008,ropa(top),0,-.05,.222));const z=tor(.105,.011,ropa(mandil),0,.5,.03);z.rotation.x=1.15;cu.add(z)}
 cu.add(cyl(.052,.062,.14,SK,0,.62,0));
 const ca=new T.Group();ca.position.y=.68;cu.add(ca);
 const c0=esc(sph(.235,SK,0,.2,0,30),.93,1.04,.94),ment=esc(sph(.135,SK,0,.06,.075),1.05,.8,.85);ca.add(c0,ment);
 const ojos=[];for(const s of[-1,1]){const o=new T.Group();o.position.set(s*.088,.2,.186);o.rotation.y=s*.3;o.add(esc(sph(.05,std('#fffaf5',.12),0,0,0),.88,1.08,.5),esc(sph(.035,std('#5a3217',.1),0,-.002,.0145),1,1.1,.5),esc(sph(.017,std('#0b0605',.05),0,-.002,.029),1,1.1,.45),sph(.0085,luz('#ffffff',1.4),.012,.016,.035,8));
  const pa=esc(mk(new T.SphereGeometry(.053,18,10,0,PI*2,0,PI*.5),SK,0,.002,0),.93,1.08,.62);o.add(pa);pa.rotation.x=-.3;const pe=tor(.05,.0062,std('#160c0a',.5),0,.004,.012,PI);pe.scale.set(.93,.95,1);o.add(pe);o.userData.pa=pa;
  ca.add(o);ojos.push(o);const ce=cap(.0085,.06,cab(pelo),s*.09,.298,.196);ce.rotation.z=PI/2-s*.16;ce.rotation.y=-s*.3;ca.add(ce);o.userData.ce=ce;ca.add(sph(.034,SK,s*.216,.17,0,12),sph(.013,std(aretes,.25,1),s*.226,.125,.012,10));
  const ch=esc(sph(.045,std(piel,.6,0,{emissive:'#a02a20',emissiveIntensity:.16}),s*.125,.12,.152,14),1,.72,.3);ca.add(ch)}
 ca.add(esc(sph(.026,SK,0,.148,.225,12),.9,.85,.9));
 const LA=std(labio,.3),fe=tor(.046,.0115,LA,0,.098,.196,PI);fe.rotation.set(.12,0,PI);const tr=tor(.04,.0105,LA,0,.055,.203,PI);tr.rotation.x=.05;const ab=esc(sph(.036,std('#5c1418',.4),0,.078,.19,14),1.1,.9,.4);ca.add(fe,tr,ab);
 // cabello
 const cas=(k=1,ph=PI*.52,ti=-.42)=>{const o=mk(new T.SphereGeometry(.252*k,30,18,0,PI*2,0,ph),HA,0,.215,-.012);o.rotation.x=ti;o.scale.set(.97,1.02,.98);return o};
 const fl=(s)=>{const o=esc(sph(.12,HA,s*.115,.345,.12),1.15,.62,.75);o.rotation.set(.45,s*.3,-s*.5);return o};
 ca.add(cas(),fl(-1),fl(1));const sue=[];
 const mech=(x,y,z,r,l)=>{const p=new T.Group();p.position.set(x,y,z);p.add(cap(r,l,HA,0,-l/2));ca.add(p);sue.push(p);return p};
 if(est==='largo'){mech(-.18,.24,-.06,.075,.42);mech(.18,.24,-.06,.075,.42);mech(-.09,.25,-.15,.1,.48);mech(.09,.25,-.15,.1,.48);mech(0,.25,-.17,.1,.5)}
 if(est==='bob'){for(const[x,z]of[[-.2,.0],[.2,.0],[-.16,-.12],[.16,-.12],[0,-.17]])mech(x,.24,z,.088,.16)}
 if(est==='mono')ca.add(sph(.115,HA,0,.5,-.07),tor(.06,.018,ropa(top),0,.44,-.06).rotateX(1.3));
 if(est==='cola'){mech(0,.36,-.25,.07,.44);mech(0,.36,-.28,.055,.34);ca.add(tor(.05,.02,ropa(top),0,.36,-.24))}
 if(est==='rizos')for(let i=0;i<46;i++){const a=i*2.4,y=1-(i/46)*1.35,r=Math.sqrt(Math.max(0,1-y*y));const X=Math.cos(a)*r,Z=Math.sin(a)*r;if(Z>.45&&y<.75)continue;ca.add(sph(.078+.02*rnd(),HA,X*.262,.23+y*.25,Z*.25-.03,10))}
 const brazo=s=>{const a=new T.Group(),e=new T.Group();a.position.set(s*.195,.475,0);a.add(sph(.066,TO,0,0,0,14),cap(.052,.18,TO,0,-.12));e.position.y=-.25;e.add(cap(.04,.19,SK,0,-.11));const h=new T.Group();h.position.y=-.26;h.add(esc(sph(.05,SK,0,-.02,0,14),.8,1.1,.6),cap(.014,.04,SK,-s*.035,-.01,.025));for(let i=0;i<3;i++)h.add(cap(.0135,.05,SK,(i-1)*.024,-.075,0));e.add(h);a.add(e);Object.assign(a.userData,{e,h});cu.add(a);return a};
 const l=brazo(-1),r=brazo(1);g.add(L,Rr,cu);
 g.userData={L,R:Rr,cu,ca,l,r,ojos,fe,tr,ab,sue,fal};return g}
// p: l,r=[adelante,abre,codo] · sit · walk(fase) · animo 1..-1 · habla · mira · baja · viento
export function pose(g,p={}){const u=g.userData,{l=[0,.12,.15],r=[0,.12,.15],sit=0,walk=null,animo=.5,habla=0,mira=0,baja=0,lado=0,viento=0,t=0,incl=0,alt=0}=p;
 const w=walk===null?0:Math.sin(walk),k=walk===null?0:1;const br=Math.sin(t*1.9+g.id)*.012;
 for(const[q,s]of[[u.L,1],[u.R,-1]]){if(q.userData.f)q.userData.f.visible=!!sit;q.rotation.x=sit?-1.5:w*.55*s*k;q.userData.k.rotation.x=sit?1.45:Math.max(0,-w*s)*.8*k}
 if(u.fal)u.fal.visible=!sit;u.cu.rotation.x=incl+(sit?-.04:0);u.cu.rotation.z=k?w*.03:0;u.cu.scale.y=1+br;
 for(const[q,a,s]of[[u.l,l,-1],[u.r,r,1]]){q.rotation.set(-a[0]-w*.4*s*k*(walk===null?0:1),0,s*a[1]*(a[0]>1.6?-1:1),'ZYX');q.userData.e.rotation.x=-a[2]}
 u.ca.rotation.set(baja,mira,lado+Math.sin(t*.9+g.id)*.02);
 const pes=((t*.31+g.id*.137)%1)>.965?1:0;for(const o of u.ojos){o.userData.pa.rotation.x=pes?.75:-.3+(animo<0?.32:0)}
 u.ojos.forEach((o,i)=>{const s=i?1:-1;o.userData.ce.rotation.z=PI/2-s*(animo<0?-.34:.16);o.userData.ce.position.y=.298+(animo>.8?.014:0)});
 const feliz=animo>=0;u.fe.visible=feliz&&!habla;u.tr.visible=!feliz&&!habla;u.fe.scale.setScalar(.75+.4*Math.max(0,animo));u.ab.visible=habla>0||animo>.85;u.ab.scale.set(1.15,habla?.35+.75*habla:.62,.4);if(animo>.85)u.fe.visible=true;
 u.sue.forEach((q,i)=>{q.rotation.x=Math.sin(t*2.1+i)*.03+viento*(.55+.25*Math.sin(t*17+i*1.7));q.rotation.z=viento*.4*Math.sin(t*13+i*2.3)-(k?w*.06:0)});
 const by=(sit?sit-.76:0)+(k?Math.abs(Math.cos(walk))*.03:0)+alt;g.position.y=by;return g}
