from PIL import Image,ImageDraw,ImageFont
F=lambda s:ImageFont.truetype('Poppins-Bold.ttf',s)
logo=Image.open('logo-color.png').convert('RGBA')
def pill(d,x,y,t,s,bg,fg='#fff',al='c'):
    f=F(s);w=d.textlength(t,f);x0=x-w/2 if al=='c' else x
    d.rounded_rectangle((x0-34,y,x0+w+34,y+s*1.42),26,fill=bg);d.text((x0+w/2,y+s*.72),t,font=f,fill=fg,anchor='mm')
def lg(I,x,y,w):
    d=ImageDraw.Draw(I);h=w//3;d.rounded_rectangle((x-w//2-34,y,x+w//2+34,y+h+36),34,fill='#fff');l=logo.resize((w,h));I.paste(l,(x-w//2,y+18),l)
I=Image.open('s_movil_60.90.jpg');d=ImageDraw.Draw(I)
pill(d,540,200,'1 TOQUE',150,'#e10600');pill(d,540,432,'Y VEN TU NEGOCIO',84,'#17131c')
pill(d,540,1585,'Tu tarjeta con QR y NFC',56,'#fff','#17131c');lg(I,540,1690,380);I.save('v.jpg',quality=88)
I=Image.open('s_pc_60.90.jpg');d=ImageDraw.Draw(I)
lg(I,330,80,390);pill(d,120,300,'1 TOQUE',150,'#e10600',al='l');pill(d,120,540,'Y VEN TU NEGOCIO',74,'#17131c',al='l');pill(d,120,690,'Tu tarjeta con QR y NFC',46,'#fff','#17131c',al='l');I.save('h.jpg',quality=90)
