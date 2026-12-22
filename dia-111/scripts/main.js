const PC=window.FMT==='pc',W=PC?1920:1080,H=PC?1080:1920;
const cv=document.createElement('canvas');cv.width=W;cv.height=H;document.body.appendChild(cv);const g=cv.getContext('2d',{alpha:false});
const L=TLD.l,TOT=TLD.tot,TAU=Math.PI*2;
const nz=s=>s.toLowerCase().normalize('NFD').replace(/[^a-z0-9]/g,'');
const at=(i,w,k=0)=>{const q=L[i].w.filter(x=>nz(x.t)===w)[k];if(!q)throw new Error('no '+w);return q.s-L[i].s+.05};
const B=i=>i?L[i].s-.05:0;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,t)=>a+(b-a)*t,p=(t,a,d)=>cl((t-a)/d),io=x=>x*x*(3-2*x),out=x=>1-Math.pow(1-x,3);
const back=x=>x<=0?0:x>=1?1:1+2.9*Math.pow(x-1,3)+1.9*Math.pow(x-1,2);
const h1=n=>{const s=Math.sin(n*127.1+31.7)*43758.5453;return s-Math.floor(s)};
const NAVY='#14213d',RED='#e10600';
const at2=(x,y,f,s=1,r=0)=>{g.save();g.translate(x,y);if(r)g.rotate(r);if(s!==1)g.scale(s,s);f();g.restore()};
const pop=(x,y,k,f,r=0)=>{if(k>0)at2(x,y,f,Math.max(.001,back(k)),r)};
const circ=(x,y,r,c)=>{g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,TAU);g.fill()};
const ell=(x,y,a,b,c)=>{g.fillStyle=c;g.beginPath();g.ellipse(x,y,a,b,0,0,TAU);g.fill()};
const rr=(x,y,w,h,r,c)=>{g.fillStyle=c;g.beginPath();g.roundRect(x,y,w,h,r);g.fill()};
const poly=(c,...a)=>{g.fillStyle=c;g.beginPath();for(let i=0;i<a.length;i+=2)i?g.lineTo(a[i],a[i+1]):g.moveTo(a[0],a[1]);g.closePath();g.fill()};
const line=(c,w,...a)=>{g.strokeStyle=c;g.lineWidth=w;g.lineCap=g.lineJoin='round';g.beginPath();for(let i=0;i<a.length;i+=2)i?g.lineTo(a[i],a[i+1]):g.moveTo(a[0],a[1]);g.stroke()};
const tx=(s,x,y,z,c=NAVY,al='center',st)=>{g.font=`800 ${z}px B`;g.textAlign=al;g.textBaseline='middle';if(st){g.lineJoin='round';g.lineWidth=z*.18;g.strokeStyle=st;g.strokeText(s,x,y+z*.06)}g.fillStyle=c;g.fillText(s,x,y+z*.06)};
const emo=(s,x,y,z)=>{g.font=`${z}px E`;g.textAlign='center';g.textBaseline='middle';g.fillStyle='#000';g.fillText(s,x,y)};
const lg=(y0,y1,...c)=>{const q=g.createLinearGradient(0,y0,0,y1);c.forEach((x,i)=>q.addColorStop(i/(c.length-1),x));return q};
const img={};
// ---------- personaje
function P(x,y,h,o={}){const k=o.k||0,f=o.f||1,sk=o.skin||'#e9a877',hr=h*lerp(.092,.15,k),lg_=h*lerp(.46,.33,k),to=h-lg_-hr*1.9,lw=h*lerp(.078,.1,k),aw=h*lerp(.06,.078,k),al=to*lerp(.98,1.02,k);
 g.save();g.translate(x,y);if(!o.lie)ell(0,4,h*.17,h*.025,'rgba(20,33,61,.18)');g.translate(0,-(o.hop||0));g.scale(f,1);if(o.rot){g.rotate(o.rot)}
 let LG;if(o.w!=null){LG=[0,Math.PI].map(d=>{const q=o.w+d,a=.46*Math.sin(q);return[a,-(.12+.8*Math.max(0,Math.cos(q)))]})}else LG=o.legs||[[.05,0],[-.07,0]];
 const ft=LG.map(([a,b])=>Math.cos(a)*lg_/2+Math.cos(a+b)*lg_/2),hy=-(o.fixHip?lg_:Math.max(...ft))-lw*.25;
 const limb=(px,py,l,[a,b],w,c1,c2)=>{const kx=px+Math.sin(a)*l/2,ky=py+Math.cos(a)*l/2,ex=kx+Math.sin(a+b)*l/2,ey=ky+Math.cos(a+b)*l/2;line(c1,w,px,py,kx,ky);line(c2||c1,w,kx,ky,ex,ey);return[ex,ey]};
 const leg=(q,c)=>{const e=limb(0,hy,lg_,q,lw,c);rr(e[0]-lw*.6,e[1]-lw*.25,lw*1.75,lw*.8,lw*.35,o.shoe||'#fff');rr(e[0]-lw*.6,e[1]+lw*.33,lw*1.75,lw*.22,lw*.1,'#c9d3e6')};
 const sy=hy-to*.86,aB=o.aB||(o.w!=null?[.5*Math.sin(o.w),.35]:[-.12,.15]),aF=o.aF||(o.w!=null?[-.5*Math.sin(o.w),.35]:[.12,.15]);
 const dk=c=>c+'';const arm=(q,sh)=>{const e=limb(0,sy,al,q,aw,o.shirt||RED,sk);circ(e[0],e[1],aw*.62,sk);if(sh){g.globalAlpha=.14;line('#000',aw,0,sy,Math.sin(q[0])*al/2,sy+Math.cos(q[0])*al/2);g.globalAlpha=1}return e};
 const eB=arm(aB,1);if(o.hB){g.save();g.translate(...eB);o.hB();g.restore()}
 leg(LG[1],o.pants||'#2b3a67');g.globalAlpha=.16;g.globalAlpha=1;leg(LG[0],o.pants||'#2b3a67');
 const tw=h*lerp(.165,.2,k);
 if(o.pack){rr(-tw*.95,sy-to*.05,tw*.7,to*.72,tw*.22,o.pack);rr(-tw*.98,sy+to*.3,tw*.4,to*.28,tw*.1,'rgba(0,0,0,.18)')}
 rr(-tw/2,sy-to*.14,tw,to*1.06,tw*.36,o.shirt||RED);if(o.stripe){rr(-tw/2,sy+to*.22,tw,to*.14,0,o.stripe)}
 if(o.apron){rr(-tw*.42,sy+to*.2,tw*.84,to*.8,tw*.2,o.apron)}
 rr(-hr*.32,sy-to*.28,hr*.64,to*.24,hr*.2,sk);
 const hx=hr*.12,hyy=hy-to-hr*.78;g.save();g.translate(hx,hyy);g.rotate(o.tilt||0);
 const hc=o.hair||'#3b2314';
 if(o.long){rr(-hr*1.12,-hr*.7,hr*1.25,hr*2.35,hr*.5,hc)}
 circ(0,0,hr,sk);circ(-hr*.38,hr*.12,hr*.2,sk);
 g.fillStyle=hc;g.beginPath();g.arc(0,0,hr*1.06,Math.PI*.93,Math.PI*1.93);g.quadraticCurveTo(hr*.45,-hr*.42,-hr*.15,-hr*.4);g.quadraticCurveTo(-hr*.55,-hr*.25,-hr*.58,hr*.18);g.closePath();g.fill();
 if(o.tuft)circ(hr*.15,-hr*1.05,hr*.2,hc),circ(-hr*.15,-hr*1.08,hr*.24,hc);
 if(o.beard){g.fillStyle=hc;g.beginPath();g.arc(hr*.05,hr*.12,hr*.92,.12,Math.PI*.86);g.quadraticCurveTo(-hr*.2,hr*.5,hr*.3,hr*.4);g.closePath();g.fill()}
 if(o.cap){g.fillStyle=o.cap;g.beginPath();g.arc(0,-hr*.12,hr*1.1,Math.PI,TAU);g.fill();rr(hr*.2,-hr*.26,hr*1.35,hr*.2,hr*.1,o.cap)}
 const m=o.mood??1,bl=((T0+(o.id||0)*1.3)%3.1)<.12;const E_=[[hr*.18],[hr*.66]];
 for(const[ex]of E_){if(o.dizzy)line(NAVY,hr*.09,ex-hr*.12,-hr*.12,ex+hr*.12,hr*.1),line(NAVY,hr*.09,ex+hr*.12,-hr*.12,ex-hr*.12,hr*.1);else if(o.joy){g.strokeStyle=NAVY;g.lineWidth=hr*.1;g.beginPath();g.arc(ex,hr*.05,hr*.14,Math.PI*1.1,Math.PI*1.9);g.stroke()}else ell(ex,0,hr*.1,bl?hr*.02:hr*.14,NAVY)}
 for(const[ex]of E_)line(hc,hr*.08,ex-hr*.14,-hr*.3+(m<0?hr*.0:0),ex+hr*.14,-hr*.3+(m<0?-hr*.1*(ex<hr*.4?-1:1):0));
 ell(hr*.02,hr*.34,hr*.14,hr*.09,'rgba(255,90,90,.35)');
 g.strokeStyle='#8a2b1d';g.lineWidth=hr*.09;g.lineCap='round';g.beginPath();
 if(m>=1||o.talk){const op=o.talk?(.35+.65*Math.abs(Math.sin(T0*13))):1;g.fillStyle='#8a2b1d';g.arc(hr*.42,hr*.33,hr*.27,0,Math.PI);g.save();g.translate(0,hr*.33*(1-op));g.scale(1,op);g.fill();g.restore();if(op>.6)rr(hr*.22,hr*.33,hr*.4,hr*.08,hr*.04,'#fff')}
 else if(m>0){g.arc(hr*.42,hr*.28,hr*.24,.2,Math.PI-.2);g.stroke()}else{g.arc(hr*.42,hr*.66,hr*.2,Math.PI+.3,-.3);g.stroke()}
 g.restore();
 const eF=arm(aF);if(o.hF){g.save();g.translate(...eF);o.hF();g.restore()}
 g.restore();return[x+eF[0]*f,y+eF[1]-(o.hop||0),hyy]}
