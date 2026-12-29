# Portadas: python3 portada.py cuadro_movil.jpg cuadro_pc.jpg (cuadros sin texto, ver SKILL.md)
import sys
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
f=TTFont('archivo.woff2');f.flavor=None;f.save('archivo.ttf')
F=lambda s:ImageFont.truetype('archivo.ttf',s);RED=(225,6,0);lg=Image.open('logo-color.png').convert('RGBA')
def hacer(src,out,T,P,ly,dy,oscuro):
    im=Image.open(src).convert('RGB');W,H=im.size
    if dy:b=Image.new('RGB',(W,H));b.paste(im.crop((0,0,W,dy)).transpose(Image.FLIP_TOP_BOTTOM),(0,0));b.paste(im,(0,dy));im=b
    m=Image.new('L',(W,H));d=ImageDraw.Draw(m)
    for i in range(H):d.line((0,i,W,i),fill=int(max(225*max(0,1-i/(H*oscuro)),150*max(0,(i-H*.8)/(H*.2)))))
    im.paste((14,7,5),(0,0),m);d=ImageDraw.Draw(im)
    for s,z,c,y,cx,fondo in T+P:
        f=F(z);w=d.textlength(s,font=f)
        if fondo:d.rounded_rectangle((cx-w/2-32,y-z*.68,cx+w/2+32,y+z*.68),22,fill=fondo)
        d.text((cx,y),s,font=f,fill=c,anchor='mm',stroke_width=0 if fondo else 7,stroke_fill=(14,7,5))
    w,h=470,176;cx=W/2;d.rounded_rectangle((cx-w/2,ly-h/2,cx+w/2,ly+h/2),88,fill='white',outline=RED,width=9)
    l=lg.resize((380,int(380*lg.height/lg.width)));im.paste(l,(int(cx-190),int(ly-l.height/2)),l);im.save(out,quality=90)
A=(255,196,46);B=(255,255,255);V=(28,140,70)
hacer(sys.argv[1],'out/portada-movil.jpg',[('MISMO INICIO',118,B,200,540,0),('OTRO FINAL',126,B,370,540,RED)],[('DISTRAÍDO',56,B,1500,270,(74,77,120)),('ENFOCADO',56,B,1500,810,V)],1735,130,.36)
hacer(sys.argv[2],'out/portada-pc.jpg',[('MISMO INICIO, OTRO FINAL',104,B,110,960,0)],[('DISTRAÍDO',62,B,960,480,(74,77,120)),('ENFOCADO',62,B,960,1440,V)],965,60,.3)
Image.open('out/portada-movil.jpg').resize((720,1280),Image.LANCZOS).save('out/mini-movil.jpg',quality=90)
Image.open('out/portada-pc.jpg').resize((1280,720),Image.LANCZOS).save('out/mini-pc.jpg',quality=90)
