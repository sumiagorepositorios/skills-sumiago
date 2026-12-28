// Día 122 — Ocho restaurantes sin cocinar nada. Una escena por frase de guion.json
import {T,m,box,rbox,cyl,sph,G,pos,cv,rr,Tex,plane,phoneB,coin} from './props.js';
import {cap,per,pose} from './per.js';
import {fus,hull,vaca,vPose,rn} from './mundo.js';
import {TX,fusB,rotulo,comida,LOC,ICO,local,banos,mesa,jard,gigante,letrero,arco,barrio2,tierra,plazaP,luces,carro} from './plaza.js';
const PC=window.FMT==='pc',W=PC?1920:1080,H=PC?1080:1920,TL=window.TLD,D=TL.dur,L=Object.fromEntries(TL.L.map(l=>[l.c,l]));
const nm=s=>s.toLowerCase().replace(/[^\p{L}\d]/gu,''),A=c=>L[c].a,w=(c,q,n=0)=>{const r=L[c].w.filter(x=>nm(x[0])===nm(q));if(!r[n])throw Error('palabra '+c+' '+q);return r[n][1]};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lp=(a,b,k)=>a+(b-a)*k,pr=(t,a,d=.5)=>cl((t-a)/d),sm=x=>{x=cl(x);return x*x*(3-2*x)},ea=(t,a,d=.5)=>sm(pr(t,a,d)),bk=x=>x<=0?0:x>=1?1:1+2.7*(x-1)**3+1.7*(x-1)**2,pop=(t,a,d=.45)=>bk(pr(t,a,d)),sn=Math.sin,cs=Math.cos,PI=Math.PI,RED='#e5322d';
const gl=document.createElement('canvas'),R=new T.WebGLRenderer({canvas:gl,antialias:true,alpha:true,preserveDrawingBuffer:true});R.setSize(W,H,false);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.NoToneMapping;
const S=new T.Scene(),cam=new T.PerspectiveCamera(38,W/H,.5,260);const hemi=new T.HemisphereLight('#f7f9ff','#c2aa9c',2.0);S.add(hemi);S.fog=new T.Fog('#bfe3f2',85,190);
const sun=new T.DirectionalLight('#ffeccb',2.3);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);{const c=sun.shadow.camera;c.left=-26;c.right=26;c.bottom=-22;c.top=24;c.near=1;c.far=100;c.updateProjectionMatrix()}sun.shadow.bias=-.0008;sun.shadow.normalBias=.06;sun.position.set(-17,36,24);S.add(sun);
const rel=new T.DirectionalLight('#dfe9ff',.55);rel.position.set(14,18,-26);S.add(rel);
const cal=[[-1.5,9.5],[3.2,-1.5],[-3.2,-7]].map(([x,z])=>{const p=new T.PointLight('#ffb45e',0,26,1.1);p.position.set(x,4.4,z);S.add(p);return p});
const LOT=new T.Group(),SHOW=new T.Group();S.add(LOT,SHOW);const add=(g,o)=>{g.add(o);return o};
const vis=(o,b,s)=>{o.visible=!!b;if(s!==undefined&&b)o.scale.setScalar(Math.max(.001,s))};
// ================= PLAZA =================
add(LOT,barrio2());const TIE=add(LOT,tierra()),PIS=add(LOT,plazaP());
const LUG=[];for(let i=0;i<8;i++){const iz=i<4,j=i%4;LUG.push([iz?-8.2:8.2,7.6-j*4.55,iz?PI/2:-PI/2])}
const LO=LUG.map(([x,z,r],i)=>{const o=local(i);o.position.set(x,.05,z);o.rotation.y=r;return add(LOT,o)});
const BA=add(LOT,banos());BA.position.set(0,.05,-9.1);
const ME=[];for(const z of[6.3,2.7,-.9,-4.5])for(const x of[-2.7,2.7]){const o=mesa(ME.length%3===1?'#f0a800':ME.length%3?'#17a08c':'#e8552d');o.position.set(x,.06,z);o.rotation.y=ME.length*.5;ME.push(add(LOT,o))}
const JA=[[0,4.5],[0,-2.7],[-5,-8],[5,-8]].map(([x,z],i)=>{const o=jard();o.position.set(x,.05,z);return add(LOT,o)});
const LZ=add(LOT,luces()),AR=add(LOT,arco()),GI=add(LOT,gigante()),LE=add(LOT,letrero());AR.position.set(0,.05,9.9);
const CAR=['#e10600','#2f7bff','#ffc72e','#ffffff','#17a86b','#8e5cff','#ff7a3d'].map((c,i)=>{const o=carro(c);o.scale.setScalar(1.08);add(LOT,o);return o});
// gente
const COL=['#e5322d','#2f7bff','#ff4d8d','#8e5cff','#17a86b','#ff8a00','#00a6c8','#ffb300'],PI_=['#ffd9bd','#8a5638','#eab58f','#c98a60','#6b4028','#e6b48c'],PE=['#2a1a12','#15100e','#8a4b1c','#d8a13a','#4a2a1c'];
const gen=(i,sent)=>{const f=i%3===1,o=per({ropa:COL[i%8],falda:!sent&&f,est:f?[2,1,3][i/3|0]:[0,3,5,4][i%4],piel:PI_[i%6],pelo:PE[i%5],cel:0});pose(o,sent?{a:.35,b:.5,bb:1.2,ab:.9}:i%2?{a:.35,b:.9,bb:1.1}:{a:2.55,b:2.65});if(sent){o.userData.l1.rotation.x=o.userData.l2.rotation.x=-1.45}return o};
const MOD=[...Array(9)].map((_,i)=>fusB(gen(i),.03)),SEN=[...Array(9)].map((_,i)=>fusB(gen(i,1),.03));
const chef=i=>{const o=per({ropa:'#ffffff',falda:0,est:[0,4,2,3][i%4],piel:PI_[(i*2+1)%6],pelo:PE[i%5],cel:0});o.userData.cab.add(cyl(.36,.33,.3,'#fff',0,.48,-.04),sph(.4,'#fff',0,.72,-.04));o.add(box(.5,.6,.06,LOC[i%8][1],0,1.05,.36));return o};
const VE=LUG.map(([x,z,r],i)=>{const o=chef(i);pose(o,i%2?{a:.3,b:2.5}:{a:2.5,b:2.5});const f=fusB(o,.03);f.scale.setScalar(.92);const g=G(f);g.position.set(0,.16,.45);LO[i].add(g);return f});
// comensales sentados (4 por mesa, unas vacías) y de pie en la fila
const CM=[];ME.forEach((o,k)=>{for(let j=0;j<4;j++){if((k*3+j)%5===4)continue;const a=o.rotation.y+j*PI/2,p=SEN[(k*4+j*3)%9].clone();p.position.set(o.position.x+sn(a)*1.18,-.12,o.position.z+cs(a)*1.18);p.rotation.y=a+PI;CM.push(add(LOT,p))}});
const FI=[];LUG.forEach(([x,z],i)=>{for(let j=0;j<(i%2?2:1);j++){const p=MOD[(i*2+j*5+1)%9].clone(),s=x<0?1:-1;p.position.set(x+s*(3.05+j*.95),.06,z+(j?.35:-.5));p.rotation.y=x<0?-PI/2:PI/2;FI.push(add(LOT,p))}});
const V=vaca();S.add(V);
const gafas=(()=>{const g=G(rbox(.36,.24,.08,.05,'#15161c',-.23,0,0),rbox(.36,.24,.08,.05,'#15161c',.23,0,0),box(.2,.05,.06,'#15161c',0,.03,0),box(.09,.05,.03,'#7fb6ff',-.3,.05,.045),box(.09,.05,.03,'#7fb6ff',.16,.05,.045));g.position.set(0,.15,.58);return add(V.userData.cb,g)})();
const BETO=per({ropa:'#17a86b',est:4,pelo:'#2a1a12',piel:'#c98f68',cel:0});BETO.userData.cab.add((()=>{const q=G(cyl(.36,.33,.3,'#fff',0,.5,-.04),sph(.4,'#fff',0,.74,-.04));BETO.userData.gorro=q;return q})());hull(BETO,.024);S.add(BETO);
const silla=add(LOT,fus(G(box(1.9,.14,3,'#ffcf3a',0,.55),(()=>{const o=box(1.9,.14,1.7,'#ffcf3a',0,1.05,-1.9);o.rotation.x=.75;return o})(),...[0,1,2].map(i=>box(.3,.16,3,'#fff',-.6+i*.6,.56)),...[[-.8,1.2],[.8,1.2],[-.8,-1.1],[.8,-1.1]].map(([x,z])=>box(.12,.55,.12,'#b0713f',x,.27,z)))));
const llave=(()=>{const c='#ffc22e',a=new T.Mesh(new T.TorusGeometry(.55,.17,12,28),m(c));return add(LOT,fusB(G(a,box(1.9,.28,.24,c,1.45,0),box(.24,.5,.24,c,2.2,-.3),box(.24,.38,.24,c,1.75,-.26)),.05))})();
const mon=[];for(let i=0;i<40;i++){const c=coin();c.rotation.x=PI/2;mon.push(add(LOT,G(c)))}
const humo=[];for(let i=0;i<9;i++){const o=new T.Mesh(new T.SphereGeometry(.4,12,9),new T.MeshLambertMaterial({color:'#ffffff',transparent:true,opacity:.75}));humo.push(add(LOT,o))}
const cor=(()=>{const s=new T.Shape();s.moveTo(0,-.9);s.bezierCurveTo(-1.5,.1,-.9,1.1,0,.4);s.bezierCurveTo(.9,1.1,1.5,.1,0,-.9);return new T.ExtrudeGeometry(s,{depth:.3,bevelSize:.1,bevelThickness:.1,bevelSegments:3})})();const cors=[];for(let i=0;i<22;i++)cors.push(add(LOT,G(new T.Mesh(cor,m(['#ff2e55','#ff6f91','#ffcf3a'][i%3],'#40000e')))));
// tablero de cuentas
const ITO=['obra','instalaciones','permisos','mantenimiento','clientes'],NTO=['Obra','Instalaciones','Permisos','Mantenimiento','¿Hay clientes?'];
let logo;
const X9=(g,s,x,y,sz,c,al='center',f='Poppins',we=700)=>{g.font=`${we} ${sz}px ${f}`;g.textAlign=al;g.textBaseline='middle';g.fillStyle=c;g.fillText(s,x,y)};
const tabT=new Tex(900,1080,(g,a,b,n)=>{g.fillStyle='#fffaf0';g.beginPath();g.roundRect(0,0,a,b,40);g.fill();rr(g,0,0,a,168,40,RED);g.fillRect(0,100,a,68);X9(g,'ANTES DE INVERTIR',a/2,90,76,'#fff','center','AB',400);NTO.forEach((s,i)=>{const y=270+i*168,on=i<n;rr(g,50,y-62,124,124,26,on?'#17a86b':'#e6e0d4');if(on){g.lineWidth=20;g.lineCap='round';g.lineJoin='round';g.strokeStyle='#fff';g.beginPath();g.moveTo(82,y+2);g.lineTo(104,y+28);g.lineTo(144,y-26);g.stroke()}X9(g,s,214,y+4,78,on?'#1b1420':'#8d8792','left')})});
const TAB=add(LOT,G(box(6.3,7.5,.25,'#7c4d2a',0,0,-.14),plane(6,7.2,tabT)));TAB.traverse(o=>o.isMesh&&(o.castShadow=true));
// ================= VITRINA (teléfono) =================
const piso=new T.Mesh(new T.CircleGeometry(60,48),new T.ShadowMaterial({opacity:.22}));piso.rotation.x=-PI/2;piso.receiveShadow=true;SHOW.add(piso);
let miniL;const btn=(g,a,y,s,on,c=RED,h=108)=>{const e=on?9:0;rr(g,40+e,y+e,a-80-2*e,h-2*e,30,on?'#a81d18':c);X9(g,s,a/2,y+h/2+2,46,'#fff')};
const tel=add(SHOW,phoneB((g,a,b,s)=>{g.fillStyle='#fff';g.fillRect(0,0,a,b);
 if(s.p==='em'){rr(g,0,0,a,210,0,RED);X9(g,'Empléate con',a/2,82,46,'#fff');X9(g,'Sumiago',a/2,142,60,'#fff');X9(g,'Tu hoja de vida',a/2,272,44,'#1b1420');
  const k=s.n/10;g.setLineDash(k>=1?[]:[22,16]);g.lineWidth=7;g.strokeStyle=k>=1?'#17a86b':'#c4c9d6';g.fillStyle=k>=1?'#e2fbe9':'#f5f6fa';g.beginPath();g.roundRect(50,325,a-100,400,30);g.fill();g.stroke();g.setLineDash([]);
  if(k<=0){g.fillStyle='#8d93a3';g.beginPath();g.moveTo(a/2,430);g.lineTo(a/2-70,510);g.lineTo(a/2-28,510);g.lineTo(a/2-28,600);g.lineTo(a/2+28,600);g.lineTo(a/2+28,510);g.lineTo(a/2+70,510);g.fill();X9(g,'Sube tu archivo',a/2,665,36,'#5b6172','center','Poppins',500)}
  else{rr(g,90,370,110,110,55,'#ffcf6e');g.fillStyle='#c98f68';g.beginPath();g.arc(145,415,28,0,7);g.fill();g.beginPath();g.ellipse(145,470,42,26,0,PI,0);g.fill();X9(g,'Tu nombre',225,405,38,'#1b1420','left');X9(g,'Tu oficio',225,452,30,'#5b6172','left','Poppins',500);[0,1,2].forEach(i=>rr(g,90,512+i*36,[340,360,250][i],16,8,'#cfd4e0'));rr(g,90,640,360,28,14,'#dfe3ec');rr(g,90,640,360*k,28,14,'#17a86b')}
  btn(g,a,770,k>=1?'¡Lista!':'Subir hoja de vida',0,k>=1?'#17a86b':RED);X9(g,'Las empresas te ven',a/2,945,34,'#1b1420','center','Poppins',500);X9(g,'aquí',a/2,990,34,'#1b1420','center','Poppins',500)}
 if(s.p==='pf'){rr(g,0,0,a,230,0,RED);g.fillStyle='#fff';g.beginPath();g.arc(a/2,230,104,0,7);g.fill();g.lineWidth=8;g.strokeStyle=RED;g.stroke();g.drawImage(logo,a/2-88,230-29,176,58);X9(g,'Sumiago',a/2,376,50,'#1b1420');X9(g,'@sumiagolatam',a/2,424,30,'#7a7f8e','center','Poppins',500);X9(g,'Red social de negocios',a/2,474,30,'#1b1420','center','Poppins',500);btn(g,a,520,'sumiago.com',s.on);for(let i=0;i<6;i++){const x=20+(i%3)*170,y=670+(i/3|0)*200;g.save();g.beginPath();g.roundRect(x,y,160,190,16);g.clip();g.fillStyle=LOC[i][2];g.fillRect(x,y,160,190);if(mini[i])g.drawImage(mini[i],x-10,y+5,180,180);g.restore()}}
 if(s.p==='re'){g.fillStyle=RED;g.fillRect(0,0,a,250);g.fillStyle='#fff';g.beginPath();g.roundRect(a/2-150,60,300,130,65);g.fill();g.drawImage(logo,a/2-126,83,252,84);X9(g,'Crea tu cuenta',a/2,325,52,'#1b1420');['Tu nombre','Tu correo','Tu WhatsApp'].forEach((q,i)=>{g.lineWidth=5;g.strokeStyle='#d5d9e4';g.beginPath();g.roundRect(50,395+i*122,a-100,94,24);g.stroke();X9(g,q,84,444+i*122,36,'#7a7f8e','left','Poppins',500)});btn(g,a,790,'Registrarme',s.on)}
 if(s.p==='mk'){rr(g,0,0,a,130,0,RED);X9(g,'Marketplace',a/2,70,52,'#fff');g.save();g.beginPath();g.roundRect(28,160,a-56,400,28);g.clip();g.fillStyle='#8fd0ef';g.fillRect(28,160,a-56,400);if(miniL)g.drawImage(miniL,28,140,a-56,a-56);g.restore();rr(g,48,180,230,62,31,'#ffd23f');X9(g,'EN ALQUILER',163,213,31,'#1b1420');X9(g,'Local comercial',34,616,48,'#1b1420','left');X9(g,'Plaza de comida · 14 m²',34,674,33,'#5b6172','left','Poppins',500);X9(g,'Agua, luz y baños incluidos',34,722,33,'#5b6172','left','Poppins',500);btn(g,a,800,s.on>1?'¡Publicado!':'Publicar',s.on===1,s.on>1?'#17a86b':RED,120)}
},11));
const mini=[];
const mano=(()=>{const c='#f0b48a',g=G(cap(.42,1.7,c,0,-1.3),sph(.98,c,0,-3.1),cap(.36,.55,c,.72,-2.7),cap(.34,.5,c,-.68,-2.75),rbox(1.9,2.6,1.3,.35,RED,0,-5.2),rbox(.42,.3,.12,.06,'#ffe2d0',0,-.15,.4));g.children[1].scale.set(1.05,1,.72);hull(g,.05);return add(SHOW,g)})();
const hvT=new Tex(560,740,(g,a,b)=>{g.fillStyle='#fff';g.beginPath();g.roundRect(0,0,a,b,26);g.fill();rr(g,0,0,a,120,26,'#2f7bff');g.fillRect(0,70,a,50);X9(g,'HOJA DE VIDA',a/2,64,56,'#fff','center','AB',400);rr(g,44,160,150,170,20,'#ffcf6e');g.fillStyle='#c98f68';g.beginPath();g.arc(119,225,38,0,7);g.fill();g.beginPath();g.ellipse(119,330,62,52,0,PI,0);g.fill();[[230,180,270],[230,230,220],[230,280,250],[44,380,460],[44,430,430],[44,480,460],[44,560,300],[44,610,440],[44,660,380]].forEach(([x,y,l],i)=>rr(g,x,y,l,i===0||i===6?26:18,9,i===0||i===6?'#1b1420':'#cfd4e0'))});
const HV=[0,1,2,3].map(i=>add(SHOW,G(rbox(2.7,3.56,.1,.05,'#dfe6f5',0,0,-.07),plane(2.6,3.44,hvT))));
const EQ=[0,1,2,3].map(i=>{const o=per({ropa:RED,falda:i%2,est:[4,2,3,1][i],piel:PI_[i+1],pelo:PE[i],cel:0});hull(o,.024);return add(SHOW,o)});
const COMS=[...Array(8)].map((_,k)=>{const o=comida(k);return add(SHOW,G(o))});
const LSH=[0,4,1].map((i,j)=>{const o=local([1,6,2][j]);return add(SHOW,o)});
const ltT=new Tex(960,320,g=>{g.drawImage(logo,0,0,960,320)});const cartel=add(SHOW,G(rbox(9,3.6,.3,.16,'#ffffff',0,0),rbox(9.4,4,.2,.16,RED,0,0,-.1),plane(8,2.67,ltT,0,0,.17)));
const cr=[...Array(170)].map(()=>[rn(),rn(),rn(),rn()]);
const conf=new T.InstancedMesh(new T.PlaneGeometry(.3,.18),new T.MeshBasicMaterial({side:2}),170);{const c=new T.Color();for(let i=0;i<170;i++)conf.setColorAt(i,c.set(COL[i%8]))}SHOW.add(conf);const M4=new T.Matrix4(),QQ=new T.Quaternion(),EU=new T.Euler(),VV=new T.Vector3(),V1=new T.Vector3(1,1,1);
// ================= TIEMPOS =================
const T1=w('gancho','sin')-.1,TL0=A('lote')-.12,TAV=w('lote','en')-.1,TDI=w('lote','digamos')-.12,TOC=A('ocho')-.12,TNO=w('ocho','no')-.05,TCO=w('ocho','colocas')-.12,TMZ=w('ocho','en')-.1,TTE=w('ocho','terraza')-.45,TVE=A('venden')-.12,PAL=['hamburguesas','pizzas','tacos','alitas','postres','café'],PLO=[0,4,1,5,2,6],TPA=PAL.map(q=>w('venden',q)-.1),TEL=w('venden','ellos')-.12,TTU=w('venden','tú')-.12,TLK=A('like')-.15,TCU=A('cuenta')-.12,TCP=w('cuenta','ocupados')-.5,T40=w('cuenta','dos')-.1,TCT=w('cuenta','y')-.12,TBA=w('cuenta','baños')-.12,TZO=w('cuenta','zonas')-.12,TOJ=A('ojo')-.15,TCL=w('ojo','y',1)-.12,TEM=A('empleo')-.15,TSU=w('empleo','sube')-.15,TPF=w('empleo','dale')-.15,TRE=w('empleo','y',1)-.12,TAL=A('alquila')-.15,TPU=w('alquila','publícalos')-.12,TRS=w('alquila','tu')-.15,TLO=A('loop')-.3;
const enLote=t=>t<TEM;
const noche=t=>t<TL0?1:t<TTE?0:t<TCU?ea(t,TTE,.7):0;
// ================= CÁMARA: [inicio, desde[x,y,z,giro,altura,dist], hasta, factorPC]  ó  [inicio,0,hasta,f,seg] =================
const cerca=(i,d=9)=>{const[x,z,r]=LUG[i],s=x<0?1:-1;return[[x+s*1,2.75,z,r-s*.16,-.06,d+1.4],[x+s*1,2.8,z,r+s*.05,-.08,d+.3]]};
const TOM=[[-3,[0,1.2,0,.2,.6,61],[0,1.2,0,.04,.55,53],.6],[T1,[1.1,2.3,7.4,.42,.16,19],[1.1,1.9,7.4,.2,.13,12.5],.8],
[TL0,[0,0,1.5,-.1,.98,68],[0,0,1.5,.02,.95,65],.64],[TAV,0,[0,1,14,.42,.34,38],.7,.9],[TDI,0,[0,3,7.6,-.12,.12,20],.75,.7],
[TOC,[0,2.2,2,.35,.36,52],[0,2.2,2,.28,.34,49],.6],[TCO,0,[0,.6,0,-.08,.94,66],.62,.8],[w('ocho','alrededor')-.1,0,[0,.6,0,.1,.9,63],.62,1],[TMZ,0,[0,.6,.5,.08,.7,50],.62,.8],[TTE,0,[0,3,1,-.06,.1,23],.85,1.1],
[TVE,[0,2.4,-1,.3,.12,24],[0,2.4,-1,.1,.14,20],.8],...TPA.map((t,k)=>[t,...cerca(PLO[k],k?9:11),.8]),[TEL,...cerca(5,10.5).map((v,i)=>i?v:v),.8],[TTU,[0,2,8.6,-.25,.12,17],[0,1.9,8.6,.02,.12,14],.75],
[TLK,[0,1.9,6.4,.15,.14,13.5],[0,2,6.4,-.02,.12,12],.8],
[TCU,[0,.8,.5,-.2,.86,69],[0,.8,.5,-.06,.84,66],.62],[TCP,0,[0,.8,.5,.08,.88,66],.62,1.2],[TCT,[-.5,1.4,2.6,.5,.26,21],[0,1.3,2.2,.25,.24,18],.8],[TBA,0,[0,1.8,-7.6,-.1,.12,14],.85,.45],[TZO,0,[0,1.5,0,-.3,.42,38],.68,.7],
[TOJ,[0,4.7,3.5,-.2,.08,26],[0,4.7,3.5,-.03,.07,24.6],.92],[TCL,0,[0,3.4,2.5,.05,.3,34],.66,.7],
[TEM,[0,6.1,0,-.3,.1,29],[0,6.05,0,-.08,.08,27],.92],[TSU,0,[0,6,0,.08,.07,26],.93,.8],[TPF,[0,6.1,0,.26,.09,27],[0,6,0,.05,.07,25.6],.95],[TRE,0,[0,6,0,-.08,.07,26],.94,.5],
[TAL,[0,4.4,0,.5,.18,42],[0,4.4,0,.14,.16,38],.56],[TPU,[0,6.1,0,-.26,.09,28],[0,6,0,-.05,.07,26],.93],[TRS,0,[0,6.1,0,.04,.08,31],.78,.6],[D+9,0,[0,0,0,0,.5,40],1,1]];
function camara(t){let i=TOM.findLastIndex(k=>t>=k[0]);const q=TOM[i],fin=i===0?T1:TOM[i+1][0];let v,k;if(q[1])k=(t-q[0])/(fin-q[0]),v=q[1].map((x,j)=>lp(x,q[2][j],i===0?cl((t+1)/(fin+1)):1-(1-cl(k))**1.8));else{const a=TOM[i-1][2];k=sm((t-q[0])/(q[4]||.7));v=a.map((x,j)=>lp(x,q[2][j],k));v[5]*=1-Math.max(0,t-q[0]-(q[4]||.7))*.012}
 if(PC&&t>=TCU&&t<TCT){v=[...v];v[2]+=5}if(PC&&t>=TOJ&&t<TCL){v=[...v];v[1]+=1}const f=!q[1]?lp(TOM[i-1][3],q[3],k):q[3],d=v[5]*(PC?f:1),az=v[3],el=v[4];cam.position.set(v[0]+d*cs(el)*sn(az),v[1]+d*sn(el),v[2]+d*cs(el)*cs(az));cam.lookAt(v[0],v[1],v[2]);cam.setViewOffset(W,H,0,PC?-H*.05:-H*.04,W,H);cam.updateMatrixWorld()}
