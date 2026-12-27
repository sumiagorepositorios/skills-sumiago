// LEO: presentador caricatura dibujado con código (cabeza en 0,0; pecho hacia abajo). No es la mascota.
import {cv,cl,lp,sn,PI,ci,rr,lg,rg,sm} from './base.js';
const g=cv.getContext('2d'),N='#3b1d1a';
const f=(c,fn,lw=0,st=N)=>{g.beginPath();fn();if(c){g.fillStyle=c;g.fill()}if(lw){g.strokeStyle=st;g.lineWidth=lw;g.lineJoin=g.lineCap='round';g.stroke()}};
const clip=(fn,d)=>{g.save();g.beginPath();fn();g.clip();d();g.restore()};
const PL='#ffd2a8',PM='#f5b483',PO='#d98a5c',BU='#e8262b',BO='#a5101d',BL='#ff5a55';
function mano(x,y,r,m,q){ // q=1 mano derecha de la pantalla. dedos hacia arriba
 g.save();g.translate(x,y);g.rotate(r);g.scale(q,1);const D=(a,b,c,d,w=27)=>{const p=()=>{g.moveTo(a,b);g.lineTo(c,d)};f(null,p,w+7);f(null,p,w,PL)};
 if(m==='abierta'){D(-24,-30,-42,-98);D(-8,-36,-13,-116);D(10,-36,16,-112);D(27,-28,43,-92,24);D(-28,14,-72,-22,27)}
 if(m==='punta'){D(-20,-26,-24,-122,28)}
 if(m==='like'){D(-22,-20,-34,-104,33)}
 const p=()=>rr(-40,-46,80,92,32);f(null,p,8);f(lg(-40,-46,40,50,PL,PM),p);
 if(m==='abierta')for(const [a,b,c,d,w] of[[-24,-30,-42,-98,27],[-8,-36,-13,-116,27],[10,-36,16,-112,27],[27,-28,43,-92,24],[-28,14,-72,-22,27]])f(null,()=>{g.moveTo(lp(a,0,.25),lp(b,0,.25));g.lineTo(c,d)},w,PL);
 if(m==='punta'){f(null,()=>{g.moveTo(-18,-14);g.lineTo(-24,-122)},28,PL);for(let i=0;i<3;i++){const c=()=>rr(-6+i*17-4,-48+i*5,24,50,12);f(PL,c,4)}f(PL,()=>rr(-34,-8,56,28,14),4)}
 if(m==='like'){f(null,()=>{g.moveTo(-20,-6);g.lineTo(-34,-104)},33,PL);for(let i=0;i<4;i++)f(PL,()=>rr(-14,-44+i*22,60,25,12),4)}
 if(m==='abierta')f(null,()=>{g.moveTo(-18,8);g.quadraticCurveTo(0,22,20,4)},3.5,PO);
 g.restore()}
function brazo(q,h){if(h.y>1150)return;const E=[q*(300+Math.max(0,q*h.x-300)*.6),Math.max(640,h.y+215)],X=h.x,Y=h.y+60;const p=()=>{g.moveTo(E[0],E[1]);g.lineTo(X,Y)};
 const an=Math.atan2(Y-E[1],X-E[0]);f(null,p,118);f(null,p,108,lg(X-60,Y,E[0]+60,E[1]+80,'#f2333a',BU,BO));
 g.save();g.globalAlpha=.5;f(null,()=>{g.moveTo(E[0]-q*8,E[1]-30);g.lineTo(lp(E[0],X,.8)-q*8,lp(E[1],Y,.8)-24)},16,BL);g.restore();
 g.save();g.translate(X,Y);g.rotate(an);f(BO,()=>rr(-20,-55,38,110,15),7);for(let i=-2;i<3;i++)f(null,()=>{g.moveTo(-12,i*19);g.lineTo(10,i*19)},3,'#7c0a15');g.restore();
 mano(X+Math.cos(an)*44,Y+Math.sin(an)*44,h.r??an+PI/2,h.m||'abierta',q)}
