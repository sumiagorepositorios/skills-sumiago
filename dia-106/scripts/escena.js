// Día 106 — Reto de pausa. Mundo de bloques en three.js + mascota en 2D con la misma perspectiva.
import * as THREE from './assets/three.module.js';
const LAND=new URLSearchParams(location.search).get('f')==='pc',W=LAND?1920:1080,H=LAND?1080:1920,FPS=30;
const TL=await (await fetch('tl.json')).json(),L={};TL.L.forEach(l=>L[l.c]=l);
const img=async s=>{const i=new Image();i.src='assets/'+s;await i.decode();return i},logo=await img('logo.png'),qr=await img('qr.png'),mas=await img('mascota.png'),mas2=await img('mascota2.png');
for(const f of['900 60px Inter','800 60px Inter','700 60px Inter'])await document.fonts.load(f);
const RED='#e10600',BLK='#17171a',cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
// cámara: horizonte en HOR, mascota de 3.2 de alto, a Z0 en el momento exacto
const Z0=9.15,HM=3.2,CH=2.13,HOR=LAND?370:770,HT=LAND?640:735,f=HT*Z0/HM,SXT=LAND?600:440,XT=(SXT-W/2)*Z0/f;
const cv=document.createElement('canvas'),R=new THREE.WebGLRenderer({canvas:cv,antialias:true,preserveDrawingBuffer:true});R.setSize(W,H,false);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;
const S=new THREE.Scene();S.background=new THREE.Color('#8fd3ff');S.fog=new THREE.Fog('#c9ebff',30,95);const cam=new THREE.PerspectiveCamera(2*Math.atan(H/2/f)*180/Math.PI,W/H,.1,200);cam.position.set(0,CH,0);cam.lookAt(0,CH,-1);cam.setViewOffset(W,H,0,H/2-HOR,W,H);
const hem=new THREE.HemisphereLight('#ffffff','#9ab77a',1.5);S.add(hem);const sun=new THREE.DirectionalLight('#fff2d8',2.6);sun.position.set(-14,24,4);sun.target.position.set(0,0,-18);sun.castShadow=true;sun.shadow.mapSize.set(3072,3072);Object.assign(sun.shadow.camera,{left:-40,right:40,top:40,bottom:-40,far:90});sun.shadow.bias=-.0006;sun.shadow.normalBias=.05;S.add(sun,sun.target);
let sd=11;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
const geo=new THREE.BoxGeometry(1,1,1),lot={};const B=(x,y,z,a,b,c,col)=>{(lot[col]=lot[col]||[]).push([x,y,z,a,b,c])};
const curva=z=>{const d=z-Z0;return XT+(d>0?.0062*d*d:-.09*d*d)};
for(let z=2;z<80;z+=1){const cx=curva(z),an=2.3;for(let x=-34;x<46;x++){const X=x+.5,d=Math.abs(X-cx);if(d>an+.4){if(z<46||x%2==0)B(X,-.5+(rnd()<.12?.06:0),-z,1,1,1,['#63b548','#6cc04f','#5aa842'][Math.floor(rnd()*3)])}else B(X,-.56,-z,1,1,1,d>an-.6?'#c9c9cf':['#efe9e2','#e6dfd7','#f4efe9'][Math.floor(rnd()*3)])}}
const arbol=(x,z,s,c)=>{B(x,1*s,-z,.7*s,2*s,.7*s,'#8a5a34');for(const[a,b,e,w]of[[0,2.6,0,2.7],[0,3.6,0,2.1],[0,4.4,0,1.2],[.9,3,.5,1.2],[-.9,3.2,-.4,1.2]])B(x+a*s,b*s,-z+e*s,w*s,1.05*s,w*s,c)};
[[-6.5,15,1.2,'#e2372f'],[-9,22,1.6,'#4da53c'],[8.5,17,1.35,'#4da53c'],[-5.5,30,1.5,'#4da53c'],[-13,33,1.9,'#e2372f'],[13,26,1.6,'#e2372f'],[20,34,2,'#4da53c'],[4,42,1.6,'#4da53c'],[-9,45,2.2,'#4da53c'],[27,44,2.4,'#e2372f'],[-20,40,2.4,'#4da53c'],[-17,24,1.8,'#e2372f'],[16,14,1.5,'#4da53c'],[-14,14,1.5,'#4da53c'],[12,50,2.4,'#e2372f'],[-26,50,3,'#e2372f']].forEach(a=>{if(Math.abs(a[0]-curva(a[1]))>3.5)arbol(...a)});
for(let i=0;i<150;i++){const z=5+rnd()*34,x=-20+rnd()*44;if(Math.abs(x-curva(z))<3)continue;const c=[RED,'#ffffff','#ffd43b'][i%3];B(x,.22,-z,.07,.45,.07,'#3f8a30');B(x,.5,-z,.24,.2,.24,c)}
[[6,12],[-4.2,12.5],[4.4,21]].forEach(([x,z])=>{if(Math.abs(x-curva(z))<2.9)return;B(x,.35,-z,1.1,.7,.9,'#9b9ba3');B(x+.6,.2,-z+.4,.6,.4,.6,'#b4b4bc')});
for(const[x,z]of[[-11,62],[0,66],[14,60],[26,66],[38,62],[-24,64],[-36,60]])for(let k=0;k<3;k++)B(x,2.5+k*2.2,-z-12,(15-k*4.4),5,6,['#7fbf6a','#8ccb77','#9ad685'][k]);
const MT={},M4=new THREE.Matrix4();for(const c in lot){const m=new THREE.InstancedMesh(geo,MT[c]=new THREE.MeshLambertMaterial({color:c}),lot[c].length);lot[c].forEach((b,i)=>{M4.makeScale(b[3],b[4],b[5]);M4.setPosition(b[0],b[1],b[2]);m.setMatrixAt(i,M4)});m.castShadow=m.receiveShadow=true;S.add(m)}
const nubes=[];for(let i=0;i<9;i++){const g=new THREE.Group();for(let k=0;k<5;k++){const b=new THREE.Mesh(geo,new THREE.MeshBasicMaterial({color:k%2?'#ffffff':'#f3faff',fog:false}));b.scale.set(3+rnd()*4,1.3+rnd()*1.4,3);b.position.set((k-2)*2.4,rnd()*1.2,0);g.add(b)}g.position.set(-46+i*12,18+rnd()*18,-72);g.x0=g.position.x;S.add(g);nubes.push(g)}
// ---------- mundos
const est3=new THREE.Group();for(let i=0;i<120;i++){const b=new THREE.Mesh(geo,new THREE.MeshBasicMaterial({color:'#fff',fog:false}));const q=.12+rnd()*.28;b.scale.set(q,q,q);b.position.set(-60+rnd()*120,6+rnd()*60,-90);est3.add(b)}S.add(est3);
const luna=new THREE.Mesh(geo,new THREE.MeshBasicMaterial({color:'#fff4cf',fog:false}));luna.scale.set(7,7,1);luna.position.set(17,26,-88);S.add(luna);
const VERDE=['#63b548','#6cc04f','#5aa842','#4da53c'],MU=[
 {sky:'#8fd3ff',fog:'#c9ebff',h:1.5,s:2.6,sc:'#fff2d8',hc:'#ffffff',nb:'#ffffff'},
 {sky:'#ff9a6b',fog:'#ffc49a',h:1.25,s:2.3,sc:'#ffb27a',hc:'#ffe0d0',nb:'#ffd9c2',m:{'#63b548':'#b9a53f','#6cc04f':'#c4ad45','#5aa842':'#ad9839','#4da53c':'#e8862e'}},
 {sky:'#0d1338',fog:'#1c2660',h:.95,s:1.1,sc:'#9fb4ff',hc:'#8fa0ff',nb:'#39447f',noche:1},
 {sky:'#bfe2f7',fog:'#eef8ff',h:1.6,s:2.0,sc:'#ffffff',hc:'#ffffff',nb:'#ffffff',m:{'#63b548':'#f1f6fb','#6cc04f':'#ffffff','#5aa842':'#e6eef6','#4da53c':'#2f8f4e','#efe9e2':'#d9c9b8','#e6dfd7':'#d1c0ae','#f4efe9':'#e0d2c3','#7fbf6a':'#dfeaf4','#8ccb77':'#eef5fb','#9ad685':'#ffffff','#e2372f':'#f5f9fd'},nieve:1}];
