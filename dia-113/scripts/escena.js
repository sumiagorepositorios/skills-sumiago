import * as T from 'three';
import {dibujar,ponerQR} from './tarjeta.js';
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
function person({shirt='#e10600',pants='#26324a',skin='#d99a6c',hair='#2a1a12',tie,hat,chef,apron,largo}={}){const g=new T.Group();
 const leg=s=>{const l=G(box(.22,.72,.26,pants,0,-.34),box(.24,.12,.38,'#fff',0,-.66,.05));l.position.set(.15*s,.72,0);return l};const ll=leg(-1),rl=leg(1);
 const body=G(rbox(.68,.8,.42,.14,shirt,0,1.08));if(tie)body.add(box(.12,.5,.04,tie,0,1.18,.215),box(.3,.2,.03,'#fff',0,1.4,.2));
 const head=G(rbox(.56,.56,.52,.18,skin,0,0),box(.07,.1,.03,'#1a1210',-.13,.02,.265),box(.07,.1,.03,'#1a1210',.13,.02,.265));
 if(chef)head.add(cyl(.3,.3,.26,'#fff',0,.36),cyl(.42,.34,.3,'#fff',0,.6),rbox(.6,.16,.56,.07,hair,0,.2,-.03));else if(hat)head.add(cyl(.52,.52,.06,'#f2e2a8',0,.2),cyl(.27,.31,.34,'#f2e2a8',0,.38),cyl(.315,.325,.09,'#e10600',0,.27));else head.add(rbox(.62,.26,.58,.11,hair,0,.24,-.03));
 if(apron)body.add(rbox(.5,.72,.06,.03,apron,0,.98,.215),box(.34,.05,.03,'#fff',0,.92,.26));if(largo)head.add(rbox(.66,.8,.2,.09,hair,0,-.12,-.26),box(.12,.62,.4,hair,-.3,-.1,-.08),box(.12,.62,.4,hair,.3,-.1,-.08));
 head.position.y=1.8;const mouth=box(.2,.05,.03,'#7a2a20',0,-.14,.265);head.add(mouth);
 const arm=s=>{const a=G(rbox(.2,.62,.22,.08,shirt,0,-.24),sph(.12,skin,0,-.6));a.position.set(.44*s,1.38,0);return a};const la=arm(-1),ra=arm(1);
 g.add(ll,rl,body,head,la,ra);Object.assign(g.userData,{la,ra,ll,rl,head,body,mouth});g.scale.setScalar(1.75);return g}
function phoneB(draw,h=7){const w=h*.5;const tx=new Tex(540,1080,draw);const g=G(rbox(w,h,.35,.17,'#15161a',0,h/2),plane(w*.93,h*.955,tx,0,h/2,.185));g.userData.tx=tx;return g}
function coin(){const c=cyl(.42,.42,.1,m('#ffc02e','#4a2f00'));c.add(cyl(.3,.3,.13,m('#ffdc6b','#4a2f00')));c.children[0].castShadow=false;return c}

// ---- mundo
const PI=Math.PI,LP=2*PI/TOT;
const root=new T.Group();S.add(root);const B=i=>i?L[i].s-.16:-9,E=TOT+9;
const items=[];const add=(o,a,b,o2={})=>{root.add(o);items.push({o,r:[[a,b]],s:o.scale.x,y:o.position.y,...o2});return o};
const noSh=o=>{o.traverse(q=>{if(q.isMesh)q.castShadow=false});return o};
const disc=noSh(G(cyl(9,9,.4,'#ffffff',0,-.21,0,64),cyl(9.2,8.9,.9,RED,0,-.85,0,64),cyl(7.4,7.4,.02,'#ffe3df',0,0,0,64)));root.add(disc);
const walk=(q,ph,k=1)=>{const u=q.userData,s=Math.sin(ph)*.75*k;u.ll.rotation.x=s;u.rl.rotation.x=-s;u.la.rotation.x=-s;u.ra.rotation.x=s;q.position.y+=Math.abs(Math.cos(ph))*.12*k};
const rest=q=>{const u=q.userData;for(const k of['ll','rl','la','ra','head','body'])u[k].rotation.set(0,0,0);u.mouth.scale.set(1,1,1);u.la.rotation.z=-.1;u.ra.rotation.z=.1};
const HOP=(t,f=8,h=.6)=>Math.abs(Math.sin(t*f))*h;
const cheer=(q,t,h=.6)=>{const u=q.userData;u.mouth.scale.set(1.2,2.6,1);u.la.rotation.z=-2.6;u.ra.rotation.z=2.6;q.position.y+=HOP(t,8,h)};
const hold=q=>{q.userData.ra.rotation.x=-1.45;q.userData.ra.rotation.z=-.15};
const mini=(q,c='#15161a')=>{q.userData.ra.add(box(.34,.62,.07,c,0,-.74,.16),box(.29,.54,.02,m('#bfe9ff','#5b8fa8'),0,-.74,.2));return q};
const EM=(g,e,x,y,s)=>{g.font=`${s}px "Noto Color Emoji"`;g.textAlign='center';g.textBaseline='middle';g.fillStyle='#000';g.fillText(e,x,y)};
// logos y fotos de los negocios de ejemplo
const ico=(e,a,b)=>{const c=cv(600,600),g=c.getContext('2d'),r=g.createLinearGradient(0,0,600,600);r.addColorStop(0,a);r.addColorStop(1,b);g.fillStyle=r;g.fillRect(0,0,600,600);g.fillStyle='rgba(255,255,255,.92)';g.beginPath();g.arc(300,300,215,0,7);g.fill();EM(g,e,300,318,250);return c};
// datos de cada tarjeta (la dibuja el mismo código de Mi Tarjeta NFC)
const NEG={};
const setNeg=()=>{const z={v:false,forma:'redonda',tel:'',lugar:'',logo:null};
 NEG.rest={...z,modelo:'clasico',color:'#e10600',nombre:'La Sazón de Luis',desc:'Comida casera, almuerzos y domicilios',enlace:'Restaurante',foto:ico('🍲','#ffb347','#e10600')};
 NEG.barb={...z,modelo:'premium',color:'#e10600',nombre:'Barbería Andrés',desc:'Cortes, barbas y cejas con cita previa',enlace:'Barbería',foto:ico('💈','#3b4cca','#0a0a0a')};
 NEG.unas={...z,modelo:'comercial',color:'#db2777',nombre:'Carla Nails & Spa',desc:'Uñas, manicure y spa',enlace:'Salón de uñas',foto:ico('💅','#ffc1dc','#db2777')};
 NEG.tuyo={...z,modelo:'clasico',color:'#71717a',nombre:'',desc:'',enlace:'',foto:null}};
function carta(w=6){const h=w*55/85;const f=new Tex(1360,880,(g,W,H,d)=>g.drawImage(dibujar(d,'frente',16,0),0,0,W,H)),b=new Tex(1360,880,(g,W,H,d)=>g.drawImage(dibujar(d,'reverso',16,0),0,0,W,H));
 const bk=plane(w,h,b,0,0,-.055);bk.rotation.y=PI;const q=G(rbox(w+.05,h+.05,.1,.045,'#ffffff'),plane(w,h,f,0,0,.055),bk);q.userData={f,b,h};return q}
