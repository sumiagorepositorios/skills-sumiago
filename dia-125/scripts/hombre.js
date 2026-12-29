// Personaje masculino articulado (minero / emprendedor) hecho con código
import {T,PI,rnd,cv,std,ropa,cab,luz,box,rbox,cyl,sph,cap,tor,lat,G,pos,esc} from './base.js';
const ss=(a,b,x)=>{x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x)};
const mesh=(ge,m,x=0,y=0,z=0)=>{const o=new T.Mesh(ge,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;return o};
function cabeza(piel,barba){const g=new T.SphereGeometry(1,56,44),p=g.attributes.position,c=[],S=new T.Color(piel),B=new T.Color('#4a3328'),M=new T.Color('#c4472f'),k=new T.Color();
 for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i);const j=Math.exp(-Math.pow((y+.5)/.3,2)),cr=ss(.2,.9,y);
  p.setXYZ(i,x*.178*(1+.15*j-.06*cr),y*.255-(y<-.5&&z>0?.012*z:0),z*.192*(1+(z>0?.13*j:-.02))+(z>0&&y<-.55?.02:0));
  k.copy(S);const bz=ss(-.12,-.34,y)*ss(-.35,.05,z);const bi=ss(.02,-.14,y)*ss(.6,.85,Math.abs(x))*ss(-.3,.1,z)*.8;k.lerp(B,Math.max(bz,bi)*barba);const ch=Math.exp(-(Math.pow((Math.abs(x)-.55)/.2,2)+Math.pow((y+.08)/.16,2)))*ss(.2,.6,z);k.lerp(M,.3*ch);c.push(k.r,k.g,k.b)}
 g.setAttribute('color',new T.Float32BufferAttribute(c,3));g.computeVertexNormals();return g}
