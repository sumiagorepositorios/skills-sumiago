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
R.setSize(W,H,false);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=.98;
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
// ---------- local A (Spa de Uñas)
const A=local(0,'#7d0f1c',hexT,'#d8d8de','#2a0d10','#4a0a12');
const fr=M('#e4e4ea',{metalness:.55,roughness:.28});mirror(A,-1.75,3.0,fr);mirror(A,-.2,3.0,fr);
const sgA=neon('SPA DE UÑAS','#ff3b4e',3.4,.73,165);sgA.position.set(-1,4.62,-2.84);A.add(sgA);
shelf(A,-3.25,3.0,7,M('#e4e4ea'),0);shelf(A,-3.25,2.45,7,M('#e4e4ea'),4);shelf(A,-3.25,1.9,7,M('#e4e4ea'),7);
const cw=M('#5a1a16',{roughness:.45}),ct=M('#1c1012',{roughness:.22});
box(A,2.7,1.25,.8,cw,2.0,.63,-.75);box(A,2.9,.1,1.0,ct,2.0,1.3,-.75);box(A,2.5,.05,.02,M('#e4e4ea'),2.0,.95,-.34);
box(A,.5,.34,.4,M('#d8d8de'),.85,1.52,-.7);bottle(A,1.22,1.35,-.4,RED,1.2);bottle(A,1.38,1.35,-.52,'#ffb3c7',1.2);
plant(A,3.15,1.35,-.75,'#b5002b',.95);
station(A,-2.2,M('#f1f1f4',{roughness:.3}),M('#2a0d10'),'#f6c9cf');stool(A,-3.2,.2,M('#b5002b'));stool(A,-1.1,.2,M('#b5002b'));
// teléfono del mostrador
const phG=new THREE.Group();phG.position.set(2.15,1.36,-.42);A.add(phG);const phB=box(phG,.2,.025,.36,M('#111'),0,0,0),phS=new THREE.MeshStandardMaterial({color:'#222',emissive:'#ff2d3f',emissiveIntensity:0});box(phG,.17,.01,.32,phS,0,.016,0);
// reloj
const ck=new THREE.Group();ck.position.set(2.75,3.75,-2.9);A.add(ck);{const a=cyl(ck,.62,.62,.1,M('#e4e4ea',{metalness:.5,roughness:.3}),0,0,0);a.rotation.x=Math.PI/2;const b=cyl(ck,.54,.54,.1,M('#f6f1ee'),0,0,.02);b.rotation.x=Math.PI/2;for(let i=0;i<12;i++){const a=i*Math.PI/6,m=box(ck,.03,i%3?.07:.12,.02,M('#1a1a1d'),Math.sin(a)*.45,Math.cos(a)*.45,.08,0);m.rotation.z=-a}}
const hH=new THREE.Group(),hM=new THREE.Group();ck.add(hH,hM);box(hH,.05,.28,.02,M('#1a1a1d'),0,.13,.1,0);box(hM,.035,.42,.02,M(RED),0,.2,.12,0);
// calendario
const calT=tex(256,320,()=>{});let calD='';const cal=(d,n)=>{if(calD===d+n)return;calD=d+n;const g=calT._g;g.fillStyle='#f6f1ee';g.fillRect(0,0,256,320);g.fillStyle=RED;g.fillRect(0,0,256,84);g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle';g.font='800 52px Inter';g.fillText(d,128,46);g.fillStyle='#17171a';g.font='800 150px Inter';g.fillText(n,128,206);calT.needsUpdate=true};
box(A,.86,1.06,.06,M('#2a0d10'),2.75,2.35,-2.95);add(A,new THREE.PlaneGeometry(.78,.98),M('#fff',{map:calT}),2.75,2.35,-2.91,0);
// ---------- calle
const night=M('#151a2c',{roughness:1});box(S,90,.2,30,M('#0c0e16'),7,-.7,-2,0);box(S,8,.5,6.4,M('#3b3d49'),7.2,-.26,.0,0);
const winC=['#ffd773','#8fc7e8','#ffd773','#20263c'].map(c=>new THREE.MeshBasicMaterial({color:c}));
let sd=3;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
[[-14,9,5],[-8,12,5],[4.6,7.5,3.6],[8.6,10,4.2],[24,9,5],[29,13,5]].forEach(([x,h,w])=>{box(S,w,h,2,night,x,h/2-.6,-9,0);for(let i=0;i<w/.95-1;i++)for(let j=0;j<h/1.2-1;j++){const k=Math.floor(rnd()*5);if(k<3)box(S,.36,.5,.05,winC[k],x-w/2+.7+i*.95,j*1.2+.6,-7.97,0)}});
for(let i=0;i<40;i++)box(S,.05,.05,.02,winC[1],-20+rnd()*60,9+rnd()*9,-14,0);
{const p=M('#15161c');cyl(S,.07,.09,4.6,p,7.3,2.2,-1.2);const l=new THREE.Mesh(new THREE.SphereGeometry(.28,20,16),new THREE.MeshBasicMaterial({color:'#fff6cf'}));l.position.set(7.3,4.7,-1.2);S.add(l)}
// fachadas exteriores
box(S,14,6.2,.3,M('#14141b'),-11.3,2.6,2.2,0);box(S,14,6.2,.3,M('#14141b'),25.7,2.6,2.2,0);
// ---------- local B (Glow Uñas)
const B=local(14.4,'#d9d9df',chk,'#e10600','#f4f4f6','#f7f7f9');
const fb=M('#e10600',{roughness:.3});mirror(B,-.9,3.0,fb);mirror(B,.7,3.0,fb);mirror(B,2.3,3.0,fb);
const sgB=neon('GLOW UÑAS','#ff2d3f',3.3,.71,170);sgB.position.set(.4,4.62,-2.84);B.add(sgB);
{const bk=box(B,3.6,.75,.06,M('#17171a'),.4,4.62,-2.93)}
station(B,-.3,M('#ffffff',{roughness:.2}),M('#e10600'),'#ffd3da');stool(B,-1.3,.2,M('#17171a'));stool(B,.8,.2,M('#17171a'));shelf(B,3.45,2.6,5,M('#fff'),2);shelf(B,3.45,2.0,5,M('#fff'),5);
plant(B,-3.5,0,-1.9,'#e10600',1.7);
// corazones
const hs=new THREE.Shape();hs.moveTo(0,-.5);hs.bezierCurveTo(-.9,.1,-.5,.75,0,.3);hs.bezierCurveTo(.5,.75,.9,.1,0,-.5);const hG=new THREE.ExtrudeGeometry(hs,{depth:.15,bevelSize:.05,bevelThickness:.05,bevelSegments:2}),hearts=[];for(let i=0;i<9;i++){const h=new THREE.Mesh(hG,new THREE.MeshStandardMaterial({color:i%3?'#ff2d3f':'#ff9db0',emissive:'#ff2d3f',emissiveIntensity:.35,transparent:true}));S.add(h);hearts.push(h)}
// ---------- luces
S.add(new THREE.HemisphereLight('#8a93c8','#2a1a20',.55));const hemi=S.children[S.children.length-1];
const spot=(x,y,z,tx,ty,tz,c,i,ang=.95)=>{const l=new THREE.SpotLight(c,i,22,ang,.55,1.3);l.position.set(x,y,z);l.target.position.set(tx,ty,tz);l.castShadow=true;l.shadow.mapSize.set(2048,2048);l.shadow.bias=-.0006;l.shadow.normalBias=.03;l.shadow.radius=5;S.add(l,l.target);return l};
const LA=spot(.4,5.0,5.4,.2,1.3,-1.4,'#ffe2cf',58),LAr=new THREE.PointLight('#ff4a5a',14,9,1.5);LAr.position.set(-1,4.3,-2.0);S.add(LAr);
const LB=spot(13.4,5.0,5.4,14.4,1.3,-1.4,'#fff4f0',50),LBr=new THREE.PointLight('#ff3b55',14,9,1.5);LBr.position.set(17,3,-1.5);S.add(LBr);
const LC=spot(6.2,6.2,5.2,6.9,1.2,-.2,'#cdd6ff',75,.75),LCw=new THREE.PointLight('#ffe9a8',16,9,1.4);LCw.position.set(7.3,4.6,-.6);S.add(LCw);
const CF=new THREE.PointLight('#fff0e6',5.5,9,1.1);S.add(CF);
// ---------- chicas
const UP=new THREE.Vector3(0,1,0),v=(a)=>new THREE.Vector3(...a);
function seg(m,a,b){m.position.copy(a).add(b).multiplyScalar(.5);m.quaternion.setFromUnitVectors(UP,b.clone().sub(a).normalize())}
function tube(pts,r,m){return new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(v)),18,r,8),m)}
class Chica{constructor(o){this.o=o;const g=this.g=new THREE.Group();S.add(g);const b=this.b=new THREE.Group();g.add(b);const sk=this.sk=M(o.piel,{roughness:.55}),top=M(o.top,{roughness:.7}),pan=M(o.pant,{roughness:.75}),zap=M(o.zap,{roughness:.4});
 const pr=[[0,0],[.3,.0],[.335,.1],[.3,.26],[.235,.45],[.25,.6],[.31,.78],[.33,.92],[.3,1.03],[.18,1.1],[.1,1.13],[0,1.14]].map(p=>new THREE.Vector2(...p));const t=add(b,new THREE.LatheGeometry(pr,32),top,0,1.12,0);t.scale.z=.72;
 if(o.del){const d=add(b,new THREE.LatheGeometry(pr.map(p=>new THREE.Vector2(p.x*1.06,p.y)),32,-.95,1.9),M(o.del,{roughness:.6,side:2}),0,1.11,0);d.scale.z=.78}
 if(o.falda){this.fa=add(b,new THREE.LatheGeometry([[.31,0],[.36,-.2],[.44,-.5],[.46,-.56]].map(p=>new THREE.Vector2(...p)),32),M(o.falda,{side:2,roughness:.7}),0,1.2,0);this.fa.scale.z=.8}
 cyl(b,.085,.1,.22,sk,0,2.3,0);const h=this.h=new THREE.Group();h.position.set(0,2.36,0);b.add(h);const k=new THREE.Group();k.position.y=.44;h.add(k);
 sph(k,.46,sk,0,0,0,.96,1.02,.95);for(const s of[-1,1]){sph(k,.08,sk,s*.44,-.04,0,.6,1,.8);sph(k,.042,M(o.arete||'#f4f4f6',{metalness:.6,roughness:.2}),s*.47,-.17,.02)}
 const W1=M('#fff',{roughness:.2}),NG=M('#120c0c',{roughness:.12}),IR=M(o.iris||'#5a2f1a',{roughness:.2});this.eyes=[];
 for(const s of[-1,1]){const e=new THREE.Group();e.position.set(s*.165,.05,.385);e.rotation.y=s*.3;k.add(e);sph(e,.105,W1,0,0,0,.92,1.1,.55).castShadow=false;const p=new THREE.Group();e.add(p);sph(p,.062,IR,0,0,.034,1,1,.5);sph(p,.04,NG,0,0,.05,1,1,.5);sph(p,.016,new THREE.MeshBasicMaterial({color:'#fff'}),.02,.026,.072);e.p=p;
  const l=tube([[-.085,.112,.03],[-.03,.134,.04],[.04,.118,.045],[.108,.052,.02]].map(q=>[q[0]*s,q[1],q[2]]),.014,NG);e.add(l);for(let i=0;i<3;i++){const c=cap(e,.008,.05,NG,s*(.072+i*.02),.112-i*.03,.035);c.rotation.z=-s*(.75+i*.28)}
  const lid=tube([[-.1,.0,.05],[0,-.035,.075],[.1,.0,.05]],.014,NG);k.add(lid);lid.position.copy(e.position);lid.rotation.copy(e.rotation);e.lid=lid;this.eyes.push(e)}
 this.br=[-1,1].map(s=>{const c=cap(k,.016,.12,M(o.ceja||o.pelo),s*.18,.262,.4);c.s=s;return c});sph(k,.05,sk,0,-.06,.45,.9,.95,.9);
 for(const s of[-1,1]){const c=sph(k,.085,new THREE.MeshStandardMaterial({color:'#ff6f7d',transparent:true,opacity:.35,depthWrite:false}),s*.26,-.11,.335,1,.7,.45);c.rotation.y=s*.65;c.castShadow=false}
 const lip=M(o.labio||'#d3122a',{roughness:.3});this.mo={};const mk=(n,d)=>{const m=tube([[-.088,d*.05,-.016],[-.045,-d*.016,-.002],[0,-d*.038,.004],[.045,-d*.016,-.002],[.088,d*.05,-.016]],.0155,lip);m.position.set(0,-.205,.392);k.add(m);this.mo[n]=m};mk('son',1);mk('plana',.05);mk('triste',-.9);
 const ab=new THREE.Group();ab.position.set(0,-.21,.372);k.add(ab);sph(ab,.085,lip,0,0,0,1,.72,.4);sph(ab,.065,M('#4a0710'),0,-.002,.016,1,.66,.4);box(ab,.08,.018,.02,W1,0,.034,.036,0);this.mo.abre=ab;
 const ha=M(o.pelo,{roughness:.38});const top0=add(k,new THREE.SphereGeometry(.505,32,20,0,Math.PI*2,0,1.42),ha,0,.03,-.035);top0.rotation.x=-.42;
 if(o.flequillo!==0){for(const[x,r,sx]of[[-.2,.5,1],[.17,-.55,1]]){const f=sph(k,.2,ha,x*1.05,.425,.245,1.25,.5,.5);f.rotation.z=r;f.rotation.x=-.5}}
 if(o.est==='mono'){sph(k,.235,ha,0,.6,-.1,1,.88,1);const t=add(k,new THREE.TorusGeometry(.15,.035,10,24),M(RED),0,.47,-.09);t.rotation.x=Math.PI/2-.1;sph(k,.42,ha,0,-.02,-.13,1.08,1,.9)}
 if(o.est==='largo'){this.cola=sph(k,.42,ha,0,-.32,-.2,1.12,1.65,.62);for(const s of[-1,1]){const c=cap(k,.095,.62,ha,s*.43,-.26,.02);c.rotation.z=s*.06}sph(k,.43,ha,0,0,-.12,1.12,1,.92)}
 if(o.est==='bob'){sph(k,.47,ha,0,-.08,-.14,1.12,1.02,.92);for(const s of[-1,1])sph(k,.2,ha,s*.42,-.15,.04,.62,1.55,.95)}
 if(o.est==='rizo'){for(let i=0;i<34;i++){const a=i*2.399,y=1-(i/33)*1.25,r=Math.sqrt(Math.max(0,1-y*y));const X=Math.cos(a)*r*.52,Z=Math.sin(a)*r*.5-.08;if(Z>.2&&y<.55)continue;sph(k,.17,ha,X,y*.5+.02,Z)}}
 if(o.gafas){for(const s of[-1,1]){const t=add(k,new THREE.TorusGeometry(.135,.014,10,28),NG,s*.17,.04,.47);t.rotation.y=s*.16}box(k,.07,.018,.018,NG,0,.05,.49,0)}
 if(o.flor){for(let i=0;i<5;i++){const a=i*1.2566;sph(k,.055,M('#ff5d8f'),.36+Math.cos(a)*.06,.36+Math.sin(a)*.06,.22)}sph(k,.035,M('#ffd166'),.38,.36,.26)}
 const man=o.manga==='larga'?top:sk;this.arm=[-1,1].map(s=>{const a={s,u:cap(b,.088,.4,top),f:cap(b,.072,.36,man),h:new THREE.Group()};sph(b,.108,top,s*.335,2.06,0);b.add(a.h);sph(a.h,.085,sk,0,.04,0,.95,1.1,.6);a.nails=[];
  for(let i=0;i<4;i++){const x=(i-1.5)*.042,ln=[.07,.095,.09,.06][i];cap(a.h,.021,ln,sk,x,.13+ln/2,0);const n=sph(a.h,.021,M(o.una,{roughness:.1}),x,.165+ln,.012,.95,1.9,.6);a.nails.push(n)}const th=cap(a.h,.024,.07,sk,-s*.095,.07,.02);th.rotation.z=s*.7;return a});
 this.leg=[-1,1].map(s=>{const t=new THREE.Group();t.position.set(s*.15,1.16,0);g.add(t);const pm=o.falda?sk:pan;cap(t,.125,.36,pm,0,-.28,0);const c=new THREE.Group();c.position.y=-.55;t.add(c);cap(c,.1,.36,pm,0,-.24,0);const z=sph(c,.12,zap,0,-.53,.07,.8,.5,1.5);return{t,c}});
 this.ph=new THREE.Group();S.add(this.ph);box(this.ph,.2,.38,.03,M(o.funda||'#ff5d8f',{roughness:.35}),0,0,0);this.phs=new THREE.MeshBasicMaterial({color:'#ffd9de'});box(this.ph,.17,.33,.005,this.phs,0,0,.018,0)}
 vis(x){this.g.visible=x;if(!x)this.ph.visible=false}
 pose(t,p){const g=this.g;this.vis(true);g.position.set(p.x||0,0,p.z||0);g.rotation.y=p.ry||0;const sit=p.sit||0;const w=p.walk,bob=w!=null?Math.abs(Math.sin(w))*.05:Math.sin(t*2.1+this.o.f)*.008;const drop=-.36*sit+bob+(p.jump||0);this.b.position.y=drop;this.b.rotation.set(p.lean||0,p.twist||0,p.roll||0);
  this.leg.forEach((L,i)=>{const s=i?1:-1;L.t.position.y=1.16+drop;if(sit){L.t.rotation.x=-1.5;L.c.rotation.x=1.45}else if(w!=null){const a=Math.sin(w+(i?Math.PI:0));L.t.rotation.x=-a*.6;L.c.rotation.x=.15+Math.max(0,Math.cos(w+(i?Math.PI:0)))*.85}else{L.t.rotation.x=0;L.c.rotation.x=0}});
  if(this.fa)this.fa.visible=!sit;
  g.updateMatrixWorld(true);const sw=w!=null?Math.sin(w)*.38:0;const rest=[[-.47,1.16,.1+sw],[.47,1.16,.1-sw]];
  this.arm.forEach((a,i)=>{const s=a.s;let q=(i?p.B:p.A)||rest[i];let T=v(q);if(p.mundo&&(i?p.B:p.A)&&(i?p.mB:p.mA)!==0){}else T=g.localToWorld(T);T=this.b.worldToLocal(T);const O=new THREE.Vector3(s*.335,2.06,0),U=.5,F=.5;const d=T.clone().sub(O);let D=Math.min(d.length(),U+F-.004);d.normalize();const e=(U*U-F*F+D*D)/(2*D),hh=Math.sqrt(Math.max(0,U*U-e*e));const pol=v((i?p.pB:p.pA)||[s*.6,-1,-.35]);pol.addScaledVector(d,-pol.dot(d)).normalize();const E=O.clone().addScaledVector(d,e).addScaledVector(pol,hh),Z=O.clone().addScaledVector(d,D);seg(a.u,O,E);seg(a.f,E,Z);a.h.position.copy(Z);
   const hd=(i?p.hB:p.hA);const dir=hd?v(hd).normalize():Z.clone().sub(E).normalize();const X=new THREE.Vector3(),Zz=v((i?p.nB:p.nA)||[0,0,1]);X.crossVectors(dir,Zz).normalize();Zz.crossVectors(X,dir);a.h.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(X,dir,Zz))});
  this.h.rotation.set(p.hx||0,p.hy||0,p.hz||0);const bl=p.cerrados?1:((t*.9+this.o.f*1.7)%3.1<.13?1:0);const lk=p.look||[Math.sin(t*.7+this.o.f)*.015,0];
  this.eyes.forEach(e=>{e.visible=!bl;e.lid.visible=!!bl;e.p.position.set(lk[0],lk[1],0)});const c=p.ceja||0;this.br.forEach(b=>{b.rotation.z=Math.PI/2-b.s*(c<0?.1-c*.4:.14);b.position.y=.262+(p.sube||0)*.045});
  let m=p.boca||'son';if(p.habla)m=Math.sin(t*23)+Math.sin(t*14.3)>-.15?'abre':'son';for(const k in this.mo)this.mo[k].visible=k===m;
  const f=p.tel;this.ph.visible=!!f;if(f){g.updateMatrixWorld(true);const a=this.arm[f.i];this.ph.position.copy(a.h.localToWorld(v(f.o||[0,.13,.05])));this.ph.rotation.set(...(f.r||[-.5,(p.ry||0),0]));this.phs.color.set(f.c||'#ffd9de')}}
}
const D=new Chica({f:.3,piel:'#f0b48f',top:'#19191d',del:'#c10d1c',pant:'#19191d',zap:'#111',pelo:'#2a1512',est:'mono',una:RED,manga:'corta',iris:'#3a1d10',funda:'#f4f4f6'});
const V=new Chica({f:1.4,piel:'#c98a63',top:'#ececf0',pant:'#25355f',zap:'#f4f4f6',pelo:'#3b1c10',est:'largo',una:'#f3c3bd',labio:'#c93a4a',flor:1,manga:'larga'});
const G2=new Chica({f:2.2,piel:'#f5c4a3',top:'#f4f4f6',del:'#17171a',pant:'#17171a',zap:'#e10600',pelo:'#e9c46a',ceja:'#a77b26',est:'bob',una:'#ff5d8f',gafas:1,manga:'larga',iris:'#3f6fa8'});
const K=new Chica({f:3.3,piel:'#7c4a2f',top:'#e10600',falda:'#e10600',pant:'#e10600',zap:'#fff',pelo:'#17100d',est:'rizo',una:'#fff',flequillo:0});
// ---------- primer plano de la mano
const HX=-60,HG=new THREE.Group();HG.position.set(HX,0,0);S.add(HG);
{const bg=tex(512,512,(g)=>{const k=g.createRadialGradient(256,200,20,256,256,380);k.addColorStop(0,'#b3202f');k.addColorStop(1,'#2a060b');g.fillStyle=k;g.fillRect(0,0,512,512);for(let i=0;i<26;i++){g.fillStyle=`rgba(255,${180+i*2},${170},${.05+.1*rnd()})`;g.beginPath();g.arc(rnd()*512,rnd()*300,12+rnd()*30,0,7);g.fill()}});
 const p=new THREE.Mesh(new THREE.PlaneGeometry(26,14),new THREE.MeshBasicMaterial({map:bg}));p.position.set(0,3,-7);HG.add(p)}
