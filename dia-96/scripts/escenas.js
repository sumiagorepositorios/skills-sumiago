// "Así le pagan al empleado" — estilo dibujo a mano: cabezas blancas grandes, contorno negro, oficina beige
const OUT='#1a1a1a', SW=6;
const T_=(x,y,s,fs,col='#111',anchor='middle',extra='')=>`<text x="${x}" y="${y}" text-anchor="${anchor}" font-family="Poppins" font-weight="700" font-size="${fs}" fill="${col}" ${extra}>${s}</text>`;
function talking(t,line){for(const w of WORDS){if(w.p===line&&t>=w.t0-.05&&t<=w.t1+.05)return .35+.65*Math.abs(Math.sin(t*17));}return 0;}
// ---------- fondos ----------
function oficina(t){return `<rect width="1080" height="1920" fill="#ece8e0"/><rect width="1080" height="330" fill="#d3cfc7"/><rect y="330" width="1080" height="8" fill="#bdb8af"/><rect y="1500" width="1080" height="420" fill="#ddd8cf"/>`;}
function sala(t){return `<rect width="1080" height="1920" fill="#f3e3c9"/><rect y="1450" width="1080" height="470" fill="#c9a77c"/><rect y="1440" width="1080" height="14" fill="#a7865c"/>
 <g transform="translate(540,560)"><rect x="-150" y="-110" width="300" height="220" rx="10" fill="#fff" stroke="${OUT}" stroke-width="${SW}"/><path d="M-110 70 L-40 -20 L10 40 L50 0 L110 70Z" fill="#9bd3a3" stroke="${OUT}" stroke-width="4"/><circle cx="70" cy="-50" r="24" fill="#f7c948" stroke="${OUT}" stroke-width="4"/></g>
 <g transform="translate(900,1320)"><rect x="-70" y="0" width="140" height="130" fill="#b5835a" stroke="${OUT}" stroke-width="${SW}"/><path d="M0 0 Q-80 -120 -20 -200 Q0 -110 0 0 Q30 -170 80 -180 Q50 -90 0 0" fill="#58b368" stroke="${OUT}" stroke-width="4"/></g>`;}
function calle(t,off=0){let s=`<rect width="1080" height="1920" fill="#cfe8f7"/><g transform="translate(${-off},0)">`;
 for(let i=0;i<4;i++){const x=i*560;s+=`<rect x="${x}" y="420" width="540" height="1160" fill="${['#efe3cf','#e6d5c3','#f1e6d6','#e2d3bd'][i]}" stroke="${OUT}" stroke-width="${SW}"/>`;
  for(let r=0;r<2;r++)for(let c=0;c<2;c++)s+=`<rect x="${x+70+c*250}" y="${500+r*190}" width="150" height="130" fill="#bfe1f3" stroke="${OUT}" stroke-width="5"/>`;}
 return s+`</g><rect y="1580" width="1080" height="340" fill="#bdbdbd"/><rect y="1580" width="1080" height="14" fill="#9e9e9e"/>`;}
