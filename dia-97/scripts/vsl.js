// VSL de la página principal de Sumiago (≈90 s): dolor → gancho → cierre → gancho → cierre → dolor → cierre total
const YO={outfit:'young',shirt:'#2563eb',hair:'#1b130e'};
const COM=['#db2777','#7c3aed','#f59e0b','#0ea5e9','#e10600','#64748b','#14b8a6','#16a34a'];
const P_=(o,e)=>Object.assign({},o,e);
const chk=(x,y,r,k=1)=>`<g transform="translate(${x},${y}) scale(${k})"><circle r="${r}" fill="#16a34a" stroke="#fff" stroke-width="${r*.12}"/><path d="M${-r*.45} 0 L${-r*.1} ${r*.38} L${r*.5} ${-r*.38}" stroke="#fff" stroke-width="${r*.24}" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>`;
const cruz=(x,y,r,k=1)=>`<g transform="translate(${x},${y}) scale(${k})"><circle r="${r}" fill="#dc2626" stroke="#fff" stroke-width="${r*.12}"/><path d="M${-r*.4} ${-r*.4} L${r*.4} ${r*.4} M${r*.4} ${-r*.4} L${-r*.4} ${r*.4}" stroke="#fff" stroke-width="${r*.24}" stroke-linecap="round"/></g>`;
function sello(x,y,s,p,col='#dc2626',fs=80,rot=-10){if(p<=0)return '';const k=lerp(2.4,1,eo(pp(p,0,.45))),a=clamp(p/.15),w=s.length*fs*.64+70;return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${k})" opacity="${a}"><rect x="${-w/2}" y="${-fs*.78}" width="${w}" height="${fs*1.5}" rx="16" fill="#fff" fill-opacity=".9" stroke="${col}" stroke-width="12"/>${T_(0,fs*.36,s,fs,col)}</g>`;}
const tit=(s,p,y=600,bg='#111',fg='#fff',fs=56)=>chip(540,y,s,{p,bg,fg,fs,w:s.length*fs*.6+80});
function tel(x,y,w,h,inner='',scr='#f4f4f5'){return `<g transform="translate(${x},${y})"><rect x="${-w/2}" y="${-h/2}" width="${w}" height="${h}" rx="${w*.12}" fill="#0a0a0c" stroke="#3f3f46" stroke-width="${w*.02}"/><rect x="${-w/2+w*.05}" y="${-h/2+h*.05}" width="${w*.9}" height="${h*.9}" rx="${w*.07}" fill="${scr}"/>${inner}</g>`;}
const tienda=(x,y,s)=>`<g transform="translate(${x},${y}) scale(${s})"><rect x="-150" y="-40" width="300" height="200" fill="#fff" stroke="#111" stroke-width="6"/>${[0,1,2,3,4,5].map(i=>`<path d="M${-160+i*53} -40 L${-160+(i+1)*53} -40 L${-160+(i+1)*53} -110 L${-160+i*53} -110Z" fill="${i%2?'#fff':'#e10600'}" stroke="#111" stroke-width="4"/>`).join('')}<rect x="-40" y="50" width="80" height="110" fill="#a16207" stroke="#111" stroke-width="5"/><rect x="-130" y="10" width="70" height="60" fill="#bae6fd" stroke="#111" stroke-width="4"/><rect x="60" y="10" width="70" height="60" fill="#bae6fd" stroke="#111" stroke-width="4"/></g>`;
function grafica(x,y,w,h,t,t0,baja=true){let pts=[];for(let i=0;i<=8;i++){const v=baja?(.25+.6*(1-i/8)+.08*Math.sin(i*2.1)):(.2+.7*(i/8)+.05*Math.sin(i*2.3));pts.push([x+i*w/8,y+h-v*h]);}
  const q=eio(pp(t,t0,1.4)),n=Math.max(1,Math.floor(q*8));let d=`M${pts[0][0]} ${pts[0][1]}`;for(let i=1;i<=n;i++)d+=` L${pts[i][0]} ${pts[i][1]}`;
  return `<rect x="${x-20}" y="${y-20}" width="${w+40}" height="${h+40}" rx="20" fill="#fff" stroke="#e4e4e7" stroke-width="4"/><path d="${d}" stroke="${baja?'#dc2626':'#16a34a'}" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>${n>=8?`<path d="M${pts[8][0]-30} ${pts[8][1]+(baja?-10:30)} L${pts[8][0]+10} ${pts[8][1]} L${pts[8][0]-10} ${pts[8][1]+(baja?-40:40)}" stroke="${baja?'#dc2626':'#16a34a'}" stroke-width="12" fill="none"/>`:''}`;}
