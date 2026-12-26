// Herramientas de dibujo: tiempos, trazos, sprites con textura de acuarela y personajes propios
export const F=new URLSearchParams(location.search).get('f')||'movil',PC=F==='pc',W=PC?1920:1080,H=PC?1080:1920;
export const cv=document.createElement('canvas');cv.width=W;cv.height=H;export let g=cv.getContext('2d',{willReadFrequently:true});const G0=g;
export const T=await (await fetch('tl.json')).json(),D=T.dur,L=Object.fromEntries(T.L.map(l=>[l.c,l]));
const nm=s=>s.toLowerCase().replace(/[^\p{L}\d]/gu,'');
export const A=c=>L[c].a,Z=c=>L[c].b,w=(c,p,n=0)=>{const r=L[c].w.filter(x=>nm(x[0])===nm(p));if(!r[n])throw Error('palabra '+c+' '+p);return r[n][1]};
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lp=(a,b,k)=>a+(b-a)*k,sm=k=>{k=cl(k);return k*k*(3-2*k)},pr=(t,a,d=.4)=>cl((t-a)/d),ea=(t,a,d=.4)=>sm(pr(t,a,d)),
 pop=(t,a,d=.42)=>{const k=pr(t,a,d);if(k<=0)return 0;if(k>=1)return 1;const c=1.9;return 1+(c+1)*(k-1)**3+c*(k-1)**2},sn=Math.sin,PI=Math.PI,rnd=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