let T0=0;
const D1={shirt:'#2f7de1',pants:'#33415c',skin:'#f0b58a',hair:'#4a2a16',id:1},D2={shirt:'#27ae60',pants:'#6b4a2b',skin:'#c47f4f',hair:'#22140c',beard:1,id:2};
const H1={shirt:'#ffd23f',pants:'#3f6fd8',skin:'#f0b58a',hair:'#6b3a1a',shoe:'#ff5a4f',id:3},H2={shirt:'#ff5a36',pants:'#2b3a67',skin:'#c47f4f',hair:'#1c100a',stripe:'#fff',id:4};
const MA={shirt:'#e84393',pants:'#5b3fb0',skin:'#e0a070',hair:'#5a2d16',long:1,id:5},NA={shirt:'#9b5de5',pants:'#ff8fc7',skin:'#e0a070',hair:'#5a2d16',long:1,k:.9,id:6};
const AGE={5:{h:.55,k:1},12:{h:.76,k:.55},18:{h:.99,k:.08}};
// ---------- props
const cloud=(x,y,s)=>{for(const[a,b,r]of[[-60,8,34],[-20,-14,46],[34,-6,40],[72,12,28],[0,14,44]])circ(x+a*s,y+b*s,r*s,'rgba(255,255,255,.95)')};
const sun=(x,y,r)=>{at2(x,y,()=>{for(let i=0;i<12;i++){g.rotate(TAU/12);poly('rgba(255,214,64,.85)',-r*.16,-r*1.22,r*.16,-r*1.22,0,-r*1.7)}circ(0,0,r*1.12,'rgba(255,236,150,.6)');circ(0,0,r,'#ffd23f')},1,T0*.25)};
const tree=(x,y,s,c,c2)=>{rr(x-9*s,y-80*s,18*s,84*s,6*s,'#8a5a34');circ(x,y-130*s,58*s,c);circ(x-42*s,y-98*s,40*s,c);circ(x+42*s,y-98*s,40*s,c);circ(x+14*s,y-146*s,30*s,c2);circ(x-26*s,y-116*s,22*s,c2)};
const flower=(x,y,s,c)=>{line('#2f9e44',5*s,x,y,x,y-30*s);for(let i=0;i<5;i++)circ(x+Math.cos(i*TAU/5)*9*s,y-34*s+Math.sin(i*TAU/5)*9*s,7*s,c);circ(x,y-34*s,6*s,'#ffe066')};
const sunfl=(x,y,s)=>{line('#2f9e44',9*s,x,y,x,y-120*s);ell(x+20*s,y-55*s,20*s,9*s,'#37b24d');for(let i=0;i<12;i++)at2(x,y-130*s,()=>ell(0,-32*s,10*s,20*s,'#ffc300'),1,i*TAU/12);circ(x,y-130*s,24*s,'#7a4419')};
const house=(x,y,s,c,r)=>{rr(x-80*s,y-120*s,160*s,122*s,4,c);poly(r,x-100*s,y-114*s,x+100*s,y-114*s,x,y-195*s);rr(x-20*s,y-68*s,40*s,70*s,6*s,'#7a4a2a');for(const d of[-52,52])rr(x+(d-18)*s,y-92*s,36*s,34*s,4*s,'#dff6ff')};
const palm=(x,y,s)=>{line('#a9713d',18*s,x,y,x+12*s,y-90*s,x+34*s,y-190*s);for(let i=0;i<6;i++)at2(x+34*s,y-192*s,()=>{g.fillStyle=i%2?'#20a35a':'#2fc26e';g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(50*s,-46*s,112*s,10*s);g.quadraticCurveTo(50*s,-12*s,0,0);g.fill()},1,-2.6+i*.95+Math.sin(T0*1.5+i)*.04)};
const stone=(x,y,s=1)=>{ell(x,y+2,30*s,6*s,'rgba(20,33,61,.18)');poly('#8d99ae',x-28*s,y,x-20*s,y-22*s,x+2*s,y-32*s,x+22*s,y-20*s,x+29*s,y);poly('#b8c2d6',x-18*s,y-20*s,x+2*s,y-31*s,x+14*s,y-20*s,x-4*s,y-13*s)};
const swing=(x,y,s)=>{line('#ff5a4f',10*s,x-90*s,y,x-60*s,y-170*s,x-30*s,y);line('#ff5a4f',10*s,x+90*s,y,x+60*s,y-170*s,x+30*s,y);line('#3a86ff',11*s,x-60*s,y-170*s,x+60*s,y-170*s);const a=Math.sin(T0*2)*.35;at2(x,y-168*s,()=>{line('#495057',4*s,-22*s,0,-22*s,110*s);line('#495057',4*s,22*s,0,22*s,110*s);rr(-32*s,106*s,64*s,12*s,5*s,'#ffd23f')},1,a)};
const slide=(x,y,s)=>{line('#ffd23f',22*s,x-40*s,y-150*s,x+40*s,y-50*s,x+120*s,y-12*s);line('#3a86ff',9*s,x-46*s,y-150*s,x-60*s,y);line('#3a86ff',9*s,x-86*s,y-150*s,x-100*s,y);for(let i=1;i<5;i++)line('#3a86ff',7*s,x-(48+i*3)*s,y-i*30*s,x-(88+i*3)*s,y-i*30*s)};
const paras=(x,y,s,c)=>{line('#fff',8*s,x,y,x,y-150*s);g.fillStyle=c;g.beginPath();g.arc(x,y-130*s,90*s,Math.PI,TAU);g.fill();g.fillStyle='#fff';g.beginPath();g.moveTo(x-30*s,y-130*s);g.quadraticCurveTo(x-22*s,y-205*s,x,y-220*s);g.quadraticCurveTo(x+22*s,y-205*s,x+30*s,y-130*s);g.fill()};
const TH={prado:{s:['#38b6ff','#9be7ff','#fff3c4'],h:['#8fe388','#5fd068'],gr:['#7bd64f','#4fae35'],pa:'#f4c37d'},parque:{s:['#22c1c3','#8ff0e0','#fffbd0'],h:['#ffb3d1','#7ee08a'],gr:['#9be15d','#5bb93b'],pa:'#ffd79a'},barrio:{s:['#5aa9ff','#b8e0ff','#ffe7d1'],h:['#ffc078','#ffa94d'],gr:['#a0d95b','#6cb33f'],pa:'#ced4da'},playa:{s:['#00a8e8','#7be0ff','#fff1c9'],h:['#1fb6c9','#38d0dd'],gr:['#ffe08a','#f5c451'],pa:'#fbe7b0'},girasol:{s:['#2196f3','#8fd8ff','#fff6b0'],h:['#b2e25c','#74c93c'],gr:['#84d13f','#4fa32a'],pa:'#ffd08a'}};
function each(sp,off,x0,x1,f){for(let i=Math.floor((x0+off)/sp)-1;i*sp-off<x1+sp;i++)f(i*sp-off,i)}
function bg(th,x0,x1,yT,yB,sc,sunX,sunY){const c=TH[th];g.fillStyle=lg(yT,0,...c.s);g.fillRect(x0,yT,x1-x0,-yT+2);
 if(sunX!=null)sun(sunX,sunY,62);
 if(th==='girasol')['#ff595e','#ff924c','#ffca3a','#8ac926','#36c5f0','#9b5de5'].forEach((q,i)=>{g.strokeStyle=q;g.globalAlpha=.75;g.lineWidth=24;g.beginPath();g.arc(-160,30,620-i*24,Math.PI,TAU);g.stroke();g.globalAlpha=1});
 each(430,sc*.08+T0*10,x0,x1,(x,i)=>cloud(x+h1(i)*120,yT*(.55+h1(i+9)*.3),.8+h1(i+3)*.5));
 if(th==='playa'){rr(x0,-120,x1-x0,122,0,'#1fb6e0');for(let j=0;j<3;j++)each(120,sc*.15+j*40+T0*14,x0,x1,(x)=>rr(x,-104+j*28,56,6,3,'rgba(255,255,255,.65)'));each(760,sc*.18,x0,x1,(x)=>{poly('#fff',x,-128,x,-220,x+62,-128);poly(RED,x-8,-128,x-8,-196,x-50,-128);poly('#7a3b12',x-62,-122,x+74,-122,x+50,-94,x-42,-94)})}
 else{for(let j=0;j<2;j++){g.fillStyle=c.h[j];g.beginPath();g.moveTo(x0,4);for(let x=x0;x<=x1+20;x+=20)g.lineTo(x,-(j?70:130)-Math.sin((x+sc*(.12+j*.12))/(j?120:170)+j*2)*(j?26:42));g.lineTo(x1+20,4);g.fill()}}
 if(th==='prado')each(330,sc*.45,x0,x1,(x,i)=>tree(x,2,.95+h1(i)*.35,h1(i+2)>.5?'#2fb35a':'#1fa36b','#62d481'));
 if(th==='parque')each(420,sc*.45,x0,x1,(x,i)=>{const q=((i%3)+3)%3;q===0?swing(x,2,1):q===1?tree(x,2,1.15,'#ff7eb6','#ffb3d6'):slide(x,2,1)});
 if(th==='barrio')each(300,sc*.45,x0,x1,(x,i)=>{const q=((i%4)+4)%4;q===3?tree(x,2,1.05,'#ff922b','#ffc078'):house(x,2,1.05,['#ffe066','#ff8787','#74c0fc'][q],['#e8590c','#7048e8','#d6336c'][q])});
 if(th==='playa')each(400,sc*.45,x0,x1,(x,i)=>((i%2)+2)%2?palm(x,6,1.15):paras(x,6,.85,['#ff5a4f','#9b5de5'][((i>>1)%2+2)%2]));
 if(th==='girasol')each(118,sc*.45,x0,x1,(x,i)=>sunfl(x+h1(i)*30,6,.9+h1(i+4)*.3));
 g.fillStyle=lg(0,yB,...c.gr);g.fillRect(x0,0,x1-x0,yB);rr(x0,-6,x1-x0,46,0,c.pa);each(150,sc,x0,x1,(x,i)=>rr(x,18,46+h1(i)*30,6,3,'rgba(120,80,30,.22)'));
 if(yB>70)each(92,sc*1.12,x0,x1,(x,i)=>{const y=66+h1(i+7)*(yB-90);if(th==='playa'){h1(i)>.5?ell(x,y,14,8,'#ff9f7a'):ell(x,y,20,5,'rgba(190,130,40,.35)')}else flower(x,y+30,.8+h1(i)*.5,['#ff5d8f','#fff','#ff922b','#9b5de5'][((i%4)+4)%4])})}