// ================= ESTADO =================
const cA=new T.Color(),cB=new T.Color(),mzc=(o,a,b,k)=>o.copy(cA.set(a)).lerp(cB.set(b),k);
function luz(n){mzc(hemi.color,'#f7f9ff','#a9a4ff',n);mzc(hemi.groundColor,'#c2aa9c','#c4785c',n);hemi.intensity=lp(2.05,1.5,n);mzc(sun.color,'#ffeccb','#a99bff',n);sun.intensity=lp(2.25,.5,n);rel.intensity=lp(.55,.35,n);cal.forEach(p=>p.intensity=30*n);mzc(S.fog.color,'#bfe3f2','#8a4d9e',n)}
function lote(t){const fin=t<TL0||t>=TVE,n=noche(t);luz(n);S.fog.near=85;S.fog.far=190;
 TIE.visible=t>=TL0&&t<TMZ+.1;const pk=fin?1:ea(t,TCO+.1,.6);PIS.visible=pk>0;PIS.scale.set(Math.max(.01,pk),Math.max(.01,pk),1);
 const t8=i=>TCO+.12+i*((w('ocho','alrededor')+.35-TCO)/8);
 LO.forEach((o,i)=>{const k=fin?1:pop(t,t8(i),.42);o.visible=k>.002;o.scale.set(1,Math.max(.002,k),1);const c=o.children.at(-2).userData?null:null;o.position.y=.05;const co=o.userData.co;if(co){let e=0;const z=TPA[PLO.indexOf(i)];if(z&&t>=z&&t<z+1.2){const q=t-z;e=Math.exp(-5*q)*sn(q*22)*.28}co.scale.setScalar(.92*(1+e));co.rotation.y=sn(t*1.3+i)*.35}});
 const kb=fin?1:pop(t,w('ocho','alrededor')+.2,.4);BA.visible=kb>.01;BA.scale.y=Math.max(.01,kb);
 ME.forEach((o,i)=>{const k=fin?1:pop(t,w('ocho','mesas')-.15+i*.05,.35);vis(o,k>.01&&!(i<2&&t>=TPA[0]&&t<TPA[1]),k)});JA.forEach((o,i)=>{const k=fin?1:pop(t,w('ocho','plantas')-.12+i*.07,.4);vis(o,k>.01&&!(t>=TPA[0]&&t<TTU),k)});
 const kl=fin?1:ea(t,TTE-.15,.5);LZ.visible=AR.visible=kl>.01;LZ.scale.y=AR.scale.y=Math.max(.01,kl);const cerc=t>=TPA[0]&&t<TTU;if(cerc||t>=TOJ&&t<TCL+.1)LZ.visible=false;AR.visible=AR.visible&&(t<T1||t>=TCU&&t<TCT);
 {const u=LZ.userData,c=new T.Color();u.F.forEach((f,i)=>{const on=fin?(n>.3?1:0):cl((t-w('ocho','llena')+.25-(4-f)*.13)/.12);c.set('#f3e3bd').lerp(cB.set('#ffd873'),on);u.im.setColorAt(i,c)});u.im.instanceColor.needsUpdate=true;u.pts.material.opacity=fin?n:cl((t-w('ocho','llena')+.2)/.7);u.pts.visible=u.pts.material.opacity>.02}
 // restaurante gigante: cae, rebota y sale volando
 GI.visible=t>=TOC&&t<TCO+.35;if(GI.visible){const u=pr(t,w('ocho','restaurante')-.35,.4),q=t-w('ocho','restaurante')-.05,f=pr(t,TNO+.12,.75);GI.position.set(f*f*26,(1-u*u)*34+f*(2-f)*24,-1);GI.rotation.z=-f*1.5;const e=q>0?Math.exp(-7*q):0;GI.scale.set(1+.05*e*sn(q*26),1-.13*e*sn(q*26),1);GI.visible=u>0}
 LE.visible=t>=TL0+.2&&t<TOC+.75;if(LE.visible){LE.position.set(0,0,7.4);const e=pop(t,TL0+.3,.4)*(1-ea(t,TOC+.35,.3));LE.scale.setScalar(Math.max(.01,e*(1+.08*sn(PI*pr(t,w('lote','novecientos')-.05,.5)))));LE.rotation.y=0}
 // carros de la avenida
 const mu=t>=TAV&&t<TDI;CAR.forEach((o,i)=>{const d=i%2?-1:1,v=7.2+(i%3)*.6,x=((t*v*d+i*17+400)%110)-55;o.position.set(x,.0,d>0?21.4:16.3);o.rotation.y=d>0?0:PI;o.visible=!(t>=TOJ&&t<TCL+.5)});
 // gente
 const g0=t<TL0?1:t<TVE?0:t<TOJ?1:t<TCL?0:2,ab=t>=TCL;CM.forEach((o,i)=>{const k=g0===1?(t<TVE&&t>=TL0?0:1):g0===2?pop(t,w('ojo','clientes')-.75+cr[i][0]*.7,.3):0;const b=k>.01&&!(t>=TPA[0]&&t<TTU)&&!(t>=TLK&&t<TCU&&o.position.z>3)&&!(t<TL0&&o.position.z>5);vis(o,b,.86*k);if(b)o.position.y=-.1+Math.abs(sn(t*5+i))*.05});
 FI.forEach((o,i)=>{const k=g0===2?pop(t,w('ojo','clientes')-.7+cr[i+40][0]*.7,.3):g0;const ce=t>=TPA[0]&&t<TTU;vis(o,k>.01&&!ce&&!(t>=TLK&&t<TCU),.86*Math.min(1.2,k));if(o.visible)o.position.y=.06+Math.abs(sn(t*6+i*1.7))*.12});
 VE.forEach((o,i)=>{const b=t>=TOJ&&t<TCL?0:fin&&t<TL0||t>=TVE;o.visible=!!b;const s=t>=TEL&&t<TTU;o.position.y=Math.abs(sn(t*(s?11:7)+i))*.1;o.rotation.y=sn(t*(s?7:3)+i)*.3});
 // vaca y Beto
 V.visible=BETO.visible=false;gafas.visible=false;silla.visible=false;BETO.userData.gorro.visible=true;const sal=Math.abs(sn(t*6.5))*.4;
 const beto=(x,y,z,ry,o,s=.95)=>{BETO.visible=true;BETO.scale.setScalar(s);BETO.rotation.y=ry;pose(BETO,o);BETO.position.set(x,y+(o.y||0),z)};
 const vac=(x,y,z,ry,o,s=1)=>{V.visible=true;V.scale.setScalar(s);V.rotation.set(0,ry,0);V.position.set(x,y,z);vPose(V,t,o)};
 llave.visible=false;humo.forEach(o=>o.visible=false);
 if(t<TL0){silla.visible=true;silla.position.set(1.1,.06,8.0);silla.rotation.y=.35;gafas.visible=true;vac(1.0,.62,7.6,.35,{gesto:0,habla:t<T1?0:1,look:-.1,tilt:-.08},.98);V.userData.patas.forEach((p,i)=>p.rotation.x=i%2?.2:-.2)}
 else if(t<TOC){const a=t<TDI;if(a)vac(lp(-6,-2.2,ea(t,TL0+.5,1.8)),.05,5,.4,{walk:t<TL0+2.3?t*2:0,gesto:0},1.35);else vac(-2.5,.05,9.6,.35,{gesto:t>w('lote','novecientos')?1:0,look:.35},1.15)}
 else if(t<TCO){vac(-5,.05,12.2,.5,{gesto:t<TNO?1:2,look:.2},1.4)}
 else if(t<TVE){if(t>TTE)vac(0,.05+sal*.5,7.4,PI*.92,{gesto:0,cola:2},.95)}
 else if(t<TPA[0]){beto(1.4,.05,7.2,.1,{a:2.5,b:2.5,y:sal*.6});vac(-1.2,.05,6.8,.3,{gesto:0,habla:1},.9)}
 else if(t<TPA[1]){const s=t>w('venden','hamburguesas')+.22;vac(-5,.05+(s?Math.abs(sn(t*22))*.12:0),8.15,s?PI/2-.15:-PI/2+.4,{gesto:s?1:0,cola:s?4:1},.78)}
 else if(t<TEL){}
 else if(t<TTU){humo.forEach((o,i)=>{const u=((t-TEL)*.9+i/9)%1,[x,z]=LUG[5];o.visible=true;o.position.set(x-2.2+sn(i*2.1)*.5,1.6+u*3.2,z+(i%3-1)*.9);o.scale.setScalar(.25+u*.9);o.material.opacity=.75*(1-u)})}
 else if(t<TLK){const k=ea(t,TTU+.75,.5);vac(-1.35,.05,8.3,.75,{gesto:k>.5?3:0,habla:1},1.0);gafas.visible=true;beto(1.45,.05,8.3,-.55,k>.8?{a:2.6,b:2.6,y:sal}:{a:.4,b:1.3,bb:.8});llave.visible=true;llave.position.set(lp(-.75,1.25,k),lp(2.7,3.75,k)+sn(PI*k)*.6+(k>.8?sal*.6:0),8.75);llave.rotation.set(0,sn(t*4)*.35,-.3+k*.6);llave.scale.setScalar(.6*pop(t,TTU+.1,.35))}
 else if(t<TCU){const j=t>w('like','dale')-.1;beto(1.35,.05,6.4,-.12,{a:j?2.6:.3,b:2.6,y:j?sal:0},1.05);vac(-1.1,.05+(j?sal*.8:0),6.4,.12,{gesto:j?3:0,habla:1},1.15)}
 else if(t<TOJ){if(t<TCT){vac(0,.05+sal*.6,7.9,.1,{gesto:0,cola:2},1.2);gafas.visible=true}else if(t<TBA){beto(-.9,.05,5.9,.5,{a:.3,b:2.4+sn(t*9)*.3},.9)}else if(t<TZO){vac(-1.0,.05,-6.9,.25,{gesto:1,walk:0,cola:3},.8);V.position.x+=sn(t*24)*.05}else vac(0,.05+sal*.6,7.6,.1,{gesto:0},1.15)}
 else{vac(-2.7,.05,10.4,.3,{gesto:t<TCL?2:0,look:.25,habla:0},1.0);beto(2.75,.05,10.4,-.35,t<TCL?{a:.3,b:1.9,bb:.6,look:-.3}:{a:2.5,b:2.5,y:sal},1.0)}
 TAB.visible=t>=TOJ;if(TAB.visible){const c=ITO.filter(q=>t>=w('ojo',q)-.08).length;tabT.up(c,c);const b=pr(t,TCL-.1,.5);TAB.position.set(0,5.1+b*b*17,8.2);TAB.rotation.x=0;TAB.scale.setScalar(pop(t,TOJ+.05,.45)*(1+.0*c)+.001)}
 // monedas
 mon.forEach((o,i)=>{let b=false;if(t<TL0){const u=((t+3)*.55+i/40)%1,j=i%8,[x,z]=LUG[j];b=true;const k=u;o.position.set(lp(x,1.1,k),lp(3.6,2.3,k)+sn(PI*k)*5,lp(z,7.6,k));o.scale.setScalar(.95*Math.min(1,u*8,(1-u)*8)+.001)}
  else if(t>=TCP&&t<TCT){const j=i%8,u=(t-TCP-.1-j*.16-(i>>3)*.12)*1.1;b=u>0&&u<1;if(b){const[x,z]=LUG[j];o.position.set(lp(x,0,u),4+sn(PI*u)*6-u*1.5,lp(z,6.6,u));o.scale.setScalar(1.35*Math.min(1,u*8,(1-u)*8)+.001)}}
  o.visible=b;if(b)o.rotation.y=t*6+i});
 cors.forEach((o,i)=>{const u=(t-w('like','like')+.1)*.75-i*.03,b=u>0&&u<1&&t<TCU;vis(o,b,(.22+cr[i][0]*.2)*Math.min(1,u*8)*(1-u*.3));if(b){o.position.set((cr[i][1]-.5)*6.4,.8+u*6,7.6+cr[i][2]*1.2);o.rotation.set(0,sn(t*3+i)*.6,sn(t*2+i)*.25)}})}