export const INK='#2e1f33';
export function sh(fill,fn,lw=6,st=INK){if(st===INK&&lw<=12)lw*=.55;g.beginPath();fn();if(fill){g.fillStyle=fill;g.fill()}if(lw){g.strokeStyle=st;g.lineWidth=lw;g.lineJoin=g.lineCap='round';g.stroke()}}
export const rr=(x,y,a,b,r)=>g.roundRect(x,y,a,b,r),ci=(x,y,r,ry=r)=>g.ellipse(x,y,r,ry,0,0,2*PI),pl=(...p)=>{g.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)g.lineTo(p[i],p[i+1])};
export const poly=(...p)=>{pl(...p);g.closePath()};
export function tx(s,x,y,sz,fill='#fff',{st,lw=0,f='Lilita',al='center',mw}={}){g.font=`${f==='Baloo'?800:400} ${sz}px ${f}`;g.textAlign=al;g.textBaseline='middle';g.lineJoin='round';if(mw){const m=g.measureText(s).width;if(m>mw){sz*=mw/m;g.font=`${f==='Baloo'?800:400} ${sz}px ${f}`}}if(lw){g.strokeStyle=st;g.lineWidth=lw;g.strokeText(s,x,y)}g.fillStyle=fill;g.fillText(s,x,y)}
export const at=(x,y,s,r,fn,a=1)=>{if(s===0||a<=0)return;g.save();g.globalAlpha*=cl(a);g.translate(x,y);g.rotate(r||0);Array.isArray(s)?g.scale(s[0],s[1]):g.scale(s,s);fn();g.restore()};
export const lg=(x0,y0,x1,y1,...c)=>{const q=g.createLinearGradient(x0,y0,x1,y1);c.forEach((k,i)=>q.addColorStop(i/(c.length-1),k));return q};
export const rg=(x,y,r,...c)=>{const q=g.createRadialGradient(x,y,0,x,y,r);c.forEach((k,i)=>q.addColorStop(i/(c.length-1),k));return q};
// textura de acuarela
const tex=document.createElement('canvas');tex.width=tex.height=600;{const q=tex.getContext('2d');for(let i=0;i<170;i++){const x=rnd(i)*600,y=rnd(i+500)*600,r=20+rnd(i+900)*95,k=q.createRadialGradient(x,y,r*.55,x,y,r),c=rnd(i+77)>.4?'255,255,255':'120,60,70',a=.05+rnd(i+3)*.035;k.addColorStop(0,`rgba(${c},${a*.35})`);k.addColorStop(.88,`rgba(${c},${a})`);k.addColorStop(1,`rgba(${c},0)`);q.fillStyle=k;q.fillRect(0,0,600,600)}}
function pinta(q,x,y,a,b,f=1,m=.75){q.save();q.globalCompositeOperation='source-atop';q.globalAlpha=m;q.drawImage(tex,x,y,a,b);q.globalAlpha=1;const k=q.createLinearGradient(x,y,x+a*.75,y+b);k.addColorStop(0,`rgba(255,255,255,${.26*f})`);k.addColorStop(.45,'rgba(255,255,255,0)');k.addColorStop(1,`rgba(40,10,80,${.26*f})`);q.fillStyle=k;q.fillRect(x,y,a,b);q.restore()}
const C={},SS=1.5,MG=70;
export function spr(k,a,b,fn,{glow='rgba(30,10,40,.55)',r=20}={}){C[k]={a,b,fn,glow,r}}
function hacer(k){const s=C[k],m=()=>{const c=document.createElement('canvas');c.width=(s.a+2*MG)*SS;c.height=(s.b+2*MG)*SS;return c},c=m(),q=c.getContext('2d');q.scale(SS,SS);q.translate(s.a/2+MG,s.b/2+MG);const o=g;g=q;s.fn();g=o;pinta(q,-s.a/2,-s.b/2,s.a,s.b);const d=m(),e=d.getContext('2d');if(s.glow){e.shadowColor=s.glow;e.shadowBlur=s.r*SS;if(s.r===20)e.shadowOffsetY=10*SS;e.drawImage(c,0,0);if(s.r!==20)e.drawImage(c,0,0);e.shadowOffsetY=0}e.shadowBlur=0;e.drawImage(c,0,0);s.c=d}
export function dr(k,x,y,s=1,r=0,a=1){const q=C[k];if(!q)throw Error('sprite '+k);if(!q.c)hacer(k);at(x,y,s,r,()=>g.drawImage(q.c,-q.a/2-MG,-q.b/2-MG,q.a+2*MG,q.b+2*MG),a)}
// personaje: muñeco blanco con ropa de color. Pies en (x,y)
const pc=document.createElement('canvas');pc.width=820;pc.height=960;const pq=pc.getContext('2d',{willReadFrequently:true});
let PIEL='#f0bf95';function brazo(sx,sy,hx,hy,col,fl){let dx=hx-sx,dy=hy-sy,d=Math.hypot(dx,dy),l=80;if(d>2*l-2){dx*=(2*l-2)/d;dy*=(2*l-2)/d;hx=sx+dx;hy=sy+dy;d=2*l-2}const h=Math.sqrt(l*l-d*d/4),ex=sx+dx/2+fl*h*dy/(d||1),ey=sy+dy/2-fl*h*dx/(d||1);const f=()=>{g.moveTo(sx,sy);g.quadraticCurveTo(ex,ey,hx,hy)};sh(null,f,39);sh(PIEL,()=>ci(hx,hy,19));sh(null,f,33,col)}
export function per(o,t=0){const {x,y,s=1,col='#e5322d',pan='#34406e',hair='rulos',hc='#4a2a1c',look=[0,0],mood='feliz',piel='#f0bf95',back,walk=0,lean=0,jump=0,flip=1,sh:som=1}=o;PIEL=piel;let hL=o.L||[-92,-196],hR=o.R||[92,-196];
 if(som)at(x,y,s,0,()=>sh('rgba(30,10,60,.22)',()=>ci(0,4,105,19),0));
 const o0=g;pq.setTransform(1,0,0,1,0,0);pq.clearRect(0,0,820,960);const K=1.3;pq.setTransform(K,0,0,K,410,900);g=pq;
 const br=sn(t*2.6+x)*2.5,ph=walk*PI*2,fl=(k)=>walk?[sn(ph+k)*46,-Math.max(0,sn(ph+k+PI/2))*26]:[0,0];
 const pier=(sx,k)=>{const [a,b]=fl(k),f=()=>{g.moveTo(sx,-170);g.quadraticCurveTo(sx+a*.3,-90,sx*1.25+a,-22+b)};sh(null,f,50);sh('#fff',()=>g.ellipse(sx*1.35+a+(look[0]||0)*6,-14+b,33,17,0,0,2*PI));sh(o.zap||col,()=>g.ellipse(sx*1.35+a+(look[0]||0)*6,-20+b,24,11,0,0,2*PI),0);sh(null,f,44,pan)};
 pier(-27,0);pier(27,PI);
 g.save();g.translate(0,br-(walk?Math.abs(sn(ph))*8:0));g.rotate(lean);
 const capa=()=>{if(back&&o.moch!==0){sh('#8a4b22',()=>rr(-52,-322,104,130,26));sh('#a9622f',()=>rr(-40,-262,80,58,14),5);sh(null,()=>pl(-52,-300,52,-300),5);sh('#ffcf4a',()=>rr(-8,-272,16,18,4),4)}};
 if(!back&&o.moch){sh('#8a4b22',()=>rr(-78,-318,156,130,30))}
 // cabello largo atrás
 if(!back){if(hair==='cola'){const m=sn(t*3)*8;sh(hc,()=>{g.moveTo(52,-468);g.bezierCurveTo(140,-478,142+m,-380,112+m,-318);g.bezierCurveTo(98,-352,82,-390,50,-410);g.closePath()})}if(hair==='mono')sh(hc,()=>ci(0,-528,38));if(hair==='largo')sh(hc,()=>{g.moveTo(-86,-430);g.bezierCurveTo(-112,-320,-88,-290,-60,-286);g.lineTo(60,-286);g.bezierCurveTo(88,-290,112,-320,86,-430);g.closePath()})}
 if(o.behind)o.behind();
 sh(col,()=>{g.moveTo(-50,-330);g.quadraticCurveTo(0,-352,50,-330);g.quadraticCurveTo(70,-240,62,-168);g.quadraticCurveTo(0,-150,-62,-168);g.quadraticCurveTo(-70,-240,-50,-330);g.closePath()});
 if(!back){if(o.camisa){sh('#fff',()=>poly(-26,-336,0,-296,26,-336),5);sh(o.camisa,()=>poly(-8,-318,8,-318,12,-250,0,-234,-12,-250),4)}else{sh(null,()=>{g.moveTo(-34,-334);g.quadraticCurveTo(0,-300,34,-334)},5);sh(null,()=>pl(-12,-314,-14,-284),4,'#fff');sh(null,()=>pl(12,-314,14,-284),4,'#fff');sh(null,()=>{g.moveTo(-34,-172);g.lineTo(-26,-214);g.lineTo(26,-214);g.lineTo(34,-172)},4)}}
 if(o.del&&!back){sh(o.del,()=>{g.moveTo(-34,-318);g.lineTo(34,-318);g.lineTo(38,-262);g.quadraticCurveTo(62,-250,58,-160);g.quadraticCurveTo(0,-140,-58,-160);g.quadraticCurveTo(-62,-250,-38,-262);g.closePath()},5);sh(null,()=>pl(-32,-318,-46,-338),7,o.del);sh(null,()=>pl(32,-318,46,-338),7,o.del);sh('rgba(0,0,0,.10)',()=>rr(-26,-226,52,38,8),0)}capa();if(o.moch&&!back){for(const q of[-1,1])sh(null,()=>pl(q*36,-334,q*44,-230),13,'#8a4b22')}
 const br1=()=>{brazo(-54,-306,hL[0],hL[1],col,o.fL??-1);brazo(54,-306,hR[0],hR[1],col,o.fR??1)};
 if(!o.front)br1();
 // cabeza
 const hy=-420,lx=look[0]*22,ly=look[1]*16;
 g.save();g.translate(0,hy+82);g.rotate(o.tilt||0);g.translate(0,-82);
 sh(piel,()=>ci(-70+lx*.4,8,14,18),5);sh(piel,()=>ci(70+lx*.4,8,14,18),5);
 sh(piel,()=>rr(-72,-78,144,156,66));
 if(!back){const bk=(t*.37+x*.0013+9.4)%1<.035?.12:1,e=mood==='triste'?.8:1;
  for(const q of[-1,1]){const ex=q*29+lx,ey=2+ly;if(mood==='risa'){sh(null,()=>{g.moveTo(ex-13,ey+4);g.quadraticCurveTo(ex,ey-14,ex+13,ey+4)},6)}else{sh(INK,()=>ci(ex,ey,10.5,15*bk*e),0);if(bk===1)sh('#fff',()=>ci(ex+3.5,ey-5,4),0)}
   const ang=mood==='triste'?q*.32:mood==='firme'?-q*.28:0,up=mood==='wow'?-10:0;g.save();g.translate(ex,ey-29+up);g.rotate(ang);sh(null,()=>{g.moveTo(-13,2);g.quadraticCurveTo(0,-5,13,2)},6,hair==='calvo'?INK:hc);g.restore();sh('rgba(235,80,90,.32)',()=>ci(q*50+lx*.8,24+ly,13,8),0)}
  const mx=lx*1.1,my=33+ly,tk=o.talk?Math.abs(sn(t*17))*.8+.2:0;
  if(tk||mood==='risa'||mood==='wow')sh('#7d1f2d',()=>{if(mood==='wow'&&!tk)ci(mx,my+4,11,14);else{const q=tk||1;g.moveTo(mx-19,my-5);g.quadraticCurveTo(mx,my+30*q+4,mx+19,my-5);g.closePath()}},5);
  else if(mood==='triste')sh(null,()=>{g.moveTo(mx-15,my+9);g.quadraticCurveTo(mx,my-7,mx+15,my+9)},6);else if(mood==='firme')sh(null,()=>pl(mx-13,my+2,mx+13,my+2),6);else sh(null,()=>{g.moveTo(mx-18,my-4);g.quadraticCurveTo(mx,my+17,mx+18,my-4)},6);
  if(o.big)sh(hc,()=>{g.moveTo(mx,my-15);g.bezierCurveTo(mx+12,my-22,mx+32,my-14,mx+34,my-2);g.quadraticCurveTo(mx+14,my-4,mx,my-8);g.quadraticCurveTo(mx-14,my-4,mx-34,my-2);g.bezierCurveTo(mx-32,my-14,mx-12,my-22,mx,my-15)},4);
  if(o.lentes){for(const q of[-1,1])sh('rgba(190,230,255,.35)',()=>ci(q*29+lx,2+ly,22),5);sh(null,()=>pl(-7+lx,ly,7+lx,ly),5)}}
 const cap=(b)=>()=>{g.moveTo(-82,b);g.bezierCurveTo(-92,-70,-40,-98,0,-96);g.bezierCurveTo(44,-98,92,-70,82,b);g.bezierCurveTo(70,-34+lx*.4,40,-46,8+lx,-48);g.bezierCurveTo(-24+lx,-44,-60,-40,-82,b);g.closePath()};
 if(back){if(hair!=='calvo')sh(hc,()=>{ci(0,-10,83,76)});if(hair==='cola'){const m=sn(t*3)*10;sh(hc,()=>{g.moveTo(-22,-34);g.bezierCurveTo(-44,40,-30+m,90,m,118);g.bezierCurveTo(30+m,90,44,40,22,-34);g.closePath()});sh('#ff4d8d',()=>rr(-22,-44,44,18,8),5)}}
 if(hair==='rulos'){const p=[[-70,-34,25],[-54,-62,28],[-22,-80,31],[14,-84,31],[46,-68,29],[70,-38,24]];g.beginPath();for(const q of p){g.moveTo(q[0]+q[2],q[1]);g.arc(q[0],q[1],q[2],0,2*PI)}g.strokeStyle=INK;g.lineWidth=12;g.stroke();g.fillStyle=hc;g.fill();if(!back)sh(hc,()=>ci(-6+lx,-58,38,18),0);for(const q of p)sh(null,()=>g.arc(q[0],q[1],q[2]*.55,3.6,5.6),4,'rgba(255,220,180,.35)')}
 else if(!back&&hair!=='calvo'){sh(hc,cap(hair==='papa'?-14:4));if(hair==='cola')sh('#ff4d8d',()=>rr(48,-58,24,20,7),5);sh(null,()=>{g.moveTo(-50,-62);g.quadraticCurveTo(-20,-86,20,-82)},5,'rgba(255,255,255,.28)')}
 if(o.gorra){sh(o.gorra,()=>{g.moveTo(-80,-26);g.bezierCurveTo(-80,-104,80,-104,80,-26);g.closePath()});sh(o.gorra,()=>g.ellipse(34*flip+lx,-24,72,14,0,0,2*PI))}
 g.restore();if(o.front)br1();if(o.over)o.over(hL,hR);g.restore();
 pq.setTransform(1,0,0,1,0,0);pinta(pq,0,0,820,960,.6,.6);g=o0;
 g.save();g.translate(x,y-jump);g.scale(s*flip,s);g.shadowColor=o.glow||'rgba(30,10,40,.5)';g.shadowBlur=o.noglow?0:18;g.shadowOffsetY=o.noglow?0:9;g.drawImage(pc,-410/K,-900/K,820/K,960/K);g.restore()}
