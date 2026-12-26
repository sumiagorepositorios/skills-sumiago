import * as B from './base.js';import {corazon} from './sprites.js';
const {g:_,W,H,PC,cv,D,L,A,Z,w,cl,lp,sm,pr,ea,pop,sn,PI,rnd,INK,sh,rr,ci,pl,poly,tx,at,lg,rg,dr,per,LEO,MIA,PAPA,MAMA,chispas,rayos,equis,flecha}=B;
const g=cv.getContext('2d');
const S=PC?.74:1.04,CX=W/2,CY=PC?530:880;           // escenario: unidades centradas; piso en y=330
const VEC={col:'#1fa36b',hair:'calvo',pan:'#4a4a68',s:1.16,zap:'#333'},VEN={col:'#ff8a00',hair:'papa',hc:'#222',pan:'#34406e',s:1.1,gorra:'#e5322d',zap:'#222'};
const img=s=>new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.src=s});
// ---------- fondos ----------
const nube=(x,y,s,a=.9)=>at(x,y,s,0,()=>{g.fillStyle='#fff';g.beginPath();for(const [a,b,r] of[[-70,10,42],[-20,-18,56],[40,-8,48],[84,14,34]]){g.moveTo(a+r,b);g.arc(a,b,r,0,7)}g.roundRect(-104,-6,214,56,28);g.fill()},a);
function cielo(a,b,t,sol){g.fillStyle=lg(0,-900,0,500,a,b);g.fillRect(-1500,-1000,3000,2200);if(sol){rayos(sol[0],sol[1],900,t,.35);g.fillStyle=rg(sol[0],sol[1],200,'#fff','#ffe66b','rgba(255,230,107,0)');g.fillRect(sol[0]-200,sol[1]-200,400,400)}for(let i=0;i<6;i++)nube(((i*520+t*14)%3100)-1550,-560+(i%3)*150,.8+(i%2)*.4,.85)}
function pasto(y=250,c1='#7ddb5b',c2='#2fa84f'){g.fillStyle='#a6e86f';g.beginPath();g.moveTo(-1500,y+20);for(let x=-1500;x<=1500;x+=60)g.lineTo(x,y-46+sn(x*.004+1)*34);g.lineTo(1500,1300);g.lineTo(-1500,1300);g.fill();g.fillStyle=lg(0,y,0,1000,c1,c2);g.beginPath();g.moveTo(-1500,1300);for(let x=-1500;x<=1500;x+=60)g.lineTo(x,y+sn(x*.003)*14);g.lineTo(1500,1300);g.fill();for(let i=0;i<46;i++){const x=-1450+i*64+rnd(i)*40,yy=y+130+rnd(i+40)*560;sh(null,()=>{pl(x-9,yy-15,x,yy,x+9,yy-17)},5,'rgba(20,120,60,.45)');if(i%4===0)sh(['#ff4d8d','#ffd23f','#fff'][i%3],()=>ci(x+22,yy,8),0)}}
function estudio(a,b,p,t,ray='255,255,255'){g.fillStyle=rg(0,-120,1250,a,b);g.fillRect(-1500,-1000,3000,2300);rayos(0,-120,1300,t,.2,ray);g.fillStyle=p;g.beginPath();g.ellipse(0,930,1800,650,0,0,7);g.fill()}
const cartel=(t,t0,n,txt,c='#e5322d')=>{const k=pop(t,t0,.45);g.font='400 74px Lilita';const m=g.measureText(txt).width;at(0,-405,k*Math.min(1,900/(m+178)),(1-k)*-.2,()=>{const x=-(m+178)/2;sh('#fff',()=>rr(x,-62,m+178,124,62),8);sh(c,()=>ci(x+62,0,48),0);tx(n,x+62,4,72,'#fff');tx(txt,x+126,5,74,INK,{al:'left'})})};
const pant=(k,x,y,s,fn,b)=>{at(x,y,s,0,()=>{dr(k,0,0);g.save();g.beginPath();rr(...b);g.clip();fn();g.restore()})};
const PM=[-86,-168,172,336,16],PL=[-172,-132,344,204,8];
const manos=(g0,t)=>g0;
const corz=(x,y,s,a=1)=>at(x,y,s,0,()=>sh('#ff3d5e',()=>corazon(30),5),a);
// ---------- escenas ----------
const SC=[];const sc=(l,f,tr)=>SC.push({a:L[l].a-.24,f,tr});
// 1. tres caminos, tres puertas
sc('gancho',t=>{cielo('#1fb5ff','#ffe9a3',t,[0,-330]);pasto(150);
 const T0=[w('gancho','tres'),w('gancho','decisiones'),w('gancho','cambien')],X=[-330,0,330],Y=[-30,-90,-30];
 X.forEach((x,i)=>{g.fillStyle='#ffdf9e';g.strokeStyle='#c98f45';g.lineWidth=7;g.beginPath();g.moveTo(-60+i*20-40,560);g.quadraticCurveTo(x*.45-30,300,x-46,Y[i]+122);g.lineTo(x+46,Y[i]+122);g.quadraticCurveTo(x*.45+60,300,60+i*20+20,560);g.fill();g.stroke()});
 g.fillStyle='#ffdf9e';g.beginPath();g.moveTo(-98,552);g.quadraticCurveTo(-190,800,-420,1300);g.lineTo(420,1300);g.quadraticCurveTo(190,800,98,552);g.fill();g.strokeStyle='#c98f45';g.lineWidth=7;for(const q of[-1,1]){g.beginPath();g.moveTo(q*98,552);g.quadraticCurveTo(q*190,800,q*420,1300);g.stroke()}
 X.forEach((x,i)=>{const k=ea(t,T0[i],.4),c=['#e5322d','#2f7bff','#8e5cff'][i];at(x,Y[i],1+.13*sn(PI*pr(t,T0[i],.45)),0,()=>{if(k)rayos(0,0,330,t+i,.75*k,'255,240,130');sh('#8a4b22',()=>rr(-98,-140,196,268,[98,98,8,8]));sh(k?'#fff7b0':'#54305f',()=>rr(-78,-118,156,240,[78,78,4,4]),5);if(k)tx('?',0,10,130*k,'#ffb300',{st:'#fff',lw:12});g.save();g.translate(-78,0);g.transform(lp(1,.2,k),lp(0,-.16,k),0,1,0,0);sh(c,()=>rr(0,-118,156,240,[78,78,4,4]),6);tx(i+1,78,-10,110,'#fff',{st:INK,lw:12});sh('#ffd23f',()=>ci(132,34,10),4);g.restore()});chispas(x,Y[i],t,T0[i])});
 const gira=t>T0[0]-.15&&t<Z('gancho')+9,sal=w('gancho','hoy'),j=Math.abs(sn(cl((t-sal)/.5)*PI))*46;
 per({...LEO,x:-150,y:470,s:1.02,back:gira,moch:1,look:[.5+.3*sn(t*1.5),-.2],mood:'wow',jump:j,L:gira?[-140,-330+sn(t*9)*12]:[-92,-196],R:gira?[80,-196]:[70,-330]},t);
 per({...MIA,x:150,y:470,s:1,back:gira,moch:1,look:[-.5+.3*sn(t*1.7),-.2],mood:'feliz',jump:j*.8,R:gira?[150,-400+sn(t*9+1)*12]:[128,-400+sn(t*8)*18],L:[-90,-196]},t)});
