# Portadas. Antes: SIN_SUB=1 python3 render.py still movil 2.75 && SIN_SUB=1 python3 render.py still pc 1.3
from PIL import Image,ImageDraw,ImageFont
import os
R=os.environ.get('FUENTE','/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf');F=lambda n:ImageFont.truetype(R,int(n));D=os.environ.get('CUADROS','salida')
RED,WHT,BLK,YEL=(225,6,0),(255,255,255),(17,17,17),(255,209,0);logo=Image.open('assets/logo.png').convert('RGBA');logo=logo.crop(logo.getbbox())
def caja(d,t,cx,cy,f,bg,fg,r=26):
    x0,y0,x1,y1=d.textbbox((0,0),t,font=f);w,h=x1-x0,y1-y0;p=f.size*.36;d.rounded_rectangle((cx-w/2-p,cy-h/2-p*.75,cx+w/2+p,cy+h/2+p*.75),radius=r,fill=bg);d.text((cx-w/2-x0,cy-h/2-y0),t,font=f,fill=fg)
def pega(im,d,w,cx,y):
    l=logo.resize((w,int(w*logo.height/logo.width)));d.rounded_rectangle((cx-w/2-26,y-18,cx+w/2+26,y+l.height+18),radius=26,fill=WHT);im.paste(l,(int(cx-w/2),y),l)
im=Image.open(D+'/movil-02.75.jpg').convert('RGB').resize((1080,1920));d=ImageDraw.Draw(im)
caja(d,'¿RESTAURANTE',540,130,F(104),BLK,WHT);caja(d,'LLENO Y EN CAOS?',540,290,F(96),RED,WHT);caja(d,'El cliente pide solo',540,1420,F(72),YEL,BLK,40);caja(d,'desde su mesa',540,1540,F(72),YEL,BLK,40);pega(im,d,400,540,1680)
im.save('salida/portada-9x16.jpg',quality=90);im.resize((720,1280),Image.LANCZOS).save('salida/yt-9x16.jpg',quality=90)
th=Image.open(D+'/pc-01.30.jpg').convert('RGB').resize((1280,720),Image.LANCZOS);d=ImageDraw.Draw(th)
caja(d,'¿RESTAURANTE LLENO Y EN CAOS?',640,64,F(56),RED,WHT);caja(d,'El cliente pide solo desde su mesa',560,652,F(46),YEL,BLK);pega(th,d,200,1140,612)
th.save('salida/yt-16x9.jpg',quality=90)