function broomTo(hx,hy,bx,by){line('#b5763a',11,hx-22,hy-52,bx,by-34);poly('#f2b632',bx-18,by-40,bx+16,by-44,bx+40,by,bx-30,by+2);line(RED,8,bx-18,by-36,bx+18,by-40)}
function bubble(s,x,y,k,tail,z=44,bgc='#fff',fc=NAVY){if(k<=0)return;at2(x,y,()=>{g.font=`800 ${z}px B`;const ls=s.split('\n'),w=Math.max(...ls.map(q=>g.measureText(q).width))+z*1.3,h=ls.length*z*1.08+z*.7;rr(-w/2+5,-h/2+9,w,h,z*.65,'rgba(20,33,61,.2)');poly(bgc,tail-20,h/2-8,tail+22,h/2-8,tail+(tail<0?-22:22),h/2+38);rr(-w/2,-h/2,w,h,z*.65,bgc);ls.forEach((q,i)=>tx(q,0,(i-(ls.length-1)/2)*z*1.08,z,fc))},Math.max(.001,back(k)))}
function counter(x,y,n,col,k){at2(x,y,()=>{rr(-92+4,-56+7,184,112,26,'rgba(20,33,61,.18)');rr(-92,-56,184,112,26,'#fff');tx('CAÍDAS',0,-30,30,'#5c677d');at2(0,18,()=>tx(String(n),0,0,72,col),1+.5*(1-cl(k))*(k>=0?1:0))})}
function pill(x,y,n,k){at2(x,y,()=>{rr(-138,-46+7,276,92,30,'rgba(20,33,61,.25)');rr(-138,-46,276,92,30,RED);rr(-130,-38,260,76,24,'#fff');tx('EDAD',-52,0,40,'#5c677d');at2(62,0,()=>tx(String(n),0,0,68,RED),1+.6*(1-cl(k)))})}
const burst=(x,y,t,cs=['#ffd23f','#ff5a4f','#fff'])=>{if(t<0||t>.55)return;const k=out(t/.55);for(let i=0;i<10;i++){const a=i*TAU/10,r=30+k*90;at2(x+Math.cos(a)*r,y-20+Math.sin(a)*r*.7,()=>poly(cs[i%3],0,-14,5,-4,14,0,5,4,0,14,-5,4,-14,0,-5,-4),1-k)}};
function conf(t,x0,x1,y0,y1,n=70){if(t<0)return;for(let i=0;i<n;i++){const v=260+h1(i)*260,y=y0+((h1(i+50)*(y1-y0)+v*t)%(y1-y0)),x=lerp(x0,x1,h1(i+99))+Math.sin(t*3+i)*30;if(t*v<(y-y0)*.0)continue;at2(x,y,()=>{g.scale(1,Math.cos(t*7+i));rr(-11,-7,22,14,3,['#ff5a4f','#ffd23f','#2ecc71','#3a86ff','#ff5fa2','#9b5de5'][i%6])},1,t*2+i)}}
// ---------- camino (historia)
const LAY=PC?{u:.8,g1:585,g2:1012,px:-800}:{u:1,g1:975,g2:1560,px:-430};
const V=250;
function mkS(pau){return t=>{let s=t;for(const[a,d]of pau)s-=cl(t-a,0,d);return s*V}}
const fallRot=(t,f,up,d=.35)=>io(p(t,f,.22))*(1-io(p(t,f+up,d)))*1.45;
function strip(gy,top,yT,yB,f){g.save();g.beginPath();g.rect(0,gy+yT*LAY.u,W,(yB-yT)*LAY.u);g.clip();g.translate(W/2,gy);g.scale(LAY.u,LAY.u);f();g.restore()}
function story(t,o){const X=W/2/LAY.u+30,A=AGE[o.age],a=430;
 const S1=mkS(o.p1||[]),S2=mkS(o.p2||[]);
 const yT1=-LAY.g1/LAY.u,gap=(LAY.g2-LAY.g1)/LAY.u,yB2=(H-LAY.g2)/LAY.u;
 strip(LAY.g1,1,yT1,60,()=>{const s=S1(t)+o.off;bg(o.th,-X,X,yT1,62,s,X*.68,PC?-470:-440);o.top(t,s,a,A)});
 strip(LAY.g2,0,-gap+58,yB2,()=>{const s=S2(t)+o.off*1.7+300;bg(o.th2||o.th,-X,X,-gap+58,yB2+4,s,null);o.bot(t,s,a,A)});
 g.fillStyle='#fff';g.fillRect(0,LAY.g1+54*LAY.u,W,9*LAY.u);
 const cx=W/2+LAY.px*LAY.u;at2(cx,LAY.g1-335*LAY.u,()=>counter(0,0,o.n1(t)[0],o.n1(t)[1]||NAVY,o.n1(t)[2]??9),LAY.u);at2(cx,LAY.g2-(PC?360:400)*LAY.u,()=>counter(0,0,o.n2(t)[0],o.n2(t)[1]||NAVY,o.n2(t)[2]??9),LAY.u);
 at2(W/2,LAY.g1+58*LAY.u,()=>pill(0,0,o.age,p(t,0,.4)),LAY.u)}
