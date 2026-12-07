import json
words=open('words.json').read(); tim=open('timing.json').read(); logo=__import__('base64').b64encode(open('logo-sumiago-light.png','rb').read()).decode(); masc=__import__('base64').b64encode(open('mascota.png','rb').read()).decode()
html=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000}}
#cap{{position:absolute;left:60px;right:60px;top:250px;text-align:center;font-family:Poppins;font-weight:700;font-size:72px;line-height:1.35}}
#cap span{{display:inline-block;margin:0 9px;padding:2px 14px;border-radius:14px;color:#fff;opacity:.55;transform:translateY(0)}}
#cap span.on{{opacity:1}} #cap span.k{{background:#e10600;opacity:1}}
#cap .box{{display:inline-block;background:rgba(0,0,0,.55);border-radius:24px;padding:10px 16px}}
#wipe{{position:absolute;inset:0;pointer-events:none}}
</style></head><body><svg id="sv" width="1080" height="1920" viewBox="0 0 1080 1920"></svg><div id="cap"></div><svg width="0" height="0" style="position:absolute"><defs><filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="22"/></filter></defs></svg><svg id="wipe" width="1080" height="1920"></svg>
<script>const WORDS={words};const TIM={tim};const LOGO="{logo}";const MASC="{masc}";</script>
<script src="scene.js"></script><script src="scenes93.js"></script><script>
buildScenes();
const KEY=new Set("dólares casa 10 tecnología programar diseñador programador probador analista científico ciberseguridad arquitecto desarrollador 2450 2475 2550 2600 2800 3125 3250 3325 3400 mes uno agente independiente sumiago superan tareas diarias herramientas portada marketplace anuncios radar analizador virales ojo superar habilidad ingresos puente dentro amigo país link perfil".split(" "));
const norm=w=>w.toLowerCase().replace(/[^a-záéíóúñü0-9]/g,'');
// trozos de subtítulos
const CH=[];let cur=[];
WORDS.forEach((w,i)=>{{cur.push(w);const end=/[,.;:?!]$/.test(w.w)||cur.length>=3||(i+1<WORDS.length&&WORDS[i+1].p!==w.p);if(end){{CH.push(cur);cur=[];}}}});if(cur.length)CH.push(cur);
function caption(t){{let c=null;for(const ch of CH){{if(ch[0].t0-0.05<=t)c=ch;}}if(!c||t>c[c.length-1].t1+0.6)return '';
 return '<div class="box">'+c.map(w=>{{const k=KEY.has(norm(w.w)),on=t>=w.t0-0.03;return `<span class="${{on?'on':''}} ${{k&&on?'k':''}}">${{w.w.replace(/[¿?]/g,m=>m)}}</span>`}}).join('')+'</div>';}}
function render(t){{
 let s=S[0];for(const x of S)if(t>=x.t0)s=x;
 document.getElementById('sv').innerHTML=s.fn(t);
 document.getElementById('cap').innerHTML=caption(t);
 // transición: círculo rojo que se cierra/abre en cada cambio de escena
 let w='';for(const x of S){{const d=t-x.t0;if(x.t0>0&&d>-0.18&&d<0.18){{const k=1-Math.abs(d)/0.18;w=`<circle cx="540" cy="1000" r="${{k*1250}}" fill="#e10600"/>`;}}}}
 document.getElementById('wipe').innerHTML=w;
}}
render(0);
</script></body></html>'''
open('video.html','w').write(html)
pc=html.replace('html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000}}'.replace('{{','{').replace('}}','}'),
 'html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#000}#bg{position:absolute;left:-60px;top:-60px;width:2040px;height:1200px;filter:blur(36px) brightness(.85) saturate(1.2)}#sv{position:absolute;left:150px;top:0}#cap{left:1060px!important;right:90px!important;top:0!important;bottom:0;display:flex;align-items:center;justify-content:flex-start;text-align:left!important;font-size:84px!important}#cap .box{background:rgba(0,0,0,.45)!important}#logo{position:absolute;right:90px;top:60px;width:330px}#wipe{left:0;top:0}')
pc=pc.replace('<svg id="sv" width="1080" height="1920" viewBox="0 0 1080 1920"></svg>','<svg id="bg" viewBox="0 0 1080 1920" preserveAspectRatio="xMidYMid slice"></svg><svg id="sv" width="820" height="1080" viewBox="0 430 1080 1422"></svg><img id="logo" src="data:image/png;base64,'+logo+'">')
pc=pc.replace('<svg id="wipe" width="1080" height="1920"></svg>','<svg id="wipe" width="1920" height="1080"></svg>')
pc=pc.replace("document.getElementById('sv').innerHTML=s.fn(t);","const h=s.fn(t);document.getElementById('sv').innerHTML=h;document.getElementById('bg').innerHTML=h;")
pc=pc.replace('cx="540" cy="1000" r="${k*1250}"','cx="560" cy="540" r="${k*2300}"')
open('video_pc.html','w').write(pc)