function vitrina(t){V.visible=BETO.visible=false;gafas.visible=false;luz(0);S.fog.near=900;S.fog.far=1000;const em=t<TPF,pf=t>=TPF&&t<TRE,re=t>=TRE&&t<TAL,al=t>=TAL&&t<TPU,mk=t>=TPU;
 vis(tel,!al,(em?pop(t,TEM,.45):pf?pop(t,TPF,.35):re?1:pop(t,TPU,.45))*lp(1,.72,mk?ea(t,TRS,.5):0));const kv=cl((t-w('empleo','hoja')-.05)/.75),pan=em?['em',0,Math.round(kv*10)]:pf?['pf',Math.abs(t-w('empleo','clic')-.08)<.17?1:0,0]:re?['re',Math.abs(t-w('empleo','regístrate')-.12)<.17?1:0,0]:['mk',t<w('alquila','alquiler')?0:t<w('alquila','alquiler')+.3?1:2,0];
 if(tel.visible)tel.userData.tx.up(pan.join('|'),{p:pan[0],on:pan[1],n:pan[2]});tel.position.set(0,.05,0);tel.rotation.y=sn(t*.9)*.06;
 // hojas de vida que entran al teléfono
 HV.forEach((o,i)=>{const b=em;o.visible=false;if(!b)return;const a=[[-3.9,7.9],[3.95,7.4],[-3.95,3.4],[3.95,3]][i],k=i===0?ea(t,TSU+.1,.55):0,x=PC?1.3:1,p=pop(t,TEM+.15+i*.12,.4);o.visible=k<1;o.position.set(lp(a[0]*x,0,k),lp(a[1],5.6,k)+sn(t*1.8+i*2)*.22+sn(PI*k)*1.5,lp(.4+(i%2)*.5,.5,k));o.rotation.set(0,sn(t*1.2+i)*.25,(i%2?-.16:.16)*(1-k)+(i===4?.1:0));o.scale.setScalar(Math.max(.001,(i===0?.86:.56)*p*(1-.75*k)))});
 mano.visible=false;const pone=(x,y,z)=>{mano.visible=true;mano.position.set(x,y,z);mano.rotation.set(-.5,0,.35);mano.scale.setScalar(.8)};const toca=(c,a,y)=>{const k=ea(t,a,.45),e=Math.max(0,1-Math.abs(t-c-.06)/.18);pone(lp(5,.8,k),lp(0,y,k),1.25-e*.55)};
 if(pf)toca(w('empleo','clic'),TPF+.1,4.95);if(re)toca(w('empleo','regístrate')+.03,TRE-.2,2.4);if(mk&&t<TRS)toca(w('alquila','alquiler'),TPU+.35,2.2);
 // equipo y comida alrededor
 EQ.forEach((o,i)=>{const a=em||pf||re?TEM+.35+i*.12:TPU+.3+i*.1,b=t>=TPF&&!al&&!(mk&&t<TRS&&0);vis(o,b,1.35*pop(t,pf||re?TPF+.15+i*.1:a,.4));if(!b)return;const s=i%2?1:-1;o.position.set(s*(PC?4+(i>1?2.2:0):3.2+(i>1?1.05:0)),0,1.2+(i>1?-1.4:.7));o.rotation.y=-s*.25;const y=Math.abs(sn(t*6+i))*.3,py=0;pose(o,{a:2.5+sn(t*8+i)*.2,b:2.5+sn(t*8+i+1)*.2});o.position.y=y});
 COMS.forEach((o,i)=>{const b=mk;vis(o,b,.8*pop(t,TPU+.15+i*.07,.4));if(!b)return;const a=i/8*2*PI+t*.45;o.position.set(cs(a)*(PC?9:4.9),6+sn(a)*(PC?4.4:5.6),-3);o.rotation.y=t*1.5+i});
 LSH.forEach((o,i)=>{const b=al;o.visible=b;if(!b)return;const k=pop(t,TAL+.1+i*.22,.45);o.position.set((i-1)*4.75,0,i===1?1.2:-1);o.rotation.y=(1-i)*.28;o.scale.set(1,Math.max(.01,k),1)});
 if(al){V.visible=true;V.scale.setScalar(1.05);V.position.set(-1.7,Math.abs(sn(t*6.5))*.3,5);V.rotation.set(0,.25,0);gafas.visible=true;vPose(V,t,{gesto:0,habla:1})}
 cartel.visible=mk&&t>=TRS;if(cartel.visible){cartel.position.set(0,9.9+sn(t*2)*.1,0);cartel.scale.setScalar(.84*pop(t,TRS+.1,.45)+.001)}
 const uc=t-TRS-.15;conf.visible=uc>0;if(conf.visible){for(let i=0;i<170;i++){const c=cr[i],y=10+c[0]*8-uc*(2.8+c[1]*2.4);VV.set((c[2]-.5)*18+sn(t*2+i)*.4,y<.05?-40:y,(c[3]-.5)*9+1);EU.set(t*4+i,t*3+i*2,i);QQ.setFromEuler(EU);conf.setMatrixAt(i,M4.compose(VV,QQ,V1))}conf.instanceMatrix.needsUpdate=true}}