const CM=[0,13.0,24.4,33.2].map((x,i)=>[i?x:-9,i]);let muA=-1;const mundo=i=>{if(i===muA)return;muA=i;const m=MU[i];S.background.set(m.sky);S.fog.color.set(m.fog);hem.intensity=m.h;hem.color.set(m.hc);sun.intensity=m.s;sun.color.set(m.sc);for(const c in MT)MT[c].color.set(m.m&&m.m[c]||c);est3.visible=luna.visible=!!m.noche;nubes.forEach(n=>n.children.forEach(b=>b.material.color.set(m.nb)))};
// ---------- mascota + patineta (hoja de 1400x1560, pies en y=1400, centro x=700)
const AH=1312,SP=document.createElement('canvas');SP.width=1500;SP.height=1600;{const c=SP.getContext('2d');c.fillStyle='#26262b';c.beginPath();c.roundRect(310,1385,760,54,26);c.fill();c.fillStyle=RED;c.beginPath();c.roundRect(310,1372,760,36,18);c.fill();for(const x of[400,900]){c.fillStyle='#f4f4f6';c.beginPath();c.roundRect(x,1420,76,84,22);c.fill();c.fillStyle='#c9c9cf';c.beginPath();c.roundRect(x+20,1442,36,40,10);c.fill()}c.drawImage(mas,90,80)}
const BASE=1504,ESC=1420; // alto total en la hoja
const SIL=document.createElement('canvas');SIL.width=1500;SIL.height=1600;{const c=SIL.getContext('2d');c.drawImage(SP,0,0);c.globalCompositeOperation='source-in';c.fillStyle='#fff';c.fillRect(0,0,1500,1600)}
const contorno=(col,g0)=>{const o=document.createElement('canvas');o.width=1500;o.height=1600;const c=o.getContext('2d');for(let i=0;i<40;i++){const a=i/40*6.2832;c.drawImage(SIL,Math.cos(a)*g0,Math.sin(a)*g0)}c.globalCompositeOperation='destination-out';c.drawImage(SIL,0,0);c.globalCompositeOperation='source-in';c.fillStyle=col;c.fillRect(0,0,1500,1600);return o};
const SP2=document.createElement('canvas');SP2.width=1500;SP2.height=1600;{const c=SP2.getContext('2d');c.drawImage(SP,0,1365,1500,235,0,1365,1500,235);c.drawImage(mas2,90,80)}
const C1=contorno(RED,17),C0=contorno('#fff',26),CW=contorno('#fff',30);
const O=document.getElementById('o');O.width=W;O.height=H;const g=O.getContext('2d');
const rr=(x,y,a,b,r)=>{g.beginPath();g.roundRect(x,y,a,b,r)},F=c=>{g.fillStyle=c;g.fill()};const sh=(b,y,a)=>{g.shadowColor=`rgba(0,0,0,${a})`;g.shadowBlur=b;g.shadowOffsetY=y},ns=()=>{g.shadowColor='transparent'};
const tx=(s,x,y,n,c,al='center',we=900)=>{g.font=`${we} ${n}px Inter`;g.fillStyle=c;g.textAlign=al;g.textBaseline='alphabetic';g.fillText(s,x,y)};
const txb=(s,x,y,n,c,bd='#111',gr=.2,al='center')=>{g.font=`900 ${n}px Inter`;g.textAlign=al;g.textBaseline='alphabetic';g.lineJoin='round';g.strokeStyle=bd;g.lineWidth=n*gr;g.strokeText(s,x,y);g.fillStyle=c;g.fillText(s,x,y)};
const pon=(h,sx,fy,hp,rot=0,sq=1,a=1)=>{const k=hp/ESC;g.save();g.globalAlpha*=a;g.translate(sx,fy);if(rot){g.translate(0,-hp/2);g.rotate(rot);g.translate(0,hp/2)}g.scale(k*(2-sq)**.6,k*sq);g.drawImage(h,-690,-BASE);g.restore()};
const FT=HOR+f*CH/Z0;
// ---------- pasadas: cuadro exacto, herramienta y trayectoria (n = cuadros respecto al exacto)
const ICO={
 portada(){rr(-44,-74,88,148,18);F(BLK);rr(-36,-62,72,120,8);F('#fff');g.beginPath();g.arc(0,-34,17,0,7);F(RED);for(let i=0;i<3;i++){rr(-26,-6+i*21,52,14,7);F(i?'#c9c9cf':RED)}},
 market(){g.strokeStyle=BLK;g.lineWidth=11;g.beginPath();g.arc(0,-34,28,Math.PI,0);g.stroke();g.beginPath();g.moveTo(-58,-34);g.lineTo(58,-34);g.lineTo(68,66);g.lineTo(-68,66);g.closePath();F(RED);tx('$',0,42,68,'#fff')},
 cv(){rr(-54,-72,108,144,14);F('#fff');rr(-54,-72,108,144,14);g.strokeStyle=BLK;g.lineWidth=9;g.stroke();g.beginPath();g.arc(0,-28,18,0,7);F(RED);g.beginPath();g.ellipse(0,18,32,20,0,Math.PI,0);F(RED);rr(-32,32,64,10,5);F('#c9c9cf');rr(-32,50,44,10,5);F('#c9c9cf')},
 crm(){for(let i=0;i<3;i++){rr(-72+i*50,-66,44,132,10);F(['#17171a','#e10600','#c9c9cf'][i]);for(let k=0;k<3-i;k++){rr(-66+i*50,-58+k*38,32,30,6);F('#fff')}}},
 clas(){g.beginPath();g.arc(-12,-12,44,0,7);g.strokeStyle=BLK;g.lineWidth=15;g.stroke();g.beginPath();g.moveTo(22,22);g.lineTo(60,60);g.lineCap='round';g.strokeStyle=RED;g.lineWidth=22;g.stroke();g.lineCap='butt'},
 funnel(){g.beginPath();g.moveTo(-70,-62);g.lineTo(70,-62);g.lineTo(20,6);g.lineTo(20,52);g.lineTo(-20,72);g.lineTo(-20,6);g.closePath();F(RED);rr(-74,-74,148,24,12);F(BLK)}};
