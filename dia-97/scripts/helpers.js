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