const wk=s=>s/72;
function sweeper(t,s,a,A,x=70,kx=-150,talk){ // papa barriendo, hijo detras
 const stSp=330;each(stSp,s,-900,900,(sx,i)=>{const bx=x+185;if(sx>bx+20)stone(sx,2,.9+h1(i)*.4);else{const k=(bx+20-sx)/210;if(k<1.2)at2(sx+20+k*330,-Math.sin(cl(k)*Math.PI)*210,()=>stone(0,0,.9+h1(i)*.4),1,k*7)}});
 P(kx,8,a*A.h,{...H1,k:A.k,w:wk(s)*1.3,mood:.5});
 const h=P(x,8,a,{...D1,w:wk(s),aF:[.75+.12*Math.sin(t*9),.5],aB:[.95+.12*Math.sin(t*9),.3],talk,mood:.5});broomTo(h[0],h[1],x+185+Math.sin(t*9)*26,8)}
const fallKid=(t,x,a,A,s,fs,o={})=>{ // fs: [t, up, d]
 let r=0,m=.5,dz=0,wv=wk(s)*1.25,hop=0;for(const[f,up,d]of fs){stone(x+a*A.h*.24+(o.S(f)-o.S(t)),4,.95);r=Math.max(r,fallRot(t,f,up,d));if(t>f&&t<f+up)dz=1;burst(x+a*A.h*.55,-20,t-f-.12)}
 P(x-(r?0:0),8,a*A.h,{...H2,k:A.k,...o.x,w:r>.05?null:wv,rot:r,lie:r>.3,hop,dizzy:dz,mood:dz?-1:(o.m??1),legs:[[.35,-.3],[-.3,-.2]],aF:r>.05?[2.4,.2]:o.aF,aB:r>.05?[2,.3]:undefined,...(r>.05?{}:o.y)})};
const SC=[];
SC[0]=t=>{const f=at(0,'tropezar')+.05,p2=[[f,1]];const S=mkS(p2);story(t,{th:'prado',age:5,off:0,p2,n1:()=>[0],n2:t=>t>f+.2?[1,RED,(t-f-.2)/.35]:[0],
 top:(t,s,a,A)=>sweeper(t,s,a,A),
 bot:(t,s,a,A)=>{P(-210,8,a,{...D2,w:t>f&&t<f+1?null:wk(s),mood:.5});fallKid(t,30,a,A,s,[[f,.6,.35]],{S})}});
 const q=t-at(0,'cual');if(q>0){for(const[y,i]of[[LAY.g1,0],[LAY.g2,1]])pop(W/2+(PC?430:360)*LAY.u,y-170*LAY.u,p(q,i*.15,.35),()=>{circ(0,6,62,'rgba(20,33,61,.2)');circ(0,0,62,i?'#ff922b':'#7048e8');tx('?',0,0,96,'#fff')},Math.sin(t*6+i)*.15)}};
SC[1]=t=>{const f=at(1,'quito')+.35,up=at(1,'arriba',1)-f+.1,p2=[[f,up+.3]];const S=mkS(p2);story(t,{th:'parque',age:5,off:900,p2,n1:()=>[0],n2:t=>t>f+.2?[2,RED,(t-f-.2)/.35]:[1],
 top:(t,s,a,A)=>{sweeper(t,s,a,A,70,-150,t>at(1,'tranquilo')&&t<at(1,'el',1));bubble('Tranquilo,\nyo te la quito',PC?420:300,-(PC?330:390),p(t,at(1,'tranquilo'),.3)*(1-p(t,at(1,'el',1)+.3,.2)),-90,PC?50:46)},
 bot:(t,s,a,A)=>{const ch=t>f+up-.2;P(-210,8,a,{...D2,w:t>f&&t<f+up+.3?null:wk(s),talk:ch,aF:ch?[2.7+.25*Math.sin(t*14),.2]:undefined,hop:ch?Math.abs(Math.sin(t*9))*18:0});fallKid(t,40,a,A,s,[[f,up,.35]],{S});bubble('¡Tú puedes,\ncampeón!',PC?330:290,-(PC?280:350),p(t,at(1,'arriba',1),.3),-150,PC?50:46,'#ffe066')}})};
SC[2]=t=>{const f1=2.55,f2=at(2,'seis')-.12,f3=at(2,'vez');const p2=[[f1,.75],[f2,.5],[f3,.3]];const S=mkS(p2);story(t,{th:'barrio',age:12,off:2100,p2,n1:t=>[0,NAVY,(t-at(2,'ni'))/.4],n2:t=>t>f2+.15?[6,RED,(t-f2-.15)/.35]:t>f1+.15?[5,RED,(t-f1-.15)/.35]:[4],
 top:(t,s,a,A)=>sweeper(t,s,a,A,90,-160),
 bot:(t,s,a,A)=>{P(-230,8,a,{...D2,w:wk(s),mood:1});stone(30+a*A.h*.24+(S(f3)-S(t)),4,.95);const j=p(t,f3-.12,.55);const hop=j>0&&j<1?Math.sin(j*Math.PI)*120:0;fallKid(t,30,a,A,s,[[f1,.5,.25],[f2,.28,.2]],{S,y:{hop,joy:t>f3},x:{pack:'#7048e8'}});if(t>f3)for(let i=0;i<3;i++){const y=-120-i*46-((t*160)%46);g.globalAlpha=.8;poly('#2ecc71',210,y,250,y-36,290,y,270,y,250,y-18,230,y);g.globalAlpha=1}}})};
const post=(x,y)=>{rr(x-9,y-170,18,176,5,'#a0673a');at2(x,y-190,()=>{rr(-66,-46,132,92,16,'#fff');rr(-58,-38,116,76,11,RED);tx('18',0,0,66,'#fff')})};
SC[3]=t=>{const f=at(3,'tropieza')+.12,stp=.9;const S=mkS([[stp,99]]);const lie=p(t,f,.22);story(t,{th:'playa',age:18,off:3300,p1:[[stp,99]],p2:[],n1:t=>t>f+.2?[1,RED,(t-f-.2)/.35]:[0],n2:()=>[12],
 top:(t,s,a,A)=>{const kx=lerp(-330,PC?120:40,p(t,.35,f-.35));post(-15+(S(9)-S(t)),4);const h=P(PC?-150:-135,8,a,{...D1,w:t<stp?wk(s):null,aF:[.6,.6],aB:[.5,.6],mood:t>f?-1:.5});broomTo(h[0],h[1],h[0]+45,8);stone(PC?215:135,4,1.05);
  P(kx,8,a*A.h,{...H1,k:A.k,w:t<f?t*7:null,rot:io(lie)*1.45,lie:t>f,legs:[[.3,-.35],[-.25,-.2]],aF:lie>0?[2.5,.2]:undefined,aB:lie>0?[2,.4]:undefined,mood:t>f?-1:.6,dizzy:t>f&&t<f+1,talk:t>at(3,'papa')});burst(PC?430:330,-30,t-f-.12);
  if(t>f+.9)pop(PC?600:400,-175,p(t,f+.9,.3),()=>tx('?',0,0,120,'#ff922b','center','#fff'),Math.sin(t*5)*.2);bubble('Papá, ¿y ahora\nqué hago?',PC?420:300,-(PC?330:390),p(t,at(3,'papa'),.3),40,PC?50:46)},
 bot:(t,s,a,A)=>{const b=S(t),dx=t>stp?(t-stp)*V*.9:0;if(-210-dx>-1300){post(-60-dx+(S(9)-S(t)),4);P(-220-dx,8,a,{...D2,w:t<stp?wk(s):null,aF:[2.7+.3*Math.sin(t*10),.2],joy:1})}each(520,s,-900,900,(x)=>{if(Math.abs(x-60)>0)stone(x,34,.8)});P(40,8,a*A.h,{...H2,k:A.k,w:wk(s)*1.05,joy:1})}})};