const poner=(c,k,d)=>{c.userData.f.up(k,d);c.userData.b.up(k,d)};
const wv=[0,1,2].map(()=>{const o=new T.Mesh(new T.RingGeometry(.86,1,48),new T.MeshBasicMaterial({color:'#ffffff',transparent:true,side:2,depthTest:false}));o.renderOrder=9;o.visible=false;root.add(o);return o});
let wON=null;const ondas=(t,a,b,x,y,z,r=2.6)=>{if(t>=a&&t<b)wON=[t-a,x,y,z,r]};
const bub=(s,e,c='#ffffff',fc='#17131c')=>{const t=new Tex(760,300,(g,w,h)=>{rr(g,10,10,w-20,h-70,60,c);g.beginPath();g.moveTo(150,h-70);g.lineTo(130,h-8);g.lineTo(230,h-70);g.fillStyle=c;g.fill();if(e)EM(g,e,120,128,120);txt(g,s,e?w/2+70:w/2,128,s.length>10?72:92,fc)});TXS.push(t);return plane(3.8,1.5,t)};
const TXS=[];
const letrero=(s,c=RED)=>{const t=new Tex(1000,210,(g,w,h)=>{rr(g,0,0,w,h,40,c);rr(g,13,13,w-26,h-26,30,'#fff');txt(g,s,w/2,h/2+8,s.length>10?118:136,c)});TXS.push(t);return t};
function local(nom,c1,pared,puerta,c2='#ffffff'){const g=G(box(6.6,4.6,3,pared,0,2.3),box(1.7,3.1,.12,puerta,-1.9,1.55,1.52),sph(.1,m('#ffc02e','#4a2f00'),-1.3,1.6,1.66),box(3,2,.12,'#8fdcff',1.2,2.3,1.52),box(3.2,.18,.34,'#fff',1.2,1.2,1.6),box(7,.35,3.3,c1,0,4.75),plane(6.2,1.3,letrero(nom,c1),0,5.9,1.2),box(.14,.8,.14,'#555',-2.2,5.2,1.1),box(.14,.8,.14,'#555',2.2,5.2,1.1));for(let i=0;i<9;i++){const a=box(.76,.12,1.5,i%2?c2:c1,-3.04+i*.76,3.85,2.1);a.rotation.x=.45;g.add(a)}return g}
const mesa=(r=1.7,h=1.9,c='#ffffff')=>G(cyl(r,r,.16,c,0,h,0,40),cyl(.14,.14,h,'#8a5a3c',0,h/2),cyl(.75,.85,.12,'#8a5a3c',0,.06));
const LUIS={shirt:'#ffffff',pants:'#2b2f3a',skin:'#e0a77c',hair:'#2a1a12',chef:1,apron:RED},AND={shirt:'#17181c',pants:'#2b2f3a',skin:'#d99a6c',hair:'#17110d',apron:'#3b4cca'},CAR={shirt:'#ff7ab3',pants:'#7a2a5a',skin:'#f0bd94',hair:'#6b3416',largo:1,apron:'#ffffff'};
// S0 volantes a la basura
add(pos(local('RESTAURANTE',RED,'#ffe2b0','#8a4b22'),0,0,-3.4),B(0),B(1));
const luis0=add(pos(person(LUIS),-3.3,0,1.6,.5),B(0),B(1));
const vT=new Tex(300,400,(g,w,h)=>{rr(g,0,0,w,h,10,'#fff');rr(g,0,0,w,92,0,RED);txt(g,'MENÚ',w/2,50,64);for(let i=0;i<5;i++)rr(g,34,130+i*50,i%2?170:230,20,8,'#cfcfd8')});vT.mat.side=2;
const tacho=add(pos(G(cyl(1.35,1.1,2.3,'#5b6478',0,1.15,0,28),cyl(1.45,1.45,.2,'#434b5e',0,2.32,0,28),cyl(1.22,1.22,.04,'#20242f',0,2.43,0,28)),2.3,0,3),at(0,'sabes')-.15,B(1),{d:5});
const vol=[];for(let i=0;i<84;i++){const q=new T.Mesh(new T.PlaneGeometry(.62,.83),vT.mat);q.visible=false;q.castShadow=true;root.add(q);const a=rnd()*2*PI,r=2+rnd()*5.6;vol.push({q,x:Math.cos(a)*r,z:Math.sin(a)*r*.75+1.6,h:4+rnd()*5,d:rnd()*1.0,r:rnd()*6,e:rnd()})}
// S1 y S2 restaurante con tarjetas
const T1=at(1,'el')-.12;
const mes=[[-3.7,-1.2],[0,1.4],[3.7,-1.2]].map(([x,z],i)=>add(pos(mesa(),x,0,z),at(1,'cambio')+i*.08,T1,{d:3}));
const luis1=add(pos(person(LUIS),0,0,-2.2),B(1),T1);
const cM=[0,1,2].map(i=>{const c=carta(2.7);c.rotation.x=-.18;return add(pos(c,[-3.7,0,3.7][i],3.1,[-1.2,1.4,-1.2][i]),at(1,'sola')+i*.22,T1,{d:4})});
const mT=add(pos(mesa(2.6,1.9),0,0,.4),T1,B(2)),cT=add(pos(carta(4),-.7,3.4,.4,.2),T1,B(2),{d:2});
const cli1=add(pos(mini(person({shirt:'#2f6fc4',hair:'#1c120c'})),3.6,0,1.2,-1),T1,B(2));
const ACT=(t,a)=>back(p(t,a,.3));
const barra=(g,w,h,tit,c)=>{rr(g,0,0,w,h,56,'#fff');rr(g,0,0,w,190,[56,56,0,0],c);txt(g,tit,w/2,112,tit.length>13?54:62)};
const boton=(g,s,y,c,z=1,w=470)=>{g.save();g.translate(270,y);g.scale(z,z);rr(g,-w/2,-60,w,120,44,c);txt(g,s,0,5,s.length>16?42:50);g.restore()};
const PLAT=[['🍲','Sancocho','COP 18.000'],['🍗','Pollo asado','COP 22.000'],['🥗','Ensalada','COP 14.000'],['🍰','Postre','COP 9.000']];
const menuS=(g,w,h,o)=>{barra(g,w,h,'La Sazón de Luis',RED);PLAT.forEach(([e,n,pr],i)=>{const k=ACT(o.t,o.a+i*.12);if(k<=0)return;g.save();g.translate(w/2,290+i*158);g.scale(k,k);rr(g,-235,-68,470,136,28,o.s===i?'#ffe0dd':'#f4f4f6');EM(g,e,-170,4,84);txt(g,n,-105,-22,44,'#17181c','left');txt(g,pr,-105,34,34,'#71717a','left');g.restore()});
 boton(g,o.ok?'¡Pedido enviado!':'Pedir por WhatsApp',960,'#17a34a',o.w)};
