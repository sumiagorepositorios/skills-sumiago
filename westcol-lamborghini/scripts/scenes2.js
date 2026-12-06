function buildScenes(){
const P=TIM.segs.map(s=>s.start), E=TIM.segs.map(s=>s.end);
const tConv=at('convertirse'), tTrab=at('trabajaba'), tKick=at('kick'), tSig=at('siguen'), tProd=at('producto'), tAq=at('quién');
// 0 Gancho: personaje famoso + Lamborghini
scene(0,P[1],(t)=>{
  const tc=at('lamborghini');
  const carX=lerp(1600,640,eo(pp(t,tc-.5,.7)));
  const cam=1+.06*eio(pp(t,tc-.3,1.2));
  return bgDark(t)+`<g transform="translate(540,1100) scale(${cam}) translate(-540,-1100)">
   <g transform="translate(${carX},1560) scale(1.15)">
    <path d="M-420 0 L-400 -70 L-240 -120 L-60 -190 L120 -195 L300 -120 L430 -95 L450 -20 L430 0Z" fill="#141418" stroke="${RED}" stroke-width="6"/>
    <path d="M-40 -175 L100 -178 L230 -118 L-170 -112Z" fill="#2b2b33"/><path d="M-390 -60 L-300 -78" stroke="${RED2}" stroke-width="10" stroke-linecap="round"/>
    <circle cx="-260" cy="0" r="62" fill="#0a0a0c" stroke="#555" stroke-width="10"/><circle cx="270" cy="0" r="62" fill="#0a0a0c" stroke="#555" stroke-width="10"/>
    <circle cx="-260" cy="0" r="22" fill="${RED}"/><circle cx="270" cy="0" r="22" fill="${RED}"/></g>
   ${person(lerp(540,250,eo(pp(t,tc-.5,.7))),1450,.95,{t,pose:'idle',outfit:'famous'})}
   ${chip(660,1700,'Lamborghini Temerario',{p:pp(t,tc,.6),fs:44})}
   ${chip(780,820,'25 años',{p:pp(t,at('25')-.1,.5),bg:RED,fg:'#fff',fs:54,rot:-6})}</g>`;
});
// 1a Nombre real
scene(P[1],tConv,(t)=>{
  const l=t-P[1];
  return bgDark(t)+person(540,1500,1,{t,outfit:'young',pose:'wave'})+
   `<g transform="translate(540,760) scale(${pop(l,0.4)})"><rect x="-330" y="-90" width="660" height="180" rx="34" fill="#fff"/><rect x="-330" y="-90" width="24" height="180" rx="12" fill="${RED}"/>
   <text x="0" y="-12" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="58" fill="#111">Luis Fernando Villa</text>
   <text x="0" y="50" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="34" fill="${RED}">su nombre real</text></g>`;
});
// 1b Antes de ser streamer famoso de Colombia
scene(tConv,tTrab,(t)=>{
  const l=t-tConv;
  const flag=`<g transform="translate(540,700) scale(${pop(l,.6)})"><rect x="-150" y="-100" width="300" height="100" fill="#fcd116"/><rect x="-150" y="0" width="300" height="50" fill="#003893"/><rect x="-150" y="50" width="300" height="50" fill="#ce1126"/><rect x="-150" y="-100" width="300" height="200" fill="none" stroke="#fff" stroke-width="6" rx="6"/></g>`;
  const mic=`<g transform="translate(830,1180) scale(${pop(l,.2)}) rotate(${wob(t,.5,6)})"><rect x="-40" y="-120" width="80" height="130" rx="40" fill="#2a2a30" stroke="${RED}" stroke-width="6"/><path d="M-60 -10 Q0 60 60 -10" stroke="#ddd" stroke-width="10" fill="none"/><rect x="-6" y="40" width="12" height="70" fill="#ddd"/></g>`;
  const fade=eo(pp(l,0,.6));
  return bgDark(t)+flag+mic+`<g opacity="${1-fade}">${person(540,1500,1,{t,outfit:'young'})}</g><g opacity="${fade}">${person(540,1500,1,{t,outfit:'famous',pose:'phone'})}</g>`+chip(540,1640,'Streamer',{p:pp(l,.5,.5),bg:RED,fg:'#fff',fs:50});
});
// 1c Plaza de mercado
scene(tTrab,P[2],(t)=>{
  const l=t-tTrab;
  let crates='';const cols=['#e10600','#f59e0b','#16a34a','#ef4444','#facc15'];
  for(let r=0;r<2;r++)for(let i=0;i<4;i++){const x=100+i*235+(r?0:0),y=1180+r*220;let f='';for(let k=0;k<5;k++)f+=`<circle cx="${30+k*36}" cy="${-10+(k%2)*8}" r="22" fill="${cols[(i+k+r)%5]}"/>`;crates+=`<g transform="translate(${x},${y}) scale(${pop(l,.15*(i+r*4)*.4,.4)})">${f}<rect x="0" y="0" width="210" height="90" rx="8" fill="#b7793f"/><rect x="0" y="30" width="210" height="10" fill="#8d5a2b"/></g>`;}
  let awn='';for(let i=0;i<9;i++)awn+=`<path d="M${i*120} 560 h120 v120 q-60 50 -120 0Z" fill="${i%2?'#fff':RED}"/>`;
  return `<rect width="${W}" height="${H}" fill="#dfe9f5"/><rect y="560" width="${W}" height="1360" fill="#efe7dd"/>${awn}<rect y="1640" width="${W}" height="280" fill="#cfc6bb"/>`+crates+
   person(540,1760,1.02,{t,outfit:'work',pose:'carry'})+`<g transform="translate(540,1430) scale(.85)"><rect x="-110" y="-60" width="220" height="110" rx="10" fill="#b7793f"/><circle cx="-50" cy="-62" r="28" fill="#16a34a"/><circle cx="10" cy="-66" r="28" fill="${RED}"/><circle cx="62" cy="-60" r="26" fill="#f59e0b"/></g>`+
   chip(540,820,'🛒 Plaza de mercado · Medellín',{p:pp(l,.2,.6),fs:42,stroke:'#111'})+
   `<g transform="translate(900,1000) scale(${pop(l,.7)})"><circle r="70" fill="#facc15"/><text y="24" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="66" fill="#111">15</text></g>`;
});
// 2 Familia
scene(P[2],P[3],(t)=>{
  const l=t-P[2];
  const ap=pp(l,(at('papá')-P[2])-.1,.4), am=pop(l,at('mamá')-P[2]-.1), ab=pop(l,at('abuela')-P[2]-.1);
  return bgDark(t)+`<g opacity="${1-eo(pp(l,at('papá')-P[2]+.6,.5))}">${silhouette(540,1350,.8,'none','')}<g transform="translate(540,1350) scale(.8)" opacity="${ap}"><circle cx="0" cy="-470" r="70" fill="none" stroke="#777" stroke-width="8" stroke-dasharray="18 14"/><path d="M-110 0 L-110 -300 Q-110 -390 0 -390 Q110 -390 110 -300 L110 0" fill="none" stroke="#777" stroke-width="8" stroke-dasharray="18 14"/><text x="0" y="70" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="50" fill="#777">papá</text></g></g>`+
   `<g transform="translate(250,1500) scale(${am})">${silhouette(0,0,.95,RED,'mamá')}</g><g transform="translate(830,1500) scale(${ab})">${silhouette(0,0,.9,'#6b6b73','abuela')}</g>`+
   person(540,1560,.92,{t,outfit:'young',look:(l>2?1:0)});
});
// 3 Noches: Minecraft
scene(P[3],P[4],(t)=>{
  const l=t-P[3];let blocks='';const bc=['#4ade80','#16a34a','#8b5a2b','#6b4423','#60a5fa'];
  for(let i=0;i<10;i++)for(let j=0;j<5;j++){if(j<2&&((i+j)%3))continue;blocks+=`<rect x="${-250+i*50}" y="${-40+j*44}" width="48" height="42" fill="${bc[j<2?4:(j==2?0:(j==3?2:3))]}"/>`;}
  const views=Math.floor(lerp(0,12,eo(pp(l,1.8,1.5))));
  return `<rect width="${W}" height="${H}" fill="#0d1020"/><rect x="640" y="420" width="300" height="360" rx="10" fill="#1b2340" stroke="#2c3866" stroke-width="10"/><circle cx="840" cy="520" r="${40}" fill="#f5f5dc" opacity="${.6+.4*Math.sin(t)}"/>${[0,1,2,3,4,5].map(i=>`<circle cx="${700+i*41%230}" cy="${460+i*57%280}" r="3" fill="#fff" opacity="${.5+.5*Math.sin(t*3+i)}"/>`).join('')}
   <rect y="1420" width="${W}" height="60" fill="#3a2a1d"/>`+person(800,1760,.9,{t,outfit:'young',look:-1})+
   `<g transform="translate(400,1180) scale(${pop(l,.2)})"><rect x="-290" y="-200" width="580" height="380" rx="20" fill="#e5e7eb"/><rect x="-262" y="-174" width="524" height="300" fill="#0f172a"/><g>${blocks}</g><rect x="-60" y="180" width="120" height="70" fill="#d4d4d8"/><rect x="-140" y="240" width="280" height="20" rx="10" fill="#a1a1aa"/>
   <g transform="translate(150,-140)"><rect x="-95" y="-26" width="190" height="52" rx="26" fill="#fff"/><circle cx="-66" cy="0" r="11" fill="${RED}"/><text x="14" y="13" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="34" fill="#111">${views} vistas</text></g></g>`+
   `<text x="400" y="1520" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="52" fill="#4ade80" opacity="${eo(pp(l,at('minecraft')-P[3],.4))}">MINECRAFT</text>`;
});
// 4 Pandemia: sin trabajo
scene(P[4],P[5],(t)=>{
  const l=t-P[4];let vir='';for(let i=0;i<5;i++){const a=t*.8+i*1.256;const x=540+Math.cos(a)*330,y=1050+Math.sin(a)*300;vir+=`<g transform="translate(${x},${y}) scale(${pop(l,.15*i)}) rotate(${t*40})">${[0,1,2,3,4,5,6,7].map(k=>`<line x1="0" y1="0" x2="${48*Math.cos(k*.785)}" y2="${48*Math.sin(k*.785)}" stroke="#16a34a" stroke-width="9"/><circle cx="${48*Math.cos(k*.785)}" cy="${48*Math.sin(k*.785)}" r="10" fill="#16a34a"/>`).join('')}<circle r="32" fill="#22c55e"/></g>`;}
  const st=pop(l,at('trabajo')-P[4]-.1,.35);
  return bgDark(t)+vir+`<g transform="translate(540,1050) rotate(${-6+wob(t,.3,2)}) scale(${pop(l,0)})"><rect x="-200" y="-260" width="400" height="520" rx="14" fill="#fff"/><text x="0" y="-150" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="64" fill="#111">Empleo</text>${[0,1,2,3,4].map(i=>`<rect x="-140" y="${-80+i*60}" width="${280-i%2*60}" height="18" rx="9" fill="#d4d4d8"/>`).join('')}</g>
   <g transform="translate(540,1080) rotate(-14) scale(${st*1.0})" opacity="${clamp(st)}"><rect x="-260" y="-70" width="520" height="140" rx="16" fill="none" stroke="${RED}" stroke-width="14"/><text x="0" y="26" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="74" fill="${RED}">SIN TRABAJO</text></g>`+
   chip(540,620,'2020',{p:pp(l,.1,.4),bg:RED,fg:'#fff',fs:64});
});
// 5 Idea: lo que nadie le aconsejó
scene(P[5],P[6],(t)=>{
  const l=t-P[5];const g=eo(pp(l,.3,.6));let r='';for(let i=0;i<9;i++){const a=-Math.PI*.9+i*Math.PI*.8/8;r+=`<line x1="${540+150*Math.cos(a)}" y1="${780+150*Math.sin(a)}" x2="${540+(190+20*g)*Math.cos(a)}" y2="${780+(190+20*g)*Math.sin(a)}" stroke="#facc15" stroke-width="12" stroke-linecap="round" opacity="${g}"/>`;}
  const emp=at('empleo')-P[5];
  return bgDark(t,540,800,500)+`<circle cx="540" cy="800" r="${200*g}" fill="#facc15" opacity=".18"/>`+r+
   `<g transform="translate(540,820) scale(${pop(l,.1)})"><path d="M-95 -10 a95 95 0 1 1 190 0 c0 50 -40 70 -45 120 h-100 c-5 -50 -45 -70 -45 -120Z" fill="${g>0?'#fde047':'#e5e5e5'}"/><rect x="-48" y="118" width="96" height="22" rx="8" fill="#9ca3af"/><rect x="-40" y="146" width="80" height="22" rx="8" fill="#6b7280"/></g>`+
   person(540,1650,.95,{t,outfit:'young',pose:l>emp?'idle':'idle'})+
   `<g transform="translate(830,1350) scale(${pop(l,emp-.1)})"><rect x="-120" y="-60" width="240" height="120" rx="14" fill="#fff"/><text x="0" y="-8" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="34" fill="#111">Otro empleo</text><path d="M-110 -50 L110 50 M110 -50 L-110 50" stroke="${RED}" stroke-width="12" stroke-linecap="round"/></g>`;
});
// 6 Streaming todo el día + 90 días
scene(P[6],P[7],(t)=>{
  const l=t-P[6];let hearts='';for(let i=0;i<7;i++){const k=((t*.7+i*.37)%1);hearts+=`<path transform="translate(${760+Math.sin(i*2+t)*40},${1300-k*500}) scale(${.8+.3*(i%2)})" d="M0 10 C-30 -20 -30 -40 -12 -40 C-2 -40 0 -32 0 -28 C0 -32 2 -40 12 -40 C30 -40 30 -20 0 10Z" fill="${i%2?RED:'#ff6b6b'}" opacity="${1-k}"/>`;}
  const days=Math.max(1,Math.round(lerp(1,90,eio(pp(l,at('90')-P[6]-.6,1.2)))));
  return bgDark(t)+`<g transform="translate(770,1080) scale(${pop(l,.1)})"><rect x="-190" y="-360" width="380" height="720" rx="46" fill="#111" stroke="#2a2a30" stroke-width="12"/><rect x="-166" y="-330" width="332" height="660" rx="30" fill="#1b1b23"/>
   <rect x="-150" y="-310" width="150" height="50" rx="10" fill="${RED}"/><text x="-75" y="-276" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="30" fill="#fff">● LIVE</text>
   <text x="100" y="-276" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="28" fill="#fff">👁 ${Math.floor(20+l*35)}</text>
   ${[0,1,2,3,4,5].map(i=>`<circle cx="${-100+(i*67)%220}" cy="${-150+(i*91)%300}" r="${18+i%3*6}" fill="#e10600" opacity=".55"/>`).join('')}</g>`+hearts+
   person(330,1680,.92,{t,outfit:'famous',pose:'phone'})+
   `<g transform="translate(300,720) scale(${pop(l,at('90')-P[6]-.8)})"><rect x="-140" y="-120" width="280" height="250" rx="24" fill="#fff"/><rect x="-140" y="-120" width="280" height="70" rx="24" fill="${RED}"/><rect x="-140" y="-80" width="280" height="30" fill="${RED}"/><text x="0" y="-70" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="36" fill="#fff">META</text><text x="0" y="50" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="96" fill="#111">${days}</text><text x="0" y="104" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="32" fill="#555">días</text></g>`;
});
// 7 4 millones + redes
scene(P[7],P[8],(t)=>{
  const l=t-P[7];const n=Math.round(lerp(0,4000000,eio(pp(l,.8,1.8))));const ns=n.toLocaleString('es-CO').replace(/,/g,'.');
  let crowd='';for(let i=0;i<22;i++){const x=i*52-10,h=60+(i*37%40);crowd+=`<circle cx="${x}" cy="${1760-h-Math.abs(Math.sin(t*4+i))*14}" r="34" fill="#0c0c0f"/><rect x="${x-40}" y="${1760-h+20-Math.abs(Math.sin(t*4+i))*14}" width="80" height="200" rx="30" fill="#0c0c0f"/>`;}
  const nets=['Instagram','YouTube','TikTok','Facebook'];let ch='';
  nets.forEach((nm,i)=>{ch+=chip(i%2?760:320,1090+Math.floor(i/2)*120,nm,{p:pp(t,tSig+.25+i*.3,.4),fs:42,stroke:'#111'});});
  return rays(t,'#b30500',RED)+`<radialGradient id="rg"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient><circle cx="540" cy="1050" r="420" fill="url(#rg)"/>`+
   person(540,1650,.95,{t,outfit:'famous',pose:'up'})+crowd+
   `<g transform="translate(540,700) scale(${pop(l,.5)})"><rect x="-330" y="-90" width="660" height="180" rx="40" fill="#111"/><text x="0" y="45" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="120" fill="#fff">${ns}</text></g>`+
   chip(540,880,'en vivo en KICK',{p:pp(t,tKick-.2,.4),bg:'#53fc18',fg:'#111',fs:44})+`<g opacity="${eo(pp(t,tSig,.3))}">${ch}</g>`;
});
// 8 Lo que casi nadie ve: zoom a la cara
scene(P[8],P[9],(t)=>{
  const l=t-P[8];const z=lerp(1,2.1,eio(pp(l,0,1.4)));const z2=lerp(z,1.05,eio(pp(l,2.2,.9)));
  return bgDark(t)+`<g transform="translate(540,960) scale(${z2}) translate(-540,-1060)">${person(540,1700,1,{t,outfit:'famous'})}</g>`+
   chip(540,1500,'No fue solo la fama',{p:pp(l,2.0,.5),bg:RED,fg:'#fff',fs:52});
});
// 9 Negocios
scene(P[9],P[10],(t)=>{
  const l=t-P[9];const tb=at('boxeo')-P[9],tm=at('música')-P[9],tr=at('ropa')-P[9];
  const glove=`<path d="M-50 -40 Q-50 -80 0 -80 Q60 -80 60 -20 L60 30 Q60 60 20 60 L-30 60 Q-55 60 -55 30Z" fill="${RED}"/><rect x="-48" y="40" width="100" height="34" rx="8" fill="#fff" stroke="#ddd" stroke-width="4"/>`;
  const note=`<path d="M-20 50 L-20 -50 L50 -70 L50 30" stroke="#111" stroke-width="14" fill="none"/><ellipse cx="-38" cy="52" rx="26" ry="20" fill="#111"/><ellipse cx="32" cy="32" rx="26" ry="20" fill="#111"/>`;
  const shirt=`<path d="M-70 -55 L-30 -70 Q0 -50 30 -70 L70 -55 L90 -10 L58 0 L58 70 L-58 70 L-58 0 L-90 -10Z" fill="#111"/><text x="0" y="36" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="28" fill="${RED}">W</text>`;
  return bgLight(t)+person(540,1650,.92,{t,outfit:'famous',pose:'cross'})+
   card(250,850,pop(l,tb-.15),glove,-6)+chip(250,1000,'Boxeo',{p:pp(l,tb,.35),fs:36,bg:'#111',fg:'#fff'})+
   card(830,780,pop(l,tm-.15),note,7)+chip(830,930,'Sello musical',{p:pp(l,tm,.35),fs:36,bg:'#111',fg:'#fff'})+
   card(840,1250,pop(l,tr-.15),shirt,-5)+chip(840,1400,'Marca de ropa',{p:pp(l,tr,.35),fs:36,bg:'#111',fg:'#fff'})+
   chip(540,620,'NEGOCIOS',{p:pp(l,at('negocios')-P[9]-.1,.4),bg:RED,fg:'#fff',fs:58});
});
// 10 Lo que ya quieren comprar: buscador
scene(P[10],P[11],(t)=>{
  const l=t-P[10];const txt='lo que ya buscan';const n=Math.floor(clamp((l-.4)/1.4)*txt.length);
  const coins=[0,1,2,3,4].map(i=>{const k=((t*.6+i*.2)%1);return `<g transform="translate(${200+i*170},${1250+k*300})" opacity="${1-k}"><circle r="34" fill="#facc15" stroke="#ca8a04" stroke-width="6"/><text y="14" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="40" fill="#a16207">$</text></g>`;}).join('');
  return bgLight(t)+coins+person(540,1720,.92,{t,outfit:'famous',pose:'phone'})+
   `<g transform="translate(540,900) scale(${pop(l,.05)}) rotate(-3)"><rect x="-400" y="-85" width="800" height="170" rx="85" fill="#16a34a"/><circle cx="-300" cy="-10" r="40" fill="none" stroke="#fff" stroke-width="14"/><line x1="-272" y1="18" x2="-236" y2="54" stroke="#fff" stroke-width="16" stroke-linecap="round"/>
   <text x="-200" y="22" font-family="Poppins" font-weight="700" font-size="64" fill="#fff">${txt.slice(0,n)}${(t*2%1<.5)?'|':''}</text></g>`;
});
// 11 Producto, servicio y a quién
scene(P[11],P[12],(t)=>{
  const l=t-P[11];const tm=at('millones',2)-P[11];const tp=tProd-P[11],ts=at('servicio')-P[11],tq=tAq-P[11];
  const cross=eo(pp(l,tm+.4,.4));
  const head=`<rect x="-55" y="-40" width="110" height="80" rx="30" fill="none" stroke="#111" stroke-width="12"/><rect x="-62" y="0" width="34" height="56" rx="12" fill="#111"/><rect x="28" y="0" width="34" height="56" rx="12" fill="#111"/>`;
  const ph=`<rect x="-38" y="-68" width="76" height="136" rx="14" fill="${RED}"/><rect x="-28" y="-56" width="56" height="104" rx="6" fill="#fff"/>`;
  const watch=`<rect x="-22" y="-72" width="44" height="144" rx="12" fill="#111"/><rect x="-46" y="-40" width="92" height="80" rx="18" fill="#16a34a"/><text y="12" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="28" fill="#fff">10:30</text>`;
  const serv=`<path d="M-55 -20 h110 v80 h-110z" fill="#111"/><path d="M-25 -20 v-22 h50 v22" stroke="#111" stroke-width="12" fill="none"/><rect x="-55" y="8" width="110" height="10" fill="${RED}"/>`;
  const target=`<g transform="translate(540,1180) scale(${pop(l,tq-.2)})">${[150,110,70,30].map((r,i)=>`<circle r="${r}" fill="${i%2?'#fff':RED}"/>`).join('')}<path d="M260 -200 L20 -10" stroke="#111" stroke-width="12"/><path d="M20 -10 l40 -6 l-14 -30z" fill="#111"/></g>`;
  const fade=1-eo(pp(l,tq-.3,.3));
  return bgDark(t)+`<g opacity="${1-eo(pp(l,tp-.3,.3))}"><g transform="translate(540,900) scale(${pop(l,.1)})"><rect x="-340" y="-90" width="680" height="180" rx="30" fill="#fff"/><text x="0" y="28" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="74" fill="#111">1.000.000</text><text x="0" y="74" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="30" fill="#666">seguidores</text><line x1="-320" y1="${70}" x2="${lerp(-320,320,cross)}" y2="${lerp(70,-70,cross)}" stroke="${RED}" stroke-width="18" stroke-linecap="round"/></g></g>`+
   `<g opacity="${fade}">`+card(300,820,pop(l,tp),head,-6)+card(780,760,pop(l,tp+.15),ph,6)+card(300,1150,pop(l,tp+.3),watch,4)+card(780,1100,pop(l,ts),serv,-4)+
   chip(300,980,'Producto',{p:pp(l,tp+.1,.35),fs:36,bg:RED,fg:'#fff'})+chip(780,1260,'Servicio',{p:pp(l,ts+.1,.35),fs:36,bg:RED,fg:'#fff'})+`</g>`+
   `<g opacity="${1-fade}">${target}${chip(540,1440,'¿A quién venderle?',{p:pp(l,tq,.4),fs:48,bg:'#fff',fg:'#111'})}</g>`+
   person(170,1800,.6,{t,outfit:'famous',pose:'idle'});
});
// 12 CTA Sumiago
scene(P[12],TIM.total+.5,(t)=>{
  const l=t-P[12];const tc=at('sumiago')-P[12];const pulse=1+.05*Math.sin(t*7)*(l>tc?1:0);
  return bgDark(t,540,900,700)+`<image href="data:image/png;base64,${LOGO}" x="${540-380*pop(l,.1)}" y="${640}" width="${760*pop(l,.1)}" height="${253*pop(l,.1)}"/>`+
   `<g transform="translate(540,1080) scale(${pop(l,1.0)})"><text y="0" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="54" fill="#fff">¿Cómo empezar con poco?</text></g>`+
   `<g transform="translate(540,1300) scale(${pop(l,tc-.3)*pulse})"><rect x="-380" y="-90" width="760" height="180" rx="90" fill="${RED}"/><text y="-8" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="42" fill="#fff">Comenta</text><text y="58" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="76" fill="#fff">SUMIAGO</text></g>`+
   `<g transform="translate(540,1520) scale(${pop(l,at('perfil')-P[12]-.2)})"><rect x="-300" y="-50" width="600" height="100" rx="50" fill="#fff"/><text y="16" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="40" fill="#111">🔗 Enlace en mi perfil</text></g>`+
   `<text x="540" y="1700" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="46" fill="#fff" opacity="${eo(pp(l,tc+.8,.5))}">sumiago.com</text>`;
});
}
