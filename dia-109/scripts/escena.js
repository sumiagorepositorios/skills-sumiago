import * as THREE from './assets/three.module.js';
const Q=new URLSearchParams(location.search),LAND=Q.get('f')==='pc',W=LAND?1920:1080,H=LAND?1080:1920;
const TL=await (await fetch('tl.json')).json(),LN={};TL.L.forEach(l=>LN[l.c]=l);
const logo=new Image();logo.src='assets/logo.png';await logo.decode();
for(const f of['800 60px Inter','700 60px Inter','500 60px Inter','700 60px "Lora"'])await document.fonts.load(f);
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lr=(a,b,k)=>a+(b-a)*k,ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},
 eo=(a,b,x)=>{x=cl((x-a)/(b-a));return 1-Math.pow(1-x,3)},bk=(a,b,x)=>{x=cl((x-a)/(b-a));const c=1.7;return x<=0?0:1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const wt=(c,i)=>LN[c].w[i][1];
// ---------- motor
const cv=document.createElement('canvas'),R=new THREE.WebGLRenderer({canvas:cv,antialias:true,preserveDrawingBuffer:true});
const ESC=+(Q.get('esc')||1);R.setPixelRatio(ESC);R.setSize(W,H,false);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=.98;
const S=new THREE.Scene();S.background=new THREE.Color('#0b0d18');S.fog=new THREE.Fog('#0b0d18',16,42);
const cam=new THREE.PerspectiveCamera(38,W/H,.05,80);
const M=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.62,...o});
const add=(p,g,m,x=0,y=0,z=0,sh=1)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.castShadow=!!sh;o.receiveShadow=true;p.add(o);return o};
const box=(p,w,h,d,m,x,y,z,sh=1)=>add(p,new THREE.BoxGeometry(w,h,d),m,x,y,z,sh);
const sph=(p,r,m,x,y,z,sx=1,sy=1,sz=1)=>{const o=add(p,new THREE.SphereGeometry(r,28,20),m,x,y,z);o.scale.set(sx,sy,sz);return o};
const cyl=(p,a,b,h,m,x,y,z)=>add(p,new THREE.CylinderGeometry(a,b,h,28),m,x,y,z);
const cap=(p,r,l,m,x=0,y=0,z=0)=>add(p,new THREE.CapsuleGeometry(r,l,6,16),m,x,y,z);
const tex=(w,h,fn)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');fn(g,w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;t._g=g;t._c=c;return t};
const rr=(g,x,y,w,h,r)=>{g.beginPath();g.roundRect(x,y,w,h,r)};
const RED='#e10600';
// ---------- suelos
const hexT=tex(1024,1024,(g,w,h)=>{g.fillStyle='#3a2a2c';g.fillRect(0,0,w,h);const r=49.27,dx=r*1.7321,dy=r*1.5;const C=['#f1e6e4','#f1e6e4','#e9b9bb','#c5202a'];let n=7;
 for(let j=-1;j<16;j++)for(let i=-1;i<13;i++){n=(n*73+41)%997;g.fillStyle=C[n%4];g.beginPath();for(let k=0;k<6;k++){const a=Math.PI/3*k+Math.PI/6;g.lineTo(i*dx+(j&1?dx/2:0)+Math.cos(a)*r*.93,j*dy+Math.sin(a)*r*.93)}g.fill()}});
hexT.wrapS=hexT.wrapT=THREE.RepeatWrapping;hexT.repeat.set(2.2,1.6);
const chk=tex(512,512,(g)=>{for(let i=0;i<8;i++)for(let j=0;j<8;j++){g.fillStyle=(i+j)&1?'#17171a':'#f5f5f7';g.fillRect(i*64,j*64,64,64)}});chk.wrapS=chk.wrapT=THREE.RepeatWrapping;chk.repeat.set(2,1.5);
const mirT=tex(256,512,(g,w,h)=>{const k=g.createLinearGradient(0,0,w,h);k.addColorStop(0,'#2b2b31');k.addColorStop(.42,'#5b5b64');k.addColorStop(.5,'#8d8d97');k.addColorStop(.56,'#4a4a52');k.addColorStop(1,'#1b1b20');g.fillStyle=k;g.fillRect(0,0,w,h)});
const neon=(txt,col,w,h,fs=150)=>{const t=tex(1400,300,(g,a,b)=>{g.font=`800 ${fs}px Inter`;g.textAlign='center';g.textBaseline='middle';for(const bl of[70,34,14]){g.shadowColor=col;g.shadowBlur=bl;g.fillStyle=col;g.fillText(txt,a/2,b/2)}g.shadowBlur=0;g.fillStyle='#fff';g.fillText(txt,a/2,b/2)});
 const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({map:t,transparent:true,depthWrite:false,toneMapped:false}));return m};
// ---------- local genérico
const POL=['#e10600','#ff5d8f','#7a1fa2','#ffb3c7','#111114','#ff8a3d','#f4f4f6','#b5002b','#2aa7a0','#ffd166'];
function bottle(p,x,y,z,c,s=1){const g=new THREE.Group();g.position.set(x,y,z);g.scale.setScalar(s);p.add(g);cyl(g,.06,.07,.13,M(c,{roughness:.12,metalness:.05}),0,.065,0);cyl(g,.026,.034,.14,M('#131316',{roughness:.3}),0,.2,0);return g}
function mirror(p,x,y,fr){box(p,1.35,2.2,.09,fr,x,y,-2.93);const m=add(p,new THREE.PlaneGeometry(1.15,2),new THREE.MeshStandardMaterial({map:mirT,roughness:.15,metalness:.4}),x,y,-2.87,0);return m}
function plant(p,x,y,z,pot,s=1){const g=new THREE.Group();g.position.set(x,y,z);g.scale.setScalar(s);p.add(g);cyl(g,.22,.16,.36,M(pot),0,.18,0);const lf=M('#2f9e44',{roughness:.5}),l2=M('#1f7a33');
 for(let i=0;i<11;i++){const a=i*2.4,t=.18+.05*(i%4),l=sph(g,.2,i%2?lf:l2,Math.cos(a)*(.06+t*.55),.5+(i%3)*.16,Math.sin(a)*(.06+t*.55),.42,1.5,.2);l.rotation.set(Math.sin(a)*.5,-a,-Math.cos(a)*.5)}return g}
function shelf(p,x,y,n,m,off=0){box(p,n*.21+.12,.06,.3,m,x,y,-2.8);for(let i=0;i<n;i++)bottle(p,x-(n-1)*.105+i*.21,y+.03,-2.8,POL[(i*3+off)%POL.length],1.15)}
function station(p,x,top,leg,tow){const g=new THREE.Group();g.position.set(x,0,.2);p.add(g);box(g,1.35,.09,.85,top,0,1.12,0);box(g,.12,1.08,.6,leg,-.5,.54,0);box(g,.12,1.08,.6,leg,.5,.54,0);
 box(g,.62,.05,.5,M(tow),-.12,1.19,.02);bottle(g,.28,1.165,-.28,RED,1.1);bottle(g,.43,1.165,-.2,'#ff5d8f',1.1);bottle(g,.58,1.165,-.28,'#111114',1.1);
 cyl(g,.1,.12,.04,M('#222'),-.5,1.18,-.3);const a=cap(g,.022,.6,M('#222'),-.5,1.5,-.3);a.rotation.z=-.1;const b=cap(g,.022,.45,M('#222'),-.28,1.86,-.26);b.rotation.z=-1.35;const s=cyl(g,.06,.17,.16,M('#e9e9ec'),-.02,1.86,-.2);sph(g,.07,new THREE.MeshBasicMaterial({color:'#fff3d6'}),-.02,1.79,-.2);return g}
function stool(p,x,z,m){const g=new THREE.Group();g.position.set(x,0,z);p.add(g);cyl(g,.36,.34,.16,m,0,.62,0);cyl(g,.05,.05,.55,M('#b9b9c0',{metalness:.7,roughness:.3}),0,.3,0);cyl(g,.3,.33,.05,M('#b9b9c0',{metalness:.7,roughness:.3}),0,.03,0);return g}
function local(x0,wall,floor,trim,ceilC,wain){const g=new THREE.Group();g.position.x=x0;S.add(g);const w=M(wall,{roughness:.85});
 box(g,8.4,5.2,.2,w,0,2.6,-3.1,0);box(g,.2,5.2,3.3,w,-4.2,2.6,-1.5,1);box(g,.2,5.2,3.3,w,4.2,2.6,-1.5,1);
 const f=add(g,new THREE.PlaneGeometry(8.4,5.4),new THREE.MeshStandardMaterial({map:floor,roughness:.4}),0,.01,-.4,0);f.rotation.x=-Math.PI/2;
 box(g,8.8,.35,5.6,M(ceilC),0,5.35,-.4,0);box(g,8.8,.5,.16,M(trim,{roughness:.35,metalness:.3}),0,5.2,2.42,0);
 if(wain)box(g,8.2,1.25,.06,M(wain),0,.62,-2.97,0);box(g,8.2,.07,.1,M(trim,{roughness:.35,metalness:.3}),0,1.28,-2.95,0);
 box(g,9,.5,1.2,M('#4b4b55'),0,-.26,2.9,0);return g}
