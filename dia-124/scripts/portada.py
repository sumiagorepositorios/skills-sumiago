# Portadas: python3 portada.py  (antes: SIN_TEXTO=1 python3 render.py movil still 75 ; SIN_TEXTO=1 python3 render.py pc still 75)
import sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from fontTools.ttLib import TTFont
f=TTFont('archivo.woff2');f.flavor=None;f.save('archivo.ttf')
F=lambda s:ImageFont.truetype('archivo.ttf',s);RED=(225,6,0);lg=Image.open('logo-color.png').convert('RGBA')
def hacer(src,out,T,y,paso,cx,ly,grad):
    im=Image.open(src).convert('RGB');W,H=im.size
    dx,dy=(0,250) if grad=='v' else (430,0);b=Image.new('RGB',(W,H))
    if dy:b.paste(im.crop((0,0,W,dy)).transpose(Image.FLIP_TOP_BOTTOM),(0,0))
    if dx:b.paste(im.crop((0,0,dx,H)).transpose(Image.FLIP_LEFT_RIGHT),(0,0))
    b.paste(im,(dx,dy));im=b
    m=Image.new('L',(W,H));d=ImageDraw.Draw(m)
    if grad=='v':
        for i in range(H):d.line((0,i,W,i),fill=int(205*max(0,1-i/(H*.48))))
    else:
        for i in range(W):d.line((i,0,i,H),fill=int(215*max(0,1-i/(W*.66))))
    im.paste((18,8,14),(0,0),m);d=ImageDraw.Draw(im)
    for s,z,c,caja in T:
        f=F(z);w=d.textlength(s,font=f)
        if caja:d.rounded_rectangle((cx-w/2-34,y-z*.62,cx+w/2+34,y+z*.62),26,fill=RED)
        d.text((cx,y),s,font=f,fill=c,anchor='mm',stroke_width=0 if caja else 7,stroke_fill=(18,8,14));y+=paso
    w,h=520,196;d.rounded_rectangle((cx-w/2,ly-h/2,cx+w/2,ly+h/2),98,fill='white',outline=RED,width=9)
    l=lg.resize((430,int(430*lg.height/lg.width)));im.paste(l,(int(cx-215),int(ly-l.height/2)),l);im.save(out,quality=90)
A=(255,196,46);B=(255,255,255)
hacer(sys.argv[1],'out/portada-movil.jpg',[('SALÓN VACÍO',124,B,0),('5 SELLOS',160,B,1),('SALÓN LLENO',124,A,0)],230,186,540,1770,'v')
hacer(sys.argv[2],'out/portada-pc.jpg',[('SALÓN VACÍO',112,B,0),('5 SELLOS',146,B,1),('SALÓN LLENO',112,A,0)],240,186,530,880,'h')
Image.open('out/portada-movil.jpg').resize((720,1280),Image.LANCZOS).save('out/mini-movil.jpg',quality=90)
Image.open('out/portada-pc.jpg').resize((1280,720),Image.LANCZOS).save('out/mini-pc.jpg',quality=90)
