import {T,PI,rnd,cv,std,ropa,cab,luz,box,rbox,cyl,sph,cap,tor,lat,G,pos,esc,piso,yeso} from './base.js';
import {MAD,MAD2} from './mina.js';
export const RED='#e10600';
export const tex=(w,h,d)=>{const c=cv(w,h),g=c.getContext('2d');const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;const o={c,g,t,k:null,up(k,...a){if(k===this.k)return;this.k=k;g.clearRect(0,0,w,h);d(g,w,h,...a);t.needsUpdate=true}};return o};
export const plano=(w,h,t,x=0,y=0,z=0,o={})=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshStandardMaterial({map:t.t,transparent:true,roughness:.6,...o}));m.position.set(x,y,z);return m};
export const tt=(g,s,x,y,z,c='#fff',al='center',f='P')=>{g.font=`${z}px ${f}`;g.textAlign=al;g.textBaseline='middle';g.fillStyle=c;g.fillText(s,x,y)};
export const rr=(g,x,y,w,h,r,c)=>{g.beginPath();g.roundRect(x,y,w,h,r);if(c){g.fillStyle=c;g.fill()}};
const NEG=std('#17181b',.35,.2),PLA=std('#c4c8ce',.28,.85),LAT=std('#d9a441',.24,1);
const PI_=piso(),YE=yeso();
export function laptop(logo){const g=G(rbox(.44,.02,.3,.008,PLA,0,.01,0));const d=new T.Group();d.position.set(0,.02,.14);const lt=tex(440,300,(c,W,H)=>{c.fillStyle='#f4f4f6';c.fillRect(0,0,W,H);const a=logo.width/logo.height||2.5,w=250;c.drawImage(logo,W/2-w/2,H/2-w/a/2,w,w/a)});
 const b=rbox(.44,.3,.014,.006,PLA,0,.15,0);const im=plano(.42,.28,lt,0,.15,.0085);const p=new T.Mesh(new T.PlaneGeometry(.41,.27),luz('#cfe6ff',1.6));p.position.set(0,.15,-.0085);p.rotation.y=PI;d.add(b,im,p);d.rotation.x=.28;g.add(d);g.userData={d,lt};return g}