function sunburst(t,c1,c2){let s=`<rect width="1080" height="1920" fill="${c2}"/>`;for(let i=0;i<20;i++){const a0=i/20*Math.PI*2+t*.25,a1=a0+Math.PI/20;s+=`<path d="M540 1000 L${540+2400*Math.cos(a0)} ${1000+2400*Math.sin(a0)} L${540+2400*Math.cos(a1)} ${1000+2400*Math.sin(a1)}Z" fill="${c1}"/>`;}return s;}
// ---------- personajes (cabeza blanca grande, contorno negro) ----------
function cara(f,r,t,m){const e=r*.36,ey=-r*.08;let s='';
 if(f==='cool') s+=`<path d="M${-r*.75} ${ey-r*.12} L${r*.75} ${ey-r*.12} L${r*.62} ${ey+r*.2} Q${r*.35} ${ey+r*.3} ${r*.1} ${ey+r*.05} L${-r*.1} ${ey+r*.05} Q${-r*.35} ${ey+r*.3} ${-r*.62} ${ey+r*.2}Z" fill="${OUT}"/>`;
 else if(f==='stars') s+=[-1,1].map(k=>`<path transform="translate(${k*e},${ey})" d="M0 ${-r*.22} L${r*.07} ${-r*.07} L${r*.22} ${-r*.06} L${r*.1} ${r*.05} L${r*.14} ${r*.22} L0 ${r*.12} L${-r*.14} ${r*.22} L${-r*.1} ${r*.05} L${-r*.22} ${-r*.06} L${-r*.07} ${-r*.07}Z" fill="#f7c948" stroke="${OUT}" stroke-width="4"/>`).join('');
 else if(f==='cry') s+=[-1,1].map(k=>`<path d="M${k*e-r*.16} ${ey} Q${k*e} ${ey-r*.12} ${k*e+r*.16} ${ey}" stroke="${OUT}" stroke-width="6" fill="none"/>`).join('')+[-1,1].map(k=>{const q=(t*2+(k>0?.5:0))%1;return `<path transform="translate(${k*(e+r*.3)},${ey+r*.1+q*r*.6})" d="M0 -14 Q10 2 0 10 Q-10 2 0 -14Z" fill="#7cc4f2" opacity="${1-q}"/>`;}).join('');
 else if(f==='shock') s+=[-1,1].map(k=>`<circle cx="${k*e}" cy="${ey}" r="${r*.12}" fill="#fff" stroke="${OUT}" stroke-width="5"/><circle cx="${k*e}" cy="${ey}" r="${r*.05}" fill="${OUT}"/>`).join('');
 else s+=[-1,1].map(k=>`<ellipse cx="${k*e}" cy="${ey}" rx="${r*.07}" ry="${r*.1}" fill="${OUT}"/>`).join('');
 if(f==='angry'||f==='sad'||f==='cry') s+=[-1,1].map(k=>`<path d="M${k*(e+r*.18)} ${ey-r*(f==='angry'?.28:.2)} L${k*(e-r*.16)} ${ey-r*(f==='angry'?.18:.3)}" stroke="${OUT}" stroke-width="7" stroke-linecap="round"/>`).join('');
 const my=r*.42;
 if(m>0.05) s+=`<ellipse cx="0" cy="${my}" rx="${r*.18+r*.06*m}" ry="${r*.05+r*.16*m}" fill="#5a1f1f" stroke="${OUT}" stroke-width="5"/>`;
 else if(f==='smile'||f==='cool') s+=`<path d="M${-r*.26} ${my-r*.06} Q0 ${my+r*.2} ${r*.26} ${my-r*.06}" stroke="${OUT}" stroke-width="7" fill="none" stroke-linecap="round"/>`;
 else if(f==='stars'||f==='happy') s+=`<path d="M${-r*.32} ${my-r*.1} Q0 ${my+r*.36} ${r*.32} ${my-r*.1}Z" fill="#fff" stroke="${OUT}" stroke-width="6"/><path d="M${-r*.3} ${my-r*.04} L${r*.3} ${my-r*.04}" stroke="${OUT}" stroke-width="3"/>`;
 else if(f==='cry') s+=`<path d="M${-r*.24} ${my+r*.12} Q${-r*.12} ${my-r*.08} 0 ${my+r*.08} Q${r*.12} ${my-r*.08} ${r*.24} ${my+r*.12}" stroke="${OUT}" stroke-width="7" fill="#5a1f1f"/>`;
 else if(f==='shock') s+=`<ellipse cx="0" cy="${my}" rx="${r*.12}" ry="${r*.16}" fill="#5a1f1f" stroke="${OUT}" stroke-width="5"/>`;
 else s+=`<path d="M${-r*.24} ${my+r*.1} Q0 ${my-r*.12} ${r*.24} ${my+r*.1}" stroke="${OUT}" stroke-width="7" fill="none" stroke-linecap="round"/>`;
 return s;}
function pelo(h,r){
 if(h==='corto') return `<path d="M${-r*.98} ${-r*.1} Q${-r} ${-r*1.15} 0 ${-r*1.08} Q${r} ${-r*1.15} ${r*.98} ${-r*.1} Q${r*.7} ${-r*.75} ${r*.1} ${-r*.62} Q${-r*.5} ${-r*.8} ${-r*.98} ${-r*.1}Z" fill="#2b2118" stroke="${OUT}" stroke-width="5"/>`;
 if(h==='mama') return `<path d="M${-r*1.05} ${r*.9} Q${-r*1.3} ${-r*1.2} 0 ${-r*1.12} Q${r*1.3} ${-r*1.2} ${r*1.05} ${r*.9} Q${r*.85} ${-r*.5} ${r*.2} ${-r*.65} Q${-r*.7} ${-r*.4} ${-r*1.05} ${r*.9}Z" fill="#4a2c1d" stroke="${OUT}" stroke-width="5"/>`;
 if(h==='papa') return `<path d="M${-r*.9} ${-r*.25} Q${-r*.7} ${-r*.95} ${-r*.2} ${-r*.98} M${r*.9} ${-r*.25} Q${r*.7} ${-r*.95} ${r*.2} ${-r*.98}" stroke="#6b6b6b" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M${-r*.34} ${r*.26} Q0 ${r*.12} ${r*.34} ${r*.26} Q0 ${r*.36} ${-r*.34} ${r*.26}Z" fill="#6b6b6b" stroke="${OUT}" stroke-width="4"/>`;
 if(h==='senora') return `<circle cx="0" cy="${-r*1.05}" r="${r*.35}" fill="#a0522d" stroke="${OUT}" stroke-width="5"/><path d="M${-r*.98} ${0} Q${-r} ${-r*1.1} 0 ${-r*1.05} Q${r} ${-r*1.1} ${r*.98} 0 Q${r*.6} ${-r*.6} 0 ${-r*.62} Q${-r*.6} ${-r*.6} ${-r*.98} 0Z" fill="#a0522d" stroke="${OUT}" stroke-width="5"/>`;
 if(h==='gorra') return `<path d="M${-r*.95} ${-r*.3} Q${-r*.95} ${-r*1.1} 0 ${-r*1.1} Q${r*.95} ${-r*1.1} ${r*.95} ${-r*.3}Z" fill="#e10600" stroke="${OUT}" stroke-width="5"/><path d="M${r*.3} ${-r*.35} L${r*1.5} ${-r*.25} L${r*1.4} ${-r*.1} L${r*.3} ${-r*.15}Z" fill="#e10600" stroke="${OUT}" stroke-width="5"/>`;
 return '';}