// o: top, pan, tirantes(color), casco|gorra(color), pelo, piel, barba 0-1, est:'mina'|'lujo'|'oficina', gafas, rizo
export function hombre(o={}){const{top='#8f2f2a',pan='#2c2a2c',tir,casco,gorra,pelo='#2b1a11',piel='#d39a74',barba=.5,est='mina',gafas=0,rizo=0,cint=0,sombrero}=o;
 const g=new T.Group(),SK=std(piel,.52,0,{emissive:'#6a1d10',emissiveIntensity:.07}),HA=cab(pelo),lujo=est==='lujo';
 const TO=lujo?std(top,.5,0,{}):ropa(top),PA=ropa(pan),BO=std(lujo?'#141013':'#3a2417',lujo?.18:.62),LAT=std('#e0ab3f',.2,1),NEG=std('#17181b',.35,.2);
 const pierna=s=>{const h=new T.Group(),k=new T.Group();h.position.set(s*.098,.86,0);h.add(cap(.088,.3,PA,0,-.19));k.position.y=-.41;k.add(sph(.086,PA,0,0,0,18),cap(.077,.3,PA,0,-.15),tor(.077,.014,PA,0,-.315,0).rotateX(PI/2),esc(rbox(.145,.13,.2,.05,BO,0,-.375,0),1,1,1),esc(sph(.078,BO,0,-.405,.12,16),1,.68,1.15),rbox(.155,.03,.31,.012,std('#120d0a',.8),0,-.44,.045));h.add(k);h.userData.k=k;return h};
 const L=pierna(-1),R=pierna(1),cu=new T.Group();cu.position.y=.84;
 cu.add(esc(lat([[0,-.07],[.165,-.06],[.185,.02],[.178,.12],[.186,.26],[.205,.4],[.19,.49],[.12,.555],[.07,.58],[0,.585]],TO),1.06,1,.74));
 cu.add(tor(.178,.02,std(lujo?'#141013':'#4a2c18',.5),0,.0,0).rotateX(PI/2).translateZ(0));cu.children[1].scale.set(1.06,.78,1.4);cu.add(rbox(.07,.055,.02,.008,LAT,0,0,.146));
 if(tir){const m=ropa(tir);cu.add(esc(lat([[.178,-.02],[.186,.08],[.183,.2]],m,0,0,0,-1.1,2.2),1.09,1,.79),rbox(.23,.2,.02,.01,m,0,.29,.148),rbox(.13,.1,.018,.01,m,0,.3,.162));
  for(const s of[-1,1]){const a=new T.CatmullRomCurve3([[s*.1,.38,.152],[s*.115,.47,.135],[s*.115,.56,.05],[s*.1,.54,-.08],[s*.06,.35,-.155],[s*.05,.0,-.145]].map(v=>new T.Vector3(...v)));cu.add(mesh(new T.TubeGeometry(a,26,.021,8),m),sph(.017,LAT,s*.098,.375,.163,10))}}
 if(cint){for(const[x,a,w]of[[-.17,.5,.08],[.17,-.5,.09]])cu.add(pos(rbox(w,.13,.06,.02,std('#7a4a26',.6),0,0,0),x,-.06,.09,-a));cu.add(cyl(.011,.013,.17,std('#c98b3c',.5),.17,.03,.1,8))}
 if(lujo){const so=std('#5a1024',.3);for(const s of[-1,1]){const q=rbox(.075,.33,.022,.01,so,s*.066,.37,.142);q.rotation.z=s*.24;q.rotation.x=-.1;cu.add(q)}cu.add(rbox(.1,.3,.02,.01,std('#d9b978',.5),0,.4,.135));for(const[r,y]of[[.075,.475],[.1,.445]]){const c=tor(r,.009,LAT,0,y,.1);c.rotation.x=-.5;c.scale.y=1.15;cu.add(c)}cu.add(cyl(.03,.03,.012,LAT,0,.315,.162,18).rotateX(PI/2))}
 else{for(const s of[-1,1]){const q=rbox(.085,.03,.07,.012,TO,s*.055,.565,.075);q.rotation.set(.45,0,s*.45);cu.add(q)}if(!tir)for(let i=0;i<4;i++)cu.add(sph(.009,std('#efe6d8',.4),0,.12+i*.1,.146+.006*i,8))}
 cu.add(cyl(.062,.075,.16,SK,0,.61,.005));
 const ca=new T.Group();ca.position.y=.655;ca.scale.setScalar(1.13);cu.add(ca);
 const HM=new T.MeshStandardMaterial({vertexColors:true,roughness:.55,emissive:'#6a1d10',emissiveIntensity:.07});ca.add(mesh(cabeza(piel,barba),HM,0,.21,0));
 // orejas y nariz
 for(const s of[-1,1])ca.add(esc(sph(.05,SK,s*.182,.2,-.01,16),.45,1.1,.75),esc(sph(.026,std('#b26c4f',.6),s*.196,.2,.004,12),.35,1.1,.8));
 const NZ=std(piel,.45,0,{emissive:'#a02a16',emissiveIntensity:.12});const pu=cap(.026,.075,NZ,0,.215,.196);pu.rotation.x=-.32;ca.add(pu,esc(sph(.043,NZ,0,.165,.233,20),1,.88,1),esc(sph(.026,NZ,-.034,.158,.212,14),1,.85,1),esc(sph(.026,NZ,.034,.158,.212,14),1,.85,1));
 const ojos=[];for(const s of[-1,1]){const e=new T.Group();e.position.set(s*.072,.252,.152);e.rotation.y=s*.2;const ir=new T.Group();ir.add(esc(sph(.022,std('#6a3d1c',.12),0,0,.0335),1,1,.5),esc(sph(.0125,std('#070404',.05),0,0,.0425),1,1,.4),sph(.0055,luz('#ffffff',1.6),.008,.01,.046,8));e.add(sph(.041,std('#fbf4ea',.14),0,0,0,22),ir);
  const pa=mesh(new T.SphereGeometry(.0475,20,12,0,PI*2,0,PI*.5),SK);e.add(pa);const pb=mesh(new T.SphereGeometry(.0465,20,12,0,PI*2,PI*.5,PI*.5),SK);pb.rotation.x=.5;e.add(pb);
  const bo=esc(tor(.036,.009,std('#b87858',.6),0,-.022,.008,PI),1,.7,1);bo.rotation.z=PI;e.add(bo);
  const ce=G(cap(.0175,.055,HA,0,0,0),cap(.013,.034,HA,s*.032,-.005,-.008));ce.children.forEach(q=>q.rotation.z=PI/2);ce.position.set(s*.076,.312,.192);ce.rotation.y=s*.35;ca.add(ce);e.userData={pa,ce,ir,s};ca.add(e);ojos.push(e)}
 const LA=std('#9c4a3c',.45);const fe=tor(.052,.0095,LA,0,.098,.205,PI*.86);fe.rotation.set(.1,0,PI+PI*.07);const tr=tor(.042,.0095,LA,0,.034,.213,PI*.8);tr.rotation.set(.1,0,PI*.1);
 const ab=G(esc(sph(.045,std('#3c0d0e',.5),0,0,0,18),1.15,.75,.45),esc(rbox(.07,.02,.02,.008,std('#fff8ee',.2),0,.016,.012),1,1,1));ab.position.set(0,.062,.2);ca.add(fe,tr,ab);
 // cabello
 const cas=(k,ph,ti)=>{const q=mesh(new T.SphereGeometry(1,34,20,0,PI*2,0,ph),HA,0,.225,-.008);q.scale.set(.19*k,.262*k,.206*k);q.rotation.x=ti;return q};
 ca.add(cas(1,PI*.5,-.5));for(const s of[-1,1])ca.add(rbox(.02,.09,.05,.009,HA,s*.178,.215,.05));
 if(rizo)for(let i=0;i<54;i++){const a=i*2.4,y=1-(i/54)*.95,r=Math.sqrt(Math.max(0,1-y*y)),X=Math.cos(a)*r,Z=Math.sin(a)*r;if(Z>.45&&y<.62)continue;ca.add(sph(.042+.014*rnd(),HA,X*.185,.235+y*.235,Z*.2-.012,10))}
 else if(!casco&&!gorra&&!sombrero)for(let i=0;i<9;i++){const q=cap(.03,.1,HA,-.12+i*.03,.44-.0018*(i-4)**2*2,.07);q.rotation.set(1.1,0,-.5);ca.add(q)}
 if(casco){const C=std(casco,.28),H=new T.Group();const q=mesh(new T.SphereGeometry(1,36,20,0,PI*2,0,PI*.5),C);q.scale.set(.222,.2,.246);H.add(q,esc(cyl(.24,.247,.02,C,0,.0,.012,40),1,1,1.1),esc(rbox(.34,.016,.12,.008,C,0,-.004,.235),1,1,1));H.children[2].rotation.x=.14;
  for(const x of[-.055,0,.055]){const r=mesh(new T.TorusGeometry(.2,.0125,8,30,PI),C,x,.004,0);r.rotation.y=PI/2;r.scale.set(1.2,1-.03*Math.abs(x)/.055,1);H.add(r)}H.add(cyl(.036,.04,.035,NEG,0,.09,.238,20).rotateX(PI/2),cyl(.028,.028,.01,luz('#fff0c8',2.4),0,.09,.259,20).rotateX(PI/2));H.position.set(0,.372,-.012);H.rotation.x=-.13;ca.add(H);g.userData.cas=H}
 if(gorra){const C=ropa(gorra),H=new T.Group();const q=mesh(new T.SphereGeometry(1,34,18,0,PI*2,0,PI*.5),C);q.scale.set(.208,.185,.226);const v=esc(cyl(.13,.13,.016,C,0,.012,.2,30),1.15,1,1.15);v.rotation.x=.16;H.add(q,v,sph(.016,C,0,.186,0,10),esc(rbox(.09,.055,.02,.01,std('#fff',.5),0,.085,.2),1,1,1));H.children[3].rotation.x=-.42;H.position.set(0,.362,-.012);H.rotation.x=-.1;ca.add(H)}
 if(sombrero){const C=ropa(sombrero);ca.add(cyl(.17,.2,.18,C,0,.43,-.01,30),esc(cyl(.31,.32,.016,C,0,.35,-.01,36),1,1,1.05),cyl(.203,.206,.035,std('#120e10',.4),0,.365,-.01,30))}
 if(gafas){const V=std('#08080b',.06,.4);for(const s of[-1,1]){const q=rbox(.108,.078,.018,.022,V,s*.069,.25,.212);q.rotation.y=s*.16;ca.add(q,rbox(.012,.014,.2,.004,V,s*.146,.262,.11))}ca.add(rbox(.04,.012,.014,.004,V,0,.262,.222))}
 const MA=est==='mina'&&!lujo?std('#c58a62',.6):SK;
 const brazo=s=>{const a=new T.Group(),e=new T.Group(),h=new T.Group();a.position.set(s*.225,.47,0);a.add(sph(.078,TO,0,-.005,0,18),cap(.066,.17,TO,0,-.13));e.position.y=-.275;if(lujo||o.larga)e.add(cap(.055,.17,TO,0,-.1),cyl(.05,.05,.03,std('#f4ead8',.5),0,-.215,0,18));else e.add(tor(.058,.02,TO,0,-.012,0).rotateX(PI/2),cap(.044,.2,SK,0,-.115));
  h.position.y=-.27;h.add(esc(sph(.058,MA,0,-.025,0,18),.78,1.05,.62));for(let i=0;i<4;i++){const f=cap(.0155,.05,MA,0,-.088,.012+.0*i);f.position.x=(i-1.5)*.023;f.rotation.x=.4;h.add(f)}const th=cap(.0165,.045,MA,-s*.048,-.035,.022);th.rotation.set(-.3,0,-s*.55);h.add(th);e.add(h);a.add(e);a.userData={e,h};cu.add(a);return a};
 const l=brazo(-1),r=brazo(1);g.add(L,R,cu);Object.assign(g.userData,{L,R,cu,ca,l,r,ojos,fe,tr,ab});return g}
