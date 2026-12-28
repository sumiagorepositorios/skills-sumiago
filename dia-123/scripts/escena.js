// Día 123 — Un terreno, tres hogares. Una escena por frase de guion.json
import {T,m,box,rbox,cyl,sph,G,pos,cv,rr,Tex,plane,apto,terreno,finca,granja,phoneB,car,coin} from './props.js';
import {cap,per,pose} from './per.js';
import {fus,hull,suelo,at as P_,motas,rejilla,ven,pta,maceta,arbol,local2,casita,barrio,vaca,vPose,moto,articulos,rn} from './mundo.js';
import {Z as MZ,Y2,NS,baja,alta,techo,MB,MA,PT,escalones,barandaE,cochera,porche,jardinF,patio,casona,mb,sofa,mata,mu,mesa} from './casa.js';
const PC=window.FMT==='pc',W=PC?1920:1080,H=PC?1080:1920,TL=window.TLD,D=TL.dur,L=Object.fromEntries(TL.L.map(l=>[l.c,l]));
const nm=s=>s.toLowerCase().replace(/[^\p{L}\d]/gu,''),A=c=>L[c].a,Z=c=>L[c].b,w=(c,q,n=0)=>{const r=L[c].w.filter(x=>nm(x[0])===nm(q));if(!r[n])throw Error('palabra '+c+' '+q);return r[n][1]};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lp=(a,b,k)=>a+(b-a)*k,pr=(t,a,d=.5)=>cl((t-a)/d),sm=x=>{x=cl(x);return x*x*(3-2*x)},ea=(t,a,d=.5)=>sm(pr(t,a,d)),bk=x=>x<=0?0:x>=1?1:1+2.7*(x-1)**3+1.7*(x-1)**2,pop=(t,a,d=.45)=>bk(pr(t,a,d)),sn=Math.sin,cs=Math.cos,PI=Math.PI,RED='#e5322d';
const gl=document.createElement('canvas'),R=new T.WebGLRenderer({canvas:gl,antialias:true,alpha:true,preserveDrawingBuffer:true});R.setSize(W,H,false);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.NoToneMapping;
const S=new T.Scene(),cam=new T.PerspectiveCamera(30,W/H,.5,260);const hemi=new T.HemisphereLight('#f7f9ff','#c2aa9c',2.0);S.add(hemi);S.fog=new T.Fog('#bfe3f2',85,190);
const sun=new T.DirectionalLight('#ffeccb',2.3);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);{const c=sun.shadow.camera;c.left=-24;c.right=24;c.bottom=-22;c.top=24;c.near=1;c.far=100;c.updateProjectionMatrix()}sun.shadow.bias=-.0008;sun.shadow.normalBias=.06;sun.position.set(-19,36,24);S.add(sun);
const rel=new T.DirectionalLight('#dfe9ff',.55);rel.position.set(14,18,-26);S.add(rel);const vela=new T.PointLight('#ffb14a',0,14,1.2);S.add(vela);
const LOT=new T.Group(),INT=new T.Group(),SHOW=new T.Group();S.add(LOT,INT,SHOW);const add=(g,o)=>{g.add(o);return o};
const vis=(o,b,s)=>{o.visible=!!b;if(s!==undefined&&b)o.scale.setScalar(Math.max(.001,s))};
const crece=(o,k)=>{o.visible=k>.002;if(o.visible)o.scale.set(1,Math.max(.002,k),1)};
// ================= LOTE =================
add(LOT,barrio());const MUF=add(LOT,fus(G(box(10.5,2.3,.22,'#b0664c',0,1.15,-7.62),box(10.7,.12,.32,'#d6cfc4',0,2.34,-7.62)))); // muro del fondo: se quita cuando la cámara mira desde atrás
add(LOT,P_(suelo(10.1,20,30,'#c99c6b',['#a97f52','#dab283','#b98e5d'],motas(700,['#8f6a45','#d9b98f','#9c9c94'],.09)),0,.03,2.5));
const fr=[['#5b9df0',0,5],['#ffb52e',5,15],['#5fc46a',15,20]].map(([c,a,b])=>{const o=suelo(10,b-a,20,c,['#ffffff',c,'#00000022']);o.geometry.translate(5,0,0);o.position.set(-5,.055,MZ((a+b)/2));return add(LOT,o)});
const lin=[5,15].map(d=>{const g=G(box(10,.05,.16,'#fff',5,0,0));g.position.set(-5,.09,MZ(d));return add(LOT,g)});
const C1=add(LOT,casona());C1.position.set(0,0,5.6);
const GF=add(LOT,G(baja())),UF=add(LOT,G(alta())),RF=add(LOT,G(techo()));
for(const k in MB)MB[k].forEach(o=>GF.add(o));for(const k in MA)MA[k].forEach(o=>UF.add(o));
const ESC=escalones();ESC.forEach(o=>add(LOT,o));const BAR=add(LOT,barandaE()),AQUI=add(LOT,G(box(1.15,.06,4.9,'#ff3b30',-4.42,.1,10)));
const COC=add(LOT,cochera()),POR=add(LOT,porche()),JAR=add(LOT,jardinF()),PAT=add(LOT,patio());for(const k in PT)PT[k].forEach(o=>add(LOT,o));
const auto=c=>{const q=car();q.traverse(o=>{if(o.isMesh&&o.material===m('#e10600'))o.material=m(c)});return add(LOT,hull(q,.03))};
const AUTO=auto('#e5322d'),autoB=auto('#f7f7f4'),autoC=auto('#4f7fd6');
// cuartos resaltados y rayos de luz
const tr=(c,o)=>new T.MeshBasicMaterial({color:c,transparent:true,opacity:o,depthWrite:false,depthTest:false});
const zon=(par,c,x,y,z,sx,sy,sz)=>{const o=new T.Mesh(new T.BoxGeometry(sx,sy,sz),tr(c,.5));o.position.set(x,y,z);o.add(new T.LineSegments(new T.EdgesGeometry(o.geometry),new T.LineBasicMaterial({color:'#fff',depthTest:false,transparent:true})));return add(par,o)};
const ZU=[-1,1].map(s=>zon(UF,'#ff4d8d',s*2.5,1.15,-1.05,4.7,2.2,2.7)),ZB=[zon(GF,'#2f7bff',-2.5,1.2,-1.2,4.5,2.3,2.3),zon(GF,'#2f7bff',3,1.2,0,3.8,2.3,4.7)];
const RAY=[];for(const s of[-1,1])for(const f of[1,-1]){const w0=.85,z0=f>0?6.2:-2.42,q=new T.BufferGeometry(),x=s*(f>0?3.3:2.8),a=[x-w0,2,z0],b=[x+w0,2,z0],c=[x+w0,.95,z0],d=[x-w0,.95,z0],o=v=>[v[0],.09,z0-f*(1.4+(v[1]-.95)*1.5)],F=[a,b,o(b),a,o(b),o(a),d,a,o(a),d,o(a),o(d),b,c,o(c),b,o(c),o(b),o(a),o(b),o(c),o(a),o(c),o(d)];q.setAttribute('position',new T.BufferAttribute(new Float32Array(F.flat()),3));RAY.push(add(UF,new T.Mesh(q,new T.MeshBasicMaterial({color:'#fff19a',transparent:true,opacity:.5,side:2,depthWrite:false,depthTest:false}))))}
const V=vaca();S.add(V);
// toalla, turbante y patito para la escena de la sala
const TOA=G(rbox(1.62,.95,1.35,.3,'#ff8fb8',0,1.12,-.12),box(1.66,.1,1.38,'#fff',0,.75,-.12));hull(TOA,.026);V.userData.cu.add(TOA);
const TUR=G(sph(.42,'#ff8fb8',0,.5,-.05),sph(.27,'#ffb3cf',.05,.92,-.02),sph(.14,'#ff8fb8',.12,1.17,0));hull(TUR,.026);V.userData.cb.add(TUR);
const PATO=G(sph(.2,'#ffcf3a',0,.16,0),sph(.14,'#ffcf3a',0,.4,.12),box(.12,.05,.12,'#ff8a00',0,.38,.28),sph(.025,'#1b1420',.06,.45,.23),sph(.025,'#1b1420',-.06,.45,.23));PATO.position.set(0,1.62,-.35);hull(PATO,.02);V.userData.cu.add(PATO);
const BETO=per({ropa:'#17a86b',est:4,pelo:'#2a1a12',piel:'#c98f68',cel:0});hull(BETO,.024);S.add(BETO);
const V2=vaca();V2.traverse(o=>{if(o.isMesh&&!o.userData.nh&&o.material===m('#e5322d'))o.material=m('#2f7bff')});S.add(V2); // segunda inquilina
const mon=[];for(let i=0;i<14;i++){const c=coin();c.rotation.x=PI/2;mon.push(add(LOT,G(c)))}
const cor=(()=>{const s=new T.Shape();s.moveTo(0,-.9);s.bezierCurveTo(-1.5,.1,-.9,1.1,0,.4);s.bezierCurveTo(.9,1.1,1.5,.1,0,-.9);return new T.ExtrudeGeometry(s,{depth:.3,bevelSize:.1,bevelThickness:.1,bevelSegments:3})})();const cors=[];for(let i=0;i<18;i++){const o=G(new T.Mesh(cor,m(['#ff2e55','#ff6f91','#ffcf3a'][i%3],'#40000e')));cors.push(add(LOT,o))}
// ================= SALA (la inquilina en toalla) =================
add(INT,fus(G(box(26,.2,20,'#de9550',0,-.1,6.5),box(26,16,.2,'#4fc3b0',0,8,-3),...[...Array(13)].map((_,i)=>box(.05,.02,20,'#c27c3c',-9+i*1.5,.01,6.5)),box(3.2,2,.1,'#fff',0,7.2,-2.86),box(2.9,1.7,.12,'#ff8a5c',0,7.2,-2.86),sph(.45,'#ffe28a',.5,7.4,-2.82),cyl(.03,.03,6,'#444',-3.6,11,0),cyl(.35,.9,.7,'#ffcf4a',-3.6,8,0),box(26,.35,.14,'#fff',0,.17,-2.86),rbox(6.4,.05,3,.02,'#ff6f61',0,.03,.7),
 box(1.5,3.1,.14,'#8a3f22',-4.1,1.55,-2.87),box(1.8,3.3,.1,'#fff',-4.1,1.65,-2.9),sph(.09,'#ffcf4a',-3.6,1.5,-2.75),box(1.5,3.1,.14,'#8a3f22',4.1,1.55,-2.87),box(1.8,3.3,.1,'#fff',4.1,1.65,-2.9),sph(.09,'#ffcf4a',4.6,1.5,-2.75),
 box(1.5,1.1,.1,'#fff',-1.2,4,-2.86),box(1.3,.9,.12,'#ffcf4a',-1.2,4,-2.86),box(1,1.4,.1,'#fff',1.3,4,-2.86),box(.8,1.2,.12,'#e5548a',1.3,4,-2.86),pos(maceta(0,0,0,1.6),2.55,0,-2.1),cyl(.05,.05,2.9,'#444',-2.6,1.45,-2),cyl(.3,.55,.6,'#ffe28a',-2.6,3,-2))));
