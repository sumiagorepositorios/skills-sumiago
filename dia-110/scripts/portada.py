from PIL import Image,ImageDraw,ImageFont
F=lambda s:ImageFont.truetype('Poppins-Bold.ttf',s)
logo=Image.open('logo-color.png').convert('RGBA')
def pill(d,x,y,t,s,bg,fg='#fff',al='c'):
    f=F(s);w=d.textlength(t,f);x0=x-w/2 if al=='c' else x
    d.rounded_rectangle((x0-34,y,x0+w+34,y+s*1.42),26,fill=bg);d.text((x0+w/2,y+s*.72),t,font=f,fill=fg,anchor='mm')
def lg(I,x,y,w):
    d=ImageDraw.Draw(I);h=w//3;d.rounded_rectangle((x-w//2-34,y,x+w//2+34,y+h+36),34,fill='#fff');l=logo.resize((w,h));I.paste(l,(x-w//2,y+18),l)
I=Image.open('s_movil_13.60.jpg');d=ImageDraw.Draw(I)
pill(d,540,215,'¿NO SE VENDE TU CASA?',70,'#111');pill(d,540,335,'PON UN EJÉRCITO',98,'#e10600');pill(d,540,486,'A VENDERLA',98,'#e10600')
pill(d,540,1450,'Publica gratis tu inmueble',56,'#fff','#111');lg(I,540,1570,420);I.save('v.jpg',quality=88)
I=Image.open('s_pc_13.60.jpg');d=ImageDraw.Draw(I)
pill(d,90,250,'¿NO SE VENDE TU CASA?',62,'#111',al='l');pill(d,90,370,'PON UN',150,'#e10600',al='l');pill(d,90,592,'EJÉRCITO',150,'#e10600',al='l');lg(I,90+210,850,390);I.save('h.jpg',quality=90)
W=Image.new('RGB',(1500,900));W.paste(Image.open('v.jpg').resize((506,900)),(0,0));W.paste(Image.open('h.jpg').resize((960,540)),(520,0));W.save('../sh.png')