export function leo(x,y,s,o,t){const {yaw=0,nod=0,tilt=0,boca=[0,.5],ceja=0,mira=[0,0],feliz=0}=o,re=sn(t*2.2)*4;g.save();g.translate(x,y);g.scale(s,s);
 // capucha y cuerpo
 f(BO,()=>{g.moveTo(-190,330);g.bezierCurveTo(-215,170,-120,120,0,130);g.bezierCurveTo(120,120,215,170,190,330);g.closePath()},8);
 g.save();g.translate(0,re);
 const cu=()=>{g.moveTo(-120,232);g.bezierCurveTo(-215,258,-300,285,-318,400);g.lineTo(-352,2300);g.lineTo(352,2300);g.lineTo(318,400);g.bezierCurveTo(300,285,215,258,120,232);g.quadraticCurveTo(0,330,-120,232);g.closePath()};
 f(lg(-250,250,250,850,'#f63a3c',BU,BO),cu,8);clip(cu,()=>{f('rgba(90,0,15,.25)',()=>{g.moveTo(338,300);g.quadraticCurveTo(140,560,230,2300);g.lineTo(400,2300);g.closePath()});f(null,()=>{g.moveTo(-290,350);g.quadraticCurveTo(-300,300,-200,268)},16,'rgba(255,150,140,.7)');
  f(BU,()=>{g.moveTo(-175,640);g.lineTo(175,640);g.lineTo(245,900);g.lineTo(-245,900);g.closePath()},6,BO)});
 // cuello, camiseta y sombra
 f('#fff',()=>{g.moveTo(-104,232);g.quadraticCurveTo(0,356,104,232);g.lineTo(70,200);g.lineTo(-70,200);g.closePath()},6);
 const nk=()=>{g.moveTo(-62,100);g.lineTo(-68,232);g.quadraticCurveTo(0,300,68,232);g.lineTo(62,100);g.closePath()};f(PM,nk,6);clip(nk,()=>f('rgba(170,80,50,.5)',()=>ci(yaw*10,120+nod*10,100,92)));
 // bordes de la capucha y cordones
 for(const q of[-1,1]){f(lg(0,190,q*160,330,BU,'#c5161f'),()=>{g.moveTo(q*74,196);g.bezierCurveTo(q*150,190,q*205,250,q*196,300);g.bezierCurveTo(q*140,330,q*60,350,q*14,372);g.bezierCurveTo(q*70,300,q*92,260,q*74,196);g.closePath()},7);const w=sn(t*2.2+q)*3;f(null,()=>{g.moveTo(q*48,338);g.quadraticCurveTo(q*56+w,400,q*50+w,452)},9);f(null,()=>{g.moveTo(q*48,338);g.quadraticCurveTo(q*56+w,400,q*50+w,452)},5.5,'#fff');f('#ececf2',()=>rr(q*50+w-6,448,12,30,5),3)}
 // audífonos en el cuello
 f(null,()=>{g.moveTo(-122,226);g.quadraticCurveTo(-128,150,-100,130)},22);f(null,()=>{g.moveTo(122,226);g.quadraticCurveTo(128,150,100,130)},22);f(null,()=>{g.moveTo(-122,226);g.quadraticCurveTo(-128,150,-100,130)},13,'#2b2f45');f(null,()=>{g.moveTo(122,226);g.quadraticCurveTo(128,150,100,130)},13,'#2b2f45');
 for(const q of[-1,1]){g.save();g.translate(q*122,258);g.rotate(-q*.35);f('#2b2f45',()=>rr(-34,-46,68,92,28),7);f('#ffc928',()=>rr(-20,-32,40,64,18));f('rgba(255,255,255,.55)',()=>rr(-14,-26,10,34,5));g.restore()}
 g.restore();
 // cabeza
 g.save();g.translate(0,150);g.rotate(tilt);g.translate(0,-150+re*.6+nod*8);const Y=yaw*30,V=nod*12;
 const HC='#4a2614',HL='#7d4527';
 f(HC,()=>{g.moveTo(-150,-20);g.bezierCurveTo(-190,-190,-80,-235,0,-230);g.bezierCurveTo(90,-235,190,-180,150,-10);g.closePath()},8); // pelo atrás
 for(const q of[-1,1]){const ex=q*150-Y*.55;f(PL,()=>ci(ex,14,31,42),7);f(null,()=>{g.moveTo(ex+q*12,-6);g.quadraticCurveTo(ex-q*12,6,ex+q*2,32)},5,PO)}
 const ca=()=>{g.moveTo(-148,-50);g.bezierCurveTo(-154,50,-132,112,-70,150);g.bezierCurveTo(-30,174,30,174,70,150);g.bezierCurveTo(132,112,154,50,148,-50);g.bezierCurveTo(140,-190,-140,-190,-148,-50);g.closePath()};
 f(rg(-50+Y,-30,300,'#ffe0bd',PL,PM),ca,8);clip(ca,()=>{f('rgba(205,105,70,.28)',()=>{g.moveTo(160,-120);g.quadraticCurveTo(105+Y*.4,50,40,190);g.lineTo(200,190);g.closePath()});f('rgba(150,70,40,.25)',()=>ci(0,-150,170,72));for(const q of[-1,1])f(rg(q*88+Y,62+V,42,'rgba(255,95,85,.5)','rgba(255,95,85,0)'),()=>ci(q*88+Y,62+V,42))});
 // ojos
 const bk=((t*.31+.17)%1<.03||(t*.31+.6)%1<.028)?1:0,ab=1-bk;
 for(const q of[-1,1]){const x=q*60+Y*1.05,y=-6+V,W=34*(1-(q*yaw>0?.12*Math.abs(yaw):0)),Hh=lp(4,43,ab)*(1-feliz*.18);
  if(ab){const e=()=>ci(x,y,W,Hh);f('#fff',e,6);clip(e,()=>{const ix=x+Y*.18+mira[0]*13,iy=y+3+mira[1]*13;f(rg(ix,iy+6,23,'#b46a30','#6a3414'),()=>ci(ix,iy,22.5));f('#1c0b08',()=>ci(ix,iy,12.5));f('#fff',()=>ci(ix-7,iy-9,7.5));f('rgba(255,255,255,.8)',()=>ci(ix+8,iy+8,3.6));f('rgba(70,30,40,.22)',()=>g.rect(x-50,y-Hh-6,100,17));})
   f(null,()=>{g.moveTo(x-W-2,y-Hh*.35);g.quadraticCurveTo(x,y-Hh*1.42,x+W+2,y-Hh*.35)},9)}
  else f(null,()=>{g.moveTo(x-W,y+2);g.quadraticCurveTo(x,y+18,x+W,y+2)},9);
  const cy=y-72-ceja*18-feliz*4;f(null,()=>{g.moveTo(x-q*30,cy+8-ceja*3);g.quadraticCurveTo(x+q*4,cy-14,x+q*38,cy+8+ceja*2)},17,HC)}
 // nariz
 f(null,()=>{g.moveTo(Y*1.5-16,46+V);g.quadraticCurveTo(Y*1.5+2,64+V,Y*1.5+19,45+V)},7,PO);f('rgba(255,255,255,.55)',()=>ci(Y*1.5-3,33+V,8,6));
 // boca
 {const mx=Y*1.2,my=100+V,[a,w]=boca,A=cl(a),W=lp(27,54,w);
  if(A<.09)f(null,()=>{g.moveTo(mx-52,my-9);g.quadraticCurveTo(mx,my+27,mx+52,my-9)},8,'#7a2a22');
  else{const h=lp(8,46,A),b=()=>{g.moveTo(mx-W,my-10);g.quadraticCurveTo(mx,my-10+(w>.45?5:-12),mx+W,my-10);g.bezierCurveTo(mx+W*1.02,my+h*.85,mx+W*.5,my+h,mx,my+h);g.bezierCurveTo(mx-W*.5,my+h,mx-W*1.02,my+h*.85,mx-W,my-10);g.closePath()};
   f('#6d1220',b,8,'#6b1f1d');clip(b,()=>{f('#ff6f78',()=>ci(mx,my+h+4,W*.62,h*.5));f('#fff',()=>rr(mx-W*.84,my-22,W*1.68,20+A*5,8))})}}
 // pelo adelante: mechones
 const m=sn(t*2.2)*2;const pe=()=>{g.moveTo(-156,-30);g.bezierCurveTo(-186,-120,-150,-205,-86,-222);g.bezierCurveTo(-60,-262,20,-270,52,-240);g.bezierCurveTo(120,-248,178,-180,156,-34);g.bezierCurveTo(146,-66,136,-84,122,-98);g.bezierCurveTo(100+Y,-78+m,66+Y,-76,48+Y,-104);g.bezierCurveTo(30+Y,-62+m,-26+Y,-66,-34+Y,-112);g.bezierCurveTo(-56+Y,-74+m,-96+Y*.6,-78,-108,-100);g.bezierCurveTo(-134,-84,-150,-62,-156,-30);g.closePath()};
 f(lg(0,-250,0,-50,'#6e3a1f',HC),pe,8);clip(pe,()=>{for(const [a,b,c,d,e,h] of[[-120,-120,-120,-190,-50,-214],[-40+Y,-130,-20,-200,50,-216],[52+Y,-124,80,-190,120,-186]])f(null,()=>{g.moveTo(a,b);g.quadraticCurveTo(c,d,e,h)},12,HL);f(null,()=>{g.moveTo(-34+Y,-112);g.quadraticCurveTo(-30,-165,10,-190);g.moveTo(48+Y,-104);g.quadraticCurveTo(70,-150,64,-190)},5,'#31160b')});
 g.restore();
 if(o.L)brazo(-1,o.L);if(o.R)brazo(1,o.R);g.restore()}