// l,r=[adelante,abre,codo,giro] · sit [cadera,rodilla,alto] · animo -1..1 · habla · mira · baja · lado · incl · tor · walk · ox,oy (mirada)
export function posar(g,p={}){const u=g.userData,{l=[0,.12,.2],r=[0,.12,.2],sit=null,walk=null,animo=.3,habla=0,mira=0,baja=0,lado=0,incl=0,tor:tw=0,alt=0,t=0,ox=0,oy=0,sue=0,ab=0,br=1}=p;
 const w=walk===null?0:Math.sin(walk),re=Math.sin(t*1.9+g.id)*.011*br;
 for(const[q,s]of[[u.L,1],[u.R,-1]]){q.rotation.set(sit?sit[0]:w*.5*s,0,sit?-s*(sit[3]||0):0);q.userData.k.rotation.x=sit?sit[1]:Math.max(0,-w*s)*.75}
 u.cu.rotation.set(incl,tw,walk===null?0:w*.03);u.cu.scale.y=1+re;
 for(const[q,a,s]of[[u.l,l,-1],[u.r,r,1]]){q.rotation.set(-a[0]-w*.4*s,a[3]||0,s*a[1]*(a[0]>1.7?-1:1),'ZYX');q.userData.e.rotation.set(-a[2],0,0)}
 u.ca.rotation.set(baja-incl*.6,mira,lado+Math.sin(t*.9+g.id)*.018);
 const pes=((t*.29+g.id*.137)%1+1)%1>.963;for(const o of u.ojos){const d=o.userData;d.pa.rotation.x=pes?.5:-.42+sue+(animo<-.3?.16:0);d.ir.rotation.set(oy,ox,0);const a=animo<-.2?.4:animo>.7?.14:.05;d.ce.rotation.z=-d.s*a*1;d.ce.position.y=.312+(animo>.7?.014:0)+(animo<-.2?.004:0)}
 u.fe.visible=animo>=0&&!habla&&!ab;u.tr.visible=animo<0&&!habla&&!ab;u.fe.scale.setScalar(.7+.45*Math.max(0,animo));u.ab.visible=habla>0||ab>0;u.ab.scale.set(1.05,ab||.3+.7*habla,1);
 g.position.y=(sit?sit[2]-.86:0)+(walk===null?0:Math.abs(Math.cos(walk))*.03)+alt;return g}