const SOF=(()=>{const g=sofa(3.4,'#7a5cf0','#ffcf4a');g.scale.setScalar(1.25);g.position.set(0,0,-1.3);return add(INT,fus(g))})();
const PALO=(()=>{const g=G(cyl(.26,.19,.5,'#e5322d',0,.25));for(let i=0;i<9;i++)g.add(sph(.1,i%2?'#fff3c4':'#ffe28a',cs(i*2.4)*.15,.52+(i%3)*.05,sn(i*2.4)*.15));hull(g,.02);return add(INT,g)})();
// ================= VITRINA (venta) =================
const piso=new T.Mesh(new T.CircleGeometry(60,48),new T.ShadowMaterial({opacity:.22}));piso.rotation.x=-PI/2;piso.receiveShadow=true;SHOW.add(piso);
const tarima=add(SHOW,fus(G(cyl(6.2,6.5,.7,'#ffffff',0,.35,0,48),cyl(6.25,6.25,.16,RED,0,.6,0,48))));
const casaBonita=()=>{const g=G(local2());g.children[0].position.y=0;return g};
const TH=G(...[0,1,2].map(i=>{const o=casita(['#ec938d','#f7dc92','#93cfb2'][i],['#1f7f86','#b03a34','#6b4326'][i]);o.position.set(-4+i*4,0,0);return o}));TH.scale.setScalar(.78);
const CS=(()=>{const g=G(box(6.4,2.9,5,'#ffd58f',0,1.45),box(6.46,.5,5.06,'#c9744a',0,.25),pta(1.2,2.2,0,0,2.5,RED),ven(1.4,1.2,-2,1.6,2.5),ven(1.4,1.2,2,1.6,2.5),ven(1.2,1.1,3.2,1.6,0,PI/2),box(2,.14,1.2,'#fff',0,2.55,3),maceta(-1,0,3),maceta(1,0,3));const s=new T.Shape([new T.Vector2(-3.7,0),new T.Vector2(3.7,0),new T.Vector2(0,2.1)]);const o=new T.Mesh(new T.ExtrudeGeometry(s,{depth:5.8,bevelEnabled:false}),m('#d3502c'));o.position.set(0,2.9,-2.9);g.add(o,box(.7,1.5,.7,'#b5573f',1.7,4.6,-.8));return fus(g)})();
const parc=(()=>{const g=G(box(9,.3,8,'#79b860',0,0),box(4.2,.34,8.02,'#a9784c',-2.3,.02));for(let i=0;i<5;i++)for(let j=0;j<8;j++)g.add(sph(.24,j%2?'#52b562':'#3d9950',-4+i*.85,.35,-3.4+j*.95));g.add(arbol(2,-2.2,.95),arbol(3.4,1.4,.75));for(let i=0;i<=8;i++)g.add(box(.12,.8,.12,'#fff',-4.4+i*1.1,.5,3.9));g.add(box(8.9,.1,.07,'#fff',0,.75,3.9),box(8.9,.1,.07,'#fff',0,.45,3.9));return fus(g)})();
const ITEM=[['casa',CS,1,'TU CASA','#ffe28a','#ff9b3d'],['apartamento',fus(apto()),.92,'APARTAMENTO','#c9e6ff','#3f8ff0'],['terreno',fus(terreno()),1,'TERRENO','#ffe7c2','#e08a45'],['finca',fus(finca()),1,'FINCA','#d8ffc9','#36a853'],['parcela',parc,1,'PARCELA','#fff0a6','#7fb52b'],['townhouse',TH,1,'TOWNHOUSE','#ffd3e4','#ec5b8f'],['moto',moto(),2.3,'MOTO','#d6fbff','#17a9c0'],['carro',hull(car(),.03),1.75,'CARRO','#ffe0d6','#ff6a4a'],['artículos',articulos(),1.75,'ARTÍCULOS','#e6dcff','#7a5cf0']].map(([k,o,s,n,c1,c2])=>{const g=G(o);g.position.y=.7;add(SHOW,g);return{k,o:g,s,n,c1,c2,a:k==='casa'?w('venta','vender')-.02:w('venta',k)-.12}});
let logo;
const X9=(g,s,x,y,sz,c,al='center',f='Poppins',we=700)=>{g.font=`${we} ${sz}px ${f}`;g.textAlign=al;g.textBaseline='middle';g.fillStyle=c;g.fillText(s,x,y)};
const mini=[];
const tel=add(SHOW,phoneB((g,a,b,s)=>{g.fillStyle='#fff';g.fillRect(0,0,a,b);
 if(s.p==='pf'){rr(g,0,0,a,230,0,RED);g.fillStyle='#fff';g.beginPath();g.arc(a/2,230,104,0,7);g.fill();g.lineWidth=8;g.strokeStyle=RED;g.stroke();g.drawImage(logo,a/2-88,230-29,176,58);X9(g,'Sumiago',a/2,376,50,'#1b1420');X9(g,'@sumiagolatam',a/2,424,30,'#7a7f8e','center','Poppins',500);X9(g,'Red social de negocios',a/2,474,30,'#1b1420','center','Poppins',500);
  const y=520,e=s.on?8:0;rr(g,40+e,y+e,a-80-2*e,104-2*e,30,s.on?'#b81f1b':RED);X9(g,'sumiago.com',a/2,y+54,46,'#fff');for(let i=0;i<6;i++){const x=20+(i%3)*170,yy=670+(i/3|0)*200;g.save();g.beginPath();g.roundRect(x,yy,160,190,16);g.clip();g.fillStyle=ITEM[i].c2;g.fillRect(x,yy,160,190);if(mini[i])g.drawImage(mini[i],x-15,yy,190,190);g.restore()}}
 if(s.p==='dr'){rr(g,0,0,a,120,0,RED);X9(g,'Publica tu anuncio',a/2,64,42,'#fff');g.save();g.beginPath();g.roundRect(28,150,a-56,300,26);g.clip();g.fillStyle='#ffcf6e';g.fillRect(28,150,a-56,300);if(mini[0])g.drawImage(mini[0],a/2-170,140,340,340);g.restore();X9(g,'Casa en venta',34,500,42,'#1b1420','left');rr(g,24,560,a-48,220,30,s.on?'#e2fbe9':'#f1f3f8');g.lineWidth=6;g.strokeStyle=s.on?'#17a86b':'#c4c9d6';g.beginPath();g.roundRect(24,560,a-48,220,30);g.stroke();X9(g,'Dropshipping',50,622,46,s.on?'#14532d':'#1b1420','left');X9(g,'Que otros te ayuden',50,690,31,'#4a5160','left','Poppins',500);X9(g,'a vender',50,732,31,'#4a5160','left','Poppins',500);rr(g,a-160,592,112,60,30,s.on?'#17a86b':'#b9bfcd');g.fillStyle='#fff';g.beginPath();g.arc(s.on?a-78:a-130,622,24,0,7);g.fill();rr(g,50,860,a-100,110,55,RED);X9(g,'Publicar',a/2,917,46,'#fff')}
 if(s.p==='co'){rr(g,0,0,a,b,0,'#eaf4ff');rr(g,0,0,a,120,0,RED);X9(g,s.on?'Marketplace':'Compartir con…',a/2,64,46,'#fff');
  if(!s.on)for(let i=0;i<5;i++){const y=150+i*118,ok=i<s.n;rr(g,24,y,a-48,102,26,ok?'#dcfbe6':'#fff');g.fillStyle=COL[i];g.beginPath();g.arc(82,y+51,36,0,7);g.fill();X9(g,['A','L','C','M','J'][i],82,y+54,40,'#fff');X9(g,['Ana','Luis','Carla','Mateo','Julia'][i],140,y+54,40,'#1b1420','left');g.lineWidth=6;g.strokeStyle=ok?'#17a86b':'#b9bfcd';g.fillStyle=ok?'#17a86b':'#fff';g.beginPath();g.arc(a-72,y+51,28,0,7);g.fill();g.stroke();if(ok){g.strokeStyle='#fff';g.lineWidth=9;g.beginPath();g.moveTo(a-86,y+52);g.lineTo(a-76,y+63);g.lineTo(a-57,y+38);g.stroke()}}
  else{g.save();g.beginPath();g.roundRect(28,150,a-56,360,28);g.clip();g.fillStyle='#ffcf6e';g.fillRect(28,150,a-56,360);if(mini[0])g.drawImage(mini[0],a/2-200,130,400,400);g.restore();X9(g,'Tu primera',a/2,570,44,'#1b1420');X9(g,'publicación',a/2,622,44,'#1b1420');rr(g,40,670,a-80,120,60,'#17a86b');X9(g,'GRATIS',a/2,736,74,'#fff','center','AB',400)}}
 if(s.p==='vi'){const o=s.n*b;const pag=(y,c1,c2,k)=>{g.save();g.translate(0,y);const q=g.createLinearGradient(0,0,0,b);q.addColorStop(0,c1);q.addColorStop(1,c2);g.fillStyle=q;g.fillRect(0,0,a,b);if(k&&mini.lote)g.drawImage(mini.lote,0,0,a,b);if(!k){X9(g,'Otro video…',a/2,b/2,56,'#fff')}else{rr(g,24,60,a-48,150,24,'rgba(27,20,32,.78)');X9(g,'TERRENO 10 × 20',a/2,110,46,'#fff','center','AB',400);X9(g,'3 hogares en 1',a/2,166,36,'#ffd23f','center','AB',400);X9(g,'@sumiagolatam',30,b-150,36,'#fff','left');}
   for(let i=0;i<4;i++){g.fillStyle='rgba(255,255,255,.92)';g.beginPath();g.arc(a-56,b*.48+i*104,34,0,7);g.fill();if(i===0){g.fillStyle='#ff2e55';g.beginPath();const x=a-56,yy=b*.48+2;g.moveTo(x,yy+17);g.bezierCurveTo(x-32,yy-6,x-16,yy-26,x,yy-8);g.bezierCurveTo(x+16,yy-26,x+32,yy-6,x,yy+17);g.fill()}else if(i===1){rr(g,a-74,b*.48+88,36,26,9,'#4a5160')}else if(i===2){g.fillStyle='#4a5160';g.beginPath();g.moveTo(a-74,b*.48+226);g.lineTo(a-50,b*.48+190);g.lineTo(a-36,b*.48+214);g.fill()}else{g.drawImage(logo,a-86,b*.48+302,60,20)}}g.restore()};pag(-o,'#6bc3e8','#79b860',1);pag(b-o,'#5b6172','#2d3040',0)}
},11));
const mano=(()=>{const c='#f0b48a',g=G(cap(.42,1.7,c,0,-1.3),sph(.98,c,0,-3.1),cap(.36,.55,c,.72,-2.7),cap(.34,.5,c,-.68,-2.75),rbox(1.9,2.6,1.3,.35,RED,0,-5.2),rbox(.42,.3,.12,.06,'#ffe2d0',0,-.15,.4));g.children[1].scale.set(1.05,1,.72);hull(g,.05);return add(SHOW,g)})();
// ejército: 9 modelos ya unidos y repetidos
const COL=['#e5322d','#2f7bff','#ff4d8d','#8e5cff','#17a86b','#ff8a00','#00a6c8','#ffb300'],PI_=['#ffd9bd','#8a5638','#eab58f','#c98a60','#6b4028','#e6b48c'],PE=['#2a1a12','#15100e','#8a4b1c','#d8a13a','#4a2a1c'];
const fusP=o=>{hull(o,.028);const h=[],q=[];o.traverse(x=>{if(x.isMesh)(x.userData.nh&&x.material.side===T.BackSide?h:q).push(x)});const g=fus(o);return g};
const MOD=[...Array(9)].map((_,i)=>{const f=i%3===1,o=per({ropa:COL[i%8],falda:f,est:f?[2,1,3][i/3|0]:[0,3,5,4][i%4],piel:PI_[i%6],pelo:PE[i%5],cel:i%2});pose(o,i%2?{a:.35,b:.9,bb:1.1}:{a:2.55,b:2.65});return {base:fusB(o)}});
function fusB(o){const g1=fus(o);hull(o,.03);const s=[];o.updateMatrixWorld(true);const gg=new T.Group();o.traverse(x=>{if(x.isMesh&&x.material.side===T.BackSide){const y=new T.Mesh(x.geometry.clone().applyMatrix4(x.matrixWorld),new T.MeshLambertMaterial({color:'#3a2a33'}));gg.add(y)}});const g2=fus(gg);const mh=new T.MeshBasicMaterial({color:'#3a2a33',side:T.BackSide});g2.children[0].material=mh;g2.children[0].castShadow=false;const g=new T.Group();g.add(...g1.children.slice(0,1),g2.children[0]);return g}
const GEN=[];for(let r=0;r<8;r++)for(let i=0;i<11;i++){const o=MOD[(r*4+i*5)%9].base.clone();o.position.set((i-5)*1.75+(r%2?.85:0),0,-2-r*2.1);GEN.push(add(SHOW,o))}
const EQ=[0,1,2,3].map(i=>{const o=per({ropa:RED,falda:i%2,est:[4,2,3,1][i],piel:PI_[i+1],pelo:PE[i],cel:0});hull(o,.024);return add(SHOW,o)});
const podio=(()=>{const g=G(rbox(4.6,2.6,3.6,.12,'#ffcf3a',0,1.3),rbox(3.6,1.7,3.4,.12,'#fff',-4.1,.85),rbox(3.6,1.2,3.4,.12,'#fff',4.1,.6));hull(g,.04);return add(SHOW,g)})();
const unoT=new Tex(256,256,(g)=>{g.font='230px AB';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#e5322d';g.fillText('1',128,140)});const unoP=add(SHOW,plane(2.3,2.3,unoT,0,1.3,1.86));
const ltT=new Tex(960,320,g=>{g.drawImage(logo,0,0,960,320)});const cartel=add(SHOW,G(rbox(9,3.6,.3,.16,'#ffffff',0,0),rbox(9.4,4,.2,.16,RED,0,0,-.1),plane(8,2.67,ltT,0,0,.17)));
const conf=new T.InstancedMesh(new T.PlaneGeometry(.3,.18),new T.MeshBasicMaterial({side:2}),170);{const c=new T.Color();for(let i=0;i<170;i++)conf.setColorAt(i,c.set(COL[i%8]))}SHOW.add(conf);const M4=new T.Matrix4(),QQ=new T.Quaternion(),EU=new T.Euler(),VV=new T.Vector3(),V1=new T.Vector3(1,1,1),cr=[...Array(170)].map(()=>[rn(),rn(),rn(),rn()]);
const AMI=[0,1,2,3,4].map(i=>add(SHOW,G(MOD[[2,4,0,7,5][i]].base.clone())));
// ================= TIEMPOS =================
const T0=.9,TE=A('error')-.12,TIN=w('error','arriendas')-.42,TPT=A('partes')-.2,TDV=w('partes','divide')-.1,TES=A('escalera')-.12,TAQ=w('escalera','aquí')-.1,TST=w('escalera','una')-.1,TPN=w('escalera','pancha')-.12,TCH=A('cochera')-.1,TJA=w('cochera','derecha')-.15,TTE=A('techo')-.15,TQT=w('techo','quitemos')-.05,TAD=w('techo','adelante')-.1,TAT=w('techo','atrás')-.12,TFO=w('techo','fondo')-.35,TLK=A('like')-.15,TAR=A('arriba')-.15,TME=w('arriba','cuarenta')-.1,TBA=w('arriba','baño')-.2,TDU=A('dudas')-.12,TLU=w('dudas','luz')-.35,TPA=w('dudas','patio')-.2,TSU=A('suma')-.12,TV=A('venta')-.2,TSI=ITEM[0].a,TPF=w('venta','no')-.12,TEQ=w('venta','para')+.05,TD=A('drop')-.15,TEJ=w('drop','todo')-.25,TU=A('uno')-.15,TC=A('cta')-.18,TVI=w('cta','antes')-.15,TCO=A('comparte')-.15,TLO=A('loop')-.32;
const enInt=t=>t>=TIN&&t<TPT,enLote=t=>t<TSI&&!enInt(t),atar=t=>t>=TSU?ea(t,TSU,.8):0; // atar: luz de atardecer
// ================= CÁMARA: tomas [inicio, desde[x,y,z,giro,altura,dist] | 0, hasta, factorPC, duración] =================
const TOM=[[-3,[0,3.2,4.5,.42,.5,54],[0,3.2,4.5,.34,.5,51],.92],[T0,0,[0,2.2,3.5,.2,.74,55],.98,.9],[w('gancho','tres')-.3,0,[0,3.4,5.5,-.14,.4,44],.88,.9],
[TE,[0,2.2,5,.36,.5,50],[0,2.4,5,.22,.46,44],.85],
[TIN,[0,3.5,0,.1,.12,28],[0,3.4,0,-.06,.1,25],.72],
[TPT,[0,.3,3,.06,.95,55],[0,.3,3,.02,.95,52],1.0],
[TES,0,[-1.6,.8,9,.3,.6,33],.9,.7],[TST,0,[-2.6,1.4,9.6,.55,.42,28],.85,.8],[TPN,0,[-1.9,2.6,8.6,.42,.38,31],.9,.7],
[TCH,0,[-.6,1,9.6,.12,.62,31],.85,.7],[TJA,0,[2.4,1,9.4,-.16,.55,25],.85,.8],
[TTE,0,[0,2.4,4,.1,.72,46],.95,.7],[TAD,0,[.1,.4,4.7,.05,.86,34],.78,.8],[TAT,0,[-.2,.4,0,.04,.98,31],.8,.8],
[TFO,[.2,1,-4,2.86,.62,33],[-.1,.5,-4.9,3.0,.7,28],.86],
[TLK,[-.6,1.7,-5.8,2.95,.16,20],[-.6,1.8,-5.8,3.05,.15,17.5],.95],
[TAR,[0,3.6,3,.3,.62,48],[0,3.2,2.6,.14,.76,42],.9],[TME,0,[0,3.1,3.6,.0,.84,37],.8,.9],[TBA,0,[0,3.1,.6,.0,.92,35],.8,.7],
[TDU,[0,3.4,-.5,2.5,.5,45],[0,3.4,-.8,2.72,.46,41],1.12],[TLU,[0,3.2,3.4,.3,.95,42],[0,3.2,3.2,.16,.98,38],.85],[TPA,0,[0,3.2,.6,.0,1.02,38],.85,.6],
[TSU,[0,3.2,4.5,-.32,.42,50],[0,3.2,4.5,-.1,.46,47],.9],
[TV,[.2,4.5,7,.25,.14,19.5],[.2,4.6,7,.05,.1,17],.8],
[TSI,[0,3.6,0,.5,.36,40],[0,3.6,0,-.35,.34,39],.72],
[TPF,[0,6.7,0,.25,.1,38],[0,6.35,0,.06,.08,35],1.0],[TEQ,0,[0,6,0,-.12,.16,42],1.0,.6],
[TD,[0,6.7,0,-.25,.1,37],[0,6.35,0,-.06,.08,34],1.0],[TEJ,0,[0,4.6,-6,.0,.42,53],1,.9],
[TU,[0,6,0,-.3,.12,41],[0,6.2,0,.12,.14,37],1.12],
[TC,[0,6.7,0,.25,.09,37],[0,6.35,0,.08,.08,35],1.0],[TVI,0,[0,6.35,0,-.06,.08,34.5],1.0,1],
[TCO,[0,5.6,0,-.22,.12,40],[0,5.5,0,.06,.1,37],1.0],[D+9,0,[0,0,0,0,.5,40],1,1]];
function camara(t){let i=TOM.findLastIndex(k=>t>=k[0]);const q=TOM[i],fin=TOM[i+1][0];let v,k;if(q[1])k=(t-q[0])/((i===0?T0:fin)-q[0]),v=q[1].map((x,j)=>lp(x,q[2][j],i===0?cl(k):1-(1-k)**1.8));else{const a=TOM[i-1][2];k=sm((t-q[0])/(q[4]||.7));v=a.map((x,j)=>lp(x,q[2][j],k));const e=Math.max(0,t-q[0]-(q[4]||.7));v[5]*=1-e*.008}
 if(PC){v=[...v];const h=t<0?1:1-ea(t,TE-.05,.3);v[2]+=1.5*h;if(enInt(t))v[1]-=1.35;if(t>=TDU&&t<TLU)v[1]+=1.1}const f0=!q[1]?lp(TOM[i-1][3],q[3],k):q[3],d=v[5]*(PC?f0*.8:1),az=v[3],el=v[4];cam.position.set(v[0]+d*cs(el)*sn(az),v[1]+d*sn(el),v[2]+d*cs(el)*cs(az));cam.lookAt(v[0],v[1],v[2]);cam.setViewOffset(W,H,0,-H*.05,W,H);cam.updateMatrixWorld()}
// ================= ESTADO =================
const YE=i=>(i+1)*(Y2+.02)/NS;
function lote(t){const fin=t<TE||t>=TSU,like=t>=TLK&&t<TAR,ob=a=>fin||t>=a;MUF.visible=!(t>=TFO&&t<TAR||t>=TDU&&t<TLU);
 // franjas del terreno
 const DS=['cinco','diez','cinco'].map((q,i)=>w('partes',q,i===2?1:0)-.12);
 fr.forEach((o,i)=>{const k=ea(t,DS[i],.4);o.visible=!fin&&t<TPN+.2&&k>0;o.scale.x=Math.max(.001,k);o.position.y=.055});lin.forEach((o,i)=>{const k=ea(t,DS[i]+.1,.4);o.visible=!fin&&t<TPN+.2&&k>0;o.scale.x=Math.max(.001,k)});
 C1.visible=t>=TE&&t<TIN;if(C1.visible){const u=pr(t,TE,.4),q=t-TE-.4;C1.position.y=(1-u*u)*22;C1.scale.set(1+(q>0?.05*Math.exp(-7*q)*sn(q*26):0),1-(q>0?.12*Math.exp(-7*q)*sn(q*26):0),1)}
 // escalera peldaño a peldaño
 AQUI.visible=!fin&&t>=TAQ&&t<TST+.8;if(AQUI.visible)AQUI.scale.set(1,1+.5*Math.abs(sn(t*8)),1);
 ESC.forEach((o,i)=>{const k=fin?1:pop(t,TST+i*.055,.3);o.visible=k>.01&&(fin||t>=TST);o.scale.y=Math.max(.01,k)});BAR.visible=ob(TST+1);
 // cuerpo de la casa
 const nace=(o,a)=>{const k=fin?1:pop(t,a,.5);o.visible=(fin||t>=a)&&k>.01;o.scale.set(1,Math.max(.01,k),1);return k};
 const kc=TPN+.05;nace(GF,kc);nace(UF,kc+.14);nace(RF,kc+.28);
 let yU=Y2,yR=Y2+2.55,sR=true,sU=true;
 if(!fin&&t>=TTE&&t<TLK){const a=ea(t,TQT,.75),b=ea(t,TQT+.28,.75);yR+=a*a*30;yU+=b*b*30;sR=a<.98;sU=b<.98}
 if(!fin&&t>=TAR&&t<TSU){const a=ea(t,TAR+.25,.7);yR+=a*a*26;sR=a<.98}
 let sep=0;if(t>=TDU&&t<TSU){sep=ea(t,TDU+.15,.7)*(1-ea(t,TLU,.5))*3.6;yU+=sep}
 UF.position.y=yU;RF.position.y=yR;UF.visible=UF.visible&&sU;RF.visible=RF.visible&&sR;
 // muebles
 const mos=(L,a,on=true)=>L.forEach((o,i)=>{const k=pop(t,a+i*.09,.35);vis(o,on&&t>=a&&k>.01,k)}),ver=!fin&&t>=TTE;
 mos(MB.sala,w('techo','sala')-.12,ver);mos(MB.comedor,w('techo','comedor')-.12,ver);mos(MB.cocina,w('techo','cocina')-.12,ver);mos(MB.cuartos,w('techo','dos')-.12,ver);mos(MB.bano,w('techo','baño')-.12,ver);
 const v2=!fin&&t>=TAR;mos(MA.sala,w('arriba','sala')-.45,v2);mos(MA.bano,w('arriba','baño')-.12,v2);mos(MA.lav,w('arriba','lavadero')-.12,v2);mos(MA.cuarto,w('arriba','cuarto')-.14,v2);
 // afuera
 COC.visible=POR.visible=ob(TCH);if(!fin){const k=ea(t,TCH,.4);COC.scale.set(Math.max(.01,k),1,1);const p=pop(t,TCH+.2,.45);POR.visible=t>TCH+.2;POR.scale.set(1,Math.max(.01,p),1)}else{COC.scale.set(1,1,1);POR.scale.set(1,1,1)}
 JAR.visible=ob(TJA);if(JAR.visible)JAR.scale.set(1,fin?1:Math.max(.01,pop(t,TJA,.5)),1);PAT.visible=ob(TTE);
 const pt=(L,q)=>mosP(L,fin||t>=TLK?-9:w('techo',q)-.14);const mosP=(L,a)=>L.forEach((o,i)=>{const k=pop(t,a+i*.12,.4);vis(o,(fin||t>=a)&&(!like||L!==PT.extra||i===0),k)});pt(PT.terraza,'terraza');pt(PT.asador,'asador');pt(PT.huerto,'huerto');mosP(PT.extra,fin||t>=TLK?-9:TFO);
 // carros
 const en=(o,x,q,c)=>{const a=w('cochera',q)-.5,k=fin?1:1-(1-pr(t,a,.8))**3;o.visible=fin||t>=a;o.scale.setScalar(.95);o.position.set(x,.07,lp(23,9.75,k));o.rotation.y=PI/2};en(AUTO,.45,'carros');en(autoB,-2.35,'dos');
 {const x=((t*4.2+30)%60)-30;autoC.position.set(x,0,21.6);autoC.rotation.y=0;autoC.scale.setScalar(.95);autoC.visible=t<TIN||t>=TSU}
 // resaltados
 const zo=t>=TDU+.2&&t<TLU;ZU.forEach(o=>{o.visible=zo;o.material.opacity=.42+.14*sn(t*7)});ZB.forEach(o=>{o.visible=zo&&t>w('dudas','tuyos')-.45;o.material.opacity=.42+.14*sn(t*7)});
 RAY.forEach((o,i)=>{const a=(i%2?w('dudas','patio'):w('dudas','ventanas'))-.15,k=ea(t,a,.35);o.visible=t>=TLU&&t<TSU&&k>0;o.material.opacity=.55*k});
 // personajes
 V.visible=BETO.visible=V2.visible=false;TOA.visible=TUR.visible=PATO.visible=false;
 const beto=(x,y,z,ry,o,s=.78)=>{BETO.visible=true;BETO.scale.setScalar(s);BETO.rotation.y=ry;pose(BETO,o);BETO.position.set(x,y+(o.y||0),z)};
 const vac=(u,x,y,z,ry,o,s=.72)=>{u.visible=true;u.scale.setScalar(s);u.rotation.set(0,ry,0);u.position.set(x,y,z);vPose(u,t+(u===V2?.8:0),o)};
 const sal=Math.abs(sn(t*6.5))*.35,yb=Y2+.06;
 if(t<TE||t>=TSU&&t<TV){const f=t>=TSU;beto(3.5,.12,8.7,0,{a:f?2.5:.3,b:2.5+sn(t*9)*.25,y:f?sal:0},.85);vac(V,-2.2,yb,6.85,.1,{gesto:0},.68);vac(V2,2.2,yb,6.85,-.1,{gesto:3},.68)}
 else if(t<TIN)beto(2.6,.05,13.4,.1,{a:2.5,b:2.5,y:sal*.6});
 else if(t<TES){const u=ea(t,TDV,.9);beto(lp(-1,3.4,u),.06,13.1,0,{a:.3,b:t>TDV?2.2:1.2,walk:u>0&&u<1?t*2:0})}
 else if(t<TCH){beto(-1.6,.06,11.2,-.9,{a:t>TAQ?1.7:.4,b:.3,look:-.3});if(t>=TPN){const u=ea(t,TPN+.15,1.35),z=lp(12.6,6.9,u),i=cl((12.35-z)/.297,0,NS-1);vac(V,-4.42,z>12.3?.05:YE(i),z,u<1?PI:.3,{walk:u<1?t*2.4:0,gesto:u<1?0:3,habla:0},.68)}}
 else if(t<TTE){beto(3.5,.12,t<TJA?12:lp(12,9,ea(t,TJA+.2,1.1)),t<TJA?-.6:t<TJA+1.3?PI:0,t<TJA?{a:.3,b:2.4+sn(t*8)*.3}:t<TJA+1.3?{walk:t*2}:{a:2.5,b:2.5,y:sal});vac(V,-2.2,yb,6.85,.1,{gesto:0},.68)}
 else if(t<TFO){if(t>TAD)beto(1.6,.12,5.2,.2,{a:.3,b:2.4+sn(t*8)*.3},.72)}
 else if(t<TLK)beto(-.9,.08,-5.4,PI-.2,{a:2.4,b:2.4,y:sal*.7},.8);
 else if(t<TAR){const j=t>w('like','dale')-.1;beto(-1.7,.08,-6.3,PI-.12,{a:j?2.6:.3,b:2.6,y:j?sal:0},1);vac(V,.5,.08+(j?sal*.8:0),-6.2,PI+.1,{gesto:j?3:0,habla:1},1.15)}
 else if(t<TDU){if(t>TME){vac(V,-2.3,yb,3.2,.2,{gesto:0,tilt:-.75},.6);vac(V2,2.3,yb,3.2,-.2,{gesto:0,tilt:-.75},.6)}}
 else if(t<TSU){if(t>=TLU){vac(V,-1.6,yU+.06,4,.1,{gesto:3,tilt:-.8},.66);vac(V2,1.6,yU+.06,4,-.1,{gesto:0,tilt:-.8},.66)}}
 else{beto(1.25,yb,6.9,.02,{a:.3,b:2.4+sn(t*9)*.3},.98);vac(V,-.75,yb,6.75,.12,{gesto:t>w('venta','quedaste')?3:0,habla:t<w('venta','aquí')+.3},.95)}
 mon.forEach((o,i)=>{const s=i%2?1:-1,a=fin&&t<TE?w('gancho','pagan')-.2:1e9,u=(t-a-(i>>1)*.13)/.95,b=u>0&&u<1;vis(o,b,.7*Math.min(1,u*7));if(b){o.position.set(lp(s*2.6,3.5,u*u),lp(4.6,2.2,u*u)+sn(PI*u)*2.6,lp(6.8,8.9,u));o.rotation.y=t*6+i}});
 cors.forEach((o,i)=>{const u=(t-w('like','like')+.1)*.75-i*.035,b=u>0&&u<1&&t<TAR;vis(o,b,(.26+cr[i][0]*.24)*Math.min(1,u*8)*(1-u*.3));if(b){o.position.set(-.6+(cr[i][1]-.5)*6,1+u*6,-6.6-cr[i][2]*1);o.rotation.set(0,PI+sn(t*3+i)*.6,sn(t*2+i)*.25)}})}
// Beto mira televisión y la inquilina cruza en toalla
function sala(t){V2.visible=false;V.visible=true;TOA.visible=TUR.visible=PATO.visible=true;const a=w('error','inquilina')-.35,u=pr(t,a,TPT-a+.25),x=lp(-6,2.6,u);V.scale.setScalar(1.35);V.rotation.set(0,PI/2-.35,0);V.position.set(x,.03+Math.abs(sn(t*9))*.07,1.35);vPose(V,t,{walk:t*1.7,gesto:t>w('error','sala')-.25?3:0,look:-.35,habla:0});
 BETO.visible=true;BETO.scale.setScalar(1.35);const su=t>w('error','toalla')-.35;pose(BETO,{a:.25,b:su?1.9:.35,ab:su?0:.9,bb:su?0:.9,look:cl((x-0)/5,-.8,.8),tilt:su?-.05:.1});const q=BETO.userData;q.l1.rotation.x=q.l2.rotation.x=-1.35;BETO.position.set(0,-.12+(su?.12*Math.abs(sn(t*14)):0),-1.15);BETO.rotation.y=0;
 const k=pr(t,w('error','toalla')-.3,.6);PALO.position.set(.1+k*.8,1.42+sn(PI*Math.min(1,k*1.1))*1.6-k*1.0,-.35+k*.3);PALO.rotation.set(0,0,-k*2.2);PALO.scale.setScalar(1.05)}
function vitrina(t){V.visible=BETO.visible=false;const it=t<TPF;tarima.visible=it;ITEM.forEach((q,i)=>{const b=ITEM[i+1]?ITEM[i+1].a:TPF;vis(q.o,t>=q.a&&t<b,q.s*(i===0&&0?1:.55+.45*pop(t,q.a,.3)));q.o.rotation.y=-.35+(t-q.a)*.55});
 const pf=t>=TPF&&t<TD,dr=t>=TD&&t<TU,un=t>=TU&&t<TC,ct=t>=TC&&t<TCO,co=t>=TCO;
 vis(tel,pf||dr||ct||co,pop(t,pf?TPF:dr?TD:ct?TC:TCO,.45));const pan=pf?['pf',t>w('venta','clic')&&t<w('venta','clic')+.35,0]:dr?['dr',t>w('drop','dropshipping')-.1,0]:co?['co',t>w('comparte','tu')-.12,Math.round(cl((t-w('comparte','con'))/.2,0,5))]:t<TVI?['pf',t>w('cta','perfil')-.1&&t<w('cta','perfil')+.3,0]:['vi',0,Math.round(desl(t)*100)/100];if(tel.visible)tel.userData.tx.up(pan.join('|'),{p:pan[0],on:pan[1],n:pan[2]});
 const sep=dr?ea(t,TEJ,.8):0;tel.position.set(0,0,lp(0,-1,sep));tel.rotation.y=sn(t*.9)*.06;
 // mano
 mano.visible=false;const pone=(x,y,z,rz=.35,rx=-.5)=>{mano.visible=true;mano.position.set(x,y,z);mano.rotation.set(rx,0,rz);mano.scale.setScalar(.8)};
 if(pf&&t<TEQ+.4){const c=w('venta','clic'),k=ea(t,TPF+.2,.5),o=ea(t,TEQ,.4),e=Math.max(0,1-Math.abs(t-c-.05)/.18);pone(lp(5,.9,k)+o*6,lp(1,5,k)-o*4,1.25-e*.55)}
 if(dr&&t<TEJ+.3){const c=w('drop','dropshipping')-.1,k=ea(t,TD+.15,.6),o=ea(t,TEJ-.1,.4),e=Math.max(0,1-Math.abs(t-c)/.2);pone(lp(5,1.75,k)+o*6,lp(1,4.35,k)-o*4,1.25-e*.55)}
 if(ct&&t<TVI){const c=w('cta','perfil')-.05,k=ea(t,TC+.3,.5),e=Math.max(0,1-Math.abs(t-c)/.2);pone(lp(5,.9,k),lp(1,5,k),1.25-e*.55)}
 if(ct&&t>=TVI){const u=desl(t);pone(.7,3.4+u*5.2,1,.3)}
 // equipo alrededor del teléfono
 EQ.forEach((o,i)=>{const b=pf&&t>TEQ;vis(o,b||(un),(b?1.35:1.15)*pop(t,(b?TEQ+.1:TU+.3)+i*.12,.4));if(!o.visible)return;const s=i%2?1:-1;if(b){o.position.set(s*(3+(i>1?1.9:0)),0,1.4+(i>1?-.8:.6));o.rotation.y=-s*.25}else{o.position.set(s*4.1+(i>1?.8:-.8),s<0?1.7:1.2,0);o.rotation.y=0}const y=Math.abs(sn(t*6+i))*.35,py=o.position.y;pose(o,{a:2.5+sn(t*8+i)*.2,b:2.5+sn(t*8+i+1)*.2});o.position.y=py+y});
 GEN.forEach((o,i)=>{const r=i/11|0,a=TEJ+.1+r*.13+cr[i%170][0]*.12,b=dr&&t>a;vis(o,b,1.12*pop(t,a,.35));if(b){o.position.y=Math.abs(sn(t*6+i*1.3))*.5;const c=i%11;if(r<2&&Math.abs(o.position.x)<2.6)o.position.z=2.2+r*1.7;else o.position.z=1.6-r*2.1}});
 podio.visible=unoP.visible=cartel.visible=un;if(un){cartel.position.set(0,10.2+sn(t*2)*.12,-2.2);cartel.scale.setScalar(pop(t,TU+.15,.5)+.001)}
 if(un||ct&&t>=TVI){const s=Math.abs(sn(t*6.2))*.5;if(un){V.visible=true;V.scale.setScalar(1.45);V.position.set(-.75,2.6+s,.1);V.rotation.set(0,.12,0);vPose(V,t,{gesto:t>w('uno','uno')?3:0,habla:1});BETO.visible=true;BETO.scale.setScalar(1.05);pose(BETO,{a:2.6,b:2.6});BETO.position.set(1.35,2.6,.2);BETO.rotation.y=-.1}
  else{V.visible=true;const sus=t>w('cta','pases')-.3;V.scale.setScalar(1.5);V.position.set(PC?-4.6:-2.1,sus?Math.abs(sn(t*9))*.35:0,3.1);V.rotation.set(0,.35,0);vPose(V,t,{gesto:sus?1:0,habla:1})}}
 AMI.forEach((o,i)=>{const a=w('comparte','con')+i*.2;vis(o,co&&t>a,1.15*pop(t,a,.35));if(o.visible){o.position.set((i-2)*(PC?2.6:1.85),Math.abs(sn(t*6+i*1.1))*.45,i%2?2.6:3.4);o.rotation.y=-(i-2)*.12}});
 const uc=un?t-TU-.2:t-w('comparte','gratis')+.1;conf.visible=(un||co)&&uc>0;if(conf.visible){for(let i=0;i<170;i++){const c=cr[i],y=11+c[0]*8-uc*(2.8+c[1]*2.4);VV.set((c[2]-.5)*18+sn(t*2+i)*.4,y<.05?-40:y,(c[3]-.5)*9+1);EU.set(t*4+i,t*3+i*2,i);QQ.setFromEuler(EU);conf.setMatrixAt(i,M4.compose(VV,QQ,V1))}conf.instanceMatrix.needsUpdate=true}}
// el dedo intenta pasar el video: dos amagos y uno casi completo
const desl=t=>{const a=w('cta','pases')-.1,b=w('cta','no')-.1;return .2*sn(PI*pr(t,a,.6))+.42*sn(PI*pr(t,b,.75)*.999)};
function estado(t){const l=enLote(t),i=enInt(t),k=l?atar(t):0;LOT.visible=l;INT.visible=i;SHOW.visible=!l&&!i;V2.visible=false;if(!i)TOA.visible=TUR.visible=PATO.visible=false;hemi.intensity=lp(2.05,1.5,k);sun.intensity=lp(2.25,2.7,k);sun.color.set('#ffeccb').lerp(new T.Color('#ff9a52'),k);sun.position.set(lp(-19,-30,k),lp(36,20,k),24);vela.intensity=0;rel.intensity=.55;S.fog.color.set('#bfe3f2').lerp(new T.Color('#ffc58f'),k);S.fog.near=l?lp(85,70,k):900;S.fog.far=l?190:1000;if(l)lote(t);else if(i)sala(t);else vitrina(t);camara(t)}
// ================= CAPA 2D =================
const cvs=cv(W,H),g=cvs.getContext('2d',{willReadFrequently:true});
const hx=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)),mz=(a,b,k)=>{const x=hx(a),y=hx(b);return`rgb(${x.map((v,i)=>Math.round(lp(v,y[i],k)))})`};
function fondo(t){if(enLote(t)){const at_=atar(t),q=g.createLinearGradient(0,0,0,H*.6);q.addColorStop(0,mz('#5fb4e6','#ff8a5c',at_));q.addColorStop(1,mz('#d3eef7','#ffe2a3',at_));g.fillStyle=q;g.fillRect(0,0,W,H);return}if(enInt(t)){g.fillStyle='#ffd9a8';g.fillRect(0,0,W,H);return}
 let c1,c2;const it=ITEM.findLast(q=>t>=q.a);if(t<TPF){c1=it.c1;c2=it.c2}else[c1,c2]=t<TD?['#fff0b8','#ff9b3d']:t<TEJ?['#d6ffe2','#1fae69']:t<TU?['#cfe4ff','#4a7bf0']:t<TC?['#fff3b0','#ff8a2b']:t<TCO?['#d2f3ff','#2f8df2']:['#ffe0ee','#f0468c'];
 const cy=H*(PC?.5:.5),q=g.createRadialGradient(W/2,cy,0,W/2,cy,H*(PC?1:.62));q.addColorStop(0,c1);q.addColorStop(1,c2);g.fillStyle=q;g.fillRect(0,0,W,H);g.save();g.translate(W/2,cy);g.rotate(t*.12);const r=g.createRadialGradient(0,0,100,0,0,H*.9);r.addColorStop(0,'rgba(255,255,255,.34)');r.addColorStop(1,'rgba(255,255,255,.04)');g.fillStyle=r;g.beginPath();for(let j=0;j<16;j++){const u=j/8*PI;g.moveTo(0,0);g.lineTo(cs(u)*2400,sn(u)*2400);g.lineTo(cs(u+.196)*2400,sn(u+.196)*2400)}g.fill();g.restore()}
