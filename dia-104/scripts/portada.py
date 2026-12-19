# Portadas: 9:16 (1080x1920), miniatura YouTube 1280x720 y 720x1280. Antes: SIN_SUB=1 python3 render.py still movil 1.2 && SIN_SUB=1 python3 render.py still pc 1.2
from PIL import Image,ImageDraw,ImageFont
import os
R='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
F=lambda n:ImageFont.truetype(os.environ.get('FUENTE',R),int(n))
RED,WHT,BLK=(225,6,0),(255,255,255),(17,17,17);logo=Image.open('assets/logo.png').convert('RGBA')
def caja(d,t,cx,cy,f,bg,fg,r=26):
    x0,y0,x1,y1=d.textbbox((0,0),t,font=f);w,h=x1-x0,y1-y0;d.rounded_rectangle((cx-w/2-34,cy-h/2-26,cx+w/2+34,cy+h/2+26),radius=r,fill=bg);d.text((cx-w/2-x0,cy-h/2-y0),t,font=f,fill=fg)
def pega(im,d,w,cx,y):
    l=logo.resize((w,int(w*logo.height/logo.width)));d.rounded_rectangle((cx-w/2-26,y-18,cx+w/2+26,y+l.height+18),radius=26,fill=WHT);im.paste(l,(int(cx-w/2),y),l)
def sombra(im,a,caja_):
    s=Image.new('RGB',im.size,BLK);m=Image.new('L',im.size,0);m.paste(a.resize((caja_[2]-caja_[0],caja_[3]-caja_[1])),caja_[:2]);im.paste(s,(0,0),m)
g=Image.linear_gradient('L')
im=Image.open('salida/movil-01.20.jpg').convert('RGB')
W=im.resize((1080,1920));im=Image.new('RGB',(1080,1920),(60,4,12));z=W.resize((1080,1920));im.paste(z.crop((0,0,1080,1500)),(0,420));im.paste(Image.new('RGB',(1080,420),z.getpixel((60,4))),(0,0))
sombra(im,g.point(lambda v:int((255-v)*.95)),(0,0,1080,900))
d=ImageDraw.Draw(im);caja(d,'CÓMO PERDER A TU',540,170,F(92),BLK,WHT);caja(d,'MEJOR CLIENTA',540,330,F(116),RED,WHT);caja(d,'en 3 pasos · Spa de uñas',540,482,F(56),WHT,BLK,60);pega(im,d,400,540,1730)
im.save('salida/portada-9x16.jpg',quality=90);im.resize((720,1280),Image.LANCZOS).save('salida/yt-9x16.jpg',quality=90)
p=Image.open('salida/pc-01.20.jpg').convert('RGB');th=Image.new('RGB',(1280,720),(60,4,12));th.paste(p.resize((1536,864)),(232,-40))
m=g.rotate(-90,expand=True).point(lambda v:min(255,int(v*1.5)));sombra(th,m,(0,0,960,720))
d=ImageDraw.Draw(th);caja(d,'CÓMO PERDER A TU',370,160,F(62),BLK,WHT);caja(d,'MEJOR CLIENTA',370,290,F(76),RED,WHT);caja(d,'en 3 pasos · Spa de uñas',370,412,F(40),WHT,BLK,50);pega(th,d,320,370,560);th.save('salida/yt-16x9.jpg',quality=90)
