"""Arma video.html (9:16) con las escenas, los subtítulos y los tiempos de la voz."""
import base64, os
def b64(p): return base64.b64encode(open(p, 'rb').read()).decode()
fonts = ''.join(f"@font-face{{font-family:Poppins;font-weight:{w};src:url(data:font/ttf;base64,{b64(f)})}}"
                for w, f in ((500, 'Poppins-Medium.ttf'), (700, 'Poppins-Bold.ttf')) if os.path.isfile(f))
html = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{fonts}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000}}
#cap{{position:absolute;left:50px;right:50px;top:1440px;text-align:center;font-family:Poppins;font-weight:700;font-size:56px;line-height:1.3}}
#cap .box{{display:inline-block;background:rgba(0,0,0,.72);border-radius:22px;padding:14px 30px;color:#fff;text-shadow:0 4px 0 rgba(0,0,0,.6)}}
#cap .box.gris{{background:rgba(70,70,70,.78)}}
#cap span{{opacity:.9}} #cap span.k{{color:#ffd60a}}
</style></head><body><svg id="sv" width="1080" height="1920" viewBox="0 0 1080 1920"></svg><div id="cap"></div>
<script>const WORDS={open('words.json', encoding='utf-8').read()};const TIM={open('timing.json').read()};const LOGO="{b64('logo-sumiago.png')}";</script>
<script>{open('escenas.js', encoding='utf-8').read()}</script>
<script>{open('base.js', encoding='utf-8').read()}</script>
<script>render(0)</script></body></html>'''
open('video.html', 'w', encoding='utf-8').write(html)
print('video.html listo')
