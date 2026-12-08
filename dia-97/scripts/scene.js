// ===== utilidades =====
const W=1080,H=1920, RED='#e10600', RED2='#ff2a1f', DARK='#0c0c0f', GREY='#9a9aa2';
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lerp=(a,b,t)=>a+(b-a)*t;
const eo=t=>1-Math.pow(1-clamp(t),3);
const eio=t=>{t=clamp(t);return t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2};
const back=t=>{t=clamp(t);const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(t-1,3)+c1*Math.pow(t-1,2)};
const pp=(t,a,d=.45)=>clamp((t-a)/d);           // progreso local
const pop=(t,a,d=.45)=>back(pp(t,a,d));
const wob=(t,f=1,a=1)=>Math.sin(t*f*Math.PI*2)*a;

// ===== fondos =====
function bgDark(t,cx=540,cy=1050,r=620){
  return `<rect width="${W}" height="${H}" fill="${DARK}"/>
  <radialGradient id="gd" cx="${cx/W}" cy="${cy/H}" r="${r/W}" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="${RED}" stop-opacity=".42"/><stop offset=".55" stop-color="${RED}" stop-opacity=".12"/><stop offset="1" stop-color="${RED}" stop-opacity="0"/></radialGradient>
  <rect width="${W}" height="${H}" fill="url(#gd)" transform="scale(1,1)"/>
  ${dust(t,'#ffffff',.10)}`;
}
function bgLight(t){
  return `<rect width="${W}" height="${H}" fill="#f3f3f4"/>
  <radialGradient id="gl" cx=".5" cy=".55" r=".55"><stop offset="0" stop-color="${RED}" stop-opacity=".22"/><stop offset="1" stop-color="${RED}" stop-opacity="0"/></radialGradient>
  <rect width="${W}" height="${H}" fill="url(#gl)"/>${dust(t,RED,.10)}`;
}
function dust(t,c,o){let s='';for(let i=0;i<26;i++){const x=(i*397%1080), y=((i*733+t*(18+i%5*9))%1920); s+=`<circle cx="${x}" cy="${1920-y}" r="${2+i%4}" fill="${c}" opacity="${o}"/>`;}return s;}
function rays(t,col1,col2){let s=`<rect width="${W}" height="${H}" fill="${col2}"/>`;const n=18;for(let i=0;i<n;i++){const a0=(i/n)*Math.PI*2+t*.25,a1=a0+Math.PI/n;s+=`<path d="M540 1050 L${540+2200*Math.cos(a0)} ${1050+2200*Math.sin(a0)} L${540+2200*Math.cos(a1)} ${1050+2200*Math.sin(a1)}Z" fill="${col1}"/>`;}return s;}