const f1=add(pos(phoneB(menuS,8.2),1,0,2.6,-.12),at(1,'aparece')-.15,B(2),{d:5});
const f2=add(pos(phoneB(menuS,8.8),0,0,-.6),B(2),B(3),{d:3}),cli2=add(pos(person({shirt:'#2f6fc4',hair:'#1c120c'}),-3.4,0,2.4,.4),B(2),B(3));
const loc2=pos(local('RESTAURANTE',RED,'#ffe2b0','#8a4b22'),0,0,0);root.add(loc2);
// S3 barbería
const barbP=noSh(G(cyl(.55,.55,.35,'#c9ccd6',0,.2),cyl(.42,.42,3.4,'#ffffff',0,2),cyl(.55,.55,.35,'#c9ccd6',0,3.85),sph(.42,'#fff',0,4.3)));const tir=[];for(let i=0;i<9;i++){const b=box(.12,.5,.9,i%2?'#3b4cca':RED,0,.7+i*.36,0);tir.push(b);barbP.add(b)}
const poste=G(cyl(.55,.55,.35,'#c9ccd6',0,.2),sph(.42,'#fff',0,4.4),cyl(.55,.55,.35,'#c9ccd6',0,4));const pT=new Tex(256,512,(g,w,h)=>{g.fillStyle='#fff';g.fillRect(0,0,w,h);for(let i=-3;i<6;i++){g.fillStyle=i%2?'#3b4cca':RED;g.beginPath();g.moveTo(0,i*128+60);g.lineTo(w,i*128-68);g.lineTo(w,i*128-14);g.lineTo(0,i*128+114);g.fill()}});pT.t.wrapS=pT.t.wrapT=T.RepeatWrapping;poste.add(new T.Mesh(new T.CylinderGeometry(.44,.44,3.6,24),pT.mat));poste.children[3].position.y=2.1;
add(pos(local('BARBERÍA','#3b4cca','#dfe6ff','#17181c'),0,0,-3.6),B(3),at(3,'pero')-.1);add(pos(poste,4.5,0,.2),B(3),at(3,'pero')-.1,{d:4});
const and3=add(pos(person(AND),-3.2,0,1.8,.5),B(3),at(3,'pero')-.1),cl3=[0,1].map(i=>add(pos(person({shirt:['#ffb400','#2fa85a'][i],hair:['#5a3517','#111'][i],skin:['#f0bd94','#a86b42'][i]}),[.2,2.6][i],0,2.4,[.1,-.3][i]),at(3,'los')-.1+i*.15,at(3,'pero')-.1,{d:3}));
const TS=at(3,'pero')-.1;const calT=new Tex(700,700,(g,w,h,n)=>{rr(g,0,0,w,h,50,'#fff');rr(g,0,0,w,170,[50,50,0,0],RED);txt(g,'1 SEMANA',w/2,92,92);for(let i=0;i<7;i++){const x=60+(i%4)*150,y=230+Math.floor(i/4)*200;rr(g,x,y,130,170,24,'#f0f0f3');if(n>i){g.strokeStyle=RED;g.lineWidth=20;g.lineCap='round';g.beginPath();g.moveTo(x+30,y+50);g.lineTo(x+100,y+120);g.moveTo(x+100,y+50);g.lineTo(x+30,y+120);g.stroke()}else txt(g,String(i+1),x+65,y+90,80,'#17181c')}});
const cal=add(pos(G(rbox(4.4,4.4,.35,.16,'#c9ccd6'),plane(4.2,4.2,calT,0,0,.19)),-1.2,6.9,-1.6,.12),TS,B(4),{d:4});
const olv=add(pos(mini(person({shirt:'#ffb400',hair:'#7a4a22',skin:'#f0bd94'})),.6,0,2.4,.1),TS,B(4));
const bNum=add(pos(bub('¿Su número?','🤔'),1.9,5.1,2),at(3,'nadie')-.1,B(4),{f:1});
// S4 barbería con tarjeta
const and4=add(pos(person(AND),-2.7,0,1.4,1.1),B(4),at(4,'un')-.1),cl4=add(pos(person({shirt:'#ffb400',hair:'#2a1a12',skin:'#f0bd94'}),2.7,0,1.4,-1.1),B(4),at(4,'un')-.1),c4=add(pos(carta(3.6),-2.4,3.4,2),at(4,'corte')-.1,at(4,'un')-.1);
const T4=at(4,'un')-.1,c4b=add(pos(carta(5.2),0,3,2.6,.18),T4,at(4,'cliente')+.25,{d:2});c4b.rotation.x=-.5;
const citaS=(g,w,h,o)=>{barra(g,w,h,'Barbería Andrés','#17181c');EM(g,'💈',w/2,300,130);txt(g,'Agenda tu cita',w/2,425,56,'#17181c');for(let i=0;i<12;i++){const x=46+(i%4)*114,y=480+Math.floor(i/4)*104;const s=o.d&&i===6;rr(g,x,y,100,90,20,s?RED:'#f0f0f3');txt(g,String(i+12),x+50,y+48,44,s?'#fff':'#17181c')}boton(g,o.ok?'✓ Cita lista':'Agendar',920,o.ok?'#17a34a':RED,o.w)};
const f4=add(pos(phoneB(citaS,8.6),.2,0,-.4,-.12),at(4,'cliente')-.15,B(5),{d:5});
// S5 like
const heartS=new T.Shape();heartS.moveTo(0,-1);heartS.bezierCurveTo(-1.9,.3,-1.1,1.5,0,.65);heartS.bezierCurveTo(1.1,1.5,1.9,.3,0,-1);const hgeo=new T.ExtrudeGeometry(heartS,{depth:.35,bevelSize:.12,bevelThickness:.12,bevelSegments:3});hgeo.center();const hm=m('#ff1f1a','#5a0000');
const heart=add(pos(G(new T.Mesh(hgeo,hm)),.9,6,-.5),B(5),B(6),{});heart.scale.setScalar(2.3);items[items.length-1].s=2.3;
const hs=[];for(let i=0;i<34;i++){const q=new T.Mesh(hgeo,hm);q.visible=false;root.add(q);hs.push({q,x:(rnd()-.5)*10,z:(rnd()-.5)*4+2,d:rnd()*.8,v:4+rnd()*3,s:.25+rnd()*.3})}
// S6 uñas
const ESM=['#e10600','#ff5a9c','#8a4dff','#12bfae','#ffb400','#ff7a1f'];const esmalte=c=>G(cyl(.34,.34,.62,c,0,.31),cyl(.15,.17,.6,'#17181c',0,.9));
const T6=at(6,'le')-.12;add(pos(local('UÑAS Y SPA','#db2777','#ffe1ee','#8a4dff'),0,0,-3.6),B(6),T6);
const mU=G(rbox(5,.2,1.9,.08,'#ffffff',0,1.75),box(.2,1.7,.2,'#db2777',-2.2,.85),box(.2,1.7,.2,'#db2777',2.2,.85));ESM.forEach((c,i)=>{const e=esmalte(c);e.position.set(-2+i*.8,1.85,.1);mU.add(e)});
add(pos(mU,1.6,0,2.4),B(6),T6,{d:3});const car6=add(pos(person(CAR),-2.6,0,2.2,.3),B(6),T6);
const chatS=(g,w,h,o)=>{barra(g,w,h,'Mensajes','#db2777');['¿Me envías fotos?','¿Tienes diseños?','¿Fotos de uñas?','¿Y más modelos?','¿Me mandas otra?'].forEach((s,i)=>{const k=ACT(o.t,o.a+i*.33);if(k<=0)return;g.save();g.translate(30,260+i*158);g.scale(k,k);rr(g,0,0,440,120,34,'#ffe1ee');txt(g,s,220,64,44,'#17181c');g.restore();rr(g,452,238+i*158,64,64,32,RED);txt(g,String(i+3),484,272+i*158,40)})};
const f6=add(pos(phoneB(chatS,8.6),1.3,0,-1,-.12),T6,B(7),{d:4}),car6b=add(pos(person(CAR),-3,0,2.4,.4),T6,B(7));
const unasT=[0,1,2,3,4,5].map(i=>{const t=new Tex(360,440,(g,w,h)=>{rr(g,0,0,w,h,30,'#fff');rr(g,20,20,w-40,330,20,['#ffe1ee','#efe3ff','#dff6f2','#fff0cf','#ffe3d6','#e4ecff'][i]);dedos(g,w/2,190,1.05,ESM[i],i);txt(g,'Diseño '+(i+1),w/2,398,48,'#17181c')});TXS.push(t);t.mat.side=2;return t});
function dedos(g,x,y,k,c,i){g.save();g.translate(x,y);g.scale(k,k);for(let j=0;j<4;j++){const dx=-90+j*60,dy=[18,-14,-20,6][j];rr(g,dx-24,dy-20,48,170,24,['#f0bd94','#d99a6c','#a86b42'][i%3]);rr(g,dx-19,dy-78,38,92,[19,19,14,14],c);rr(g,dx-10,dy-66,8,44,4,'rgba(255,255,255,.65)');if(i%2){g.fillStyle='#fff';g.beginPath();g.arc(dx+6,dy-20,6,0,7);g.fill()}}g.restore()}
const fotos=[0,1,2,3,4,5].map(i=>{const q=plane(1.9,2.32,unasT[i]);q.visible=false;root.add(q);return q});
// S7 spa con tarjeta
const T7=at(7,'clienta')-.15;const c7=add(pos(carta(4.5),-.7,3.9,1.6,.15),B(7),T7,{d:2}),car7=add(pos(person(CAR),-2.6,0,-.6,.5),B(7),T7),cl7=add(pos(mini(person({shirt:'#8a4dff',hair:'#1c120c',skin:'#a86b42',largo:1})),3.7,0,1.8,-.9),B(7),T7);
const catS=(g,w,h,o)=>{barra(g,w,h,'Carla Nails','#db2777');for(let i=0;i<6;i++){const k=ACT(o.t,o.a+i*.09);if(k<=0)continue;g.save();g.translate(148+(i%2)*244,330+Math.floor(i/2)*224);g.scale(k,k);rr(g,-112,-104,224,208,26,['#ffe1ee','#efe3ff','#dff6f2','#fff0cf','#ffe3d6','#e4ecff'][i]);dedos(g,0,8,.68,ESM[i],i);g.restore()}boton(g,'Compartir',962,RED,o.w)};
const f7=add(pos(phoneB(catS,8.8),0,0,-.6),T7,B(8),{d:5});
const ami=[0,1,2,3].map(i=>add(pos(mini(person({shirt:['#ffb400','#2fa85a','#ff5a9c','#2f6fc4'][i],hair:['#111','#b9803a','#5a3517','#2a1a12'][i],skin:['#d99a6c','#f0bd94','#7a4a2c','#e0a77c'][i],largo:1})),[-4.6,-2.6,2.6,4.6][i],0,[1.6,3.4,3.4,1.6][i],[.5,.25,-.25,-.5][i]),at(7,'comparte')-.1+i*.1,B(8),{d:3}));
// S8 la tarjeta, paso a paso
const T8=at(8,'la')-.15,T8b=at(8,'la',1)-.12;const c8=add(pos(carta(8),0,5,0),B(8),T8b,{d:3});
const imp=G(rbox(6.4,2.6,3.6,.3,'#ffffff',0,1.3),rbox(5.4,.5,.4,.1,'#2b2f3a',0,1.3,1.75),rbox(5.2,1.9,.3,.1,'#e7e8ee',0,3,-1.2),sph(.16,m('#22c55e','#0b5a25'),2.5,2.1,1.82));imp.children[2].rotation.x=-.25;add(pos(imp,0,0,-1.6),T8b,at(8,'le')-.1,{d:4});
const c8p=pos(carta(4.6),0,1.3,.4);c8p.rotation.x=-PI/2+.12;root.add(c8p);
const c8r=add(pos(carta(8),0,5,0,PI),at(8,'le')-.1,B(9),{d:2});
const chipT=new Tex(500,500,(g,w)=>{const c=w/2;g.fillStyle='#fff';g.beginPath();g.arc(c,c,245,0,7);g.fill();g.strokeStyle='#c98a2b';g.lineWidth=11;for(let r=225;r>110;r-=26){g.beginPath();g.arc(c,c,r,0,7);g.stroke()}rr(g,c-40,c-40,80,80,12,'#2b2f3a');txt(g,'NFC',c,c+92,50,RED)});
const chip=new T.Mesh(new T.CircleGeometry(1.42,48),chipT.mat);chip.visible=false;root.add(chip);
// S9 QR
const T9=at(9,'escanea')-.15;const sinS=(g,w,h,o)=>{rr(g,0,0,w,h,56,o.q?'#17181c':'#eaf3ff');if(!o.q){g.save();g.translate(w/2-40,400);g.strokeStyle='#9aa0b4';g.fillStyle='#9aa0b4';g.lineWidth=34;g.lineCap='round';g.beginPath();g.arc(-80,0,20,0,7);g.fill();[80,150,220].forEach(r=>{g.beginPath();g.arc(-80,0,r,-.75,.75);g.stroke()});g.restore();txt(g,'SIN NFC',w/2,740,92,'#71717a');const k=p(o.t,at(9,'no'),.25);if(k>0){g.strokeStyle=RED;g.lineWidth=44;g.lineCap='round';g.beginPath();g.moveTo(100,220);g.lineTo(100+340*k,220+380*k);g.stroke()}}
 else{const z=dibujar(NEG.rest,'frente',24,0),m0=24;g.save();g.beginPath();g.roundRect(24,24,w-48,h-48,40);g.clip();g.fillStyle='#fff';g.fillRect(0,0,w,h);const s=1.2,zx=2;g.translate(w/2,470);g.scale(.74,.74);g.drawImage(z,-68*m0,-18*m0);g.restore();const c=['#ffc02e','#22c55e'][o.ok?1:0];g.strokeStyle=c;g.lineWidth=18;g.lineCap='round';const a=235,y0=470;for(const[sx,sy]of[[-1,-1],[1,-1],[-1,1],[1,1]]){g.beginPath();g.moveTo(w/2+sx*a,y0+sy*(a-80));g.lineTo(w/2+sx*a,y0+sy*a);g.lineTo(w/2+sx*(a-80),y0+sy*a);g.stroke()}if(!o.ok){const y=y0-a+((o.t*1.4)%1)*2*a;rr(g,w/2-a,y,2*a,8,4,RED)}if(o.ok){rr(g,60,860,w-120,120,44,'#22c55e');txt(g,'✓ Perfil abierto',w/2,925,50)}}};
