logo=__import__('base64').b64encode(open('logo-sumiago-light.png','rb').read()).decode()
def page(w,h,layout):
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>html,body{{margin:0;width:{w}px;height:{h}px;overflow:hidden}}</style></head><body>
<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" id="sv"></svg>
<script>const WORDS=[];const TIM={{segs:[],total:1}};const LOGO="{logo}";</script><script src="scene.js"></script><script>
const t=0.8;
const car=(x,y,s)=>`<g transform="translate(${{x}},${{y}}) scale(${{s}})"><path d="M-420 0 L-400 -70 L-240 -120 L-60 -190 L120 -195 L300 -120 L430 -95 L450 -20 L430 0Z" fill="#141418" stroke="${{RED}}" stroke-width="7"/><path d="M-40 -175 L100 -178 L230 -118 L-170 -112Z" fill="#2b2b33"/><path d="M-390 -60 L-300 -78" stroke="${{RED2}}" stroke-width="10" stroke-linecap="round"/><circle cx="-260" cy="0" r="62" fill="#0a0a0c" stroke="#666" stroke-width="10"/><circle cx="270" cy="0" r="62" fill="#0a0a0c" stroke="#666" stroke-width="10"/><circle cx="-260" cy="0" r="22" fill="${{RED}}"/><circle cx="270" cy="0" r="22" fill="${{RED}}"/></g>`;
const crate=(x,y,s)=>`<g transform="translate(${{x}},${{y}}) scale(${{s}})"><circle cx="30" cy="-10" r="22" fill="#e10600"/><circle cx="66" cy="-2" r="22" fill="#f59e0b"/><circle cx="102" cy="-10" r="22" fill="#16a34a"/><circle cx="138" cy="-2" r="22" fill="#facc15"/><circle cx="174" cy="-10" r="22" fill="#ef4444"/><rect x="0" y="0" width="210" height="90" rx="8" fill="#b7793f"/><rect x="0" y="30" width="210" height="10" fill="#8d5a2b"/></g>`;
const T=(x,y,txt,fs,fill,anchor='middle',extra='')=>`<text x="${{x}}" y="${{y}}" text-anchor="${{anchor}}" font-family="Poppins" font-weight="700" font-size="${{fs}}" fill="${{fill}}" stroke="#000" stroke-width="${{fs/9}}" paint-order="stroke" ${{extra}}>${{txt}}</text>`;
document.getElementById('sv').innerHTML=({layout});
</script></body></html>'''
movil='''rays(0.4,'#a80400','#d40500')+`<rect width="1080" height="1920" fill="url(#vg)"/><radialGradient id="vg" cx=".5" cy=".5" r=".75"><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".75"/></radialGradient><rect width="1080" height="1920" fill="url(#vg)"/>`+
 `<image href="data:image/png;base64,${LOGO}" x="300" y="70" width="480" height="160"/>`+
 T(540,400,'DE LA PLAZA',118,'#fff')+T(540,530,'DE MERCADO',118,'#fff')+T(540,665,'AL LAMBORGHINI',104,'#facc15')+
 `<g transform="rotate(-4 540 800)"><rect x="170" y="735" width="740" height="125" rx="24" fill="#fff"/>`+T(540,822,'¿CÓMO LO HIZO?',80,'#e10600','middle','stroke-width="0"')+`</g>`+
 crate(30,1480,.95)+person(230,1640,.72,{t,outfit:'work',pose:'idle'})+
 `<path d="M360 1150 Q440 1060 520 1110" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M505 1080 l40 35 l-52 12z" fill="#fff"/>`+
 car(760,1800,.85)+person(700,1800,.86,{t,outfit:'famous',pose:'up'})+
 `<g transform="translate(850,940) rotate(8)"><rect x="-150" y="-55" width="300" height="110" rx="55" fill="#111" stroke="#fff" stroke-width="6"/>`+T(0,22,'25 AÑOS',58,'#fff','middle','stroke-width="0"')+`</g>`+
 `<rect x="0" y="1800" width="1080" height="120" fill="#000" opacity=".85"/>`+T(540,1880,'Su historia real 👇',60,'#fff','middle','stroke-width="0"')'''
pc='''`<rect width="1920" height="1080" fill="#d40500"/><g transform="translate(900,-480)">`+rays(0.4,'#a80400','#d40500').replace('<rect width="1080" height="1920" fill="#d40500"/>','')+`</g>`+`<radialGradient id="vg" cx=".5" cy=".5" r=".75"><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".75"/></radialGradient><rect width="1920" height="1080" fill="url(#vg)"/>`+
 `<image href="data:image/png;base64,${LOGO}" x="70" y="50" width="330" height="110"/>`+
 T(80,330,'DE LA PLAZA',120,'#fff','start')+T(80,460,'DE MERCADO',120,'#fff','start')+T(80,590,'AL LAMBORGHINI',110,'#facc15','start')+
 `<g transform="rotate(-3 420 700)"><rect x="80" y="640" width="680" height="120" rx="24" fill="#fff"/>`+T(420,724,'¿CÓMO LO HIZO?',78,'#e10600','middle','stroke-width="0"')+`</g>`+
 crate(980,880,.8)+person(1100,1040,.55,{t,outfit:'work',pose:'idle'})+
 `<path d="M1190 620 Q1270 545 1340 590" stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M1326 564 l36 30 l-46 12z" fill="#fff"/>`+
 car(1620,1040,.7)+person(1520,1050,.66,{t,outfit:'famous',pose:'up'})+
 `<g transform="translate(1720,200) rotate(6)"><rect x="-140" y="-52" width="280" height="104" rx="52" fill="#111" stroke="#fff" stroke-width="6"/>`+T(0,20,'25 AÑOS',54,'#fff','middle','stroke-width="0"')+`</g>`'''
open('thumb_movil.html','w').write(page(1080,1920,movil)); open('thumb_pc.html','w').write(page(1920,1080,pc))