// x,y = centro de la cabeza; s = escala (r = 130*s)
function pj(x,y,s,o={}){const r=130*s, t=o.t||0, m=o.m||0;
 const suit=o.traje||'#1f1f24', camisa=o.camisa||'#fff', corbata=o.corbata||'#2563eb';
 const by=y+r*.95, bw=r*1.25, bh=r*1.6;
 const arm=(side,p)=>{const sx=x+side*bw*.48,sy=by+r*.25;let ex,ey;
  if(p==='up'){ex=sx+side*r*.5;ey=sy-r*1.3-Math.abs(Math.sin(t*8))*r*.15;}
  else if(p==='point'){ex=sx+side*r*1.2;ey=sy-r*.4;}
  else if(p==='hold'){ex=x+side*r*.2;ey=sy+r*.55;}
  else if(p==='shake'){ex=sx+side*r*.4;ey=sy+r*.2+Math.sin(t*20)*r*.08;}
  else {ex=sx+side*r*.15;ey=sy+r*1.15;}
  return `<path d="M${sx} ${sy} L${ex} ${ey}" stroke="${OUT}" stroke-width="${r*.26}" stroke-linecap="round"/><path d="M${sx} ${sy} L${ex} ${ey}" stroke="${suit}" stroke-width="${r*.26-10}" stroke-linecap="round"/><circle cx="${ex}" cy="${ey}" r="${r*.16}" fill="#fff" stroke="${OUT}" stroke-width="5"/>`;};
 let out=`<g opacity="${o.a===undefined?1:o.a}">`;
 if(!o.sinCuerpo){
  out+=arm(-1,o.l||'down')+arm(1,o.r||'down');
  out+=`<path d="M${x-bw/2} ${by+bh} L${x-bw/2+10} ${by+r*.2} Q${x} ${by-r*.12} ${x+bw/2-10} ${by+r*.2} L${x+bw/2} ${by+bh}Z" fill="${suit}" stroke="${OUT}" stroke-width="${SW}"/>`;
  if(!o.vestido) out+=`<path d="M${x-r*.28} ${by} L${x} ${by+r*.5} L${x+r*.28} ${by}Z" fill="${camisa}" stroke="${OUT}" stroke-width="4"/>${o.sinCorbata?'':`<path d="M${x} ${by+r*.05} L${x+r*.1} ${by+r*.2} L${x+r*.06} ${by+r*.8} L${x} ${by+r*.92} L${x-r*.06} ${by+r*.8} L${x-r*.1} ${by+r*.2}Z" fill="${corbata}" stroke="${OUT}" stroke-width="4"/>`}`;}
 if(o.pelo==='mama'||o.pelo==='senora') out+=`<g transform="translate(${x},${y})">${pelo(o.pelo,r).split('</path>')[0]}</path></g>`;
 out+=`<circle cx="${x}" cy="${y}" r="${r}" fill="#fff" stroke="${OUT}" stroke-width="${SW+1}"/><g transform="translate(${x},${y})">${cara(o.cara||'neutral',r,t,m)}${o.pelo&&o.pelo!=='mama'?pelo(o.pelo,r):''}${o.pelo==='mama'?`<path d="M${-r*.95} ${-r*.2} Q${-r*.6} ${-r*1.05} ${r*.2} ${-r*.98} Q${r*.85} ${-r*.9} ${r*.95} ${-r*.2} Q${r*.5} ${-r*.75} ${-r*.95} ${-r*.2}Z" fill="#4a2c1d" stroke="${OUT}" stroke-width="5"/>`:''}${o.birrete?`<path d="M${-r*1.1} ${-r*.95} L0 ${-r*1.35} L${r*1.1} ${-r*.95} L0 ${-r*.6}Z" fill="${OUT}"/><path d="M${r*.6} ${-r*.95} L${r*.75} ${-r*.4}" stroke="#f7c948" stroke-width="6"/>`:''}</g>`;
 return out+'</g>';}
const PROTA=o=>Object.assign({pelo:'corto',corbata:'#2563eb',traje:'#2d3a4a'},o);
const JEFE=o=>Object.assign({cara:'cool',traje:'#111',corbata:'#e10600'},o);
// ---------- objetos ----------
const escritorio=(x,y,w)=>`<rect x="${x-w/2}" y="${y}" width="${w}" height="44" rx="8" fill="#c9a06b" stroke="${OUT}" stroke-width="${SW}"/><rect x="${x-w/2+30}" y="${y+44}" width="34" height="300" fill="#b48a57" stroke="${OUT}" stroke-width="${SW}"/><rect x="${x+w/2-64}" y="${y+44}" width="34" height="300" fill="#b48a57" stroke="${OUT}" stroke-width="${SW}"/>`;
const monitor=(x,y,s=1)=>`<g transform="translate(${x},${y}) scale(${s})"><rect x="-110" y="-150" width="220" height="150" rx="10" fill="#8d8d8d" stroke="${OUT}" stroke-width="${SW}"/><rect x="-92" y="-134" width="184" height="118" fill="#cfe3ef"/><rect x="-14" y="0" width="28" height="40" fill="#8d8d8d" stroke="${OUT}" stroke-width="5"/><rect x="-70" y="38" width="140" height="18" rx="6" fill="#8d8d8d" stroke="${OUT}" stroke-width="5"/></g>`;
function papeles(x,y,h,w=170,t=0){let s='';const n=Math.max(0,Math.floor(h/9));for(let i=0;i<n;i++){const dx=Math.sin(i*1.7)*8;s+=`<rect x="${x-w/2+dx}" y="${y-i*9-10}" width="${w}" height="10" fill="#fff" stroke="#555" stroke-width="2"/>`;}
 if(n>3)s+=`<rect x="${x-w/2+Math.sin(t*3)*6}" y="${y-n*9-16}" width="${w}" height="14" fill="#fff" stroke="#555" stroke-width="3" transform="rotate(${Math.sin(t*2)*4} ${x} ${y-n*9})"/>`;return s;}