// escenario pantalla completa
const GY=PC?985:1560,U=PC?.74:1,XX=W/2/U+20,YT=-GY/U,YB=(H-GY)/U+4;
const stage=(f,z=1,cx=0,cy=-450)=>{g.save();g.translate(W/2,GY);g.scale(U,U);if(z!==1){g.translate(cx,cy);g.scale(z,z);g.translate(-cx,-cy)}f();g.restore()};
SC[4]=t=>{const j=at(4,'salta')-.05,S=t*V*1.25,k=p(t,j,.95),hop=k>0&&k<1?Math.sin(k*Math.PI)*300:0,m=t>at(4,'mirame')-.1;stage(()=>{bg('girasol',-XX,XX,YT,YB,S+4000,PC?800:330,PC?-880:-900);const h=640;const sx=60+(j+.48-t)*V*1.25;if(sx>-900)stone(sx,12,2.3);
 const fx=-150-t*V*.55-120;P(PC?fx-250:fx,8,600,{...D2,aF:[2.6+.3*Math.sin(t*10),.2],joy:1});
 const run=k>0&&k<1;P(PC?0:20,12,h,{...H2,k:.08,w:run?null:S/105,legs:[[1.15,-1.1],[-.7,-.9]],hop,rot:run?.08*Math.sin(k*TAU):0,joy:m,aF:run||m?[2.6+(m?.2*Math.sin(t*12):0),.2]:undefined,aB:run||m?[-2.6,-.2]:undefined});
 if(k>=1)burst(20,0,t-j-.95,['#fff','#ffe066','#d8f5a2']);
 bubble('¡Mírame, papá,\nya puedo!',PC?430:215,PC?-690:-850,p(t,at(4,'mirame'),.3),-90,66,'#ffe066')},1+.05*io(p(t,0,3.9)));
 at2(PC?W/2-690:170,PC?300:650,()=>counter(0,0,12,'#2f9e44'),PC?.95:1.15);at2(PC?W/2-690:170,PC?410:790,()=>{rr(-150,-32,300,64,24,'#2ecc71');tx('SE LEVANTÓ: 12',0,0,36,'#fff')},PC?.95:1)};
const rays=(c1,c2,cy=-560)=>{g.fillStyle=c1;g.fillRect(-XX-60,YT-60,XX*2+120,-YT+YB+120);at2(0,cy,()=>{g.fillStyle=c2;for(let i=0;i<14;i++){g.rotate(TAU/14);g.beginPath();g.moveTo(0,0);g.lineTo(-170,-1900);g.lineTo(170,-1900);g.fill()}},1,T0*.18)};
const floor=(c1,c2)=>{g.fillStyle=lg(0,YB,c1,c2);g.beginPath();g.ellipse(0,YB*.9+160,XX*1.5,YB*.9+190,0,0,TAU);g.fill()};
const im=(n,x,y,h,r=0,s=1)=>at2(x,y,()=>{const q=img[n],w=h*q.width/q.height;g.drawImage(q,-w/2,-h,w,h)},s,r);
function phone(x,y,w,h,f,r=0,s=1){at2(x,y,()=>{rr(-w/2+10,-h/2+16,w,h,w*.13,'rgba(20,33,61,.25)');rr(-w/2,-h/2,w,h,w*.13,'#1b1f2a');g.save();g.beginPath();g.roundRect(-w/2+14,-h/2+14,w-28,h-28,w*.1);g.clip();g.fillStyle='#fff';g.fillRect(-w/2,-h/2,w,h);f(w,h);g.restore();rr(-w*.14,-h/2+24,w*.28,20,10,'#1b1f2a')},s,r)}
SC[5]=t=>{const so=at(5,'solucion'),su=at(5,'sumiago'),k=p(t,su-.15,.5);stage(()=>{rays('#4fdfd0','#83efe2');floor('#ff922b','#ff6b35');
 const ok=t>so,hp=q=>ok?Math.abs(Math.sin(t*7+q))*34:0;const e=out(p(t,0,.5)),X=PC?560:390;
 const Y=PC?560:420;P(-X-(1-e)*500-(PC?130:55),40,Y,{...D1,mood:ok?1:-1,joy:ok,hop:hp(0),aF:ok?[2.6,.2]:[.4,1.6],aB:ok?[-2.6,-.2]:undefined});
 P(-X+(PC?90:85)-(1-e)*500,60,Y*.97,{...H1,k:.08,mood:ok?1:-1,joy:ok,hop:hp(1),tilt:ok?0:.2,aF:ok?[2.6,.2]:[.3,2.2],aB:ok?[-2.6,-.2]:undefined});
 P(X+(PC?130:55)+(1-e)*500,40,Y,{...D2,f:-1,joy:1,hop:hp(2),aF:ok?[2.6,.2]:[.4,1.6]});P(X-(PC?90:85)+(1-e)*500,60,Y*.97,{...H2,k:.08,f:-1,joy:1,hop:hp(3),aF:ok?[2.6,.2]:undefined,aB:ok?[-2.6,-.2]:undefined});
 pop(0,PC?-640:-720,p(t,.35,.35)*(1-p(t,su-.35,.2)),()=>{const on=ok;circ(0,0,190,on?'rgba(255,255,255,.75)':'rgba(255,255,255,.35)');circ(0,-20,120,on?'#fff176':'#e9ecef');rr(-52,84,104,70,16,'#868e96');for(let i=0;i<2;i++)rr(-52,98+i*24,104,8,3,'#495057');line('#e8590c',9,-34,70,-34,0,0,30,34,0,34,70);if(on)for(let i=0;i<10;i++){const a=i*TAU/10+t;line('#fff',14,Math.cos(a)*215,Math.sin(a)*215,Math.cos(a)*265,Math.sin(a)*265)}});
 if(k>0){pop(0,PC?-770:-800,k,()=>{rr(-430+8,-165+14,860,330,60,'rgba(20,33,61,.22)');rr(-430,-165,860,330,60,'#fff');const q=img.logo,w=740;g.drawImage(q,-w/2,-w*q.height/q.width/2,w,w*q.height/q.width)});
 im('pulgar',0,75+(1-back(p(t,su,.5)))*900,PC?640:640,Math.sin(t*3)*.03);
 const r=p(t,at(5,'red'),.35);pop(0,PC?-545:-570,r,()=>{rr(-370,-48,740,96,48,RED);tx('LA RED SOCIAL DE NEGOCIOS',0,0,50,'#fff')});burst(-380,-900,t-su-.1);burst(380,-700,t-su-.2)}
 },1+.04*Math.sin(t*1.2))};
const robot=(x,y,s,t)=>at2(x,y+Math.sin(t*3)*12,()=>{line('#adb5bd',8,0,-92,0,-128);circ(0,-134,14,RED);rr(-92,-96,184,140,44,'#fff');rr(-72,-74,144,92,32,'#14213d');const b=(t%2.4)<.12?.1:1;for(const e of[-32,32])ell(e,-32,15,18*b,'#4dffd2');g.strokeStyle='#4dffd2';g.lineWidth=7;g.lineCap='round';g.beginPath();g.arc(0,-18,18,.3,Math.PI-.3);g.stroke();rr(-58,54,116,84,30,'#e9ecef');circ(0,94,18,RED);line('#dee2e6',22,-70,74,-108,104-Math.sin(t*6)*30);line('#dee2e6',22,70,74,112,40+Math.sin(t*8)*30);circ(-20,-0,0,'#fff')},s);
SC[6]=t=>{const m=at(6,'marketing'),ia=at(6,'inteligencia'),jn=at(6,'juntos');stage(()=>{g.fillStyle=lg(YT,0,'#ff9ecb','#ffd6e8');g.fillRect(-XX-50,YT-50,XX*2+100,-YT+60);each(130,0,-XX,XX,(x)=>{g.fillStyle='rgba(255,255,255,.22)';g.fillRect(x,YT,60,-YT)});g.fillStyle=lg(0,YB,'#ffb066','#f08c3a');g.fillRect(-XX-50,-30,XX*2+100,YB+60);rr(-XX-50,-50,XX*2+100,24,0,'#fff');
 for(const x of PC?[-960,960]:[]){rr(x-170,-800,340,420,20,'#fff');g.save();g.beginPath();g.roundRect(x-150,-780,300,380,10);g.clip();g.fillStyle=lg(-780,-400,'#4cc9ff','#d7f6ff');g.fillRect(x-150,-780,300,380);sun(x+60,-690,42);cloud(x-50,-600,.8);tree(x-40,-395,1,'#2fb35a','#62d481');g.restore()}
 const z=back(p(t,.1,.45));at2(0,PC?-700:-735,()=>{rr(-470+10,-300+16,940,600,44,'rgba(20,33,61,.2)');rr(-470,-300,940,600,44,'#1b1f2a');rr(-446,-276,892,552,28,'#e7f5ff');
  if(t<m){tx('CLASE DE HOY',0,-60,84,RED);tx('Papá + hijo',0,50,76,NAVY)}else{tx(t<ia?'MARKETING DIGITAL':'+ INTELIGENCIA ARTIFICIAL',0,-222,t<ia?72:62,RED);for(let i=0;i<5;i++){const q=back(p(t,m+.1+i*.1,.35)),bh=(80+i*58)*q;rr(-390+i*92,220-bh,64,Math.max(1,bh),12,['#ff5a4f','#ffd23f','#2ecc71','#3a86ff','#9b5de5'][i])}const q=p(t,m+.5,.6);g.save();g.beginPath();g.rect(-420,-300,480*q,560);g.clip();line(NAVY,12,-370,100,-270,40,-180,60,-80,-60,30,-150);g.restore();
   if(t<ia){pop(250,30,p(t,m+.25,.4),()=>{poly(RED,-90,-30,-90,40,-20,40,80,110,80,-100,-20,-30);rr(-120,-26,40,62,12,'#c40500');rr(-70,40,40,80,12,'#495057');for(let i=0;i<3;i++){g.strokeStyle='#ff922b';g.lineWidth=12;g.beginPath();g.arc(80,5,50+i*34+((t*40)%20),-.6,.6);g.stroke()}},-.12)}else robot(255,30,1.45*back(p(t,ia-.05,.4)),t)}},Math.max(.001,z));
 const j=t>jn,hp=q=>j?Math.abs(Math.sin(t*8+q))*46:0;const x=PC?330:210;
 P(-x,60,560,{...D2,joy:j,mood:1,hop:hp(0),aF:j?[2.7,.1]:[1.5+Math.sin(t*4)*.1,.5],id:2});P(x,70,430,{...H2,k:.5,f:-1,joy:j,mood:1,hop:hp(1),aF:j?[2.7,.1]:[1.9+Math.sin(t*5)*.15,.4]});
 rr(-150,-190,300,26,10,'#a0673a');rr(-130,-170,20,240,6,'#8a5a34');rr(110,-170,20,240,6,'#8a5a34');poly('#ced4da',-90,-190,90,-190,74,-300,-74,-300);poly('#e7f5ff',-64,-200,64,-200,56,-290,-56,-290);
 if(PC)im('frontal',900,70,620);
 ['❤️','👍','⭐','💬','🚀','💡'].forEach((e,i)=>{const q=((t*.45+i/6)%1);g.globalAlpha=cl(q*6)*cl((1-q)*4);emo(e,(i%2?1:-1)*(PC?620:440)+Math.sin(t*2+i)*30,-100-q*900,70);g.globalAlpha=1})},1+.03*io(p(t,0,5)))};
