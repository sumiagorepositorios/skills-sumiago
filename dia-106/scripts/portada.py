# Antes: SIN_SUB=1 python3 render.py still movil 2.7 && SIN_SUB=1 python3 render.py still pc 2.7
from PIL import Image,ImageDraw,ImageFont
import os
F=lambda n:ImageFont.truetype(os.environ.get('FUENTE','/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'),int(n))
RED,WHT,BLK,AMA=(225,6,0),(255,255,255),(17,17,17),(255,212,59);logo=Image.open('assets/logo.png').convert('RGBA')
def caja(d,t,cx,cy,f,bg,fg,r=26):
    x0,y0,x1,y1=d.textbbox((0,0),t,font=f);w,h=x1-x0,y1-y0;d.rounded_rectangle((cx-w/2-34,cy-h/2-26,cx+w/2+34,cy+h/2+26),radius=r,fill=bg);d.text((cx-w/2-x0,cy-h/2-y0),t,font=f,fill=fg)
def pega(im,d,w,cx,y):
    l=logo.resize((w,int(w*logo.height/logo.width)));d.rounded_rectangle((cx-w/2-26,y-18,cx+w/2+26,y+l.height+18),radius=26,fill=WHT);im.paste(l,(int(cx-w/2),y),l)
im=Image.open('salida/movil-02.70.jpg').convert('RGB');d=ImageDraw.Draw(im)
caja(d,'¿PUEDES PAUSAR',540,170,F(92),BLK,WHT);caja(d,'JUSTO A TIEMPO?',540,325,F(98),RED,WHT);caja(d,'Regalo para los primeros 5',540,1400,F(56),AMA,BLK,60);pega(im,d,400,540,1570)
im.save('salida/portada-9x16.jpg',quality=90);im.resize((720,1280),Image.LANCZOS).save('salida/yt-9x16.jpg',quality=90)
th=Image.open('salida/pc-02.70.jpg').convert('RGB').resize((1280,720));d=ImageDraw.Draw(th)
caja(d,'¿PUEDES PAUSAR',910,160,F(60),BLK,WHT);caja(d,'JUSTO A TIEMPO?',910,275,F(62),RED,WHT);caja(d,'Regalo para los primeros 5',910,385,F(38),AMA,BLK,50);pega(th,d,290,910,520);th.save('salida/yt-16x9.jpg',quality=90)