export const ROSA={col:'#e0427f',hair:'mono',hc:'#3a1f16',pan:'#3c3a66',piel:'#e8ae82',del:'#fff4e2',zap:'#fff'},CARMEN={col:'#2f7bc9',hair:'largo',hc:'#6a4a3a',pan:'#4a4a55',piel:'#f2c7a2',del:'#ffe27a',zap:'#7a4a2a',lentes:1},TEO={col:'#17a86b',hair:'rulos',hc:'#2a1a12',pan:'#34406e',piel:'#b87a52'},TIA={col:'#8e5cff',hair:'mono',hc:'#b9b3c2',pan:'#5a3a6a',piel:'#c98a60',lentes:1};
const HC=['#2a1a12','#6b3a1c','#15100e','#a8642c','#4a2a1c'],PI2=['#f2c7a2','#8a5638','#d9a07a','#b87a52','#6b4028'],CO=['#ff8a00','#17a8b8','#e5322d','#8e5cff','#2fae5a','#ffb300','#2563c9'];
export const gen=i=>({col:CO[i%7],hair:['papa','cola','rulos','largo','calvo','mono'][i%6],hc:HC[i%5],piel:PI2[(i*3)%5],pan:['#34406e','#4a3a33','#3a3a4a'][i%3]});
export function chispas(x,y,t,t0,{n=22,r=330,d=.9,cols=['#ffd23f','#fff','#ff8a00'],sz=11,gr=260}={}){const k=(t-t0)/d;if(k<=0||k>=1)return;for(let i=0;i<n;i++){const a=i/n*2*PI+rnd(i)*.5,q=r*(.45+rnd(i+9)*.6)*(1-(1-k)**2.4),z=sz*(1-k)*(0.6+rnd(i+5));g.save();g.translate(x+Math.cos(a)*q,y+sn(a)*q+gr*k*k);g.rotate(a+k*6);g.fillStyle=cols[i%cols.length];g.beginPath();for(let j=0;j<8;j++){const R=j%2?z*.42:z*1.35;g.lineTo(Math.cos(j*PI/4)*R,sn(j*PI/4)*R)}g.fill();g.restore()}}
export function rayos(x,y,r,t,a=.35,c='255,255,255',n=14){g.save();g.translate(x,y);g.rotate(t*.25);g.fillStyle=(()=>{const q=g.createRadialGradient(0,0,r*.1,0,0,r);q.addColorStop(0,`rgba(${c},${a})`);q.addColorStop(1,`rgba(${c},0)`);return q})();g.beginPath();for(let i=0;i<n;i++){const u=i/n*2*PI;g.moveTo(0,0);g.lineTo(Math.cos(u)*r,sn(u)*r);g.lineTo(Math.cos(u+PI/n)*r,sn(u+PI/n)*r)}g.fill();g.restore()}
export function equis(x,y,t,t0,s=1){const k=pr(t,t0,.16),j=pr(t,t0+.12,.16);if(k<=0)return;g.save();g.translate(x,y);g.scale(s,s);g.globalAlpha*=.96;const tr=(x0,y0,x1,y1,q)=>{if(q<=0)return;for(const [w1,c] of[[70,'#fff'],[54,'#e0101b']])sh(null,()=>pl(x0,y0,lp(x0,x1,q),lp(y0,y1,q)),w1,c);for(let i=0;i<4;i++)sh(null,()=>pl(x0+i*9-14,y0+18-i*11,lp(x0,x1,q)+i*9-14,lp(y0,y1,q)+18-i*11),3,'rgba(120,0,10,.35)')};tr(-125,-125,125,125,k);tr(125,-125,-125,125,j);g.restore()}
export function flecha(x,y,s,r,c='#e5322d'){at(x,y,s,r,()=>sh(c,()=>poly(-70,-20,10,-20,10,-55,80,0,10,55,10,20,-70,20),7,'#fff'))}
