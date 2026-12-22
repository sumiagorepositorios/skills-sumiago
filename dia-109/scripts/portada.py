# Portadas. Antes: SIN_SUB=1 python3 render.py still movil 1.6 && SIN_SUB=1 python3 render.py still pc 1.6
from PIL import Image,ImageDraw,ImageFont
import os
R=os.environ.get('FUENTE','/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf');F=lambda n:ImageFont.truetype(R,int(n))
RED,WHT,BLK=(225,6,0),(255,255,255),(17,17,17);logo=Image.open('assets/logo.png').convert('RGBA');logo=logo.crop(logo.getbbox())
def caja(d,t,cx,cy,f,bg,fg,r=26):
    x0,y0,x1,y1=d.textbbox((0,0),t,font=f);w,h=x1-x0,y1-y0;p=f.size*.36;d.rounded_rectangle((cx-w/2-p,cy-h/2-p*.75,cx+w/2+p,cy+h/2+p*.75),radius=r,fill=bg);d.text((cx-w/2-x0,cy-h/2-y0),t,font=f,fill=fg)
def pega(im,d,w,cx,y):
    l=logo.resize((w,int(w*logo.height/logo.width)));d.rounded_rectangle((cx-w/2-26,y-18,cx+w/2+26,y+l.height+18),radius=26,fill=WHT);im.paste(l,(int(cx-w/2),y),l)
im=Image.open('salida/movil-01.60.jpg').convert('RGB').resize((1080,1920));d=ImageDraw.Draw(im)
caja(d,'LA LLAMADA QUE',540,150,F(92),BLK,WHT);caja(d,'ROMPIÓ UNA',540,300,F(112),RED,WHT);caja(d,'AMISTAD',540,470,F(150),RED,WHT);caja(d,'¿De dónde sale el dinero?',540,1500,F(60),WHT,BLK,40);pega(im,d,400,540,1680)
im.save('salida/portada-9x16.jpg',quality=90);im.resize((720,1280),Image.LANCZOS).save('salida/yt-9x16.jpg',quality=90)
th=Image.open('salida/pc-01.60.jpg').convert('RGB').resize((1280,720),Image.LANCZOS);d=ImageDraw.Draw(th)
caja(d,'LA LLAMADA QUE ROMPIÓ',640,72,F(58),BLK,WHT);caja(d,'UNA AMISTAD',640,626,F(96),RED,WHT);pega(th,d,210,150,440)
th.save('salida/yt-16x9.jpg',quality=90)