function atLast(w){let r=null;for(const x of WORDS){if(x.w.toLowerCase().replace(/[^a-záéíóúñü0-9]/g,'')===w)r=x.t0;}return r;}
const gris=(c1,c2)=>grad(c1,c2,c2);

function buildScenes(){
const P=TIM.segs.map(s=>s.start), END=TIM.total+.5;
// 0 — DOLOR: algo en tu negocio no funciona: no cierras ventas
scene(0,P[1],(t)=>{const tv=at('ventas');
  return gris('#f4f4f5','#d4d4d8')+tienda(280,780,1.05)+`<g transform="translate(560,330) scale(.45)">${laptop(T_(420,320,'0 ventas',90,'#dc2626'),'mi-tienda-online')}</g>`+
   `<g transform="translate(0,0)">${grafica(170,1080,740,300,t,1.5,true)}</g>`+person(540,1880,.62,P_(YO,{t,mood:'sad'}))+
   T_(280,1010,'FÍSICO',44,'#111')+T_(800,1010,'VIRTUAL',44,'#111')+sello(540,1240,'NO CIERRA VENTAS',pp(t,tv-.1,.45),'#dc2626',62);});
// 1 — o buscas ganar algo extra
scene(P[1],P[2],(t)=>{const te=at('extra');
  return gris('#ecfdf5','#a7f3d0')+person(540,1700,.85,P_(YO,{t,pose:'phone'}))+
   `<g transform="translate(540,800) scale(${pop(t,P[1]+.2,.45)})"><circle r="170" fill="#fff" stroke="#16a34a" stroke-width="10"/>${T_(0,30,'+$',150,'#16a34a')}</g>`+tit('¿UN INGRESO EXTRA?',pp(t,te-.3,.45),1080,'#16a34a','#fff',58)+burst(t,te,540,800,12);});
// 2 — publicas y nadie te escribe; preguntan "¿precio?" y desaparecen
scene(P[2],P[3],(t)=>{const tn=at('nadie'),tp=at('precio'),td=at('desaparecen');
  let posts='';for(let j=0;j<3;j++){const k=pop(t,P[2]+.8+j*.55,.35);if(k>0)posts+=`<g transform="translate(0,${-260+j*190}) scale(${k})"><rect x="-210" y="-80" width="420" height="160" rx="18" fill="#fff" stroke="#e4e4e7" stroke-width="4"/><rect x="-190" y="-60" width="120" height="120" rx="12" fill="${['#fca5a5','#93c5fd','#fde68a'][j]}"/><rect x="-50" y="-40" width="220" height="16" rx="8" fill="#a1a1aa"/><rect x="-50" y="-5" width="160" height="16" rx="8" fill="#d4d4d8"/>${T_(110,52,'💬 0',30,'#71717a')}</g>`;}
  const pq=pop(t,tp-.15,.35), fade=1-pp(t,td,.5);
  return gris('#eef2ff','#c7d2fe')+tel(540,1080,520,980,posts)+(t>tn-.2?cruz(820,640,60,pop(t,tn-.2,.35)):'')+
   (pq>0?`<g opacity="${fade}" transform="translate(300,1500) scale(${pq})"><rect x="-150" y="-50" width="300" height="100" rx="34" fill="#dcf8c6" stroke="#a3a3a3" stroke-width="3"/>${T_(0,16,'¿precio?',46,'#111')}</g>`:'')+
   (t>td?T_(300,1620,'👻 visto',44,'#71717a','middle',`opacity="${eo(pp(t,td,.4))}"`):'')+tit('NADIE TE ESCRIBE',pp(t,tn-.2,.4),600,'#111','#fff',54);});
// 3 — anuncios que se comen tu plata; las cuentas no dan
scene(P[3],P[4],(t)=>{const ta=at('anuncios'),tc=at('cuentas');let b='';
  for(let i=0;i<10;i++){const q=((t-P[3])*.9+i*.1)%1;b+=`<g opacity="${1-q}">${bill(300+Math.sin(i*2)*80,700+q*520,.8,i*30+q*200)}</g>`;}
  const fire=[0,1,2].map(i=>`<path d="M${200+i*100} 1340 Q${180+i*100} ${1200-30*Math.sin(t*9+i)} ${250+i*100} ${1150-40*Math.sin(t*7+i)} Q${320+i*100} ${1230} ${300+i*100} 1340Z" fill="${['#f97316','#ef4444','#facc15'][i]}"/>`).join('');
  return gris('#fff7ed','#fed7aa')+b+fire+T_(300,1420,'ANUNCIOS',44,'#9a3412')+
   `<g transform="translate(790,1000) scale(${pop(t,tc-.4,.4)})"><rect x="-200" y="-230" width="400" height="460" rx="24" fill="#fff" stroke="#111" stroke-width="6"/><rect x="-200" y="-230" width="400" height="80" rx="24" fill="#dc2626"/>${T_(0,-175,'FIN DE MES',40,'#fff')}${T_(0,-40,'Ingresos',36,'#16a34a')}${T_(0,10,'Gastos',36,'#dc2626')}<line x1="-150" y1="50" x2="150" y2="50" stroke="#111" stroke-width="5"/>${T_(0,140,'−$',110,'#dc2626')}</g>`+
   tit('LAS CUENTAS NO DAN',pp(t,tc-.1,.4),1680,'#dc2626','#fff',54);});
// 4 — estás solo, gritando en una plaza llena de gente que no te mira
scene(P[4],P[5],(t)=>{const ts=at('solo,'),tp=at('plaza');let g='';
  for(let i=0;i<9;i++){const x=((i*170+t*(60+i%3*25))%1400)-160,y=1500+(i%3)*90;g+=person(x,y,.36,{t:t+i,outfit:'young',shirt:'#9ca3af',hair:'#52525b',pose:'phone'});}
  const yo=person(540,1450,.6,P_(YO,{t,pose:'up',mood:'sad'}));
  const meg=`<g transform="translate(640,960) rotate(-20)"><path d="M0 -30 L150 -90 L150 90 L0 30Z" fill="#e10600" stroke="#111" stroke-width="5"/><rect x="-40" y="-30" width="40" height="60" fill="#111"/></g>`;
  const ondas=[0,1,2].map(i=>{const q=(t*1.6+i/3)%1;return `<path d="M${830+q*120} ${850-q*60} q40 60 0 140" stroke="#111" stroke-width="8" fill="none" opacity="${1-q}"/>`;}).join('');
  return gris('#f4f4f5','#a1a1aa')+`<rect y="1560" width="1080" height="360" fill="#d4d4d8"/>`+g+yo+meg+ondas+tit('ESTÁS SOLO',pp(t,ts-.2,.4),600,'#111','#fff',58)+
   (t>at('malo')-.3?chk(250,720,60,pop(t,at('malo')-.3,.4))+T_(250,830,'Tu producto',34,'#111')+T_(250,870,'es bueno',34,'#111'):'');});
// 5 — GANCHO: imagina que fueran cien vendiendo lo tuyo
scene(P[5],P[6],(t)=>{const tc=at('cien');const n=t<tc-.4?1:Math.min(100,Math.round(1+99*eio(pp(t,tc-.4,1.1))));let g='';
  for(let i=0;i<n;i++){const c=i%10,r=Math.floor(i/10);g+=`<circle cx="${135+c*90}" cy="${700+r*100}" r="34" fill="${COM[i%8]}" stroke="#fff" stroke-width="4"/>`;}
  return sunburst(t,'#ffedd5','#fff7ed')+g+`<g transform="translate(540,1830)"><rect x="-250" y="-90" width="500" height="160" rx="30" fill="#111"/>${T_(0,30,n+(n>1?' vendedores':' vendedor'),58,'#facc15')}</g>`+
   tit('IMAGINA…',pp(t,P[5]+.05,.4),600,'#e10600','#fff',60);});
// 6 — Sumiago: red social de negocios internacional
const PAISES=[[260,960],[330,1080],[410,1200],[470,1340],[560,1140],[700,1000],[820,1200],[640,1300],[400,880],[880,1060]];
scene(P[6],P[7],(t)=>{const ts=at('sumiago'),ti=at('internacional');
  let net='';PAISES.forEach((p,i)=>{const q=eo(pp(t,ti-.2+i*.1,.35));PAISES.slice(i+1,i+3).forEach(r=>{net+=`<line x1="${p[0]}" y1="${p[1]}" x2="${lerp(p[0],r[0],q)}" y2="${lerp(p[1],r[1],q)}" stroke="#e10600" stroke-width="5" opacity=".7"/>`;});});
  PAISES.forEach((p,i)=>{const k=pop(t,ti-.4+i*.1,.3);if(k>0)net+=`<circle cx="${p[0]}" cy="${p[1]}" r="${24*k}" fill="#e10600" stroke="#fff" stroke-width="5"/>`;});
  const lk=pop(t,ts-.2,.45);
  return grad('#fff','#fee2e2','#fecaca')+`<circle cx="560" cy="1120" r="380" fill="#fff" stroke="#fca5a5" stroke-width="8"/><ellipse cx="560" cy="1120" rx="180" ry="380" fill="none" stroke="#fecaca" stroke-width="6"/><line x1="180" y1="1120" x2="940" y2="1120" stroke="#fecaca" stroke-width="6"/>`+net+
   (lk>0?`<g transform="translate(540,640) scale(${lk})"><rect x="-330" y="-100" width="660" height="210" rx="34" fill="#111"/><image href="data:image/png;base64,${LOGO}" x="-290" y="-85" width="580" height="193"/></g>`:'')+
   tit('RED SOCIAL DE NEGOCIOS INTERNACIONAL',pp(t,ti-.6,.5),1630,'#e10600','#fff',40)+tit('Se ayudan entre sí a vender',pp(t,ti+1.2,.5),1750,'#111','#fff',40);});
// 7 — Marketplace + dropshipping + clientes directo a tu WhatsApp
scene(P[7],P[8],(t)=>{const tm=at('marketplace'),tco=at('comunidad'),tc=at('comisión'),tw=at('whatsapp');
  let ring='';for(let j=0;j<6;j++){const a=j*Math.PI/3-Math.PI/2,x=540+Math.cos(a)*330,y=1000+Math.sin(a)*330;const q=pp(t,tco-.2+j*.12,.35);if(q<=0)continue;const lq=eo(pp(t,tco+j*.12,.35));
    ring+=`<line x1="540" y1="1000" x2="${lerp(540,x,lq)}" y2="${lerp(1000,y,lq)}" stroke="#e10600" stroke-width="6"/>`+person(x,y+100,.22,{t:t+j,outfit:'young',shirt:COM[j],hair:j%2?'#1b130e':'#6b4423'});}
  const card=`<g transform="translate(540,1000) scale(${pop(t,tm-.2,.4)})"><rect x="-130" y="-140" width="260" height="280" rx="20" fill="#fff" stroke="#e4e4e7" stroke-width="5"/><rect x="-110" y="-120" width="220" height="150" rx="14" fill="#fde68a"/><circle cx="0" cy="-45" r="45" fill="#f97316"/><rect x="-110" y="50" width="160" height="18" rx="9" fill="#3f3f46"/><rect x="-110" y="85" width="100" height="16" rx="8" fill="#a1a1aa"/></g>`;
  const wk=pop(t,tw-.3,.4);
  return grad('#fff7ed','#fde68a','#fbbf24')+ring+card+tit('MARKETPLACE + DROPSHIPPING',pp(t,tm-.2,.45),600,'#111','#fff',48)+tit('COMISIÓN: TÚ LA ELIGES',pp(t,tc-.2,.4),640,'#e10600','#fff',46)+
   (wk>0?`<g transform="translate(540,1610) scale(${wk})"><rect x="-330" y="-90" width="660" height="180" rx="40" fill="#22c55e" stroke="#fff" stroke-width="8"/><circle cx="-240" cy="0" r="52" fill="#fff"/><path d="M-262 -18 Q-240 -40 -218 -18 L-218 10 Q-240 24 -262 10Z" fill="#22c55e"/>${T_(40,-10,'Nuevo cliente:',36,'#fff')}${T_(40,44,'"¿Está disponible?"',40,'#fff')}</g>`:'');});
// 8 — CIERRE 1: cuenta gratis y primer artículo sin pagar
scene(P[8],P[9],(t)=>{const tg=at('gratis'),tp=at('primer');const press=pp(t,tg+.4,.15);
  return sunburst(t,'#fecaca','#fee2e2')+`<g transform="translate(540,900) scale(${pop(t,tg-.4,.4)*(1+(press>0&&press<1?-.06:0))})"><rect x="-380" y="-90" width="760" height="180" rx="90" fill="${press>=1?'#16a34a':'#e10600'}" stroke="#fff" stroke-width="10"/>${T_(0,24,press>=1?'✓ CUENTA CREADA':'CREAR CUENTA GRATIS',64,'#fff')}</g>`+
   `<path transform="translate(${lerp(820,640,eo(pp(t,tg,.4)))},${lerp(1180,960,eo(pp(t,tg,.4)))})" d="M0 0 L0 70 L18 54 L32 84 L44 78 L30 48 L54 48Z" fill="#fff" stroke="#111" stroke-width="4"/>`+
   `<g transform="translate(540,1300) scale(${pop(t,tp-.2,.4)})"><rect x="-230" y="-130" width="460" height="260" rx="24" fill="#fff" stroke="#111" stroke-width="6"/>${T_(0,-40,'1.er artículo',54,'#111')}${T_(0,60,'GRATIS',92,'#16a34a')}</g>`+burst(t,tp+.2,540,1300,14)+tit('HOY MISMO',pp(t,P[8]+.05,.4),600,'#111','#facc15',60);});
// 9 — GANCHO 2: ¿sin negocio? igual puedes ganar extra
scene(P[9],P[10],(t)=>{const tm=at('mejor'),tn=atLast('negocio');
  return grad('#f5f3ff','#ddd6fe','#a78bfa')+floaters(t,'star','#fff',12)+person(540,1780,.95,P_(YO,{t,pose:'phone',mood:'happy'}))+
   `<g transform="translate(540,760) scale(${pop(t,tm-.2,.4)})"><circle r="150" fill="#facc15" stroke="#fff" stroke-width="10"/><path d="M15 -95 L-50 15 L5 15 L-15 95 L50 -15 L-5 -15Z" fill="#fff"/></g>`+
   tit('LO MEJOR',pp(t,tm-.3,.4),600,'#e10600','#fff',60)+sello(540,1050,'SIN TENER NEGOCIO',pp(t,tn-.2,.45),'#7c3aed',58);});
// 10 — tareas diarias + comisiones directas
scene(P[10],P[11],(t)=>{const tt=at('tareas'),tc=at('comisiones');
  const list=['Comparte un video','Recomienda una herramienta','Publica en tus redes'].map((s,i)=>{const y=-110+i*110,q=pop(t,tt+.2+i*.45,.3);return `<rect x="-300" y="${y-40}" width="600" height="80" rx="18" fill="#fff" stroke="#e4e4e7" stroke-width="4"/>${T_(-200,y+14,s,34,'#111','start')}${q>0?chk(-245,y,28,q):`<circle cx="-245" cy="${y}" r="28" fill="none" stroke="#a1a1aa" stroke-width="5"/>`}`;}).join('');
  let flow='';if(t>tc-.2)for(let i=0;i<10;i++){const q=((t-tc)*.9+i/10)%1;flow+=`<circle cx="${lerp(540,540+Math.cos(i*2.4)*380,q)}" cy="${lerp(1480,1480+Math.sin(i*2.4)*200-200*q,q)}" r="26" fill="#facc15" stroke="#ca8a04" stroke-width="5"/>`;}
  return grad('#ecfdf5','#bbf7d0','#4ade80')+`<g transform="translate(540,950) scale(${pop(t,tt-.3,.4)})"><rect x="-340" y="-230" width="680" height="440" rx="30" fill="#f8fafc" stroke="#111" stroke-width="6"/><rect x="-340" y="-230" width="680" height="80" rx="30" fill="#e10600"/>${T_(0,-175,'TAREAS DIARIAS',44,'#fff')}<g transform="translate(0,40)">${list}</g></g>`+
   flow+`<g transform="translate(540,1480) scale(${pop(t,tc-.2,.4)})"><rect x="-340" y="-80" width="680" height="160" rx="40" fill="#111"/>${T_(0,22,'COMISIONES DIRECTAS',56,'#facc15')}</g>`+person(140,1880,.5,P_(YO,{t,pose:'phone',mood:'happy'}));});
// 11 — CIERRE 2: regístrate gratis, mira por dentro, activa tu membresía
scene(P[11],P[12],(t)=>{const tr=at('regístrate'),tm=at('membresía');
  const paso=(i,y,s,c,t0)=>{const k=pop(t,t0,.4);return k>0?`<g transform="translate(540,${y}) scale(${k})"><circle cx="-300" r="56" fill="${c}" stroke="#fff" stroke-width="6"/>${T_(-300,20,i,56,'#fff')}<rect x="-220" y="-56" width="560" height="112" rx="56" fill="#fff" stroke="#111" stroke-width="5"/>${T_(60,16,s,44,'#111')}</g>`:'';};
  return grad('#fff','#fee2e2','#fca5a5')+paso('1',760,'Regístrate gratis','#e10600',tr-.2)+`<path d="M540 840 L540 900" stroke="#111" stroke-width="8"/>`+paso('2',990,'Mira todo por dentro','#111',at('dentro')-.2)+`<path d="M540 1070 L540 1130" stroke="#111" stroke-width="8"/>`+paso('3',1220,'Activa tu membresía','#16a34a',tm-.2)+
   (t>tm+.4?`<g transform="translate(540,1460) scale(${pop(t,tm+.4,.4)})"><rect x="-300" y="-60" width="600" height="120" rx="60" fill="#facc15" stroke="#111" stroke-width="6"/>${T_(0,18,'🔓 Desbloqueas todo',48,'#111')}</g>`:'')+tit('ASÍ DE FÁCIL',pp(t,P[11]+.05,.4),600,'#111','#fff',58);});
// 12 — DOLOR: si sigues igual, dentro de un año estarás en el mismo lugar
scene(P[12],P[13],(t)=>{const ta=at('año'),tm=atLast('mismo')||ta+1;const meses=['ENE','FEB','MAR','ABR','MAY','JUN','JUL','AGO','SEP','OCT','NOV','DIC'];
  const m=Math.min(11,Math.floor(clamp((t-ta+.3)/1.6)*12));
  return `<rect width="1080" height="1920" fill="#e5e7eb"/>`+`<g transform="translate(540,800)"><rect x="-200" y="-200" width="400" height="360" rx="24" fill="#fff" stroke="#111" stroke-width="6"/><rect x="-200" y="-200" width="400" height="100" rx="24" fill="#6b7280"/>${T_(0,-130,'CALENDARIO',40,'#fff')}${T_(0,90,meses[m],140,'#374151')}</g>`+
   `<g style="filter:grayscale(1)">${person(540,1820,.8,P_(YO,{t,mood:'sad'}))}</g>`+sello(540,1180,'MISMO LUGAR',pp(t,tm-.1,.45),'#374151',76)+tit('DENTRO DE UN AÑO…',pp(t,ta-.3,.4),600,'#374151','#fff',56);});
// 13 — CIERRE TOTAL: tú decides, toca "Crear cuenta gratis"
scene(P[13],END,(t)=>{const tc=at('"crear')||at('crear'),ta=at('abajo,')||at('abajo'),te=at('espero');const pul=1+.05*Math.sin(t*8);
  return sunburst(t,'#ff5a3c','#e10600')+`<g transform="translate(540,640) scale(${pop(t,P[13]+.1,.4)})"><rect x="-330" y="-100" width="660" height="210" rx="34" fill="#111"/><image href="data:image/png;base64,${LOGO}" x="-290" y="-85" width="580" height="193"/></g>`+
   tit('TÚ DECIDES',pp(t,P[13]+.05,.4),920,'#111','#fff',64)+
   `<g transform="translate(540,1180) scale(${pop(t,tc-.2,.4)*pul})"><rect x="-400" y="-100" width="800" height="200" rx="100" fill="#fff" stroke="#111" stroke-width="8"/>${T_(0,26,'CREAR CUENTA GRATIS',66,'#e10600')}</g>`+
   (t>ta-.2?[0,1,2].map(i=>`<path transform="translate(540,${1360+i*70+14*Math.sin(t*6-i)})" d="M-60 0 L0 50 L60 0" stroke="#fff" stroke-width="18" fill="none" stroke-linecap="round" opacity="${1-i*.25}"/>`).join(''):'')+
   (t>te-.3?person(870,1880,.55,{t,outfit:'young',shirt:'#111',hair:'#1b130e',pose:'up',mood:'happy'}):'');});
}