const HE=[['portada','Portada de negocio','Todo tu negocio en un solo enlace'],['market','Marketplace','Publica y vende tus productos'],['funnel','Funnels','Páginas que captan clientes por ti'],['cv','Empléate Ya','Publica tu hoja de vida'],['crm','Mis Prospectos','Organiza a todos tus contactos'],['clas','Clasificados','Encuentra productos y servicios']];
// trayectorias: n = cuadros respecto al exacto
const TR8=[
 n=>{const z=Z0-n*.82;return z<1.2||z>62?null:{x:curva(z),y:0,z,r:Math.sin(n*.25)*.02*(Math.abs(n)>1)}},
 n=>Math.abs(n)>30?null:{x:XT-n*.36,y:.0042*n*n+Math.abs(n)*.03,z:Z0,r:n*.21},
 n=>n<-26||n>34?null:n<=0?{x:XT,y:-n*.46,z:Z0,r:0}:{x:XT+n*.02,y:Math.max(0,(n-5))*.5,z:Z0,r:0,q:n<6?1-.34*Math.sin(Math.PI*n/6):1.06},
 n=>{const z=Z0+n*.6;return z<1.3||z>60?null:{x:z<Z0?XT-(Z0-z)*.17:curva(z),y:0,z,r:0}},
 n=>Math.abs(n)>34?null:{x:XT+n*.34,y:Math.abs(n)*.05,z:Z0,r:-n*.1963},
 n=>{const z=Z0-n*.6;return z<1.2||z>50?null:{x:curva(z),y:Math.abs(Math.sin(n*Math.PI/11))*1.5,z,r:0}},
 n=>n<-9||n>26?null:{x:XT,y:n*.42,z:Z0,r:0,pozo:1},
 n=>{const z=Z0-n*(n<0?1.0:.8);return z<1.2||z>52?null:{x:n<0?XT+n*.12:curva(z),y:n<0?-n*.34:0,z,r:n<0?n*.2856:0}}];