// 2. lo que no necesitas
sc('no',t=>{estudio('#ffd45e','#ff8a3c','#ffb14d',t);const I=[['local',-335,w('no','local')],['oficina',0,w('no','oficina')],['genio',335,w('no','genio')]];
 I.forEach(([k,x,t0],i)=>{const p=pop(t,t0-.32);dr(k,x,-300+sn(t*2+i)*6,p*.98,(1-p)*.5);equis(x,-300,t,t0+.12,.95)});
 const n=I.filter(q=>t>q[2]).length,sh_=t<Z('no')-.15?sn(t*11)*.6:0;
 per({...MIA,x:0,y:440,s:1.12,look:[sh_,0],mood:n<3?'firme':'risa',tilt:sh_*.05,L:n===3?[-128,-260]:[-70,-190],R:n===3?[128,-260]:[70,-190],talk:0},t);
 if(n===3)for(const q of[-1,1])tx('¡NO!',q*285,150,96*pop(t,I[2][2]+.2),'#fff',{st:INK,lw:16})});
// 3. tu tiempo
sc('tiempo',t=>{estudio('#7be7ff','#2563eb','#3f86f5',t);const r=w('tiempo','regalas'),k=w('tiempo','tu'),c=ea(t,k-.28,.35);
 if(c<1){at(0,0,1,0,()=>{per({...LEO,x:-230,y:400,s:1.12,look:[.8,-.1],mood:t<r?'feliz':'triste',tilt:t<r?0:.08,R:[125,-270],L:[-80,-196]},t);
  const q=pop(t,w('tiempo','algo')-.2);if(t<r)at(20,40+sn(t*5)*8,q,0,()=>{rayos(0,0,230,t,.6,'255,240,130');sh('#ffd23f',()=>ci(0,0,78),8,'#fff');tx('?',0,6,120,INK)});
  const f=pop(t,r-.5);pant('movil',290,-10,f*1.25,()=>{const y=-(t*420%210);for(let i=0;i<4;i++){sh(['#ff4d8d','#8e5cff','#ffb300','#17a86b'][(i+Math.floor(t*2))%4],()=>rr(-78,-160+i*210+y,156,196,12),0);sh('#fff',()=>poly(-18,-84+i*210+y,28,-60+i*210+y,-18,-36+i*210+y),0)}},PM);
  if(t>r-.1)for(let i=0;i<14;i++){const u=((t-r)*1.1-i*.14);if(u>0&&u<1){const e=sm(u);dr('mini',lp(-120,290,e),lp(90,-20,e)-sn(e*PI)*(130+rnd(i)*110),lp(1.25,.35,e),u*7)}}},1-c)}
 if(c>0){const p=pop(t,k-.25,.5);rayos(0,-60,700,t*2,.6,'255,240,130');at(0,-90,p*1.42,0,()=>{dr('reloj',0,0);sh(null,()=>pl(0,0,Math.cos(t*7)*96,sn(t*7)*96),11);sh(null,()=>pl(0,0,Math.cos(t*.9)*62,sn(t*.9)*62),16);sh('#e5322d',()=>ci(0,0,14),5)});tx('TU TIEMPO',0,265,180*pop(t,w('tiempo','tiempo')-.1),'#ffe14d',{st:INK,lw:28});chispas(0,-90,t,k,{n:34,r:560})}});
