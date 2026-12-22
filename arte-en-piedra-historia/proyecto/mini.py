import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from inp import clip
A='js/Anton-Regular.ttf'
def pil(a):return Image.fromarray(a[...,::-1])
def text(im,s,x,y,fs,fill,rot=0,box=None):
    F=ImageFont.truetype(A,fs);l,t,r,b=F.getbbox(s);w,h=r-l,b-t;p=int(fs*.3);L=Image.new('RGBA',(w+2*p,h+2*p),(0,0,0,0));d=ImageDraw.Draw(L)
    if box:d.rounded_rectangle((4,4,w+2*p-4,h+2*p-4),int(fs*.16),fill=box);d.text((p-l,p-t),s,font=F,fill=fill)
    else:d.text((p-l,p-t),s,font=F,fill=fill,stroke_width=int(fs*.09),stroke_fill=(20,18,22,255))
    L=L.rotate(rot,expand=True,resample=Image.BICUBIC);sh=Image.new('RGBA',L.size,(0,0,0,0));sh.putalpha(L.getchannel('A').point(lambda v:int(v*.55)));sh=sh.filter(ImageFilter.GaussianBlur(10))
    X,Y=int(x-L.width/2),int(y-L.height/2);im.paste(sh,(X+6,Y+12),sh);im.paste(L,(X,Y),L)
def card(im,ph,w,h,x,y,rot):
    s=max(w/ph.width,h/ph.height);q=ph.resize((int(ph.width*s),int(ph.height*s)),Image.LANCZOS);ox=(q.width-w)//2;oy=int((q.height-h)*.55);q=q.crop((ox,oy,ox+w,oy+h));c=Image.new('RGBA',(w+28,h+28),(255,255,255,255));c.paste(q,(14,14));c=c.rotate(rot,expand=True,resample=Image.BICUBIC)
    z=Image.new('RGBA',(c.width+120,c.height+120),(0,0,0,0));z.paste(c,(60,60));c=z;sh=Image.new('RGBA',c.size,(0,0,0,0));sh.putalpha(c.getchannel('A').point(lambda v:int(v*.5)));sh=sh.filter(ImageFilter.GaussianBlur(16));X,Y=int(x-c.width/2),int(y-c.height/2);im.paste(sh,(X+8,Y+18),sh);im.paste(c,(X,Y),c)
ph=pil(cv2.addWeighted(*(lambda f:(f,1.4,cv2.GaussianBlur(f,(0,0),2),-.4,3))(clip(2,2.0,.1)[0])))
for f in 'vh':
    st=cv2.imread(f'chk/m{f}0.jpg');gr=cv2.imread(f'chk/m{f}1.jpg');H,W=st.shape[:2]
    # encuadre: acercar la casa
    k,cx,cy=(1.0,540,960) if f=='v' else (1.0,960,540)
    dx,dy=(0,150) if f=='v' else (-330,40)
    M=np.float32([[k,0,dx],[0,k,dy]])
    st,gr=[cv2.warpAffine(i,M,(W,H),borderMode=cv2.BORDER_REPLICATE) for i in(st,gr)]
    g=cv2.cvtColor(gr,cv2.COLOR_BGR2GRAY);gr=cv2.addWeighted(gr,.25,cv2.merge([g,g,g]),.72,0)
    hx=(545 if f=='v' else 960)+dx;tl=90
    m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.array([[hx+tl,0],[W,0],[W,H],[hx-tl,H]])],255,cv2.LINE_AA);mm=m[...,None]/255.
    o=(gr*(1-mm)+st*mm).astype(np.uint8);cv2.line(o,(hx+tl,0),(hx-tl,H),(255,255,255),14,cv2.LINE_AA);im=pil(o).convert('RGB')
    if f=='v':
        text(im,'¿QUÉ LE',W/2,240,205,(255,255,255,255),0);text(im,'FALTABA?',W/2,525,250,(255,205,40,255),0)
        card(im,ph,400,500,790,1480,5);text(im,'ANTES',215,1330,92,(255,255,255,255),-4,(70,70,76,255));text(im,'DESPUÉS',330,1620,104,(255,255,255,255),-4,(225,90,10,255)) if 0 else None
    else:
        text(im,'¿QUÉ LE',1465,150,175,(255,255,255,255));text(im,'FALTABA?',1465,400,215,(255,205,40,255));card(im,ph,470,440,1500,800,4)
    im.save(f'chk/mini_{f}.png')
    if f=='h':im.resize((1280,720),Image.LANCZOS).save('out/miniatura_16x9.jpg',quality=93)
    else:im.save('out/miniatura_9x16.jpg',quality=92)
a,b=[Image.open(f'out/miniatura_{x}.jpg') for x in('9x16','16x9')];a=a.resize((405,720));c=Image.new('RGB',(1685,720));c.paste(a,(0,0));c.paste(b,(405,0));c.save('chk/mm.jpg')