const bike=(x,y,s)=>at2(x,y,()=>{for(const w of[-95,95]){g.strokeStyle='#343a40';g.lineWidth=13;g.beginPath();g.arc(w,-62,55,0,TAU);g.stroke();for(let i=0;i<6;i++)line('#adb5bd',3,w,-62,w+Math.cos(i*1.05)*50,-62+Math.sin(i*1.05)*50)}line(RED,14,-95,-62,-30,-150,60,-150,0,-62,-95,-62);line(RED,14,-30,-150,0,-62);line(RED,14,95,-62,60,-150,50,-190);line('#343a40',12,50,-190,86,-200);rr(-60,-176,64,18,9,'#343a40')},s);
const ad=(x,y,s,k,ven)=>at2(x,y,()=>{rr(-190+8,-240+12,380,480,34,'rgba(20,33,61,.22)');rr(-190,-240,380,480,34,'#fff');rr(-168,-218,336,250,22,'#8fd8ff');rr(-168,-20,336,52,[0,0,22,22],'#7bd64f');bike(0,14,1.02);if(k>.3){tx('Bici usada',0,78,54,NAVY)}if(k>.6){rr(-140,122,280,78,38,RED);tx('COMPRAR',0,161,44,'#fff')}if(ven>0)at2(0,-80,()=>{rr(-190,-48,380,96,18,'#2ecc71');g.strokeStyle='#fff';g.lineWidth=7;g.beginPath();g.roundRect(-178,-36,356,72,12);g.stroke();tx('¡VENDIDA!',0,0,68,'#fff')},Math.max(.001,2-back(ven)),-.2)},s);
SC[7]=t=>{const f=at(7,'foto')+.1,a=at(7,'anuncio')-.25,v=at(7,'venden'),mk=at(7,'marketplace'),ho=at(7,'o');stage(()=>{bg('prado',-XX,XX,YT,YB,600,PC?-900:-360,PC?-960:-880);
 rr(-XX,-20,XX*2,60,0,'#ffe8cc');
 if(t<v){bike(PC?-420:-230,40,PC?2:1.75);P(PC?300:270,60,560,{...H2,k:.3,f:-1,mood:1,joy:t>f,aF:[1.5,.25],aB:[1.35,.35],hF:()=>{rr(-40,-80,34,120,8,'#1b1f2a');circ(-42,-58,7,'#fff')}});P(PC?560:455,45,600,{...D2,f:-1,mood:1,aF:[2.5,.4]});
  const fl=1-p(t,f,.35);if(t>f&&fl>0){g.globalAlpha=fl;g.fillStyle='#fff';g.fillRect(-XX,YT,XX*2,-YT+YB);g.globalAlpha=1}
  if(t<f+.1){g.strokeStyle='#fff';g.lineWidth=12;const cx=PC?-420:-230,w=PC?290:240,h=PC?270:230,y=-140;for(const[i,j]of[[-1,-1],[1,-1],[-1,1],[1,1]])line('#fff',14,cx+i*w,y+j*(h-70),cx+i*w,y+j*h,cx+i*(w-70),y+j*h)}
  if(t>a){const k=p(t,a,.7);at2(PC?0:-40,-700,()=>ad(0,0,1,k,0),back(p(t,a,.35))*(PC?1.15:1.2),-.04)}}
 else{const k=out(p(t,v,.4));phone(0,PC?-560:-590,PC?640:600,PC?1060:1080,(w,h)=>{rr(-w/2,-h/2,w,150,0,RED);tx('MARKETPLACE',0,-h/2+98,58,'#fff');const it=[['🎮','#ffd6e8'],['🍪','#ffe8a3'],['🧸','#d0ebff'],['👟','#d3f9d8'],['🎂','#ffd8a8'],['🎨','#e5dbff']];it.forEach(([e,c],i)=>{const x=(i%2?1:-1)*w*.225,y=-h/2+300+Math.floor(i/2)*270-(p(t,mk,2.4)*60);const q=back(p(t,v+.15+i*.08,.35));at2(x,y,()=>{rr(-w*.205,-118,w*.41,236,26,c);emo(e,0,-20,120);rr(-70,58,140,40,20,RED);tx('VENDER',0,78,28,'#fff')},Math.max(.001,q));const casa=[1,4,5].includes(i);if((casa&&t>ho)||(!casa&&t>at(7,'usan')-.1&&t<9))pop(x+80,y-90,p(t,casa?ho+.1+i*.06:at(7,'usan')-.1+i*.06,.3),()=>{circ(0,0,40,'#2ecc71');line('#fff',11,-17,0,-4,14,18,-14)})})},.02*Math.sin(t*2),k);
  const s=p(t,at(7,'ya')-.05,.4);at2(PC?-560:-300,PC?-560:-300,()=>ad(0,0,1,1,p(t,at(7,'usan'),.3)),back(p(t,v+.1,.4))*(PC?1.1:.8),-.1);
  P(PC?560:330,60,PC?560:500,{...H2,k:.3,f:-1,joy:1,hop:Math.abs(Math.sin(t*7))*40,aF:[2.6,.2],aB:[-2.5,-.2]});P(PC?790:470,50,PC?620:560,{...D2,f:-1,joy:1,hop:Math.abs(Math.sin(t*7+1))*30,aF:[2.6,.2]});
  for(let i=0;i<9;i++){const q=(t-at(7,'usan')-i*.08);if(q>0&&q<1.3){const x=(PC?-560:-300)+(h1(i)-.5)*420,y=-560-q*520+q*q*640;circ(x,y,30,'#f59f00');circ(x,y,23,'#ffd43b');tx('$',x,y,34,'#e67700')}}
  pop(PC?-560:0,PC?-160:-20,p(t,ho+.1,.35),()=>{rr(-270,-46,540,92,46,'#7048e8');tx('🏠 Hecho en casa',0,0,54,'#fff')})}},1)};