// ===== personaje =====
// outfit: 'work' (camiseta gris + delantal), 'young' (camiseta gris), 'famous' (negro, gorra, gafas, cadena)
function person(x,y,s,opt={}){
  const o=Object.assign({outfit:'famous',pose:'idle',t:0,la:null,ra:null,blink:true,look:0,shirt:null,skin:null,cap:null,mus:false,mood:'ok',talk:0,hair:'#1b130e'},opt);
  const t=o.t, skin=o.skin||'#b8794f', skinD=o.skin?'#00000022':'#9c613c';
  const shirt=o.shirt||(o.outfit==='famous'?'#141418':'#8e8e95'), pants='#1b1b20';
  const bob=Math.sin(t*2.2)*4;
  // brazos (ángulos en grados desde abajo)
  let la=12+wob(t,.35,3), ra=-12-wob(t,.35,3);
  if(o.pose==='wave'){ra=-150+wob(t,1.4,18);}
  if(o.pose==='phone'){ra=-125;}
  if(o.pose==='up'){la=160+wob(t,1.2,8);ra=-160-wob(t,1.2,8);}
  if(o.pose==='carry'){la=-70;ra=70;}
  if(o.pose==='tray'){ra=-110;}
  if(o.la!==null)la=o.la; if(o.ra!==null)ra=o.ra;
  const arm=(sx,ang,hand)=>`<g transform="translate(${sx},-455) rotate(${ang})"><rect x="-24" y="0" width="48" height="215" rx="24" fill="${shirt}"/><rect x="-20" y="150" width="40" height="70" rx="20" fill="${o.outfit==='famous'?shirt:skin}"/><circle cx="0" cy="228" r="27" fill="${skin}"/>${hand||''}</g>`;
  let phone='';
  if(o.pose==='phone') phone=`<g transform="translate(0,230) rotate(${-ra-15})"><rect x="-28" y="-62" width="56" height="100" rx="10" fill="#1d4ed8" stroke="#111" stroke-width="5"/><rect x="-21" y="-54" width="42" height="80" rx="5" fill="#60a5fa"/></g>`;
  let tray='';
  if(o.pose==='tray') tray=`<g transform="translate(0,240) rotate(${-ra})"><rect x="-80" y="-8" width="160" height="12" rx="6" fill="#c9c9cf"/><rect x="-60" y="-56" width="26" height="48" rx="6" fill="#fff" opacity=".9"/><rect x="-14" y="-62" width="28" height="54" rx="6" fill="${RED}"/><rect x="32" y="-52" width="24" height="44" rx="6" fill="#fff" opacity=".9"/></g>`;
  const blink=(o.blink && (t%3.1)<.12)?1:0;
  const hx=o.look*8;
  let head=`<g transform="translate(0,-600)">
   <rect x="-26" y="40" width="52" height="60" fill="${skinD}"/>
   <ellipse cx="-74" cy="0" rx="16" ry="24" fill="${skinD}"/><ellipse cx="74" cy="0" rx="16" ry="24" fill="${skinD}"/>
   <ellipse cx="0" cy="0" rx="74" ry="92" fill="${skin}"/>`;
  if(o.outfit==='famous'){
    head+=`<path d="M-80 -30 Q-80 -118 0 -120 Q80 -118 80 -30 Z" fill="#101014"/><rect x="-82" y="-40" width="164" height="22" rx="8" fill="#1a1a20"/>
     <rect x="${-62+hx}" y="-10" width="56" height="34" rx="12" fill="#0a0a0c"/><rect x="${6+hx}" y="-10" width="56" height="34" rx="12" fill="#0a0a0c"/><rect x="${-8+hx}" y="-2" width="16" height="6" fill="#0a0a0c"/>
     <rect x="${-55+hx}" y="-5" width="18" height="6" rx="3" fill="${RED}" opacity=".85"/><rect x="${13+hx}" y="-5" width="18" height="6" rx="3" fill="${RED}" opacity=".85"/>
     <path d="M-14 58 Q0 86 14 58 Q0 70 -14 58Z" fill="#2a1a12"/><path d="M-20 44 Q0 54 20 44" stroke="#5b3523" stroke-width="5" fill="none" stroke-linecap="round"/>`;
  }else{
    const mouth=o.talk>0.05?`<ellipse cx="0" cy="50" rx="${12+6*o.talk}" ry="${3+14*o.talk}" fill="#4a1a12"/>`:(o.mood==='sad'?`<path d="M-18 56 Q0 42 18 56" stroke="#5b3523" stroke-width="5" fill="none" stroke-linecap="round"/>`:(o.mood==='happy'?`<path d="M-22 42 Q0 66 22 42 Z" fill="#4a1a12"/>`:`<path d="M-18 46 Q0 58 18 46" stroke="#5b3523" stroke-width="5" fill="none" stroke-linecap="round"/>`));
    const brow=o.mood==='sad'?`<path d="M-42 -16 L-14 -28" stroke="${o.hair}" stroke-width="6" stroke-linecap="round"/><path d="M14 -28 L42 -16" stroke="${o.hair}" stroke-width="6" stroke-linecap="round"/>`:`<path d="M-40 -18 L-14 -22" stroke="${o.hair}" stroke-width="6" stroke-linecap="round"/><path d="M14 -22 L40 -18" stroke="${o.hair}" stroke-width="6" stroke-linecap="round"/>`;
    head+=`<path d="M-76 -20 Q-86 -112 -10 -108 Q40 -128 72 -92 Q90 -60 78 -22 Q64 -66 30 -70 Q-30 -60 -76 -20Z" fill="${o.hair}"/>
     <ellipse cx="${-26+hx}" cy="4" rx="8" ry="${blink?1.5:10}" fill="#1a1a1a"/><ellipse cx="${26+hx}" cy="4" rx="8" ry="${blink?1.5:10}" fill="#1a1a1a"/>
     ${brow}${o.mus?`<path d="M-30 32 Q0 18 30 32 Q0 30 -30 32Z" fill="${o.hair}" stroke="${o.hair}" stroke-width="8" stroke-linejoin="round"/>`:''}${mouth}`;
    if(o.cap) head+=`<path d="M-80 -34 Q-80 -122 0 -124 Q80 -122 80 -34 Z" fill="${o.cap}"/><path d="M-10 -40 Q60 -48 128 -30 L124 -16 Q60 -30 -10 -24Z" fill="${o.cap}"/><rect x="-82" y="-42" width="164" height="14" rx="6" fill="#00000040"/>`;
  }
  head+='</g>';
  let chest='';
  if(o.outfit==='famous') chest=`<path d="M-60 -470 Q0 -360 60 -470" stroke="#d9d9df" stroke-width="9" fill="none" stroke-dasharray="3 9" stroke-linecap="round"/><circle cx="0" cy="-398" r="16" fill="none" stroke="#d9d9df" stroke-width="7"/>`;
  if(o.outfit==='work') chest=`<rect x="-82" y="-360" width="164" height="215" rx="14" fill="#151518"/><rect x="-46" y="-470" width="10" height="120" fill="#151518"/><rect x="36" y="-470" width="10" height="120" fill="#151518"/>`;
  let cross='';
  if(o.pose==='cross') cross=`<rect x="-112" y="-372" width="224" height="58" rx="29" fill="${shirt}" stroke="#000" stroke-opacity=".25" stroke-width="4"/><circle cx="-112" cy="-343" r="26" fill="${skin}"/><circle cx="112" cy="-343" r="26" fill="${skin}"/>`;
  const arms= o.pose==='cross'?'':arm(-100,la)+arm(100,ra,phone+tray);
  return `<g transform="translate(${x},${y+bob}) scale(${s})">
   <ellipse cx="0" cy="${-bob/s+6}" rx="120" ry="20" fill="#000" opacity=".25"/>
   <rect x="-70" y="-250" width="56" height="240" rx="18" fill="${pants}"/><rect x="14" y="-250" width="56" height="240" rx="18" fill="${pants}"/>
   <ellipse cx="-44" cy="-8" rx="50" ry="22" fill="#f4f4f6"/><ellipse cx="44" cy="-8" rx="50" ry="22" fill="#f4f4f6"/>
   <rect x="-108" y="-500" width="216" height="280" rx="46" fill="${shirt}"/>
   ${chest}${arms}${cross}${head}</g>`;
}
function silhouette(x,y,s,col,label,op=1){ // mamá / abuela / papá
  return `<g transform="translate(${x},${y}) scale(${s})" opacity="${op}"><circle cx="0" cy="-470" r="70" fill="${col}"/><path d="M-110 0 L-110 -300 Q-110 -390 0 -390 Q110 -390 110 -300 L110 0Z" fill="${col}"/>${label?`<text x="0" y="60" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="44" fill="#fff">${label}</text>`:''}</g>`;
}
function chip(x,y,txt,o={}){ // etiqueta con máscara
  const p=o.p===undefined?1:o.p, fs=o.fs||44, w=o.w||(txt.length*fs*.58+60), h=fs*1.7;
  const bg=o.bg||'#fff', fg=o.fg||'#111';
  return `<g transform="translate(${x},${y}) rotate(${o.rot||0})"><clipPath id="c${Math.round(x)}${Math.round(y)}"><rect x="${-w/2}" y="${-h/2}" width="${w*eo(p)}" height="${h}"/></clipPath>
  <g clip-path="url(#c${Math.round(x)}${Math.round(y)})"><rect x="${-w/2}" y="${-h/2}" width="${w}" height="${h}" rx="${h/2.6}" fill="${bg}" ${o.stroke?`stroke="${o.stroke}" stroke-width="5"`:''}/>
  <text x="0" y="${fs*.36}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="${fs}" fill="${fg}">${txt}</text></g></g>`;
}
function card(x,y,sc,inner,rot=0){return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${sc})"><rect x="-90" y="-90" width="180" height="180" rx="30" fill="#fff" stroke="#e4e4e7" stroke-width="4"/>${inner}</g>`;}
const sw=(x,y,s,c=RED)=>`<path transform="translate(${x},${y}) scale(${s})" d="M0 -60 L14 -14 L60 0 L14 14 L0 60 L-14 14 L-60 0 L-14 -14Z" fill="${c}"/>`;

// ===== escenas =====
const S=[];
const scene=(t0,t1,fn)=>S.push({t0,t1,fn});
function at(word,n=1){let c=0;for(const w of WORDS){if(w.w.toLowerCase().replace(/[^a-záéíóúñü0-9]/g,'')===word){c++;if(c===n)return w.t0;}}return null;}