function estado(t){const l=enLote(t);LOT.visible=l;SHOW.visible=!l;if(l)lote(t);else vitrina(t);camara(t)}
// ================= CAPA 2D =================
const cvs=cv(W,H),g=cvs.getContext('2d',{willReadFrequently:true});
const hx=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)),mz=(a,b,k)=>{const x=hx(a),y=hx(b);return`rgb(${x.map((v,i)=>Math.round(lp(v,y[i],k)))})`};
function fondo(t){if(enLote(t)){const n=noche(t),q=g.createLinearGradient(0,0,0,H*.62);q.addColorStop(0,mz('#5fb4e6','#3a2a8c',n));q.addColorStop(.6,mz('#a9d9f0','#b8488f',n));q.addColorStop(1,mz('#d3eef7','#ff9a5c',n));g.fillStyle=q;g.fillRect(0,0,W,H);if(n>.2)for(let i=0;i<60;i++){g.globalAlpha=n*(.35+.5*Math.abs(sn(t*2+i)));g.fillStyle='#fff';g.beginPath();g.arc(cr[i][0]*W,cr[i][1]*H*.4,1.5+cr[i][2]*2.5,0,7);g.fill()}g.globalAlpha=1;return}
 const[c1,c2]=t<TPF?['#d5ecff','#3f8ff0']:t<TAL?['#fff0b8','#ff9b3d']:t<TPU?['#ffd9e8','#ec4f8b']:t<TRS?['#d6ffe2','#1fae69']:['#fff3b0','#ff8a2b'];
 const cy=H*.5,q=g.createRadialGradient(W/2,cy,0,W/2,cy,H*(PC?1:.62));q.addColorStop(0,c1);q.addColorStop(1,c2);g.fillStyle=q;g.fillRect(0,0,W,H);g.save();g.translate(W/2,cy);g.rotate(t*.12);const r=g.createRadialGradient(0,0,100,0,0,H*.9);r.addColorStop(0,'rgba(255,255,255,.34)');r.addColorStop(1,'rgba(255,255,255,.04)');g.fillStyle=r;g.beginPath();for(let j=0;j<16;j++){const u=j/8*PI;g.moveTo(0,0);g.lineTo(cs(u)*2400,sn(u)*2400);g.lineTo(cs(u+.196)*2400,sn(u+.196)*2400)}g.fill();g.restore()}