// 4. aprende una habilidad
sc('d1',t=>{estudio('#c8ff9a','#17a86b','#3cc47c',t);cartel(t,A('d1'),'1','APRENDE UNA HABILIDAD');const c=w('d1','cambia'),v=w('d1','videos'),u=w('d1','creando'),n=t>u-.35;
 const e=ea(t,v+.25,.7);
 if(t<c-.1){const p=pop(t,w('d1','aprende')-.1);dr('foco',0,-150+sn(t*3)*10,p*1.15);if(t>w('d1','habilidad'))rayos(0,-170,420,t,.5,'255,240,120');per({...LEO,x:-255,y:440,s:1.12,look:[.5,-.6],mood:'wow',R:[120,-390],L:[-80,-196]},t);per({...MIA,x:255,y:440,s:1.12,look:[-.5,-.6],mood:'risa',L:[-120,-390],R:[80,-196]},t);chispas(0,-150,t,w('d1','habilidad'))}
 else{at(0,0,1,0,()=>{
  pant('movil',-330,-60,pop(t,c-.1)*1.22,()=>{const y=-((n?u*500:t*500)%210);for(let i=0;i<4;i++){sh(n?'#b9bdd0':['#ff4d8d','#8e5cff','#ffb300','#2f7bff'][(i+Math.floor((n?u:t)*2.4))%4],()=>rr(-78,-160+i*210+y,156,196,12),0);sh('#fff',()=>poly(-18,-84+i*210+y,28,-60+i*210+y,-18,-36+i*210+y),0)}},PM);if(n)equis(-330,-60,t,u-.25,.9);
  pant('laptop',255,-30,pop(t,c+.15)*.98,()=>{g.fillStyle=n?'#fff':'#30385f';g.fillRect(-180,-140,360,220);if(n){const q=(i)=>pop(t,u+i*.14);sh('#e5322d',()=>rr(-172,-132,344,34,0),0);at(-100,-30,q(0),0,()=>sh('#ffd23f',()=>rr(-56,-50,112,100,12),4));at(-100,-30,q(1),0,()=>sh('#ff4d8d',()=>poly(-34,34,0,-26,34,34),4));for(let i=0;i<3;i++)sh(['#2f7bff','#17a86b','#ff8a00'][i],()=>rr(-20,-70+i*36,170*q(i+1),20,8),0)}else tx('zzz',0,-30,70,'#6b76ad')},PL);
  if(n){const h=ea(t,u,.9);sh(null,()=>{g.moveTo(255,-170);g.quadraticCurveTo(240,-210,255,-160-60*h)},22);sh(null,()=>{g.moveTo(255,-170);g.quadraticCurveTo(240,-210,255,-160-60*h)},11,'#4ccf5a');dr('hojas',250,-195-45*h,h*.72)}
  const X=lp(-330,150,e),Y=-60-sn(e*PI)*250;if(!n||e<1)at(X,Y-(e?0:0),pop(t,w('d1','hora')-.1)*(1-.0*e),0,()=>{sh('#ffd23f',()=>ci(0,0,92),9,'#fff');tx('1',0,-16,96,INK);tx('HORA',0,46,40,INK)});
  per({...LEO,x:-20,y:470,s:1.12,look:[n?.8:-.8,-.4],mood:n?'risa':'triste',L:n?[-90,-200]:[-120,-300],R:n?[135,-390]:[80,-196],jump:n?Math.abs(sn((t-u)*7))*24*(t<u+1.4):0},t);chispas(255,-60,t,u,{r:380})})}});
// 5. aprende a vender
const lluvia=(t,a)=>{g.save();g.globalAlpha=a;g.strokeStyle='#e2f6ff';g.lineWidth=6;g.lineCap='round';g.beginPath();for(let i=0;i<130;i++){const x=-1450+rnd(i)*2900,y=((rnd(i+60)*1500+t*1500)%1500)-850;g.moveTo(x,y);g.lineTo(x-10,y+46)}g.stroke();g.restore()};
sc('d2',t=>{const i0=w('d2','insistir'),es=w('d2','es',1),lle=ea(t,es-.15,.75),so=w('d2','problema');
 g.fillStyle=lg(0,-900,0,500,'#3558d6','#77d7f7');g.fillRect(-1500,-1000,3000,2200);if(t>so-.2)rayos(120,-200,1100,t,.45*ea(t,so-.2,.4),'255,240,130');for(let i=0;i<7;i++)nube(-1350+i*440+sn(t*.5+i)*20,-600+(i%2)*70,1.7,.8);pasto(270,'#58d6a0','#168a78');
 const m=ea(t,w('d2','vender',1)-.3,.4)*(1-ea(t,es-.2,.35));
 per({...VEC,x:140,y:440,mood:lle>.9?'risa':'triste',look:[lle>.4?-.8:m>.5?-.7:.1,lle>.9?0:.3],tilt:lle>.9?0:.07,L:lle>.95?[-92,-210]:[-34,-230],R:lle>.95?[125,-380]:[34,-222],jump:t>so?Math.abs(sn((t-so)*8))*22:0},t);
 if(m>0)at(-620+360*m,0,1,0,()=>{per({...VEN,x:0,y:440,s:1.1,mood:'firme',talk:1,look:[.8,0],R:[95,-330]},t);dr('mega',165,70+sn(t*30)*4,.95,-.05);for(let i=0;i<3;i++)sh(null,()=>g.arc(250,65,50+i*42+(t*120%42),-.55,.55),13,'#ffe14d')});
 if(m>0)equis(-250,130,t,i0,1.75);
 lluvia(t,.75);cartel(t,A('d2'),'2','APRENDE A VENDER','#2f7bff');
 if(lle>0){const x=lp(-760,-120,lle);per({...MIA,x,y:440,s:1.12,mood:'feliz',look:[.8,-.1],walk:lle<1?t*2.4:0,R:[112,-372],L:[-80,-196],over:(a,b)=>{}},t);dr('sombrilla',x+145,-72,1.2,.06);corz(10,-20-60*pr(t,so-.4,1),pop(t,so-.4)*1.5);chispas(20,-60,t,so,{r:420})}});