const pro=(x,y,z)=>{const v=new T.Vector3(x,y,z).project(cam);return[(v.x+1)/2*W,(1-v.y)/2*H]};
const at=(x,y,k,f,r=0)=>{if(k<=.01)return;g.save();g.translate(x,y);g.rotate(r);g.scale(k,k);f();g.restore()};
const AB=s=>`400 ${s}px AB`;
function rot(s,x,y,sz,c='#fff',k=1,mx=W-110,r=0){at(x,y,k,()=>{g.font=AB(sz);const w0=g.measureText(s).width;if(w0>mx){sz*=mx/w0;g.font=AB(sz)}g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.lineWidth=sz*.24;g.strokeStyle='#1d1626';g.strokeText(s,0,sz*.05);g.fillStyle=c;g.fillText(s,0,0)},r)}
// subtítulos
const conj=[];for(const l of TL.L){let c=[];l.w.forEach((x,i)=>{c.push(x);const f=/[.,:?!…]$/.test(x[0]),n=c.map(y=>y[0]).join(' ').length;if((f&&n>9)||n>18||i===l.w.length-1){conj.push(c);c=[]}})}for(let i=1;i<conj.length;i++)if(conj[i].length===1&&conj[i][0][0].length<8&&!/[.:?]$/.test(conj[i-1].at(-1)[0])){conj[i-1].push(...conj[i]);conj.splice(i--,1)}
const YS=PC?90:300;
function subt(t){if(t<TE||t>TLO+.0&&t<A('loop')-.1)return;const c=conj.find((c,i)=>t>=c[0][1]-.06&&t<Math.min(c.at(-1)[2]+.3,conj[i+1]?conj[i+1][0][1]-.06:1e9));if(!c)return;const sz=PC?58:66;g.font=`700 ${sz}px Poppins`;const ws=c.map(x=>x[0].replace(/\.\.\.$/,'…')),sp=sz*.27,ms=ws.map(x=>g.measureText(x).width),tot=ms.reduce((a,b)=>a+b+sp,-sp),e=Math.min(1,(W-130)/tot);g.save();g.translate(W/2,YS);g.scale(e,e);g.fillStyle='rgba(29,22,38,.84)';g.beginPath();g.roundRect(-tot/2-32,-sz*.78,tot+64,sz*1.52,26);g.fill();let x=-tot/2;g.textAlign='left';g.textBaseline='middle';c.forEach((q,i)=>{const on=t>=q[1]-.04&&t<(c[i+1]?.[1]??q[2]+.4)-.04;g.globalAlpha=t>=q[1]-.1?1:.45;g.fillStyle=on?'#ffd23f':'#fff';g.fillText(ws[i],x,4);x+=ms[i]+sp});g.restore()}
const YR=PC?205:432;
const ROT=[[w('error','enorme')-.1,w('error','nadie')-.2,'CASA ENORME'],[w('error','nadie')-.15,TIN,'CUARTOS VACÍOS',1],[w('error','toalla')-.1,TPT,'¡PERMISO!',1],[w('partes','revés')-.12,TDV+.3,'AL REVÉS'],[TAQ,TST,'AQUÍ ESTÁ EL TRUCO'],[TST+.1,TPN,'ESCALERA DESDE LA CALLE'],[w('escalera','sin')-.1,TCH,'SIN PASAR POR TU CASA'],[w('cochera','dos')-.1,TJA,'2 CARROS'],[w('cochera','entrada')-.1,TTE,'TU ENTRADA'],[TQT,TAD,'¡TECHO AFUERA!'],[w('techo','todo')-.1,TAT,'TODO ABIERTO'],[TFO+.3,w('techo','terraza')-.1,'PATIO SOLO TUYO'],[w('like','dale')-.1,TAR,'DALE LIKE'],[TAR+.2,w('arriba','espejo')-.2,'2 APARTAMENTOS'],[w('arriba','espejo')-.15,TME,'COMO EN ESPEJO'],[TME+.1,w('arriba','sala')-.3,'43 m² CADA UNO'],[TDU+.1,w('dudas','cuartos')-.1,'¿Y EL RUIDO?',1],[w('dudas','no')-.1,TLU,'TU SALA, TRANQUILA'],[TLU+.15,w('dudas','ventanas')-.1,'¿Y LA LUZ?',1],[w('dudas','ventanas')-.05,TSU,'LUZ POR LOS DOS LADOS'],[w('suma','un')-.05,w('suma','tres')-.1,'1 TERRENO'],[w('suma','tres')-.1,w('suma','uno')-.1,'3 HOGARES'],[w('suma','uno')-.1,TV,'¡UNO ES EL TUYO!'],
[w('venta','clic')-.35,TEQ,'ENLACE EN MI PERFIL'],[TEQ+.2,TD-.05,'MI EQUIPO TE AYUDA'],[w('drop','dropshipping')-.15,TEJ,'ACTIVA DROPSHIPPING'],[w('drop','ejército')-.1,TU-.05,'¡TODO UN EJÉRCITO!'],[w('uno','número')-.1,TC-.05,'RED SOCIAL DE NEGOCIOS N.º 1'],[w('cta','ve')-.05,TVI,'ENLACE EN MI PERFIL'],[w('cta','pases')-.2,TCO,'¡NO PASES EL VIDEO!',1],[w('comparte','cinco')-.15,w('comparte','tu')-.12,'COMPÁRTELO CON 5'],[w('comparte','tu')-.1,TLO+.4,'1.ª PUBLICACIÓN GRATIS']];