const f9=add(pos(phoneB(sinS,8.6),1.2,0,1,-.12),B(9),B(10),{d:4}),c9=add(pos(carta(4.6),-1.9,4.4,-1.6,.25),T9,B(10),{d:3}),cl9=add(pos(person({shirt:'#12bfae',hair:'#5a3517'}),-2.5,0,2.6,.5),B(9),T9);
// S10 menú
const MEN=[['🏠','Inicio'],['✅','Tareas Diarias'],['🎓','Academia'],['🪪','Mi Portada'],['📶','Mi Tarjeta NFC'],['🛒','Marketplace']];
const menS=(g,w,h,o)=>{rr(g,0,0,w,h,56,'#17181c');rr(g,60,50,w-120,150,34,'#fff');g.drawImage(img.logo,95,66,350,117);MEN.forEach(([e,s],i)=>{const y=300+i*128,on=i===3?cl((o.t-at(10,'portada'))/.2):i===4?cl((o.t-at(10,'negocio'))/.2):0;const z=1+.05*on;g.save();g.translate(w/2,y);g.scale(z,z);rr(g,-240,-54,480,108,26,on>.5?RED:'#2b2d34');EM(g,e,-188,4,52);txt(g,s,-140,5,s.length>12?44:48,'#fff','left');g.restore()})};
const f10=add(pos(phoneB(menS,9.2),0,0,-.6),B(10),B(11),{d:5});const fle=G(cyl(.22,.22,1.4,'#ffc02e',0,1.5),cyl(0,.75,1.1,'#ffc02e',0,0));fle.children[1].rotation.x=PI;const fl=add(pos(fle,3,5,1.2),at(10,'portada')-.2,B(11));fl.rotation.z=-PI/2;
// S11 cierre
const due=[LUIS,AND,CAR].map((o,i)=>add(pos(person(o),[-3.2,0,3.2][i],0,[.6,-1.2,.6][i],[.3,0,-.3][i]),B(11)+i*.12,at(11,'ve')-.12,{d:3})),cF=['rest','barb','unas'].map((k,i)=>add(pos(carta(3.3),[-2.9,0,2.9][i],[5.3,7.6,5.3][i],[1,-.4,1][i],[.2,0,-.2][i]),at(11,'estas')-.1+i*.13,at(11,'ve')-.12,{f:1,d:3}));
const T11=at(11,'ve')-.12;const perf=(g,w,h,o)=>{rr(g,0,0,w,h,60,'#fff');rr(g,0,0,w,300,[60,60,0,0],RED);g.fillStyle='#fff';g.beginPath();g.arc(w/2,300,122,0,7);g.fill();g.save();g.beginPath();g.arc(w/2,300,108,0,7);g.clip();g.fillStyle='#ffd9d5';g.fillRect(w/2-120,180,240,240);g.drawImage(img.masc,190,20,820,820,w/2-108,192,216,216);g.restore();txt(g,'Mi biografía',w/2,490,64,'#17181c');const z=1+.06*Math.sin(o.t*11);g.save();g.translate(w/2,620);g.scale(z,z);rr(g,-230,-66,460,132,60,RED);txt(g,'sumiago.com',0,5,58);g.restore();for(let i=0;i<6;i++)rr(g,40+(i%3)*158,740+Math.floor(i/3)*158,144,144,22,['#e10600','#ffb400','#2f6fc4','#2fa85a','#ff5a9c','#8a4dff'][i])};
const p11=add(pos(phoneB(perf,9),0,0,-.8),T11,E,{d:5}),fl2=add(pos(fle.clone(),3.1,3.9,1.2),at(11,'link')-.1,E);fl2.rotation.z=-1.1;
let mas5,mas11;
const cg=new T.PlaneGeometry(.3,.46),cm=['#e10600','#ffc02e','#fff','#2fa85a','#38a6f0'].map(c=>new T.MeshBasicMaterial({color:c,side:2}));const conf=[];const CT=[[at(2,'celular')-.1,0,B(3)],[at(4,'cita')-.1,0,B(5)],[at(8,'listo')-.05,0,B(9)],[at(11,'registrate')-.05,0,E]];
for(let i=0;i<110;i++){const q=new T.Mesh(cg,cm[i%5]);q.visible=false;root.add(q);conf.push({q,x:(rnd()-.5)*11,z:(rnd()-.5)*8+1,v:9+rnd()*8,r:rnd()*9,d:rnd()*.3})}
// ---- camara: [t, giro, altura, distancia, x,y,z]
const K=[[0,.25,.12,25,-1.4,3.6,.5],[at(0,'gasto'),.1,.14,29,-.6,4.2,.5],[at(0,'volantes'),-.1,.2,34,0,4.2,.5],[at(0,'donde'),.05,.24,31,.8,3.2,1.5],[at(0,'basura'),.15,.26,24,2,2.8,2.8],[L[0].e+.1,.2,.28,23,2.1,2.7,2.8],
[at(1,'don'),-.2,.14,29,0,3.4,0],[at(1,'sola'),.12,.24,38,0,3.4,0],[at(1,'mesa'),.05,.2,37,0,3.2,0],[T1+.05,.25,.16,27,.3,3.4,.6],[at(1,'telefono')+.2,.05,.14,25,.5,3.6,.8],[at(1,'aparece'),0,.12,27,.6,4,1],[L[1].e,-.08,.12,29,.6,4.1,1],
[at(2,'platos'),.12,.1,29,0,4.2,0],[at(2,'whatsapp'),-.05,.1,27,0,4.2,0],[at(2,'lleva'),-.15,.16,36,.4,4.5,0],[L[2].e,.05,.12,31,0,4.4,0],
[at(3,'barberia'),.2,.13,31,.2,3.8,0],[at(3,'felices'),-.05,.14,33,.2,3.8,0],[TS+.05,-.15,.12,31,.1,4.4,0],[at(3,'numero'),.12,.1,27,.7,4.2,.6],[L[3].e,.15,.1,27,.8,4.2,.6],
[at(4,'despues'),-.2,.13,27,0,3,1],[at(4,'entrega'),0,.12,25,0,3.1,1.2],[at(4,'tarjeta')+.2,.12,.12,24,.4,3.2,1.4],[T4+.1,.15,.24,28,0,3.4,1.8],[at(4,'cliente')+.2,0,.15,32,.1,4.1,.4],[at(4,'proxima'),-.1,.1,29,.2,4.2,0],[L[4].e,-.12,.1,28,.2,4.2,0],
[at(5,'gusta'),.15,.16,35,0,4.4,0],[at(5,'like')+.1,-.05,.13,32,0,4.6,0],[L[5].e,-.1,.13,33,0,4.6,0],
[at(6,'carla')+.1,-.2,.14,32,.2,3.6,0],[at(6,'spa'),.1,.15,30,.2,3.4,.4],[T6+.1,.18,.13,33,0,4.2,0],[at(6,'dia'),0,.1,30,.2,4.3,0],[L[6].e,-.12,.12,33,.3,4.6,0],
[at(7,'acerca'),.2,.14,29,0,3.6,1],[at(7,'tarjeta')+.3,.05,.12,26,.3,3.7,1.2],[T7+.2,0,.12,31,0,4.3,0],[at(7,'catalogo'),-.08,.1,28,0,4.3,0],[at(7,'comparte'),.1,.18,36,0,4.2,.6],[L[7].e,-.05,.17,37,0,4.3,.6],
[at(8,'llama'),.2,.08,30,0,4.9,0],[at(8,'sumiago'),-.12,.08,27,0,4.9,0],[at(8,'logo'),.1,.06,25,0,4.9,0],[at(8,'datos'),-.1,.06,25.5,0,4.9,0],[T8b+.15,.2,.24,27,0,2.6,.8],[at(8,'le')-.12,.05,.26,26,0,2.4,1.4],[at(8,'pegas'),.12,.06,27,0,4.9,0],[at(8,'listo'),-.08,.08,29,0,4.8,0],[L[8].e,-.1,.08,30,0,4.8,0],
[at(9,'telefono'),.15,.12,31,.2,4.2,.5],[at(9,'nfc'),0,.1,29,.5,4.3,.8],[T9+.2,.05,.1,30,.2,4.3,0],[at(9,'qr'),-.05,.08,29,.5,4.4,.6],[L[9].e,-.06,.08,29,.5,4.4,.6],
[at(10,'menu'),.12,.1,31,0,4.6,0],[at(10,'portada'),-.03,.08,27,.3,4.6,0],[L[10].e,-.08,.08,26,.3,4.5,0],
[at(11,'deseas'),.15,.13,37,0,4.4,0],[at(11,'tarjetas'),-.08,.12,35,0,4.5,0],[T11+.2,.12,.14,34,0,4.5,0],[at(11,'biografia'),-.05,.1,30,.2,4.6,0],[TOT,-.1,.12,32,0,4.6,0]];
const SHK=[at(0,'basura')+.05,at(3,'nadie'),at(8,'chip')+.1];
function camAt(t){let i=0;while(i<K.length-2&&K[i+1][0]<=t)i++;const a=K[i],b=K[i+1],u=io(cl((t-a[0])/(b[0]-a[0])));let[,az,el,d,x,y,z]=a.map((v,j)=>lerp(v,b[j],u));d*=PC?.8:1.12;az+=.02*Math.sin(t*LP*9);
 let sk=0;for(const s of SHK){const k=t-s;if(k>=0&&k<.3)sk=.22*(1-k/.3)*Math.sin(k*70)}
 cam.position.set(x+Math.sin(az)*Math.cos(el)*d,y+Math.sin(el)*d+sk,z+Math.cos(az)*Math.cos(el)*d);cam.lookAt(x,y+sk,z);const gw=W*GS,gh=H*GS;cam.setViewOffset(gw,gh,PC?-gw*.18:0,PC?-gh*.02:-gh*.09,gw,gh)}