// ---------- chicas
const ROJO=new THREE.Color('#e02a1a'),voz=t=>TL.env[Math.min(TL.env.length-1,Math.round(t*30))]||0;
const UP=new THREE.Vector3(0,1,0),v=(a)=>new THREE.Vector3(...a);
function seg(m,a,b){m.position.copy(a).add(b).multiplyScalar(.5);m.quaternion.setFromUnitVectors(UP,b.clone().sub(a).normalize())}
function tube(pts,r,m){return new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(v)),18,r,8),m)}
class Persona{constructor(o){this.o=o;const g=this.g=new THREE.Group();S.add(g);const b=this.b=new THREE.Group();g.add(b);const sk=this.sk=M(o.piel,{roughness:.55}),top=M(o.top,{roughness:.7}),pan=M(o.pant,{roughness:.75}),zap=M(o.zap,{roughness:.4});
 const pr=[[0,0],[.3,.0],[.335,.1],[.3,.26],[.235,.45],[.25,.6],[.31,.78],[.33,.92],[.3,1.03],[.18,1.1],[.1,1.13],[0,1.14]].map(p=>new THREE.Vector2(...p));if(o.h)[[.0,0],[.31,0],[.325,.1],[.315,.3],[.315,.5],[.33,.7],[.355,.88],[.33,1.01],[.2,1.1],[.1,1.13],[0,1.14]].forEach((p,i,a)=>{if(!i)pr.length=0;pr.push(new THREE.Vector2(...p))});
 const t=add(b,new THREE.LatheGeometry(pr,32),top,0,1.12,0);t.scale.z=.72;if(o.cadena){const c=add(b,new THREE.TorusGeometry(.2,.022,8,28),M('#f2b632',{metalness:.8,roughness:.25}),0,2.13,.1);c.rotation.x=-1.0}if(o.capucha){const c=add(b,new THREE.TorusGeometry(.2,.085,10,24),top,0,2.2,-.05);c.rotation.x=1.35;for(const s of[-1,1]){const q=cap(b,.014,.22,M('#d8d8de'),s*.07,1.95,.25);q.rotation.x=-.12}}
 if(o.del){const d=add(b,new THREE.LatheGeometry(pr.map(p=>new THREE.Vector2(p.x*1.06,p.y)),32,-.95,1.9),M(o.del,{roughness:.6,side:2}),0,1.11,0);d.scale.z=.78}
 if(o.falda){this.fa=add(b,new THREE.LatheGeometry([[.31,0],[.36,-.2],[.44,-.5],[.46,-.56]].map(p=>new THREE.Vector2(...p)),32),M(o.falda,{side:2,roughness:.7}),0,1.2,0);this.fa.scale.z=.8}
 cyl(b,.085,.1,.22,sk,0,2.3,0);const h=this.h=new THREE.Group();h.position.set(0,2.36,0);b.add(h);const k=new THREE.Group();k.position.y=.44;h.add(k);
 sph(k,.46,sk,0,0,0,.96,1.02,.95);for(const s of[-1,1]){sph(k,.08,sk,s*.44,-.04,0,.6,1,.8);if(!o.h)sph(k,.042,M(o.arete||'#f4f4f6',{metalness:.6,roughness:.2}),s*.47,-.17,.02)}
 const W1=M('#fff',{roughness:.2}),NG=M('#120c0c',{roughness:.12}),IR=M(o.iris||'#5a2f1a',{roughness:.2});this.eyes=[];
 for(const s of[-1,1]){const e=new THREE.Group();e.position.set(s*.165,.05,.385);e.rotation.y=s*.3;k.add(e);sph(e,.105,W1,0,0,0,.92,1.1,.55).castShadow=false;const p=new THREE.Group();e.add(p);sph(p,.062,IR,0,0,.034,1,1,.5);sph(p,.04,NG,0,0,.05,1,1,.5);sph(p,.016,new THREE.MeshBasicMaterial({color:'#fff'}),.02,.026,.072);e.p=p;
  const l=tube([[-.085,.112,.03],[-.03,.134,.04],[.04,.118,.045],[.108,.052,.02]].map(q=>[q[0]*s,q[1],q[2]]),.014,NG);e.add(l);if(!o.h)for(let i=0;i<3;i++){const c=cap(e,.008,.05,NG,s*(.072+i*.02),.112-i*.03,.035);c.rotation.z=-s*(.75+i*.28)}
  const lid=tube([[-.1,.0,.05],[0,-.035,.075],[.1,.0,.05]],.014,NG);k.add(lid);lid.position.copy(e.position);lid.rotation.copy(e.rotation);e.lid=lid;this.eyes.push(e)}
 this.br=[-1,1].map(s=>{const c=cap(k,o.h?.024:.016,o.h?.14:.12,M(o.ceja||o.pelo),s*.18,.262,.4);c.s=s;return c});sph(k,o.h?.064:.05,sk,0,-.06,.45,.9,.95,.9);
 for(const s of[-1,1]){const c=sph(k,.085,new THREE.MeshStandardMaterial({color:'#ff6f7d',transparent:true,opacity:o.h?.16:.35,depthWrite:false}),s*.26,-.11,.335,1,.7,.45);c.rotation.y=s*.65;c.castShadow=false}
 const lip=M(o.labio||(o.h?'#9c4a3c':'#d3122a'),{roughness:.4});this.mo={};const mk=(n,d)=>{const m=tube([[-.088,d*.05,-.016],[-.045,-d*.016,-.002],[0,-d*.038,.004],[.045,-d*.016,-.002],[.088,d*.05,-.016]],.0155,lip);m.position.set(0,-.205,.392);k.add(m);this.mo[n]=m};mk('son',1);mk('plana',.05);mk('triste',-.9);
 const ab=new THREE.Group();ab.position.set(0,-.21,.372);k.add(ab);sph(ab,.085,lip,0,0,0,1,.72,.4);sph(ab,.065,M('#4a0710'),0,-.002,.016,1,.66,.4);box(ab,.08,.018,.02,W1,0,.034,.036,0);this.mo.abre=ab;
 this.lag=[-1,1].map(s=>{const c=sph(k,.038,new THREE.MeshStandardMaterial({color:'#8fd8ff',roughness:.05,emissive:'#2a7fb5',emissiveIntensity:.35}),s*.2,0,.43,.8,1.35,.6);c.s=s;c.visible=false;return c});this.piel0=new THREE.Color(o.piel);
 const ha=M(o.pelo,{roughness:.38});const top0=add(k,new THREE.SphereGeometry(.505,32,20,0,Math.PI*2,0,1.42),ha,0,.03,-.035);top0.rotation.x=-.42;
 if(o.flequillo!==0&&!o.h){for(const[x,r,sx]of[[-.2,.5,1],[.17,-.55,1]]){const f=sph(k,.2,ha,x*1.05,.425,.245,1.25,.5,.5);f.rotation.z=r;f.rotation.x=-.5}}
 if(o.est==='corto'){for(let i=0;i<7;i++){const a=(i-3)*.1,f=sph(k,.145,ha,a*1.05+.02,.46-Math.abs(a)*.38+(i%2)*.035,.24-Math.abs(a)*.2,.72,1.12,1.0);f.rotation.set(-.45,0,-a*2.1-.12)}sph(k,.45,ha,0,.04,-.1,1.05,1,.95);for(const s of[-1,1])cap(k,.045,.12,ha,s*.425,.08,.13)}
 if(o.est==='lado'){sph(k,.45,ha,0,.03,-.1,1.05,1,.95);const f=sph(k,.26,ha,.12,.42,.18,1.45,.55,.8);f.rotation.set(-.35,0,-.2);const f2=sph(k,.17,ha,-.27,.36,.2,1,.7,.7);f2.rotation.z=.6;for(const s of[-1,1])cap(k,.045,.14,ha,s*.425,.07,.13)}
 if(o.barba){const bg=add(k,new THREE.SphereGeometry(.485,36,16,0,Math.PI*2,2.12,1.02),ha,0,.005,0);bg.scale.set(.97,1.03,.97);for(const s of[-1,1]){const q=cap(k,.05,.2,ha,s*.42,-.14,.12);q.rotation.z=s*.1;const mo=cap(k,.026,.09,ha,s*.062,-.138,.43);mo.rotation.z=Math.PI/2+s*.28}}
 if(o.oscuras){for(const s of[-1,1]){const t=sph(k,.135,M('#0d0d10',{roughness:.08,metalness:.4}),s*.17,.045,.43,1.12,.86,.35);t.rotation.y=s*.25}box(k,.12,.025,.02,NG,0,.07,.485,0)}
 if(o.est==='mono'){sph(k,.235,ha,0,.6,-.1,1,.88,1);const t=add(k,new THREE.TorusGeometry(.15,.035,10,24),M(RED),0,.47,-.09);t.rotation.x=Math.PI/2-.1;sph(k,.42,ha,0,-.02,-.13,1.08,1,.9)}
 if(o.est==='largo'){this.cola=sph(k,.42,ha,0,-.32,-.2,1.12,1.65,.62);for(const s of[-1,1]){const c=cap(k,.095,.62,ha,s*.43,-.26,.02);c.rotation.z=s*.06}sph(k,.43,ha,0,0,-.12,1.12,1,.92)}
 if(o.est==='bob'){sph(k,.47,ha,0,-.08,-.14,1.12,1.02,.92);for(const s of[-1,1])sph(k,.2,ha,s*.42,-.15,.04,.62,1.55,.95)}
 if(o.est==='rizo'){for(let i=0;i<34;i++){const a=i*2.399,y=1-(i/33)*1.25,r=Math.sqrt(Math.max(0,1-y*y));const X=Math.cos(a)*r*.52,Z=Math.sin(a)*r*.5-.08;if(Z>.2&&y<.55)continue;sph(k,.17,ha,X,y*.5+.02,Z)}}
 if(o.gafas){for(const s of[-1,1]){const t=add(k,new THREE.TorusGeometry(.135,.014,10,28),NG,s*.17,.04,.47);t.rotation.y=s*.16}box(k,.07,.018,.018,NG,0,.05,.49,0)}
 if(o.flor){for(let i=0;i<5;i++){const a=i*1.2566;sph(k,.055,M('#ff5d8f'),.36+Math.cos(a)*.06,.36+Math.sin(a)*.06,.22)}sph(k,.035,M('#ffd166'),.38,.36,.26)}
 const man=o.manga==='larga'?top:sk;this.arm=[-1,1].map(s=>{const a={s,u:cap(b,.088,.4,top),f:cap(b,.072,.36,man),h:new THREE.Group()};sph(b,.108,top,s*.335,2.06,0);b.add(a.h);sph(a.h,.085,sk,0,.04,0,.95,1.1,.6);a.nails=[];
  for(let i=0;i<4;i++){const x=(i-1.5)*.042,ln=[.07,.095,.09,.06][i];cap(a.h,.021,ln,sk,x,.13+ln/2,0);const n=sph(a.h,.021,M(o.una,{roughness:.1}),x,.165+ln,.012,.95,1.9,.6);a.nails.push(n)}const th=cap(a.h,.024,.07,sk,-s*.095,.07,.02);th.rotation.z=s*.7;return a});
 this.leg=[-1,1].map(s=>{const t=new THREE.Group();t.position.set(s*.15,1.16,0);g.add(t);const pm=o.falda?sk:pan;cap(t,.125,.36,pm,0,-.28,0);const c=new THREE.Group();c.position.y=-.55;t.add(c);cap(c,.1,.36,pm,0,-.24,0);const z=sph(c,.12,zap,0,-.53,.07,.8,.5,1.5);return{t,c}});
 this.ph=new THREE.Group();S.add(this.ph);box(this.ph,.2,.38,.03,M(o.funda||'#ff5d8f',{roughness:.35}),0,0,0);this.phs=new THREE.MeshBasicMaterial({color:'#dfe8ff'});box(this.ph,.17,.33,.005,this.phs,0,0,.018,0)}
 vis(x){this.g.visible=x;if(!x)this.ph.visible=false}
 pose(t,p){const g=this.g;this.vis(true);g.position.set(p.x||0,0,p.z||0);g.rotation.y=p.ry||0;const sit=p.sit||0;const w=p.walk,bob=w!=null?Math.abs(Math.sin(w))*.05:Math.sin(t*2.1+this.o.f)*.008;const drop=-.36*sit+bob+(p.jump||0);this.b.position.y=drop;this.b.rotation.set(p.lean||0,p.twist||0,p.roll||0);
  this.leg.forEach((L,i)=>{const s=i?1:-1;L.t.position.y=1.16+drop;if(sit){L.t.rotation.x=-1.5;L.c.rotation.x=1.45}else if(w!=null){const a=Math.sin(w+(i?Math.PI:0));L.t.rotation.x=-a*.6;L.c.rotation.x=.15+Math.max(0,Math.cos(w+(i?Math.PI:0)))*.85}else{L.t.rotation.x=0;L.c.rotation.x=0}});
  if(this.fa)this.fa.visible=!sit;g.scale.setScalar(this.o.esc||1);
  g.updateMatrixWorld(true);const sw=w!=null?Math.sin(w)*.38:0;const rest=[[-.47,1.16,.1+sw],[.47,1.16,.1-sw]];
  this.arm.forEach((a,i)=>{const s=a.s;let q=(i?p.B:p.A)||rest[i];let T=v(q);if(p.mundo&&(i?p.B:p.A)&&(i?p.mB:p.mA)!==0){}else T=g.localToWorld(T);T=this.b.worldToLocal(T);const O=new THREE.Vector3(s*.335,2.06,0),U=.5,F=.5;const d=T.clone().sub(O);let D=Math.min(d.length(),U+F-.004);d.normalize();const e=(U*U-F*F+D*D)/(2*D),hh=Math.sqrt(Math.max(0,U*U-e*e));const pol=v((i?p.pB:p.pA)||[s*.6,-1,-.35]);pol.addScaledVector(d,-pol.dot(d)).normalize();const E=O.clone().addScaledVector(d,e).addScaledVector(pol,hh),Z=O.clone().addScaledVector(d,D);seg(a.u,O,E);seg(a.f,E,Z);a.h.position.copy(Z);
   const hd=(i?p.hB:p.hA);const dir=hd?v(hd).normalize():Z.clone().sub(E).normalize();const X=new THREE.Vector3(),Zz=v((i?p.nB:p.nA)||[0,0,1]);X.crossVectors(dir,Zz).normalize();Zz.crossVectors(X,dir);a.h.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(X,dir,Zz))});
  this.h.rotation.set(p.hx||0,p.hy||0,p.hz||0);const bl=p.cerrados?1:((t*.9+this.o.f*1.7)%3.1<.13?1:0);const lk=p.look||[Math.sin(t*.7+this.o.f)*.015,0];
  this.eyes.forEach(e=>{e.visible=!bl;e.lid.visible=!!bl;e.p.position.set(lk[0],lk[1],0)});const c=p.ceja||0;const en=p.enojo||0;this.br.forEach(b=>{b.rotation.z=Math.PI/2-b.s*lr(c<0?.1-c*.4:.14,-.42,en);b.position.y=.262+(p.sube||0)*.045-en*.04});this.sk.color.copy(this.piel0).lerp(ROJO,(p.rojo||0)*.5);this.lag.forEach((l,i)=>{const q=p.llora==null?-1:(p.llora*.75+i*.5)%1;l.visible=q>=0;if(q>=0){l.position.set(l.s*(.19+.05*q),-.02-.3*q,.425-.07*q*q);l.scale.setScalar(Math.min(1,q*6)*(1-.3*q));l.scale.y*=1.35}});
  let m=p.boca||'son';if(p.habla){const e=voz(t);if(e>.1){m='abre';this.mo.abre.scale.set(1.05-.2*e,.35+1.05*e,1)}}for(const k in this.mo)this.mo[k].visible=k===m;
  const f=p.tel;this.ph.visible=!!f;if(f){g.updateMatrixWorld(true);const a=this.arm[f.i];this.ph.position.copy(a.h.localToWorld(v(f.o||[0,.13,.05])));this.ph.scale.setScalar(this.o.esc||1);this.ph.rotation.set(...(f.r||[-.5,(p.ry||0),0]));this.phs.color.set(f.c||'#ffd9de')}}
}
// ---------- escenarios
let sd=3;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
const wood=tex(1024,1024,(g)=>{for(let j=0;j<8;j++){let x=-rnd()*400;while(x<1024){const w=300+rnd()*260,q=Math.floor(rnd()*26);g.fillStyle=`rgb(${92+q},${50+q*.6},${38+q*.4})`;g.fillRect(x,j*128,w,128);g.strokeStyle='rgba(20,6,4,.6)';g.lineWidth=5;g.strokeRect(x,j*128,w,128);g.strokeStyle='rgba(30,10,6,.16)';g.lineWidth=2;for(let i=0;i<5;i++){g.beginPath();g.moveTo(x,j*128+20+i*22);g.lineTo(x+w,j*128+16+i*22+rnd()*8);g.stroke()}x+=w}}});wood.wrapS=wood.wrapT=THREE.RepeatWrapping;wood.repeat.set(2,1.3);
const cielo=(d)=>tex(512,512,(g)=>{const k=g.createLinearGradient(0,0,0,512);if(d){k.addColorStop(0,'#5fb4f0');k.addColorStop(1,'#ffe9c9')}else{k.addColorStop(0,'#0a1030');k.addColorStop(1,'#2a2f5c')}g.fillStyle=k;g.fillRect(0,0,512,512);
 if(d){g.fillStyle='#fff';[[120,130],[330,90]].forEach(([x,y])=>{for(const[a,b,r]of[[0,0,34],[36,8,28],[-34,10,26]]){g.beginPath();g.arc(x+a,y+b,r,0,7);g.fill()}})}else{g.fillStyle='#fff';for(let i=0;i<40;i++)g.fillRect(rnd()*512,rnd()*280,3,3);g.fillStyle='#fff6cf';g.beginPath();g.arc(390,110,40,0,7);g.fill()}
 for(let i=0;i<9;i++){const h=120+rnd()*190;g.fillStyle=d?'#a9b7cc':'#0c0f1f';g.fillRect(i*60,512-h,54,h);g.fillStyle=d?'#dfe8f2':'#ffd773';for(let y=0;y<h/34-1;y++)for(let x=0;x<3;x++)if(rnd()>.45)g.fillRect(i*60+8+x*15,512-h+12+y*34,8,14)}});