function monedas(x,y,w,h){let s=`<path d="M${x-w/2} ${y} Q${x} ${y-h*2} ${x+w/2} ${y}Z" fill="#f2c230" stroke="#b8860b" stroke-width="5"/>`;for(let i=0;i<40;i++){const a=(i*0.618)%1,b=((i*0.37)%1);const cx=x-w/2+a*w,cy=y-b*h*(1-Math.abs(a-.5)*1.6)-8;s+=`<ellipse cx="${cx}" cy="${cy}" rx="18" ry="9" fill="#ffd84d" stroke="#b8860b" stroke-width="3"/>`;}return s;}
function trofeo(x,y,s,t,brillo=0){return `<g transform="translate(${x},${y}) scale(${s})">${brillo>0?`<circle r="${150+10*Math.sin(t*9)}" fill="#fff6b0" opacity="${.6*brillo}"/>`+[...Array(8)].map((_,i)=>`<path transform="rotate(${i*45+t*40})" d="M0 -120 L10 -200 L-10 -200Z" fill="#ffe066" opacity="${brillo}"/>`).join(''):''}
 <path d="M-70 -90 L70 -90 L60 -10 Q40 40 0 45 Q-40 40 -60 -10Z" fill="#f5c518" stroke="${OUT}" stroke-width="6"/><path d="M-70 -80 Q-120 -80 -105 -30 Q-95 0 -58 -10 M70 -80 Q120 -80 105 -30 Q95 0 58 -10" stroke="${OUT}" stroke-width="12" fill="none"/><path d="M-70 -80 Q-120 -80 -105 -30 Q-95 0 -58 -10 M70 -80 Q120 -80 105 -30 Q95 0 58 -10" stroke="#f5c518" stroke-width="6" fill="none"/>
 <rect x="-14" y="45" width="28" height="40" fill="#e0ae10" stroke="${OUT}" stroke-width="5"/><rect x="-55" y="85" width="110" height="30" rx="6" fill="#8a5a2b" stroke="${OUT}" stroke-width="5"/></g>`;}
const hojaVida=(x,y,s=1,rot=0)=>`<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})"><rect x="-60" y="-80" width="120" height="160" fill="#fff" stroke="${OUT}" stroke-width="5"/><circle cx="-28" cy="-46" r="16" fill="#cbd5e1" stroke="${OUT}" stroke-width="3"/><rect x="-2" y="-56" width="46" height="8" fill="#94a3b8"/><rect x="-2" y="-40" width="34" height="8" fill="#94a3b8"/>${[0,1,2,3].map(i=>`<rect x="-44" y="${-10+i*20}" width="88" height="7" fill="#cbd5e1"/>`).join('')}${T_(0,74,'HOJA DE VIDA',13,'#64748b')}</g>`;
function puerta(x,y,cierre,t,lbl=''){ // cierre 0 abierta, 1 cerrada
 const w=230,h=400,dw=w*(1-.85*(1-cierre));return `<rect x="${x-w/2-14}" y="${y-14}" width="${w+28}" height="${h+14}" fill="#7a5230" stroke="${OUT}" stroke-width="${SW}"/><rect x="${x-w/2}" y="${y}" width="${w}" height="${h}" fill="#2a2a2a"/>
 <path d="M${x-w/2} ${y} L${x-w/2+dw} ${y+20*(1-cierre)} L${x-w/2+dw} ${y+h-20*(1-cierre)} L${x-w/2} ${y+h}Z" fill="#a8683a" stroke="${OUT}" stroke-width="${SW}"/><circle cx="${x-w/2+dw-30}" cy="${y+h/2}" r="12" fill="#f2c230" stroke="${OUT}" stroke-width="4"/>${lbl?T_(x,y-36,lbl,40):''}`;}