// ---- rotulos
const LB=[[at(0,'mil'),at(0,'sabes')-.1,'1.000 VOLANTES'],[at(0,'basura'),L[0].e+.2,'A LA BASURA'],[at(1,'don'),at(1,'puso')-.1,'DON LUIS, RESTAURANTE'],[at(1,'sola'),T1,'1 TARJETA POR MESA'],[at(1,'acerca'),at(1,'aparece')-.1,'ACERCA EL TELÉFONO'],[at(1,'aparece'),L[1].e+.15,'MENÚ DIGITAL'],[at(2,'pide'),at(2,'lleva')-.1,'PEDIDO POR WHATSAPP'],[at(2,'restaurante'),L[2].e+.15,'SIEMPRE CONTIGO'],
[at(3,'andres')-.1,at(3,'pero')-.1,'ANDRÉS, BARBERÍA'],[at(3,'nadie'),L[3].e+.15,'CLIENTE PERDIDO'],[at(4,'entrega'),T4,'SU TARJETA EN LA MANO'],[at(4,'toque'),at(4,'agendar')-.1,'1 TOQUE'],[at(4,'proxima'),L[4].e+.15,'PRÓXIMA CITA'],[at(5,'dale')-.1,at(5,'porque')-.05,'¿TE GUSTA? DALE LIKE'],[at(5,'porque'),L[5].e+.15,'QUÉDATE, FALTA UNA'],
[at(6,'salon')-.1,T6,'CARLA, UÑAS Y SPA'],[at(6,'fotos'),at(6,'mandaba')-.1,'¿ME MANDAS FOTOS?'],[at(6,'mandaba'),L[6].e+.15,'UNA POR UNA…'],[at(7,'acerca'),T7,'UN SOLO TOQUE'],[at(7,'catalogo')-.1,at(7,'comparte')-.15,'TODO EL CATÁLOGO'],[at(7,'comparte'),L[7].e+.15,'MÁS PERSONAS LA VEN'],
[at(8,'tarjeta'),T8,'TARJETA NFC DE SUMIAGO'],[at(8,'logo')-.1,at(8,'color')-.1,'1. TU LOGO'],[at(8,'color'),at(8,'datos')-.15,'2. TU COLOR'],[at(8,'datos')-.05,T8b,'3. TUS DATOS'],[at(8,'imprimes')-.05,at(8,'le')-.1,'4. IMPRIME'],[at(8,'pegas')-.05,at(8,'listo')-.1,'5. PEGA EL CHIP'],[at(8,'listo'),L[8].e+.2,'¡LISTA!'],
[at(9,'no'),T9,'¿SIN NFC?'],[at(9,'codigo'),L[9].e+.15,'USA EL CÓDIGO QR'],[at(10,'menu')-.1,at(10,'portada')-.15,'EN EL MENÚ DE SUMIAGO'],[at(10,'portada'),L[10].e+.15,'MI PORTADA DE NEGOCIO'],[at(11,'tarjetas')-.1,T11,'PARA TU NEGOCIO'],[at(11,'link')-.1,at(11,'registrate')-.1,'LINK EN MI BIOGRAFÍA'],[at(11,'registrate')-.05,TOT+1,'¡REGÍSTRATE!']];
const KEY=new Set(['restaurante','mil','volantes','basura','luis','jugada','tarjeta','tarjetas','telefono','menu','platos','whatsapp','celular','barberia','andres','felices','nadie','numero','corte','toque','perfil','cita','like','gusta','mejor','carla','unas','spa','fotos','catalogo','amigas','nfc','sumiago','logo','color','datos','imprimes','chip','listo','qr','escanea','portada','negocio','link','biografia','registrate']);
const CH=[];L.forEach((l,li)=>{let c=[];const push=()=>{if(c.length){CH.push({w:c,l:li});c=[]}};l.w.forEach(w=>{const n=[...c,w].map(x=>x.t).join(' ').length;if(c.length&&n>(PC?19:20))push();c.push(w);if(/[.?!:]$/.test(w.t)||/[,]$/.test(w.t)&&c.map(x=>x.t).join(' ').length>8)push()});push()});
CH.forEach((c,i)=>{c.a=c.w[0].s-.06;c.b=CH[i+1]?Math.min(CH[i+1].w[0].s-.06,(CH[i+1].l!==c.l?L[c.l].e+.25:99)):TOT+1});
const O=document.createElement('canvas');O.width=W;O.height=H;document.body.appendChild(O);const g=O.getContext('2d');
const BG=[[-9,'#d2f5ff','#27aef7'],[at(0,'sabes')-.1,'#ffe0d6','#ff6a4d'],[B(1),'#fff4b8','#ffbe0b'],[T1,'#d6ffdf','#3ccf72'],[B(2),'#ffe6bf','#ff8f2e'],[B(3),'#dcf0ff','#4d8dff'],[TS,'#dfe3f7','#8391d6'],[B(4),'#c4fff4','#10bfae'],[T4,'#fff6bd','#ffc400'],[B(5),'#ffd9e6','#ff6f9f'],[B(6),'#ffd6ea','#f7569e'],[T6,'#e6d6ff','#8b5cf6'],[B(7),'#c2ffe9','#14c08a'],[T7,'#ffd0e4','#ff5c9d'],[B(8),'#c8f1ff','#2a9df5'],[at(8,'color')-.05,'#fff3ad','#ffbf1a'],[T8b,'#d9ceff','#7a52f5'],[at(8,'le')-.1,'#d6ffdf','#3ccf72'],[B(9),'#dfe3f7','#8391d6'],[T9,'#ffe08a','#ff9d1c'],[B(10),'#c4f8ff','#08b4d6'],[B(11),'#fff4b8','#ffbe0b'],[T11,'#ffd9c2','#ff7a45']];
const bx=W*(PC?.68:.5),by=H*(PC?.52:.6),BR=Math.hypot(W,H);
const paint=(b,t)=>{const r=g.createRadialGradient(bx,by,40,bx,by,H*(PC?1.05:.68));r.addColorStop(0,b[1]);r.addColorStop(1,b[2]);g.fillStyle=r;g.fillRect(0,0,W,H);
 g.save();g.translate(bx,by);g.rotate(t/TOT*15*PI/6);g.fillStyle='rgba(255,255,255,.13)';for(let i=0;i<12;i++){g.rotate(PI/6);g.beginPath();g.moveTo(0,0);g.lineTo(BR,-BR*.13);g.lineTo(BR,BR*.13);g.fill()}g.restore();
 g.fillStyle='rgba(255,255,255,.2)';for(let i=0;i<9;i++){const x=(i*.137+.06)*W,y=H*1.1-((i*.31+t/TOT*1.2*(2+i%3))%1.2)*H*1.1;g.beginPath();g.arc(x,y,22+(i%4)*20,0,7);g.fill()}};
