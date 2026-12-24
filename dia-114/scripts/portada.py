# Portadas "antes / ahora". Antes: SIN_SUB=1 python3 render.py still movil 1.3 56.2 && SIN_SUB=1 python3 render.py still pc 1.3 57.9
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
import os
R=os.environ.get('FUENTE','/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf');F=lambda n:ImageFont.truetype(R,int(n));D=os.environ.get('CUADROS','salida')
RED,WHT,BLK,YEL,GRN=(225,6,0),(255,255,255),(17,17,17),(255,209,0),(22,150,75);logo=Image.open('assets/logo.png').convert('RGBA');logo=logo.crop(logo.getbbox())
ab=lambda n:Image.open(f'{D}/{n}.jpg').convert('RGB')
def rot(im,t,n,cx,cy,fg,ang=0,borde=.14):  # texto grande con borde negro, girado
    f=F(n);b=int(n*borde);x0,y0,x1,y1=f.getbbox(t,stroke_width=b);l=Image.new('RGBA',(x1-x0+20,y1-y0+20),(0,0,0,0));ImageDraw.Draw(l).text((10-x0,10-y0),t,font=f,fill=fg,stroke_width=b,stroke_fill=BLK);l=l.rotate(ang,Image.BICUBIC,expand=True);im.paste(l,(int(cx-l.width/2),int(cy-l.height/2)),l)
def caja(im,t,n,cx,cy,bg,fg):
    d=ImageDraw.Draw(im);f=F(n);x0,y0,x1,y1=d.textbbox((0,0),t,font=f);w,h=x1-x0,y1-y0;p=n*.36;d.rounded_rectangle((cx-w/2-p,cy-h/2-p*.8,cx+w/2+p,cy+h/2+p*.8),radius=n*.3,fill=bg);d.text((cx-w/2-x0,cy-h/2-y0),t,font=f,fill=fg)
def pega(im,w,cx,y):
    d=ImageDraw.Draw(im);l=logo.resize((w,int(w*logo.height/logo.width)),Image.LANCZOS);d.rounded_rectangle((cx-w/2-24,y-16,cx+w/2+24,y+l.height+16),radius=24,fill=WHT);im.paste(l,(int(cx-w/2),y),l)
antes=lambda i:ImageEnhance.Brightness(ImageEnhance.Color(i).enhance(.72)).enhance(.86)
# 16:9
W,H=1920,1080;im=Image.new('RGB',(W,H));A=antes(ab('pc-01.30').crop((370,165,1390,943)).resize((1185,904),Image.LANCZOS));B=ab('pc-57.90').crop((330,165,1320,1019)).resize((1048,904),Image.LANCZOS)
im.paste(B,(W-1048,176));m=Image.new('L',(1185,904),0);ImageDraw.Draw(m).polygon([(0,0),(1010,0),(880,904),(0,904)],fill=255);im.paste(A,(-40,176),m)
d=ImageDraw.Draw(im);d.line([(973,150),(838,H+10)],fill=WHT,width=16);d.rectangle((0,0,W,176),fill=RED);f=F(98);d.text((W/2,86),'¿TIENES UN RESTAURANTE?',font=f,fill=WHT,anchor='mm')
rot(im,'¡CAOS!',180,385,915,YEL,7);rot(im,'PIDEN',120,1690,300,WHT,-4);rot(im,'SOLOS',120,1680,425,YEL,-4);pega(im,330,1700,900)
im.save('salida/portada-16x9.jpg',quality=92);im.resize((1280,720),Image.LANCZOS).save('salida/yt-16x9.jpg',quality=92)
# 9:16
W,H=1080,1920;im=Image.new('RGB',(W,H));A=antes(ab('movil-01.30').crop((0,560,1080,1300)));im.paste(ab('movil-56.20').crop((0,340,1080,1460)),(0,800))
m=Image.new('L',A.size,0);ImageDraw.Draw(m).polygon([(0,0),(W,0),(W,570),(0,690)],fill=255);im.paste(A,(0,250),m)
d=ImageDraw.Draw(im);d.line([(-10,942),(W+10,819)],fill=WHT,width=16);d.rectangle((0,0,W,290),fill=RED);d.text((W/2,92),'¿TIENES UN',font=F(112),fill=WHT,anchor='mm');d.text((W/2,208),'RESTAURANTE?',font=F(112),fill=YEL,anchor='mm')
rot(im,'¡CAOS!',150,315,775,YEL,7);rot(im,'PIDEN',112,860,975,WHT,-4);rot(im,'SOLOS',112,850,1090,YEL,-4);pega(im,330,250,1720)
im.save('salida/portada-9x16.jpg',quality=92);im.resize((720,1280),Image.LANCZOS).save('salida/yt-9x16.jpg',quality=92)