function rotulo(t){const r=ROT.find(r=>t>=r[0]&&t<r[1]);if(r)rot(r[2],W/2,YR,PC?74:82,r[3]?'#ff6a5e':'#ffd23f',.7+.3*pop(t,r[0],.22));if(!enLote(t)&&!enInt(t)&&t<TPF){const q=ITEM.findLast(q=>t>=q.a);rot(q.n,W/2,PC?H*.9:H*.79,PC?120:140,'#fff',.75+.25*pop(t,q.a,.2))}}
function cota(a,b,s,t,t0,sz=78,off=0){const k=ea(t,t0,.45);if(k<=0)return;const p=pro(...a),q=pro(...b),e=[lp(p[0],q[0],k),lp(p[1],q[1],k)],an=Math.atan2(q[1]-p[1],q[0]-p[0]),n=[-sn(an)*24,cs(an)*24];g.lineCap='round';for(const [lw,c] of[[19,'#1d1626'],[9,'#fff']]){g.lineWidth=lw;g.strokeStyle=c;g.beginPath();g.moveTo(...p);g.lineTo(...e);for(const o of[p,e]){g.moveTo(o[0]-n[0],o[1]-n[1]);g.lineTo(o[0]+n[0],o[1]+n[1])}g.stroke()}rot(s,(p[0]+q[0])/2+off,(p[1]+q[1])/2,sz,'#fff',pop(t,t0+.25,.3))}
function globo(s,x,y,k,r=0){at(x,y,k,()=>{g.font=AB(64);const w0=g.measureText(s).width/2+44;g.beginPath();g.ellipse(0,0,w0,74,0,0,7);g.moveTo(-30,60);g.lineTo(-62,128);g.lineTo(16,68);g.fillStyle='#fff';g.strokeStyle='#1d1626';g.lineWidth=16;g.lineJoin='round';g.stroke();g.fill();g.fillStyle='#1d1626';g.textAlign='center';g.textBaseline='middle';g.fillText(s,0,4)},r)}
function titulo(t){const a=t<0?ea(t,-.95,.3):1-ea(t,TE-.2,.2);if(a<=0)return;g.save();g.globalAlpha=a;const y=PC?110:300,s=PC?120:150,d=PC?125:165;const q=g.createLinearGradient(0,0,0,y+d*2.4);q.addColorStop(0,'rgba(20,14,28,.5)');q.addColorStop(1,'rgba(20,14,28,0)');g.fillStyle=q;g.fillRect(0,0,W,y+d*2.4);const k=1+.08*sn(PI*pr(t,w('gancho','tres')-.05,.45));if(PC){rot('1 TERRENO, 3 HOGARES',W/2,y,s,'#fff',k);rot('Y 2 TE PAGAN A TI',W/2,y+d,s*.8,'#ffd23f',t<0?1:pop(t,w('gancho','dos')-.1,.3))}else{rot('1 TERRENO',W/2,y,s,'#fff');rot('3 HOGARES',W/2,y+d,s,'#ff9a3d',k);rot('Y 2 TE PAGAN A TI',W/2,y+d*1.9,s*.62,'#ffd23f',t<0?1:pop(t,w('gancho','dos')-.1,.3))}g.restore()}
// etiqueta con fondo sobre un punto 3D
function eti(s,p3,t,t0,c='#1d1626',tx='#fff',sz=PC?38:44){const k=pop(t,t0,.3);if(k<=.01)return;const p=pro(...p3);g.font=`700 ${sz}px Poppins`;const w0=g.measureText(s).width/2+sz*.55;at(cl(p[0],w0+16,W-w0-16),p[1],k,()=>{g.beginPath();g.roundRect(-w0,-sz*.8,w0*2,sz*1.6,sz*.8);g.fillStyle=c;g.fill();g.lineWidth=5;g.strokeStyle='#fff';g.stroke();g.font=`700 ${sz}px Poppins`;g.textAlign='center';g.textBaseline='middle';g.fillStyle=tx;g.fillText(s,0,sz*.06)})}
const AMA='#ffcf3a',NEG='#1d1626',ROJ='#e5322d';
function hud(t){
 if(t>0&&t<TE){cota([-4.9,.1,13.1],[4.9,.1,13.1],'10 m',t,w('gancho','diez')-.1,70);if(t<w('gancho','tres')-.1)cota([5.13,2.45,12.4],[5.13,2.45,-7.4],'20 m',t,w('gancho','veinte')-.15,70,-20);const a=w('gancho','tres')-.05;if(t>a){eti('Apto 1',[-2.6,5.3,6.6],t,a);eti('Apto 2',[2.6,5.3,6.6],t,a+.14);eti('Tu casa',[-.6,1.9,8],t,a+.28,AMA,NEG)}}
 if(t>=TIN&&t<TPT){if(t>w('error','toalla')-.35)globo('¡¿QUÉ?!',W*(PC?.56:.6),H*(PC?.3:.34),pop(t,w('error','toalla')-.3,.25)*(1+.04*sn(t*30)),.05);const p=pro(V.position.x-1,1.2,1.6);for(let i=0;i<6;i++){const u=((t)*1.5+i*.17)%1;g.fillStyle='#7fd4ff';g.strokeStyle='#1d1626';g.lineWidth=4;g.beginPath();g.ellipse(p[0]+(i-2)*34,p[1]+u*130,8*(1-u*.4),14*(1-u*.4),0,0,7);g.stroke();g.fill()}}
 if(t>=TPT&&t<TES)[[0,2.5,'COCHERA','cinco',0,'5 m'],[0,10,'TU CASA','diez',0,'10 m'],[0,17.5,'PATIO','cinco',1,'5 m']].forEach(([x,d,s,q,n,me],i)=>{const a=w('partes',q,n)-.05,p=pro(x,.1,MZ(d));if(t<a)return;const j=PC?62:62;rot(me,p[0],p[1]-j*.55,PC?84:92,'#fff',pop(t,a,.3));rot(s,p[0],p[1]+j*.75,PC?50:56,'#ffd23f',pop(t,a+.2,.3))});
 if(t>=TPN+.6&&t<TCH){eti('entrada de los aptos',[-3.4,.6,13.2],t,TPN+.6,ROJ)}
 if(t>=TCH&&t<TTE){if(t<TJA+.2)cota([-3.75,.12,12.9],[1.95,.12,12.9],'5,8 m',t,w('cochera','dos')-.1,74);else{eti('jardín',[4.4,1.4,10.6],t,w('cochera','jardín')-.1);eti('entrada a tu casa',[3.3,3.1,8],t,w('cochera','entrada')-.1,AMA,NEG)}}
 if(t>=TAD&&t<TFO){const E=(s,q,p,c,x)=>eti(s,p,t,w('techo',q)-.05,c,x);if(t<TAT+.25){E('sala','sala',[3.2,1.6,3.4],AMA,NEG);E('comedor','comedor',[-.35,1.7,4.9]);E('cocina','cocina',[-3.4,1.7,4.7],AMA,NEG)}else{E('principal · 20 m²','dos',[3,1.6,-.4],AMA,NEG);eti('cuarto 2 · 12 m²',[-3,1.6,-1.4],t,w('techo','dos')+.2);E('baño','baño',[-2.8,1.6,1.3],AMA,NEG)}}
 if(t>=TFO&&t<TLK){eti('terraza',[3.1,3,-4],t,w('techo','terraza')-.05,AMA,NEG);eti('asador',[1,1.7,-6.6],t,w('techo','asador')-.05);eti('huerto',[-3.3,1.3,-6.6],t,w('techo','huerto')-.05,AMA,NEG)}
 if(t>=TAR&&t<TDU){const y=Y2+1.8;if(t<w('arriba','sala')-.3){eti('Apto 1',[-2.6,y,2.6],t,TAR+.7);eti('Apto 2',[2.6,y,2.6],t,TAR+.85,AMA,NEG)}else for(const s of[-1,1]){eti('sala + cocina',[s*2.7,y-.3,5],t,w('arriba','sala')-.05,AMA,NEG,PC?34:36);eti('baño',[s*3.7,y-.3,1.6],t,w('arriba','baño')-.05,NEG,'#fff',PC?34:36);eti('lavadero',[s*1.1,y-.3,.6],t,w('arriba','lavadero')-.05,NEG,'#fff',PC?34:36);eti('cuarto',[s*3,y-.3,-1.3],t,w('arriba','cuarto')-.05,AMA,NEG,PC?34:36)}}
 if(t>=TDU&&t<TLU){const y=UF.position.y;eti('cuartos de ellos',[0,y+2.6,-1],t,w('dudas','cuartos')-.05,'#e0357a');eti('tus cuartos',[0,3,-.6],t,w('dudas','tuyos')-.1,'#2465d8');eti('tu sala',[1.4,3.4,7],t,w('dudas','sala')-.15,AMA,NEG)}
 if(t>=TSU&&t<TV){const a=w('suma','tres')-.05;eti('$ arriendo',[-2.6,5.3,6.6],t,a);eti('$ arriendo',[2.6,5.3,6.6],t,a+.14);eti('★ el tuyo',[-.6,1.9,8],t,w('suma','uno')-.05,AMA,NEG)}
 // flecha al enlace
 if((t>TPF+.5&&t<TEQ)||(t>TC+.6&&t<TVI)){const p=pro(-1.95,5.05,.2),x=p[0]-70-Math.abs(sn(t*7))*26;at(x,p[1],1,()=>{g.beginPath();g.moveTo(60,0);g.lineTo(0,-52);g.lineTo(0,-20);g.lineTo(-62,-20);g.lineTo(-62,20);g.lineTo(0,20);g.lineTo(0,52);g.closePath();g.fillStyle='#ffd23f';g.strokeStyle='#1d1626';g.lineWidth=14;g.lineJoin='round';g.stroke();g.fill()})}}

