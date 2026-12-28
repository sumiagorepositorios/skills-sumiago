// Casa del Día 123: abajo una casa de 100 m2 y arriba dos apartamentos de 43 m2 en espejo. Todo se abre por capas.
import {T,m,box,rbox,cyl,sph,G,pos} from './props.js';
import {fus,suelo,at,motas,rejilla,ven,pta,techoP,tinaco,maceta,arbol,baran} from './mundo.js';
const PI=Math.PI,CR='#fff6e2',M1='#f6d58f',M2='#f3e3bd',MAD='#a8683a',H1=2.7,H2=2.5,Y2=2.9;
const Z=d=>12.5-d; // metros desde la calle
// muro entre dos puntos, con borde claro arriba
const mu=(x1,z1,x2,z2,h=H1,c=M1)=>{const lx=Math.abs(x2-x1)+.16,lz=Math.abs(z2-z1)+.16,x=(x1+x2)/2,z=(z1+z2)/2;return G(box(lx,h,lz,c,x,h/2,z),box(lx+.03,.07,lz+.03,CR,x,h+.02,z))};
const piso=(x1,z1,x2,z2,c,y=.06)=>{const o=box(Math.abs(x2-x1),.06,Math.abs(z2-z1),c,(x1+x2)/2,y,(z1+z2)/2);return o};
const mb=(x,y,z,...p)=>{const g=fus(G(...p));g.position.set(x,y,z);return g};
// ---- muebles
const silla=(x,z,ry=0,c='#d98a3d')=>pos(G(box(.5,.09,.5,c,0,.5),box(.5,.6,.08,c,0,.82,-.22),...[[-.2,-.2],[.2,-.2],[-.2,.2],[.2,.2]].map(([a,b])=>box(.07,.5,.07,MAD,a,.25,b))),x,0,z,ry);
const mesa=(w,d,c='#c97f3f')=>G(box(w,.1,d,c,0,.8),...[[-1,-1],[1,-1],[-1,1],[1,1]].map(([a,b])=>box(.09,.78,.09,MAD,a*(w/2-.1),.39,b*(d/2-.1))));
const sofa=(w,c,c2)=>G(rbox(w,.5,1,.1,c,0,.35),rbox(w,.75,.3,.1,c,0,.65,-.42),rbox(.26,.68,1,.09,c,-w/2+.08,.45),rbox(.26,.68,1,.09,c,w/2-.08,.45),rbox(.5,.4,.16,.06,c2,-w/4,.75,-.2),rbox(.5,.4,.16,.06,'#ffffff',w/4,.75,-.2));
const cama=(w,d,c)=>G(box(w,.34,d,MAD,0,.2),rbox(w-.1,.26,d-.12,.08,'#ffffff',0,.48),rbox(w-.04,.2,d*.62,.07,c,0,.56,d*.16),rbox(w*.38,.18,.4,.07,'#fff7e6',-w*.24,.68,-d*.36),rbox(w*.38,.18,.4,.07,'#fff7e6',w*.24,.68,-d*.36),box(w+.1,.95,.1,MAD,0,.5,-d/2));
const closet=(w)=>G(box(w,2.1,.6,'#fdf3df',0,1.05),box(.04,2,.62,'#c9b48c',0,1.05),box(.06,.3,.66,'#c9974a',-.12,1.05),box(.06,.3,.66,'#c9974a',.12,1.05));
const cocina=n=>{const g=G(box(n,.9,.65,'#fff',0,.45),box(n+.04,.08,.7,'#39404f',0,.93),box(.7,.05,.5,'#1d212b',n*.2,.98),...[[-.17,-.12],[.17,-.12],[-.17,.12],[.17,.12]].map(([a,b])=>cyl(.1,.1,.03,'#e5322d',n*.2+a,1.02,b)),box(.6,.05,.42,'#b9c3cf',-n*.22,.98),cyl(.03,.03,.3,'#8a93a0',-n*.22,1.12,-.22));return g};
const nevera=()=>G(rbox(.8,1.9,.75,.06,'#dfe6ee',0,.95),box(.05,.5,.06,'#8a93a0',-.28,1.35,.4),box(.76,.03,.77,'#9aa4b1',0,1.05));
const inodoro=()=>G(box(.45,.75,.22,'#fff',0,.55,-.25),cyl(.24,.18,.42,'#fff',0,.22,.08),cyl(.27,.27,.07,'#e9f3f8',0,.46,.08));
const lava=()=>G(box(.7,.75,.45,'#fff',0,.4),cyl(.2,.15,.08,'#bfe3f2',0,.8),box(.7,.8,.05,'#9ed3ee',0,1.5,-.2));
const ducha=()=>G(box(1.1,.1,1.1,'#fff',0,.1),box(1.1,1.8,.05,m('#a9dcef'),0,1,.55),box(.05,1.8,1.1,m('#a9dcef'),.55,1,0),cyl(.03,.03,1.9,'#8a93a0',-.4,1.05,-.45),cyl(.16,.16,.05,'#8a93a0',-.3,2,-.35));
const lavadora=()=>G(rbox(.75,.95,.7,.05,'#fff',0,.48),(()=>{const o=cyl(.24,.24,.06,'#7fb6d8',0,.45,.36);o.rotation.x=PI/2;return o})(),box(.7,.1,.05,'#cfd8e2',0,.86,.36));
const tele=()=>G(box(1.7,.45,.45,'#8a5a36',0,.23),box(1.5,.9,.07,'#20232d',0,1),box(1.38,.78,.08,'#63c4ff',0,1,.01));
const mata=(s=1)=>maceta(0,0,0,s);
// ---- planta baja: x -5..5, z 7.5..-2.5
function baja(){return fus(G(box(10,.08,10,'#c9bca8',0,.04,2.5),piso(-5,7.5,-2.1,2.5,'#f4efe4',.09),piso(-2.1,7.5,5,2.5,'#de9550',.09),piso(-.2,2.5,1,-2.5,'#de9550',.09),piso(1,2.5,5,-2.5,'#e8a766',.09),piso(-5,2.5,-.2,0,'#bfe0ec',.09),piso(-5,0,-.2,-2.5,'#eeb877',.09),
 mu(-4.92,7.42,4.92,7.42),mu(-4.92,7.42,-4.92,-2.42),mu(4.92,7.42,4.92,-2.42),mu(-4.92,-2.42,4.92,-2.42),mu(-4.92,2.5,-.2,2.5,H1,M2),mu(1,2.5,4.92,2.5,H1,M2),mu(-.2,2.5,-.2,-2.42,H1,M2),mu(1,2.5,1,-2.42,H1,M2),mu(-4.92,0,-.2,0,H1,M2),
 pta(1.1,2.1,3.5,0,7.5,'#8a3f22'),ven(2.6,1.2,-.6,1.55,7.52),ven(1.1,1,-3.1,1.65,7.52),box(1.8,.12,.9,'#e5322d',3.5,2.5,7.9),
 pta(.85,2,-.12,.1,-1.2,'#fff3d8',PI/2),pta(.85,2,-.12,.1,1.2,'#fff3d8',PI/2),pta(.85,2,.92,.1,1.4,'#fff3d8',-PI/2),
 ven(1.6,1.1,3,1.6,-2.5,PI),ven(1.4,1.1,-3.2,1.6,-2.5,PI),pta(.95,2.1,.4,0,-2.5,'#8fc9e6',PI)))}