// 6. like
sc('like',t=>{estudio('#ffb1c8','#ff2e63','#ff6f91',t);const k=w('like','like'),b=1-.2*sn(PI*pr(t,k-.12,.28)),s=w('like','seguimos');
 at(0,-150,pop(t,A('like')-.05,.5)*b,sn(t*4)*.04,()=>dr('like',0,0,1.12));
 for(let i=0;i<22;i++){const u=(t-k)*.75-i*.045;if(u>0&&u<1)corz(sn(i*2.2)*(140+u*430),-150-u*560+sn(u*8+i)*20,(.9+rnd(i))*(1-u*.4),1-u)}
 chispas(0,-150,t,k,{n:36,r:520,cols:['#fff','#ffd23f','#ffe9ef']});
 const j=t>k?Math.abs(sn((t-k)*6.5))*52:0;
 per({...LEO,x:-300,y:460,s:1.08,mood:t>k?'risa':'feliz',look:[.5,-.4],jump:j,R:t>k?[100,-430]:[120,-380],L:t>k?[-110,-420]:[-85,-196]},t);per({...MIA,x:300,y:460,s:1.08,mood:t>k?'risa':'feliz',look:[-.5,-.4],jump:t>k?Math.abs(sn((t-k)*6.5+.8))*52:0,L:t>k?[-100,-430]:[-120,-380],R:t>k?[110,-420]:[85,-196]},t);
 const q=pop(t,s-.1);if(q)at(0,320,q,-.03,()=>{sh('#ffe14d',()=>rr(-235,-58,470,116,58),9);tx('¡SEGUIMOS!',0,4,84,INK)})});
// 7. hazlo con tus padres
sc('d3',t=>{cielo('#ff9d5c','#fff0a8',t,[330,-260]);const h=w('d3','hazlo'),p=ea(t,h-.35,.6),e=ea(t,h+.55,1.5),n0=w('d3','no');
 const an=-.24;g.save();g.translate(0,330);g.rotate(an);g.fillStyle=lg(0,0,0,900,'#8fdc5a','#2b9c4b');g.beginPath();g.rect(-1700,0,3400,1500);g.fill();g.fillStyle='#ffe0a0';g.fillRect(-1700,0,3400,34);g.restore();
 const pt=(x)=>330+Math.tan(an)*x;
 cartel(t,A('d3'),'3',t<w('d3','hazlo')-.1?'NO LO HAGAS SOLO':'HAZLO CON TUS PADRES','#8e5cff');
 const es=t<h-.35?sn(t*24)*3+Math.min(0,sn(t*2.4))*16:0,rx=130+e*200+es,ry=pt(rx)-172;
 dr('bandera',455,pt(455)-120,.85);
 const emp=(o,x,ex)=>per({...o,x,y:pt(x)+16,look:[.8,p>.5?-.1:.2],lean:.17,walk:e>0&&e<1?t*1.8:0,L:[88,-300],R:[108,-268],...ex},t);
 if(p>0){emp(PAPA,lp(-1000,-370,p)+e*200,{mood:e===1?'risa':'feliz',walk:e<1?t*2:0});emp(MAMA,lp(-900,-225,p)+e*200,{mood:e===1?'risa':'feliz',walk:e<1?t*2:0})}
 emp(LEO,-80+e*200+es,{s:1.05,mood:p<.6?'triste':e===1?'risa':'feliz'});
 dr('roca',rx,ry,.88,e*1.9*0+sn(t*24)*.008*(t<h));
 if(t<h-.3)for(let i=0;i<3;i++){const u=(t*1.5+i/3)%1;at(-60-u*50,pt(-80)-500-u*36,1-u,0,()=>sh('#5cc8ff',()=>{g.moveTo(0,-24);g.quadraticCurveTo(22,8,0,14);g.quadraticCurveTo(-22,8,0,-24)},5))}
 else{for(let i=0;i<3;i++)corz(-250+i*140+e*200,pt(-100)-470-40*Math.abs(sn(t*4+i)),pop(t,h+.2+i*.12)*1.3);chispas(330,ry,t,h+1.9,{r:420})}});
