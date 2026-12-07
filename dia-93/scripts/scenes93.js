// Día 93 — "Las 10 carreras que pagan en dólares… y la número 1 es Sumiago"
const T_=(x,y,s,fs,col='#fff',anchor='middle',extra='')=>`<text x="${x}" y="${y}" text-anchor="${anchor}" font-family="Poppins" font-weight="700" font-size="${fs}" fill="${col}" ${extra}>${s}</text>`;
function grad(c1,c2,c3){return `<linearGradient id="bgg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${c1}"/><stop offset=".55" stop-color="${c2}"/><stop offset="1" stop-color="${c3||c2}"/></linearGradient><rect width="1080" height="1920" fill="url(#bgg)"/>`;}
const sunburst=(t,c1,c2,cx=540,cy=1000)=>{let s=`<rect width="1080" height="1920" fill="${c2}"/>`;const n=20;for(let i=0;i<n;i++){const a0=(i/n)*Math.PI*2+t*.2,a1=a0+Math.PI/n;s+=`<path d="M${cx} ${cy} L${cx+2400*Math.cos(a0)} ${cy+2400*Math.sin(a0)} L${cx+2400*Math.cos(a1)} ${cy+2400*Math.sin(a1)}Z" fill="${c1}"/>`;}return s;};
// iconos que flotan en el fondo según el tema de la escena
function floaters(t,kind,col,n=12){let s='';for(let i=0;i<n;i++){const x=(i*389+60)%1000+40,y=1500-((i*517+t*(26+i%4*9))%1500),r=(i*37)%360+t*20;let g='';
  if(kind==='shape') g=i%2?`<rect x="-26" y="-26" width="52" height="52" rx="12" fill="${col}"/>`:`<circle r="28" fill="${col}"/>`;
  else if(kind==='code') g=T_(0,14,['&lt;/&gt;','{ }','( )',';'][i%4],46,col);
  else if(kind==='bug') g=`<ellipse rx="20" ry="26" fill="${col}"/><path d="M-30 -10 L30 10 M-30 10 L30 -10 M-28 0 L28 0" stroke="${col}" stroke-width="5"/>`;
  else if(kind==='arrow') g=`<path d="M-30 0 L22 0 M8 -14 L24 0 L8 14" stroke="${col}" stroke-width="8" fill="none" stroke-linecap="round"/>`;
  else if(kind==='dot') g=`<circle r="${8+i%3*6}" fill="${col}"/>`;
  else if(kind==='lock') g=`<rect x="-22" y="-6" width="44" height="36" rx="8" fill="${col}"/><path d="M-13 -6 L-13 -18 Q0 -36 13 -18 L13 -6" stroke="${col}" stroke-width="7" fill="none"/>`;
  else if(kind==='net') g=`<circle r="10" fill="${col}"/><circle cx="40" cy="-20" r="8" fill="${col}"/><path d="M0 0 L40 -20" stroke="${col}" stroke-width="4"/>`;
  else if(kind==='app') g=`<rect x="-26" y="-26" width="52" height="52" rx="14" fill="${['#ef4444','#3b82f6','#f59e0b','#10b981'][i%4]}" opacity=".7"/>`;
  else if(kind==='db') g=`<ellipse rx="26" ry="9" fill="${col}"/><rect x="-26" y="0" width="52" height="34" fill="${col}"/><ellipse cy="34" rx="26" ry="9" fill="${col}"/>`;
  else if(kind==='bill') g=bill(0,0,.7,r);
  else if(kind==='star') g=`<path d="M0 -26 L7 -8 L26 -8 L11 4 L17 24 L0 12 L-17 24 L-11 4 L-26 -8 L-7 -8Z" fill="${col}"/>`;
  s+=`<g transform="translate(${x},${y}) rotate(${kind==='bill'?0:r})" opacity="${kind==='bill'?1:.45}">${g}</g>`;}return s;}