const MB={cocina:[mb(-4.45,.1,5,pos(cocina(2.7),0,0,.3,PI/2)),mb(-4.4,.1,3.1,pos(nevera(),0,0,0,PI/2)),mb(-2.75,.1,4.6,box(.8,.9,1.7,'#fff',0,.45),box(.95,.08,1.85,'#39404f',0,.93),cyl(.16,.1,.12,'#ffcf4a',0,1.03,.3),sph(.08,'#e5322d',0,1.12,.3))],
 comedor:[mb(-.35,.1,4.9,mesa(1.5,1.1),silla(-.42,.85,PI),silla(.42,.85,PI),silla(-.42,-.85),silla(.42,-.85),pos(mata(.6),0,.84,0))],
 sala:[mb(3.25,.1,3.4,sofa(2.6,'#1fa38f','#ffcf4a')),mb(3.2,.1,5,rbox(1.3,.12,.7,.04,'#8a5a36',0,.42),box(.9,.36,.4,'#6b4326',0,.2),box(.3,.05,.22,'#e5322d',.2,.5)),mb(4.55,.1,6.9,mata(1.15)),mb(1.7,.1,6.8,pos(tele(),0,0,0,PI))],
 cuartos:[mb(3,.1,-.55,cama(2,2.3,'#e5548a')),mb(3.2,.1,2.05,closet(2.4)),mb(4.55,.1,-1.6,box(.5,.55,.5,MAD,0,.28),cyl(.05,.05,.3,'#777',0,.7),cyl(.12,.24,.26,'#ffe28a',0,.95)),mb(-3.5,.1,-1.25,cama(1.5,2,'#3f8ff0')),mb(-1.6,.1,-2,box(1.2,.08,.6,MAD,0,.75),box(.08,.75,.6,MAD,-.55,.37),box(.08,.75,.6,MAD,.55,.37),box(.6,.4,.05,'#20232d',0,1.02,-.1),silla(0,.6,PI))],
 bano:[mb(-4.3,.1,1.75,ducha()),mb(-2.7,.1,2.1,inodoro()),mb(-1.5,.1,2.15,lava())]};