// 8. Sumiago: autorización + clase con IA
let logo,logoB;
const chapa=(t,t0,y=-420,s=1)=>at(0,y,pop(t,t0,.5)*s,0,()=>{sh('#fff',()=>rr(-255,-82,510,164,82),9,'#e5322d');g.drawImage(logo,-208,-69,416,138.5)});
sc('sumi',t=>{const m=w('sumi','aprendes')-.2;if(t<m){cielo('#8a5cff','#ffc2e2',t,[0,-200]);pasto(270,'#8fdc5a','#2b9c4b');chapa(t,w('sumi','sumiago')-.35);
  const p=pop(t,w('sumi','autorización')-.55,.5),f=pr(t,w('sumi','padres')-.1,.8),q=w('sumi','representantes');
  at(0,-20,p*.92,-.02,()=>{dr('papel',0,0);if(f>0){g.save();g.beginPath();g.rect(-160,90,320*f,110);g.clip();sh(null,()=>{g.moveTo(-130,160);g.bezierCurveTo(-90,60,-70,210,-40,140);g.bezierCurveTo(-20,90,0,200,30,140);g.bezierCurveTo(50,110,70,170,130,130)},9,'#1c56c9');g.restore()}const z=pr(t,q,.18);if(z>0)dr('sello',138,150,lp(2.6,1.05,sm(z)),-.2,z)});chispas(130,120,t,q+.15,{r:260,cols:['#22b14c','#fff','#ffd23f']});
  per({...MAMA,x:-385,y:450,look:[.8,-.1],mood:'feliz',R:[118,-300],L:[-80,-196]},t);per({...LEO,x:385,y:460,s:1.02,look:[-.8,-.2],mood:t>q?'risa':'feliz',L:t>q?[-90,-420]:[-90,-200],R:t>q?[110,-420]:[90,-200],jump:t>q?Math.abs(sn((t-q)*7))*36:0},t)}
 else{estudio('#8ff7ff','#5b3df0','#7a5cff',t);chapa(t,m-5);
  const p=pop(t,m,.5),ia=w('sumi','inteligencia'),mk=w('sumi','marketing');
  pant('laptop',0,-60,p*1.55,()=>{sh('#fff',()=>g.rect(-180,-140,360,220),0);tx('MARKETING DIGITAL',0,-104,36,'#e5322d',{mw:320});for(let i=0;i<5;i++){const k=pop(t,mk+.1+i*.1),hh=(26+i*24)*k;sh(['#ff8a00','#ffd23f','#17a86b','#2f7bff','#8e5cff'][i],()=>rr(-150+i*42,60-hh,32,hh,6),0)}for(let i=0;i<3;i++)sh('#dfe6ff',()=>rr(76,-60+i*36,88*pop(t,mk+.2+i*.12),22,8),0)},PL);
  ['iG','iM','iV','iP'].forEach((k,i)=>{const a=pop(t,mk-.1+i*.13),x=[-418,-418,418,418][i],y=[-265,-108,-108,-265][i];dr(k,x,y+sn(t*3+i)*10,a*(i%3?1:1.05),sn(t*2+i)*.08)});
  const r=pop(t,ia-.25,.5);dr('robot',0,lp(420,225,r)+sn(t*4)*7,r*1.02,sn(t*3)*.05);chispas(0,200,t,ia,{r:460,cols:['#46f0ff','#fff','#ffd23f']});
  per({...LEO,x:-300,y:470,s:1.06,look:[.7,-.3],mood:t>ia?'wow':'feliz',R:[118,-360],L:[-80,-196]},t);per({...MAMA,x:320,y:470,s:1.1,look:[-.7,-.3],mood:'risa',L:[-118,-330],R:[80,-196]},t)}});
// 9. portada de negocio
sc('port',t=>{estudio('#fff3a0','#ff9f1c','#ffc14d',t);const f=w('port','foto'),p=w('port','productos'),e=w('port','enlaces'),z=pop(t,A('port')-.1,.5);
 pant('movil',0,-60,z*1.95,()=>{sh(lg(-86,-168,86,-60,'#e5322d','#ff7a59'),()=>g.rect(-90,-172,180,108),0);tx('MI NEGOCIO',0,-142,25,'#fff');
  const a=pop(t,f-.1);sh('#dfe3f2',()=>ci(0,-66,42),6,'#fff');at(0,-66,a,0,()=>{sh('#7be7ff',()=>ci(0,0,40),6,'#fff');g.save();g.beginPath();ci(0,0,38);g.clip();g.restore()});
  ['audif','zapato','planta'].forEach((k,i)=>{const q=pop(t,p-.1+i*.14);at(-54+i*54,18,q,0,()=>{sh('#fff',()=>rr(-25,-32,50,64,9),3,'#cfd5ea');dr(k,0,-4,.2)})});
  ['Mi tienda','WhatsApp','Mis redes'].forEach((k,i)=>{const q=pop(t,e-.1+i*.13);at(0,76+i*35,q,0,()=>{sh(['#e5322d','#17a86b','#2f7bff'][i],()=>rr(-74,-14,148,28,14),0);tx(k,0,1,17,'#fff',{f:'Baloo'})})})},PM);
 if(t>f-.1)at(0,-60-66*1.95,pop(t,f-.1)*1.95,0,()=>{g.save();g.beginPath();ci(0,0,36);g.clip();per({...MIA,x:0,y:196,s:.46,mood:'risa',noglow:1,sh:0},t);g.restore()});
 chispas(0,-190,t,f,{r:300});
 if(t>f&&t<f+.18){g.save();g.globalAlpha=1-(t-f)/.18;g.fillStyle='#fff';g.fillRect(-1500,-1000,3000,2300);g.restore()}
 per({...MIA,x:-370,y:470,s:1.1,look:[.8,-.3],mood:t>f?'risa':'feliz',R:[125,-340],L:[-80,-196]},t);per({...PAPA,x:385,y:470,s:1.13,look:[-.8,-.3],mood:'risa',L:[-125,-330],R:[85,-196]},t);
 at(0,-468,pop(t,A('port')+.3),0,()=>{sh('#fff',()=>rr(-262,-36,524,72,36),6);tx('tunegocio.sumiago.com',0,3,40,INK,{f:'Baloo'})})});