const doc=(x,y,s,t,sg)=>at2(x,y,()=>{rr(-150+8,-200+12,300,400,20,'rgba(20,33,61,.22)');rr(-150,-200,300,400,20,'#fff');rr(-150,-200,300,76,[20,20,0,0],RED);tx('PERMISO',0,-162,48,'#fff');for(let i=0;i<4;i++)rr(-116,-92+i*34,i===3?150:232,14,7,'#ced4da');line('#adb5bd',4,-110,140,110,140);g.save();g.beginPath();g.rect(-130,40,260*sg,120);g.clip();g.strokeStyle='#1c4fd6';g.lineWidth=9;g.lineCap='round';g.beginPath();g.moveTo(-90,120);g.bezierCurveTo(-60,40,-40,60,-46,122);g.bezierCurveTo(-20,60,10,60,4,120);g.bezierCurveTo(30,80,60,100,92,84);g.stroke();g.restore()},s);
const idc=(x,y,s)=>at2(x,y,()=>{rr(-190+8,-120+12,380,240,26,'rgba(20,33,61,.22)');rr(-190,-120,380,240,26,'#d0ebff');rr(-190,-120,380,58,[26,26,0,0],'#1c7ed6');tx('DOCUMENTO',0,-90,38,'#fff');rr(-164,-42,116,136,16,'#fff');g.save();g.beginPath();g.roundRect(-164,-42,116,136,16);g.clip();P(-112,405,430,{...H2,k:.4,mood:1});g.restore();for(let i=0;i<3;i++)rr(-24,-30+i*42,[180,140,160][i],18,9,'#74c0fc')},s);
SC[8]=t=>{const q1=at(8,'crea'),q2=at(8,'firma'),q3=at(8,'subanlo'),q4=at(8,'listo')-.1;stage(()=>{g.fillStyle=lg(YT,YB,'#a78bfa','#d8c9ff','#fff0f6');g.fillRect(-XX-60,YT-60,XX*2+120,-YT+YB+120);each(210,0,-XX,XX,(x,i)=>{for(let j=0;j<9;j++)circ(x+(j%2)*105,YT+j*190+((T0*22)%190),20,'rgba(255,255,255,.35)')});floor('#51cf66','#2f9e44');
 if(t<q1){const k=p(t,at(8,'doce')-.05,.35);P(PC?-330:-300,40,400*1,{...H2,k:.55,mood:1,aF:[2.2+Math.sin(t*9)*.2,.3]});P(0,40,480,{...NA,k:.3,h:1,joy:1,hop:Math.abs(Math.sin(t*7))*30});P(PC?330:300,40,540,{...H1,k:.12,f:-1,mood:1,aF:[2.2+Math.sin(t*9+1)*.2,.3]});
  pop(0,-770,p(t,.05,.35),()=>{rr(-430+8,-150+14,860,300,60,'rgba(20,33,61,.22)');rr(-430,-150,860,300,60,'#fff');tx('DE 12 A 17 AÑOS',0,-46,106,RED);tx('con permiso de papá o mamá',0,68,56,NAVY)})}
 else{const st=[[q1,'1','TU CUENTA'],[q2,'2','PERMISO'],[q3,'3','DOCUMENTO']];const n=t<q2?0:t<q3?1:2;
  st.forEach(([a,nn,l],i)=>{const x=(i-1)*(PC?460:340),y=PC?-1000:-980;const on=t>=a,dn=i<n||t>q4;at2(x,y,()=>{rr(-152,-44,304,88,44,on?(dn?'#2ecc71':RED):'rgba(255,255,255,.7)');tx((dn?'✓ ':nn+'. ')+l,0,0,42,on?'#fff':'#868e96')},on?1+.12*(1-p(t,a,.3)):1)});
  if(n===0){const k=p(t,q1,.35);phone(PC?-120:-150,-500,470,780,(w,h)=>{const q=img.logo;g.drawImage(q,-170,-h/2+70,340,340*q.height/q.width);tx('Crear cuenta',0,-150,56,NAVY);['Tu nombre','Tu correo','Tu clave'].forEach((s,i)=>{const y=-70+i*98;rr(-185,y-36,370,76,20,'#f1f3f5');if(t>q1+.3+i*.22){tx(['Carlos Pérez','carlos@correo','••••••••'][i],-160,y,40,NAVY,'left')}else tx(s,-160,y,38,'#adb5bd','left')});rr(-185,226,370,88,44,RED);tx('REGISTRARME',0,270,48,'#fff')},-.03,back(k));P(PC?380:330,60,620,{...D2,f:-1,mood:1,aF:[1.7+Math.sin(t*8)*.12,.4]})}
  else if(n===1){doc(PC?-60:-90,-500,back(p(t,q2,.35))*1.75,t,p(t,q2+.45,.9));P(PC?470:390,60,620,{...D2,f:-1,mood:1,aF:[1.75+Math.sin(t*16)*.1*(t<q2+1.4),.3],hF:()=>{line('#1c4fd6',13,8,-34,-52,26);poly('#ffd43b',-46,18,-56,30,-62,40)}});if(PC)P(-560,60,470,{...H2,k:.5,joy:1})}
  else{const c=t>q4;at2(0,-560,()=>{const u=p(t,at(8,'documento'),.55);const dy=-io(u)*30;doc(-(PC?270:235),30+dy,1.2,t,1);idc(PC?250:225,60+dy,1.12)},back(p(t,q3,.35)));
   if(!c){at2(0,-190,()=>{rr(-260,-46,520,92,46,'#fff');rr(-260,-46,Math.max(92,520*io(p(t,at(8,'con'),1.1))),92,46,'#3a86ff');tx('Subiendo…',0,0,48,NAVY)})}
   P(-(PC?660:330),60,PC?600:330,{...D2,joy:1,hop:c?Math.abs(Math.sin(t*9))*60:0,aF:c?[2.7,.1]:undefined,aB:c?[-2.6,-.1]:undefined});P(PC?660:330,60,PC?460:250,{...H2,k:.5,f:-1,joy:1,hop:c?Math.abs(Math.sin(t*9+1))*60:0,aF:c?[2.7,.1]:undefined,aB:c?[-2.6,-.1]:undefined});
   pop(0,-440,p(t,q4,.35),()=>{circ(0,10,232,'rgba(20,33,61,.2)');circ(0,0,230,'#fff');circ(0,0,204,'#2ecc71');line('#fff',44,-92,6,-26,72,98,-66)});pop(0,-150,p(t,q4+.2,.3),()=>{rr(-330,-46,660,92,46,'#fff');tx('Sumiago lo revisa y te avisa',0,0,46,NAVY)});if(c)conf(t-q4,-XX,XX,YT,60,60)}}})};
SC[9]=t=>{const a=at(9,'acompanas'),n=at(9,'negocio'),fa=at(9,'familia');stage(()=>{bg('barrio',-XX,XX,YT,YB,900,PC?900:380,PC?-1040:-960);
 const hp=q=>t>fa-.1?Math.abs(Math.sin(t*8+q))*46:Math.abs(Math.sin(t*4+q))*8;
 rr(-400,-780,28,800,8,'#a0673a');rr(372,-780,28,800,8,'#a0673a');rr(-400,-700,800,480,0,'#fff3bf');
 for(let i=0;i<3;i++){['🍪','🧸','🎂','🎨','👟','🧁'].slice(i*2,i*2+2).forEach((e,j)=>0)}
 rr(-350,-420,220,14,4,'#c98b4a');rr(130,-420,220,14,4,'#c98b4a');emo('🧸',-290,-468,84);emo('🎨',-190,-464,78);emo('👟',190,-464,78);emo('🎁',290,-466,82);
 P(-170,-10,540,{...MA,joy:1,hop:hp(0),apron:'#fff',aF:t>n?[2.6,.2]:[1.2,.8]});P(170,-10,580,{...D2,f:-1,joy:1,hop:hp(1),apron:RED,aF:t>a-.3?[1.15,.5]:[1.1,.9]});P(0,-10,430,{...H2,k:.5,joy:1,hop:hp(2),apron:'#ffe066',aF:[2.5+Math.sin(t*8)*.2,.2],cap:RED});
 for(let i=0;i<8;i++){g.fillStyle=i%2?'#fff':RED;g.beginPath();g.moveTo(-440+i*110,-800);g.lineTo(-330+i*110,-800);g.lineTo(-330+i*110,-690);g.arc(-385+i*110,-690,55,0,Math.PI);g.fill()}
 rr(-430,-215,860,235,18,'#ff922b');rr(-430,-235,860,40,14,'#e8590c');emo('🍪',-340,-270,86);emo('🧁',-240,-274,86);emo('🎂',250,-280,100);emo('🍋',350,-268,76);
 rr(-330,-150,660,120,24,'#fff');tx(t>n-.1?'NEGOCIO EN FAMILIA':'EMPRENDE CON SUMIAGO',0,-90,t>n-.1?66:56,RED);
 pop(0,-890,p(t,.1,.4),()=>{rr(-270,-92,540,184,34,'#fff');const q=img.logo;g.drawImage(q,-230,-230*q.height/q.width,460,460*q.height/q.width)});
 const cu=out(p(t,.5,1.2));P(-(PC?640:455)-(1-cu)*500,90,PC?520:400,{...D1,w:cu<1?t*9:null,joy:1,hop:cu>=1?hp(3):0,aF:[1.9,.3]});P((PC?640:455)+(1-cu)*500,90,PC?400:300,{...NA,f:-1,w:cu<1?t*9:null,joy:1,hop:cu>=1?hp(4):0,aF:[2.2,.2]});if(PC)P(-820-(1-cu)*500,80,500,{...H1,k:.1,w:cu<1?t*9:null,joy:1,hop:cu>=1?hp(5):0});
 if(t>fa-.1)conf(t-fa+.1,-XX,XX,YT,80,60);['❤️','⭐','❤️'].forEach((e,i)=>{const q=((t*.6+i/3)%1);g.globalAlpha=cl((1-q)*3);emo(e,(i-1)*300+60,-560-q*420,64);g.globalAlpha=1})},1+.05*io(p(t,0,4.4)))};