// ---- segundo piso: pasillo z 7.5..6.2, apartamentos z 6.2..-2.5
function alta(){const g=G(box(10.1,.2,10.1,'#e9dcc0',0,-.1,2.5),piso(-5,7.5,5,6.2,'#efe6d2',.02),mu(-4.92,6.2,4.92,6.2,H2),mu(-4.92,6.2,-4.92,-2.42,H2),mu(4.92,6.2,4.92,-2.42,H2),mu(-4.92,-2.42,4.92,-2.42,H2),mu(0,6.2,0,-2.42,H2,CR),baran(8.8,.6,.02,7.42,0,'#2d3038',.8,.32),baran(1.2,4.95,.02,6.85,PI/2,'#2d3038',.8,.3));
 for(const s of[-1,1]){const c=s<0?'#f2b84f':'#8fcb84',c2=s<0?'#f0a35a':'#7dbf9f';g.add(piso(0,6.2,s*5,2.4,c,.04),piso(0,2.4,s*2.2,.4,'#ece2cd',.04),piso(s*2.2,2.4,s*5,.4,'#bfe0ec',.04),piso(0,.4,s*5,-2.5,c2,.04),mu(s*1.4,2.4,s*4.92,2.4,H2,M2),mu(s*2.2,2.4,s*2.2,.4,H2,M2),mu(s*1.4,.4,s*4.92,.4,H2,M2),pta(1,2,s*1.35,0,6.27,s<0?'#8a3f22':'#1f7f86'),ven(1.7,1.1,s*3.3,1.45,6.27),ven(1.9,1.1,s*2.8,1.45,-2.5,PI),pta(.8,1.9,s*2.13,.05,1.2,'#fff3d8',-s*PI/2),ven(1,.9,s*5,1.5,4.2,s*PI/2))}
 return fus(g)}