// 10. dropshipping: la cámara sigue el pedido
sc('drop',t=>{const el=w('drop','eligen'),co=w('drop','comparten'),en=w('drop','vendedor'),G=1300;
 const cam=G*(ea(t,co-.3,.6)+ea(t,en-.35,.6));g.fillStyle=lg(0,-900,0,500,'#16c1d9','#c9fff0');g.fillRect(-1500,-1000,3000,2200);rayos(0,-250,1300,t,.2);for(let i=0;i<8;i++)nube(((i*520-cam*.25+4000)%3400)-1700,-590+(i%3)*130,1,.85);pasto(290);
 g.save();g.translate(-cam,0);g.fillStyle='#5c6788';g.fillRect(-1600,455,6000,130);g.strokeStyle='#fff';g.lineWidth=9;g.setLineDash([60,46]);g.beginPath();g.moveTo(-1600,520);g.lineTo(4400,520);g.stroke();g.setLineDash([]);
 if(cam<G){const s=pr(t,el,.2);sh('#8a4b22',()=>rr(-215,120,430,34,10));for(const x of[-180,150])sh('#8a4b22',()=>rr(x,150,32,230,4));
  ['audif','zapato','planta'].forEach((k,i)=>{const y=i===0?-1:1,on=i===0&&t>el;dr(k,-140+i*140,48-(on?ea(t,el,.35)*150:0),pop(t,A('drop')+.15+i*.12)*(on?1.5:.85))});if(t>el)chispas(-140,-100,t,el+.2,{r:240});
  per({...MIA,x:-370,y:440,s:1.1,look:[.8,-.2],mood:t>el?'risa':'feliz',R:t>el?[125,-370]:[110,-250],L:[-80,-196]},t);per({...MAMA,x:370,y:440,look:[-.8,-.1],mood:'feliz',L:[-120,-270],R:[80,-196]},t);
  const q=pop(t,w('drop','dropshipping')-.25);at(0,-385,q,-.03,()=>{sh('#e5322d',()=>rr(-345,-68,690,136,68),9,'#fff');tx('DROPSHIPPING',0,5,88,'#fff')})}
 if(cam>0&&cam<2*G){const x=G;pant('movil',x,-40,1.6,()=>{sh('#fff',()=>g.rect(-90,-170,180,340),0);dr('audif',0,-86,.72);tx('Audífonos',0,6,28,INK,{f:'Baloo'});const b=1-.12*sn(PI*pr(t,co-.05,.25));at(0,86,b,0,()=>{sh('#2f7bff',()=>rr(-76,-28,152,56,28),0);tx('Compartir',0,2,27,'#fff',{f:'Baloo'})})},PM);
  [[-380,-300],[-400,-60],[380,-300],[400,-60]].forEach(([a,b],i)=>{const u=ea(t,co+.05+i*.08,.45);if(u>0){sh(null,()=>pl(x,60,lp(x,x+a,u),lp(60,b,u)),9,'rgba(255,255,255,.8)');at(lp(x,x+a,u),lp(60,b,u),u,0,()=>{sh('#fff',()=>ci(0,0,70),7,'#2f7bff');sh('#fbe3cf',()=>ci(0,-14,26),5);sh(['#e5322d','#8e5cff','#17a86b','#ff8a00'][i],()=>{g.arc(0,52,42,PI,0);g.closePath()},5)});const v=(t*1.6+i*.25)%1;if(u===1)dr('iL',lp(x,x+a,v),lp(60,b,v),.5*sn(v*PI))}});
  per({...MIA,x:x-235,y:450,s:1.02,look:[.8,-.2],mood:'risa',R:[118,-320],L:[-80,-196]},t);per({...MAMA,x:x+245,y:450,s:1.08,look:[-.8,-.2],mood:'risa',L:[-110,-300],R:[80,-196]},t)}
 if(cam>G){const x=2*G,v=ea(t,en-.3,.9);dr('casa',x+330,85,1.15);dr('camion',lp(x-1000,x-230,v),350+sn(t*20)*(v<1?4:0),.98);
  const o=ea(t,w('drop','entrega')-.45,.45);per({...VEC,x:x+430,y:450,s:1.05,mood:o===1?'risa':'feliz',look:[-.8,0],L:[-115,-270],R:[95,-196],jump:o===1?Math.abs(sn((t-Z('drop'))*8))*24:0},t);
  if(o>0){const px=lp(x-60,x+165,o);per({...VEN,x:px,y:450,look:[.8,0],mood:'risa',R:[95,-255],L:[60,-245],walk:o<1?t*2:0},t);dr('caja',px+135,150,.8);chispas(x+300,130,t,w('drop','entrega')+.1,{r:300})}
  at(x-170,-370,pop(t,en),-.03,()=>{sh('#fff',()=>rr(-280,-56,560,112,56),8);tx('EL VENDEDOR ENTREGA',0,4,56,'#e5322d',{mw:500})})}
 g.restore()});