export const caja=(w,h,d,c='#c08a52',s=1)=>{const g=G(rbox(w,h,d,.012,std(c,.82),0,h/2,0),box(w*.16,h+.004,d+.004,std('#e7d2a8',.5),0,h/2,0));if(s)g.add(box(w*.34,h*.3,.004,std('#fdfdfd',.6),w*.27,h*.36,d/2+.001),box(w*.3,h*.05,.006,std(RED,.5),w*.27,h*.44,d/2+.001));return g};
export const celular=(c='#bfe0ff')=>{const p=new T.Mesh(new T.PlaneGeometry(.098,.2),luz(c,1.7));p.position.z=.0085;return G(rbox(.112,.222,.015,.012,NEG),p)};
export function planta(k=1,viva=1){const g=G(cyl(.13,.1,.22,std(viva?'#e9e2d8':'#8d6a55',.6),0,.11,0));for(let i=0;i<11;i++){const a=i*2.4,o=esc(sph(.055,std(viva?(i%2?'#2f8a4a':'#49a85c'):(i%2?'#6b5a34':'#80683c'),.55),0,0,0,10),1,(viva?3.6:2.4)*k,.32);const p=new T.Group();o.position.y=.19*k;p.add(o);p.position.y=.2;const q=viva?.6:1.35;p.rotation.set(Math.cos(a)*q,a,Math.sin(a)*q);g.add(p)}return g}
export function mesa(w=1.5){const g=G(rbox(w,.05,.66,.015,MAD2,0,.74,0));for(const s of[-1,1])g.add(rbox(.05,.72,.05,.01,NEG,s*(w/2-.08),.36,.26),rbox(.05,.72,.05,.01,NEG,s*(w/2-.08),.36,-.26));g.add(rbox(w-.2,.3,.02,.008,MAD2,0,.56,-.2));return g}
export const silla=c=>G(rbox(.5,.08,.48,.035,std(c,.55),0,.47,0),rbox(.48,.62,.08,.04,std(c,.55),0,.88,-.27),cyl(.03,.03,.4,PLA,0,.24,0,14),cyl(.26,.28,.03,NEG,0,.05,0,24));
export function sofa(c='#55618a'){const m=ropa(c),g=G(rbox(1.7,.3,.8,.1,m,0,.26,0),rbox(1.7,.72,.26,.12,m,0,.66,-.36));for(const s of[-1,1])g.add(rbox(.24,.5,.82,.11,m,s*.86,.4,0),rbox(.72,.16,.66,.07,m,s*.37,.44,.05),rbox(.7,.46,.18,.08,m,s*.37,.74,-.24));const c1=rbox(.36,.32,.14,.07,ropa('#c98a3a'),.56,.66,-.06);c1.rotation.set(-.3,.1,.3);g.add(c1);return g}
export function cuarto(root,o){const O={};const iz=o.lado<0;
 const mp=new T.MeshStandardMaterial({map:PI_.map,bumpMap:PI_.bump,bumpScale:2,roughnessMap:PI_.rou,roughness:1,color:iz?'#8a7c86':'#fff'});const p=new T.Mesh(new T.PlaneGeometry(8,12),mp);p.rotation.x=-PI/2;p.position.z=2;p.receiveShadow=true;root.add(p);
 const mw=O.mw=new T.MeshStandardMaterial({color:iz?'#5c5e74':'#e3b27c',roughness:.92,bumpMap:YE,bumpScale:1.6}),zo=std(iz?'#3b3d57':'#fff6ea',.6);
 const pa=(...a)=>{const b=box(...a);b.castShadow=false;root.add(b);return b};pa(8,5.6,.15,mw,0,2.8,-2.4);pa(.15,5.6,12,mw,-3.2,2.8,2);pa(.15,5.6,12,mw,3.2,2.8,2);pa(8,.15,12,std(iz?'#3f415c':'#fff3e2',.9),0,5.0,2);pa(8,.18,.04,zo,0,.09,-2.3);
 // ventana
 const vx=iz?1.75:-1.75,ve=O.vent=new T.MeshBasicMaterial({color:iz?'#5d6fb0':'#fff0cf'});const v=new T.Mesh(new T.PlaneGeometry(1.2,1.6),ve);v.position.set(vx,2.35,-2.31);root.add(v);const fr=std(iz?'#2e3048':'#fffaf2',.5);root.add(box(1.34,.09,.1,fr,vx,3.18,-2.29),box(1.42,.1,.2,fr,vx,1.52,-2.25),box(.09,1.7,.1,fr,vx-.63,2.35,-2.29),box(.09,1.7,.1,fr,vx+.63,2.35,-2.29),box(.05,1.6,.06,fr,vx,2.35,-2.29),box(1.2,.05,.06,fr,vx,2.35,-2.29));
 // lámpara colgante
 const li=O.li=luz(iz?'#ffcf96':'#ffe3b4',iz?1.5:5);root.add(cyl(.008,.008,1.7,NEG,0,4.2,-.9,6),lat([[.03,.2],[.09,.17],[.26,0],[.25,-.01],[.07,.14]],iz?std('#4a4d6b',.4):std(RED,.35),0,3.3,-.9),sph(.075,li,0,3.33,-.9,14));
 const s=O.sol=new T.SpotLight(iz?'#c6d0ff':'#ffe0b0',iz?58:74,15,.6,.7,1.7);s.position.set(iz?1.9:-2.1,4.4,5);s.target.position.set(0,.9,-.3);s.castShadow=true;s.shadow.mapSize.set(1024,1024);s.shadow.bias=-.0006;s.shadow.normalBias=.03;s.shadow.camera.near=1;s.shadow.camera.far=13;root.add(s,s.target);
 const a=O.p1=new T.PointLight(iz?'#a49cf0':'#ffbf7a',iz?6:9,8,1.6);a.position.set(0,2.9,-.7);root.add(a);const b=O.p2=new T.PointLight(iz?'#8ec5ff':'#ffd7a6',0,2.6,1.5);root.add(b);const r=O.rim=new T.DirectionalLight(iz?'#8fa4ff':'#fff0d0',iz?1.1:1.2);r.position.set(iz?2:-2,3,-2);root.add(r);
 return O}
export function telarana(){const t=tex(256,256,(g)=>{g.strokeStyle='rgba(240,240,255,.75)';g.lineWidth=1.6;const R=7;for(let i=0;i<=R;i++){const a=i/R*PI/2;g.beginPath();g.moveTo(0,0);g.lineTo(Math.cos(a)*250,Math.sin(a)*250);g.stroke()}for(let k=1;k<7;k++){g.beginPath();for(let i=0;i<=R;i++){const a=i/R*PI/2,r=k*36;const x=Math.cos(a)*r,y=Math.sin(a)*r;if(!i)g.moveTo(x,y);else{const m=(i-.5)/R*PI/2;g.quadraticCurveTo(Math.cos(m)*r*.86,Math.sin(m)*r*.86,x,y)}}g.stroke()}});t.up(1);return t}
