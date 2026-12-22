from PIL import Image,ImageDraw,ImageFont
F=lambda s:ImageFont.truetype('Poppins-Bold.ttf',s)
logo=Image.open('logo-color.png').convert('RGBA')
def pill(d,x,y,t,s,bg,fg='#fff',al='c'):
    f=F(s);w=d.textlength(t,f);x0=x-w/2 if al=='c' else x
    d.rounded_rectangle((x0-34,y,x0+w+34,y+s*1.42),26,fill=bg);d.text((x0+w/2,y+s*.72),t,font=f,fill=fg,anchor='mm')
def lg(I,x,y,w):
    d=ImageDraw.Draw(I);h=w//3;d.rounded_rectangle((x-w//2-34,y,x+w//2+34,y+h+36),34,fill='#fff');l=logo.resize((w,h));I.paste(l,(x-w//2,y+18),l)
def foto(I,x,y,s): # foto de David, cuadrada
    d=ImageDraw.Draw(I);d.rounded_rectangle((x-12,y-12,x+s+12,y+s+12),34,fill='#fff');m=Image.new('L',(s,s),0);ImageDraw.Draw(m).rounded_rectangle((0,0,s,s),26,fill=255);I.paste(Image.open('david.jpg').resize((s,s)),(x,y),m)
I=Image.open('s_movil_05.60.jpg');d=ImageDraw.Draw(I)
pill(d,540,170,'LE DIJERON QUE NO…',76,'#17131c');pill(d,540,300,'Y LE COMPRARON',92,'#e10600');pill(d,540,445,'SU EMPRESA',92,'#e10600')
foto(I,70,1490,300);pill(d,700,1500,'A él le tocó peor',52,'#fff','#17131c');lg(I,700,1610,400);I.save('v.jpg',quality=88)
I=Image.open('s_pc_05.60.jpg');d=ImageDraw.Draw(I)
lg(I,300,70,390);pill(d,90,270,'LE DIJERON QUE NO…',58,'#17131c',al='l');pill(d,90,375,'Y LE COMPRARON',84,'#e10600',al='l');pill(d,90,510,'SU EMPRESA',100,'#e10600',al='l')
foto(I,90,715,300);pill(d,460,830,'A él le tocó peor',44,'#fff','#17131c',al='l');I.save('h.jpg',quality=90)