// [segundo exacto, herramienta (-1 = trampa), trayectoria]
const PA=[[2.9,0,0],[6.8,1,1],[12.3,2,2],[17.3,-1,4],[22.2,3,3],[26.9,4,4],[30.1,5,6],[36.4,0,5],[41.4,-1,1],[46.2,1,7],[48.7,2,0]],T0=PA.map(p=>Math.round(p[0]*FPS)),TRA=PA.map(p=>TR8[p[2]]);
const est=document.createElement('canvas');est.width=W;est.height=H;
const K=[];TL.L.forEach(l=>{let a=[],n=0;const fl=()=>{if(a.length)K.push({w:a,a:a[0][1]-.06});a=[];n=0};l.w.forEach((x,i)=>{a.push(x);n+=x[0].length+1;if(i===l.w.length-1||/[.!?,]$/.test(x[0])&&n>9||n>(LAND?34:17)&&l.w.length-1-i>0)fl()});fl()});K.forEach((s,i)=>s.b=Math.min(K[i+1]?K[i+1].a:TL.dur,s.w[s.w.length-1][2]+.45));
function sub(t){const s=K.find(s=>t>=s.a&&t<s.b);if(!s)return;const fs=LAND?58:66,sp=fs*.26;g.font=`900 ${fs}px Inter`;const ms=s.w.map(x=>g.measureText(x[0]).width),tw=ms.reduce((a,b)=>a+b+sp,-sp),y=LAND?1000:1500,ek=Math.min(1,(LAND?1500:980)/tw);g.save();g.translate(W/2,y);g.scale(ek,ek);g.translate(-W/2,-y);let ac=-1;s.w.forEach((x,i)=>{if(t>=x[1]-.04)ac=i});let x=W/2-tw/2;s.w.forEach((z,i)=>{if(i===ac){rr(x-14,y-fs*.92,ms[i]+28,fs*1.24,16);F(RED)}txb(z[0],x,y,fs,'#fff','#111',i===ac?0.001:.2,'left');x+=ms[i]+sp});g.restore()}
function titulo(){const cx=LAND?1390:540,y=LAND?250:215,n=LAND?76:84;txb('¿Puedes pausar',cx,y,n,'#fff');g.save();g.translate(cx,y+n*1.12);g.rotate(-.025);sh(20,8,.4);g.font=`900 ${n*1.12}px Inter`;const tw=g.measureText('JUSTO A TIEMPO?').width;rr(-tw/2-34,-n*.78,tw+68,n*1.5,24);F(RED);ns();tx('JUSTO A TIEMPO?',0,n*.35,n*1.12,'#fff');g.restore();const y2=y+n*2.35;g.font=`800 ${n*.5}px Inter`;const t2='Hay 6 herramientas escondidas',tw2=g.measureText(t2).width;rr(cx-tw2/2-28,y2-n*.52,tw2+56,n*.8,n*.4);F('rgba(17,17,20,.82)');tx(t2,cx,y2,n*.5,'#fff','center',800)}
function ganaste(i,j){g.fillStyle='rgba(255,255,255,.2)';g.fillRect(0,0,W,H);const cx0=SXT,cy0=FT-HT*.52;g.save();g.translate(cx0,cy0);for(let k=0;k<18;k++){g.rotate(Math.PI/9);g.beginPath();g.moveTo(0,0);g.lineTo(-90,-1700);g.lineTo(90,-1700);F('rgba(255,255,255,.30)')}g.restore()}
function tarjeta(i){const[ic,no,de]=HE[i],cx=LAND?1390:540,y=LAND?250:200,n=LAND?100:118;g.save();g.translate(cx,y);g.rotate(-.03);txb('¡LO LOGRASTE!',0,0,n,'#ffd43b','#111',.2);g.restore();
 const bw=LAND?880:980,bh=LAND?560:500,bx=cx-bw/2,by=LAND?330:1300;sh(50,20,.45);rr(bx,by,bw,bh,44);F('#fff');ns();rr(bx,by,bw,bh,44);g.strokeStyle=RED;g.lineWidth=10;g.stroke();
 rr(cx-190,by-32,380,64,32);F(BLK);tx('HERRAMIENTA '+(i+1)+' DE 6',cx,by+11,30,'#fff');
 const ic_y=by+(LAND?140:125);rr(bx+40,ic_y-80,170,170,34);F('#f3e5e4');g.save();g.translate(bx+125,ic_y+5);ICO[ic]();g.restore();let fs=LAND?62:72;g.font=`900 ${fs}px Inter`;fs=Math.min(fs,fs*(bw-290)/g.measureText(no).width);tx(no,bx+240,ic_y+4,fs,RED,'left');let f2=36;g.font=`700 ${f2}px Inter`;f2=Math.min(f2,f2*(bw-280)/g.measureText(de).width);tx(de,bx+240,ic_y+62,f2,BLK,'left',700);
 const y3=by+(LAND?285:250);rr(bx+40,y3,bw-80,100,26);F('#f3f3f6');tx('1',bx+84,y3+67,50,RED);tx('Captura y envíala al privado',bx+118,y3+64,LAND?40:44,BLK,'left',800);rr(bx+40,y3+(LAND?120:114),bw-80,104,26);F(RED);tx('2',bx+84,y3+(LAND?120:114)+69,50,'#fff');tx('Comenta la palabra SUMIAGO',bx+118,y3+(LAND?120:114)+66,LAND?40:44,'#fff','left',800);
 pastilla('Primeros 5: te enseño cómo ganar',cx,LAND?965:345,LAND?40:44)}