const pro=(x,y,z)=>{const v=new T.Vector3(x,y,z).project(cam);return[(v.x+1)/2*W,(1-v.y)/2*H]};
const at=(x,y,k,f,r=0)=>{if(k<=.01)return;g.save();g.translate(x,y);g.rotate(r);g.scale(k,k);f();g.restore()};
const AB=s=>`400 ${s}px AB`;
function rot(s,x,y,sz,c='#fff',k=1,mx=W-110,r=0){at(x,y,k,()=>{g.font=AB(sz);const w0=g.measureText(s).width;if(w0>mx){sz*=mx/w0;g.font=AB(sz)}g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.lineWidth=sz*.24;g.strokeStyle='#1d1626';g.strokeText(s,0,sz*.05);g.fillStyle=c;g.fillText(s,0,0)},r)}
const conj=[];for(const l of TL.L){let c=[];l.w.forEach((x,i)=>{c.push(x);const f=/[.,:?!…]$/.test(x[0]),n=c.map(y=>y[0]).join(' ').length;if((f&&n>9)||n>18||i===l.w.length-1){conj.push(c);c=[]}})}for(let i=1;i<conj.length;i++)if(conj[i].length===1&&conj[i][0][0].length<8&&!/[.:?]$/.test(conj[i-1].at(-1)[0])){conj[i-1].push(...conj[i]);conj.splice(i--,1)}
const YS=PC?90:300;
function subt(t){if(t<TL0||t>TLO&&t<A('loop')-.1)return;const c=conj.find((c,i)=>t>=c[0][1]-.06&&t<Math.min(c.at(-1)[2]+.3,conj[i+1]?conj[i+1][0][1]-.06:1e9));if(!c)return;const sz=PC?58:66;g.font=`700 ${sz}px Poppins`;const ws=c.map(x=>x[0].replace(/\.\.\.$/,'…')),sp=sz*.27,ms=ws.map(x=>g.measureText(x).width),tot=ms.reduce((a,b)=>a+b+sp,-sp),e=Math.min(1,(W-130)/tot);g.save();g.translate(W/2,YS);g.scale(e,e);g.fillStyle='rgba(29,22,38,.84)';g.beginPath();g.roundRect(-tot/2-32,-sz*.78,tot+64,sz*1.52,26);g.fill();let x=-tot/2;g.textAlign='left';g.textBaseline='middle';c.forEach((q,i)=>{const on=t>=q[1]-.04&&t<(c[i+1]?.[1]??q[2]+.4)-.04;g.globalAlpha=t>=q[1]-.1?1:.45;g.fillStyle=on?'#ffd23f':'#fff';g.fillText(ws[i],x,4);x+=ms[i]+sp});g.restore()}
const YR=PC?205:432;
const ROT=[[TAV+.25,TDI,'AVENIDA CON MUCHO PASO'],[w('ocho','gigante')-.1,TNO,'¿UNO GIGANTE?'],[TNO,TCO,'¡NO!',1],[w('ocho','luces')-.45,TVE,'TERRAZA CON LUCES'],[TEL,TTU,'ELLOS COCINAN'],[TTU+.1,TLK,'TÚ ALQUILAS EL ESPACIO'],[w('like','dale')-.1,TCU,'DALE LIKE'],[TCT+.05,TBA,'MESAS COMPARTIDAS'],[TBA+.05,TZO,'BAÑOS COMPARTIDOS'],[TZO+.05,TOJ,'TODO COMPARTIDO'],[TCL+.15,TEM,'QUE HAYA CLIENTES'],[w('empleo','buscas')-.1,TSU,'¿BUSCAS EMPLEO?'],[TSU,TPF,'SUBE TU HOJA DE VIDA'],[TPF+.1,TRE,'ENLACE EN MI PERFIL'],[TRE+.05,TAL,'REGÍSTRATE'],[TAL+.3,TPU,'¿YA TIENES TUS LOCALES?'],[TPU+.1,TRS,'PUBLÍCALOS EN ALQUILER'],[TRS+.1,TLO,'TU RED SOCIAL DE NEGOCIOS']];
function rotulo2(t){const r=ROT.find(r=>t>=r[0]&&t<r[1]);if(r)rot(r[2],W/2,YR,PC?74:82,r[3]?'#ff6a5e':'#ffd23f',.7+.3*pop(t,r[0],.22));}
function cota(a,b,s,t,t0,sz=78){const k=ea(t,t0,.45);if(k<=0)return;const p=pro(...a),q=pro(...b),e=[lp(p[0],q[0],k),lp(p[1],q[1],k)],an=Math.atan2(q[1]-p[1],q[0]-p[0]),n=[-sn(an)*24,cs(an)*24];g.lineCap='round';for(const [lw,c] of[[19,'#1d1626'],[9,'#fff']]){g.lineWidth=lw;g.strokeStyle=c;g.beginPath();g.moveTo(...p);g.lineTo(...e);for(const o of[p,e]){g.moveTo(o[0]-n[0],o[1]-n[1]);g.lineTo(o[0]+n[0],o[1]+n[1])}g.stroke()}rot(s,(p[0]+q[0])/2,(p[1]+q[1])/2,sz,'#fff',pop(t,t0+.25,.3))}
function globo(s,x,y,k,r=0){at(x,y,k,()=>{g.font=AB(64);const w0=g.measureText(s).width/2+44;g.beginPath();g.ellipse(0,0,w0,74,0,0,7);g.moveTo(-30,60);g.lineTo(-62,128);g.lineTo(16,68);g.fillStyle='#fff';g.strokeStyle='#1d1626';g.lineWidth=16;g.lineJoin='round';g.stroke();g.fill();g.fillStyle='#1d1626';g.textAlign='center';g.textBaseline='middle';g.fillText(s,0,4)},r)}
function ficha(s,sub,y,k){const z1=PC?84:100,z2=PC?38:44;g.font=AB(z1);let a=g.measureText(s).width;g.font=`700 ${z2}px Poppins`;if(sub)a=Math.max(a,g.measureText(sub).width);a=Math.max(a,PC?560:640)/2+44;at(W/2,y,k*Math.min(1,(W-70)/(2*a)),()=>{g.fillStyle='rgba(29,22,38,.88)';g.beginPath();g.roundRect(-a,-100,2*a,sub?212:148,36);g.fill();g.textAlign='center';g.textBaseline='middle';g.font=AB(z1);g.fillStyle='#ffd23f';g.fillText(s,0,-24);if(sub){g.font=`700 ${z2}px Poppins`;g.fillStyle='#fff';g.fillText(sub,0,62)}})}
function titulo(t){const a=t<0?ea(t,-.95,.3):1-ea(t,TL0-.2,.2);if(a<=0)return;g.save();g.globalAlpha=a;const y=PC?110:320,s=PC?112:132,d=PC?122:150,q=g.createLinearGradient(0,0,0,y+d*3);q.addColorStop(0,'rgba(30,14,48,.62)');q.addColorStop(1,'rgba(30,14,48,0)');g.fillStyle=q;g.fillRect(0,0,W,y+d*3);if(PC){rot('¿8 RESTAURANTES',W/2,y,s,'#ffd23f');rot('SIN COCINAR NADA?',W/2,y+d,s,'#fff')}else{rot('¿8 RESTAURANTES',W/2,y,s,'#ffd23f');rot('SIN COCINAR',W/2,y+d,s,'#fff');rot('NADA?',W/2,y+d*2,s,'#fff',1+.08*sn(PI*pr(t,w('gancho','nada'),.4)))}g.restore()}
function hud(t){const YF=PC?H*.86:H*.8;
 if(t>TL0+.4&&t<TAV+.3){cota([-9.6,.1,9.4],[9.6,.1,9.4],'20 m',t,w('lote','veinte')-.1,92);cota([9.2,.1,9.2],[9.2,.1,-9.4],'20 m',t,w('lote','veinte',1)-.1,92)}
 if(t>=w('lote','novecientos')-.1&&t<TOC)ficha('$900 AL MES','Renta del terreno · dólares',YF,pop(t,w('lote','novecientos')-.1,.3));
 if(t>=TNO&&t<TCO+.1){const k=pop(t,TNO,.25);at(W/2,H*.55,k,()=>{g.lineCap='round';for(const[l,c]of[[92,'#1d1626'],[58,'#ff3b30']]){g.lineWidth=l;g.strokeStyle=c;g.beginPath();g.moveTo(-190,-190);g.lineTo(190,190);g.moveTo(190,-190);g.lineTo(-190,190);g.stroke()}})}
 if(t>=TCO+.1&&t<TMZ){const n=LO.filter(o=>o.visible).length;if(n)ficha(`${n} / 8 LOCALES`,'',YF,1+.12*Math.exp(-9*((t-TCO-.12)%((w('ocho','alrededor')+.35-TCO)/8))))}
 const th=w('venden','hamburguesas')+.22;if(t>=th&&t<TPA[1]){const p=pro(-5,2.1,8.1);globo('¡¿QUÉ?!',cl(p[0]+230,230,W-230),Math.max(PC?300:560,p[1]-60),pop(t,th,.2)*(1+.05*sn(t*30)),.06)}
 if(t>=TCU+.2&&t<TCT){const base=w('cuenta','trescientos')-.1,n=t<TCP?0:cl(Math.floor((t-TCP)/.16)+1,0,8);LUG.forEach(([x,z],i)=>{const p=pro(x*.93,5.6,z);rot('$300',p[0],p[1],PC?44:50,i<n?'#7dff9a':'#fff',pop(t,base+i*.05,.3)*(i<n?1.12:1))});
  if(n)ficha(t>=T40?'$2.400 AL MES':`${n} × $300 = $${(n*300).toLocaleString('de-DE')}`,t>=T40+.35?'− $900 de renta = $1.500 antes de gastos':'Ingreso bruto en dólares · ejemplo',YF,t>=T40?.9+.1*pop(t,T40,.3):1)}
 if(t>=TPF+.4&&t<TRE){const p=pro(-2.2,5.15,.2),x=Math.max(120,p[0]-70-Math.abs(sn(t*7))*26);at(x,p[1],1,()=>{g.beginPath();g.moveTo(60,0);g.lineTo(0,-52);g.lineTo(0,-20);g.lineTo(-62,-20);g.lineTo(-62,20);g.lineTo(0,20);g.lineTo(0,52);g.closePath();g.fillStyle='#ffd23f';g.strokeStyle='#1d1626';g.lineWidth=14;g.lineJoin='round';g.stroke();g.fill()})}}