function esc(t){estado(t);R.render(S,cam);fondo(t);g.drawImage(gl,0,0,W,H);if(!window.NC){hud(t);titulo(t);rotulo(t)}}
const CORT=[TIN,TPT,TV,TSI,TPF,TD,TU,TC,TCO];
function pintar(t){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;
 const k=pr(t,TLO,.42);if(k<1)esc(t);if(k>0){const r=Math.hypot(W,H)*.55*sm(k)+.01;g.save();g.beginPath();g.arc(W/2,H*.5,r,0,7);g.clip();esc(t-D);g.restore();if(k<1){g.beginPath();g.arc(W/2,H*.5,r,0,7);g.lineWidth=20;g.strokeStyle='#fff';g.stroke()}}
 if(!window.NC&&t<TLO)subt(t);
 for(const c of CORT){const u=(t-c+.1)/.2;if(u>0&&u<1){g.fillStyle='#fff';g.globalAlpha=sn(u*PI)*.75;g.fillRect(0,0,W,H);g.globalAlpha=1}}}
window.ready=(async()=>{await Promise.all([500,700].map(x=>document.fonts.load(`${x} 40px Poppins`)));await document.fonts.load('40px P');await document.fonts.load('40px AB');logo=await new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.src='logo-color.png'});unoT.up(1);ltT.up(1);
 // miniaturas del teléfono: cuadros reales de las maquetas
 ITEM.slice(0,6).forEach(q=>{estado(q.a+.4);tarima.visible=false;piso.visible=false;cam.clearViewOffset();const d=PC?26:44;cam.position.set(d*.4,2.5+d*.45,d*.8);cam.lookAt(0,2.6,0);cam.updateMatrixWorld();R.render(S,cam);const c=cv(300,300),l=Math.min(W,H)*(PC?1:.95);c.getContext('2d').drawImage(gl,(W-l)/2,(H-l)/2,l,l,0,0,300,300);mini.push(c)});piso.visible=true;
 {estado(0);cam.clearViewOffset();const d=PC?62:58;cam.position.set(d*.24,d*.6,3+d*.75);cam.lookAt(0,1.5,3);cam.updateMatrixWorld();R.render(S,cam);const c=cv(540,1080),h=H,l=h/2,x=c.getContext('2d');x.drawImage(gl,(W-l)/2,0,l,h,0,0,540,1080);mini.lote=c}
 return 1})();
window.shot=t=>{pintar(t);return cvs.toDataURL('image/jpeg',.92)};window.X={cvs,g,estado,cam,R,S,gl,fondo,rot,at,logo:()=>logo,W,H,PC,RED,V,BETO,vPose,pose,pro,cota,TSU};