box(HG,16,.2,8,M('#f1f1f4',{roughness:.3}),0,-.1,-1,0);box(HG,4.4,.16,3.6,M('#f6b9c2',{roughness:.95}),0,.08,.1);
POL.slice(0,6).forEach((c,i)=>bottle(HG,-3.6+i*.62+(i>2?3.6:0),0,-2.2-(i%2)*.4,c,4));
const hs1=M('#c98a63',{roughness:.5}),pal=sph(HG,.62,hs1,-.15,.5,.7,1.12,.5,1.15);const ant=cap(HG,.44,2.4,hs1,-.35,.5,2.5);ant.rotation.x=Math.PI/2;const manga=cyl(HG,.6,.68,1.6,M('#ececf0'),-.42,.5,3.2);manga.rotation.x=Math.PI/2;
const unas=[];[[-.72,.05,.78,.16],[-.34,-.2,.98,.05],[.07,-.22,.95,-.05],[.46,-.04,.74,-.16]].forEach(([x,z,l,r],i)=>{const f=new THREE.Group();f.position.set(x,.47,z+.15);f.rotation.y=r;HG.add(f);const a=cap(f,.165,l*.5,hs1,0,.06,-l*.28);a.rotation.x=-Math.PI/2+.12;const b=cap(f,.15,l*.42,hs1,0,.02,-l*.82);b.rotation.x=-Math.PI/2-.12;
 const n0=sph(f,.125,M('#f7cfc8',{roughness:.3}),0,.125,-l*1.12,1,.42,1.75),n1=sph(f,.13,new THREE.MeshPhysicalMaterial({color:RED,roughness:.08,clearcoat:1}),0,.13,-l*1.12,1,.45,1.8);n1.l=-l*1.12;f.n1=n1;unas.push({f,n1,z:-l*1.12})});
{const t=new THREE.Group();t.position.set(.62,.42,.75);t.rotation.y=-.75;HG.add(t);const a=cap(t,.18,.5,hs1,0,0,-.3);a.rotation.x=-Math.PI/2;const n0=sph(t,.14,M('#f7cfc8'),0,.12,-.62,1,.42,1.5),n1=sph(t,.145,new THREE.MeshPhysicalMaterial({color:RED,roughness:.08,clearcoat:1}),0,.125,-.62,1,.45,1.55);unas.push({f:t,n1,z:-.62})}
const pin=new THREE.Group();HG.add(pin);{const c=cyl(pin,.1,.13,1.0,M('#131316',{roughness:.25}),0,1.05,0);cyl(pin,.03,.03,.5,M('#ddd',{metalness:.7,roughness:.3}),0,.35,0);sph(pin,.06,M(RED,{roughness:.15}),0,.08,0,1,1.9,.6);const sk=M('#f0b48f',{roughness:.5});
 sph(pin,.4,sk,.55,1.5,.35,1,.75,1);for(let i=0;i<4;i++){const f=cap(pin,.105,.5,sk,.2+(i>1?.12:0),1.35-i*.17+.1,.1+i*.06);f.rotation.z=1.25;sph(pin,.085,M(RED,{roughness:.1}),-.1+(i>1?.12:0),1.36-i*.17+.0,.12+i*.06,1.5,.8,.7)}
 const a=cap(pin,.3,2.6,sk,1.75,2.2,.9);a.rotation.z=-1.05;a.rotation.y=-.4}
