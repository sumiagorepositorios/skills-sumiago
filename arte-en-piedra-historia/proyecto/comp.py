import cv2,numpy as np,subprocess,json,sys,re
from PIL import Image,ImageDraw,ImageFont
from inp import clip
cv2.setNumThreads(1)
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]]
W,H=(1080,1920) if FMT=='v' else (1920,1080);POR=FMT=='v';FPS=30
AN='js/Anton-Regular.ttf'
def grade(f):
    f=cv2.addWeighted(f,1.35,cv2.GaussianBlur(f,(0,0),2.2),-.35,0)
    h=cv2.cvtColor(f,cv2.COLOR_BGR2HSV);h[...,1]=cv2.LUT(h[...,1],SAT);return cv2.LUT(cv2.cvtColor(h,cv2.COLOR_HSV2BGR),LUTC)
x=np.arange(256)/255.;SAT=np.clip(x*255*1.13,0,255).astype(np.uint8);LUTC=(np.clip(x+.05*np.sin(np.pi*x)-.025*np.sin(2*np.pi*x),0,1)*255).astype(np.uint8)
def fill(f,w,h,z=1,fx=.5,fy=.5):
    s=max(w/f.shape[1],h/f.shape[0])*z;ox=(f.shape[1]*s-w)*fx;oy=(f.shape[0]*s-h)*fy
    return cv2.warpAffine(f,np.float32([[s,0,-ox],[0,s,-oy]]),(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
out3=lambda p:1-(1-min(1,max(0,p)))**3
def back(p):
    p=min(1,max(0,p));return 0 if p<=0 else 1+2.7*(p-1)**3+1.7*(p-1)**2
D=dict
# vertical: (t0,t1,fuente,inicio,velocidad,zoom0,zoom1,fx,fy)
V=[(14.7,17.6,5,41.2,1.29,1.10,1.16,.3,0),
(17.6,19.5,5,30.2,1,1.02,1.14,.6,.6),(19.5,21.3,5,22.3,1,1.12,1.02,.5,.6),(21.3,22.5,2,12.1,1,1.0,1.12,.5,.5),(22.5,23.45,2,17.15,1,1.12,1.02,.5,.4),
(23.45,25.6,5,15.2,1,1.02,1.12,.5,.4),(25.6,27.8,5,18.5,1,1.12,1.02,.5,.5),
(31.45,32.7,2,4.05,.95,1.02,1.14,.5,.4),(32.7,34.0,2,14.05,1,1.12,1.02,.6,.4),
(36.8,38.05,3,18.05,1,1.02,1.12,.5,.7),
(38.05,39.6,4,24.3,1,1.02,1.1,.5,.4),(39.6,41.0,4,21.05,1,1.02,1.25,0,.35),(41.0,41.75,3,5.0,1,1.05,1.25,.9,.5),(41.75,43.1,3,8.1,1,1.12,1.02,.5,.6)]
# horizontal: paneles (entrada, fuente, inicio, velocidad, fx, fy, zoom)
HS=[(14.7,17.6,[(14.7,5,41.2,.3,.3,0,1.1),(15.6,5,42.3,.3,.3,0,1.1),(16.5,5,44.05,.5,.3,0,1.1)]),
(17.6,23.45,[(17.6,5,30.1,.46,.6,.6,1),(19.5,5,22.2,1,.5,.6,1),(21.3,2,12.05,.8,.5,.5,1.04)]),
(23.45,27.8,[(23.45,5,15.2,.62,.5,.4,1),(24.9,5,18.4,1,.5,.5,1),(26.3,4,4.7,1,.5,.3,1)]),
(31.45,34.0,[(31.45,2,4.05,.75,.5,.4,1.04),(32.1,2,14.05,.9,.5,.4,1),(32.8,2,17.1,1,.5,.4,1)]),
(36.8,38.05,[(36.8,3,16.05,.7,.5,.6,1),(37.0,3,18.05,1,.5,.6,1),(37.2,3,8.2,1,.5,.6,1)]),
(38.05,43.1,[(38.05,4,24.2,.7,.5,.4,1),(39.6,4,21.0,.72,.2,.4,1),(41.7,3,8.1,1,.5,.6,1)])]
PW,PH=616,1040
def scene_h(sc,t):
    t0,t1,ps=sc;vis=[p for p in ps if t>=p[0]];n=[out3((t-p[0])/.32) for p in ps]
    k=min(len(CL[ps[len(vis)-1]])-1,int((t-vis[-1][0])*FPS));b=CL[vis[-1]][k]
    s=cv2.GaussianBlur(cv2.resize(fill(b,480,270),(120,68)),(0,0),4);fr=cv2.convertScaleAbs(cv2.resize(s,(W,H),interpolation=cv2.INTER_CUBIC),alpha=.8,beta=45)
    tot=sum(n);gap=18;x0=(W-(tot*PW+max(0,tot-1)*gap))/2
    if t<ps[0][0]+.32:x0=(W-PW)/2
    x=x0
    for p,q in zip(ps,n):
        if t<p[0]:continue
        c=CL[p];f=c[min(len(c)-1,int((t-p[0])*FPS))];im=fill(f,PW,PH,p[6]*(1+.05*(t-p[0])/(t1-p[0])),p[4],p[5])
        X=int(x);Y=int((H-PH)/2+(1-q)*H*(1 if ps.index(p)%2 else -1));y0,y1=max(0,Y),min(H,Y+PH);a0,a1=max(0,X),min(W,X+PW)
        if y1>y0:
            cv2.rectangle(fr,(X-7,Y-7),(X+PW+6,Y+PH+6),(255,255,255),-1);fr[y0:y1,a0:a1]=im[y0-Y:y1-Y,a0-X:a1-X]
        x+=q*(PW+gap)
    return fr
# ---- logo cliente
def mklogo():
    r=subprocess.run('ffmpeg -v error -ss 48.2 -i s5.mp4 -frames:v 1 -f rawvideo -pix_fmt gray -',shell=True,capture_output=True).stdout
    f=np.frombuffer(r,np.uint8).reshape(832,464).copy();f[:,:8]=255;f[:,-8:]=255;ys,xs=np.where(f<140);a=f[ys.min()-6:ys.max()+7,xs.min()-6:xs.max()+7]
    k=(860 if POR else 1150)/a.shape[1];b=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC);b=cv2.GaussianBlur(b,(0,0),k*.42);m=1-np.clip((b.astype(np.float32)-118)/40,0,1);m=(m*255).astype(np.uint8)
    c=int(m.shape[1]*.36);r=(m[:,c:]>90).sum(1);rows=np.where(r>0)[0];gaps=[i for i in range(rows[0],rows[-1]) if r[i]<=2];cut=min(gaps,key=lambda i:abs(i-(rows[0]+(rows[-1]-rows[0])*.72))) if gaps else int(rows[0]+(rows[-1]-rows[0])*.72)
    m[cut:,c:]=0;xs=np.where((m[:cut,c:]>90).any(0))[0];x0,x1=c+xs[0],c+xs[-1];tx='LA ESENCIA RÚSTICA QUE TRANSFORMA ESPACIOS';fs=60;F=ImageFont.truetype('js/Poppins-ExtraBold.ttf',fs);fs=fs*(x1-x0)/F.getlength(tx);F=ImageFont.truetype('js/Poppins-ExtraBold.ttf',fs)
    p=Image.fromarray(m);ImageDraw.Draw(p).text((x0,cut+fs*.35),tx,font=F,fill=255,anchor='lt');return np.array(p)
LG=mklogo();n,lab,st,ce=cv2.connectedComponentsWithStats((LG>90).astype(np.uint8));split=LG.shape[1]*.36
ST=sorted([i for i in range(1,n) if ce[i][0]<split and st[i][4]>60],key=lambda i:-ce[i][1])
def logo(t):
    fr=np.full((H,W,3),255,np.uint8);yy=np.linspace(0,1,H)[:,None,None];fr[:]=(255-np.array([28,14,4])*yy).astype(np.uint8)
    u=t-47.95;h,w=LG.shape;z=1+.03*u;X=(W-w)//2;Y=int(H*(.42 if POR else .44)-h/2)
    def blit(m,x,y):
        x,y=int(x),int(y);a,b=max(0,y),min(H,y+m.shape[0]);
        if b<=a:return
        c=min(W-x,m.shape[1]);r=fr[a:b,x:x+c];mm=m[a-y:b-y,:c,None].astype(np.uint16);r[:]=((r*(255-mm)+np.array([40,36,34],np.uint16)*mm)//255).astype(np.uint8)
    for j,i in enumerate(ST):
        p=(u-j*.045)/.22
        if p<=0:continue
        x,y,ww,hh=st[i][:4];x0,y0=max(0,x-3),max(0,y-3);sub=lab[y0:y+hh+3,x0:x+ww+3];o=cv2.dilate((sub==i).astype(np.uint8),np.ones((5,5),np.uint8));m=LG[y0:y+hh+3,x0:x+ww+3]*o
        blit(m,X+x0,Y+y0-(1-min(1,p)**2)*900)
    q=out3((u-.38)/.28)
    if q>0:
        c=int(split);m=LG[:,c:];blit((m*q).astype(np.uint8),X+c+int((1-q)*160),Y)
    if u>.62:
        s=1+.012*np.sin(min(1,(u-.62)/.12)*np.pi)*3;fr=cv2.warpAffine(fr,np.float32([[s,0,W/2*(1-s)],[0,s,H/2*(1-s)]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    return fr
# ---- subtitulos
WD=json.load(open('words.json'))
G=[];cur=[]
for i,o in enumerate(WD):
    if o['l']==9 and o['s']>46.6 or o['l']==10:continue
    cur.append(o);tx=' '.join(q['w'] for q in cur);nx=WD[i+1] if i+1<len(WD) else None
    if nx is None or nx['l']!=o['l'] or re.search(r'[.,:…!?]$',o['w']) or len(tx+' '+nx['w'])>(17 if POR else 26):G.append(cur);cur=[]
if cur:G.append(cur)
g2=[]
for g in G:
    if g2 and g2[-1][0]['l']==g[0]['l'] and len(g)==1 and len(g[0]['w'])<4 and len(g2[-1])<4:g2[-1]+=g
    else:g2.append(g)
G=g2
def words(g,act,big):
    fs=int((104 if POR else 92)*big);F=ImageFont.truetype(AN,fs);ws=[re.sub(r'[.,:…]','',o['w']).upper() for o in g];sp=fs*.26
    wd=[F.getlength(w) for w in ws];tot=sum(wd)+sp*(len(ws)-1)
    if tot>W*.9: k=W*.9/tot;fs=int(fs*k);F=ImageFont.truetype(AN,fs);sp=fs*.26;wd=[F.getlength(w) for w in ws];tot=sum(wd)+sp*(len(ws)-1)
    im=Image.new('RGBA',(int(tot+60),int(fs*1.75)),(0,0,0,0));sh=Image.new('L',im.size,0);d=ImageDraw.Draw(im);e=ImageDraw.Draw(sh);x=30;y=int(fs*.14)
    for i,(w,l) in enumerate(zip(ws,wd)):
        e.text((x,y+7),w,font=F,fill=170,stroke_width=int(fs*.1));x+=l+sp
    x=30;from PIL import ImageFilter
    sh=sh.filter(ImageFilter.GaussianBlur(7));b=Image.new('RGBA',im.size,(0,0,0,255));b.putalpha(sh)
    for i,(w,l) in enumerate(zip(ws,wd)):
        d.text((x,y),w,font=F,fill=(255,200,40,255) if i==act else (255,255,255,255),stroke_width=max(4,int(fs*.075)),stroke_fill=(24,22,26,255));x+=l+sp
    b.alpha_composite(im);return np.array(b)[...,[2,1,0,3]]
CC={}
CY=.735 if POR else .875
def caption(fr,t):
    for i,g in enumerate(G):
        a=g[0]['s']-.04;b=min(g[-1]['e']+.22,G[i+1][0]['s']-.04 if i+1<len(G) else 59.25)
        if a<=t<b:
            act=max([j for j,o in enumerate(g) if o['s']-.03<=t] or [0]);big=1.75 if 'Carácter' in g[0]['w'] else 1
            if (i,act) not in CC:
                if len(CC)>12:CC.clear()
                CC[i,act]=words(g,act,big)
            s=CC[i,act];z=.72+.28*back((t-a)/.17)
            if big>1:z*=1+.03*np.sin(t*45)*max(0,1-(t-a)/.4)
            if abs(z-1)>.004:s=cv2.resize(s,None,fx=z,fy=z,interpolation=cv2.INTER_LINEAR)
            h,w=s.shape[:2];X=(W-w)//2;Y=min(H-h-6,int(H*(.82 if POR and g[0]['l']==11 else CY)-h/2));x0=max(0,-X);w2=min(w-x0,W-max(X,0));X=max(0,X);s=s[:,x0:x0+w2];r=fr[Y:Y+h,X:X+w2];al=s[...,3:].astype(np.uint16);r[:]=((r*(255-al)+s[...,:3]*al)//255).astype(np.uint8);return
SEG=[('a',0,14.7),('b',27.8,31.45),('c',34,36.8),('d',43.1,47.95),('e',49.4,60)];S0=dict(a=0,b=27.8,c=34,d=43.1,e=49.4)
CUTS=[4.25,10.1]+sorted({v[0] for v in V} if POR else {s[0] for s in HS})+[27.8,34,43.1,47.95,49.4]
CL={}
rd={}
def cartoon(k,t):
    i=int(round((t-S0[k])*FPS))
    if STILL:
        r=subprocess.run(['ffmpeg','-v','error','-ss',str(i/30),'-i',f'seg/{FMT}_{k}.mp4','-frames:v','1','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
        return np.frombuffer(r,np.uint8).reshape(H,W,3).copy()
    if k not in rd:rd[k]=subprocess.Popen(['ffmpeg','-v','error','-i',f'seg/{FMT}_{k}.mp4','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,bufsize=W*H*3)
    return np.frombuffer(rd[k].stdout.read(W*H*3),np.uint8).reshape(H,W,3).copy()
def frame(t):
    fr=None;e=1e-4
    for k,a,b in SEG:
        if a-e<=t<b-e:fr=cartoon(k,t)
    if fr is None and 47.95-e<=t<49.4-e:fr=logo(t)
    if fr is None and POR:
        for v in V:
            if v[0]-e<=t<v[1]-e:
                if v not in CL:
                    CL.clear();CL[v]=[grade(f) for f in clip(v[2],v[3],v[1]-v[0],v[4])]
                c=CL[v];p=(t-v[0])/(v[1]-v[0]);fr=fill(c[min(len(c)-1,int(round((t-v[0])*FPS)))],W,H,v[5]+(v[6]-v[5])*p,v[7],v[8]);break
    if fr is None:
        for s in HS:
            if s[0]-e<=t<s[1]-e:
                if s[2][0] not in CL:
                    CL.clear()
                    for p in s[2]:CL[p]=[grade(f) for f in clip(p[1],p[2],s[1]-p[0],p[3])]
                fr=scene_h(s,t+e);break
    for c in CUTS:
        d=(t-c)*FPS
        if -.01<=d<7:
            q=(1-d/7)**2;z=1+.22*q
            fr=cv2.warpAffine(fr,np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR)
            if d<5:
                acc=fr
                for j in(1,2):
                    zz=1+.05*j*q;acc=cv2.addWeighted(acc,j/(j+1),cv2.warpAffine(fr,np.float32([[zz,0,W/2*(1-zz)],[0,zz,H/2*(1-zz)]]),(W,H)),1/(j+1),0)
                fr=acc
            fr=cv2.convertScaleAbs(fr,alpha=1-.45*q,beta=255*.45*q);break
    caption(fr,t);return fr
if STILL:
    for t in STILL:cv2.imwrite(f'chk/c{FMT}_{t}.jpg',cv2.resize(frame(round(t*30)/30),(W//2,H//2),interpolation=cv2.INTER_AREA));CL.clear()
else:
    o=f'final_{FMT}.mp4';ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-i','mix.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','fast','-crf','19','-maxrate','12M','-bufsize','20M','-c:a','aac','-b:a','192k','-t','60','-movflags','+faststart','tmp_'+o],stdin=subprocess.PIPE)
    for i in range(1800):ff.stdin.write(frame(i/30).tobytes())
    ff.stdin.close();print(ff.wait());import os;os.rename('tmp_'+o,o)