const cDia=cielo(1),cNoc=cielo(0),venM=[];
function ventana(p,x,y,z=-2.96,w=1.7,h=1.9){const f=M('#f0f0f3',{roughness:.35});box(p,w+.2,h+.2,.08,f,x,y,z);const m=new THREE.MeshBasicMaterial({map:cNoc});venM.push(m);add(p,new THREE.PlaneGeometry(w,h),m,x,y,z+.05,0);box(p,.06,h,.03,f,x,y,z+.07,0);box(p,w,.06,.03,f,x,y,z+.07,0);box(p,w+.4,.08,.26,f,x,y-h/2-.1,z+.1)}
function sofa(p,x,z,c,co){const g=new THREE.Group();g.position.set(x,0,z);p.add(g);const m=M(c,{roughness:.85});box(g,3.1,.42,1.15,m,0,.34,0);box(g,3.1,1.35,.34,m,0,.85,-.55);for(const s of[-1,1]){box(g,.34,.85,1.2,m,s*1.6,.5,0);const r=cyl(g,.17,.17,1.2,m,s*1.6,.94,0);r.rotation.x=Math.PI/2}for(const s of[-1,1])box(g,1.4,.2,1.0,M(co||c,{roughness:.9}),s*.72,.62,.08);const q=box(g,.7,.7,.2,M('#d01020'),1.05,1.05,-.2);q.rotation.set(-.25,-.2,.15);const q2=box(g,.7,.7,.2,M('#f2f2f5'),-1.1,1.05,-.2);q2.rotation.set(-.25,.2,-.12);return g}
function lampara(p,x,z){const g=new THREE.Group();g.position.set(x,0,z);p.add(g);cyl(g,.26,.3,.06,M('#17171a'),0,.03,0);cyl(g,.03,.03,2.3,M('#b9b9c0',{metalness:.7,roughness:.3}),0,1.2,0);const s=cyl(g,.24,.42,.5,new THREE.MeshStandardMaterial({color:'#fff1d8',emissive:'#ffcf8a',emissiveIntensity:.9}),0,2.5,0);return s}
function laptop(p,x,y,z,ry){const g=new THREE.Group();g.position.set(x,y,z);g.rotation.y=ry;p.add(g);const m=M('#c9c9d0',{metalness:.5,roughness:.35});box(g,.78,.035,.52,m,0,.02,0);const t=box(g,.78,.5,.03,m,0,.27,-.29);t.rotation.x=-.22;const s=add(g,new THREE.PlaneGeometry(.7,.42),new THREE.MeshBasicMaterial({color:'#e8efff'}),0,.275,-.27,0);s.rotation.x=-.22;const l=sph(g,.035,new THREE.MeshBasicMaterial({color:RED}),0,.28,-.312,1,1,.3);return g}
const cartT=tex(256,256,(g)=>{g.fillStyle='#c99561';g.fillRect(0,0,256,256);g.fillStyle='#e8c99a';g.fillRect(104,0,48,256);g.fillStyle='rgba(90,50,20,.35)';g.fillRect(0,0,256,5);g.fillRect(0,251,256,5)});
function caja3(p,w,h,d,x,y,z,ry=0){const g=new THREE.Group();g.position.set(x,y,z);g.rotation.y=ry;p.add(g);box(g,w,h,d,new THREE.MeshStandardMaterial({map:cartT,roughness:.85}),0,h/2,0);const e=add(g,new THREE.PlaneGeometry(w*.42,h*.42),new THREE.MeshStandardMaterial({color:'#f6f6f8'}),w*.24,h*.45,d/2+.006,0);const r=add(g,new THREE.PlaneGeometry(w*.42,h*.12),new THREE.MeshStandardMaterial({color:RED}),w*.24,h*.58,d/2+.009,0);return g}
function cuadro(p,x,y,w,h,fn){box(p,w+.1,h+.1,.05,M('#17171a'),x,y,-2.95);add(p,new THREE.PlaneGeometry(w,h),M('#fff',{map:tex(400,Math.round(400*h/w),fn)}),x,y,-2.915,0)}
// ---- casa de Juan (x=0)
const A=local(0,'#7d0f1c',wood,'#d8d8de','#2a0d10','#4a0a12');
ventana(A,-1.7,3.25);box(A,.2,5.2,4,M('#7d0f1c',{roughness:.85}),4.2,2.6,2.1,0);sofa(A,-1.9,-1.75,'#2b2c36','#3a3b48');const lamA=lampara(A,.15,-2.3);
const esc=new THREE.Group();A.add(esc);{const w=M('#e9e9ee',{roughness:.35}),l=M('#17171a');box(esc,2.7,.09,1.05,w,2.05,1.1,-.55);for(const a of[-1.2,1.2])for(const b of[-.42,.42])box(esc,.09,1.08,.09,l,2.05+a,.54,-.55+b);box(esc,2.4,.5,.05,l,2.05,.8,-.95)}
const lapA=laptop(esc,2.75,1.15,-.6,Math.PI-.55);const taza=cyl(esc,.09,.075,.19,M(RED,{roughness:.3}),1.05,1.24,-.35);
const silla=(p,x,z)=>{const m=M('#17171a');box(p,.8,.1,.75,m,x,.7,z);box(p,.8,1.0,.1,m,x,1.35,z-.4);cyl(p,.05,.05,.65,M('#b9b9c0',{metalness:.7,roughness:.3}),x,.35,z);cyl(p,.34,.36,.05,m,x,.03,z)};silla(A,2.0,-1.6);
plant(A,3.7,0,-2.3,'#e9e9ee',1.6);
const ck=new THREE.Group();ck.position.set(3.1,3.9,-2.9);A.add(ck);{const a=cyl(ck,.5,.5,.1,M('#e4e4ea',{metalness:.5,roughness:.3}),0,0,0);a.rotation.x=Math.PI/2;const b=cyl(ck,.44,.44,.1,M('#f6f1ee'),0,0,.02);b.rotation.x=Math.PI/2;for(let i=0;i<12;i++){const q=i*Math.PI/6,m=box(ck,.025,i%3?.06:.1,.02,M('#1a1a1d'),Math.sin(q)*.36,Math.cos(q)*.36,.08,0);m.rotation.z=-q}}
const hH=new THREE.Group(),hM=new THREE.Group();ck.add(hH,hM);box(hH,.045,.22,.02,M('#1a1a1d'),0,.1,.1,0);box(hM,.03,.34,.02,M(RED),0,.16,.12,0);const reloj=(h)=>{hH.rotation.z=-h*Math.PI/6;hM.rotation.z=-h*Math.PI*2};
const calT=tex(256,320,()=>{});let calD='';const cal=(d,n)=>{if(calD===d+n)return;calD=d+n;const g=calT._g;g.fillStyle='#f6f1ee';g.fillRect(0,0,256,320);g.fillStyle=RED;g.fillRect(0,0,256,84);g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle';g.font='800 52px Inter';g.fillText(d,128,46);g.fillStyle='#17171a';g.font='800 150px Inter';g.fillText(n,128,206);calT.needsUpdate=true};
box(A,.82,1.02,.06,M('#2a0d10'),3.1,2.55,-2.95);add(A,new THREE.PlaneGeometry(.74,.94),M('#fff',{map:calT}),3.1,2.55,-2.91,0);
cuadro(A,1.05,3.55,1.2,.95,(g,w,h)=>{g.fillStyle='#17171a';g.fillRect(0,0,w,h);g.fillStyle=RED;g.beginPath();g.arc(w*.3,h*.42,60,0,7);g.fill();g.fillStyle='#f4f4f6';g.beginPath();g.moveTo(40,h);g.lineTo(w*.55,h*.35);g.lineTo(w-20,h);g.fill()});
// extras del negocio (solo al final)
const FIN=new THREE.Group();A.add(FIN);const sgJP=neon('JUAN & PEDRO','#ff3b4e',3.3,.71,165);sgJP.position.set(.45,4.62,-2.84);FIN.add(sgJP);
caja3(FIN,.8,.6,.6,3.3,0,.35,.2);caja3(FIN,.6,.45,.5,3.3,.6,.35,-.1);caja3(FIN,.75,.55,.6,-3.55,0,.45,.3);caja3(FIN,.55,.42,.45,-3.55,.55,.45,0);
const PAQ=new THREE.Group();A.add(PAQ);caja3(PAQ,.5,.36,.4,1.35,1.145,-.55,.25);caja3(PAQ,.4,.3,.35,1.3,1.505,-.55,-.2);
// mesa de la familia
const MF=new THREE.Group();A.add(MF);{const w=M('#f1f1f4',{roughness:.3}),l=M('#e10600');box(MF,2.5,.09,.95,w,.2,.98,.75);for(const a of[-1.1,1.1])box(MF,.1,.94,.7,l,.2+a,.48,.75)}const lapF=laptop(MF,.2,1.03,.72,Math.PI);
// ---- casa de Pedro (x=14.4)
const B=local(14.4,'#c9cad3',chk,'#e10600','#f4f4f6','#e9e9ee');ventana(B,1.9,3.2);sofa(B,-1.6,-1.8,'#a30d18','#c01622');const lamB=lampara(B,.55,-2.35);plant(B,3.4,0,-1.9,'#e10600',1.7);
cuadro(B,-1.6,3.5,1.5,1.0,(g,w,h)=>{g.fillStyle='#e10600';g.fillRect(0,0,w,h);g.fillStyle='#fff';g.beginPath();g.arc(w/2,h/2,80,0,7);g.fill();g.fillStyle='#17171a';g.fillRect(0,h*.72,w,20)});
// ---- calle (x=7.2)
const night=M('#151a2c',{roughness:1}),CAL=new THREE.Group();S.add(CAL);box(CAL,90,.2,30,M('#0c0e16'),7,-.7,-2,0);box(CAL,30,.5,6.4,new THREE.MeshStandardMaterial({color:'#343746',roughness:.28,metalness:.25}),7.2,-.26,0,0);
const winC=['#ffd773','#8fc7e8','#ffd773','#20263c'].map(c=>new THREE.MeshBasicMaterial({color:c}));
[[-14,9,5],[-6,12,5],[1,8,4],[5.2,7.5,3.6],[9.4,10,4.2],[14,7,4],[20,9,5],[29,13,5]].forEach(([x,h,w])=>{box(CAL,w,h,2,night,x,h/2-.6,-9,0);for(let i=0;i<w/.95-1;i++)for(let j=0;j<h/1.2-1;j++){const k=Math.floor(rnd()*5);if(k<3)box(CAL,.36,.5,.05,winC[k],x-w/2+.7+i*.95,j*1.2+.6,-7.97,0)}});
{const p=M('#15161c');cyl(CAL,.07,.09,4.9,p,7.2,2.3,-1.4);const l=new THREE.Mesh(new THREE.SphereGeometry(.28,20,16),new THREE.MeshBasicMaterial({color:'#fff6cf'}));l.position.set(7.2,4.9,-1.4);CAL.add(l)}
const NL=420,llu=new THREE.InstancedMesh(new THREE.CylinderGeometry(.007,.007,.34,4),new THREE.MeshBasicMaterial({color:'#b8cdf2',transparent:true,opacity:.5}),NL),lp=[];S.add(llu);llu.frustumCulled=false;for(let i=0;i<NL;i++)lp.push([rnd()*12+1.2,rnd()*7,rnd()*6-2.4,9+rnd()*4]);
const m4=new THREE.Matrix4(),lluvia=(t)=>{llu.visible=true;lp.forEach((p,i)=>{let y=((p[1]-t*p[3])%7+7)%7;m4.makeTranslation(p[0],y,p[2]);llu.setMatrixAt(i,m4)});llu.instanceMatrix.needsUpdate=true};
// ---- pirámide (x=-60)
const HX=-60,PI3=new THREE.Group();PI3.position.set(HX,0,0);S.add(PI3);
{const bg=tex(512,512,(g)=>{const k=g.createRadialGradient(256,250,20,256,256,360);k.addColorStop(0,'#8c0c16');k.addColorStop(1,'#14040a');g.fillStyle=k;g.fillRect(0,0,512,512)});const p=new THREE.Mesh(new THREE.PlaneGeometry(40,26),new THREE.MeshBasicMaterial({map:bg}));p.position.set(0,5,-9);PI3.add(p)}
{const f=add(PI3,new THREE.PlaneGeometry(40,22),M('#1a070b',{roughness:.35,metalness:.2}),0,0,0,0);f.rotation.x=-Math.PI/2}
const peones=[],losas=[],monP=[];const oro=M('#f2b632',{metalness:.75,roughness:.28,emissive:'#6b4300',emissiveIntensity:.35});
for(let n=0;n<5;n++){const y=(4-n)*1.08,w=(n+1)*.98;const l=box(PI3,w+.1,.14,1.1,M(n?'#2c2d36':RED,{roughness:.4}),0,y+.07,0);l.n=n;l.y0=y+.07;losas.push(l);for(let i=0;i<=n;i++){const g=new THREE.Group();PI3.add(g);const c=n?(n==4?'#8a8b96':['#d8d8de','#f0f0f3','#b5b6c0'][(i+n)%3]):RED,m=M(c,{roughness:.45});const q=add(g,new THREE.CylinderGeometry(.1,.27,.5,20),m,0,.25,0);sph(g,.19,m,0,.62,0);if(!n){const co=cyl(g,.17,.13,.14,oro,0,.86,0);for(let j=0;j<5;j++)sph(g,.045,oro,Math.cos(j*1.257)*.15,.96,Math.sin(j*1.257)*.15)}g.x0=(i-n/2)*.98;g.y0=y+.14;g.n=n;g.i=i;g.s=rnd();peones.push(g)}}
for(let i=0;i<22;i++){const c=cyl(PI3,.13,.13,.04,oro,0,0,0);c.s=rnd();c.k=i;monP.push(c)}
// confeti
const confC=[RED,'#ffffff','#f2b632','#ff5d6c','#17171a'],conf=[];for(let i=0;i<60;i++){const c=new THREE.Mesh(new THREE.PlaneGeometry(.1,.15),new THREE.MeshBasicMaterial({color:confC[i%5],side:2}));c.r=[rnd(),rnd(),rnd(),rnd()];S.add(c);conf.push(c)}
const confeti=(u,x,y,z)=>conf.forEach(c=>{const[a,b,d,e]=c.r,vx=(a-.5)*5,vy=3.2+b*3.4,vz=(d-.35)*2.4;c.visible=u>0&&u<3.2;c.position.set(x+vx*Math.min(u,1.4)*.8,y+vy*u-3.1*u*u+Math.max(0,u-1)*1.6*u,z+vz*Math.min(u,1.3));c.rotation.set(u*6*a+a*6,u*5*b,e*6+u*3)});
// ---------- luces
const hemi=new THREE.HemisphereLight('#8a93c8','#2a1a20',.55);S.add(hemi);
const SM=+(Q.get('sm')||1024),spot=(x,y,z,tx,ty,tz,c,i,ang=.95)=>{const l=new THREE.SpotLight(c,i,22,ang,.55,1.3);l.position.set(x,y,z);l.target.position.set(tx,ty,tz);l.castShadow=true;l.shadow.mapSize.set(SM,SM);l.shadow.bias=-.0006;l.shadow.normalBias=.03;l.shadow.radius=4;S.add(l,l.target);return l};
const LA=spot(.4,5.0,5.4,.2,1.3,-1.4,'#ffe2cf',58),LAr=new THREE.PointLight('#ffb27a',10,8,1.5);LAr.position.set(.2,2.6,-1.7);S.add(LAr);
const LB=spot(13.6,5.0,5.4,14.4,1.3,-1.4,'#fff0ea',46),LBr=new THREE.PointLight('#ffb27a',9,8,1.5);LBr.position.set(15,2.6,-1.7);S.add(LBr);
const LC=spot(6.2,6.2,5.2,6.9,1.2,-.2,'#cdd6ff',75,.85),LCw=new THREE.PointLight('#ffe9a8',18,10,1.3);LCw.position.set(7.2,4.7,-.6);S.add(LCw);
const LH=new THREE.SpotLight('#ffe6d8',150,26,.8,.6,1.2);LH.position.set(HX-5,9,8);LH.target.position.set(HX,2,0);LH.castShadow=true;LH.shadow.mapSize.set(SM,SM);LH.shadow.bias=-.0005;S.add(LH,LH.target);
const CF=new THREE.PointLight('#fff0e6',5.5,9,1.1);S.add(CF);
const PF=new THREE.PointLight('#bcd2ff',0,3.2,1.4);S.add(PF); // luz de la pantalla en la cara
// ---------- personajes
const J=new Persona({h:1,f:.3,piel:'#e3a67f',top:'#eeeef2',pant:'#25355f',zap:'#e10600',pelo:'#2a1512',est:'corto',una:'#eab597',manga:'larga',capucha:1,iris:'#5a2f1a',funda:'#17171a'});
const PE=new Persona({h:1,f:1.7,piel:'#b97a55',top:'#17171a',del:'#c10d1c',pant:'#3a3b46',zap:'#f4f4f6',pelo:'#17100d',est:'lado',barba:1,una:'#d09a78',manga:'larga',iris:'#3a1d10',funda:'#e10600'});
const KI=new Persona({h:1,f:2.6,piel:'#f0bd98',top:'#6a1fa0',pant:'#17171a',zap:'#f2b632',pelo:'#d9a441',ceja:'#8a5a18',est:'corto',oscuras:1,cadena:1,una:'#f6cdb0',manga:'larga',funda:'#f2b632'});
const V=new Persona({f:1.4,piel:'#c98a63',top:'#ffb3c7',pant:'#25355f',zap:'#f4f4f6',pelo:'#3b1c10',est:'largo',una:RED,labio:'#c93a4a',flor:1,manga:'larga'});
const SO=new Persona({f:.9,esc:.66,piel:'#e3a67f',top:'#e10600',falda:'#e10600',pant:'#e10600',zap:'#fff',pelo:'#2a1512',est:'mono',una:'#ffb3c7',labio:'#d9606a',iris:'#5a2f1a',manga:'corta'});
const MA=new Persona({h:1,f:2.1,esc:.7,piel:'#b97a55',top:'#f0f0f3',pant:'#17171a',zap:'#e10600',pelo:'#17100d',est:'corto',una:'#d09a78',manga:'corta',iris:'#3a1d10'});
const CAST=[J,PE,KI,V,SO,MA];
// ---------- planos: [inicio, función(t,u,k)] o [inicio, {A:arriba/izquierda, B:abajo/derecha}] (pantalla dividida)
const T={};for(const c in LN)T[c]=[LN[c].a,LN[c].b];
let ASP=W/H;const setCam=(p,l,fov=38)=>{cam.aspect=ASP;cam.position.set(...p);cam.lookAt(...l);cam.fov=fov;cam.updateProjectionMatrix()};
const mix=(a,b,k)=>a.map((x,i)=>lr(x,b[i],k)),L2=(a,b)=>LAND?a:b;
const P=[];const plano=(a,f)=>P.push([a,f]);
let dim=1,dia=0,gris=0,sacude=0,conPaq=0,conFin=0,conMesa=0;
const oreja=(i,dr=0,c)=>i?{B:[.47,2.48-dr,.12],pB:[1,-1,.1],hB:[-.15,1,-.05],tel:{i:1,o:[-.02,.1,.04],r:[.15,1.25,.12],c}}:{A:[-.47,2.48-dr,.12],pA:[-1,-1,.1],hA:[.15,1,-.05],tel:{i:0,o:[.02,.1,.04],r:[.15,-1.25,-.12],c}};
const leer=(dr=0)=>({B:[.2,1.86-dr,.5],pB:[.8,-1,0],hB:[-.1,1,.1],tel:{i:1,o:[0,.14,.06],r:[Math.PI-.35,0,0],c:'#cfe0ff'}});
const mesa={A:[-.42,1.5-.27,.66],hA:[.2,-.1,1],nA:[0,1,0]};
const escJ=(t,o={})=>J.pose(t,{x:2.0,z:-1.5,sit:1,...mesa,B:[.42,1.23,.66],hB:[-.2,-.1,1],nB:[0,1,0],...o});
const sofJ=(t,o={})=>J.pose(t,{x:-1.9,z:-1.5,sit:1,A:[-.42,1.0,.5],hA:[0,-.2,1],nA:[0,1,0],B:[.42,1.0,.5],hB:[0,-.2,1],nB:[0,1,0],...o});
// cámara de media pantalla: cabeza en (x,y,z)
const media=(x,y,z,d,yaw,arr)=>{const s=L2(-.12,arr?.42:-.1)*d/4;setCam([x+Math.sin(yaw)*d,y+.12+s*.5,z+Math.cos(yaw)*d],[x,y+s,z],38)};
const gesto=(t,a=1)=>Math.sin(t*5.2)*.09*a+Math.sin(t*8.7)*.04*a;
const cara=(o,x,y,z,i)=>{PF.position.set(x,y,z);PF.intensity=i};
// 0 · la foto que se rompe
const abrazo=(t,o={},d={})=>{J.pose(t,{x:-.62,z:.6,ry:.12,B:[.75,2.0,.1],pB:[.3,-1,-.6],hB:[1,.2,.1],A:[-.55,2.35,.4],hA:[-.1,1,0],pA:[-1,-.8,0],boca:'son',sube:.5,ceja:.2,hz:-.08,...o});PE.pose(t,{x:.62,z:.6,ry:-.12,A:[-.75,2.0,.05],pA:[-.3,-1,-.6],hA:[-1,.2,.1],B:[.55,2.35,.4],hB:[.1,1,0],pB:[1,-.8,0],boca:'son',sube:.5,ceja:.2,hz:.08,...d})};
plano(0,(t,u,k)=>{abrazo(t);dim=1.05;setCam(mix([0,2.7,L2(6.2,8.2)],[0,2.7,L2(5.7,7.5)],k),[0,L2(2.35,2.55),.6],L2(38,38))});
// 1 · Pedro llama
const pedT=(t,o={})=>PE.pose(t,{x:14.7,z:.1,ry:.12,...oreja(1),A:[-.5,1.9+gesto(t),.5],hA:[-.3,.8,.5],pA:[-1,-1,0],...o});
const juaT=(t,o={})=>sofJ(t,{ry:-.08,...oreja(0,.36),...o});
plano(T.ped1[0]-.22,{A:(t,u,k)=>{pedT(t,{habla:1,sube:.8,ceja:.3,hz:.05*Math.sin(t*3),jump:Math.max(0,Math.sin(u*7))*.04});media(14.7,2.8,.1,lr(4.4,3.7,ss(0,1,k)),-.12,1)},
 B:(t,u,k)=>{const e=ss(1.8,2.4,u);juaT(t,{sube:.3+e*.6,ceja:.2,boca:'son',look:[lr(-.02,.02,e),.02],hz:-.06,jump:e*Math.max(0,Math.sin(u*9))*.03});media(-1.9,2.44,-1.5,lr(4.2,3.5,k),.14,0)}});
// 2 · Juan emocionado
plano(T.jua1[0]-.1,(t,u,k)=>{juaT(t,{habla:1,sube:1,ceja:.3,B:[.6,2.05+gesto(t,1.4),.55],hB:[.2,1,.2],pB:[1,-1,0],hz:.06*Math.sin(t*5),jump:Math.max(0,Math.sin(u*8))*.06,ojos:ss(.9,1.2,u)});setCam(mix([-1.3,2.6,3.6],[-1.65,2.6,L2(1.9,2.5)],ss(0,1,k)),[-1.9,L2(2.3,2.45),-1.5],42)});
// 3 · invierte
plano(T.inv[0]-.14,(t,u,k)=>{reloj(9+u*.05);cal('LUN','5');escJ(t,{...leer(.36),hx:.16,look:[.015,-.03],boca:'son',ceja:.15,sube:.5,hz:.04*Math.sin(t*3)});cara(0,2.15,2.05,-.6,2.5);setCam(mix([1.6,2.8,3.6],[2.2,2.7,2.4],ss(0,1,k)),[2.05,L2(2.1,1.75),-1.4],42)});
// 4 · la plataforma cae
const tEx=wt('cae',5);
plano(T.cae[0]-.12,(t,u,k)=>{dia=1;reloj(8);cal('MAR','6');const e=ss(tEx-.05,tEx+.3,t);dim=lr(1.1,.6,e);gris=e*.35;escJ(t,{...leer(.36),hx:lr(.05,.12,e),hy:e*Math.sin(t*22)*.05*(1-ss(tEx+.3,tEx+.9,t)),boca:e>.5?'triste':'son',ceja:lr(.2,-.8,e),sube:lr(.4,1,e),look:[.015,-.03]});setCam(mix([2.5,2.6,3.4],[2.15,2.55,1.9],ss(0,1,k)),[2.05,L2(2.15,1.85),-1.4],42)});
// 5 · llora
plano(T.jua2[0]-.12,(t,u,k)=>{dia=1;reloj(8.2);cal('MAR','6');dim=.5;gris=.55;escJ(t,{A:[-.3,2.38,.42],hA:[.2,1,-.1],nA:[0,0,-1],pA:[-1,-.8,.3],B:[.3,2.38,.42],hB:[-.2,1,-.1],nB:[0,0,-1],pB:[1,-.8,.3],habla:1,boca:'triste',ceja:-1,sube:.7,llora:u,hx:.1+.05*Math.sin(t*3),hz:Math.sin(t*2)*.06,lean:.05,look:[0,-.025]});J.arm.forEach((a,i)=>{});setCam(mix([2.0,2.5,2.3],[2.0,2.48,1.35],ss(0,1,k)),[2.0,L2(2.4,2.55),-1.5],42)});
// 6 · la pirámide
const tP=wt('ponzi',4)+.12;
const piram=(t,u)=>{const ap=u*2.6;peones.forEach(g=>{const s=bk((4-g.n)*.13+.05*g.i,(4-g.n)*.13+.35+.05*g.i,u);let x=g.x0,y=g.y0,z=0,r=0;const f=t-tP-(4-g.n)*.05;if(f>0){const v=(g.s-.5)*4+g.x0*1.2,vy=1.2+g.s*2.2;x+=v*f;y=g.y0+vy*f-7.5*f*f;z=(g.s*7%1)*2.6*f;r=(g.s-.5)*9*f;if(y<.12){y=.12;r=Math.sign(r||1)*Math.min(Math.abs(r),1.57)}}g.position.set(x,y,z);g.rotation.set(0,0,r);g.scale.setScalar(Math.max(.001,s))});
 losas.forEach(l=>{const s=ss((4-l.n)*.13,(4-l.n)*.13+.2,u),f=t-tP-(4-l.n)*.05;l.scale.set(Math.max(.001,s),1,1);let y=l.y0,r=0;if(f>0){y=Math.max(.08,l.y0-7.5*f*f);r=(l.n%2?1:-1)*Math.min(.35,f*1.1)*(l.y0>.5?1:.1)}l.position.y=y;l.rotation.z=r});
 monP.forEach((c,i)=>{const q=(u*.75+c.s)%1,n=Math.floor(c.s*5),x0=(n-2)*.98;const f=t-tP;if(f>0){c.position.set((c.s-.5)*7*(.4+f),Math.max(.05,3+3*c.s+2*f-7.5*f*f),1.2+f*c.s*2)}else c.position.set(lr(x0,0,q),lr(.6,5.6,q),.75);c.visible=u>.6;c.rotation.set(Math.PI/2+.3,u*3+i,0)})};
plano(T.ponzi[0]-.22,(t,u,k)=>{piram(t,u+.25);sacude=t>tP?14*Math.max(0,1-(t-tP)*1.6):0;setCam(mix([HX-2.2,3.6,L2(12.5,14.5)],[HX+.6,2.8,L2(10.2,12.6)],ss(0,1,k)),[HX,L2(2.7,3.3),0],38)});
// 7 · la pelea
const pelea={A:(t,u,k)=>{const h=t>T.ped2[0]-.05;gris=.25;dim=.8;pedT(t,{habla:h,boca:'triste',ceja:-.9,sube:.8,hz:Math.sin(t*4)*.05,hx:h?0:.08,A:[-.55,2.0+gesto(t,h?1.3:.2),.5],llora:h?u:null});media(14.7,2.8,.1,lr(4.0,3.4,k),-.12,1)},
 B:(t,u,k)=>{const h=t<T.jua3[1];dim=.8;gris=.25;J.pose(t,{x:-.5,z:-.2,ry:-.08,...oreja(0),habla:h,boca:'triste',enojo:1,rojo:h?.9:.6,B:[.55,2.3+Math.sin(t*13)*(h?.13:.02),.55],hB:[-.1,1,.2],pB:[1,-.8,0],hx:.06,lean:h?.1:.04,look:[.0,.0]});media(-.5,2.8,-.1,lr(4.0,3.3,k),.12,0);sacude=h?7:0}};
plano(T.jua3[0]-.16,pelea);
// 8 · dejan de hablarse (lluvia)
plano(T.roto[0]-.2,(t,u,k)=>{lluvia(t);gris=.45;dim=1.9;const p=ss(0,1,k)*.0+k;J.pose(t,{x:lr(8.4,5.3,p),z:.2,ry:-Math.PI/2+.25,walk:u*5.6,boca:'triste',ceja:-.8,sube:.5,hx:.24,hy:-.35*ss(.2,.45,k),look:[0,-.03]});PE.pose(t,{x:lr(5.9,9.0,p),z:1.35,ry:Math.PI/2-.25,walk:u*5.6+1,boca:'triste',ceja:-.8,sube:.5,hx:.24,hy:.35*ss(.2,.45,k),look:[0,-.03]});setCam(mix([7.2,2.3,L2(8.0,9.4)],[7.2,2.8,L2(9.2,11.6)],ss(0,1,k)),[7.2,L2(2.1,2.5),0],38)});
// 9 · suena otra vez
plano(T.peor[0]-.16,(t,u,k)=>{dim=.42;gris=.35;cara(0,-1.75,2.0,-.7,3+2*Math.sin(t*20));sofJ(t,{...leer(.36),boca:'plana',ceja:-.3,sube:.5,hx:.15,look:[.015,-.03]});setCam(mix([-1.3,2.5,2.6],[-1.6,2.5,1.8],k),[-1.9,L2(2.25,2.4),-1.5],42)});
// 10 · el nuevo amigo
plano(T.kik[0]-.1,{A:(t,u,k)=>{KI.pose(t,{x:7.0,z:.7,ry:.1,...oreja(1,0),habla:1,sube:.9,ceja:.3,A:[-.6,2.15+gesto(t,1.3),.5],hA:[-.1,1,.2],pA:[-1,-.9,0],hz:.06*Math.sin(t*4)});media(7.0,2.8,.7,lr(4.3,3.6,k),-.1,1)},
 B:(t,u,k)=>{const e=ss(.5,1.2,u);dim=.75;juaT(t,{boca:e>.4?'son':'plana',ceja:lr(-.3,.2,e),sube:.4+e*.6,look:[.02,.02],hz:-.08});media(-1.9,2.44,-1.5,lr(4.0,3.4,k),.14,0)}});
// 11 · vuelve a caer
plano(T.otra[0]-.12,(t,u,k)=>{dim=.5;gris=.55;reloj(8);cal('VIE','16');const e=ss(.35,.9,u);escJ(t,{A:[-.3,lr(1.4,1.62,e),.72],hA:[.5,.6,.1],nA:[0,0,-1],pA:[-1,-.6,0],B:[.3,lr(1.4,1.62,e),.72],hB:[-.5,.6,.1],nB:[0,0,-1],pB:[1,-.6,0],lean:lr(.05,.42,e),hx:lr(.1,.45,e),boca:'triste',ceja:-1,sube:.6,cerrados:e>.6});setCam(mix([2.6,2.6,2.8],[2.7,2.8,3.4],k),[2.05,L2(2.0,1.7),-1.2],42)});
// 12 · la noche en que ve Sumiago
const tS=wt('noche',12)-.05,tV=wt('noche',8);
const nocJ=(t,o)=>{const e=ss(tV,tV+.5,t);cara(0,-1.75,2.0,-.72,2.6+e*1.6);PF.color.set(e>.3?'#ffd2cc':'#bcd2ff');sofJ(t,{...leer(.36),hx:.17,look:[.012,-.032],boca:e>.5?'son':'plana',ceja:lr(-.35,.3,e),sube:lr(.2,1,e),A:[.0,1.72+.05*Math.max(0,Math.sin(t*6))*(1-e),.62],hA:[.6,.7,-.1],pA:[-1,-1,0],...o})};
plano(T.noche[0]-.3,(t,u,k)=>{dim=.5;gris=.25*(1-ss(tV,tV+.6,t));nocJ(t);setCam(mix([-.9,2.8,L2(4.0,4.9)],[-1.4,2.7,L2(3.2,3.9)],ss(0,1,k)),[-1.9,L2(2.05,1.55),-1.5],42)});
plano(tS-.1,(t,u,k)=>{dim=lr(.6,.95,ss(0,1.6,u));nocJ(t,{sube:1});setCam(mix([-1.5,2.65,2.9],[-1.75,2.6,L2(1.9,2.4)],ss(0,1,k)),[-1.9,L2(2.25,1.95),-1.5],42)});
// 13 · se registra y prueba las herramientas
plano(T.reg[0]-.14,(t,u,k)=>{dia=1;reloj(9);cal('LUN','19');escJ(t,{x:1.9,ry:.32,B:[.35+Math.sin(t*19)*.02,1.27+Math.abs(Math.sin(t*12))*.03,.74],A:[-.1+Math.sin(t*17)*.02,1.27+Math.abs(Math.cos(t*13))*.03,.8],hx:.12,look:[.02,-.02],boca:'son',ceja:.2,sube:.6});setCam(mix([1.0,2.8,3.4],[1.7,2.65,2.6],ss(0,1,k)),[2.05,L2(2.0,1.65),-1.3],42)});
// 14 · primera venta
plano(T.jua4[0]-.12,(t,u,k)=>{dia=1;dim=1.1;reloj(11);cal('JUE','22');J.pose(t,{x:.1,z:.7,ry:0,habla:1,boca:'son',sube:1,ceja:.3,A:[-.72,2.95+Math.sin(t*12)*.07,.2],hA:[-.2,1,0],pA:[-1,-.3,0],B:[.72,2.95+Math.cos(t*12)*.07,.2],hB:[.2,1,0],pB:[1,-.3,0],jump:Math.abs(Math.sin(u*6.2))*.22});confeti(u,.1,2.2,1.0);setCam(mix([.1,2.4,L2(5.8,7.2)],[.1,2.5,L2(5.2,6.5)],k),[.1,L2(2.45,2.35),.6],42)});
// 15 · producto real, cliente real
const cajaM=new THREE.Group();S.add(cajaM);caja3(cajaM,.52,.42,.4,0,-.21,0);
const tL=wt('real',7)-.1;
plano(T.real[0]-.12,(t,u,k)=>{dia=1;conPaq=1;const e=ss(.9,1.5,u),cx=lr(-.32,.32,e);J.pose(t,{x:-.95,z:.8,ry:Math.PI/2-.55,mundo:0,A:[-.2,1.75,lr(.68,.55,e)],hA:[.2,.2,1],nA:[1,0,0],B:[.2,1.75,lr(.68,.55,e)],hB:[-.2,.2,1],nB:[-1,0,0],boca:'son',sube:.6,ceja:.2,hy:.1});V.pose(t,{x:.95,z:.8,ry:-Math.PI/2+.55,A:[-.2,1.75,lr(.5,.68,e)],hA:[.2,.2,1],nA:[1,0,0],B:[.2,1.75,lr(.5,.68,e)],hB:[-.2,.2,1],nB:[-1,0,0],boca:'son',sube:.8,ceja:.2,hy:-.1,jump:e*Math.max(0,Math.sin(u*8))*.05});cajaM.visible=true;cajaM.position.set(cx,1.86,1.2);setCam(mix([.2,2.6,L2(5.8,8.4)],[0,2.5,L2(5.2,7.8)],ss(0,1,k)),[0,L2(2.15,1.85),.8],40)});
plano(tL,(t,u,k)=>{dia=1;conPaq=1;const c=ss(wt('real',12)-.15,wt('real',12)+.15,t);J.pose(t,{x:.1,z:.5,ry:.1,...(c>.5?oreja(0):leer()),boca:'son',sube:.6,ceja:.2,hx:c>.5?0:.15,look:c>.5?[0,.01]:[.015,-.03]});setCam(mix([.4,2.8,L2(4.8,5.8)],[.2,2.8,L2(4.2,5.1)],k),[.1,L2(2.55,2.1),.5],42)});
// 16 · se reconcilian
const paz={A:(t,u,k)=>{const h=t>T.ped3[0]-.05,s=ss(T.jua5[0]+1.6,T.ped3[0],t);dim=.95;dia=1;pedT(t,{habla:h,boca:s>.45?'son':'plana',ceja:lr(-.6,.1,s),sube:.6+.3*s,llora:s>.2&&!h?u*.55:null,A:[-.18,1.95,.42],hA:[.6,.7,.1],nA:[0,0,-1],hz:.04*Math.sin(t*2)});media(14.7,2.8,.1,lr(4.2,3.5,k),-.12,1)},
 B:(t,u,k)=>{dia=1;const s=ss(wt('jua5',2),wt('jua5',4),t),h=t<T.jua5[1];J.pose(t,{x:.1,z:.5,ry:-.05,...oreja(0),habla:h,boca:s>.5?'son':'triste',ceja:lr(-.9,.1,s),sube:.6,B:[lr(.15,.5,s),1.95+gesto(t,s*.8),.5],hB:[lr(-.6,.1,s),.8,.2],nB:[0,0,s>.5?1:-1],pB:[1,-1,0],hx:lr(.1,0,s)});media(.1,2.8,.5,lr(4.2,3.4,k),.12,0)}};
plano(T.jua5[0]-.16,paz);
// 17 · socios y familia
const sala=()=>{dia=1;conFin=1;esc.visible=false;dim=1.08;reloj(10);cal('SÁB','24')};
plano(T.fam[0]-.16,(t,u,k)=>{sala();const q=ss(.0,.45,u);abrazo(t,{x:-.6,z:.7,A:[-.62,2.5+Math.sin(t*7)*.05,.35]},{x:.6,z:.7,B:[.62,2.5+Math.cos(t*7)*.05,.35]});setCam(mix([-.5,2.7,L2(6.4,8.4)],[.2,2.7,L2(5.8,7.6)],ss(0,1,k)),[.1,L2(2.65,2.6),.5],40)});
const fam=(t,o={})=>{conMesa=1;SO.pose(t,{x:-.38,z:.05,ry:.12,A:[-.2,1.68,.75],hA:[.2,-.1,1],nA:[0,1,0],B:[.36+Math.sin(t*15)*.03,1.68+Math.abs(Math.sin(t*11))*.05,.8],hB:[-.1,-.1,1],nB:[0,1,0],boca:'son',sube:.7,ceja:.2,hx:.12,hy:.25,look:[.02,-.02],...o.s});MA.pose(t,{x:.78,z:.05,ry:-.12,A:[-.4,1.6,.72],hA:[.1,-.1,1],nA:[0,1,0],B:[.62,2.0+Math.sin(t*6)*.08,.4],hB:[0,1,.1],boca:'son',sube:.8,ceja:.2,hx:.05,hy:-.25,look:[-.02,-.02],...o.m});
 J.pose(t,{x:-1.12,z:-.35,ry:.35,B:[.45,1.75,.5],hB:[.5,.5,.6],boca:'son',sube:.6,ceja:.2,hx:.12,hy:.1,look:[.02,-.03],...o.j});PE.pose(t,{x:1.5,z:-.35,ry:-.35,A:[-.45,1.75,.5],hA:[-.5,.5,.6],boca:'son',sube:.6,ceja:.2,hx:.12,hy:-.1,look:[-.02,-.03],...o.p})};
plano(wt('fam',6)-.1,(t,u,k)=>{sala();fam(t);setCam(mix([-.5,2.7,L2(6.4,8.6)],[.45,2.6,L2(5.6,7.8)],ss(0,1,k)),[.2,L2(2.0,1.9),.2],40)});
// 18 · cierre
plano(T.cta[0]-.12,(t,u,k)=>{sala();const w=(f)=>({hB:[Math.sin(t*9+f)*.3,1,.05]}),w2=(f)=>({hA:[Math.sin(t*9+f)*.3,1,.05]});fam(t,{s:{B:[.62,2.1,.35],...w(0),hx:0,hy:0,look:[0,0],ry:0},m:{hx:0,hy:0,look:[0,0],...w(1),ry:0},j:{A:[-.75,2.45,.3],pA:[-1,-.6,0],...w2(2),hx:0,hy:0,ry:.2,look:[0,0]},p:{B:[.75,2.45,.3],pB:[1,-.6,0],...w(3),hx:0,hy:0,ry:-.2,look:[0,0]}});confeti(u-.2,.2,2.4,1.0);setCam(mix([.2,2.6,L2(7.0,9.4)],[.2,2.6,L2(6.5,8.9)],ss(0,1,k)),[.2,L2(1.75,1.55),.2],40)});
P.push([1e9]);
// ---------- gráficos 2D
const O=document.getElementById('o');O.width=W;O.height=H;const g=O.getContext('2d');
const toks=[];TL.L.forEach(l=>{let a=[],n=0;const fl=()=>{if(a.length)toks.push({w:a,a:a[0][1]-.1,c:l.c});a=[];n=0};l.w.forEach((w,i)=>{a.push(w);n+=w[0].length+1;if(/[.!?:]$/.test(w[0])&&(n>9||i==l.w.length-1)||n>(LAND?40:30)&&(!LAND||i<l.w.length-3)||(/,$/.test(w[0])&&n>17))fl()});fl()});
toks.forEach((s,i)=>{const nx=toks[i+1];s.b=Math.min(nx?nx.a:TL.dur,s.w[s.w.length-1][2]+.45)});const CLV=new Set(TL.clave);
function subt(t){const s=toks.find(s=>t>=s.a&&t<s.b);if(!s)return;const fs=LAND?58:66;g.font=`800 ${fs}px Inter`;g.textBaseline='alphabetic';g.textAlign='left';const mx=LAND?1500:900,sp=fs*.27;let L=[[]],x=0;for(const w of s.w){const m=g.measureText(w[0]).width;if(x+m>mx){L.push([]);x=0}L[L.length-1].push([w,m]);x+=m+sp}
 const al=ss(0,.12,t-s.a);let y=LAND?H-70-(L.length-1)*fs*1.28:300;{const bw=Math.max(...L.map(l=>l.reduce((a,b)=>a+b[1]+sp,-sp)))+76,o=1-ss(s.b-.1,s.b,t);g.globalAlpha=al*.6*o;g.fillStyle='#0b0b0e';rr(g,W/2-bw/2,y-fs*1.12,bw,L.length*fs*1.28+fs*.22,30);g.fill()}for(const l of L){const tw=l.reduce((a,b)=>a+b[1]+sp,-sp);let X=W/2-tw/2;for(const[w,m]of l){const k=ss(w[1]-.06,w[1]+.1,t),kk=CLV.has(w[0].replace(/[^\p{L}]/gu,''));
   if(kk){g.globalAlpha=al*(.25+.75*k);g.fillStyle=k>.5?RED:'rgba(0,0,0,.35)';rr(g,X-12,y-fs*.87,m+24,fs*1.18,14);g.fill()}
   g.save();g.beginPath();g.rect(X-20,y-fs*1.05,m+40,fs*1.5);g.clip();g.globalAlpha=al*(.42+.58*k);g.shadowColor='rgba(0,0,0,.85)';g.shadowBlur=14;g.shadowOffsetY=3;g.fillStyle='#fff';g.fillText(w[0],X,y+(1-k)*fs*.12);g.restore();X+=m+sp}y+=fs*1.28}g.globalAlpha=1}
const cw0=LAND?700:900;
function tarj(a,b,t,w,h,fn,col='#fff',dy=0){if(t<a||t>b)return;const i=bk(a,a+.4,t),o=1-ss(b-.18,b,t);const cx=LAND?W-90-w/2:W/2,cy=(LAND?H*.43:H-450)+dy;g.save();g.translate(cx,cy+(1-i)*120);g.globalAlpha=Math.min(cl(i*1.3),o);const s=.85+.15*i;g.scale(s,s);g.translate(-w/2,-h/2);g.shadowColor='rgba(0,0,0,.55)';g.shadowBlur=50;g.shadowOffsetY=22;g.fillStyle=col;rr(g,0,0,w,h,38);g.fill();g.shadowColor='transparent';fn(t-a,w,h);g.restore()}
const tx=(s,x,y,f,c,al='left')=>{g.font=f;g.fillStyle=c;g.textAlign=al;g.textBaseline='alphabetic';g.fillText(s,x,y)};
const it=(w,n)=>`${w} ${n}px Inter`;
const chk2=(x,y,s,c)=>{g.strokeStyle=c;g.lineWidth=s*.22;g.lineCap=g.lineJoin='round';g.beginPath();g.moveTo(x-s*.45,y+.02*s);g.lineTo(x-s*.1,y+s*.36);g.lineTo(x+s*.5,y-s*.36);g.stroke()};
const pil=(s,x,y,fs,bg,fg,k=1)=>{if(k<=0)return;g.save();g.translate(x,y);g.scale(k,k);g.font=it(800,fs);const w=g.measureText(s).width;g.fillStyle=bg;rr(g,-w/2-fs*.6,-fs*.85,w+fs*1.2,fs*1.7,fs*.85);g.fill();tx(s,0,fs*.36,it(800,fs),fg,'center');g.restore()};
const cabz=(w,ti,col='#141416')=>{g.save();rr(g,0,0,w,96,[38,38,0,0]);g.clip();g.fillStyle=col;g.fillRect(0,0,w,96);g.restore();tx(ti,44,62,it(800,36),'#fff')};
const moneda=(x,y,r,s='$',c='#f2b632',c2='#c98a12')=>{g.fillStyle=c2;g.beginPath();g.arc(x,y,r,0,7);g.fill();g.fillStyle=c;g.beginPath();g.arc(x,y,r*.82,0,7);g.fill();if(s)tx(s,x,y+r*.38,it(800,r*1.05),c2,'center')};
const mano=(x,y)=>{g.fillStyle='#fff';g.strokeStyle='#17171a';g.lineWidth=5;g.lineJoin='round';g.beginPath();g.moveTo(x,y);g.lineTo(x,y+62);g.lineTo(x+16,y+47);g.lineTo(x+28,y+74);g.lineTo(x+41,y+68);g.lineTo(x+29,y+42);g.lineTo(x+50,y+40);g.closePath();g.fill();g.stroke()};
const lg=(x,y,w)=>{const h=w*logo.height/logo.width;g.drawImage(logo,x-w/2,y,w,h);return h};
// iconos de herramientas
const IC={tienda:(g)=>{g.fillRect(-26,-4,52,32);g.beginPath();g.moveTo(-34,-6);g.lineTo(-26,-30);g.lineTo(26,-30);g.lineTo(34,-6);g.fill()},tarjeta:(g)=>{rr(g,-22,-32,44,64,8);g.fill()},video:(g)=>{g.beginPath();g.moveTo(-20,-28);g.lineTo(28,0);g.lineTo(-20,28);g.fill()},curso:(g)=>{g.beginPath();g.moveTo(-36,-8);g.lineTo(0,-28);g.lineTo(36,-8);g.lineTo(0,12);g.fill();g.fillRect(-18,8,36,16)},gente:(g)=>{for(const x of[-16,16]){g.beginPath();g.arc(x,-14,12,0,7);g.fill();rr(g,x-15,2,30,26,10);g.fill()}},mega:(g)=>{g.beginPath();g.moveTo(-30,-10);g.lineTo(24,-30);g.lineTo(24,30);g.lineTo(-30,10);g.fill()}};
const tenis=(x,y,s)=>{g.save();g.translate(x,y);g.scale(s,s);g.fillStyle=RED;g.beginPath();g.moveTo(-95,-40);g.quadraticCurveTo(-60,-30,-45,-55);g.lineTo(-5,-55);g.quadraticCurveTo(25,-15,80,-8);g.quadraticCurveTo(108,0,106,30);g.lineTo(-98,30);g.closePath();g.fill();g.fillStyle='#fff';rr(g,-104,26,216,24,12);g.fill();g.fillStyle='#17171a';rr(g,-104,44,216,10,5);g.fill();g.strokeStyle='#fff';g.lineWidth=7;g.lineCap='round';for(let i=0;i<3;i++){g.beginPath();g.moveTo(-8+i*18,-42+i*13);g.lineTo(-30+i*18,-26+i*13);g.stroke()}g.beginPath();g.moveTo(-85,8);g.quadraticCurveTo(-30,10,-20,-22);g.stroke();g.restore()};
const nota=(t,a,b,s='Historia ilustrativa. Los resultados dependen de cada persona.')=>{if(t<a||t>b)return;g.globalAlpha=.85*ss(a,a+.3,t);const y=LAND?46:H-52;g.font=it(600,LAND?26:28);const w=g.measureText(s).width;g.fillStyle='rgba(0,0,0,.6)';rr(g,W/2-w/2-22,y-32,w+44,46,23);g.fill();tx(s,W/2,y,it(600,LAND?26:28),'#fff','center');g.globalAlpha=1};
const nombre=(s,arr,k)=>{const x=LAND?(arr?150:W-150):(150),y=LAND?90:(arr?H/2-130:H/2+130);pil(s,x,y,38,arr?'#17171a':'#fff',arr?'#fff':'#17171a',k)};
const medio=()=>LAND?[W/2,H*.75]:[W/2,H/2];
function hud(t){
 // llamada 1: 100 -> 200
 {const a=P[1][0],b=P[2][0];if(t>a&&t<b){nombre('Pedro',1,bk(a+.1,a+.4,t));nombre('Juan',0,bk(a+.2,a+.5,t));const[x,y]=medio(),k1=bk(wt('ped1',8)-.05,wt('ped1',8)+.3,t),k2=bk(wt('ped1',12)-.1,wt('ped1',12)+.25,t);const f=L2(74,92);if(k1>0){pil('$100',x-L2(170,235),y,f,'#17171a','#fff',k1)}if(k2>0){pil('$200',x+L2(170,235),y,f*(1+.05*Math.sin(t*14)),'#f2b632','#17171a',k2);g.save();g.translate(x,y);g.scale(k2,k2);g.fillStyle='#fff';g.beginPath();g.moveTo(-34,-14);g.lineTo(4,-14);g.lineTo(4,-36);g.lineTo(42,0);g.lineTo(4,36);g.lineTo(4,14);g.lineTo(-34,14);g.fill();g.restore()}}}
 // invierte
 {const a=T.inv[0]+.1,z=wt('inv',1)+.18;tarj(a,T.cae[0]-.1,t,cw0,540,(u,w)=>{cabz(w,'Inversión digital');pil('24 h',w-100,48,28,RED,'#fff');moneda(w*.24,205,66);tx('$100',w*.24,322,it(800,56),'#17171a','center');const q=(t*1.6)%1;for(let i=0;i<3;i++){g.globalAlpha=.25+.75*((q*3|0)==i);g.fillStyle=RED;g.beginPath();const X=w/2-60+i*44;g.moveTo(X,175);g.lineTo(X+30,205);g.lineTo(X,235);g.fill()}g.globalAlpha=1;moneda(w*.76-24,205,66);moneda(w*.76+24,205,66);tx('$200',w*.76,322,it(800,56),'#17171a','center');const ok=t>z;g.fillStyle=ok?'#17171a':RED;rr(g,44,364,w-88,112,30);g.fill();tx(ok?'Dinero enviado':'INVERTIR',w/2+(ok?26:0),438,it(800,50),'#fff','center');if(ok)chk2(w/2-L2(200,200),420,38,'#fff');if(t<z+.35)mano(lr(w-40,w/2+90,ss(z-.6,z-.05,t)),lr(600,425,ss(z-.6,z-.05,t)));
   const s=bk(wt('inv',5)-.05,wt('inv',5)+.3,t);if(s>0){g.save();g.translate(w/2,250);g.rotate(-.09);g.scale(s,s);g.shadowColor='rgba(0,0,0,.4)';g.shadowBlur=30;g.fillStyle='#fff';rr(g,-w*.46,-70,w*.92,140,22);g.fill();g.shadowColor='transparent';g.strokeStyle=RED;g.lineWidth=9;rr(g,-w*.46,-70,w*.92,140,22);g.stroke();tx('¿De dónde sale el dinero?',0,20,it(800,L2(46,59)),RED,'center');g.restore()}})}
 // plataforma caída
 {const a=T.cae[0]+.15;tarj(a,T.jua2[0]-.15,t,cw0,480,(u,w)=>{const e=t>tEx,sh=e?Math.sin((t-tEx)*60)*Math.max(0,1-(t-tEx)*3)*16:0;g.translate(sh,0);g.fillStyle='#e4e4ea';rr(g,0,0,w,92,[38,38,0,0]);g.fill();['#ff5d56','#ffbd2e','#27c93f'].forEach((c,i)=>{g.fillStyle=c;g.beginPath();g.arc(48+i*38,46,12,0,7);g.fill()});g.fillStyle='#fff';rr(g,170,22,w-210,48,24);g.fill();tx('inversión-digital…',198,56,it(600,28),'#6b6b75');
   if(!e){const q=u*7;g.save();g.translate(w/2,230);g.rotate(q);g.strokeStyle=RED;g.lineWidth=16;g.lineCap='round';g.beginPath();g.arc(0,0,58,0,4.4);g.stroke();g.restore();tx('Cargando…',w/2,370,it(700,44),'#33333a','center')}else{g.fillStyle=RED;g.beginPath();g.arc(w/2,190,62,0,7);g.fill();g.strokeStyle='#fff';g.lineWidth=18;g.lineCap='round';g.beginPath();g.moveTo(w/2-24,166);g.lineTo(w/2+24,214);g.moveTo(w/2+24,166);g.lineTo(w/2-24,214);g.stroke();tx('Este sitio ya no existe',w/2,322,it(800,L2(48,58)),'#17171a','center');const n=Math.round(200*(1-ss(tEx+.15,tEx+.9,t)));tx('Tu saldo:',w/2-20,418,it(700,46),'#6b6b75','right');tx('$'+n,w/2+10,420,it(800,64),RED,'left')}})}
 // pirámide: rótulo
 {const a=wt('ponzi',2)-.05;if(t>a&&t<P[7][0]){const k=bk(a,a+.3,t);pil('ESQUEMA PONZI',L2(390,W/2),L2(H/2,H-230),L2(70,88),RED,'#fff',k)}}
 // pelea y pazes: rayo en el centro
 {const a=P[7][0],b=P[8][0];if(t>a&&t<b){nombre('Pedro',1,1);nombre('Juan',0,1);const[x,y]=LAND?[W/2,H*.4]:medio(),k=bk(a+.05,a+.35,t)*(1+.08*Math.sin(t*30));g.save();g.translate(x,y);g.scale(k,k);g.rotate(.15);g.fillStyle='#f2b632';g.strokeStyle='#17171a';g.lineWidth=12;g.lineJoin='round';g.beginPath();[[20,-120],[-62,18],[-8,18],[-26,120],[62,-26],[8,-26],[44,-120]].forEach(p=>g.lineTo(...p));g.closePath();g.stroke();g.fill();g.restore()}}
 // nuevo amigo
 {const a=P[10][0],b=P[11][0];if(t>a&&t<b){nombre('Otro amigo',1,bk(a+.05,a+.3,t));nombre('Juan',0,bk(a+.1,a+.35,t));const[x,y]=medio();pil('“Este sí es el bueno”',x,y,L2(46,60),'#f2b632','#17171a',bk(wt('kik',3),wt('kik',3)+.3,t))}}
 {const a=T.peor[0]-.05;if(t>a&&t<P[10][0]){const k=bk(a,a+.3,t);pil('Llamada entrante…',L2(W-420,W/2)+Math.sin(t*70)*5,L2(H*.4,H-430),L2(48,62),'#17171a','#fff',k)}}
 tarj(T.otra[0]+.15,T.noche[0]-.2,t,cw0,300,(u,w)=>{tx('Dinero perdido',w/2,92,it(700,46),'rgba(255,255,255,.85)','center');tx('$'+Math.round(lr(100,200,ss(.25,.75,u))),w/2,238,it(800,150),'#fff','center')},RED);
 // celular con videos
 {const a=T.noche[0]+.1,b=T.reg[0]-.25;if(t>a&&t<b){const h=L2(860,900),w=h*.53,i=bk(a,a+.45,t),o=1-ss(b-.2,b,t),cx=L2(W-420,W/2),cy=L2(H*.45,H-490);g.save();g.globalAlpha=o;g.translate(cx,cy+(1-i)*700);const z=1+.05*ss(tV,tV+.4,t);g.scale(z,z);g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=60;g.fillStyle='#0d0d10';rr(g,-w/2-16,-h/2-16,w+32,h+32,64);g.fill();g.shadowColor='transparent';rr(g,-w/2,-h/2,w,h,50);g.clip();
   const n=4,ti=wt('noche',4)-.3,q=cl((t-ti)/(tV-ti))*n,pos=Math.floor(q)+ss(.35,.95,q%1);const C=[['#2b2c36','#3f4152'],['#5a1a16','#8a2a22'],['#26324f','#3d5486'],['#3a3b46','#5c5e70']];
   for(let j=0;j<=n;j++){const y=(j-pos)*h;if(Math.abs(y)>h)continue;g.save();g.translate(0,y);if(j<n){const k=g.createLinearGradient(0,-h/2,0,h/2);k.addColorStop(0,C[j][1]);k.addColorStop(1,C[j][0]);g.fillStyle=k;g.fillRect(-w/2,-h/2,w,h);g.fillStyle='rgba(255,255,255,.22)';g.beginPath();g.moveTo(-34,-50);g.lineTo(48,0);g.lineTo(-34,50);g.fill()}else{const e=Math.max(0,t-tV);const k=g.createLinearGradient(0,-h/2,0,h/2);k.addColorStop(0,'#ff2a24');k.addColorStop(1,'#8a0300');g.fillStyle=k;g.fillRect(-w/2,-h/2,w,h);g.fillStyle='#fff';const s=bk(tV,tV+.35,t);g.save();g.translate(0,-110);g.scale(s,s);rr(g,-w*.43,-120,w*.86,230,30);g.fill();lg(0,-78,w*.74);g.restore();const k2=ss(tS+.35,tS+.75,t);g.globalAlpha=k2*o;tx('La red social',0,110+(1-k2)*30,it(800,54),'#fff','center');tx('de negocios',0,172+(1-k2)*30,it(800,54),'#fff','center');g.globalAlpha=o;pil('N.º 1',0,250,50,'#fff',RED,bk(wt('noche',18)-.05,wt('noche',18)+.3,t))}
    g.fillStyle='rgba(255,255,255,.85)';for(let m=0;m<3;m++){g.beginPath();g.arc(w/2-46,h/2-300+m*78,21,0,7);g.fill()}g.fillStyle='rgba(255,255,255,.55)';rr(g,-w/2+28,h/2-88,w*.5,18,9);g.fill();rr(g,-w/2+28,h/2-56,w*.34,18,9);g.fill();g.restore()}g.restore()}}
 // registro -> herramientas -> dropshipping
 {const a=T.reg[0]+.1,b=T.jua4[0]-.12,t1=wt('reg',3)-.1,t2=wt('reg',7)-.05;tarj(a,b,t,cw0,L2(620,660),(u,w,h)=>{g.fillStyle='#fff';lg(w/2,34,L2(250,290));const f1=1-ss(t1-.12,t1+.05,t),f2=ss(t1,t1+.15,t)*(1-ss(t2-.12,t2+.05,t)),f3=ss(t2,t2+.2,t),A0=g.globalAlpha;
   if(f1>0){g.globalAlpha=A0*f1;tx('Crea tu cuenta',w/2,240,it(800,58),'#17171a','center');for(let i=0;i<2;i++){g.fillStyle='#ececf0';rr(g,60,276+i*98,w-120,78,20);g.fill()}const n='Juan'.slice(0,Math.floor(cl((u-.05)/.35)*4+.5));tx(n,92,328,it(700,38),'#17171a');tx('juan@correo.com'.slice(0,Math.floor(cl((u-.25)/.45)*15)),92,426,it(700,38),'#17171a');const ok=t>wt('reg',2);g.fillStyle=ok?'#17171a':RED;rr(g,60,482,w-120,104,30);g.fill();tx(ok?'¡Listo! GRATIS':'Registrarme gratis',w/2,550,it(800,48),'#fff','center')}
   if(f2>0){g.globalAlpha=A0*f2;const N=[['tienda','Marketplace'],['tarjeta','Portada'],['video','Videos IA'],['curso','Cursos'],['gente','Prospectos'],['mega','Clasificados']],cw=(w-120)/3;N.forEach(([k,s],i)=>{const q=bk(t1+i*.09,t1+.3+i*.09,t);g.save();g.translate(60+cw*(i%3+.5),L2(290,305)+Math.floor(i/3)*L2(195,205));g.scale(q,q);g.fillStyle=i%2?'#17171a':RED;rr(g,-58,-62,116,116,30);g.fill();g.fillStyle='#fff';g.save();g.translate(0,-4);IC[k](g);g.restore();tx(s,0,94,it(700,L2(27,32)),'#17171a','center');g.restore()})}
   if(f3>0){g.globalAlpha=A0*f3;g.fillStyle='#f1f1f4';rr(g,50,190,w*.42,L2(270,290),26);g.fill();tenis(50+w*.21,L2(335,345),L2(1.05,1.35)*(1+.03*Math.sin(t*6)));const X=50+w*.42+36;tx('Tenis rojos',X,240,it(800,L2(40,48)),'#17171a');tx('$45',X,L2(318,326),it(800,L2(68,80)),RED);tx('Tu comisión',X,L2(382,394),it(600,L2(30,36)),'#6b6b75');pil('20% = $9',X+L2(112,136),L2(430,448),L2(36,42),'#17171a','#fff',bk(wt('reg',10)-.1,wt('reg',10)+.25,t));const ok=t>wt('reg',13)+.1;g.fillStyle=ok?'#17171a':RED;rr(g,50,h-140,w-100,102,30);g.fill();tx(ok?'¡Enlace copiado!':'Copiar mi enlace',w/2,h-73,it(800,48),'#fff','center');if(t<wt('reg',13)+.5)mano(lr(w-30,w/2+150,ss(wt('reg',11)-.1,wt('reg',13),t)),lr(h+60,h-92,ss(wt('reg',11)-.1,wt('reg',13),t)))}g.globalAlpha=A0})}
 // venta
 tarj(T.jua4[0]+.1,T.real[0]-.12,t,cw0,330,(u,w)=>{g.fillStyle='#1f9d55';g.beginPath();g.arc(118,165,70,0,7);g.fill();chk2(118,162,74,'#fff');tx('¡Venta confirmada!',222,120,it(800,L2(44,60)),'#17171a');tx('Tenis rojos · 1 par',222,176,it(600,L2(32,38)),'#6b6b75');const k=bk(.35,.7,u);g.save();g.translate(222,262);g.scale(k,k);tx('Comisión: +$9',0,0,it(800,L2(48,60)),RED);g.restore()});
 nota(t,T.jua4[0],P[17][0]);
 {const a=T.real[0]+.05,b=tL-.05;if(t>a&&t<b){const y=L2(H*.5,H-330),d=L2(640,260);pil('Producto real',W/2-(LAND?d:0),LAND?y:y-70,L2(50,66),'#17171a','#fff',bk(wt('real',1)-.05,wt('real',1)+.3,t));pil('Cliente real',W/2+(LAND?d:0),LAND?y:y+70,L2(50,66),RED,'#fff',bk(wt('real',5)-.05,wt('real',5)+.3,t))}}
 tarj(tL+.12,T.jua5[0]-.18,t,cw0,350,(u,w)=>{const k=g.createLinearGradient(0,0,w,350);k.addColorStop(0,'#17171a');k.addColorStop(1,'#7a0408');g.fillStyle=k;rr(g,0,0,w,350,38);g.fill();tx('MEMBRESÍA SUMIAGO',52,86,it(700,34),'rgba(255,255,255,.75)');tx('Juan',52,178,it(800,78),'#fff');const on=ss(wt('real',8)-.05,wt('real',8)+.25,t);const X=w-240,Y=106;g.fillStyle=on>.5?'#1f9d55':'#55555f';rr(g,X,Y,180,92,46);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(X+46+88*on,Y+46,37,0,7);g.fill();tx(on>.5?'Activa':'Inactiva',52,292,it(800,54),on>.5?'#7dfab0':'#c9c9d0')},'#17171a');
 // reconciliación
 {const a=P[18][0],b=P[19][0];if(t>a&&t<b){nombre('Pedro',1,1);nombre('Juan',0,1);const[x,y]=medio(),c=wt('jua5',7)-.05,k=bk(c,c+.35,t);if(k>0)pil('Sale de ventas reales',x,y,L2(46,66),'#1f9d55','#fff',k)}}
 // familia
 {const a=wt('fam',2),b=wt('fam',6)-.1;if(t>a&&t<b)pil('SOCIOS',W/2,L2(H*.76,H-330),L2(70,96),RED,'#fff',bk(a,a+.3,t))}
 {const a=wt('fam',9)-.05,b=T.cta[0]-.15;if(t>a&&t<b){pil('Marketing digital',L2(320,W/2),L2(H*.42,H-360),L2(50,66),'#17171a','#fff',bk(a,a+.3,t));const c=wt('fam',12)-.05;pil('Inteligencia artificial',L2(W-370,W/2),L2(H*.42,H-225),L2(50,66),RED,'#fff',bk(c,c+.3,t))}}
 // cierre
 const c=T.cta[0];if(t>c+.3){const c1=wt('cta',4)-.1,c2=wt('cta',12)-.05,pu=1+.025*Math.sin((t-c)*7);const y0=LAND?730:H-600;let i=bk(c1,c1+.4,t);if(i>0){g.save();g.translate(W/2,y0);g.scale(i*pu,i*pu);g.shadowColor='rgba(225,6,0,.6)';g.shadowBlur=60;g.fillStyle=RED;rr(g,-440,-80,880,160,80);g.fill();g.shadowColor='transparent';tx('Comenta SUMIAGO',0,29,it(800,84),'#fff','center');g.restore()}
  const lw=LAND?330:430,lh=lw*logo.height/logo.width,j=eo(c+.35,c+.75,t);g.globalAlpha=j;const X=LAND?W-lw/2-90:W/2,Y=LAND?44:H-490;g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=24;g.fillStyle='#fff';rr(g,X-lw/2-40,Y,lw+80,lh+88,34);g.fill();g.shadowColor='transparent';g.drawImage(logo,X-lw/2,Y+14,lw,lh);tx('sumiago.com',X,Y+lh+64,it(800,42),'#17171a','center');g.globalAlpha=1;
  pil('Enlace en mi perfil · Regístrate gratis',W/2,LAND?y0+130:H-120,L2(38,44),'#17171a','#fff',bk(c2,c2+.35,t))}
}
// transición: una moneda (o el logo) crece, tapa la pantalla y se abre en la escena siguiente
const TR=[[P[3][0],0],[P[6][0],0],[P[12][0],0],[P[14][0],1],[P[21][0],1]];
function cambio(t){for(const[a,s]of TR){const u=t-(a-.3);if(u<0||u>.72)continue;const M1=Math.hypot(W,H)/2+20,r=M1*eo(0,.3,u),q=M1*ss(.36,.72,u);g.save();g.beginPath();g.rect(0,0,W,H);if(q>0)g.arc(W/2,H/2,q,0,Math.PI*2,true);g.clip('evenodd');const c=s?RED:'#f2b632',c2=s?'#a80400':'#c98a12';g.fillStyle=c2;g.beginPath();g.arc(W/2,H/2,r,0,7);g.fill();g.fillStyle=c;g.beginPath();g.arc(W/2,H/2,r*.86,0,7);g.fill();g.save();g.translate(W/2,H/2);const f=Math.cos(u*9);g.scale(f<0?-Math.max(.08,-f)*-1:Math.max(.08,f),1);const z=Math.min(1,r/420);g.scale(z,z);if(s){g.fillStyle='#fff';rr(g,-330,-150,660,300,60);g.fill();lg(0,-92,500)}else tx('$',0,210,it(800,600),c2,'center');g.restore();g.restore()}}
const buf=document.createElement('canvas');buf.width=W;buf.height=H;const bg2=buf.getContext('2d');
const zig=[[.5,0],[.44,.1],[.57,.2],[.46,.31],[.56,.42],[.43,.52],[.55,.63],[.47,.74],[.58,.85],[.5,1]];
function rompe(t){const a=wt('gancho',2)+.05,m=L2(26,30),x=m,y=L2(26,30),w=W-2*m,h=H-2*y;if(t>=P[1][0])return;const d=t<a?0:eo(a,a+.5,t)*W*.055+Math.max(0,t-a)*18;bg2.globalAlpha=1;bg2.drawImage(O,0,0);bg2.strokeStyle='#fff';bg2.lineWidth=m;bg2.strokeRect(m/2,m/2,W-m,H-m);if(t<a)return void g.drawImage(buf,0,0);
 g.fillStyle='#3a0206';g.fillRect(0,0,W,H);for(const s of[-1,1]){g.save();g.translate(s*d,Math.abs(d)*.35);g.translate(W/2,H/2);g.rotate(s*d/W*.5);g.translate(-W/2,-H/2);g.shadowColor='rgba(0,0,0,.8)';g.shadowBlur=30;g.beginPath();zig.forEach(p=>g.lineTo(p[0]*W,p[1]*H));if(s<0){g.lineTo(0,H);g.lineTo(0,0)}else{g.lineTo(W,H);g.lineTo(W,0)}g.closePath();g.fillStyle='#fff';g.fill();g.shadowColor='transparent';g.save();g.clip();g.drawImage(buf,0,0);g.restore();g.strokeStyle='#fff';g.lineWidth=9;g.lineJoin='round';g.beginPath();zig.forEach(p=>g.lineTo(p[0]*W,p[1]*H));g.stroke();g.restore()}
 const f=1-ss(a,a+.16,t);if(f>0){g.globalAlpha=f*.8;g.fillStyle='#fff';g.fillRect(0,0,W,H);g.globalAlpha=1}}
function luces(){const x=cam.position.x,py=x<-30,inB=!py&&x>11,inC=!py&&x>4.4&&x<=11,inA=!py&&!inC&&!inB;PI3.visible=py;LH.visible=py;A.visible=inA;B.visible=inB;CAL.visible=inC;LA.visible=LAr.visible=inA;LB.visible=LBr.visible=inB;LC.visible=LCw.visible=inC;LA.intensity=58*dim;LAr.intensity=10*lr(.6,1,cl(dim));LB.intensity=46*dim;LC.intensity=75*dim;hemi.intensity=.55*lr(.5,1,cl(dim));venM.forEach(m=>m.map=dia?cDia:cNoc);
 esc.visible=!conFin;PAQ.visible=!!conPaq;FIN.visible=!!conFin;MF.visible=!!conMesa;CF.position.copy(cam.position).add(new THREE.Vector3(-.8,.5,0));CF.intensity=py?0:5.5*lr(.4,1,cl(dim))}
const limpia=()=>{dim=1;dia=0;conPaq=conFin=conMesa=0;CAST.forEach(c=>c.vis(false));conf.forEach(c=>c.visible=false);llu.visible=false;cajaM.visible=false;PF.intensity=0;PF.color.set('#bcd2ff');esc.visible=true};
const HW=LAND?W/2+50:W,HH=LAND?H:H/2+50,SL=45;
window.frame=(t)=>{t=Math.min(t,TL.dur-.001);let i=0;while(P[i+1][0]<=t)i++;const a=P[i][0],b=Math.min(P[i+1][0],TL.dur),u=t-a,k=u/(b-a),f=P[i][1];gris=0;sacude=0;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;
 const S1=(fn)=>{limpia();fn(t,u,k);luces()};let sac;
 const tiem=()=>{g.save();if(sacude){g.translate(W/2+Math.sin(t*71)*sacude,H/2+Math.cos(t*83)*sacude);g.scale(1.03,1.03);g.translate(-W/2,-H/2)}};
 if(typeof f==='function'){ASP=W/H;S1(f);const card=LAND&&((t>T.inv[0]&&t<T.jua2[0]-.15)||(t>T.peor[0]&&t<P[10][0])||(t>T.otra[0]&&t<T.jua5[0]-.16&&!(t>T.real[0]-.12&&t<tL)));if(card)cam.setViewOffset(W,H,W*.17,0,W,H);else cam.clearViewOffset();R.setScissorTest(false);R.setViewport(0,0,W,H);R.render(S,cam);tiem();g.drawImage(cv,0,0,W,H);g.restore()}
 else{cam.clearViewOffset();ASP=HW/HH;R.setScissorTest(true);R.setViewport(0,0,HW,HH);R.setScissor(0,0,HW,HH);[f.A,f.B].forEach((fn,j)=>{S1(fn);R.render(S,cam);tiem();g.beginPath();if(LAND){const c=W/2;(j?[[c+SL,-40],[W+40,-40],[W+40,H+40],[c-SL,H+40]]:[[-40,-40],[c+SL,-40],[c-SL,H+40],[-40,H+40]]).forEach(p=>g.lineTo(...p))}else{const c=H/2;(j?[[-40,c+SL],[W+40,c-SL],[W+40,H+40],[-40,H+40]]:[[-40,-40],[W+40,-40],[W+40,c-SL],[-40,c+SL]]).forEach(p=>g.lineTo(...p))}g.closePath();g.save();g.clip();g.drawImage(cv,0,(H-HH)*ESC,HW*ESC,HH*ESC,LAND&&j?W-HW:0,!LAND&&j?H-HH:0,HW,HH);g.restore();g.restore()});
  g.strokeStyle=f===paz&&t>wt('jua5',4)?'#1f9d55':f===pelea?RED:'#fff';g.lineWidth=16;g.beginPath();if(LAND){g.moveTo(W/2+SL,-40);g.lineTo(W/2-SL,H+40)}else{g.moveTo(-40,H/2+SL);g.lineTo(W+40,H/2-SL)}g.stroke()}
 if(gris>0){g.globalCompositeOperation='saturation';g.globalAlpha=gris;g.fillStyle='#808080';g.fillRect(0,0,W,H);g.globalCompositeOperation='multiply';g.globalAlpha=gris*.5;g.fillStyle='#7f97c9';g.fillRect(0,0,W,H);g.globalCompositeOperation='source-over';g.globalAlpha=1}
 const v0=g.createLinearGradient(0,0,0,H);if(LAND){v0.addColorStop(.7,'rgba(0,0,0,0)');v0.addColorStop(1,'rgba(0,0,0,.6)')}else{v0.addColorStop(0,'rgba(0,0,0,.6)');v0.addColorStop(.24,'rgba(0,0,0,0)');v0.addColorStop(.75,'rgba(0,0,0,0)');v0.addColorStop(1,'rgba(0,0,0,.45)')}g.fillStyle=v0;g.fillRect(0,0,W,H);
 if(!window.SINFOTO)rompe(t);if(!window.SINSUB){hud(t);cambio(t);subt(t)}return O.toDataURL('image/jpeg',.93)};
window.planos=P.slice(0,-1).map(p=>p[0]);window.listo=1;