const LH=new THREE.SpotLight('#fff1e6',60,16,.8,.6,1.3);LH.position.set(HX-3.2,5.2,3.2);LH.target.position.set(HX,0,-.3);LH.castShadow=true;LH.shadow.mapSize.set(2048,2048);LH.shadow.bias=-.0005;LH.shadow.radius=5;S.add(LH,LH.target);
// ---------- planos
const T={};for(const c in LN)T[c]=[LN[c].a,LN[c].b];const DIAS=[['LUN','12'],['MAR','13'],['MIÉ','14'],['JUE','15'],['VIE','16']];
let SUBE=.3;const setCam=(p,l,fov=38)=>{if(!LAND&&p[0]>-30){l=[l[0],l[1]+SUBE,l[2]];p=[p[0],p[1]+SUBE*.6,p[2]]}cam.position.set(...p);cam.lookAt(...l);cam.fov=fov;cam.updateProjectionMatrix()};
const mix=(a,b,k)=>a.map((x,i)=>lr(x,b[i],k));
const reloj=(h)=>{hH.rotation.z=-h*Math.PI/6;hM.rotation.z=-h*Math.PI*2};
const t1b=wt('p1',6),t2call=wt('p2',8)-.1,t2no=wt('p2',9)-.05,t3h=wt('p3',6)-.1,t3c=wt('p3',10)-.05,t3g=wt('p3',13)-.05,tb1=wt('p3b',4)-.05,tPor=wt('precio',6)-.12,tRes=wt('sol',7),tSel=wt('sol',12)-.05,tVu=wt('premio',6)-.1;
// [inicio, función(t,u,k)]  k=0..1 dentro del plano
const P=[];const plano=(a,f)=>P.push([a,f]);
const owner=(t,o={})=>D.pose(t,{x:2.0,z:-1.55,A:[-.42,1.5,.62],B:[.42,1.5,.62],hA:[.2,-.1,1],hB:[-.2,-.1,1],nA:[0,1,0],nB:[0,1,0],...o});
const telO={B:[.2,1.86,.5],pB:[.8,-1,0],hB:[-.1,1,.1],tel:{i:1,o:[0,.14,.06],r:[-.35+Math.PI,0,0],c:'#ffd9de'}};
const pcx=LAND?1:0;
plano(0,(t,u,k)=>{reloj(1+u*.08);cal('LUN','12');owner(t,{habla:0,boca:'son',ceja:.5,sube:ss(.4,.8,u),hz:Math.sin(t*2)*.05,hx:.04});setCam(mix([1.75,2.55,3.5],[1.85,2.5,2.7],ss(0,1,k)),[2.05,2.3,-1.55],LAND?44:42)});
plano(T.facil[0]-.08,(t,u,k)=>{reloj(1.1+u*.04);owner(t,{B:[.55,2.5+Math.sin(t*11)*.06,.35],hB:[Math.sin(t*11)*.35,1,0],pB:[1,-.6,0],ceja:.2,hy:.3});const x=lr(4.6,3.35,eo(0,1.1,u)),w=u<1.1?u*9:null;V.pose(t,{x,z:1.2,ry:-Math.PI/2-.75*ss(.9,1.4,u)*0,walk:w,B:null,A:u>.7?[-.45,2.55+Math.sin(t*12)*.07,.35]:null,hA:u>.7?[Math.sin(t*12)*.35,1,0]:null,boca:'son'});setCam(mix([1.9,2.6,9.4],[2.0,2.5,8.4],k),[2.25,2.1,-.6],LAND?36:42)});
plano(T.p1[0]-.12,(t,u,k)=>{const e=ss(.2,3.2,u);reloj(12+e*e*18);cal(...DIAS[0]);owner(t,{...telO,ceja:.1,hx:.18,look:[.02,-.03],boca:'son',hz:.06*Math.sin(t*3)});setCam(mix([1.9,2.75,4.2],[2.45,2.85,2.7],ss(0,1,k)),mix([2.0,2.35,-1.6],[2.4,2.85,-2.1],k),42)});
plano(T.p1v[0]-.1,(t,u,k)=>{V.pose(t,{x:6.0,z:1.0,ry:.12,A:[-.22,1.95,.5],pA:[-.9,-1,0],hA:[.1,1,.1],tel:{i:0,o:[0,.14,.07],r:[-.5+Math.PI*0,.1+Math.PI,0],c:'#ffd9de'},habla:u>.1&&u<2.0,hx:.1,look:[-.02,-.02],ceja:.1,sube:.4});setCam(mix([5.8,2.45,6.4],[5.9,2.4,5.7],k),[6.0,LAND?2.05:1.85,1],42)});
plano(T.p1b[0]-.1,(t,u,k)=>{const e=k;reloj(6+e*30);cal(...DIAS[e>.62?1:0]);owner(t,{...telO,cerrados:u>.9,ceja:.2,hz:-.1,boca:'son',roll:.03*Math.sin(t*4)});setCam(mix([2.5,2.75,3.6],[2.3,2.75,4.0],k),[2.3,LAND?2.5:2.2,-1.8],42)});
plano(T.p2[0]-.12,(t,u,k)=>{const w=Math.sin(t*1.5);V.pose(t,{x:6.0+.05*w,z:1.0,ry:-.1+.1*w,A:[-.46,2.5,.12],pA:[-1,-1,.1],hA:[.15,1,-.05],tel:{i:0,o:[.02,.1,.04],r:[.15,-1.25,-.12],c:'#222'},hz:-.06,ceja:-.35,sube:.6,boca:u>1.4?'plana':'son',look:[.02,.03]});setCam(mix([6.4,2.3,6.3],[6.15,2.35,5.6],k),[6.0,LAND?2.05:1.8,1],42)});
plano(t2call,(t,u,k)=>{const z=Math.sin(t*90)*.012;phG.position.x=2.15+z;phG.rotation.y=.2+z*3;phS.emissiveIntensity=1.2+Math.sin(t*16)*.9;owner(t,{look:[.03,0]});setCam(mix([2.05,2.35,1.0],[2.1,2.15,.7],k),[2.15,LAND?1.35:.92,-.45],40)});
plano(t2no,(t,u,k)=>{phS.emissiveIntensity=u<.35?1.5:0;reloj(7);owner(t,{B:[.2,2.05,.48],hB:[-.3,1,.05],nB:[0,0,-1],pB:[.9,-1,0],A:[-.12+Math.sin(t*16)*.03,2.08,.55],hA:[.7,.6,0],pA:[-.9,-1,0],hz:.1,hx:.08,look:[.025,-.02],ceja:.45,boca:'son'});setCam(mix([1.85,2.5,3.3],[1.9,2.45,2.7],k),[2.05,LAND?2.25:2.05,-1.55],42)});
const mani=(t,o={},d={})=>{V.pose(t,{x:-3.2,z:.2,ry:Math.PI/2,sit:1,A:[-.1,1.28,.82],hA:[.1,-.15,1],nA:[0,1,0],B:[.42,1.0,.45],...o});D.pose(t,{x:-1.1,z:.2,ry:-Math.PI/2,sit:1,lean:.12,B:[.12,1.34+Math.sin(t*6)*.015,.78+Math.sin(t*6)*.03],hB:[-.3,-.6,1],A:[-.2,1.28,.75],hA:[.2,-.1,1],nA:[0,1,0],hx:.3,look:[0,-.04],boca:'plana',...d})};
plano(T.p3[0]-.12,(t,u,k)=>{reloj(5);mani(t,{hy:.0});setCam(mix([-3.6,2.8,LAND?6.6:8.6],[-2.6,2.5,LAND?5.8:7.6],ss(0,1,k)),[-2.1,LAND?1.75:1.6,0],LAND?36:42)});
plano(t3h,(t,u,k)=>{const n=k*5.2;unas.forEach((o,i)=>{const f=cl(n-i);o.n1.visible=f>.02;o.n1.scale.z=1.8*Math.max(.05,f)*(i==4?.86:1);o.n1.position.z=o.z+(1-f)*.2});const i=Math.min(4,Math.floor(n)),f=n-i,o=unas[i];o.f.updateMatrixWorld(true);const q=HG.worldToLocal(o.f.localToWorld(new THREE.Vector3(0,.2,o.z+.2-.4*cl(f))));pin.position.lerp(q,1);pin.position.y+=f>.85?.15:0;pin.rotation.set(.35,0,-.25+Math.sin(t*9)*.03);setCam(mix([HX-1.5,3.7,4.0],[HX+.6,3.2,3.3],k),[HX+(LAND?.1:0),.35,LAND?-.35:.1],LAND?42:46)});
plano(t3c,(t,u,k)=>{mani(t,{ry:Math.PI/2-.5,hy:-.35,boca:'son',look:[.02,-.01],sube:.4});setCam(mix([-1.5,2.3,4.2],[-1.7,2.25,3.7],k),[-3.0,LAND?1.95:1.65,.2],40)});
plano(t3g,(t,u,k)=>{mani(t,{ry:Math.PI/2-.2,hy:-.15,boca:'plana',ceja:-.5,sube:.5,A:[-.3,1.75,.5],hA:[.2,1,.1],nA:[0,0,-1]},{B:[.3,1.75,.5],hB:[-.1,1,.1],pB:[.9,-1,0],tel:{i:1,o:[0,.14,.06],r:[-.3,Math.PI/2,0]},A:[-.3,1.28,.7],hx:.15,boca:'son',look:[0,-.03]});setCam(mix([-2.1,2.5,LAND?6:8.1],[-2.15,2.45,LAND?5.6:7.6],k),[-2.15,LAND?1.95:1.55,0],LAND?36:42)});
plano(tb1-.02,(t,u,k)=>{const x=lr(-.6,1.2,k);D.pose(t,{x:-1.1,z:.2,ry:-Math.PI/2,sit:1,B:[.3,1.75,.5],hB:[-.1,1,.1],pB:[.9,-1,0],tel:{i:1,o:[0,.14,.06],r:[-.3,Math.PI/2,0]},hx:.15});V.pose(t,{x,z:1.5,ry:Math.PI/2,walk:u*7.5,boca:'triste',ceja:-.8,sube:.6,hx:.22,look:[0,-.03]});setCam([lr(-.6,.5,k),2.5,7.4],[lr(-.5,.6,k),LAND?2.0:1.85,0],LAND?36:42)});
const tW=T.feli[0]-.45;
plano(tW,(t,u,k)=>{const x=lr(3.4,9.2,k);V.pose(t,{x,z:1.1,ry:Math.PI/2,walk:u*8.5,boca:k>.6?'son':'triste',ceja:lr(-.7,.2,ss(.4,.8,k)),hx:lr(.15,0,k)});owner(t,{...telO,hx:.15});G2.pose(t,{x:11.3,z:1.0,ry:-Math.PI/2+.35,A:[-.5,2.5+Math.sin(t*12)*.06,.3],hA:[Math.sin(t*12)*.35,1,0]});setCam([lr(3.2,8.8,ss(0,1,k)),2.6,LAND?9.4:11.2],[lr(3.2,8.8,ss(0,1,k)),2.1,0],LAND?36:38)});
plano(T.riv[0]-.12,(t,u,k)=>{V.pose(t,{x:lr(9.6,10.1,eo(0,.6,u)),z:1.1,ry:Math.PI/2-.35,walk:u<.5?u*9:null,boca:'son',sube:.6,ceja:.2,A:u>.5?[-.4,2.2,.4]:null});G2.pose(t,{x:11.75,z:1.0,ry:-Math.PI/2+.75,habla:u>.1&&u<1.4,A:[-.65,1.95+Math.sin(t*5)*.04,.45],hA:[-.5,.6,.4],B:[.6,1.95+Math.sin(t*5)*.04,.45],hB:[.5,.6,.4],pA:[-1,-1,0],pB:[1,-1,0],sube:.6,hz:.05});setCam(mix([10.6,2.6,LAND?6.2:8.4],[10.9,2.55,LAND?5.6:7.6],k),[10.95,2.15,1],LAND?40:42)});
const riv=(t,o={},d={})=>{V.pose(t,{x:13.1,z:.2,ry:Math.PI/2-.35,hy:-.35,sit:1,A:[-.1,1.28,.82],hA:[.1,-.15,1],nA:[0,1,0],B:[.42,1.0,.45],boca:'son',sube:.5,ceja:.2,...o});G2.pose(t,{x:15.2,z:.2,ry:-Math.PI/2+.3,sit:1,lean:.08,B:[.12,1.34+Math.sin(t*6)*.015,.78],hB:[-.3,-.6,1],A:[-.2,1.28,.75],hA:[.2,-.1,1],nA:[0,1,0],hy:.25,hx:.08,habla:Math.sin(t*1.7)>.2,...d})};
const corA=(t,x,y,z,n=9)=>hearts.forEach((h,i)=>{const q=(t*.42+i/9)%1;h.visible=i<n;h.position.set(x+Math.sin(i*2.1+t)*1.1,y+q*1.9,z+Math.cos(i*1.7)*.4);h.scale.setScalar(.17*Math.sin(Math.PI*q)+.001);h.rotation.set(0,Math.sin(t*2+i)*.6,0)});
plano(T.feli2[0]-.12,(t,u,k)=>{riv(t);K.pose(t,{x:17.0,z:-1.1,ry:-.5,A:[-.5,2.3+Math.sin(t*9)*.05,.3],hA:[0,1,0]});corA(t,14.1,2.2,.3);setCam(mix([12.8,2.8,9.4],[14.0,2.5,LAND?6.3:8.0],ss(0,1,k)),[14.2,LAND?2.2:1.95,0],LAND?38:42)});
plano(T.precio[0]-.1,(t,u,k)=>{riv(t,{hy:-.6,cerrados:u>1&&u<1.5});K.pose(t,{x:17.0,z:-1.1,ry:-.5});corA(t,13.4,2.1,.2,6);setCam(mix([14.3,2.4,4.8],[14.0,2.35,4.1],k),[13.4,LAND?2.05:1.85,.2],40)});
let dim=1;
plano(tPor,(t,u,k)=>{dim=lr(.6,.26,ss(.2,2.2,u));reloj(9);owner(t,{boca:'triste',ceja:-.9,sube:.5,hx:.2*ss(.4,1.2,u),look:[0,-.03]});setCam(mix([1.5,2.7,5.6],[1.2,3.0,9.2],ss(0,1,k)),[1.6,2.35,-1.2],LAND?40:42)});
plano(T.sol[0]-.25,(t,u,k)=>{dim=lr(.26,1.08,ss(.3,1.1,u));reloj(10);cal('SÁB','17');const s=ss(.6,1.1,u);owner(t,{...telO,boca:s>.5?'son':'triste',ceja:lr(-.8,.3,s),sube:s*.7,hx:.1,hz:.05*Math.sin(t*2.5)});phG.visible=false;setCam(mix([1.4,2.75,5.6],[1.75,2.65,3.6],ss(0,1,k)),[2.0,LAND?2.2:1.95,-1.5],42)});
plano(tSel-.1,(t,u,k)=>{reloj(10.1);V.pose(t,{x:.95,z:.75,ry:2.5,A:[-.2,1.9,.55],pA:[-.9,-1,0],hA:[.1,1,.2],tel:{i:0,o:[0,.14,.07],r:[-.4,2.5+Math.PI*0,0],c:'#ff5a66'},boca:'son',hy:-.3,sube:.5});owner(t,{ry:-.35,ceja:.3,sube:.6,A:[-.35,1.75,.55],hA:[0,.6,1]});setCam(mix([2.5,2.8,LAND?6:7],[2.3,2.7,LAND?5.4:6.3],k),[1.5,LAND?2.15:1.85,-.6],42)});
plano(tVu-.06,(t,u,k)=>{const q=eo(0,1.0,u);V.pose(t,{x:lr(3.9,2.35,q),z:1.15,ry:-Math.PI/2+.55*q,walk:u<.9?u*9:null,boca:'son',sube:.7,ceja:.3,A:u>.5?[-.5,2.5+Math.sin(t*12)*.06,.3]:null,hA:[0,1,0]});D.pose(t,{x:.75,z:.9,ry:Math.PI/2-.45,A:[-.6,2.1,.4],B:[.6,2.1+Math.sin(t*8)*.05,.4],hA:[-.3,1,.2],hB:[.3,1,.2],boca:'son',ceja:.3,sube:.8,jump:Math.max(0,Math.sin(u*8))*.06});corA(t,1.6,2.3,.6);setCam(mix([1.5,2.6,LAND?7.4:8.7],[1.55,2.5,LAND?6.8:7.9],k),[1.55,LAND?2.1:1.85,.4],LAND?38:42)});
const roja=(x)=>V.arm.forEach(a=>a.nails.forEach(n=>n.material.color.set(x)));
plano(T.vfin[0]-.08,(t,u,k)=>{const w=Math.sin(t*4)*.12;V.pose(t,{x:-.4,z:1.1,ry:.1,A:[-.4,2.3,.42],pA:[-1,-.9,0],hA:[-.15+w,1,.05],nA:[0,0,-1],B:[.4,2.3,.42],pB:[1,-.9,0],hB:[.15+w,1,.05],nB:[0,0,-1],habla:u>.1&&u<1.6,sube:.8,ceja:.2,hz:w*.5});corA(t,-.4,2.1,.4,7);setCam(mix([-.35,2.6,5.4],[-.4,2.6,4.6],k),[-.4,LAND?2.5:2.4,1],40)});
plano(T.cta[0]-.1,(t,u,k)=>{const c=Math.max(0,Math.sin(u*5.2));D.pose(t,{x:-.55,z:.9,ry:Math.PI/2-.55,B:[.22,2.3+.1*c,.62],hB:[0,1,.15],A:[-.5,1.3,.2],boca:'son',sube:.6,ceja:.2,hy:-.2});V.pose(t,{x:1.0,z:.9,ry:-Math.PI/2+.55,A:[-.22,2.3+.1*c,.62],hA:[0,1,.15],B:[.5,1.3,.2],boca:'son',sube:.6,ceja:.2,hy:.2});corA(t,.2,2.6,.4);setCam(mix([.15,2.5,LAND?7.4:8.4],[.2,2.45,LAND?6.8:7.8],ss(0,3,u)),[.22,LAND?1.95:1.6,.4],LAND?38:42)});
P.push([1e9]);
// ---------- gráficos
const O=document.getElementById('o');O.width=W;O.height=H;const g=O.getContext('2d',{willReadFrequently:false});
const toks=[];TL.L.forEach(l=>{let a=[],n=0;const fl=()=>{if(a.length)toks.push({w:a,a:a[0][1]-.1,c:l.c});a=[];n=0};l.w.forEach((w,i)=>{a.push(w);n+=w[0].length+1;if(/[.!?]$/.test(w[0])&&(n>9||i==l.w.length-1)||n>(LAND?40:30)||(/,$/.test(w[0])&&n>17))fl()});fl()});
toks.forEach((s,i)=>{const nx=toks[i+1];s.b=Math.min(nx?nx.a:TL.dur,s.w[s.w.length-1][2]+.45)});const CLV=new Set(TL.clave);
function subt(t){const s=toks.find(s=>t>=s.a&&t<s.b);if(!s)return;const fs=LAND?58:66;g.font=`800 ${fs}px Inter`;g.textBaseline='alphabetic';g.textAlign='left';const mx=LAND?1500:900,sp=fs*.27;let L=[[]],x=0;for(const w of s.w){const m=g.measureText(w[0]).width;if(x+m>mx){L.push([]);x=0}L[L.length-1].push([w,m]);x+=m+sp}
 const al=ss(0,.12,t-s.a);let y=LAND?H-70-(L.length-1)*fs*1.28:300;{const bw=Math.max(...L.map(l=>l.reduce((a,b)=>a+b[1]+sp,-sp)))+76,o=1-ss(s.b-.1,s.b,t);g.globalAlpha=al*.52*o;g.fillStyle='#0b0b0e';rr(g,W/2-bw/2,y-fs*1.12,bw,L.length*fs*1.28+fs*.22,30);g.fill()}for(const l of L){const tw=l.reduce((a,b)=>a+b[1]+sp,-sp);let X=W/2-tw/2;for(const[w,m]of l){const k=ss(w[1]-.06,w[1]+.1,t),cl0=w[0].replace(/[^\p{L}]/gu,''),kk=CLV.has(cl0);
   if(kk){g.globalAlpha=al*(.25+.75*k);g.fillStyle=k>.5?RED:'rgba(0,0,0,.35)';rr(g,X-12,y-fs*.87,m+24,fs*1.18,14);g.fill()}
   g.save();g.beginPath();g.rect(X-20,y-fs*1.05,m+40,fs*1.5);g.clip();g.globalAlpha=al*(.42+.58*k);g.shadowColor='rgba(0,0,0,.85)';g.shadowBlur=14;g.shadowOffsetY=3;g.fillStyle='#fff';g.fillText(w[0],X,y+(1-k)*fs*.12*(kk?1:1));g.restore();X+=m+sp}y+=fs*1.28}g.globalAlpha=1}