const bang=(x,y,k,txt='¡PUM!')=>k>0?`<g transform="translate(${x},${y}) scale(${back(k)}) rotate(-8)"><path d="M0 -110 L30 -50 L100 -70 L60 -10 L120 30 L50 40 L60 110 L0 60 L-60 110 L-50 40 L-120 30 L-60 -10 L-100 -70 L-30 -50Z" fill="#ffe066" stroke="${OUT}" stroke-width="6"/>${T_(0,16,txt,46)}</g>`:'';
function sello(x,y,txt,p,col='#16a34a',fs=80,rot=-10){if(p<=0)return '';const k=lerp(2.4,1,eo(pp(p,0,.4))),a=clamp(p/.15);const w=txt.length*fs*.64+70;return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${k})" opacity="${a}"><rect x="${-w/2}" y="${-fs*.78}" width="${w}" height="${fs*1.5}" rx="16" fill="#fff" fill-opacity=".85" stroke="${col}" stroke-width="12"/>${T_(0,fs*.36,txt,fs,col)}</g>`;}
const burbuja=(x,y,txt,p,fs=56,tail=null,bg='#fff')=>{if(p<=0)return '';const k=back(p),w=txt.length*fs*.6+80,h=fs*1.9;return `<g transform="translate(${x},${y}) scale(${k})">${tail?`<path d="M-30 ${h/2-6} L30 ${h/2-6} L${tail[0]} ${tail[1]}Z" fill="${bg}" stroke="${OUT}" stroke-width="5"/>`:''}<rect x="${-w/2}" y="${-h/2}" width="${w}" height="${h}" rx="${h/2.4}" fill="${bg}" stroke="${OUT}" stroke-width="6"/>${tail?`<path d="M-26 ${h/2-8} L26 ${h/2-8}" stroke="${bg}" stroke-width="10"/>`:''}${T_(0,fs*.36,txt,fs)}</g>`;};
const billete=(x,y,s=1,rot=0)=>`<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})"><rect x="-70" y="-34" width="140" height="68" rx="8" fill="#7bc67e" stroke="${OUT}" stroke-width="5"/><circle r="20" fill="#c9eccb" stroke="${OUT}" stroke-width="3"/>${T_(0,10,'$',28,'#2f7d32')}</g>`;
const titulo=(txt,p,y=470,bg='#e10600',fg='#fff',fs=70)=>p>0?chip(540,y,txt,{p,bg,fg,fs,w:txt.length*fs*.62+80}):'';
function perro(x,y,s,t){return `<g transform="translate(${x},${y}) scale(${s}) rotate(${Math.sin(t*10)*4})"><ellipse cx="-95" cy="-30" rx="40" ry="80" fill="#8a5a2b" stroke="${OUT}" stroke-width="6" transform="rotate(20 -95 -30)"/><ellipse cx="95" cy="-30" rx="40" ry="80" fill="#8a5a2b" stroke="${OUT}" stroke-width="6" transform="rotate(-20 95 -30)"/>
 <circle r="110" fill="#d9a066" stroke="${OUT}" stroke-width="6"/><circle cx="-38" cy="-20" r="13" fill="${OUT}"/><circle cx="38" cy="-20" r="13" fill="${OUT}"/><path d="M-38 -48 L-14 -38 M38 -48 L14 -38" stroke="${OUT}" stroke-width="7"/>
 <ellipse cx="0" cy="22" rx="24" ry="16" fill="${OUT}"/><path d="M-40 52 Q0 ${80+10*Math.sin(t*20)} 40 52Z" fill="#7a1f1f" stroke="${OUT}" stroke-width="5"/><path d="M-26 52 L-18 70 L-10 52 M10 52 L18 70 L26 52" fill="#fff" stroke="${OUT}" stroke-width="3"/></g>`;}