function bg(t){let i=BG.length-1;while(BG[i][0]>t)i--;const k=(t-BG[i][0])/.38;if(k<1&&i>0){paint(BG[i-1],t);g.save();g.beginPath();g.arc(bx,by,BR*io(cl(k)),0,7);g.clip();paint(BG[i],t);g.restore()}else paint(BG[i],t)}
function sub(t){const cx=PC?W*.245:W/2,cy=PC?H*.4:H*.16;const c=CH.find(c=>t>=c.a&&t<c.b);const fs=PC?66:74;
 if(c){g.font=F(fs);const sp=g.measureText(' ').width*1.2;let ws=c.w.map(w=>g.measureText(w.t).width),tw=ws.reduce((a,b)=>a+b,0)+sp*(ws.length-1);const mx=PC?W*.42:W*.86;const k=Math.min(1,mx/tw);const e=back(p(t,c.a,.16));const fo=t>TOT-.12?1-p(t,TOT-.12,.12):1;g.save();g.translate(cx,cy);g.scale(k*lerp(.8,1,e),k*lerp(.8,1,e));g.globalAlpha=p(t,c.a,.08)*fo;
  rr(g,-tw/2-38,-fs*.8,tw+76,fs*1.6,28,'#ffffff');let x=-tw/2;c.w.forEach((w,i)=>{const on=p(t,w.s-.05,.12);const key=KEY.has(nz(w.t));g.save();g.translate(x+ws[i]/2,4+(1-on)*14);const cur=t>=w.s-.05&&t<(c.w[i+1]?c.w[i+1].s-.05:c.b);const z=cur?1+.06*Math.sin(PI*p(t,w.s-.05,.22)):1;g.scale(z,z);g.globalAlpha=(.2+.8*on)*fo;txt(g,w.t,0,0,fs,key&&on>0?RED:'#17131c');g.restore();x+=ws[i]+sp});g.restore()}
 const yl=cy+(PC?124:132);
 const n=null;if(n){const f=n[3]>12?(PC?84:96):(PC?124:142),e=back(p(t,n[0],.25)),s=n[2](t);g.save();g.translate(cx,yl+(PC?26:32));g.scale(e,e);g.font=F(f);g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.lineWidth=26;g.strokeStyle='#fff';g.strokeText(s,0,0);g.fillStyle=RED;g.fillText(s,0,0);g.restore()}
 const l=!n&&LB.find(l=>t>=l[0]&&t<l[1]);if(l){const f=PC?50:54,a=out(p(t,l[0],.25)),z=1-p(t,l[1]-.1,.1);g.save();g.globalAlpha=a*z;g.font=F(f);const w=g.measureText(l[2]).width;rr(g,cx-w/2-32,yl-f*.82,w+64,f*1.62,18,RED);g.beginPath();g.rect(cx-w/2-32,yl-f*.82,(w+64)*a,f*1.62);g.clip();txt(g,l[2],cx,yl+3,f,'#fff');g.restore()}}
const spr=(q,t,a,b,h,x,z)=>{q.visible=t>=a&&t<b;if(q.visible){const k=Math.max(.01,back(p(t,a,.35)))*(1-io(p(t,b-.2,.2))+.001);q.position.set(x,.02+HOP(t,5,.15),z);q.scale.set(h*k*(1199/1312)*(1+.02*Math.sin(t*10)),h*k,1)}};

