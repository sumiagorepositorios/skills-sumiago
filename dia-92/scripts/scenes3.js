// Día 92 — "El tercer video": escenas (estilo Día 91: fondo oscuro con brillo rojo, muñeco 2D)
const AND={outfit:'young',shirt:'#2563eb',hair:'#1b130e'};
const CAR={outfit:'young',shirt:'#16a34a',cap:'#111114',mus:true,skin:'#e0a77a',hair:'#3b2414'};
const COM=['#db2777','#7c3aed','#f59e0b','#0ea5e9','#e10600','#64748b','#14b8a6','#a3a3a3'];
const CARCOL=['#e10600','#2563eb','#e5e7eb','#18181b','#71717a','#f59e0b','#16a34a'];
const P_=(o,extra)=>Object.assign({},o,extra);
const txt=(x,y,s,fs,col='#fff',anchor='middle')=>`<text x="${x}" y="${y}" text-anchor="${anchor}" font-family="Poppins" font-weight="700" font-size="${fs}" fill="${col}">${s}</text>`;
function vcard(x,y,w,o={}){ // miniatura de video de Sumiago
  const h=w*1.6, k=o.x||0, g=o.glow||0;
  let s=`<g transform="translate(${x},${y})">`;
  if(g>0) s+=`<rect x="${-w*.6}" y="${-h*.58}" width="${w*1.2}" height="${h*1.16}" rx="${w*.2}" fill="${RED}" opacity="${.35*g}" filter="url(#blur)"/>`;
  s+=`<rect x="${-w/2}" y="${-h/2}" width="${w}" height="${h}" rx="${w*.1}" fill="${o.gray?'#52525b':RED}" stroke="#fff" stroke-width="${w*.03}"/>`;
  if(!o.gray) s+=`<rect x="${-w*.45}" y="${-h*.42}" width="${w*.9}" height="${w*.32}" rx="${w*.08}" fill="#111"/><image href="data:image/png;base64,${LOGO}" x="${-w*.42}" y="${-h*.4}" width="${w*.84}" height="${w*.28}"/>`;
  s+=`<circle cx="0" cy="${h*.08}" r="${w*.17}" fill="#fff"/><path d="M${-w*.06} ${h*.08-w*.09} L${-w*.06} ${h*.08+w*.09} L${w*.1} ${h*.08}Z" fill="${o.gray?'#52525b':RED}"/>`;
  if(k>0){const q=w*.36*back(k);s+=`<path d="M${-q} ${-q} L${q} ${q} M${q} ${-q} L${-q} ${q}" stroke="#111" stroke-width="${w*.1}" stroke-linecap="round"/>`;}
  return s+'</g>';
}
function phone(x,y,w,h,inner='',scr='#f4f4f5'){
  return `<g transform="translate(${x},${y})"><rect x="${-w/2}" y="${-h/2}" width="${w}" height="${h}" rx="${w*.12}" fill="#0a0a0c" stroke="#3f3f46" stroke-width="${w*.02}"/>
  <rect x="${-w/2+w*.05}" y="${-h/2+h*.05}" width="${w*.9}" height="${h*.9}" rx="${w*.07}" fill="${scr}"/>${inner}</g>`;
}
function carSVG(x,y,s,col){
  return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-100" y="-20" width="200" height="56" rx="20" fill="${col}" stroke="#00000030" stroke-width="3"/>
  <path d="M-62 -20 L-38 -64 L40 -64 L68 -20Z" fill="${col}"/><path d="M-52 -24 L-34 -58 L-4 -58 L-4 -24Z" fill="#bfe3fb"/><path d="M4 -24 L4 -58 L36 -58 L58 -24Z" fill="#bfe3fb"/>
  <circle cx="-56" cy="36" r="24" fill="#111"/><circle cx="56" cy="36" r="24" fill="#111"/><circle cx="-56" cy="36" r="10" fill="#a1a1aa"/><circle cx="56" cy="36" r="10" fill="#a1a1aa"/></g>`;
}
function mcard(x,y,s,j,sold=0,rot=0){
  let r=`<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})"><rect x="-90" y="-95" width="180" height="190" rx="18" fill="#fff" stroke="#e4e4e7" stroke-width="4"/>
  <rect x="-80" y="-85" width="160" height="100" rx="12" fill="#f4f4f5"/>${carSVG(0,-35,.7,CARCOL[j%CARCOL.length])}
  <rect x="-74" y="34" width="96" height="14" rx="7" fill="#3f3f46"/><rect x="-74" y="60" width="60" height="12" rx="6" fill="#a1a1aa"/>`;
  if(sold>0){const k=lerp(2.2,1,eo(pp(sold,0,.5))),a=clamp(sold/.2);r+=`<g transform="rotate(-14) scale(${k})" opacity="${a}"><rect x="-86" y="-30" width="172" height="60" rx="10" fill="none" stroke="#16a34a" stroke-width="8"/>${txt(0,14,'VENDIDO',38,'#16a34a')}</g>`;}
  return r+'</g>';
}
const coin=(x,y,r=30,sx=1)=>`<g transform="translate(${x},${y}) scale(${Math.max(.15,Math.abs(sx))},1)"><circle r="${r}" fill="#facc15" stroke="#ca8a04" stroke-width="${r*.18}"/>${Math.abs(sx)>.4?txt(0,r*.4,'$',r*1.15,'#a16207'):''}</g>`;
function social(x,y,s,k){
  const c=['#e10600','#db2777','#18181b','#16a34a','#2563eb'][k%5];let g='';
  if(k%5===0) g=`<path d="M-14 -20 L-14 20 L20 0Z" fill="#fff"/>`;
  else if(k%5===1) g=`<rect x="-24" y="-24" width="48" height="48" rx="14" fill="none" stroke="#fff" stroke-width="7"/><circle r="11" fill="none" stroke="#fff" stroke-width="7"/>`;
  else if(k%5===2) g=`<path d="M4 -26 L4 14" stroke="#fff" stroke-width="8"/><circle cx="-8" cy="16" r="12" fill="#fff"/><path d="M4 -26 Q20 -20 26 -6" stroke="#fff" stroke-width="7" fill="none"/>`;
  else if(k%5===3) g=`<ellipse cx="0" cy="-2" rx="26" ry="22" fill="#fff"/><path d="M-18 12 L-26 30 L-4 18Z" fill="#fff"/>`;
  else g=`<circle cx="-18" r="7" fill="#fff"/><circle r="7" fill="#fff"/><circle cx="18" r="7" fill="#fff"/>`;
  return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-45" y="-45" width="90" height="90" rx="24" fill="${c}"/>${g}</g>`;
}
const check=(x,y,r,k=1)=>`<g transform="translate(${x},${y}) scale(${k})"><circle r="${r}" fill="#16a34a" stroke="#fff" stroke-width="${r*.12}"/><path d="M${-r*.45} 0 L${-r*.1} ${r*.38} L${r*.5} ${-r*.38}" stroke="#fff" stroke-width="${r*.24}" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>`;
function stamp(x,y,s,p,col=RED,fs=86,rot=-10){
  if(p<=0)return '';const k=lerp(2.4,1,eo(pp(p,0,.5))),a=clamp(p/.2);const w=s.length*fs*.62+70;
  return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${k})" opacity="${a}"><rect x="${-w/2}" y="${-fs*.75}" width="${w}" height="${fs*1.5}" rx="18" fill="none" stroke="${col}" stroke-width="12"/>${txt(0,fs*.35,s,fs,col)}</g>`;
}
const moon=(t)=>`<circle cx="900" cy="560" r="60" fill="#f5f0d8"/><circle cx="878" cy="545" r="56" fill="${DARK}"/>${[[760,600],[820,470],[980,650],[700,520]].map(([x,y],i)=>`<circle cx="${x}" cy="${y}" r="4" fill="#fff" opacity="${.5+.5*Math.sin(t*3+i)}"/>`).join('')}`;
function talking(t,line){let on=0;for(const w of WORDS){if(w.p===line&&t>=w.t0&&t<=w.t1)on=1;}return on?(.5+.5*Math.abs(Math.sin(t*19))):0;}