function atLast(w){let r=null;for(const x of WORDS){if(x.w.toLowerCase().replace(/[^a-záéíóúñü0-9]/g,'')===w)r=x.t0;}return r;}
function buildScenes(){
const P=TIM.segs.map(s=>s.start), END=TIM.total+.5;
const oficinaCompleta=(t,o={})=>{ // como el video de referencia: jefe arriba en su montaña de monedas, empleado grande abajo
  const pil=o.pil||0, trof=o.trof||0;
  return oficina(t)+monedas(540,660,640,180)+pj(540,440,.6,JEFE({t,cara:o.jefeCara||'cool',r:o.jefeR||'down',l:o.jefeL||'down',m:o.jefeM||0}))+
    escritorio(540,1330,980)+monitor(250,1330,1.1)+papeles(160,1330,60+pil*620,190,t)+papeles(920,1330,60+pil*720,190,t+1)+
    pj(560,1120,1.1,PROTA({t,cara:o.cara||'cry',l:o.l||'down',r:o.r||'down',m:o.m||0}))+(trof>0?trofeo(600,1260,trof*.95,t,o.brillo||0):'');};
// 0 — gancho: ¿así te pagan a ti también?
scene(0,P[1],(t)=>{const z=1+.06*Math.sin(clamp(t/2)*Math.PI);
  return `<g transform="translate(540,1000) scale(${z}) translate(-540,-1000)">`+oficinaCompleta(t,{pil:eo(pp(t,0,2)),trof:pop(t,.5,.4),brillo:pp(t,.9,.4),cara:t>1?'stars':'cry'})+'</g>'+titulo('¿ASÍ TE PAGAN?',pp(t,.1,.35),1720,'#111','#facc15',84);});
// 1 — mamá: estudia, gradúate y sé una persona de bien
scene(P[1],P[2],(t)=>{const g=pp(t,at('gradúate')-.1,.4);
  return sala(t)+pj(220,1020,.95,{t,pelo:'mama',vestido:true,traje:'#e46a9c',sinCorbata:true,cara:'smile',r:'point',m:talking(t,1)})+
   pj(860,1020,.95,{t,pelo:'papa',traje:'#7a5a3a',camisa:'#f3e3c9',corbata:'#7a5a3a',cara:'smile'})+pj(540,1180,.8,PROTA({t,cara:g>0?'happy':'neutral',birrete:g>0,r:g>0?'up':'hold',traje:'#2d3a4a'}))+
   (g>0?`<g transform="translate(700,1160) rotate(-20) scale(${back(g)})"><rect x="-70" y="-22" width="140" height="44" rx="22" fill="#fff" stroke="${OUT}" stroke-width="5"/><rect x="-10" y="-22" width="20" height="44" fill="#e10600"/></g>`:'')+
   titulo('ESTUDIA',pp(t,at('estudia')-.1,.35),420,'#2563eb')+titulo('PERSONA DE BIEN',pp(t,at('bien')-.3,.35),540,'#16a34a','#fff',54);});
// 2 — papá: sal a buscar empleo
scene(P[2],P[3],(t)=>sala(t)+pj(220,1020,.95,{t,pelo:'mama',vestido:true,traje:'#e46a9c',sinCorbata:true,cara:'smile'})+
  pj(860,1020,.95,{t,pelo:'papa',traje:'#7a5a3a',camisa:'#f3e3c9',corbata:'#7a5a3a',cara:'neutral',l:'point',m:talking(t,2)})+pj(540,1180,.8,PROTA({t,cara:'shock',r:'hold'}))+
  hojaVida(620,1360,.9,-8)+titulo('¡A BUSCAR EMPLEO!',pp(t,at('empleo')-.2,.35),440,'#111','#fff',64));
// 3 — imprimir hojas de vida cuesta plata (encadenado: sale hoja tras hoja y la plata se va)
scene(P[3],P[4],(t)=>{const l=t-P[3],tp=at('imprimiendo')||P[3]+1;let hv='';
  for(let i=0;i<10;i++){const q=pp(t,tp-.2+i*.22,.5);if(q>0)hv+=hojaVida(lerp(540,180+(i%5)*180,eo(q)),lerp(1060,1500-Math.floor(i/5)*60,eo(q))-i*4,.7,(i*23)%30-15);}
  let plata='';const tg=at('gastas')||P[3]+.5;for(let i=0;i<8;i++){const d=t-(tg+i*.15);if(d>0&&d<1.5)plata+=billete(880+d*120*Math.sin(i),1220-d*900+600*d*d,.8,i*40+d*200);}
  const gasto=Math.round(clamp((t-tg)/2.2)*120);
  return oficina(t)+`<g transform="translate(540,1000)"><rect x="-230" y="-100" width="460" height="200" rx="24" fill="#9ca3af" stroke="${OUT}" stroke-width="${SW}"/><rect x="-170" y="-150" width="340" height="60" fill="#fff" stroke="${OUT}" stroke-width="5"/><rect x="-180" y="60" width="360" height="24" rx="10" fill="#374151"/><circle cx="170" cy="-40" r="16" fill="${t%0.4<.2?'#22c55e':'#16a34a'}"/></g>`+
   hv+pj(880,880,.7,PROTA({t,cara:'sad'}))+plata+(gasto>0?chip(860,1150,'-$'+gasto+'.000',{bg:'#dc2626',fg:'#fff',fs:50,w:330}):'')+titulo('HOJAS DE VIDA',pp(t,at('hojas')-.2,.35),440,'#111','#fff',66);});
// 4 — señor: "No." (la cámara sigue la hoja de vida hasta la puerta)
scene(P[4],P[5],(t)=>{const l=t-P[4],k=eio(pp(l,0,.5));
  return calle(t,lerp(0,0,k))+puerta(540,1180,0,t)+pj(540,1050,.85,{t,traje:'#475569',corbata:'#334155',cara:'angry',r:'shake',m:talking(t,4)})+hojaVida(lerp(1100,700,k),lerp(1500,1350,k),1,-10)+
   sello(540,700,'NO',pp(t,P[4]+.05,.4),'#dc2626',150);});
// 5 — señora: "No hay vacantes."
scene(P[5],P[6],(t)=>calle(t,300)+puerta(540,1180,0,t)+pj(540,1050,.85,{t,pelo:'senora',vestido:true,traje:'#7c3aed',sinCorbata:true,cara:'neutral',m:talking(t,5)})+
  `<g transform="translate(540,1500) rotate(${Math.sin(t*6)*3}) scale(${pop(t,P[5],.35)})"><rect x="-260" y="-70" width="520" height="140" rx="14" fill="#fff" stroke="${OUT}" stroke-width="${SW}"/>${T_(0,22,'NO HAY VACANTES',56,'#dc2626')}</g>`);
// 6 — todos dicen que no y te cierran la puerta (encadenado: 3 puertas se cierran una tras otra)
scene(P[6],P[7],(t)=>{const tc=at('cierran')||P[6]+1;let s=calle(t,560);
  [200,540,880].forEach((x,i)=>{const c=eo(pp(t,tc-.5+i*.3,.18));s+=puerta(x,800,c,t);s+=bang(x,780,pp(t,tc-.5+i*.3+.15,.25)*(1-pp(t,tc+i*.3+.5,.3)));});
  return s+pj(540,1380,.95,PROTA({t,cara:'cry'}))+[0,1,2].map(i=>hojaVida(300+i*240,1760+Math.sin(t*3+i)*10,.7,i*20-20)).join('')+titulo('TODOS DICEN QUE NO',pp(t,at('todos')-.2,.35),460,'#111','#fff',60);});
// 7 — jefe: "¡Contratado!"
scene(P[7],P[8],(t)=>{let conf='';const d=t-P[7];for(let i=0;i<30;i++){const a=i*2.39,v=500+i%5*90;if(d<2)conf+=`<rect x="${540+Math.cos(a)*v*d}" y="${900+Math.sin(a)*v*d-400*d+900*d*d}" width="18" height="12" fill="${['#e10600','#facc15','#2563eb','#16a34a'][i%4]}" transform="rotate(${i*40+d*500} ${540+Math.cos(a)*v*d} ${900+Math.sin(a)*v*d-400*d+900*d*d})"/>`;}
  return oficina(t)+pj(300,1000,1.05,JEFE({t,r:'point',m:talking(t,7)}))+pj(790,1080,.95,PROTA({t,cara:'stars',l:'up',r:'up'}))+conf+sello(540,560,'¡CONTRATADO!',pp(t,P[7]+.05,.45),'#16a34a',90);});
// 8 — haciendo algo que no estudiaste ni te gusta… la necesidad tiene cara de perro
scene(P[8],P[9],(t)=>{const tn=at('estudiaste')||P[8]+2, tpe=at('perro')||P[8]+5;let belt='';
  for(let i=0;i<9;i++){const x=((t*160+i*150)%1350)-150;belt+=`<rect x="${x}" y="1112" width="110" height="80" fill="#fff" stroke="#555" stroke-width="3"/><rect x="${x+12}" y="1130" width="86" height="8" fill="#cbd5e1"/>`;}
  return oficina(t)+`<rect x="-20" y="1190" width="1120" height="50" rx="25" fill="#4b5563" stroke="${OUT}" stroke-width="${SW}"/>`+[...Array(9)].map((_,i)=>`<circle cx="${i*130+40}" cy="1215" r="14" fill="#9ca3af" stroke="${OUT}" stroke-width="4"/>`).join('')+belt+
   pj(540,880,1.05,PROTA({t,cara:t>tpe?'angry':'cry',l:'hold',r:'shake'}))+
   burbuja(300,520,'NO ESTUDIÉ ESTO',pp(t,tn-.2,.35),48,[60,110])+burbuja(790,620,'NI ME GUSTA',pp(t,(at('gusta')||tn+1)-.2,.35),48,[-60,110])+
   (t>tpe-.3?`<g transform="translate(830,1530)">${perro(0,0,pop(t,tpe-.3,.4)*1.25,t)}</g>`+chip(830,1780,'NECESIDAD',{p:pp(t,tpe,.35),bg:'#111',fg:'#fff',fs:44}):'')+
   sello(300,1560,'SÍ O SÍ',pp(t,(at('sí',2)||tpe+1)-.05,.4),'#dc2626',70);});
// 9 — "Y te pagan así:" (redoble: la cámara se acerca al escritorio)
scene(P[9],P[10],(t)=>{const z=lerp(1,1.35,eio(pp(t-P[9],0,1.2)));
  return `<g transform="translate(560,1100) scale(${z}) translate(-560,-1100)">`+oficinaCompleta(t,{pil:.1,cara:'shock'})+'</g>'+titulo('Y TE PAGAN ASÍ…',pp(t,P[9]+.05,.35),1720,'#111','#facc15',72);});
// 10 — jefe: ¡wow, sí que eres bueno! toma tu trofeo… y otro cargo con más tareas
scene(P[10],P[11],(t)=>{const tt=at('trofeo')||P[10]+2, tc=at('cargo')||P[10]+3.5;
  return oficinaCompleta(t,{pil:.15+.55*eo(pp(t,tc,1.2)),trof:pop(t,tt-.2,.45),brillo:pp(t,tt,.4),cara:t>tt?'stars':'shock',jefeCara:'cool',jefeR:'up',jefeM:talking(t,10)})+
   burbuja(830,520,'¡WOW!',pp(t,P[10]+.05,.3),64,[-60,100],'#ffe066')+(t>tc-.2?`<g transform="translate(540,1400) scale(${pop(t,tc-.2,.35)})"><rect x="-200" y="-34" width="400" height="68" rx="10" fill="#111" stroke="#f5c518" stroke-width="5"/>${T_(0,14,'NUEVO CARGO',38,'#f5c518')}</g>`:'')+
   titulo('+ TAREAS',pp(t,(at('tareas')||tc+1)-.1,.35),1720,'#dc2626','#fff',60);});
// 11 — más responsabilidades, más trabajo… y el mismo sueldo
scene(P[11],P[12],(t)=>{const ts=at('sueldo')||P[12]-1;
  return oficinaCompleta(t,{pil:.7+.3*eo(pp(t,P[11],2)),trof:1,brillo:.5,cara:t>ts?'cry':'stars'})+
   chip(540,1640,'+ RESPONSABILIDADES',{p:pp(t,(at('responsabilidades')||P[11])-.2,.35),bg:'#111',fg:'#fff',fs:50})+chip(540,1760,'+ TRABAJO',{p:pp(t,(at('trabajo')||P[11]+1)-.2,.35),bg:'#111',fg:'#fff',fs:50})+
   sello(540,900,'MISMO SUELDO',pp(t,ts-.1,.45),'#dc2626',84);});
// 12 — yo fui empleado; hoy soy dueño de mi tiempo gracias a Sumiago (las hojas salen volando y todo se ilumina)
scene(P[12],P[13],(t)=>{const td=at('dueño')||P[12]+1.5, ts=at('sumiago')||P[12]+3;const k=eo(pp(t,td-.3,.7));
  let vuela='';for(let i=0;i<16;i++){const d=Math.max(0,t-(td-.3));vuela+=`<rect x="${(i%2?160:920)+(i%2?-1:1)*d*(300+i*40)}" y="${1100-i*40-d*(500+i*30)}" width="150" height="10" fill="#fff" stroke="#555" stroke-width="2" transform="rotate(${d*200*(i%2?1:-1)} 540 1000)"/>`;}
  return (k<1?`<g opacity="${1-k}">${oficina(t)}</g>`:'')+`<g opacity="${k}">${sunburst(t,'#ff5a3c','#e10600')}</g>`+(k<1?vuela:'')+
   pj(540,1000,1.15,PROTA({t,cara:k>.5?'happy':'neutral',sinCorbata:k>.5,traje:k>.5?'#e10600':'#2d3a4a',camisa:'#fff',l:k>.5?'up':'down',r:k>.5?'up':'down'}))+
   (k>.5?`<g transform="translate(860,1280) scale(${pop(t,td,.4)})"><circle r="110" fill="#fff" stroke="${OUT}" stroke-width="${SW}"/><path d="M0 0 L0 -70 M0 0 L${Math.cos(t*3)*55} ${Math.sin(t*3)*55}" stroke="${OUT}" stroke-width="10" stroke-linecap="round"/>${T_(0,160,'MI TIEMPO',40,'#fff','middle','stroke="#111" stroke-width="8" paint-order="stroke"')}</g>`:'')+
   titulo('YO FUI EMPLEADO',pp(t,P[12]+.05,.35)*(1-pp(t,td-.4,.2)),460,'#111','#fff',62)+titulo('DUEÑO DE MI TIEMPO',pp(t,td-.1,.35),460,'#111','#facc15',62)+
   (t>ts-.3?`<g transform="translate(540,1620) scale(${pop(t,ts-.3,.45)})"><rect x="-330" y="-90" width="660" height="230" rx="40" fill="#111" opacity=".85"/><image href="data:image/png;base64,${LOGO}" x="-280" y="-70" width="560" height="187"/></g>`:'')+
   chip(540,1840,'Red social de negocios',{p:pp(t,(at('red')||ts+1)-.2,.4),bg:'#fff',fg:'#111',fs:40});});
// 13 — comenta, suscríbete, like y el enlace de mi perfil
scene(P[13],END,(t)=>{const tc=at('comenta')||P[13]+1, ts=at('suscríbete')||P[13]+1.6, tl=at('like')||P[13]+2.2, te=at('enlace')||P[13]+3.2, tt=atLast('tareas')||P[13]+5;
  const sus=t>ts+.35, pul=1+.04*Math.sin(t*9);
  return sunburst(t,'#ff5a3c','#e10600')+pj(230,1430,.85,PROTA({t,cara:'happy',sinCorbata:true,traje:'#e10600',r:'point'}))+
   burbuja(560,560,'¡Me identifico! 🙋',pp(t,tc-.15,.35),50,[-80,110])+
   `<g transform="translate(540,800) scale(${pop(t,ts-.2,.35)*(sus?1:pul)})"><rect x="-260" y="-70" width="520" height="140" rx="70" fill="${sus?'#6b7280':'#fff'}" stroke="${OUT}" stroke-width="6"/>${T_(0,20,sus?'✓ SUSCRITO':'SUSCRIBIRME',54,sus?'#fff':'#e10600')}</g>`+
   `<g transform="translate(830,1000) scale(${pop(t,tl-.2,.35)})"><circle r="85" fill="#2563eb" stroke="#fff" stroke-width="8"/><path d="M-30 30 L-30 -10 L-8 -10 L8 -46 Q24 -46 20 -22 L18 -10 L36 -10 Q46 -6 42 6 L34 34 Q30 40 22 40 L-30 40Z" fill="#fff"/></g>`+
   `<g transform="translate(600,1200) scale(${pop(t,te-.2,.4)*pul})"><rect x="-300" y="-66" width="600" height="132" rx="66" fill="#111" stroke="#fff" stroke-width="6"/>${T_(0,20,'🔗 ENLACE EN MI PERFIL',46,'#fff')}</g>`+
   (t>te?`<path transform="translate(${900},${1080-14*Math.abs(Math.sin(t*6))})" d="M0 -60 L40 0 L14 0 L14 50 L-14 50 L-14 0 L-40 0Z" fill="#facc15" stroke="${OUT}" stroke-width="5"/>`:'')+
   `<g transform="translate(700,1500) scale(${pop(t,tt-.3,.4)})"><rect x="-230" y="-120" width="460" height="260" rx="24" fill="#fff" stroke="${OUT}" stroke-width="${SW}"/>${T_(0,-70,'TAREAS DIARIAS',38,'#e10600')}${[0,1,2].map(i=>`<rect x="-190" y="${-40+i*58}" width="40" height="40" rx="8" fill="${pp(t,tt+i*.3,.2)>0?'#16a34a':'#fff'}" stroke="${OUT}" stroke-width="4"/>${pp(t,tt+i*.3,.2)>0?`<path d="M-182 ${-20+i*58} L-172 ${-8+i*58} L-156 ${-30+i*58}" stroke="#fff" stroke-width="6" fill="none"/>`:''}<rect x="-130" y="${-28+i*58}" width="${[260,220,240][i]}" height="16" rx="8" fill="#d1d5db"/>`).join('')}</g>`;});
}
