# Antes: SIN_SUB=1 python3 render.py still movil 4.5 24.1 && SIN_SUB=1 python3 render.py still pc 4.5
from PIL import Image,ImageDraw,ImageFont
import os
F=lambda n:ImageFont.truetype(os.environ.get('FUENTE','/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'),int(n))
RED,WHT,BLK=(225,6,0),(255,255,255),(17,17,17);logo=Image.open('assets/logo.png').convert('RGBA')
def caja(d,t,cx,cy,f,bg,fg,r=26):
    x0,y0,x1,y1=d.textbbox((0,0),t,font=f);w,h=x1-x0,y1-y0;d.rounded_rectangle((cx-w/2-34,cy-h/2-26,cx+w/2+34,cy+h/2+26),radius=r,fill=bg);d.text((cx-w/2-x0,cy-h/2-y0),t,font=f,fill=fg)
def pega(im,d,w,cx,y):
    l=logo.resize((w,int(w*logo.height/logo.width)));d.rounded_rectangle((cx-w/2-26,y-18,cx+w/2+26,y+l.height+18),radius=26,fill=WHT);im.paste(l,(int(cx-w/2),y),l)
im=Image.open('salida/movil-04.50.jpg').convert('RGB');d=ImageDraw.Draw(im)
caja(d,'EL CAJÓN DE LAS',540,170,F(90),BLK,WHT);caja(d,'CLIENTAS PERDIDAS',540,325,F(88),RED,WHT);caja(d,'¿Cuántas no han vuelto?',540,470,F(54),WHT,BLK,60);pega(im,d,400,540,1640)
im.save('salida/portada-9x16.jpg',quality=90);im.resize((720,1280),Image.LANCZOS).save('salida/yt-9x16.jpg',quality=90)
th=Image.open('salida/pc-04.50.jpg').convert('RGB').resize((1707,960)).crop((170,110,1450,830));d=ImageDraw.Draw(th)
caja(d,'EL CAJÓN DE LAS',935,150,F(58),BLK,WHT);caja(d,'CLIENTAS PERDIDAS',935,270,F(54),RED,WHT);caja(d,'¿Cuántas no han vuelto?',935,380,F(38),WHT,BLK,50);pega(th,d,300,935,540);th.save('salida/yt-16x9.jpg',quality=90)