// ===== fondos de colores: cada escena con su ambiente =====
function grad(c1,c2,c3){return `<linearGradient id="bgg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${c1}"/><stop offset=".6" stop-color="${c2}"/><stop offset="1" stop-color="${c3||c2}"/></linearGradient><rect width="1080" height="1920" fill="url(#bgg)"/>`;}
function glowC(cx,cy,r,c,o=.35){return `<radialGradient id="gc${cx}${cy}" cx="${cx/1080}" cy="${cy/1920}" r="${r/1080}" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="${c}" stop-opacity="${o}"/><stop offset="1" stop-color="${c}" stop-opacity="0"/></radialGradient><rect width="1080" height="1920" fill="url(#gc${cx}${cy})"/>`;}
const clouds=(t,o=.9,y0=420)=>[0,1,2,3].map(i=>{const x=((i*330+t*(14+i*5))%1500)-200,y=y0+(i%2)*170;return `<g opacity="${o}" transform="translate(${x},${y})"><ellipse rx="110" ry="46" fill="#fff"/><ellipse cx="-60" cy="12" rx="70" ry="36" fill="#fff"/><ellipse cx="62" cy="10" rx="80" ry="38" fill="#fff"/></g>`;}).join('');
const stars=(t,n=40)=>{let s='';for(let i=0;i<n;i++){const x=(i*277)%1080,y=(i*491)%1300+200;s+=`<circle cx="${x}" cy="${y}" r="${2+i%3}" fill="#fff" opacity="${.35+.35*Math.sin(t*2+i)}"/>`;}return s;};
const city=(c='#1e1b4b')=>{let s='';for(let i=0;i<12;i++){const h=180+(i*73)%260,x=i*95-10;s+=`<rect x="${x}" y="${1920-h}" width="88" height="${h}" fill="${c}"/>`;for(let r=0;r<Math.floor(h/60);r++)s+=`<rect x="${x+18}" y="${1920-h+20+r*60}" width="14" height="20" fill="#fde68a" opacity="${(i+r)%3?.9:.15}"/><rect x="${x+54}" y="${1920-h+20+r*60}" width="14" height="20" fill="#fde68a" opacity="${(i*r)%4?.15:.9}"/>`;}return s;};
const floaty=(t,cols,n=22)=>{let s='';for(let i=0;i<n;i++){const x=(i*397)%1080,y=1920-((i*733+t*(30+i%5*12))%2100);s+=`<circle cx="${x}" cy="${y}" r="${6+i%4*4}" fill="${cols[i%cols.length]}" opacity=".35"/>`;}return s;};
const sunburst=(t,c1,c2,cx=540,cy=1050)=>{let s=`<rect width="1080" height="1920" fill="${c2}"/>`;const n=20;for(let i=0;i<n;i++){const a0=(i/n)*Math.PI*2+t*.2,a1=a0+Math.PI/n;s+=`<path d="M${cx} ${cy} L${cx+2400*Math.cos(a0)} ${cy+2400*Math.sin(a0)} L${cx+2400*Math.cos(a1)} ${cy+2400*Math.sin(a1)}Z" fill="${c1}"/>`;}return s;};
function BG(i,t){
  switch(i){
   case 0: return grad('#fde2c8','#f6b98b','#c97b54')+glowC(540,1100,700,'#fff7ed',.5)+`<rect y="1680" width="1080" height="240" fill="#8b5a3c"/><rect x="640" y="440" width="330" height="300" rx="14" fill="#fff7ed" opacity=".55"/>`+floaty(t,['#fff','#fed7aa']);           // cuarto de la casa al atardecer
   case 1: return grad('#0b1e4f','#1e3a8a','#312e81')+stars(t)+city('#14123a')+moon(t).replace(/fill="#0c0c0f"/g,'fill="#0b1e4f"');           // noche en la ciudad
   case 2: return grad('#7c3aed','#a855f7','#ec4899')+glowC(540,1000,650,'#fde68a',.45)+floaty(t,['#fff','#fde68a','#f9a8d4']);       // momento de decisión
   case 3: return sunburst(t,'#fbbf24','#f97316')+glowC(540,1050,600,'#fff',.35);                                                   // ¡se gana por todos lados!
   case 4: return grad('#e0f2fe','#bae6fd','#a7f3d0')+clouds(t,.8,380)+`<rect y="1740" width="1080" height="180" fill="#6ee7b7"/>`;   // mañana productiva
   case 5: return grad('#7dd3fc','#bae6fd','#bbf7d0')+clouds(t,.9,360)+`<rect y="1720" width="1080" height="200" fill="#4ade80"/><rect y="1700" width="1080" height="26" fill="#22c55e"/>`; // calle de día
   case 6: return grad('#dcfce7','#bbf7d0','#86efac')+floaty(t,['#16a34a','#fff','#22c55e']);                                       // chat
   case 7: return grad('#ede9fe','#ddd6fe','#fbcfe8')+floaty(t,['#a78bfa','#f472b6','#fff']);                                       // comunidad
   case 8: return grad('#38bdf8','#7dd3fc','#fde68a')+clouds(t,.85,300)+`<rect y="1700" width="1080" height="220" fill="#52525b"/>`+[0,1,2,3,4,5,6,7,8].map(i=>`<path d="M${i*135} 150 l67 60 l67 -60" fill="${['#e10600','#facc15','#2563eb'][i%3]}"/>`).join('')+`<path d="M0 150 L1080 150" stroke="#78716c" stroke-width="5"/>`; // venta de carros
   case 9: return grad('#fb7185','#f472b6','#c084fc')+floaty(t,['#fff','#fde68a','#fecdd3'],30);                                   // se comparte por todas partes
   case 10: return sunburst(t,'#fde047','#facc15')+glowC(540,900,700,'#fff',.4)+floaty(t,['#e10600','#16a34a','#2563eb','#fff'],30); // celebración
   case 11: return grad('#fed7aa','#fdba74','#fb923c')+glowC(540,1000,600,'#fff7ed',.6)+floaty(t,['#fff']);                         // atardecer, reflexión
   case 12: return grad('#0f766e','#14b8a6','#2dd4bf')+glowC(540,940,600,'#fff',.35)+floaty(t,['#fff','#99f6e4']);                 // tu turno
   default: return grad('#e10600','#c00500','#7f1d1d')+glowC(540,900,700,'#fb923c',.45)+floaty(t,['#fff','#fecaca']);              // Sumiago
  }
}
function buildScenes(){
const P=TIM.segs.map(s=>s.start), END=TIM.total+.5;
// 0 El sueldo no alcanza
scene(0,P[1],(t)=>{
  const ta=at('arriendo'),tm=at('mes');const dr=eio(pp(t,ta,.9));
  const w=760, lvl=lerp(1,.07,dr), col=dr<.5?'#16a34a':RED;
  let coins='';for(let j=0;j<5;j++){const q=pp(t,ta+j*.12,.5);if(q>0&&q<1)coins+=coin(lerp(250+j*110,830,eio(q)),lerp(660,900,eio(q))-140*Math.sin(q*Math.PI),26);}
  const house=`<g transform="translate(830,930) scale(${pop(t,ta-.3)})"><path d="M-110 0 L0 -95 L110 0Z" fill="${RED}"/><rect x="-85" y="0" width="170" height="120" fill="#27272a"/><rect x="-22" y="45" width="44" height="75" fill="#facc15"/></g>`+chip(830,1110,'Arriendo',{p:pp(t,ta,.4),fs:38});
  let cal='';const kc=pop(t,tm-.2);if(kc>0){let cells='';for(let r=0;r<4;r++)for(let c=0;c<5;c++){const x=-110+c*50,y=-40+r*42;cells+=`<rect x="${x}" y="${y}" width="34" height="28" rx="5" fill="#e4e4e7"/>`;if(r===0&&c<3&&t>tm+c*.15)cells+=`<path d="M${x} ${y} L${x+34} ${y+28} M${x+34} ${y} L${x} ${y+28}" stroke="${RED}" stroke-width="6"/>`;}
    cal=`<g transform="translate(250,950) scale(${kc})"><rect x="-140" y="-120" width="280" height="270" rx="22" fill="#fff"/><rect x="-140" y="-120" width="280" height="60" rx="22" fill="${RED}"/>${cells}</g>`;}
  return BG(0,t)+`<g transform="translate(160,660)"><rect width="${w*eo(pp(t,.2,.5))}" height="80" rx="40" fill="#27272a"/><rect width="${Math.max(80,w*lvl)*eo(pp(t,.2,.5))}" height="80" rx="40" fill="${col}"/>${txt(380,56,'SUELDO',44,'#fff')}</g>`+coins+house+cal+
   person(540,1650,.95,P_(AND,{t,mood:'sad'}))+chip(540,1760,'El sueldo no alcanza',{p:pp(t,at('alcanzaba')-.1,.5),bg:RED,fg:'#fff',fs:50});
});
// 1 Una noche… el tercer video
scene(P[1],P[2],(t)=>{
  const l=t-P[1], tv=at('video'), tt=at('tercero'), ti=at('ignorado');
  const pos=eio(clamp((t-P[1]-.4)/(tv-P[1]-.4)))*3;
  let feed='';for(let j=0;j<5;j++){const y=(j-pos)*560;if(y>-700&&y<700)feed+=vcard(0,y,280,{gray:j!==3});}
  const ph=`<g transform="translate(540,${1050+(1-eo(pp(l,0,.5)))*1300})"><clipPath id="scr"><rect x="-207" y="-369" width="414" height="738" rx="30"/></clipPath>${phone(0,0,460,820)}<g clip-path="url(#scr)">${feed}</g></g>`;
  let three='';[[170,760],[170,1180],[910,960]].forEach(([x,y],j)=>{const p=pop(t,tt-.1+j*.2,.4);if(p>0)three+=`<g transform="translate(${x},${y}) scale(${p})">${vcard(0,0,150,{x:j<2?pp(t,ti-.3+j*.25,.3):0,glow:j===2?1:0})}${txt(0,150,['1.º','2.º','3.º'][j],44,j===2?'#facc15':'#e5e7eb')}</g>`;});
  return BG(1,t)+ph+three+person(860,1820,.55,P_(AND,{t,pose:'phone'}))+chip(540,1780,'El tercer video',{p:pp(t,tt-.1,.5),bg:RED,fg:'#fff',fs:54});
});
// 2 Mira de qué se trata… y se registró
scene(P[2],P[3],(t)=>{
  const l=t-P[2], tr=at('registró'), dur=P[3]-P[2];
  const press=clamp((t-tr)/.15), bc=press>.5?'#16a34a':RED, kb=pop(t,tr-.6,.35);
  const hy=lerp(260,30,eo(pp(t,tr-.45,.4)))+14*Math.sin(clamp((t-tr)/.2)*Math.PI);
  const inner=vcard(0,-140,260)+`<g transform="translate(0,270) scale(${kb})"><rect x="-180" y="-50" width="360" height="100" rx="50" fill="${bc}"/>${txt(0,16,press>.5?'¡REGISTRADO!':'REGISTRARME',42)}</g>`+
    (kb>0?`<g transform="translate(70,${270+hy})"><rect x="-26" y="0" width="52" height="110" rx="24" fill="#e8b48a" stroke="#111" stroke-width="5"/><rect x="-40" y="70" width="100" height="130" rx="34" fill="#e8b48a" stroke="#111" stroke-width="5"/></g>`:'');
  let conf='';if(t>tr)for(let j=0;j<28;j++){const d=t-tr,a=j*2.39,v=500+j*20;const x=540+Math.cos(a)*v*d,y=1320+Math.sin(a)*v*d-500*d+900*d*d;if(d<1.6)conf+=`<rect x="${x}" y="${y}" width="16" height="10" fill="${['#e10600','#facc15','#fff','#16a34a'][j%4]}" transform="rotate(${j*40+d*400} ${x} ${y})"/>`;}
  const m=eio(pp(l,dur-.35,.35)), r=[lerp(333,0,m),lerp(631,0,m),lerp(414,1080,m),lerp(738,1920,m)];
  return BG(2,t)+phone(540,1000,460,820,inner)+chip(540,560,'"Mira de qué se trata"',{p:pp(t,at('mira')-.15,.4),bg:'#facc15',fg:'#111',fs:50})+conf+
    (m>0?`<rect x="${r[0]}" y="${r[1]}" width="${r[2]}" height="${r[3]}" rx="${lerp(30,0,m)}" fill="${RED}"/>`:'');
});
// 3 Adentro: se gana por todos lados
scene(P[3],P[4],(t)=>{
  const tg=at('gente'), tga=at('gana'), ta=at('adentro');
  let wall='';const n=Math.floor(clamp((t-tg+.3)/1.4)*15);
  for(let j=0;j<n;j++){const c=j%5,r=Math.floor(j/5),x=140+c*200,y0=700+r*330;const q=eo(pp(t,tg-.3+j*.09,.4));const y=y0+(1-q)*600-(t-tg)*25;
    wall+=vcard(x,y,150)+person(x+45,y+150,.2,{t:t+j,outfit:'young',shirt:COM[j%8],hair:j%3?'#1b130e':'#6b4423'});}
  let cs='';[[60,560],[1020,560],[60,1860],[1020,1860]].forEach(([ox,oy],j)=>{const d=t-(tga+j*.15);if(d>0&&d<1.6)for(let k=0;k<10;k++){const vx=(540-ox)*(.5+((k*37)%10)/12),vy=(1100-oy)*(.5+((k*53)%10)/12)-300-((k*71)%5)*60;cs+=coin(ox+vx*d,oy+vy*d+700*d*d,30,Math.cos(t*8+k));}});
  const lg=pop(t,ta-.2)*(1-eo(pp(t,tg-.3,.3)));
  return BG(3,t)+(lg>0?`<image href="data:image/png;base64,${LOGO}" x="${540-380*lg}" y="${1000-127*lg}" width="${760*lg}" height="${253*lg}"/>`:'')+wall+cs+
    chip(540,1660,'Se gana por todos lados',{p:pp(t,tga-.15,.45),bg:'#111',fg:'#fff',fs:52});
});
// 4 Cuentas nuevas + tareas diarias + modo semiautomático
scene(P[4],P[5],(t)=>{
  const tc=at('cuentas'), tt=at('tareas'), tu=at('una'), ts=at('semiautomático');
  let acc='';for(let j=0;j<4;j++){const p=pop(t,tc-.1+j*.16,.35);if(p>0)acc+=`<g transform="translate(${165+j*250},640) scale(${p})"><rect x="-105" y="-80" width="210" height="160" rx="26" fill="#fff" stroke="#e4e4e7" stroke-width="4"/>${social(-40,-15,.75,j)}<circle cx="45" cy="-15" r="32" fill="#e4e4e7"/>${txt(0,55,'NUEVA',30,RED)}</g>`;}
  let list='';const kp=eo(pp(t,tt-.2,.4));if(kp>0){list=`<g transform="translate(90,780)"><rect width="580" height="${470*kp}" rx="28" fill="#fff" stroke="#111" stroke-width="5"/><rect width="580" height="84" rx="28" fill="${RED}"/>${txt(290,58,'TAREAS DIARIAS',44)}`;
    ['Sube un video','Comparte un artículo','Responde mensajes','Aprende algo nuevo'].forEach((s,j)=>{const y=115+j*88;if(y<470*kp-40){list+=`<rect x="30" y="${y}" width="58" height="58" rx="12" fill="none" stroke="#71717a" stroke-width="5"/>${txt(110,y+42,s,36,'#111','start')}`;const q=pop(t,tu-.2+j*.35,.3);if(q>0)list+=check(59,y+29,34,q);}});list+='</g>';}
  const sp=pop(t,ts-.4,.4), on=eo(pp(t,ts,.3));
  const sw=sp>0?`<g transform="translate(380,1400) scale(${sp})"><rect x="-320" y="-60" width="640" height="120" rx="60" fill="#111"/>${txt(-280,14,'MODO SEMIAUTOMÁTICO',34,'#fff','start')}<rect x="160" y="-36" width="130" height="72" rx="36" fill="${on>.5?'#16a34a':'#71717a'}"/><circle cx="${lerp(196,254,on)}" cy="0" r="28" fill="#fff"/></g>`:'';
  return BG(4,t)+acc+list+sw+person(880,1800,.75,P_(AND,{t,pose:'phone',mood:'happy'}))+chip(380,1560,'Una tarea cada día',{p:pp(t,tt-.15,.45),bg:RED,fg:'#fff',fs:48});
});
// 5 La cámara sigue el video hasta el teléfono de Carlos
scene(P[5],P[6],(t)=>{
  const tv=at('vende'), te=at('estado'), td=at('desesperado');
  const q=eio(clamp((t-P[5]-.2)/(tv-P[5]-.4))), lag=eio(clamp((t-P[5]-.1)/(tv-P[5]-.2)));
  const AX=300, EX=1500, CX=2700;
  const vx=lerp(AX+160,CX-150,q), vy=1060-260*Math.sin(q*Math.PI);
  let cam=clamp(lerp(AX+160,CX-150,lag)-540,0,CX+300-1080);
  const ring=eo(pp(t,te-.4,.4));
  let world=`<g transform="translate(${-cam},0)">`;
  for(let j=0;j<12;j++)world+=`<rect x="${j*340}" y="1760" width="200" height="12" rx="6" fill="#16a34a"/>`;
  world+=person(AX,1760,.7,P_(AND,{t,pose:'phone'}));
  world+=`<circle cx="${EX}" cy="1050" r="170" fill="none" stroke="${ring>.5?'#22c55e':'#52525b'}" stroke-width="18"/>`+chip(EX,1300,'ESTADO',{bg:'#22c55e',fg:'#fff',fs:44});
  world+=person(CX+150,1760,.7,P_(CAR,{t,pose:'phone',mood:t>td?'sad':'ok'}))+phone(CX-150,1060,230,420,q>=1?vcard(0,0,130):'');
  world+='</g>';
  let lot='';if(t>tv-.2){for(let j=0;j<3;j++){const p=eo(pp(t,tv-.2+j*.15,.4));const x=190+j*350,y=640-(1-p)*900;lot+=carSVG(x,y,1.2,CARCOL[j])+chip(x,y-120,'SE VENDE',{fs:30,bg:'#facc15',fg:'#111'});}}
  return BG(5,t)+world+(q<1?`<g transform="translate(${vx-cam},${vy})">${vcard(0,0,160,{glow:.7})}</g>`:'')+lot+
    stamp(400,1400,'0 VENTAS',t-td+.1)+chip(400,1660,'Carlos · carros usados',{p:pp(t,at('usados')-.3,.45),bg:'#111',fg:'#fff',fs:48});
});
// 6 Carlos escribe: "Parcero, ¿eso qué es?"
scene(P[6],P[7],(t)=>{
  const l=t-P[6], tp=at('parcero'), te=at('escribió');
  const vp=pop(l,.1,.4);
  let mk='';if(vp>0){mk=`<g transform="translate(0,-110) scale(${vp})"><rect x="-170" y="-220" width="340" height="440" rx="24" fill="#fff" stroke="${RED}" stroke-width="6"/>${txt(0,-176,'MARKETPLACE',36,RED)}`;for(let j=0;j<4;j++)mk+=mcard(-78+(j%2)*156,-60+Math.floor(j/2)*170,.78,j);mk+='</g>';}
  const typing=t>te-.3&&t<tp-.1?`<g transform="translate(120,300)"><rect x="-90" y="-36" width="180" height="72" rx="30" fill="#fff"/>${[0,1,2].map(j=>`<circle cx="${-52+j*52}" cy="${-10*Math.abs(Math.sin(t*7+j))}" r="12" fill="#71717a"/>`).join('')}</g>`:'';
  const kb=pop(t,tp-.15,.35);
  const bub=kb>0?`<g transform="translate(60,300) scale(${kb})"><rect x="-230" y="-44" width="460" height="88" rx="30" fill="#dcf8c6" stroke="#bbb" stroke-width="3"/>${txt(0,14,'Parcero, ¿eso qué es?',40,'#111')}</g>`:'';
  const inner=`<rect x="-270" y="-450" width="540" height="100" rx="30" fill="#075e54"/>${txt(0,-385,'Andrés',44)}`+mk+typing+bub;
  return BG(6,t)+phone(540,980,600,1000,inner,'#ece5dd')+person(880,1860,.6,P_(CAR,{t,pose:'phone',talk:t>tp-.1?talking(t,6):0}))+
    chip(540,1580,'Marketplace Sumiago',{p:pp(t,at('marketplace')-.2,.45),bg:RED,fg:'#fff',fs:50});
});
// 7 Dropshipping: la comunidad vende por ti
scene(P[7],P[8],(t)=>{
  const tcom=at('comunidad'), tc=at('comisión'), tel=at('eliges');
  let ring='';for(let j=0;j<6;j++){const a=j*Math.PI/3-Math.PI/2,x=540+Math.cos(a)*360,y=1060+Math.sin(a)*360;const q=pp(t,tcom-.2+j*.12,.35);if(q<=0)continue;
    const lq=eo(pp(t,tcom+j*.12,.35));ring+=`<line x1="540" y1="1060" x2="${lerp(540,x,lq)}" y2="${lerp(1060,y,lq)}" stroke="${RED}" stroke-width="7"/>`;
    ring+=`<g transform="translate(0,${(1-back(q))*60})">${person(x,y+110,.24,{t:t+j,outfit:'young',shirt:COM[j],hair:j%2?'#1b130e':'#6b4423'})}</g>`;if(t>tc+j*.1)ring+=coin(x+70,y-70,24,Math.cos(t*6+j));}
  const sp=eo(pp(t,tc-.2,.4));const v=t>tel-.3?lerp(.15,.55,eio(pp(t,tel-.3,.8))):.15;
  const sl=sp>0?`<g transform="translate(180,1600)"><rect y="-14" width="${720*sp}" height="28" rx="14" fill="#d4d4d8"/><rect y="-14" width="${720*v}" height="28" rx="14" fill="${RED}"/><circle cx="${720*v}" r="34" fill="#fff" stroke="${RED}" stroke-width="8"/>${txt(360,80,'COMISIÓN: TÚ LA ELIGES',44,'#111')}</g>`:'';
  return BG(7,t)+ring+mcard(540,1060,1.6*pop(t-P[7],.1,.4),0)+sl+chip(540,560,'DROPSHIPPING',{p:pp(t,at('dropshipping')-.15,.45),bg:RED,fg:'#fff',fs:64});
});
// 8 Membresía anual y 40 carros (la tarjeta se vuelve vitrina)
scene(P[8],P[9],(t)=>{
  const l=t-P[8], k=eio(pp(l,0,.5));
  const f0=at('registró',2)+.3, f1=at('cuarenta')+.3; const n=Math.round(eio(clamp((t-f0)/(f1-f0)))*40);
  const r=[lerp(396,60,k),lerp(900,560,k),lerp(288,960,k),lerp(320,1150,k)];
  let g=`<rect x="${r[0]}" y="${r[1]}" width="${r[2]}" height="${r[3]}" rx="30" fill="#18181b" stroke="#3f3f46" stroke-width="5"/>`;
  if(k<1)g+=mcard(540,1060,1.6*(1-k),0);
  for(let j=0;j<n;j++)g+=mcard(160+(j%5)*190,650+Math.floor(j/5)*135,.62,j+1);
  const chips=chip(300,1790,'REGISTRADO',{p:pp(t,at('registró',2)-.1,.35),bg:'#111',fg:'#fff',fs:40})+chip(760,1790,'MEMBRESÍA ANUAL',{p:pp(t,at('membresía')-.1,.35),bg:RED,fg:'#fff',fs:40});
  return BG(8,t)+g+chips+(n>0?chip(540,470,n+' CARROS',{p:pp(t,f0,.4),bg:RED,fg:'#fff',fs:72}):'');
});
// 9 La comunidad comparte los carros
scene(P[9],P[10],(t)=>{
  const tcp=at('compartirlos'), tpa=at('partes'), sc=lerp(1,.7,eio(pp(t-P[9],0,.6)));
  let g='';for(let j=0;j<10;j++){const a=j*Math.PI/5,x=540+Math.cos(a)*420,y=1120+Math.sin(a)*560;const q=pop(t,tcp-.4+j*.06,.4);if(q>0)g+=`<g transform="translate(0,0)">${person(x,y+90,.22*q,{t:t+j,outfit:'young',shirt:COM[j%8],hair:j%3?'#1b130e':'#6b4423'})}</g>`;
    if(t>tpa-.2){const d=((t-tpa)*1.5+j*.1)%1;g+=social(x+Math.cos(a)*160*d,y+Math.sin(a)*160*d-80,.5,j);}}
  for(let j=0;j<40;j++){const bx=540+(160+(j%5)*190-540)*sc,by=1060+(650+Math.floor(j/5)*135-1130)*sc;const q=eio(pp(t,tcp-.3+(j%10)*.08+Math.floor(j/10)*.25,.7));const a=j*2.4;
    g+=mcard(lerp(bx,540+Math.cos(a)*620,q),lerp(by,1120+Math.sin(a)*760,q),.62*sc*(1-.3*q),j+1);}
  return BG(9,t)+g+chip(540,560,'Los dropshipperos comparten',{p:pp(t,tcp-.3,.45),bg:'#111',fg:'#fff',fs:46});
});
// 10 +10 llamadas al día y 3 a 5 ventas por semana
scene(P[10],P[11],(t)=>{
  const l=t-P[10], k=eio(pp(l,0,.5)), td=at('diez'), ttr=at('tres'), tv=at('ventas');
  const n=t>td-.2?Math.round(lerp(0,10,eio(pp(t,td-.2,.8)))):0;
  const rp=lerp(.3,1,eio(pp(l,.2,.5))), a=Math.sin(t*40)*8;
  const ring=[0,1,2].map(j=>{const q=(t*1.5+j/3)%1,r=170+q*200;return `<path d="M${300+r*Math.cos(-.7)} ${880+r*Math.sin(-.7)} A${r} ${r} 0 0 1 ${300+r*Math.cos(.7)} ${880+r*Math.sin(.7)}" stroke="#22c55e" stroke-opacity="${1-q}" stroke-width="10" fill="none"/><path d="M${300-r*Math.cos(-.7)} ${880+r*Math.sin(-.7)} A${r} ${r} 0 0 0 ${300-r*Math.cos(.7)} ${880+r*Math.sin(.7)}" stroke="#22c55e" stroke-opacity="${1-q}" stroke-width="10" fill="none"/>`;}).join('');
  const ph=`<g transform="translate(300,880) rotate(${a}) scale(${rp})"><rect x="-160" y="-290" width="320" height="580" rx="44" fill="#0a0a0c"/><rect x="-140" y="-260" width="280" height="520" rx="30" fill="#065f46"/>${txt(0,-150,'LLAMADA',44)}${txt(0,-95,'ENTRANTE',44)}<circle cx="0" cy="150" r="64" fill="#22c55e"/></g>`;
  let sold='';for(let j=0;j<5;j++){const q=pp(t,ttr-.2+j*.22,.3);if(q>0)sold+=mcard(140+j*200,1450,.9*back(q),j,t-(ttr+j*.22));}
  return BG(10,t)+(k<1?mcard(lerp(540,300,k),lerp(1100,880,k),1.4*(1-k),1):'')+(k>.4?ring+ph:'')+
   (n>0?chip(760,640,'+'+n+' LLAMADAS',{p:pp(t,td-.2,.35),bg:'#111',fg:'#fff',fs:58})+chip(760,760,'AL DÍA',{p:pp(t,at('llamadas'),.35),bg:'#fff',fg:'#111',fs:46}):'')+
   person(800,1250,.42,P_(CAR,{t,pose:t>tv?'up':'idle',mood:'happy'}))+sold+chip(540,1680,'3 a 5 ventas por semana',{p:pp(t,tv-.2,.45),bg:'#111',fg:'#fff',fs:52});
});
// 11 Todo empezó con un video
scene(P[11],P[12],(t)=>{
  const l=t-P[11], k=eio(pp(l,0,.7)), tt=at('tarea');
  let g='';for(let j=0;j<8;j++){const a=j*.8;if(k<1)g+=mcard(lerp(540+Math.cos(a)*520,540,k),lerp(1000+Math.sin(a)*700,1000,k),.9*(1-k)+.01,j);}
  const w=lerp(200,460,k),h=lerp(380,820,k);
  const tp=pop(t,tt-.2,.35);
  return BG(11,t)+g+phone(540,1000,w,h,vcard(0,-40,w*.6,{glow:eo(pp(t,at('video')-.1,.3))}))+(tp>0?check(720,1300,60,tp):'')+
    chip(540,1520,'Tarea del día',{p:pp(t,tt-.2,.4),bg:'#16a34a',fg:'#fff',fs:54})+person(880,1880,.55,P_(AND,{t,mood:'happy'}))+
    chip(540,500,'Todo empezó con un video',{p:pp(t,at('empezó')-.2,.45),bg:'#111',fg:'#fff',fs:48});
});
// 12 ¿Lo vas a ignorar o vas a ser el próximo Andrés?
scene(P[12],P[13],(t)=>{
  const ti=at('ignorar'), tp=at('próximo');
  const b=(y,s,bg,p,pulse=1)=>p>0?`<g transform="translate(540,${y}) scale(${back(p)*pulse})"><rect x="${-(s.length*15+50)}" y="-62" width="${2*(s.length*15+50)}" height="124" rx="62" fill="${bg}"/>${txt(0,18,s,52)}</g>`:'';
  const pul=t>tp+.3?1+.05*Math.sin(t*9):1;
  let cur='';if(t>tp+.2){const q=eio(pp(t,tp+.2,.5)),x=lerp(900,700,q),y=lerp(1900,1660,q);cur=`<path d="M${x} ${y} l0 70 l18 -16 l14 30 l12 -6 l-14 -30 l24 0z" fill="#fff" stroke="#111" stroke-width="3"/>`;}
  return BG(12,t)+phone(540,940,440,760,vcard(0,-40,250,{glow:.6})+txt(0,300,'ESTE VIDEO',44,RED))+b(1460,'IGNORAR','#52525b',pp(t,ti-.3,.35))+b(1630,'SER EL PRÓXIMO ANDRÉS',RED,pp(t,tp-.3,.35),pul)+cur+
    chip(540,470,'Ahora mismo',{p:pp(t,at('viendo')-.6,.45),bg:'#fff',fg:'#111',fs:54});
});
// 13 Cierre Sumiago
scene(P[13],END,(t)=>{
  const l=t-P[13], tc=at('comenta'), tpf=at('perfil');const pulse=1+.05*Math.sin(t*7)*(t>tc?1:0);
  return BG(13,t)+`<rect x="${540-420*pop(l,.1)}" y="${640-20}" width="${840*pop(l,.1)}" height="${293*pop(l,.1)}" rx="40" fill="#111" opacity=".85"/><image href="data:image/png;base64,${LOGO}" x="${540-380*pop(l,.1)}" y="640" width="${760*pop(l,.1)}" height="${253*pop(l,.1)}"/>`+
   `<g transform="translate(540,1080) scale(${pop(l,.5)})">${txt(0,0,'¿Vas a ser el próximo?',54)}</g>`+
   `<g transform="translate(540,1300) scale(${pop(t,tc-.3)*pulse})"><rect x="-380" y="-90" width="760" height="180" rx="90" fill="#111" stroke="#fff" stroke-width="6"/>${txt(0,-8,'Comenta',42)}${txt(0,58,'SUMIAGO',76)}</g>`+
   `<g transform="translate(540,1520) scale(${pop(t,tpf-.2)})"><rect x="-300" y="-50" width="600" height="100" rx="50" fill="#fff"/>${txt(0,16,'🔗 Enlace en mi perfil',40,'#111')}</g>`+
   `<text x="540" y="1700" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="46" fill="#fff" opacity="${eo(pp(t,tc+.8,.5))}">sumiago.com</text>`;
});
}