const MA={sala:[],bano:[],lav:[],cuarto:[]};
for(const s of[-1,1]){MA.sala.push(mb(s*4.2,.07,4.3,pos(sofa(2,s<0?'#e5548a':'#3f6fe0','#ffcf4a'),0,0,0,-s*PI/2)),mb(s*.45,.07,4,pos(cocina(2.4),0,0,0,s*PI/2)),mb(s*2.4,.07,4.2,mesa(.9,.9),silla(0,.7,PI),silla(0,-.7)));MA.bano.push(mb(s*4.3,.07,1.1,ducha()),mb(s*3.1,.07,2,inodoro()));MA.lav.push(mb(s*.55,.07,1.4,pos(lavadora(),0,0,0,s*PI/2),pos(rbox(.5,.35,.4,.06,'#ffcf4a',0,1.12),0,0,0)));MA.cuarto.push(mb(s*3.1,.07,-1.1,cama(1.7,2,s<0?'#7a5cf0':'#ff8a3d')),mb(s*1,.07,-2,closet(1.4)))}
function techo(){return fus(G(pos(techoP(10.1,8.7,0,'#d98872'),0,0,1.9),box(10.1,.14,1.25,CR,0,.02,6.85),tinaco(-2.9,.1,-.6,.95),tinaco(2.9,.1,-.6,.95),...[-1,1].map(s=>{const p=G(box(1.9,.08,1.3,'#2b3f78'),box(1.94,.05,.05,'#dfe6ee',0,.05),box(.05,.05,1.3,'#dfe6ee',0,.05),box(.05,.05,1.3,'#dfe6ee',-.6,.05),box(.05,.05,1.3,'#dfe6ee',.6,.05));p.rotation.x=.35;p.position.set(s*2.5,.6,3.4);return p})))}
// ---- cochera, jardín y patio
const NS=16,escalones=()=>[...Array(NS)].map((_,i)=>{const h=(i+1)*(Y2+.02)/NS,g=fus(G(box(1.12,h,.31,i%2?'#f3e6c8':'#ead9b4',0,h/2),box(1.16,.06,.34,'#c9744a',0,h)));g.position.set(-4.42,0,12.2-i*.297);return g});
const barandaE=()=>{const a=box(.09,.09,5.6,'#2d3038',-3.82,2.42,9.95);a.rotation.x=Math.atan2(Y2,4.6);return fus(G(a,...[0,1,2,3,4].map(i=>box(.07,1,.07,'#2d3038',-3.82,.45+i*.69+.0,12.1-i*1.1))))};
const cochera=()=>{const o=suelo(5.8,5,60,'#d8d3ca',['#c3beb4','#ece9e2'],rejilla(1.45,1.25,'#b0a99f'));o.position.set(-.9,.07,10);return o};
const porche=()=>fus(G(...[[-3.7,12.2],[1.9,12.2]].map(([x,z])=>box(.18,2.75,.18,MAD,x,1.37,z)),box(5.9,.18,.18,MAD,-.9,2.78,12.2),...[0,1,2,3,4,5,6].map(i=>box(.12,.13,4.8,'#c07c45',-3.7+i*.933,2.92,9.95))));
const cesped=(w,d)=>suelo(w,d,60,'#7cc25a',['#5fa04c','#9ad97a','#6cb055'],motas(120,['#ff7aa8','#ffd23f','#fff'],.05));
const jardinF=()=>{const g=new T.Group(),c=cesped(3,5);c.position.set(3.5,.06,10);g.add(c,fus(G(...[0,1,2,3,4].map(i=>box(1.1,.07,.62,'#f1ece0',3.5,.09,8.2+i*.92)),pos(maceta(0,0,0,1.1),4.6,0,8.1),pos(maceta(0,0,0,1.1),2.4,0,8.1),sph(.42,'#3d9950',4.55,.35,10.4),sph(.34,'#52b562',4.6,.3,11.2),sph(.36,'#3d9950',2.4,.3,11.6),box(.08,1,.08,'#3a4350',2.35,.5,12.2),rbox(.45,.4,.6,.08,'#e5322d',2.35,1.15,12.2))));return g};
const patio=()=>{const c=cesped(10,5);c.position.set(0,.06,-5);const g=G(c);g.add(fus(G(...[0,1,2,3].map(i=>box(.9,.07,.6,'#f1ece0',.4,.09,-3.1-i*.95)))));return g};
const PT={terraza:[mb(3.1,.06,-4,box(3.5,.08,2.7,'#c98a55',0,.04),...[[-1.6,-1.2],[1.6,-1.2],[-1.6,1.2],[1.6,1.2]].map(([x,z])=>box(.15,2.4,.15,MAD,x,1.2,z)),box(3.6,.15,.15,MAD,0,2.45,-1.2),box(3.6,.15,.15,MAD,0,2.45,1.2),...[0,1,2,3,4].map(i=>box(.12,.12,2.8,'#c07c45',-1.6+i*.8,2.58,0)),pos(mesa(1.5,.9),0,.08,0),pos(silla(-.4,-.8),-.4,.08,-.8),pos(silla(.4,-.8),.4,.08,-.8))],
 asador:[mb(.0+1.0,.06,-6.6,box(1,.8,.65,'#b5573f',0,.4),box(1.05,.08,.7,'#39404f',0,.84),box(.8,.03,.5,'#ff8a2b',0,.89),box(.24,.09,.16,'#8a3f22',-.2,.94),box(.24,.09,.16,'#8a3f22',.18,.94,.1))],
 huerto:[mb(-3.4,.06,-6.4,box(2.6,.4,1.1,MAD,0,.2),box(2.4,.05,.9,'#5d3b26',0,.42),...[...Array(10)].map((_,i)=>sph(.19,i%2?'#3d9950':'#7bd06a',-1+(i%5)*.5,.55,i<5?-.22:.22)),...[0,2,4].map(i=>sph(.08,'#e5322d',-1+i*.5,.72,-.1)))],
 extra:[mb(-4.1,.06,-3.7,arbol(0,0,.8)),mb(-1.7,.06,-4,box(1.6,.1,.5,'#c07c45',0,.45),box(1.6,.4,.08,'#c07c45',0,.75,.22),box(.1,.45,.45,MAD,-.65,.22),box(.1,.45,.45,MAD,.65,.22))]};
// casa típica: enorme y desaprovechada
function casona(){const g=G(box(9.4,5.6,12,'#ef9f7a',0,2.8),box(9.46,.5,12.06,'#b5573f',0,.25),box(9.6,.2,12.2,CR,0,2.8),techoP(9.4,12,5.6),pta(1.4,2.3,0,0,6,'#5b3018'),box(2.2,.14,1.1,CR,0,2.55,6.4),tinaco(2.6,5.7,-3),...[-3.3,3.3].flatMap(x=>[ven(1.5,1.3,x,1.6,6),ven(1.5,1.3,x,4.2,6)]),ven(1.6,1.3,0,4.2,6));for(const z of[-3.5,0,3.5])g.add(ven(1.3,1.1,4.7,4.2,z,PI/2),ven(1.3,1.1,4.7,1.6,z,PI/2));return fus(g)}
export {Z,Y2,H1,H2,NS,baja,alta,techo,MB,MA,PT,escalones,barandaE,cochera,porche,jardinF,patio,casona,mb,sofa,mata,tele,mu,mesa};