// 11. lo que aprendes es tuyo
sc('verdad',t=>{const p=w('verdad','pero')-.25;if(t<p){estudio('#ffb27a','#d7263d','#f0614f',t);const r=w('verdad','rico'),u=pr(t,r+.12,.5);dr('oro',0,-265,pop(t,A('verdad'))*1.35*(1+u*.2),0,1-ea(t,r+.3,.4));equis(0,-265,t,r-.1,1.45);
  per({...PAPA,x:0,y:480,mood:'firme',talk:t<Z('verdad')&&t>A('verdad'),look:[sn(t*8)*.35,0],L:[-105,-300],R:[105,-300]},t)}
 else{cielo('#27b7ff','#fff3b0',t,[0,-260]);pasto(270);const h=w('verdad','hoy'),n=w('verdad','nadie',1),k=pop(t,p+.1,.7);at(0,400,k,0,()=>dr('arbol',0,-420,.98));
  const I=['foco','iG','iL','iM','libro','iP'],P=[[-250,-230],[-120,-60],[30,-340],[180,-60],[0,-190],[250,-230],[-300,-60],[320,-40]];I.forEach((q,i)=>{const z=pop(t,h-.45+i*.09);dr(q,P[i][0],P[i][1]+sn(t*3+i)*7,z*(q==='foco'?.52:q==='libro'?.5:.78),sn(t*2+i)*.1)});
  if(t>n-.1){const b=pop(t,n-.1);dr('escudo',0,285,b*.92);chispas(0,250,t,n,{r:460})}
  per({...LEO,x:-300,y:490,s:1.06,mood:'risa',look:[.5,-.6],R:[110,-410],L:[-80,-196]},t);per({...MIA,x:300,y:490,s:1.06,mood:'risa',look:[-.5,-.6],L:[-110,-410],R:[80,-196]},t)}});
// 12. comenta SUMIAGO
sc('cta',t=>{estudio('#ffe27a','#ff5a36','#ff8f5a',t);const c=w('cta','comenta')-.25,v=w('cta','visita')-.2,q=ea(t,c,.3);
 const Y=470;per({...PAPA,x:-345,y:Y,look:[.8,0],mood:t>c?'risa':'wow',R:[80,-330],L:[-85,-196]},t);per({...MAMA,x:345,y:Y,look:[-.8,0],mood:'risa',L:[-80,-330],R:[85,-196]},t);
 per({...LEO,x:-115,y:Y+14,s:1.02,look:[.4,.1],mood:'risa',R:[70,-300],L:[-70,-196],jump:Math.abs(sn(t*5))*8},t);per({...MIA,x:115,y:Y+14,s:1.02,look:[-.4,.1],mood:'feliz',L:[-70,-300],R:[70,-196]},t);
 if(t<c+.3)at(0,-190,pop(t,w('cta','video')-.4)*(1-q),0,()=>{pant('movil',0,0,1.15,()=>{g.save();g.fillStyle='#1fb5ff';g.fillRect(-90,-170,180,340);sh('#7ddb5b',()=>g.rect(-90,70,180,120),0);for(let i=0;i<3;i++)sh(['#e5322d','#2f7bff','#8e5cff'][i],()=>rr(-72+i*50,-20,44,80,[22,22,3,3]),4);sh('rgba(255,255,255,.95)',()=>ci(0,0,40),0);sh('#e5322d',()=>poly(-12,-20,22,0,-12,20),0);g.restore()},PM)});
 if(q>0&&t<v+.3){const s=w('cta','sumiago'),n=Math.round(cl((t-s+.25)/.55)*7),a=1-ea(t,v,.28);at(0,-245,pop(t,c+.05,.45),0,()=>{sh('#fff',()=>rr(-470,-150,940,300,60),9);sh('#ff4d8d',()=>ci(-370,-10,62),6);tx('TÚ',-370,-4,54,'#fff');sh('#eef0fa',()=>rr(-280,-74,560,140,70),5,'#cfd5ea');tx('SUMIAGO'.slice(0,n),-236,2,104,'#e5322d',{al:'left'});if(t*3%1<.6)sh('#2a2140',()=>rr(-226+[0,56,122,204,234,296,360,430][n]*1.0,-44,8,88,3),0);const b=t>s+.45;sh(b?'#e5322d':'#b9bdd0',()=>ci(370,-6,68),6);sh('#fff',()=>poly(-24+368,-38,412,-6,-24+368,26,356,-6),0);tx('COMENTA',0,-196,84,'#fff',{st:INK,lw:18})},a);chispas(370,-250,t,s+.5,{r:320});
   const i=w('cta','información');at(0,40,pop(t,i-.35),0,()=>{sh('#17a86b',()=>rr(-300,-48,600,96,48),7,'#fff');tx('TE ENVÍO LA INFORMACIÓN',0,3,46,'#fff',{mw:530})},a)}
 if(t>v){const z=pop(t,v+.05,.45),b=1+.05*sn(t*10);at(0,-250,z,0,()=>{sh('#fff',()=>rr(-400,-170,800,320,60),9);sh('#ffe4e6',()=>ci(-280,-74,66),7,'#e5322d');corz(-280,-76,1);sh('#dfe3f2',()=>rr(-190,-112,330,34,16),0);sh('#eef0fa',()=>rr(-190,-62,440,26,13),0);at(0,70,b,0,()=>{sh('#e5322d',()=>rr(-340,-54,680,108,54),7);tx('ENLACE EN MI PERFIL',0,4,64,'#fff',{mw:600})})});flecha(-10,40-Math.abs(sn(t*7))*34,1.25*pop(t,v+.25),-PI/2)}});
// 13. logo
sc('loop',t=>{const a=A('loop')-.24;g.fillStyle=rg(0,-60,1300,'#ffffff','#fff1f1','#ffc9c9');g.fillRect(-1500,-1000,3000,2300);rayos(0,-60,1300,t*3,.16,'229,50,45',18);const p=pop(t,a+.1,.55);
 g.save();g.shadowColor='rgba(120,0,20,.28)';g.shadowBlur=30;g.shadowOffsetY=14;at(0,-70+sn(t*4)*5,p,0,()=>g.drawImage(logo,-480,-160,960,319.5));g.restore();
 at(0,190,pop(t,a+.35),0,()=>{sh('#e5322d',()=>rr(-270,-54,540,108,54),0);tx('sumiago.com',0,2,72,'#fff',{f:'Baloo'})});
 chispas(0,-70,t,a+.3,{n:44,r:760,d:1.3,cols:['#e5322d','#ffd23f','#2a2140','#ff8a8a'],sz:15})});