const bill=(x,y,s=1,rot=0)=>`<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})"><rect x="-80" y="-40" width="160" height="80" rx="10" fill="#22c55e" stroke="#15803d" stroke-width="5"/><circle r="24" fill="#bbf7d0"/>${T_(0,12,'$',34,'#15803d')}<text x="-62" y="-14" font-family="Poppins" font-weight="700" font-size="18" fill="#bbf7d0">100</text></g>`;
function rain(t,t0,n=26,dur=2.4,cx=540){if(t<t0||t>t0+dur)return '';let s='';const d=t-t0;for(let i=0;i<n;i++){const x=cx+((i*211)%1000-500)+Math.sin(d*3+i)*40,y=-120+d*(700+i%5*160)+(i*97)%300-300;s+=bill(x,y,.8,(i*47+d*120*(i%2?1:-1))%360);}return s;}
function burst(t,t0,cx,cy,n=14){const d=t-t0;if(d<0||d>1.4)return '';let s='';for(let i=0;i<n;i++){const a=i*2.39,v=380+i%4*90;s+=bill(cx+Math.cos(a)*v*d,cy+Math.sin(a)*v*d-200*d+700*d*d,.55,a*60+d*300);}return s;}

// ----- escritorio y laptop -----
const SX=120,SY=880,SW=840,SH=520;   // pantalla
function desk(oy=0){return `<g transform="translate(0,${oy})"><rect y="1500" width="1080" height="420" fill="#a0673a"/><rect y="1500" width="1080" height="26" fill="#c98a52"/>
 <g transform="translate(70,1500)"><rect x="-38" y="-70" width="76" height="70" rx="10" fill="#e07a3f"/><path d="M0 -70 Q-60 -170 -20 -230 Q0 -150 0 -70 Q10 -190 50 -220 Q40 -140 0 -70" fill="#22c55e"/></g>
 <g transform="translate(1010,1500)"><rect x="-38" y="-70" width="76" height="70" rx="10" fill="#e07a3f"/><path d="M0 -70 Q-50 -160 -30 -220 Q0 -140 0 -70 Q20 -200 60 -200 Q40 -130 0 -70" fill="#16a34a"/></g></g>`;}
function laptop(inner,title,oy=0,scr='#0f172a'){
  return `<g transform="translate(0,${oy})"><rect x="${SX-22}" y="${SY-22}" width="${SW+44}" height="${SH+44}" rx="26" fill="#27272a" stroke="#52525b" stroke-width="4"/>
  <svg x="${SX}" y="${SY}" width="${SW}" height="${SH}" viewBox="0 0 ${SW} ${SH}"><rect width="${SW}" height="${SH}" fill="${scr}"/><rect width="${SW}" height="40" fill="#1e293b"/>
  <circle cx="22" cy="20" r="7" fill="#ef4444"/><circle cx="44" cy="20" r="7" fill="#f59e0b"/><circle cx="66" cy="20" r="7" fill="#22c55e"/>${T_(SW/2,27,title,20,'#94a3b8')}${inner}</svg>
  <path d="M40 ${SY+SH+22} L1040 ${SY+SH+22} L1000 ${SY+SH+70} L80 ${SY+SH+70}Z" fill="#a1a1aa"/><rect x="460" y="${SY+SH+22}" width="160" height="12" rx="6" fill="#71717a"/></g>`;}
const rank=(n,t,t0)=>{const k=pop(t,t0,.4);return k>0?`<g transform="translate(150,780) scale(${k})">${T_(0,90,n,240,'#facc15','middle','stroke="#7c2d12" stroke-width="10" paint-order="stroke"')}</g>`:'';};
const pill=(s,t,t0,x=770,y=760)=>{const k=pop(t,t0,.4);return k>0?`<g transform="translate(${x},${y}) scale(${k})"><rect x="-230" y="-62" width="460" height="124" rx="62" fill="#16a34a" stroke="#fff" stroke-width="7"/>${T_(0,18,s,58)}</g>`:'';};