function esc(t){estado(t);R.render(S,cam);fondo(t);g.drawImage(gl,0,0,W,H);if(!window.NC){hud(t);titulo(t);rotulo2(t)}}
const CORT=[TL0,TOC,TVE,...TPA,TEL,TTU,TLK,TCU,TCT,TOJ,TEM,TPF,TAL,TPU];
function pintar(t){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;
 const k=pr(t,TLO,.42);if(k<1)esc(t);if(k>0){const r=Math.hypot(W,H)*.55*sm(k)+.01;g.save();g.beginPath();g.arc(W/2,H*.5,r,0,7);g.clip();esc(t-D);g.restore();if(k<1){g.beginPath();g.arc(W/2,H*.5,r,0,7);g.lineWidth=20;g.strokeStyle='#fff';g.stroke()}}
 if(!window.NC&&t<TLO)subt(t);
 for(const c of CORT){const f=TPA.includes(c)?.07:.1,u=(t-c+f)/(2*f);if(u>0&&u<1){g.fillStyle='#fff';g.globalAlpha=sn(u*PI)*(TPA.includes(c)?.35:.65);g.fillRect(0,0,W,H);g.globalAlpha=1}}}
window.ready=(async()=>{await Promise.all([500,700].map(x=>document.fonts.load(`${x} 40px Poppins`)));await document.fonts.load('40px P');await document.fonts.load('40px AB');logo=await new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.src='logo-color.png'});TX.forEach(x=>x.up(2));ltT.up(1);hvT.up(1);tabT.up(0,0);
 const foto=(ob,d,y)=>{estado(TRS+.01);SHOW.children.forEach(o=>o.visible=false);ob.visible=true;ob.scale.setScalar(1);ob.position.set(0,0,0);ob.rotation.set(0,.25,0);cam.clearViewOffset();cam.position.set(d*.3,y+d*.18,d);cam.lookAt(0,y,0);cam.updateMatrixWorld();R.render(S,cam);const c=cv(460,460),l=Math.min(W,H);c.getContext('2d').drawImage(gl,(W-l)/2,(H-l)/2,l,l,0,0,460,460);ob.visible=false;return c};
 for(let i=0;i<6;i++)mini.push(foto(COMS[i],PC?4.6:7.4,.95));miniL=foto(LSH[0],PC?9.2:15,2.3);return 1})();
window.shot=t=>{pintar(t);return cvs.toDataURL('image/jpeg',.92)};window.X={cvs,g,estado,cam,R,S,gl,fondo,rot,at,ficha,logo:()=>logo,W,H,PC,RED,V,BETO,gafas,silla,vPose,pose,pro,rbox,LO,CM,FI,ME,JA,mon,CAR,LZ,AR,GI};
