import {T,PI,rnd,cv,std,ropa,cab,luz,box,rbox,cyl,sph,cap,tor,lat,G,pos,esc,piso,ladrillo,yeso} from './base.js';
export const tex=(w,h,d)=>{const c=cv(w,h),g=c.getContext('2d');const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;const o={c,g,t,k:null,up(k,...a){if(k===this.k)return;this.k=k;g.clearRect(0,0,w,h);d(g,w,h,...a);t.needsUpdate=true}};return o};
export const plano=(w,h,t,x=0,y=0,z=0,o={})=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:t.t,transparent:true,toneMapped:false,...o}));m.position.set(x,y,z);return m};
export function neon(s,col,w=2.6,f='italic 700 150px P'){const t=tex(1024,280,(g,W,H)=>{g.font=f;g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';for(const[b,l,c]of[[46,16,col],[18,9,col],[0,3,'#fff']]){g.shadowColor=col;g.shadowBlur=b;g.lineWidth=l;g.strokeStyle=c;g.strokeText(s,W/2,H/2)}});t.up(1);return plano(w,w*280/1024,t)}
export function salon(root){const O={};
 const P=piso(),LA=ladrillo(),YE=yeso();const VERDE=std('#1d5a4c',.62),LAT=std('#d9a441',.24,1),NEG=std('#17181b',.35,.2);
 const pi=O.piso=new T.Mesh(new T.PlaneGeometry(8,18),new T.MeshStandardMaterial({map:P.map,bumpMap:P.bump,bumpScale:2,roughnessMap:P.rou,roughness:1}));pi.rotation.x=-PI/2;pi.position.z=1.6;pi.receiveShadow=true;root.add(pi);
 const pared=new T.MeshStandardMaterial({color:'#e9b9a8',roughness:.9,bumpMap:YE,bumpScale:1.5}),zoc=std('#1f4f45',.55);
 const est=G(box(.2,5.2,18,pared,-3.7,2.6,1.6),box(.2,5.2,18,pared,3.7,2.6,1.6),box(8,.2,18,std('#f0dccf',.95),0,5.25,1.6),box(.08,1,18,zoc,-3.58,.5,1.6),box(.08,1,18,zoc,3.58,.5,1.6),box(.12,.07,18,LAT,-3.57,1.03,1.6),box(.12,.07,18,LAT,3.57,1.03,1.6));
 // pared del fondo: ladrillo con vitrina y puerta
 const br=new T.MeshStandardMaterial({map:LA.map,bumpMap:LA.bump,bumpScale:5,roughness:.92});const f=-7;
 est.add(box(8,1.75,.3,br,0,4.33,f),box(.55,3.45,.3,br,-3.4,1.73,f),box(.42,3.45,.3,br,-.42,1.73,f),box(.4,3.45,.3,br,1.36,1.73,f),box(.5,3.45,.3,br,3.45,1.73,f),box(2.5,.6,.3,br,-1.87,.3,f),box(1.7,.6,.3,br,2.4,.3,f));
 for(const x of[-3.1,-1.87,-.65])est.add(box(.07,2.9,.12,NEG,x,2,f+.05));for(const x of[1.58,3.2])est.add(box(.07,2.9,.12,NEG,x,2,f+.05));
 for(const y of[.62,3.42])est.add(box(2.5,.08,.14,NEG,-1.87,y,f+.05),box(1.7,.08,.14,NEG,2.4,y,f+.05));est.add(box(2.4,.04,.08,NEG,-1.87,2.6,f+.05),box(1.4,.1,.16,NEG,.47,3.4,f+.05));
 est.children.forEach(o=>o.castShadow=o.position.z===f||o.position.z===f+.05);root.add(est);
 const vid=new T.MeshStandardMaterial({color:'#bcd8ea',roughness:.04,metalness:.2,transparent:true,opacity:.13});
 for(const[x,w]of[[-1.87,2.5],[2.4,1.7]]){const v=box(w,2.8,.02,vid,x,2,f);v.castShadow=false;root.add(v)}
 const pu=O.puerta=new T.Group();pu.position.set(-.18,0,f);const vp=box(1.2,3.2,.02,vid,.62,1.68,0);vp.castShadow=false;pu.add(box(.09,3.3,.09,NEG,.05,1.68,0),box(.09,3.3,.09,NEG,1.22,1.68,0),box(1.2,.09,.09,NEG,.63,3.3,0),box(1.2,.22,.09,NEG,.63,.12,0),vp,cap(.025,.6,LAT,1.08,1.6,.09));root.add(pu);
 O.neon=pos(neon('Salón Rosa','#ff4f8b',3.5),0,4.28,f+.22);root.add(O.neon);
 // calle
 const ca=new T.Group();O.asf=std('#2a2d35',.28,.1);ca.add(box(30,.1,7,O.asf,0,-.12,-12),box(30,.16,2,std('#8a8580',.7),0,-.06,-8.2),box(30,.16,1.6,std('#8a8580',.7),0,-.06,-15.8));
 const fach=(x,w,h,c,q)=>{ca.add(box(w,h,2,c,x,h/2,-17.6));for(let i=0;i<Math.floor(w/1.3);i++)for(let j=1;j<Math.floor(h/1.9);j++)ca.add(box(.7,1,.06,(i*7+j*3+q)%3?O.ventA:std('#1c2433',.2),x-w/2+.75+i*1.3,1.3+j*1.9,-16.58))};
 O.ventA=new T.MeshStandardMaterial({color:'#332a1c',emissive:'#ffc77a',emissiveIntensity:1.2});
 fach(-7.6,6,9,std('#58606e',.8),0);fach(-1.2,6.6,7.5,std('#7a5f5a',.85),1);fach(5.6,7,10,std('#4e5a56',.8),2);
 ca.add(box(4.6,2.1,.1,luz('#ffe2b8',1.15),-1.2,1.2,-16.5),box(.1,2.2,.16,NEG,-1.9,1.2,-16.42),box(.1,2.2,.16,NEG,-.6,1.2,-16.42),pos(neon('OTRO SALÓN','#39d5ff',4.6,'700 136px P'),-1.2,2.75,-16.4));
 for(const x of[-4.6,3.4])ca.add(cyl(.05,.07,4.2,NEG,x,2.1,-9),sph(.17,luz('#ffd9a0',3.4),x,4.3,-9));ca.traverse(o=>o.castShadow=false);root.add(ca);
 O.cielo=new T.Mesh(new T.PlaneGeometry(60,30),new T.MeshBasicMaterial({color:'#5b6b86'}));O.cielo.position.set(0,10,-22);root.add(O.cielo);
 // lluvia
 const ng=420,a=new Float32Array(ng*6);O.lluP=[];for(let i=0;i<ng;i++)O.lluP.push([(rnd()-.5)*13,rnd()*8,-7.6-rnd()*7,7+rnd()*4]);const gl=new T.BufferGeometry();gl.setAttribute('position',new T.BufferAttribute(a,3));O.llu=new T.LineSegments(gl,new T.LineBasicMaterial({color:'#cfe2ff',transparent:true,opacity:.34}));O.llu.frustumCulled=false;root.add(O.llu);
 // estaciones
 const botella=(c,x,y,z,h=.2)=>G(cyl(.035,.038,h,std(c,.2),x,y+h/2,z,14),cyl(.017,.017,.05,LAT,x,y+h+.025,z,10));
 O.est=[];const silla=()=>{const s=new T.Group();s.add(cyl(.3,.33,.05,std('#c9ccd2',.18,1),0,.03,0,30),cyl(.045,.045,.34,std('#c9ccd2',.18,1),0,.2,0),rbox(.6,.15,.56,.06,VERDE,0,.42,0),rbox(.58,.62,.13,.06,VERDE,0,.8,-.27),rbox(.09,.07,.42,.03,NEG,-.31,.66,-.02),rbox(.09,.07,.42,.03,NEG,.31,.66,-.02),cap(.02,.14,LAT,-.31,.55,.1),cap(.02,.14,LAT,.31,.55,.1),rbox(.36,.04,.16,.02,std('#c9ccd2',.18,1),0,.14,.42));for(let i=-1;i<2;i++)s.add(sph(.014,LAT,i*.15,.86,-.2,8));return s};
 [[-1,-4.3],[-1,-1.5],[-1,1.3],[1,-2.4],[1,.5]].forEach(([s,z],i)=>{const e=new T.Group();
  const ar=tor(.62,.032,O.led||(O.led=luz('#ffe3b8',2.6)),0,0,0);ar.rotation.y=PI/2;ar.position.set(s*3.54,2.25,z);const es=cyl(.6,.6,.03,std('#c9d6de',.12,.85,{emissive:'#5d5560',emissiveIntensity:.5}),s*3.55,2.25,z,48);es.rotation.z=PI/2;
  e.add(es,ar,rbox(.46,.08,1.5,.03,std('#f4ece4',.12),s*3.33,1.12,z),rbox(.4,.5,1.3,.03,std('#7a4c2e',.5),s*3.36,.82,z));
  ['#c9433f','#f3d9c4','#2f7d6b','#f0a93b','#8a4fa3'].forEach((c,j)=>e.add(botella(c,s*(3.3+.05*(j%2)),1.16,z-.58+j*.13,.16+.05*(j%3))));
  const si=silla();pos(si,s*2.15,0,z,-s*.62);e.add(si);root.add(e);O.est.push({s,z,x:s*2.15,ry:-s*.62,e,si})});
 // lámparas
 O.bomb=luz('#ffcf8a',3.6);for(const[x,z]of[[-1.3,-4.6],[1.3,-3],[-1.3,-.6],[1.3,1.2]]){const l=G(cyl(.008,.008,1.3,NEG,x,4.6,z,6),lat([[.04,.2],[.1,.18],[.27,-.02],[.28,-.04],[.25,-.03],[.07,.14]],LAT,x,3.85,z),sph(.095,O.bomb,x,3.86,z));l.children.forEach(q=>q.castShadow=false);root.add(l)}
 // recepción
 O.mostr=G(rbox(1.5,1.02,.6,.06,std('#7a4c2e',.45),0,.51,0),rbox(1.62,.07,.7,.03,std('#f4ece4',.1),0,1.06,0));for(let i=0;i<9;i++)O.mostr.add(cyl(.03,.03,.86,LAT,-.64+i*.16,.5,.31,10));pos(O.mostr,2.45,0,-5.2,-.35);root.add(O.mostr);
 // plantas y banca
 const planta=(x,z,h=1)=>{const g=G(cyl(.24,.18,.42,std('#c9744f',.8),0,.21,0));for(let i=0;i<13;i++){const a=i*2.4,o=esc(sph(.1,std(i%2?'#2f7a4a':'#3f945a',.55),0,0,0,10),1,4.2*h,.35);const p=new T.Group();o.position.y=.4*h;p.add(o);p.position.y=.4;p.rotation.set(Math.cos(a)*.62,a,Math.sin(a)*.62);g.add(p)}pos(g,x,0,z);root.add(g)};planta(-3.1,-6.2,1.2);planta(3.15,-.95,.9);planta(-3.15,-2.9,.8);
 // luz volumétrica
 const vm=new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,side:2,uniforms:{k:{value:1},c:{value:new T.Color('#a9c4ff')},t:{value:0}},vertexShader:'varying vec2 u;varying vec3 w;void main(){u=uv;vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}',
 fragmentShader:'varying vec2 u;varying vec3 w;uniform float k,t;uniform vec3 c;float h(vec3 p){return fract(sin(dot(p,vec3(12.9,78.2,37.7)))*43758.5);}float n(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h(i),h(i+vec3(1,0,0)),f.x),mix(h(i+vec3(0,1,0)),h(i+vec3(1,1,0)),f.x),f.y),mix(mix(h(i+vec3(0,0,1)),h(i+vec3(1,0,1)),f.x),mix(h(i+vec3(0,1,1)),h(i+vec3(1,1,1)),f.x),f.y),f.z);}void main(){float e=smoothstep(0.,.18,u.x)*smoothstep(1.,.82,u.x);float a=e*pow(1.-u.y,1.35)*(.45+.75*n(w*1.3+vec3(0,-t*.12,t*.2)));gl_FragColor=vec4(c*a*k,1.);}'});
 O.vol=vm;O.vg=new T.Group();const haz=(x0,x1,y)=>{const g=new T.BufferGeometry(),dx=.9,L=6.2,V=[x0,y,f+.1,x1,y,f+.1,x0+dx,y-2.9,f+L,x1+dx+.3,y-2.9,f+L];g.setAttribute('position',new T.Float32BufferAttribute(V,3));g.setAttribute('uv',new T.Float32BufferAttribute([0,0,1,0,0,1,1,1],2));g.setIndex([0,1,2,1,3,2]);const m=new T.Mesh(g,vm);m.renderOrder=5;O.vg.add(m)};
 for(let i=0;i<5;i++){const y=1.5+i*.45;haz(-3.05,-1.95,y);haz(-1.8,-.7,y);haz(1.65,3.15,y);haz(-.05,.95,y)}root.add(O.vg);
 const N=170;O.polP=[];for(let i=0;i<N;i++)O.polP.push([(rnd()-.5)*6.4,rnd()*4.4+.2,-6.5+rnd()*9,rnd()*6]);const pg=new T.BufferGeometry();pg.setAttribute('position',new T.BufferAttribute(new Float32Array(N*3),3));const pc=cv(32,32),g2=pc.getContext('2d'),gr=g2.createRadialGradient(16,16,0,16,16,16);gr.addColorStop(0,'#fff');gr.addColorStop(1,'rgba(255,255,255,0)');g2.fillStyle=gr;g2.fillRect(0,0,32,32);
 O.pol=new T.Points(pg,new T.PointsMaterial({map:new T.CanvasTexture(pc),size:.045,transparent:true,opacity:.55,depthWrite:false,blending:T.AdditiveBlending,color:'#ffe9cc'}));O.pol.frustumCulled=false;root.add(O.pol);
 O.anim=t=>{const a=O.llu.geometry.attributes.position.array;O.lluP.forEach(([x,y,z,v],i)=>{const Y=((y-t*v)%8+8)%8;a.set([x,Y,z,x+.02,Y+.26,z],i*6)});O.llu.geometry.attributes.position.needsUpdate=true;const b=O.pol.geometry.attributes.position.array;O.polP.forEach(([x,y,z,f],i)=>{b[i*3]=x+Math.sin(t*.25+f)*.35;b[i*3+1]=((y-t*.06)%4.4+4.4)%4.4+.15;b[i*3+2]=z+Math.cos(t*.2+f)*.3});O.pol.geometry.attributes.position.needsUpdate=true;vm.uniforms.t.value=t};
 return O}