// contenido de cada pantalla (coordenadas dentro de la pantalla 840x520)
const SCR={
 dise:(t,t0)=>{const a=k=>eo(pp(t,t0+k*.35,.4));return `<rect x="60" y="70" width="${720*a(0)}" height="40" rx="8" fill="#334155"/>
   <rect x="60" y="130" width="720" height="${150*a(1)}" rx="16" fill="url(#hero)"/><linearGradient id="hero"><stop offset="0" stop-color="#ec4899"/><stop offset="1" stop-color="#8b5cf6"/></linearGradient>
   ${[0,1,2].map(j=>`<rect x="${60+j*250}" y="${310+(1-a(2+j*.4))*200}" width="220" height="110" rx="14" fill="${['#3b82f6','#f59e0b','#10b981'][j]}" opacity="${a(2+j*.4)}"/>`).join('')}
   <g opacity="${a(3.6)}"><rect x="600" y="440" width="180" height="56" rx="28" fill="#22c55e"/>${T_(690,478,'EMPEZAR',24)}</g>
   <path transform="translate(${lerp(300,690,eio(pp(t,t0+1.8,.8)))},${lerp(250,470,eio(pp(t,t0+1.8,.8)))})" d="M0 0 L0 34 L9 26 L16 40 L22 37 L15 24 L27 24Z" fill="#fff" stroke="#111" stroke-width="2"/>`;},
 code:(t,t0)=>{const L=['function pedido(cliente) {','  const total = calcular(cliente);','  if (total > 0) {','    cobrar("USD", total);','    enviar(cliente, "listo");','  }','}'];
   const n=Math.floor(clamp((t-t0)/3.2)*L.join('').length);let c=0,s='';L.forEach((l,i)=>{const v=l.slice(0,Math.max(0,n-c));c+=l.length;s+=`<text x="40" y="${100+i*48}" font-family="monospace" font-size="30" fill="${i%2?'#93c5fd':'#f0abfc'}" xml:space="preserve">${v.replace(/</g,'&lt;')}</text>`;});
   const k=pop(t,t0+3.4,.4);return s+(k>0?`<g transform="translate(680,470) scale(${k})"><rect x="-110" y="-30" width="220" height="60" rx="30" fill="#22c55e"/>${T_(0,10,'✓ funciona',26)}</g>`:'');},
 test:(t,t0)=>['inicio de sesión','pago con tarjeta','carrito','búsqueda','perfil','notificaciones'].map((s,i)=>{const ok=pp(t,t0+.9+i*.45,.3);const y=70+i*72;
   return `<rect x="40" y="${y}" width="760" height="58" rx="12" fill="#1e293b"/>${T_(64,y+38,s,26,'#e2e8f0','start')}`+(ok>0?`<g transform="translate(760,${y+29}) scale(${back(ok)})"><circle r="20" fill="#22c55e"/><path d="M-9 0 L-2 8 L10 -8" stroke="#fff" stroke-width="5" fill="none"/></g>`:`<g transform="translate(${560+Math.sin(t*6+i)*30},${y+29})"><ellipse rx="12" ry="15" fill="#ef4444"/><path d="M-18 -6 L18 6 M-18 6 L18 -6" stroke="#ef4444" stroke-width="3"/></g>`);}).join(''),
 flow:(t,t0)=>{const N=[[110,140,'EMPRESA','#3b82f6'],[330,140,'NECESITA','#f59e0b'],[330,300,'PEDIDOS','#8b5cf6'],[560,300,'SISTEMA','#10b981'],[330,440,'CLIENTES','#8b5cf6']];
   const E=[[0,1],[1,2],[2,3],[2,4]];let s='';E.forEach(([a,b],i)=>{const q=eo(pp(t,t0+.6+i*.45,.4));const A=N[a],B=N[b];s+=`<line x1="${A[0]}" y1="${A[1]}" x2="${lerp(A[0],B[0],q)}" y2="${lerp(A[1],B[1],q)}" stroke="#e2e8f0" stroke-width="5"/>`;});
   N.forEach(([x,y,l,c],i)=>{const k=pop(t,t0+.3+i*.45,.35);if(k>0)s+=`<g transform="translate(${x},${y}) scale(${k})"><rect x="-90" y="-30" width="180" height="60" rx="14" fill="${c}"/>${T_(0,10,l,24)}</g>`;});return s;},
 data:(t,t0)=>{let s='';const n=Math.floor(clamp((t-t0)/2)*120);for(let i=0;i<n;i++){const x=40+(i*67)%760,y=470-((x-40)/760)*330+((i*53)%120-60);s+=`<circle cx="${x}" cy="${y}" r="5" fill="${['#a78bfa','#f0abfc','#facc15'][i%3]}"/>`;}
   const q=eo(pp(t,t0+2.2,.9));return s+`<line x1="40" y1="470" x2="${lerp(40,800,q)}" y2="${lerp(470,140,q)}" stroke="#22c55e" stroke-width="8" stroke-linecap="round"/>`;},
 cyber:(t,t0)=>{const k=pop(t,t0+.3,.5),d=pp(t,t0+1.6,.4);let s=`<g transform="translate(420,270) scale(${k})"><path d="M0 -150 L120 -100 L120 10 Q120 110 0 160 Q-120 110 -120 10 L-120 -100Z" fill="#dc2626"/><rect x="-45" y="-20" width="90" height="70" rx="12" fill="#fff"/><path d="M-26 -20 L-26 -45 Q0 -85 26 -45 L26 -20" stroke="#fff" stroke-width="14" fill="none"/></g>`;
   const hx=lerp(-60,200,eo(pp(t,t0+.9,.6)))-d*60;s+=`<g transform="translate(${hx},280)"><circle r="40" fill="#111"/><rect x="-30" y="-10" width="60" height="14" rx="7" fill="#22c55e"/></g>`;
   if(d>0)s+=`<g transform="translate(420,470) scale(${back(d)})"><rect x="-170" y="-28" width="340" height="56" rx="28" fill="#dc2626"/>${T_(0,10,'ACCESO DENEGADO',26)}</g>`;return s;},
 net:(t,t0)=>{const C=[420,270];const P=[...Array(8)].map((_,i)=>[420+Math.cos(i*Math.PI/4)*290,270+Math.sin(i*Math.PI/4)*190]);let s='';
   P.forEach((p,i)=>{const q=eo(pp(t,t0+.5+i*.2,.35));s+=`<line x1="${C[0]}" y1="${C[1]}" x2="${lerp(C[0],p[0],q)}" y2="${lerp(C[1],p[1],q)}" stroke="#67e8f9" stroke-width="4"/>`;const q2=eo(pp(t,t0+2.3+i*.12,.3));const n=P[(i+1)%8];s+=`<line x1="${p[0]}" y1="${p[1]}" x2="${lerp(p[0],n[0],q2)}" y2="${lerp(p[1],n[1],q2)}" stroke="#22d3ee" stroke-width="3" opacity=".7"/>`;});
   P.forEach((p,i)=>{const k=pop(t,t0+.7+i*.2,.3);if(k>0)s+=`<circle cx="${p[0]}" cy="${p[1]}" r="${20*k}" fill="#3b82f6" stroke="#fff" stroke-width="4"/>`;});return s+`<circle cx="${C[0]}" cy="${C[1]}" r="${30*pop(t,t0+.2)}" fill="#facc15" stroke="#fff" stroke-width="5"/>`;},
 app:(t,t0)=>{let s=`<rect x="330" y="${60+(1-eo(pp(t,t0+.2,.5)))*500}" width="180" height="420" rx="30" fill="#e2e8f0"/>`;['#3b82f6','#10b981','#f59e0b'].forEach((c,i)=>{const k=eo(pp(t,t0+.8+i*.35,.35));s+=`<rect x="355" y="${110+i*120-(1-k)*60}" width="130" height="100" rx="16" fill="${c}" opacity="${k}"/>`;});
   [[150,150],[690,150],[120,330],[720,330],[200,460],[640,460]].forEach(([x,y],i)=>{const k=pop(t,t0+2+i*.18,.3);if(k>0)s+=`<rect x="${x-32*k}" y="${y-32*k}" width="${64*k}" height="${64*k}" rx="16" fill="${['#ef4444','#3b82f6','#f59e0b','#10b981','#a855f7','#ec4899'][i]}"/>`;});return s;},
 db:(t,t0)=>{let s='';[0,1,2].forEach(i=>{const q=eo(pp(t,t0+.3+i*.45,.45));const y=lerp(-120,380-i*95,q);const c=['#8b5cf6','#22c55e','#3b82f6'][i];
   s+=`<g transform="translate(420,${y})"><ellipse rx="150" ry="36" fill="${c}"/><rect x="-150" y="0" width="300" height="70" fill="${c}"/><ellipse cy="70" rx="150" ry="36" fill="${c}"/><ellipse rx="150" ry="36" fill="#ffffff40"/></g>`;});
   const k=pop(t,t0+2,.4);if(k>0)s+=`<g transform="translate(420,290) scale(${k})"><rect x="-55" y="-10" width="110" height="90" rx="16" fill="#facc15" stroke="#a16207" stroke-width="5"/><path d="M-32 -10 L-32 -40 Q0 -90 32 -40 L32 -10" stroke="#facc15" stroke-width="16" fill="none"/></g>`;return s;},
};
const PROF=[ // índice de línea, número, nombre, monto, pantalla, archivo, fondo, iconos
 [2,'10','Diseñador web y apps','$2.450/mes','dise','pagina.fig',['#fdf2f8','#f9a8d4','#c084fc'],'shape','#ffffff','p10','a10'],
 [3,'9','Programador','$2.475/mes','code','pedidos.js',['#f0fdfa','#5eead4','#0d9488'],'code','#ffffff','p9','a9'],
 [4,'8','Probador de software','$2.550/mes','test','pruebas.test',['#fefce8','#fde047','#f59e0b'],'bug','#b45309','p8','a8'],
 [5,'7','Analista de sistemas','$2.600/mes','flow','flujo.diagram',['#f0f9ff','#7dd3fc','#0284c7'],'arrow','#ffffff','p7','a7'],
 [6,'6','Científico de datos','$2.800/mes','data','datos.csv',['#f5f3ff','#c4b5fd','#7c3aed'],'dot','#ffffff','p6','a6'],
 [7,'5','Analista de ciberseguridad','$3.125/mes','cyber','red-segura.sys',['#fff7ed','#fdba74','#ea580c'],'lock','#ffffff','p5','a5'],
 [8,'4','Arquitecto de redes','$3.250/mes','net','red-empresa.net',['#ecfeff','#67e8f9','#0891b2'],'net','#ffffff','p4','a4'],
 [9,'3','Desarrollador de software','$3.325/mes','app','mi-app.xcode',['#f7fee7','#bef264','#65a30d'],'app','#ffffff','p3','a3'],
 [10,'2','Arquitecto de bases de datos','$3.400/mes','db','base-de-datos.sql',['#eef2ff','#a5b4fc','#4f46e5'],'db','#ffffff','p2','a2'],
];
const AMT={a10:'2450',a9:'2475',a8:'2550',a7:'2600',a6:'2800',a5:'3125',a4:'3250',a3:'3325',a2:'3400'};
const PW={p10:['diseñador',1],p9:['programador',1],p8:['probador',1],p7:['analista',1],p6:['científico',1],p5:['ciberseguridad',1],p4:['arquitecto',1],p3:['desarrollador',1],p2:['arquitecto',2]};