function tarj(a,b,t,w,h,fn,col='#fff'){if(t<a||t>b)return;const i=bk(a,a+.4,t),o=1-ss(b-.2,b,t);const cx=LAND?W-90-w/2:W/2,cy=LAND?H*.44:H-470;g.save();g.translate(cx,cy+(1-i)*120);g.globalAlpha=Math.min(cl(i*1.3),o);const s=(.85+.15*i);g.scale(s,s);g.translate(-w/2,-h/2);g.shadowColor='rgba(0,0,0,.55)';g.shadowBlur=50;g.shadowOffsetY=22;g.fillStyle=col;rr(g,0,0,w,h,38);g.fill();g.shadowColor='transparent';fn(t-a,w,h);g.restore()}
const tx=(s,x,y,f,c,al='left')=>{g.font=f;g.fillStyle=c;g.textAlign=al;g.textBaseline='alphabetic';g.fillText(s,x,y)};
const ser=(n)=>`700 ${n}px "Lora"`,it=(w,n)=>`${w} ${n}px Inter`;
function cab(w,ti,su){g.save();rr(g,0,0,w,132,[38,38,0,0]);g.clip();g.fillStyle='#141416';g.fillRect(0,0,w,132);g.restore();g.fillStyle=RED;g.beginPath();g.arc(82,66,40,0,7);g.fill();esm(82,66,1);tx(ti,146,62,it(800,36),'#fff');tx(su,146,100,it(500,26),'#b9b9c2')}
function esm(x,y,s){g.save();g.translate(x,y);g.scale(s,s);g.fillStyle='#fff';rr(g,-7,-26,14,24,4);g.fill();rr(g,-16,-3,32,28,8);g.fill();g.restore()}
function tel(x,y,s,c){g.save();g.translate(x,y);g.scale(s,s);g.rotate(-.6);g.strokeStyle=c;g.lineCap='round';g.lineWidth=13;g.beginPath();g.arc(0,-34,44,Math.PI*.2,Math.PI*.8);g.stroke();g.fillStyle=c;rr(g,-50,-16,28,24,8);g.fill();rr(g,22,-16,28,24,8);g.fill();g.restore()}
const chk2=(x,y,s,c)=>{g.strokeStyle=c;g.lineWidth=s*.22;g.lineCap=g.lineJoin='round';g.beginPath();g.moveTo(x-s*.45,y+.02*s);g.lineTo(x-s*.1,y+s*.36);g.lineTo(x+s*.5,y-s*.36);g.stroke()};
const est=T.p1v[0]+.1,eP3=t3h+.35,cw0=LAND?700:900;
function hud(t){
 tarj(T.p1v[0]+.1,T.p2[0]-.15,t,cw0,500,(u,w)=>{cab(w,'Tu spa de uñas','en línea');g.save();rr(g,0,132,w,368,[0,0,38,38]);g.clip();g.fillStyle='#ececf0';g.fillRect(0,132,w,368);g.restore();const i=bk(.35,.75,u);g.save();g.translate(40,176);g.scale(i,i);g.fillStyle='#fff';rr(g,0,0,w-110,94,[8,28,28,28]);g.fill();tx('Hola, ¿tienes turno para el sábado?',28,59,it(700,LAND?29:36),'#17171a');g.restore();
  if(u>.8){tx('10:02',52,312,it(500,25),'#6b6b75');const vis=t>T.p1b[0];chk2(148,303,20,vis?RED:'#8a8a93');chk2(160,303,20,vis?RED:'#8a8a93');if(vis)tx('Visto',186,312,it(700,25),RED)}
  if(t>T.p1b[0]+.1){const k=bk(T.p1b[0]+.1,T.p1b[0]+.45,t),h=Math.round(lr(3,24,ss(T.p1b[0]+.2,T.p1b[1]-.1,t)));g.save();g.translate(w/2,405);g.scale(k,k);g.fillStyle=RED;rr(g,-230,-42,460,84,42);g.fill();tx('Sin respuesta · '+h+' h',0,13,it(800,37),'#fff','center');g.restore()}});
 const per=t>t2no+.35;tarj(T.p2[0]+.35,T.p3[0]-.15,t,cw0,400,(u,w)=>{const sh=per?Math.sin((t-t2no)*60)*Math.max(0,1-(t-t2no-.35)*4)*14:0;g.translate(sh,0);if(per){g.fillStyle=RED;rr(g,0,0,w,400,38);g.fill()}else{g.strokeStyle=RED;g.lineWidth=4;rr(g,2,2,w-4,396,36);g.stroke();for(let i=0;i<3;i++){const q=(u*1.1+i/3)%1;g.globalAlpha=(1-q)*.7;g.strokeStyle='#ff5a66';g.lineWidth=5;g.beginPath();g.arc(w/2,150,74+q*62,0,7);g.stroke()}g.globalAlpha=1}
  g.fillStyle=per?'rgba(255,255,255,.2)':RED;g.beginPath();g.arc(w/2,150,74,0,7);g.fill();tel(w/2,158+(per?0:Math.sin(t*40)*3),.85,'#fff');if(per){g.strokeStyle='#fff';g.lineWidth=10;g.lineCap='round';g.beginPath();g.moveTo(w/2-52,98);g.lineTo(w/2+52,202);g.stroke()}
  tx(per?'Llamada perdida':'Vale te está llamando…',w/2,330,ser(52),'#fff','center')},'#141416');
 tarj(eP3,tW-.05,t,cw0,480,(u,w)=>{tx('Vale · clienta fiel',52,92,ser(54),'#17171a');const n=Math.round(35*ss(eP3+.3,t3g-.2,t));const f=(y,a,b,c,v)=>{g.fillStyle='#e2dede';g.fillRect(52,y-76,w-104,3);tx(a,52,y,it(700,36),'#33333a');if(v>0){g.save();g.translate(w-58,y+6);g.scale(v,v);tx(b,0,0,ser(78),c,'right');g.restore()}};
  f(206,'Citas en 2 años',n,'#17171a',1);f(316,'Gracias recibidas','0',RED,bk(LN.p3.w[17][1],LN.p3.w[17][1]+.35,t));f(426,'Diseños gratis','0',RED,bk(wt('p3b',3),wt('p3b',3)+.35,t))},'#f8f4f2');
 tarj(T.sol[0]+.75,tSel-.12,t,cw0,520,(u,w)=>{cab(w,'Spa de Uñas · Tu portada','sumiago.com');tx('Reserva tu cita',52,204,ser(50),'#17171a');const hs=['9:00','10:00','11:00'],bw=(w-104-40)/3;tx('Sábado 17',w-52,200,it(700,31),'#6b6b75','right');const s=bk(tRes,tRes+.35,t);hs.forEach((h,i)=>{const on=i==1&&s>0;g.fillStyle=on?RED:'#ececf0';const X=52+i*(bw+20);rr(g,X,240,bw,92,22);g.fill();tx(h,X+bw/2,300,it(800,38),on?'#fff':'#33333a','center')});
  const ok=t>tRes+.55;g.fillStyle=ok?'#17171a':'#c9c9d0';rr(g,52,366,w-104,104,26);g.fill();if(ok)chk2(w/2-(LAND?190:200),418,38,'#fff');tx(ok?'¡Cita reservada!':'Reservar',w/2+(ok?26:0),432,it(800,42),'#fff','center');
  const cxx=lr(w-60,w/2+60,ss(tRes-.7,tRes-.05,t)),cy=t<tRes+.3?lr(560,320,ss(tRes-.7,tRes-.05,t)):lr(320,445,ss(tRes+.3,tRes+.5,t));if(t<tRes+1.3){g.fillStyle='#fff';g.strokeStyle='#17171a';g.lineWidth=5;g.lineJoin='round';g.beginPath();g.moveTo(cxx,cy);g.lineTo(cxx,cy+62);g.lineTo(cxx+16,cy+47);g.lineTo(cxx+28,cy+74);g.lineTo(cxx+41,cy+68);g.lineTo(cxx+29,cy+42);g.lineTo(cxx+50,cy+40);g.closePath();g.fill();g.stroke()}});
 const t0=tSel+.1,tf=LN.premio.w[2][1]+.2;tarj(tSel-.02,T.vfin[0]-.15,t,cw0,500,(u,w)=>{g.save();rr(g,0,0,w,500,38);g.clip();const k=g.createLinearGradient(0,0,w,500);k.addColorStop(0,'#17171a');k.addColorStop(1,'#5a0208');g.fillStyle=k;g.fillRect(0,0,w,500);g.restore();tx('TU TARJETA DE SELLOS',52,72,it(700,26),'#c9c9d0');tx('Sumiago',w-52,74,it(800,32),'#ff5a66','right');tx('Hola, Vale.',52,160,ser(72),'#fff');
  const st=(w-104)/5;for(let i=0;i<5;i++){const a=i==4?tf:t0+i*(tf-t0)/4.4+.1,s=bk(a,a+.3,t),X=52+st*(i+.5),Y=270;g.strokeStyle='rgba(255,255,255,.4)';g.lineWidth=4;g.beginPath();g.arc(X,Y,st*.36,0,7);g.stroke();if(s>0){g.save();g.translate(X,Y);g.scale(s,s);g.fillStyle=RED;g.beginPath();g.arc(0,0,st*.38,0,7);g.fill();esm(0,0,st/84);g.restore();const r=cl((t-a)/.5);if(r<1){g.globalAlpha=1-r;g.strokeStyle='#ff5a66';g.lineWidth=6;g.beginPath();g.arc(X,Y,st*(.38+.35*r),0,7);g.stroke();g.globalAlpha=1}}}
  const z=LN.premio.w[5][1]-.25,q=bk(z,z+.4,t);if(q<=0)tx('Cada visita suma un sello',52,430,it(700,36),'#fff');else{g.save();g.translate(w/2,420);g.scale(q,q);g.fillStyle='#fff';rr(g,-w/2+52,-52,w-104,104,52);g.fill();tx('¡Ganaste un diseño gratis!',0,15,it(800,LAND?36:44),RED,'center');g.restore()}},'#17171a');
 // cierre
 const c=T.cta[0];if(t>c){const i=bk(c+.05,c+.5,t),pu=1+.025*Math.sin((t-c)*7),cx=LAND?W/2:W/2,y0=LAND?690:H-620;g.save();g.translate(cx,y0);g.scale(i*pu,i*pu);g.shadowColor='rgba(225,6,0,.6)';g.shadowBlur=60;g.fillStyle=RED;rr(g,-440,-85,880,170,85);g.fill();g.shadowColor='transparent';tx('Comenta SUMIAGO',0,30,it(800,86),'#fff','center');g.restore();
  const j=eo(c+.5,c+.9,t);g.globalAlpha=j;const lw=LAND?330:440,lh=lw*logo.height/logo.width;const Y=LAND?28:H-480;g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=24;if(LAND){g.fillStyle='rgba(255,255,255,.96)';rr(g,W-lw-110,40,lw+60,lh+110,30);g.fill();g.shadowColor='transparent';g.drawImage(logo,W-lw-80,55,lw,lh);tx('sumiago.com',W-80-lw/2,lh+118,it(800,40),'#17171a','center')}else{g.fillStyle='rgba(255,255,255,.96)';rr(g,W/2-lw/2-40,Y-5,lw+80,lh+95,34);g.fill();g.shadowColor='transparent';g.drawImage(logo,W/2-lw/2,Y+10,lw,lh);tx('sumiago.com',W/2,Y+lh+66,it(800,44),'#17171a','center')}g.globalAlpha=1}
}
// brochazo de esmalte: transición a cada paso y a la solución
const BR=[[T.p1[0]-.12,'1'],[T.p2[0]-.12,'2'],[T.p3[0]-.12,'3'],[T.sol[0]-.25,''],[T.cta[0]-.1,'']];
function brocha(t){for(const[a,n]of BR){const u=t-(a-.3);if(u<0||u>.85)continue;const A1=ss(0,.3,u),B1=ss(.42,.85,u),L=W*1.5,x1=-.25*W+A1*L,x0=-.25*W+B1*L;g.save();g.translate(W/2,H/2);g.rotate(LAND?-.12:-.3);g.translate(-W/2,-H/2);const n2=11,y0=-H*.35,bh=H*1.7/n2;const k=g.createLinearGradient(0,0,0,H);k.addColorStop(0,'#ff2a24');k.addColorStop(.5,RED);k.addColorStop(1,'#a80400');g.fillStyle=k;for(let i=0;i<n2;i++){const j=Math.sin(i*2.7)*W*.07,j2=Math.cos(i*3.9)*W*.07;const a1=x0+j2*(B1>0?1:0)-(B1>0?0:W*.4),b1=x1+j*(A1<1?1:0)+(A1<1?0:W*.3);if(b1>a1){rr(g,a1,y0+i*bh-6,b1-a1,bh+12,bh/2);g.fill()}}
  g.globalAlpha=.16;g.fillStyle='#fff';for(let i=0;i<5;i++)if(x1>x0)g.fillRect(x0,H*(.08+i*.2),Math.max(0,x1-x0-60),10);g.globalAlpha=1;g.restore();if(n&&u>.16&&u<.6){const s=bk(.16,.34,u)*(1-ss(.48,.6,u)*.3);g.save();g.globalAlpha=1-ss(.5,.6,u);g.translate(W/2,H/2);g.scale(s,s);tx('PASO '+n,0,60,it(800,LAND?210:200),'#fff','center');g.restore()}}}