function regaloIc(x,y,s){g.save();g.translate(x,y);g.scale(s,s);rr(-34,-14,68,50,8);F(RED);rr(-40,-30,80,24,7);F('#b80500');g.fillStyle='#fff';g.fillRect(-7,-30,14,66);for(const q of[-1,1]){g.beginPath();g.ellipse(q*14,-39,15,9,q*-.5,0,7);g.strokeStyle='#fff';g.lineWidth=7;g.stroke();g.strokeStyle=RED;g.lineWidth=3;g.stroke()}g.restore()}
function pastilla(s,cx,cy,n,k=1){if(k<=0)return;g.save();g.translate(cx,cy);g.scale(k,k);g.font=`900 ${n}px Inter`;const tw=g.measureText(s).width,bw=tw+n*3.1;sh(30,10,.35);rr(-bw/2,-n*.95,bw,n*1.9,n*.95);F('#ffd43b');ns();regaloIc(-bw/2+n*1.15,n*.06,n/56);tx(s,-bw/2+n*2.2,n*.36,n,BLK,'left');g.restore()}
const bk=(a,b,x)=>{x=cl((x-a)/(b-a));const c=1.9;return x<=0?0:1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)},tRg=L.regalo.w[2][1]+.2,tGr=L.gratis.w[2][1],tGf=L.gratis.b+.5;
window.frame=t=>{const N=Math.min(Math.round(TL.dur*FPS)-1,Math.round(t*FPS));t=N/FPS;nubes.forEach((c,i)=>c.position.x=c.x0+Math.sin(N/(TL.dur*FPS)*6.2832+i)*1.6);let mi=0;CM.forEach(([a,i])=>{if(t>=a)mi=i});mundo(mi);R.render(S,cam);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;ns();g.drawImage(cv,0,0);
 let win=-1,cerca=99,est=null;T0.forEach((T,i)=>{let n=N-T;if(n===0||n===1){if(PA[i][1]>=0)win=i;n=0}else if(n>1)n-=1;const p=TRA[i](n);if(p&&(!est||Math.abs(n)<Math.abs(est.n)))est={...p,n,i}});
 const dib=e=>{const sp=PA[e.i][1]<0?SP2:SP;const h=f*HM/e.z,sx=W/2+f*e.x/e.z,gy=HOR+f*CH/e.z,fy=gy-f*e.y/e.z;const q=1/(1+Math.max(0,e.y)*.35);g.save();g.translate(sx,gy-h*.015);g.scale(1,.2);const r=h*.36*q;const k=g.createRadialGradient(0,0,r*.2,0,0,r);k.addColorStop(0,`rgba(10,20,10,${.5*q})`);k.addColorStop(1,'rgba(10,20,10,0)');g.fillStyle=k;g.fillRect(-r,-r,2*r,2*r);g.restore();
  if(e.pozo){const a=cl((12-Math.abs(e.n))/6);g.save();g.globalAlpha=a;g.translate(sx,gy-6);g.scale(1,.2);g.beginPath();g.arc(0,0,h*.42,0,7);F('#1a1216');g.beginPath();g.arc(0,0,h*.42,0,7);g.strokeStyle='#8a5a34';g.lineWidth=16;g.stroke();g.restore();g.save();if(e.n<0){g.beginPath();g.rect(0,0,W,gy+4);g.clip()}}if(e.n&&Math.abs(e.n)<26&&PA[e.i][2]!==0){/* estela */const p=TRA[e.i](e.n-1);if(p&&e.n!==1)pon(sp,W/2+f*p.x/p.z,HOR+f*CH/p.z-f*p.y/p.z,f*HM/p.z,p.r,p.q||1,.28)}pon(sp,sx,fy,h,e.r,e.q||1);if(e.pozo)g.restore()};
 if(win>=0)ganaste(win);
 if(MU[mi].nieve)for(let i=0;i<90;i++){const q=(i*.618)%1,v=.12+((i*.37)%1)*.16,y=((i*.271)%1+t*v)%1;g.beginPath();g.arc((q*W+Math.sin(t*1.3+i)*26+W)%W,y*H,3+((i*.53)%1)*8,0,7);F('rgba(255,255,255,.9)')}
 for(const[a]of CM){const u=t-a;if(a>0&&u>-.3&&u<.34){const nb=LAND?16:9,bw=W/nb;for(let i=0;i<nb;i++){const dl=((i*5)%nb)/nb*.1,k1=ss(-.3+dl,-.06+dl,u),k2=ss(.02+dl,.24+dl,u);g.fillStyle=i%2?RED:'#b80500';g.fillRect(i*bw-1,k2*H,bw+2,Math.max(0,(k1-k2)*H))}}}
if(win<0){pon(C0,SXT,FT,HT,0,1,.9);pon(C1,SXT,FT,HT)}
 if(est)dib(est);
 if(win<0){pon(C1,SXT,FT,HT,0,1,.95)}else{pon(CW,SXT,FT,HT);pon(contornoV,SXT,FT,HT)}
 if(window.SINSUB)return O.toDataURL('image/jpeg',.95);
 if(win>=0)tarjeta(PA[win][1]);else{titulo();sub(t);{const cx=LAND?1390:540,cy=LAND?512:1650,n=LAND?44:52;if(t>tRg&&t<tGr)pastilla('Regalo para los primeros 5',cx,cy,n,bk(tRg,tRg+.45,t)*(1+.03*Math.sin(t*6)));else if(t>=tGr&&t<tGf)pastilla('Registro totalmente gratis',cx,cy,n,bk(tGr,tGr+.4,t));else if(t>=tGf)pastilla('Regalo para los primeros 5',cx,cy,n,bk(tGf,tGf+.4,t))}if(est){const d=Math.abs(est.n);if(PA[est.i][1]<0&&d<=9){g.save();g.translate(LAND?1390:540,LAND?690:FT-HT*.36);g.rotate(-.06);txb('¡Era trampa!',0,0,LAND?110:124,'#ffd43b');txb('Esa no es la silueta',0,70,50,'#fff');g.restore()}else if(d>=1&&d<=6){const c=d<=2;g.save();g.translate(LAND?1390:SXT+190,LAND?690:FT-HT*.36);g.rotate(-.08);txb(c?'¡CASI!':'¡Cerquita!',0,0,c?130:96,c?'#ffd43b':'#fff');txb(c?(est.n<0?'Te faltó ':'Te pasaste ')+d+(d>1?' cuadros':' cuadro'):'Inténtalo otra vez',0,c?68:60,LAND?50:46,'#fff');g.restore()}}}
 return O.toDataURL('image/jpeg',.95)};
const contornoV=contorno('#ffd43b',17);
window.planos=T0.map(x=>x/FPS-.6);window.listo=1;