const swipe=(t,a,d=.5)=>io(p(t,a,d));
const arc=(q,A,B2,k,h)=>q.position.set(lerp(A[0],B2[0],k),lerp(A[1],B2[1],k)+Math.sin(k*PI)*h,lerp(A[2],B2[2],k));
function frame(t){wON=null;
 for(const it of items){it.o.visible=false;for(const[a,b]of it.r)if(t>=a&&t<b){const i=a<0?1:p(t,a,.38),o=p(t,b-.16,.16);if(i<=0)continue;it.o.visible=true;it.o.scale.setScalar(it.s*Math.max(.01,a<0?1:back(i))*Math.max(.01,b>TOT?1:1-io(o)));it.o.position.y=it.y+(it.d?it.d*Math.pow(1-out(i),1.4):0)+(it.f?.15*Math.sin(t*2.2):0)}}
 setSh(14);
 // S0
 if(luis0.visible){rest(luis0);const u=luis0.userData,b=at(0,'sabes');if(t<b){u.ra.rotation.z=2.2+.6*Math.sin(t*15);u.la.rotation.z=-2.2+.6*Math.sin(t*15+1);u.mouth.scale.set(1.2,2,1);luis0.position.y=HOP(t,7,.3)}else{u.head.rotation.x=.5*p(t,at(0,'terminaron'),.3);luis0.rotation.y=lerp(.5,1,p(t,b,.3));if(t>at(0,'basura')){u.la.rotation.z=-2.7;u.ra.rotation.z=2.7}}}
 if(tacho.visible&&t>at(0,'terminaron'))tacho.rotation.z=.05*Math.sin(t*38);
 vol.forEach((v,i)=>{const a=.5+v.d,k=p(t,a,1.15),b=at(0,'terminaron')-.15+v.e*.75,f=p(t,b,.5);v.q.visible=k>0&&f<1&&t<B(1);if(!v.q.visible)return;if(f<=0){arc(v.q,[-3.3,3.4,2],[v.x,.06+i*.002,v.z],out(k),v.h*.7);const z=1-k;v.q.rotation.set(-PI/2*Math.min(1,k*1.05)+z*Math.sin(t*9+v.r),z*Math.cos(t*7+v.r)*1.2,v.r)}else{arc(v.q,[v.x,.06,v.z],[2.3,2.5,3],io(f),3.6);v.q.rotation.set(t*9+v.r,t*7,v.r)}v.q.scale.setScalar(f>.8?1-(f-.8)*3:1)});
 // S1
 if(luis1.visible){rest(luis1);cheer(luis1,t,t<at(1,'puso')?.5:.15)}
 cM.forEach((c,i)=>{if(c.visible){poner(c,'r',NEG.rest);const e=1-p(t,at(1,'sola')+i*.22,.6);c.rotation.y=e*5}});
 const TAP=at(1,'telefono');
 if(cT.visible){poner(cT,'r',NEG.rest);cT.rotation.x=-.12}
 if(cli1.visible){rest(cli1);hold(cli1);const k=swipe(t,at(1,'acerca'),.5);cli1.position.x=lerp(5.2,3,k);cli1.rotation.y=-1.25;if(k<1&&k>0)walk(cli1,t*12,.7),hold(cli1);cli1.userData.mouth.scale.set(1.2,t>TAP?2.4:1,1)}
 ondas(t,TAP-.05,at(1,'aparece')+.3,1,3.9,1.3);
 if(f1.visible)f1.userData.tx.up(t,{t,a:at(1,'aparece'),w:1});
 // S2
 if(f2.visible){const w=at(2,'whatsapp')+.15;f2.userData.tx.up(t,{t,a:-5,s:t<w?Math.floor((t-B(2))*3.2)%4:-1,w:1-.12*Math.sin(PI*p(t,w-.1,.25))+(t<w?.04*Math.sin(t*12):0),ok:t>w})}
 if(cli2.visible){rest(cli2);if(t<at(2,'whatsapp'))cli2.userData.ra.rotation.x=-1.6+.2*Math.sin(t*14);else cheer(cli2,t,.5);cli2.rotation.y=t<at(2,'whatsapp')?2.2:.4}
 {const a=at(2,'lleva')-.1,k=swipe(t,at(2,'restaurante')-.05,.75);loc2.visible=t>=a&&t<B(3)&&k<.98;if(loc2.visible){const s=.62*back(p(t,a,.35))*lerp(1,.06,k);loc2.scale.setScalar(Math.max(.01,s));loc2.position.set(lerp(3.6,0,k),lerp(.05,4.2,k)+Math.sin(k*PI)*2.6,lerp(2.6,-.1,k));loc2.rotation.y=k*6-.2}}
 // S3
 pT.t.offset.y=t*.35;
 if(and3.visible){rest(and3);and3.userData.ra.rotation.z=2.3+.4*Math.sin(t*12);and3.userData.mouth.scale.set(1.2,2,1)}
 cl3.forEach((q,i)=>{if(q.visible){rest(q);if(t>at(3,'felices')-.3)cheer(q,t+i*.2,.6)}});
 if(cal.visible){calT.up(Math.floor((t-TS)*9),(t-TS)*9)}
 if(olv.visible){rest(olv);hold(olv);olv.userData.head.rotation.y=.5*Math.sin(t*7);if(t>at(3,'nadie'))olv.userData.la.rotation.z=-2.3}
 // S4
 if(and4.visible){rest(and4);rest(cl4);const e=at(4,'entrega'),k=swipe(t,e,.7);and4.userData.ra.rotation.x=t>at(4,'corte')?-1.5+1.2*p(t,e+.6,.3):-.8+.4*Math.sin(t*16);and4.userData.la.rotation.x=t<at(4,'corte')?-1.1+.3*Math.sin(t*13):0;cl4.userData.la.rotation.x=-1.5*p(t,e-.1,.3);if(k>=1)cheer(cl4,t,.3);if(c4.visible){poner(c4,'b',NEG.barb);arc(c4,[-1.1,3,2.2],[.8,3.4,2.6],k,1.2);c4.rotation.y=k*2*PI;c4.scale.multiplyScalar(lerp(.6,1,k))}}
 if(c4b.visible){poner(c4b,'b',NEG.barb);ondas(t,at(4,'toque')-.05,at(4,'cliente')+.1,1.2,3.4,3.4,3)}
 if(f4.visible){const d=at(4,'agendar'),o=at(4,'cita')-.15;f4.userData.tx.up(t,{t,d:t>d,ok:t>o,w:1-.12*Math.sin(PI*p(t,o-.12,.25))})}
 // S5
 if(heart.visible){heart.scale.multiplyScalar(1+.12*Math.max(0,Math.sin(t*9)));heart.rotation.y=.35*Math.sin(t*3)}
 hs.forEach(h=>{const k=t-at(5,'dale')+.1-h.d*.6;h.q.visible=k>0&&k<1.6&&t<B(6);if(h.q.visible){h.q.position.set(h.x+Math.sin(k*4+h.d*9)*.4,.5+h.v*k*1.2,h.z);h.q.scale.setScalar(h.s*Math.sin(cl(k/1.6)*PI)+.001);h.q.rotation.y=k*3}});
 spr(mas5,t,B(5),B(6),5,-2.6,3);
 // S6
 if(car6.visible){rest(car6);car6.userData.ra.rotation.z=2.3+.4*Math.sin(t*12);car6.userData.mouth.scale.set(1.2,2,1)}
 if(car6b.visible){rest(car6b);const a=at(6,'mandaba');if(t<a){car6b.userData.head.rotation.y=.4*Math.sin(t*9)}else{car6b.userData.head.rotation.x=.4;car6b.userData.ra.rotation.z=1.6+.8*Math.sin(t*14)}f6.userData.tx.up(t,{t,a:at(6,'pedian')-.1})}
 {const a=at(6,'mandaba')-.1;const c=at(7,'comparte')-.05;fotos.forEach((q,i)=>{let k=p(t,a+i*.22,.75),on=k>0&&k<1&&t<B(7);if(on){arc(q,[1.2,5,.6],[-6.5,9,5],k,2.2);q.scale.setScalar(Math.sin(cl(k*1.1)*PI)*1.1+.05);q.rotation.z=k*1.2}else if(t>=c&&t<B(8)-.15&&i<4){k=p(t,c+i*.12,.7);on=k>0;const e=[[-4.8,6.2,2],[-2.7,6.1,3.8],[2.7,6.1,3.8],[4.8,6.2,2]][i];arc(q,[0,4.5,0],e,out(k),2);q.scale.setScalar(.2+.62*k);q.rotation.z=.1*Math.sin(t*4+i)}q.visible=on})}
 // S7
 if(c7.visible){poner(c7,'u',NEG.unas);c7.rotation.x=-.1;rest(car7);cheer(car7,t,.2);rest(cl7);hold(cl7);cl7.position.x=lerp(5,3,swipe(t,B(7),.5));cl7.rotation.y=-1.2;ondas(t,at(7,'acerca')+.25,T7+.1,1.3,4.1,2.4)}
 if(f7.visible){const c=at(7,'comparte')-.1;f7.userData.tx.up(t,{t,a:at(7,'ve')-.1,w:1-.14*Math.sin(PI*p(t,c-.12,.25))+.03*Math.sin(t*10)});f7.rotation.y=2*PI*(1-out(p(t,T7,.55)))}
 ami.forEach((q,i)=>{if(q.visible){rest(q);if(t>at(7,'amigas')-.1)cheer(q,t+i*.2,.45);else hold(q)}});
 // S8
 if(c8.visible){const lo=at(8,'logo')-.05,co=at(8,'color')-.05,da=at(8,'datos')-.05,mu=at(8,'minutos')-.1;let k,d;if(t<at(8,'haces')-.15){k='z'+Math.floor((t-B(8))/.62)%3;d=[NEG.rest,NEG.barb,NEG.unas][Math.floor((t-B(8))/.62)%3]}else{const C=['#71717a','#1d4ed8','#7c3aed','#db2777','#e10600'];const ci=t<co?0:Math.min(4,1+Math.floor((t-co)/.17));d={...NEG.tuyo,color:C[ci],foto:t>lo?FT:null};if(t>da)Object.assign(d,{nombre:'Tu negocio',desc:'Lo que haces, en una frase'.slice(0,Math.ceil((t-da)*60)),tel:'Tu teléfono',lugar:'Tu ciudad',enlace:'Tu enlace de Sumiago'});k=[ci,t>lo,t>da?Math.min(30,Math.ceil((t-da)*60)):0].join()}
  poner(c8,k,d);const pop=[lo,co,da].reduce((a,x)=>a+Math.sin(PI*p(t,x,.28)),0);c8.scale.multiplyScalar(1+.08*pop);c8.rotation.y=.28*Math.sin((t-B(8))*1.7)+(t<at(8,'haces')?0:0);c8.rotation.x=-.05}
 {const a=at(8,'imprimes')-.05,k=p(t,a,.5);c8p.visible=k>0&&t<at(8,'le')-.12;if(c8p.visible){poner(c8p,'f',FIN());c8p.position.z=lerp(-1.2,3,out(k));c8p.position.y=1.35;c8p.scale.setScalar(1)}}
 if(c8r.visible){poner(c8r,'f',FIN());const L8=at(8,'chip')+.36,v=io(p(t,L8,.45));c8r.rotation.y=PI*(1-v)+.15*Math.sin(t*3);const k=p(t,at(8,'pegas')-.05,.45),pr=out(k);chip.visible=k>0&&v<.5;if(chip.visible){/* centro del circulo del reverso: 20 mm de 85 */const s=8/85,lx=(20-42.5)*s;const q=c8r.rotation.y-PI;chip.position.set(lx*Math.cos(q)+(1-pr)*-1.5,5+(1-pr)*4,.12+(1-pr)*6-lx*Math.sin(q)*1);chip.rotation.y=q;chip.scale.setScalar(lerp(2,1,pr)*c8r.scale.x)}ondas(t,L8+.25,B(9)-.1,2.35,4.4,.6,3.2)}else chip.visible=false;
 // S9
 if(f9.visible){const q=t>T9;f9.userData.tx.up(t,{t,q,ok:t>at(9,'qr')+.1});f9.rotation.y=-.12+2*PI*io(p(t,T9-.1,.45))}if(cl9.visible){rest(cl9);cl9.userData.head.rotation.y=.5*Math.sin(t*9);cl9.userData.la.rotation.z=-2.2}if(c9.visible)poner(c9,'r',NEG.rest);
 // S10
 if(f10.visible)f10.userData.tx.up(t,{t});if(fl.visible){const n=t>at(10,'negocio');fl.position.x=3+.3*Math.sin(t*10);fl.position.y=n?3.35:4.45}
 // S11
 due.forEach((q,i)=>{if(q.visible){rest(q);cheer(q,t+i*.2,.25)}});cF.forEach((c,i)=>{if(c.visible){poner(c,i,[NEG.rest,NEG.barb,NEG.unas][i]);c.rotation.y=[.2,0,-.2][i]+(1-out(p(t,at(11,'estas')-.1+i*.13,.7)))*5}});
 if(p11.visible){p11.userData.tx.up(t,{t});p11.rotation.y=2*PI*(1-out(p(t,T11,.6)))}if(fl2.visible){fl2.position.x=3.2+.35*Math.sin(t*10);fl2.position.y=3.95}
 spr(mas11,t,T11,E,5,-2.6,3);
 {const c=CT.find(c=>t>=c[0]&&t<c[2]-.05);conf.forEach(q=>{const k=c?t-c[0]-q.d:-1;q.q.visible=k>0&&k<2.6;if(q.q.visible){q.q.position.set(c[1]+q.x*(.3+out(cl(k/1.2))*.9),1+q.v*k*1.5-6.2*k*k,q.z+1);q.q.rotation.set(q.r+k*7,k*5,q.r)}})}
 sun.position.set(16,30,24);sun.target.position.set(0,0,0);
 camAt(t);wv.forEach((o,i)=>{o.visible=!!wON;if(wON){const k=(wON[0]*1.7+i/3)%1;o.position.set(wON[1],wON[2],wON[3]);o.quaternion.copy(cam.quaternion);o.scale.setScalar(.3+wON[4]*k);o.material.opacity=(1-k)*.95}});
 R.render(S,cam);g.globalAlpha=1;bg(t);g.drawImage(gl,0,0,W,H);
 if(!window.NC&&(t<B(5)||(t>=B(6)&&t<B(8)))){const f=PC?26:30,x=PC?W*.245:W/2,y=PC?H*.93:H*.885;g.font=F(f);const w=g.measureText('Historias de ejemplo').width;rr(g,x-w/2-22,y-f*.8,w+44,f*1.6,f*.8,'rgba(23,19,28,.72)');txt(g,'Historias de ejemplo',x,y+2,f)}
 if(!window.NC&&t>=at(10,'menu')-.1&&t<B(11)){const f=PC?30:34,x=PC?W*.245:W/2,y=PC?H*.66:H*.885,s='Incluida con tu membresía Sumiago';g.font=F(f);const w=g.measureText(s).width;rr(g,x-w/2-28,y-f*.85,w+56,f*1.7,f*.85,'#fff');txt(g,s,x,y+2,f,'#17131c')}
 if(PC&&!window.NC){const lw=330;rr(g,W*.245-lw/2-30,H*.1,lw+60,146,34,'#fff');g.drawImage(img.logo,W*.245-lw/2,H*.1+18,lw,lw/3)}
 if(!window.NC)sub(t)}