// ---------- montaje ----------
const conj=[];for(const l of B.T.L){let c=[];l.w.forEach((x,i)=>{c.push(x);const f=/[.,:?!…]$/.test(x[0]),n=c.map(y=>y[0]).join(' ').length;if((f&&n>9)||n>19||i===l.w.length-1){conj.push(c);c=[]}});}
{for(let i=1;i<conj.length;i++)if(conj[i].length===1&&conj[i][0][0].length<9&&!/[.:]$/.test(conj[i-1].at(-1)[0])){conj[i-1].push(...conj[i]);conj.splice(i--,1)}}
const CLAVE=new Set('doce diecisiete tres decisiones futuro local oficina genio regalas tiempo habilidad vender ayudar problema like solo padres sumiago autorización representantes marketing digital inteligencia artificial portada negocio foto productos enlaces dropshipping producto enlace vendedor rico aprendas nadie perfil información creando'.split(' '));
function subt(t){const c=conj.find((c,i)=>t>=c[0][1]-.06&&t<Math.min(c.at(-1)[2]+.3,conj[i+1]?conj[i+1][0][1]-.06:1e9));if(!c)return;const sz=PC?92:108,Y=PC?975:1480;const ws=c.map(x=>x[0].replace(/[.…:,;]+$/,'').toUpperCase());g.font=`400 ${sz}px Bebas`;const sp=sz*.32,m=ws.map(x=>g.measureText(x).width),tot=m.reduce((a,b)=>a+b+sp,-sp),e=Math.min(1,(W-110)/tot),k=.9+.1*pop(t,c[0][1]-.06,.2);
 g.save();g.translate(W/2,Y);g.scale(e*k,e*k);let x=-tot/2;c.forEach((q,i)=>{const on=t>=q[1]-.04&&t<(c[i+1]?.[1]??q[2]+.4)-.04,key=CLAVE.has(q[0].toLowerCase().replace(/[^\p{L}]/gu,''));at(x+m[i]/2,0,on?1.09:1,0,()=>tx(ws[i],0,0,sz,on||(key&&t>q[1])?'#ffe600':'#fff',{f:'Bebas',st:'#1a1033',lw:20}));x+=m[i]+sp});g.restore()}
function titulo(){const o={st:'#1a1033',lw:18,f:'Baloo'};if(PC)tx('¿TIENES DE 12 A 17 AÑOS? ¡MIRA ESTO!',W/2,62,62,'#d8ff2e',o);else{tx('¿TIENES DE 12 A 17 AÑOS?',W/2,196,68,'#d8ff2e',o);tx('¡MIRA ESTO!',W/2,274,78,'#d8ff2e',o)}}
const TR=.36;
function esc(i,t){const s=SC[i];g.save();g.translate(CX,CY);const e=SC[i+1]?.a??D,z=1+.045*cl((t-s.a)/(e-s.a));g.scale(S*(i?z:1),S*(i?z:1));s.f(t);g.restore()}
function pintar(t){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;let i=SC.findLastIndex(s=>t>=s.a-TR/2);if(i<0)i=0;const s=SC[i],k=i?pr(t,s.a-TR/2,TR):1;
 if(k<1){const e=sm(k);if(i%2){g.save();g.beginPath();g.rect(0,0,W-W*e,H);g.clip();g.translate(-W*e*.6,0);esc(i-1,t);g.restore();g.save();g.beginPath();g.rect(W-W*e,0,W,H);g.clip();g.translate(W*(1-e),0);esc(i,t);g.restore();g.fillStyle='#fff';g.fillRect(W-W*e-7,0,14,H)}
  else{g.save();g.translate(W/2,H/2);g.scale(1+e*.35,1+e*.35);g.translate(-W/2,-H/2);esc(i-1,t);g.restore();iris(e,()=>esc(i,t))}}
 else esc(i,t);
 // el final entra por el corazón del logo al primer cuadro: el video vuelve a empezar sin corte
 const q=pr(t,D-.46,.44);if(q>0)iris(q*q,()=>{esc(0,t-D);titulo()},CX,CY-70*S);
 if(i<SC.length-1)titulo();if(!window.SINSUB)subt(t)}
function iris(e,f,x=CX,y=CY){const R=Math.hypot(W,H)*.62*e+.01;g.save();g.beginPath();g.arc(x,y,R,0,7);g.save();g.clip();f();g.restore();g.beginPath();g.arc(x,y,R,0,7);g.lineWidth=16;g.strokeStyle='#fff';if(e<1)g.stroke();g.restore()}
await Promise.all(['Bebas','Lilita','Baloo'].map(f=>document.fonts.load(`${f==='Baloo'?800:400} 40px ${f}`)));
logo=await img('logo-color.png');
window.planos=SC.map(s=>s.a);window.frame=(t,q=.93)=>{pintar(t);return cv.toDataURL('image/jpeg',q)};window.pintar=pintar;window.X={B,cv,g,cielo,pasto,estudio,dr,per,tx,at,rayos,flecha,logo:()=>logo,LEO,MIA,PAPA,MAMA,sh,rr,ci,rg,lg,W,H,PC,INK,chispas};window.listo=1;