window.frame=(t,still)=>{t=Math.min(t,TL.dur-.001);let i=0;while(P[i+1][0]<=t)i++;const a=P[i][0],b=Math.min(P[i+1][0],TL.dur);dim=1;[D,V,G2,K].forEach(c=>c.vis(false));hearts.forEach(h=>h.visible=false);phG.visible=true;phG.position.x=2.15;phG.rotation.y=.2;phS.emissiveIntensity=0;roja(t>tSel-.2||t>T.feli2[0]&&t<tPor||t>t3g-.1?RED:'#f3c3bd');reloj(1);cal(...(t<T.p1b[1]?DIAS[0]:t<T.sol[0]-.25?DIAS[4]:['SÁB','17']));
 P[i][1](t,t-a,(t-a)/(b-a));const x=cam.position.x,hand=x<-30,inA=!hand&&x<9.5,inB=!hand&&x>5.5;LH.visible=hand;HG.visible=hand;A.visible=inA;B.visible=inB;
 LA.visible=LAr.visible=inA;LB.visible=LBr.visible=inB;LC.visible=LCw.visible=x>2.7&&x<12.5;LA.intensity=58*dim;LAr.intensity=14*dim;hemi.intensity=.55*lr(.45,1,cl(dim));sgA.material.opacity=cl(dim*1.2,.15,1)*(dim<.5?(Math.sin(t*31)>-.6?1:.4):1);
 CF.position.copy(cam.position).add(new THREE.Vector3(-.8,.5,0));CF.intensity=hand?1.5:5.5*lr(.35,1,cl(dim));
 const card=LAND&&(t>T.p1v[0]+.1&&t<T.p2[0]-.15||t>T.p2[0]+.35&&t<T.p3[0]-.15||t>eP3&&t<tW||t>T.sol[0]+.75&&t<T.vfin[0]-.15);if(card)cam.setViewOffset(W,H,W*.17,0,W,H);else cam.clearViewOffset();
 R.render(S,cam);g.globalAlpha=1;g.drawImage(cv,0,0);
 const v0=g.createLinearGradient(0,0,0,H);if(LAND){v0.addColorStop(.7,'rgba(0,0,0,0)');v0.addColorStop(1,'rgba(0,0,0,.6)')}else{v0.addColorStop(0,'rgba(0,0,0,.6)');v0.addColorStop(.24,'rgba(0,0,0,0)');v0.addColorStop(.75,'rgba(0,0,0,0)');v0.addColorStop(1,'rgba(0,0,0,.45)')}g.fillStyle=v0;g.fillRect(0,0,W,H);
 if(!window.SINSUB){hud(t);subt(t);brocha(t)}return O.toDataURL('image/jpeg',.93)};
window.planos=P.slice(0,-1).map(p=>p[0]);window.listo=1;