let FT;const FIN=()=>({...NEG.tuyo,color:RED,foto:FT,nombre:'Tu negocio',desc:'Lo que haces, en una frase',tel:'Tu teléfono',lugar:'Tu ciudad',enlace:'Tu enlace de Sumiago'});
window.ready=(async()=>{const ld=(k,s)=>new Promise(r=>{const i=new Image();i.onload=()=>{img[k]=i;r()};i.src=s});await Promise.all([ld('logo','logo-color.png'),ld('masc','mascota-pulgar.png'),document.fonts.load('40px P'),...[400,500,700].map(w=>document.fonts.load(w+' 20px SgPoppins','Añ')),document.fonts.load('60px "Noto Color Emoji"','🍲')]);
 ponerQR('https://sumiago.com');setNeg();FT=ico('🛍️','#ffe08a','#ff9d1c');vT.up(1);pT.up(1);chipT.up(1);TXS.forEach(x=>{x.k=null;x.up(1)});
 const tx=new T.Texture(img.masc);tx.colorSpace=T.SRGBColorSpace;tx.needsUpdate=true;const mk=()=>{const q=new T.Sprite(new T.SpriteMaterial({map:tx,transparent:true}));q.center.set(.5,0);root.add(q);return q};mas5=mk();mas11=mk();return true})();
window.shot=t=>{frame(t);return O.toDataURL('image/jpeg',.93)};
