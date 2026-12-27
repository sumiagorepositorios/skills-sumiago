// Día 121 — Este terreno no es para una sola casa. Una escena por frase de guion.json
import {T,m,box,rbox,cyl,sph,G,pos,cv,rr,Tex,plane,apto,terreno,finca,granja,phoneB,car,coin} from './props.js';
import {cap,per,pose} from './per.js';
import {fus,hull,suelo,at as P_,motas,rejilla,ven,pta,maceta,arbol,local1,local2,casita,casota,escoba,cubo,jardin,barrio,vaca,vPose,moto,articulos,letreroT,rn} from './mundo.js';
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
add(LOT,barrio());
add(LOT,P_(suelo(12.1,25,30,'#b98f63',['#a27a50','#cfa678','#ad8459'],motas(900,['#8f6a45','#d9b98f','#9c9c94'],.09)),0,.03,0));
const MZ=z=>12.5-z; // metros desde la calle -> z
const fr=[['#ef8a4c',0,6],['#5fb0a6',6,17],['#eabf4d',17,25]].map(([c,a,b])=>{const o=suelo(12,b-a,20,c,['#ffffff',c,'#00000022']);o.geometry.translate(6,0,0);o.position.set(-6,.05,MZ((a+b)/2));add(LOT,o);return o});
const lin=[6,17].map(d=>{const o=box(12,.05,.16,'#fff',6,0,0);const g=G(o);g.position.set(-6,.08,MZ(d));return add(LOT,g)});
const C1=add(LOT,casota()),L1=add(LOT,local1()),L2=add(LOT,local2()),J=add(LOT,jardin());C1.position.set(0,0,2.4);L1.position.set(-1.5,.02,9.5);L2.position.set(-1.5,3.2,9.5);J.position.set(-2,0,.75);
const CA=[['#ec938d','#1f7f86'],['#f7dc92','#b03a34'],['#93cfb2','#6b4326']].map(([c,p],i)=>{const o=casita(c,p);o.position.set(-4+i*4,0,-7);return add(LOT,o)});
const CZ=[-10,-7];
// tiras angostas
const tiras=[-5.42,5.42].map(x=>{const o=box(1.12,.04,15,m('#e2453f'),x,.07,2.4);o.receiveShadow=true;return add(LOT,o)});
const esc1=add(LOT,fus(G(pos(escoba(),-5.55,0,9.3).rotateZ(.12),pos(escoba(),5.5,0,9.2).rotateZ(-.1),pos(cubo(),5.35,0,8.3))));
const cub1=add(LOT,fus(G(pos(cubo(),-5.4,0,8.2))));
// acceso
const mur=add(LOT,fus(G(box(3,2.3,.3,'#b3aca2',4.5,1.15,12.35),box(3,.14,.42,'#d6cfc4',4.5,2.36,12.35))));
const adoq=suelo(2.9,8,60,'#b9a48c',['#a08a72','#d1bfa8'],rejilla(.5,.28,'#8d7862',1));adoq.geometry.translate(0,4,0);adoq.position.set(4.5,.075,14.5);add(LOT,adoq);
const PAT=suelo(12,11,30,'#cfcac3',['#b9b3aa','#e4dfd8'],rejilla(2,2,'#b0a99f'));PAT.position.set(0,.065,MZ(11.5));add(LOT,PAT);
const port=[-1,1].map(s=>{const q=new T.Group();for(let i=0;i<7;i++)q.add(box(1.36,.24,.08,'#8a5a36',-s*.7,.35+i*.3,0));q.add(box(.1,2.3,.12,'#2b2d36',-s*.04,1.2,0),box(.1,2.3,.12,'#2b2d36',-s*1.38,1.2,0),box(1.42,.1,.12,'#2b2d36',-s*.7,2.32,0),box(1.42,.1,.12,'#2b2d36',-s*.7,.16,0));const o=fus(q);o.position.set(4.5+s*1.42,.05,12.4);return add(LOT,o)});
const pil=add(LOT,fus(G(box(.32,2.7,.32,'#b5573f',6.02,1.35,12.4),box(.4,.12,.4,CRR(),6.02,2.74,12.4))));function CRR(){return'#fbf1dc'}
// puestos de estacionamiento 2.5 x 5
const PX=[-6,-3.5,-1,1.5],ptos=PX.map(x=>{const o=box(.12,.04,5,'#fff',0,0,-2.5);const g=G(o);g.position.set(x+(x===-6?.12:0),.1,6.45);return add(LOT,g)}),ptoF=(()=>{const g=G(box(7.5,.04,.12,'#fff',3.75,0,0));g.position.set(-6,.1,1.5);return add(LOT,g)})();
const plus=add(LOT,fus(G(...[[5.3,3.6],[5.4,-3.2],[5.35,0]].map(([x,z])=>pos(maceta(x,.05,z,1.25),x,.05,z)))));
const AUTO=add(LOT,hull(car(),.03));const autoB=(()=>{const c=car();c.traverse(o=>{if(o.isMesh&&o.material===m('#e10600'))o.material=m('#f7f7f4')});return add(LOT,hull(c,.03))})();const autoC=(()=>{const c=car();c.traverse(o=>{if(o.isMesh&&o.material===m('#e10600'))o.material=m('#4f7fd6')});return add(LOT,hull(c,.03))})();
const V=vaca();S.add(V);
const BETO=per({ropa:'#17a86b',est:4,pelo:'#2a1a12',piel:'#c98f68',cel:0});hull(BETO,.024);S.add(BETO);
const mon=[];for(let i=0;i<15;i++){const c=coin();c.rotation.x=PI/2;mon.push(add(LOT,G(c)))}
const cor=(()=>{const s=new T.Shape();s.moveTo(0,-.9);s.bezierCurveTo(-1.5,.1,-.9,1.1,0,.4);s.bezierCurveTo(.9,1.1,1.5,.1,0,-.9);return new T.ExtrudeGeometry(s,{depth:.3,bevelSize:.1,bevelThickness:.1,bevelSegments:3})})();const cors=[];for(let i=0;i<18;i++){const o=G(new T.Mesh(cor,m(['#ff2e55','#ff6f91','#ffcf3a'][i%3],'#40000e')));cors.push(add(LOT,o))}
// ================= CUARTO =================
const cuarto=(()=>{const g=G(box(7,.2,6,'#d9a878',0,-.1,0),box(7,4.4,.2,'#9ccfb4',0,2.2,-3),box(.2,4.4,6,'#8bc0a5',-3.5,2.2,0),box(7,.3,.1,'#fff',0,.15,-2.86),box(1.7,3.2,.9,'#9b6238',-2.45,1.6,-2.4),box(.06,3,.05,'#5d3b26',-2.45,1.6,-1.93),box(.1,.5,.08,'#ffcf4a',-2.62,1.6,-1.9),box(.1,.5,.08,'#ffcf4a',-2.28,1.6,-1.9),box(2.3,2.1,.12,'#fff',1.3,2.5,-2.87),box(1.5,.1,1.1,'#a56a3c',1.75,.85,.2),...[[1.15,-.2],[2.35,-.2],[1.15,.6],[2.35,.6]].map(([x,z])=>box(.1,.8,.1,'#7c4d2a',x,.4,z)),box(1,.7,.05,'#ffcf4a',-.9,2.9,-2.86),box(.8,.5,.07,'#e5322d',-.9,2.9,-2.86),cyl(.38,.3,.06,'#fff',1.45,.93,.25),sph(.17,'#52b562',1.4,1.02,.25),sph(.13,'#7bd06a',1.56,1,.3));for(let i=0;i<9;i++)g.add(box(.02,.01,6,'#b98552',-3+i*.75,.01,0));return add(INT,fus(g))})();
const vid=new T.Mesh(new T.PlaneGeometry(2.05,1.85),new T.MeshBasicMaterial({color:'#3a2a2a'}));vid.position.set(1.3,2.5,-2.79);INT.add(vid);INT.add(fus(G(box(.09,1.9,.05,'#fff',1.3,2.5,-2.77),box(2.05,.09,.05,'#fff',1.3,2.5,-2.77))));
const lad=new T.Group();for(let i=0;i<5;i++)for(let j=0;j<4+i%2;j++){const e=i%2&&(j===0||j===4),x=i%2?(j===0?.395:j===4?2.205:.52+j*.52-.26):.55+j*.5;lad.add(box(e?.22:.46,.33,.02,i%2^j%2?'#8d4636':'#7a3a2c',x,1.74+i*.38,-2.785))};lad.children.forEach(o=>o.receiveShadow=false);INT.add(lad);
const velaG=add(INT,G(cyl(.09,.1,.45,'#fff3d8',2.1,1.12,.1),cyl(.2,.2,.04,'#c9ccd4',2.1,.92,.1)));const llama=add(INT,new T.Mesh(new T.SphereGeometry(.09,12,10),new T.MeshBasicMaterial({color:'#ffb52e'})));
const rayo=(()=>{const q=new T.BufferGeometry(),a=[.3,3.4,-2.75],b=[2.3,3.4,-2.75],c=[2.3,1.6,-2.75],d=[.3,1.6,-2.75],o=v=>[v[0]-1.9,.02,v[2]+3.2+(v[1]-1.6)*1.1],F=[a,b,o(b),a,o(b),o(a),d,a,o(a),d,o(a),o(d),b,c,o(c),b,o(c),o(b)];q.setAttribute('position',new T.BufferAttribute(new Float32Array(F.flat()),3));return add(INT,new T.Mesh(q,new T.MeshBasicMaterial({color:'#fff6b8',transparent:true,opacity:.2,side:2,depthWrite:false})))})();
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
 if(s.p==='vi'){const o=s.n*b;const pag=(y,c1,c2,k)=>{g.save();g.translate(0,y);const q=g.createLinearGradient(0,0,0,b);q.addColorStop(0,c1);q.addColorStop(1,c2);g.fillStyle=q;g.fillRect(0,0,a,b);if(k&&mini.lote)g.drawImage(mini.lote,0,0,a,b);if(!k){X9(g,'Otro video…',a/2,b/2,56,'#fff')}else{rr(g,24,60,a-48,150,24,'rgba(27,20,32,.78)');X9(g,'TERRENO 12 × 25',a/2,110,46,'#fff','center','AB',400);X9(g,'5 espacios en 1',a/2,166,36,'#ffd23f','center','AB',400);X9(g,'@sumiagolatam',30,b-150,36,'#fff','left');}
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
// ================= TIEMPOS =================
const T0=.78,TE=A('error')-.12,TPA=A('pancha')-.12,TEN=w('pancha','entra')-.15,TAT=w('pancha','atascó')-.05,TPT=A('partes')-.28,TLC=A('local')-.1,TCS=w('local','encima')-.05,TAC=A('acceso')-.1,TLA=w('acceso','con',1)-.1,TPO=A('patio')-.12,TES=w('patio','pancha')-.1,TNO=w('patio','puede')-.35,TFA=w('patio','faltaban')-.1,TLK=A('like')-.15,TCA=A('casas')-.12,TMU=w('casas','pegadas')-.1,TOS=w('casas','quedan')-.05,TSE=w('casas','sepáralas')-.1,TLZ=w('casas','entra')-.05,TSU=A('suma')-.12,TAR=w('suma','tres')-.1,TLL=w('suma','un')-.1,TTC=w('suma','tu')-.15,TTO=w('suma','todo')-.12,TV=A('venta')-.2,TSI=ITEM[0].a,TPF=w('venta','no')-.12,TEQ=w('venta','para')+.05,TD=A('drop')-.15,TEJ=w('drop','todo')-.25,TU=A('uno')-.15,TC=A('cta')-.18,TVI=w('cta','antes')-.15,TLO=A('loop')-.32;
const enLote=t=>t<TOS||(t>=TSE&&t<TLZ)||(t>=TSU&&t<TSI),enInt=t=>(t>=TOS&&t<TSE)||(t>=TLZ&&t<TSU);
// ================= CÁMARA: tomas [inicio, desde[x,y,z,giro,altura,dist], hasta, factorPC] =================
const TOM=[[-3,[-1.2,2.6,-2.2,.34,.76,68],[-1.2,2.6,-2.2,.29,.76,66],1.02],
[T0,0,[0,1.8,-2.6,.07,.96,62],1.0,.8],[1.9,0,[0,1.8,-2.6,-.04,.93,60],1.0,TE-1.9],
[TE,0,[0,.5,2,.22,.72,54],1.0,1],[w('error','lados')-.5,0,[-3.6,1,8.6,.12,.72,26],.7,.7],[w('error','quedan'),0,[3.6,1,8.4,-.12,.72,25],.7,1.6],[w('error','solo')-.1,[-5.4,.9,9,.12,.4,12],[-5.4,.9,9,.2,.42,10],.8],
[TPA,[-3.9,1.3,14.4,.25,.16,18],[-4.3,1.5,13.6,.12,.14,14],.9],[TEN,0,[-4.9,1.2,11.6,.2,.3,13],.9,.6],[TAT,0,[-5.3,1.2,10.6,.3,.34,9],.95,.35],
[TPT,[0,-.5,0,.05,.95,56],[0,-.5,0,.0,.93,53],1.12],[w('partes','calle')-.2,0,[0,0,8,.18,.7,34],1.3,.6],[w('partes','hasta'),0,[0,0,-6,.1,.8,40],1.35,.9],
[TLC,[-1.2,2,10,.3,.35,33],[-1.2,2,10.4,.12,.24,27],.85],[TCS,0,[-1.4,4,9.6,.36,.5,29],.85,.9],
[TAC,[.6,1.6,14.5,.42,.32,31],[1.2,1.4,14.5,.3,.3,28],.85],[TLA,0,[3.6,.8,8.6,.16,.72,36],.85,.9],[w('acceso','de')-.1,0,[3.9,.5,6,.06,.82,34],.85,1.3],
[TPO,[-1.4,0,1.4,2.62,.8,36],[-1.6,0,2.4,2.72,.84,30],.86],[w('patio','cada')-.2,0,[-2.2,0,4,2.86,.86,23],.86,.7],[TES,0,[-1.4,.6,2.6,2.66,.6,27],.86,.7],[TNO,0,[-2.2,1.2,2.6,2.5,.42,20],.88,.5],[TFA,0,[-1,0,1,2.62,.86,34],.86,.9],
[TLK,[-2.35,1.5,-.4,2.9,.2,19],[-2.35,1.7,-.4,3.0,.18,17],.95],
[TCA,[0,2,-7.5,.3,.5,38],[0,2,-7.5,.16,.46,33],.85],[TMU,0,[0,1.5,-10,PI-.62,.78,34],.86,.8],
[TOS,[.35,1.6,-.6,.14,.12,15.5],[.6,1.5,-.4,.05,.1,12.5],.8],
[TSE,[0,1.2,-10.4,PI-.62,.8,32],[0,1.2,-10.2,PI-.72,.86,29],.88],
[TLZ,[.6,1.6,-.6,.02,.13,13],[.4,1.7,-.6,.16,.13,14.5],.8],
[TSU,[0,2,-3,.34,.6,48],[0,2,-4,.34,.6,45],.82],[TAR,0,[0,2.6,-6.6,.2,.42,33],.86,.65],[TLL,0,[-1.4,1.6,11,.16,.24,25],1.1,.65],[TTC,0,[-1.6,4.6,9.6,.36,.42,24],.85,.5],[TTO,0,[-1.0,1.6,-.6,.36,.76,64],1.04,.9],
[TV,[-.2,4.6,11.4,.25,.2,14],[-.1,4.7,11.4,.05,.14,11],.9],
[TSI,[0,3.6,0,.5,.36,40],[0,3.6,0,-.35,.34,39],.72],
[TPF,[0,6.7,0,.25,.1,38],[0,6.35,0,.06,.08,35],1.0],[TEQ,0,[0,6,0,-.12,.16,42],1.0,.6],
[TD,[0,6.7,0,-.25,.1,37],[0,6.35,0,-.06,.08,34],1.0],[TEJ,0,[0,4.6,-6,.0,.42,53],1,.9],
[TU,[0,6,0,-.3,.12,41],[0,6.2,0,.12,.14,37],1.12],
[TC,[0,6.7,0,.25,.09,37],[0,6.35,0,.08,.08,35],1.0],[TVI,0,[0,6.35,0,-.06,.08,34.5],1.0,1],[D+9,0,[0,0,0,0,.5,40],1,1]];
function camara(t){let i=TOM.findLastIndex(k=>t>=k[0]);const q=TOM[i],fin=TOM[i+1][0],prev=j=>TOM[j][2];let v,k;if(q[1])k=(t-q[0])/((i===0?T0:fin)-q[0]),v=q[1].map((x,j)=>lp(x,q[2][j],i===0?cl(k):1-(1-k)**1.8));else{const a=prev(i-1);k=sm((t-q[0])/(q[4]||.7));v=a.map((x,j)=>lp(x,q[2][j],k));const e=Math.max(0,t-q[0]-(q[4]||.7));v[5]*=1-e*.008}
 if(PC){v=[...v];const h=t<0?1:1-ea(t,TE-.05,.7);v[2]+=3.6*h;v[1]-=.9*h;v[1]-=2*(ea(t,TLL,.6)-ea(t,TTC,.5))}const f0=!q[1]?lp(TOM[i-1][3],q[3],k):q[3],d=v[5]*(PC?f0*.8:1),az=v[3]+sn(t*.8*(2*PI/ (D*.8/ (2*PI*0+11.46))) *0)*0,el=v[4];cam.position.set(v[0]+d*cs(el)*sn(az),v[1]+d*sn(el),v[2]+d*cs(el)*cs(az));cam.lookAt(v[0],v[1],v[2]);cam.setViewOffset(W,H,0,PC?-H*.05:-H*.05,W,H);cam.updateMatrixWorld()}
// ================= ESTADO =================
const ruta=(t,K)=>{let i=K.findLastIndex(k=>t>=k[0]);i=cl(i,0,K.length-2);const a=K[i],b=K[i+1],k=ea(t,a[0],b[0]-a[0]);return a.map((x,j)=>lp(x,b[j],k))};
const RAC=[[TAC-.2,-16,17.2,0],[TAC+2,-1.5,17.2,0],[TLA+.5,-1.5,17.2,0],[TLA+1.0,3.2,16.6,.5],[TLA+1.45,4.5,13.6,PI/2],[TPO,4.5,3,PI/2]];
const EST=[[TES-.3,6.5,-1.6,PI],[TES+.35,1,-1.7,PI+.0],[TES+.75,-2.1,-.2,PI*1.42],[TNO-.35,-2.25,3.85,PI*1.5],[TNO+3,-2.25,3.85,PI*1.5]];
const SAL=[[TFA,-2.25,3.85,PI*1.5],[w('patio','libres'),-2.25,3.85,PI*1.5],[w('patio','girar')-.1,-2.0,-1.0,PI*1.62],[TLK+.4,.6,-1.5,PI*2]];
function lote(t){const fin=t<T0+.4||t>=TSU,k0=t<T0+.4?1-ea(t,T0,.38):1;
 const obra=(a)=>fin?k0:t>=a?pop(t,a,.55):0;
 // terreno
 fr.forEach((o,i)=>{const k=fin?0:ea(t,TPT+.55+i*.42,.45);o.visible=k>0&&!(i===1&&t>=TPO);o.scale.x=Math.max(.001,k)});lin.forEach((o,i)=>{const k=fin?0:ea(t,TPT+.75+i*.42,.5);o.visible=k>0&&!(i===0&&t>TPO);o.scale.x=Math.max(.001,k)});
 const cz=t>=TE&&t<TPT;C1.visible=cz;if(cz){const u=pr(t,TE,.4);C1.position.y=(1-u*u)*22;const q=t-TE-.4;C1.scale.set(1+(q>0?.05*Math.exp(-7*q)*sn(q*26):0),1-(q>0?.12*Math.exp(-7*q)*sn(q*26):0),1)}
 const ti=ea(t,w('error','lados')-.1,.4);tiras.forEach(o=>{o.visible=cz&&ti>0;o.scale.x=Math.max(.01,ti)});esc1.visible=cub1.visible=cz&&t>w('error','quedan')-.2;
 crece(L1,obra(TLC+.1));crece(L2,obra(TCS));L2.position.y=3.2*(fin?k0:1);
 const a0=TLA+.05;mur.visible=!fin&&t<a0+.5&&t>=TLC;mur.position.y=-ea(t,a0,.45)*2.6;const ad=fin?k0:ea(t,a0+.15,.9);adoq.visible=ad>.01;adoq.scale.y=Math.max(.01,ad);
 const po=fin?.0:ea(t,a0+.35,.5)-ea(t,TLA+1.5,.4)*0;port.forEach((o,i)=>{o.visible=fin?k0>.6:t>a0+.2;const s=i?1:-1;o.rotation.y=s*lp(0,1.45,fin?1:po);o.scale.y=fin?Math.max(.01,k0):Math.max(.01,ea(t,a0+.1,.3))});pil.visible=fin?k0>.6:t>a0+.2;
 PAT.visible=(fin&&k0>.02)||t>=TPO;const lp0=(i)=>fin?k0:ea(t,TPO+.75+i*.16,.4);ptos.forEach((o,i)=>{const k=lp0(i);o.visible=k>.01;o.scale.z=Math.max(.01,k)});{const k=lp0(1);ptoF.visible=false}
 plus.visible=fin?k0>.5:t>=TCA;
 J.visible=!fin&&t>=TES+.2&&t<TFA+.8;if(J.visible){const k=pop(t,TES+.75,.3),b=pr(t,TFA+.05,.6);J.position.set(-2,-b*b*2.4+(1-pr(t,TES+.75,.25))*6,-.25);J.visible=t>TES+.75}
 // casitas
 const cz1=t>=TSE?lp(CZ[0],CZ[1],ea(t,TSE+.35,.9)):t>=TCA&&t<TSE?CZ[0]:CZ[1],pal=['tres','casitas','dos'];CA.forEach((o,i)=>{o.position.z=cz1;crece(o,fin?k0:t>=TCA?pop(t,w('casas',pal[i])-.12,.5):0)});
 // carros
 vis(autoB,fin?k0>.9:t>=TCA,.95);autoB.position.set(-4.75,.06,4);autoB.rotation.y=PI/2;
 {const x=((t*4.2+30)%60)-30;autoC.position.set(x,0,21.6);autoC.rotation.y=0;autoC.scale.setScalar(.95);autoC.visible=t<TPA||t>=TPT}
 AUTO.visible=false;let q=null;if(t>=TAC&&t<TPO)q=ruta(t,RAC);if(t>=TES-.3&&t<TFA)q=ruta(t,EST);if(t>=TFA&&t<TCA)q=ruta(t,SAL);if(fin)q=[0,-2.25,3.9,PI/2*3];if(t>=TCA&&t<TSU)q=[0,-2.25,3.9,PI*1.5];
 if(t>=TLK&&t<TCA)q=[0,1.7,-1.5,PI*2.06];
 if(q&&k0>.9){AUTO.visible=true;AUTO.scale.setScalar(.95);let e=0;if(t>=TNO-.1&&t<TFA)e=sn((t-TNO)*15)*.22*Math.exp(-(t-TNO)*1.1);AUTO.position.set(q[1],.06,q[2]+e);AUTO.rotation.y=q[3]}
 V.visible=BETO.visible=false;
 const enCarro=(o={})=>{V.visible=true;V.scale.setScalar(.92);V.rotation.set(0,AUTO.rotation.y+PI/2,0);V.position.set(AUTO.position.x-cs(AUTO.rotation.y)*.25,.95+Math.abs(sn(t*9))*.03,AUTO.position.z+sn(AUTO.rotation.y)*.25);vPose(V,t,o)};
 const beto=(x,y,z,ry,o,s=.78)=>{BETO.visible=true;BETO.scale.setScalar(s);BETO.rotation.y=ry;pose(BETO,o);BETO.position.set(x,y+(o.y||0),z)};
 const vac=(x,y,z,ry,o,s=1)=>{V.visible=true;V.scale.setScalar(s);V.rotation.set(0,ry,0);V.position.set(x,y,z);vPose(V,t,o)};
 const sal=Math.abs(sn(t*6.5))*.4;
 if(t<T0+.4){if(k0>.5){beto(1.6,3.4,11.7,.2,{a:.3,b:2.5+sn(t*9)*.25});vac(.0,3.4,11.6,.25,{gesto:0},.72)}}
 else if(t<TE){beto(-4.6,.05,11.4,.35,{a:1.3+sn(t*3)*.1,b:.3,look:.4})}
 else if(t<TPA){const s=t>w('error','quedan');beto(s?-3.9:0,.05,s?11.1:11.6,s?-.4:.1,s?{a:1.7,b:.3,look:-.5,tilt:.1}:{a:2.5,b:2.5,y:t<TE+1.6?sal:0});}
 else if(t<TPT){beto(-3.1,.05,12.2,-.25,t<TEN?{a:1.6+sn(t*5)*.2,b:.3,look:-.3}:t<TAT?{a:.3,b:.3,look:-.8}:{a:2.4,b:2.4,look:-.7,tilt:.15});
  if(t<TEN)vac(lp(-1.5,-5,ea(t,TPA,1.5)),.05,lp(17.2,14.4,ea(t,TPA,1.5)),lp(-.9,.25,ea(t,TPA+1.1,.6)),{walk:t<TPA+1.5?t*2:0,gesto:t>TPA+1.6?0:0,look:0,habla:0},1.02);
  else{const u=ea(t,TEN,TAT-TEN),q=t-TAT,e=q>0?Math.exp(-3*q):0;vac(-5.42+(q>0?sn(t*30)*.035:0),.05,lp(14.4,10.15,u),lp(.25,PI,ea(t,TEN,.35)),{walk:t*2.6,gesto:1,cola:q>0?3:1},1.02);if(q>0)V.scale.set(1.02*(1-.1*e),1.02*(1+.12*e),1.02)}}
 else if(t<TLC){const u=ea(t,TPT+.5,1.4);beto(lp(-5.4,5.2,u),.06,MZ(6)+.6,PI/2,{walk:t*2,a:.3,b:1.2,bb:.6})}
 else if(t<TAC){beto(t<TCS?2.4:-.4,t<TCS?.05:3.4,t<TCS?13.4:11.6,.1,{a:2.5,b:t<TCS?.3:2.5,y:sal*.5})}
 else if(t<TPO){enCarro({gesto:t<TLA?2:0});beto(2.2,.05,13.6,.3,t<TLA?{a:.3,b:1.5}:{a:.3,b:2.5+sn(t*8)*.3})}
 else if(t<TLK){beto(3.2,.05,.6,-2.2,t<TES?{a:1.5,b:.3}:t<TFA&&t>TNO?{a:2.2,b:2.2,tilt:.2}:{a:.3,b:2.3+sn(t*8)*.3});if(AUTO.visible)enCarro({gesto:t>=TNO-.3&&t<w('patio','seis')?1:t<TNO?0:0})}
 else if(t<TCA){const j=t>w('like','dale')-.1;beto(-3.4,.05,-1.2,PI-.15,{a:j?2.6:.3,b:2.6,y:j?sal:0},1);vac(-1.3,.05+(j?sal*.8:0),-1.3,PI+.1,{gesto:j?3:0,habla:1},1.15)}
 else if(t<TSE){beto(-1.2,.05,-3.4,PI-.9,{a:2.4,b:.3})}
 else if(t<TSU){beto(5,.05,-10.9,2.6,{a:.3,b:1.6,look:.2})}
 else if(t<TV){beto(1.6,3.4,11.7,.2,t>TTC?{a:2.5,b:2.5,y:sal*.6}:{a:.3,b:1.2});vac(0,3.4,11.6,.25,{gesto:0},.72)}
 else{beto(1.0,3.4,11.5,.02,{a:.3,b:2.4+sn(t*9)*.3},.9);vac(-.9,3.4,11.3,.12,{gesto:t>w('venta','quedaste')?3:0,habla:t<w('venta','aquí')+.3},.95)}
 mon.forEach((o,i)=>{const u=(t-TAR)*.75-(i/3|0)*.16,b=u>0&&u<1&&t<TLL;vis(o,b,.75*Math.min(1,u*7));if(b){o.position.set(-4+(i%3)*4+sn(i*3)*.8,6.4+sn(PI*u)*3.2,-6);o.rotation.y=t*6+i}});
 cors.forEach((o,i)=>{const u=(t-w('like','like')+.1)*.75-i*.035,b=u>0&&u<1&&t<TCA;vis(o,b,(.26+cr[i][0]*.24)*Math.min(1,u*8)*(1-u*.3));if(b){o.position.set(-2.2+(cr[i][1]-.5)*6,1+u*6,-1.6-cr[i][2]*1.6);o.rotation.set(0,PI+sn(t*3+i)*.6,sn(t*2+i)*.25)}})}
function cuartoE(t){const luz=t>=TLZ,k=luz?ea(t,TLZ+.05,.4):0;hemi.intensity=lp(.32,1.75,k);sun.intensity=lp(.0,1.7,k);const fl=1+sn(t*21)*.09+sn(t*13)*.07;rel.intensity=0;vela.intensity=lp(26*fl,0,k);vela.position.set(2.1,1.75,.5);velaG.visible=true;llama.visible=k<.5;llama.position.set(2.1,1.46+sn(t*18)*.01,.1);llama.scale.set(1,1.7*fl,1);vid.material.color.set(luz?'#bdeaff':'#241a22');lad.visible=!luz;lad.children.forEach(o=>{});rayo.visible=luz;rayo.material.opacity=.24*k;
 V.visible=true;V.scale.setScalar(1.05);V.rotation.set(0,luz?.12:.55,0);V.position.set(luz?-.5:-.35,.02+(luz?Math.abs(sn(t*6.5))*.16:0),.1);vPose(V,t,luz?{gesto:t>TLZ+.5?3:0,look:0}:{gesto:2,look:.1,tilt:.12,cola:.3});BETO.visible=false}
function vitrina(t){V.visible=BETO.visible=false;const it=t<TPF;tarima.visible=it;ITEM.forEach((q,i)=>{const b=ITEM[i+1]?ITEM[i+1].a:TPF;vis(q.o,t>=q.a&&t<b,q.s*(i===0&&0?1:.55+.45*pop(t,q.a,.3)));q.o.rotation.y=-.35+(t-q.a)*.55});
 const pf=t>=TPF&&t<TD,dr=t>=TD&&t<TU,un=t>=TU&&t<TC,ct=t>=TC;
 vis(tel,pf||dr||ct,pop(t,pf?TPF:dr?TD:TC,.45));const pan=pf?['pf',t>w('venta','clic')&&t<w('venta','clic')+.35,0]:dr?['dr',t>w('drop','dropshipping')-.1,0]:t<TVI?['pf',t>w('cta','perfil')-.1&&t<w('cta','perfil')+.3,0]:['vi',0,Math.round(desl(t)*100)/100];if(tel.visible)tel.userData.tx.up(pan.join('|'),{p:pan[0],on:pan[1],n:pan[2]});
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
 const uc=t-TU-.2;conf.visible=un&&uc>0;if(conf.visible){for(let i=0;i<170;i++){const c=cr[i],y=11+c[0]*8-uc*(2.8+c[1]*2.4);VV.set((c[2]-.5)*18+sn(t*2+i)*.4,y<.05?-40:y,(c[3]-.5)*9+1);EU.set(t*4+i,t*3+i*2,i);QQ.setFromEuler(EU);conf.setMatrixAt(i,M4.compose(VV,QQ,V1))}conf.instanceMatrix.needsUpdate=true}}
// el dedo intenta pasar el video: dos amagos y uno casi completo
const desl=t=>{const a=w('cta','pases')-.1,b=w('cta','no')-.1;return .2*sn(PI*pr(t,a,.6))+.42*sn(PI*pr(t,b,.75)*.999)};
function estado(t){const l=enLote(t),i=enInt(t);LOT.visible=l;INT.visible=i;SHOW.visible=!l&&!i;hemi.intensity=2.05;sun.intensity=2.25;vela.intensity=0;rel.intensity=.55;S.fog.near=l?85:900;S.fog.far=l?190:1000;if(l)lote(t);else if(i)cuartoE(t);else vitrina(t);camara(t)}
// ================= CAPA 2D =================
const cvs=cv(W,H),g=cvs.getContext('2d',{willReadFrequently:true});
const hx=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)),mz=(a,b,k)=>{const x=hx(a),y=hx(b);return`rgb(${x.map((v,i)=>Math.round(lp(v,y[i],k)))})`};
function fondo(t){if(enLote(t)){const q=g.createLinearGradient(0,0,0,H*.6);q.addColorStop(0,'#5fb4e6');q.addColorStop(1,'#d3eef7');g.fillStyle=q;g.fillRect(0,0,W,H);return}if(enInt(t)){g.fillStyle=t<TLZ?'#17131c':'#cfeadb';g.fillRect(0,0,W,H);return}
 let c1,c2;const it=ITEM.findLast(q=>t>=q.a);if(t<TPF){c1=it.c1;c2=it.c2}else[c1,c2]=t<TD?['#fff0b8','#ff9b3d']:t<TEJ?['#d6ffe2','#1fae69']:t<TU?['#cfe4ff','#4a7bf0']:t<TC?['#fff3b0','#ff8a2b']:['#d2f3ff','#2f8df2'];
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
const ROT=[[TLC+.3,TCS,'LOCAL'],[w('local','casa')-.1,TAC-.1,'TU CASA ARRIBA'],[TAC+.5,TLA,'¿POR DÓNDE ENTRA?'],[TLA+.1,w('acceso','de')-.1,'ENTRADA'],[w('patio','estacionamiento')-.1,w('patio','cada')-.1,'ESTACIONAMIENTO'],[TNO+.1,TFA,'¡ATRAPADA!',1],[w('patio','libres')-.1,TLK-.05,'ESPACIO PARA GIRAR'],[w('like','dale')-.1,TCA,'DALE LIKE'],[TMU+.2,TOS,'SIN LUZ ATRÁS',1],[TLZ+.1,TSU,'PATIO DE LUZ'],[TAR,TLL,'3 ARRIENDOS'],[TLL,TTC,'1 LOCAL'],[TTC,TTO,'TU CASA'],[TTO+.1,TV,'TODO EN 1 TERRENO'],[w('venta','clic')-.35,TEQ,'ENLACE EN MI PERFIL'],[TEQ+.2,TD-.05,'MI EQUIPO TE AYUDA'],[w('drop','dropshipping')-.15,TEJ,'ACTIVA DROPSHIPPING'],[w('drop','ejército')-.1,TU-.05,'¡TODO UN EJÉRCITO!'],[w('uno','número')-.1,TC-.05,'RED SOCIAL DE NEGOCIOS N.º 1'],[w('cta','ve')-.05,TVI,'ENLACE EN MI PERFIL'],[w('cta','pases')-.2,TLO,'¡NO PASES EL VIDEO!',1]];
function rotulo(t){const r=ROT.find(r=>t>=r[0]&&t<r[1]);if(r)rot(r[2],W/2,YR,PC?74:82,r[3]?'#ff6a5e':'#ffd23f',.7+.3*pop(t,r[0],.22));if(!enLote(t)&&!enInt(t)&&t<TPF){const q=ITEM.findLast(q=>t>=q.a);rot(q.n,W/2,PC?H*.9:H*.79,PC?120:140,'#fff',.75+.25*pop(t,q.a,.2))}}
function cota(a,b,s,t,t0,sz=78,off=0){const k=ea(t,t0,.45);if(k<=0)return;const p=pro(...a),q=pro(...b),e=[lp(p[0],q[0],k),lp(p[1],q[1],k)],an=Math.atan2(q[1]-p[1],q[0]-p[0]),n=[-sn(an)*24,cs(an)*24];g.lineCap='round';for(const [lw,c] of[[19,'#1d1626'],[9,'#fff']]){g.lineWidth=lw;g.strokeStyle=c;g.beginPath();g.moveTo(...p);g.lineTo(...e);for(const o of[p,e]){g.moveTo(o[0]-n[0],o[1]-n[1]);g.lineTo(o[0]+n[0],o[1]+n[1])}g.stroke()}rot(s,(p[0]+q[0])/2+off,(p[1]+q[1])/2,sz,'#fff',pop(t,t0+.25,.3))}
function globo(s,x,y,k,r=0){at(x,y,k,()=>{g.font=AB(64);const w0=g.measureText(s).width/2+44;g.beginPath();g.ellipse(0,0,w0,74,0,0,7);g.moveTo(-30,60);g.lineTo(-62,128);g.lineTo(16,68);g.fillStyle='#fff';g.strokeStyle='#1d1626';g.lineWidth=16;g.lineJoin='round';g.stroke();g.fill();g.fillStyle='#1d1626';g.textAlign='center';g.textBaseline='middle';g.fillText(s,0,4)},r)}
function titulo(t){const a=t<0?ea(t,-.95,.3):1-ea(t,TE-.2,.2);if(a<=0)return;g.save();g.globalAlpha=a;const y=PC?110:330,s=PC?104:122,d=PC?112:140;const q=g.createLinearGradient(0,0,0,y+d*3);q.addColorStop(0,'rgba(20,14,28,.62)');q.addColorStop(1,'rgba(20,14,28,0)');g.fillStyle=q;g.fillRect(0,0,W,y+d*3);if(PC){rot('ESTE TERRENO NO ES PARA',W/2,y,s,'#fff');rot('UNA SOLA CASA',W/2,y+d,s,'#ff9a3d')}else{rot('ESTE TERRENO',W/2,y,s,'#fff');rot('NO ES PARA',W/2,y+d,s,'#fff');rot('UNA SOLA CASA',W/2,y+d*2,s,'#ff9a3d',1+.05*sn(PI*pr(t,w('gancho','sola'),.4)))}g.restore()}
function hud(t){
 if(t>T0+.25&&t<TE){cota([-5.6,.1,11],[5.6,.1,11],'12 m',t,w('gancho','doce'));cota([4.6,.1,12.2],[4.6,.1,-12.2],'25 m',t,w('gancho','veinticinco'))}
 if(t>w('error','quedan')&&t<w('error','solo')-.1){for(const x of[-5.42,5.42]){const p=pro(x,.6,10.6);if(p[0]>40&&p[0]<W-40)rot('1 m',cl(p[0],100,W-100),p[1]+60,66,'#ff6a5e',pop(t,w('error','pasillos'),.3))}}
 if(t>=TAT&&t<TPT){const p=pro(-5.4,3,10.4);globo('¡MUUU!',cl(p[0]+(PC?190:210),230,W-230),Math.max(PC?300:560,p[1]-30),pop(t,TAT+.05,.25)*(1+.05*sn(t*30)),-.06);for(let i=0;i<5;i++){const u=((t-TAT)*1.6+i*.2)%1,q=pro(-5.4+(i-2)*.35,2.4,10.6);g.fillStyle='#7fd4ff';g.strokeStyle='#1d1626';g.lineWidth=5;g.beginPath();g.ellipse(q[0]+(i-2)*u*60,q[1]-sn(u*PI)*90,9*(1-u*.4),15*(1-u*.4),(i-2)*.4,0,7);g.stroke();g.fill()}}
 if(t>=TPT+.9&&t<TLC)[[3,'1'],[11.5,'2'],[21,'3']].forEach(([d,s],i)=>{const p=pro(0,.1,MZ(d));rot(s,p[0],p[1],150,'#fff',pop(t,TPT+.85+i*.42,.3))});
 if(t>=w('acceso','tres')-.15&&t<TPO)cota([3.1,.2,9.3],[5.95,.2,9.3],'3 m',t,w('acceso','tres')-.15,84);
 if(t>=w('patio','dos')-.2&&t<TES+.1){cota([-3.4,.15,1.0],[-1.1,.15,1.0],'2,5 m',t,w('patio','dos')-.15,66);cota([-3.9,.15,1.6],[-3.9,.15,6.4],'5 m',t,w('patio','cinco')-.15,66)}
 if(t>=TNO&&t<TFA){const p=pro(-2.2,3.6,3.8);globo('¡PIII!',cl(p[0]+150,200,W-200),Math.max(PC?330:640,p[1]-40),pop(t,TNO,.25)*(1+.05*sn(t*26)),.05)}
 if(t>=w('patio','seis')-.15&&t<TLK)cota([1.9,.15,1.4],[1.9,.15,-4.4],'6 m',t,w('patio','seis')-.15,90);
 if(t>=w('casas','tres',1)-.1&&t<TLZ)cota([-1,.15,-12.4],[-1,.15,-9.55],'3 m',t,w('casas','tres',1)-.1,96);
 if(t>=TAR&&t<TLL)CA.forEach((o,i)=>{const p=pro(o.position.x,PC?5.9:7.7,PC?-4.6:-6.2);rot('RENTA',p[0],p[1],PC?56:54,'#fff',pop(t,TAR+.1+i*.13,.3))});
 // flecha al enlace
 if((t>TPF+.5&&t<TEQ)||(t>TC+.6&&t<TVI)){const p=pro(-1.95,5.05,.2),x=p[0]-70-Math.abs(sn(t*7))*26;at(x,p[1],1,()=>{g.beginPath();g.moveTo(60,0);g.lineTo(0,-52);g.lineTo(0,-20);g.lineTo(-62,-20);g.lineTo(-62,20);g.lineTo(0,20);g.lineTo(0,52);g.closePath();g.fillStyle='#ffd23f';g.strokeStyle='#1d1626';g.lineWidth=14;g.lineJoin='round';g.stroke();g.fill()})}}
function esc(t){estado(t);R.render(S,cam);fondo(t);g.drawImage(gl,0,0,W,H);if(enInt(t)&&t<TLZ){const q=g.createRadialGradient(W*.58,H*.58,H*.1,W*.55,H*.55,H*.62);q.addColorStop(0,'rgba(20,12,24,0)');q.addColorStop(1,'rgba(20,12,24,.8)');g.fillStyle=q;g.fillRect(0,0,W,H)}if(!window.NC){hud(t);titulo(t);rotulo(t)}}
const CORT=[TV,TSI,TPF,TD,TU,TC];
function pintar(t){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;
 const k=pr(t,TLO,.42);if(k<1)esc(t);if(k>0){const r=Math.hypot(W,H)*.55*sm(k)+.01;g.save();g.beginPath();g.arc(W/2,H*.5,r,0,7);g.clip();esc(t-D);g.restore();if(k<1){g.beginPath();g.arc(W/2,H*.5,r,0,7);g.lineWidth=20;g.strokeStyle='#fff';g.stroke()}}
 if(!window.NC&&t<TLO)subt(t);
 for(const c of CORT){const u=(t-c+.1)/.2;if(u>0&&u<1){g.fillStyle='#fff';g.globalAlpha=sn(u*PI)*.75;g.fillRect(0,0,W,H);g.globalAlpha=1}}}
window.ready=(async()=>{await Promise.all([500,700].map(x=>document.fonts.load(`${x} 40px Poppins`)));await document.fonts.load('40px P');await document.fonts.load('40px AB');logo=await new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.src='logo-color.png'});letreroT.up(2);unoT.up(1);ltT.up(1);
 // miniaturas del teléfono: cuadros reales de las maquetas
 ITEM.slice(0,6).forEach(q=>{estado(q.a+.4);tarima.visible=false;piso.visible=false;cam.clearViewOffset();const d=PC?26:44;cam.position.set(d*.4,2.5+d*.45,d*.8);cam.lookAt(0,2.6,0);cam.updateMatrixWorld();R.render(S,cam);const c=cv(300,300),l=Math.min(W,H)*(PC?1:.95);c.getContext('2d').drawImage(gl,(W-l)/2,(H-l)/2,l,l,0,0,300,300);mini.push(c)});piso.visible=true;
 {estado(0);cam.clearViewOffset();const d=PC?62:58;cam.position.set(d*.24,d*.67,1+d*.7);cam.lookAt(0,1,1);cam.updateMatrixWorld();R.render(S,cam);const c=cv(540,1080),h=H,l=h/2,x=c.getContext('2d');x.drawImage(gl,(W-l)/2,0,l,h,0,0,540,1080);mini.lote=c}
 return 1})();
window.shot=t=>{pintar(t);return cvs.toDataURL('image/jpeg',.92)};window.X={cvs,g,estado,cam,R,S,gl,fondo,rot,at,logo:()=>logo,W,H,PC,RED,V,BETO,vPose,pose,pro,cota,TSU,TTO};