SC[10]=t=>{const c=at(10,'comenta'),s=at(10,'sumiago'),e=at(10,'enlace')-.25,h=at(10,'comiencen'),tu=at(10,'tu');stage(()=>{const fin=t>h;if(!fin)rays('#4cc9ff','#7ddcff');else bg('girasol',-XX,XX,YT,YB,300,PC?900:390,PC?-1040:-1000);if(!fin)floor('#7bd64f','#4fae35');
 if(!fin){pop(0,PC?-820:-840,p(t,c-.1,.35),()=>{rr(-450+8,-130+14,900,260,60,'rgba(20,33,61,.22)');rr(-450,-130,900,260,60,'#fff');circ(-350,0,66,'#ffe066');emo('😃',-350,4,92);tx('Comenta aquí 👇',-260,-52,48,'#868e96','left');const w='SUMIAGO',nn=Math.floor(p(t,s-.1,.55)*w.length+.01);tx(w.slice(0,nn)+((t*3%1)<.5?'|':''),-260,42,104,RED,'left')});
  pop(0,PC?-590:-590,p(t,e,.35),()=>{const pr=1-.06*Math.max(0,Math.sin((t-e)*8));g.scale(pr,pr);rr(-400,-72+10,800,144,72,'#a30400');rr(-400,-72,800,144,72,RED);tx('🔗 ENLACE EN MI PERFIL',0,0,68,'#fff')});if(t>e+.3)emo('👆',250,-480+Math.sin(t*9)*22,140);im('pulgar',0,60,PC?440:440,Math.sin(t*4)*.04)}
 else{pop(0,PC?-880:-840,p(t,h,.35),()=>{rr(-430+8,-160+14,860,320,60,'rgba(20,33,61,.22)');rr(-430,-160,860,320,60,'#fff');const q=img.logo;g.drawImage(q,-340,-140,680,680*q.height/q.width);rr(-300,96,600,96,48,RED);tx(t>tu-.1?'¡TÚ Y TUS HIJOS!':'¡COMIENCEN HOY!',0,144,66,'#fff')});im('pulgar',0,30,PC?560:500,Math.sin(t*4)*.04)}
 const jp=q=>Math.abs(Math.sin(t*(fin?8.5:5)+q))*(fin?80:26),A={joy:1,aF:[2.6+.15*Math.sin(t*12),.2],aB:fin?[-2.6,-.2]:undefined};const X=PC?1:.72,Y=PC?540:440;
 P(-440*X*1.35,60,Y,{...D1,...A,hop:jp(0)});P(-440*X*.83,90,Y*.95,{...H1,k:.1,...A,hop:jp(1)});P(440*X*1.35,60,Y,{...D2,f:-1,...A,hop:jp(2)});P(440*X*.83,90,Y*.78,{...H2,k:.5,f:-1,...A,hop:jp(3)});
 if(PC){P(-900,70,500,{...MA,...A,hop:jp(4)});P(900,70,360,{...NA,f:-1,...A,hop:jp(5)})}else if(fin){P(-150,170,400,{...MA,...A,hop:jp(4)*.6});P(160,175,300,{...NA,f:-1,...A,hop:jp(5)*.7})}
 if(fin)conf(t-h,-XX,XX,YT,YB,110)})};
// ---------- subtitulos
const KEY=new Set(['tropezar','adelante','quito','puedes','seis','rapido','sola','hago','puedo','solucion','sumiago','artificial','familia','foto','anuncio','marketplace','diecisiete','cuenta','permiso','documento','listo','emprender','enlace','hijos','salta','limpia']);
const CH=[];L.forEach((l,i)=>{let c=[],n=0;const fl=()=>{if(c.length)CH.push({i,w:c});c=[];n=0};l.w.forEach((w,j)=>{c.push(w);n+=w.t.length+1;if(/[.?!:]$|\.\.\.$/.test(w.t)||(n>17&&/,$/.test(w.t))||n>=27)fl()});fl()});
CH.forEach((c,i)=>{c.a=c.w[0].s-.04;c.b=CH[i+1]?CH[i+1].w[0].s-.04:TOT});
function caption(t){const c=CH.find(c=>t>=c.a&&t<c.b);if(!c)return;const z=PC?82:92,mw=PC?1500:960;g.font=`800 ${z}px B`;const sp=z*.24;let ls=[[]],x=0;c.w.forEach(w=>{const q=g.measureText(w.t).width;if(x+q>mw&&ls.at(-1).length){ls.push([]);x=0}ls.at(-1).push({...w,q});x+=q+sp});
 const lh=z*1.08,cy=PC?(ls.length>1?96:92):330;ls.forEach((l,li)=>{const tw=l.reduce((a,b)=>a+b.q+sp,-sp);let X=W/2-tw/2,y=cy+(li-(ls.length-1)/2)*lh;for(const w of l){if(t>=w.s-.05){const nx=c.w[c.w.findIndex(q=>q.s===w.s&&q.t===w.t)+1],act=!nx||t<nx.s-.05,k=KEY.has(nz(w.t)),a=out(p(t,w.s-.05,.14));at2(X+w.q/2,y+(1-a)*14,()=>{g.globalAlpha=a;if(k){rr(-w.q/2-14,-z*.52,w.q+28,z*1.04,18,RED);for(const[i,j]of[[-1,-1],[1,1]])circ(i*(w.q/2+14),j*z*.52,9,'#fff');tx(w.t,0,0,z,'#fff')}else tx(w.t,0,0,z,act?RED:NAVY,'center','#fff');g.globalAlpha=1},act&&!k?1.05:1)}X+=w.q+sp}})}
// ---------- cuadro
function frame(t){T0=t;let i=0;while(i<10&&t>=B(i+1))i++;g.setTransform(1,0,0,1,0,0);const dt=t-B(i),TD=.34;
 if(i&&dt<TD){const k=io(dt/TD);SC[i-1](t-B(i-1));g.save();const m=i%4;g.beginPath();if(m===1)g.rect(W*(1-k),0,W,H);else if(m===2)g.arc(W/2,H/2,k*Math.hypot(W,H)/2,0,TAU);else if(m===3)g.rect(0,H*(1-k),W,H);else{const o=(W+H*.4)*k;g.moveTo(0,0);g.lineTo(o,0);g.lineTo(o-H*.4,H);g.lineTo(0,H)}g.clip();SC[i](dt);g.restore();
  g.strokeStyle='#fff';g.lineWidth=22;g.beginPath();if(m===1){g.moveTo(W*(1-k),0);g.lineTo(W*(1-k),H)}else if(m===2)g.arc(W/2,H/2,k*Math.hypot(W,H)/2,0,TAU);else if(m===3){g.moveTo(0,H*(1-k));g.lineTo(W,H*(1-k))}else{const o=(W+H*.4)*k;g.moveTo(o,0);g.lineTo(o-H*.4,H)}g.stroke()}
 else SC[i](dt);if(!window.NOCAP)caption(t)}
window.ready=(async()=>{await Promise.all([document.fonts.load('800 40px B'),document.fonts.load('40px E','😃')]);for(const[k,v]of Object.entries(IMGS)){const q=new Image();q.src=v;await q.decode();img[k]=q}})();
window.shot=(t,q=.93)=>{frame(t);return cv.toDataURL('image/jpeg',q).slice(23)};

window.portada=()=>{window.NOCAP=1;frame(3.7);const z=PC?120:142,ls=PC?['¿CUÁL SALE ADELANTE?']:['¿CUÁL SALE','ADELANTE?'];
 ls.forEach((l,i)=>{const y=(PC?105:195)+i*z*1.12,r=i===ls.length-1;if(r){g.font=`800 ${z}px B`;const w=g.measureText(l).width;rr(W/2-w/2-34,y-z*.56,w+68,z*1.12,28,RED)}r?tx(l,W/2,y,z,'#fff'):tx(l,W/2,y,z,NAVY,'center','#fff')});
 const q=img.logo,w=PC?430:620,h=w*q.height/q.width,x=PC?W-w-70:W/2-w/2,y=PC?H-h-190:1660;rr(x-30,y-14,w+60,h+28,36,'#fff');g.drawImage(q,x,y,w,h);window.NOCAP=0;return cv.toDataURL('image/jpeg',.92).slice(23)};