function atLast(w){let r=null;for(const x of WORDS){if(x.w.toLowerCase().replace(/[^a-záéíóúñü0-9]/g,'')===w)r=x.t0;}return r;}
function buildScenes(){
const P=TIM.segs.map(s=>s.start), END=TIM.total+.5;
// 0 — la cámara sigue un billete desde el cielo hasta la laptop
scene(0,P[1],(t)=>{
  const q=eio(pp(t,.2,2.2)), off=lerp(1300,0,q);
  const by=lerp(420,SY+SH/2,eio(pp(t,.2,2.6))), bs=lerp(1.8,.3,eio(pp(t,1.8,1)));
  const inner=pp(t,2.4,.3)>0?`<g transform="translate(${SW/2},${SH/2+20}) scale(${pop(t,2.4,.4)})"><circle r="150" fill="#22c55e" opacity=".25"/>${T_(0,90,'$',260,'#4ade80')}</g>`:'';
  return grad('#ecfdf5','#86efac','#16a34a')+floaters(t,'bill','#fff',10)+`<g transform="translate(0,${off})">${desk()}${laptop(inner,'dolares.app')}</g>`+(t<3.0?bill(540+Math.sin(t*3)*60,by,bs,Math.sin(t*4)*25):'')+
    chip(540,620,'¿Ganar en dólares desde casa?',{p:pp(t,at('dólares')-.2,.5),bg:'#111',fg:'#fff',fs:46,w:740});
});
// 1 — la hoja de las 10 mejor pagadas, y la número 1 no es programar
scene(P[1],P[2],(t)=>{
  const t0=at('10'), tp=at('programar');let rows='';
  for(let i=10;i>=2;i--){const k=eo(pp(t,t0+(10-i)*.16,.35));const y=60+(i-1)*48;rows+=`${T_(36,y+30,i,24,'#94a3b8')}<rect x="80" y="${y+8}" width="${(720-(10-i)*42)*k}" height="28" rx="10" fill="${['#ef4444','#f97316','#f59e0b','#84cc16','#10b981','#06b6d4','#3b82f6','#8b5cf6','#ec4899'][i-2]}"/>`;}
  rows+=`<rect x="80" y="56" width="720" height="40" rx="10" fill="#dc2626"/>${T_(440,86,'1  ?',30)}`;
  const x=pp(t,tp,.35);if(t>tp-.5)rows+=`<g transform="translate(420,300) scale(${pop(t,tp-.5,.4)})"><rect x="-140" y="-90" width="280" height="180" rx="24" fill="#1e293b"/>${T_(0,40,'&lt;/&gt;',110,'#38bdf8')}</g>`;
  if(x>0)rows+=`<path d="M${420-150} ${300-110} L${420-150+300*x} ${300-110+220*x} M${420+150} ${300-110} L${420+150-300*x} ${300-110+220*x}" stroke="#ef4444" stroke-width="26" stroke-linecap="round"/>`;
  return grad('#eff6ff','#93c5fd','#2563eb')+floaters(t,'star','#fff',10)+desk()+laptop(rows,'mejor-pagadas.xls')+chip(540,620,'Las 10 mejor pagadas',{p:pp(t,t0-.2,.5),bg:'#111',fg:'#fff',fs:50});
});
// 2..10 — cada profesión: el número cambia, la pantalla se transforma y el sueldo aparece justo cuando se dice
PROF.forEach(([li,num,name,amt,scr,file,cols,fk,fc,pk,ak])=>{
  scene(P[li],P[li+1],(t)=>{
    const tp=at(...PW[pk]), ta=at(AMT[ak]), l=t-P[li];
    const wipe=eo(pp(l,0,.35));
    const inner=SCR[scr](t,P[li]+.15)+(wipe<1?`<rect x="${SW*wipe}" y="40" width="${SW}" height="${SH}" fill="#0f172a"/>`:'');
    return grad(...cols)+floaters(t,fk,fc)+desk()+laptop(inner,file)+rank(num,t,P[li]+.05)+
      chip(620,620,name,{p:pp(t,tp-.15,.5),bg:'#111',fg:'#fff',fs:name.length>22?38:46})+pill(amt,t,ta-.1)+burst(t,ta,770,760);
  });
});
// 11 — número 1: Agente Independiente Sumiago
scene(P[11],P[12],(t)=>{
  const tu=at('uno',2), tg=at('agente'), ts=at('superan'), l=t-P[11];
  const red=eo(pp(t,tg-.2,.5));
  const inner=`<rect y="40" width="${SW}" height="${SH}" fill="#e10600" opacity="${red}"/>`+(red>.3?`<rect x="${SW/2-300*pop(t,tg,.5)}" y="${200-110*pop(t,tg,.5)}" width="${600*pop(t,tg,.5)}" height="${220*pop(t,tg,.5)}" rx="30" fill="#111"/><image href="data:image/png;base64,${LOGO}" x="${SW/2-280*pop(t,tg,.5)}" y="${200-93*pop(t,tg,.5)}" width="${560*pop(t,tg,.5)}" height="${187*pop(t,tg,.5)}"/>`+`<g opacity="${eo(pp(t,tg+.4,.4))}">${T_(SW/2,380,'AGENTE INDEPENDIENTE',40)}</g>`:'')+
    (red<1?T_(SW/2,300,'?',200,'#facc15',undefined,`opacity="${1-red}"`):'');
  const crown=pop(t,tu-.1,.4);
  const mk=pop(t,at('cualquier',1),.5);
  return sunburst(t,'#f97316','#e10600')+floaters(t,'star','#fde047',14)+desk()+laptop(inner,'sumiago.com')+
    (crown>0?`<g transform="translate(150,780) scale(${crown})"><path d="M-80 -120 L-80 -190 L-40 -150 L0 -210 L40 -150 L80 -190 L80 -120Z" fill="#facc15" stroke="#7c2d12" stroke-width="6"/>${T_(0,90,'1',240,'#facc15','middle','stroke="#7c2d12" stroke-width="10" paint-order="stroke"')}</g>`:'')+
    (mk>0?`<image href="data:image/png;base64,${MASC}" x="${720}" y="${1880-415*mk}" width="${380*mk}" height="${415*mk}"/>`:'')+
    chip(620,620,'Agente Independiente SUMIAGO',{p:pp(t,tg-.1,.5),bg:'#111',fg:'#fff',fs:40})+pill('SUPERA A TODAS',t,ts-.1,560,760)+burst(t,ts,560,760,20)+
    T_(400,1860,'Resultados según tu constancia y disciplina.',28,'#fff',undefined,`opacity="${eo(pp(t,ts,.5))}"`);
});
// 12 — las herramientas aparecen una a una cuando se nombran
const TOOLS=[['Tareas diarias','tareas','#16a34a'],['Mi Portada de negocios','portada','#e10600'],['Marketplace','marketplace','#2563eb'],['Anuncios clasificados','anuncios','#f59e0b'],['Radar de competencia','radar','#7c3aed'],['Analizador de videos','analizador','#0891b2'],['Videos virales','virales','#db2777']];
scene(P[12],P[13],(t)=>{
  let inner='';TOOLS.forEach(([n,w,c],i)=>{const k=pop(t,at(w)-.1,.35);if(k<=0)return;const x=i%2?620:220,y=90+Math.floor(i/2)*110;inner+=`<g transform="translate(${i===6?420:x},${y+30}) scale(${k})"><rect x="-190" y="-42" width="380" height="84" rx="20" fill="${c}"/>${T_(0,12,n,n.length>18?26:30)}</g>`;});
  const mas=pop(t,atLast('más'),.4);
  return sunburst(t,'#fb923c','#f97316')+floaters(t,'star','#fff',12)+desk()+laptop(inner,'sumiago.com/herramientas',0,'#fff7ed')+
    `<image href="data:image/png;base64,${MASC}" x="720" y="1480" width="380" height="415"/>`+chip(540,620,'Todas las herramientas',{p:pp(t,P[12]+.1,.5),bg:'#111',fg:'#fff',fs:46})+
    (mas>0?`<g transform="translate(540,760) scale(${mas})"><rect x="-120" y="-50" width="240" height="100" rx="50" fill="#facc15"/>${T_(0,18,'¡y más!',48,'#111')}</g>`:'');
});
// 13 — Ojo: sueldos de EE. UU.… en Sumiago, desde cualquier país
scene(P[13],P[14],(t)=>{
  const ts=at('superar'), tu=at('unidos');
  const b1=eo(pp(t,tu-.2,.6)), b2=eo(pp(t,at('sumiago',2)-.1,1.2));
  const inner=`<line x1="80" y1="460" x2="760" y2="460" stroke="#475569" stroke-width="4"/>
   <rect x="200" y="${460-260*b1}" width="160" height="${260*b1}" rx="12" fill="#3b82f6"/>${T_(280,500,'EE. UU.',26,'#e2e8f0')}
   <rect x="480" y="${460-380*b2}" width="160" height="${380*b2}" rx="12" fill="#e10600"/>${T_(560,500,'SUMIAGO',26,'#e2e8f0')}
   ${b2>.6?`<g transform="translate(560,${460-380*b2-40}) scale(${pop(t,ts-.1,.4)})"><circle r="34" fill="#22c55e"/><path d="M-14 6 L0 -12 L14 6" stroke="#fff" stroke-width="7" fill="none"/></g>`:''}`;
  const w=pop(t,P[13]+.05,.4);
  return `<rect width="1080" height="1920" fill="#facc15"/>`+[...Array(14)].map((_,i)=>`<path d="M${i*160-400+((t*40)%160)} 0 L${i*160-320+((t*40)%160)} 0 L${i*160+480+((t*40)%160)} 1920 L${i*160+400+((t*40)%160)} 1920Z" fill="#111" opacity=".08"/>`).join('')+desk()+laptop(inner,'sueldos.chart')+
    (w>0?`<g transform="translate(940,780) scale(${w})"><path d="M0 -90 L90 70 L-90 70Z" fill="#facc15" stroke="#111" stroke-width="10" stroke-linejoin="round"/>${T_(0,50,'!',90,'#111')}</g>`:'')+
    chip(420,620,'Desde cualquier país',{p:pp(t,at('cualquier',2)-.2,.5),bg:'#111',fg:'#fff',fs:46})+burst(t,ts,560,1000,16);
});
// 14 — la habilidad: tú eres el puente
scene(P[14],P[15],(t)=>{
  const th=at('habilidad'), ti=at('ingresos'), tpu=at('puente'), td=at('dentro');
  let planks='';for(let i=0;i<8;i++){const k=eo(pp(t,tpu-.2+i*.12,.25));planks+=`<rect x="${300+i*60}" y="${1280-(1-k)*300}" width="54" height="34" rx="6" fill="#a16207" opacity="${k}"/>`;}
  const hab=pop(t,th-.1,.4);
  return grad('#ecfeff','#a5f3fc','#86efac')+floaters(t,'star','#fff',10)+
    `<path d="M0 1300 L300 1300 L300 1920 L0 1920Z" fill="#65a30d"/><path d="M780 1300 L1080 1300 L1080 1920 L780 1920Z" fill="#65a30d"/><rect y="1600" width="1080" height="320" fill="#38bdf8" opacity=".7"/>`+planks+
    `<line x1="300" y1="1280" x2="780" y2="1280" stroke="#78350f" stroke-width="6" opacity="${eo(pp(t,tpu,.6))}"/>`+
    chip(160,1360,'OPORTUNIDAD',{bg:'#e10600',fg:'#fff',fs:34})+`<g transform="translate(150,1220)">${bill(0,0,1,-8)}</g>`+
    person(930,1300,.42,{t,outfit:'young',shirt:'#7c3aed',hair:'#3b2414',pose:'idle'})+chip(930,1360,'QUIEN LA BUSCA',{bg:'#111',fg:'#fff',fs:30})+
    `<image href="data:image/png;base64,${MASC}" x="${lerp(-300,410,eio(pp(t,tpu-.4,.8)))}" y="${1280-280}" width="260" height="284"/>`+
    (hab>0?`<g transform="translate(540,560) scale(${hab})"><circle r="110" fill="#facc15"/><path d="M15 -80 L-45 10 L5 10 L-15 80 L45 -10 L-5 -10Z" fill="#fff"/></g>`:'')+
    chip(540,730,'Una habilidad',{p:pp(t,th-.1,.5),bg:'#111',fg:'#fff',fs:50})+chip(540,840,'Ingresos extras sin dejar lo que haces',{p:pp(t,ti-.1,.6),bg:'#16a34a',fg:'#fff',fs:36})+
    chip(540,1500,'¡Ya estás dentro!',{p:pp(t,td-.2,.5),bg:'#e10600',fg:'#fff',fs:46});
});
// 15 — envíaselo a ese amigo + link en mi perfil
scene(P[15],END,(t)=>{
  const ta=at('amigo'), tl=at('link'), tpa=atLast('país');
  const fly=eio(pp(t,ta,.9));
  const lb=pop(t,tl-.2,.45), pul=1+.05*Math.sin(t*8)*(t>tl?1:0);
  return grad('#ef4444','#e10600','#7f1d1d')+floaters(t,'bill','#fff',8)+rain(t,tpa-.2,30,2.6)+
    person(230,1890,.6,{t,outfit:'young',shirt:'#2563eb',pose:'phone'})+person(860,1890,.6,{t,outfit:'young',shirt:'#f59e0b',hair:'#3b2414',pose:t>ta+.9?'up':'idle'})+
    (fly>0&&fly<1?`<g transform="translate(${lerp(330,760,fly)},${lerp(1420,1380,fly)-180*Math.sin(fly*Math.PI)}) rotate(-10)"><path d="M-50 0 L50 -34 L14 40Z" fill="#fff" stroke="#111" stroke-width="3"/></g>`:'')+
    chip(540,640,'Envíaselo a ese amigo',{p:pp(t,at('envíaselo')-.1,.5),bg:'#111',fg:'#fff',fs:50})+
    `<g transform="translate(540,880) scale(${pop(t,P[15]+.3,.4)})"><rect x="-330" y="-90" width="660" height="230" rx="40" fill="#111" opacity=".85"/><image href="data:image/png;base64,${LOGO}" x="-280" y="-70" width="560" height="187"/></g>`+
    (lb>0?`<g transform="translate(540,1220) scale(${lb*pul})"><rect x="-320" y="-70" width="640" height="140" rx="70" fill="#fff" stroke="#111" stroke-width="6"/>${T_(0,20,'🔗 Link en mi perfil',54,'#e10600')}</g>`:'');
});
}
