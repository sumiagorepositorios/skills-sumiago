# Navegador: mismas escenas del original, a tiempo con la voz nueva. pan/%05d.jpg (un cuadro por cuadro del video)
import cv2,json,numpy as np,re,subprocess,os,sys
FPS=30;T=json.load(open('tl.json'));L={l['c']:l for l in T['L']};nm=lambda s:re.sub(r'\W','',s).lower()
def w(c,p,n=0):return [x[1] for x in L[c]['w'] if nm(x[0])==nm(p)][n]
A=lambda c:L[c]['a']
# tiempo del video nuevo -> tiempo del original (tramos)
C=[(A('google')-.15,w('google','escribe'),4.66,5.45),(w('google','escribe'),A('admin'),5.6,8.8),(A('admin'),A('herr'),8.9,10.84),
(A('herr'),w('herr','haz')-.1,10.92,14.1),(w('herr','haz')-.1,A('insta'),14.2,16.22),(A('insta'),w('insta','dale')-.05,16.32,18.02),(w('insta','dale')-.05,A('camp'),18.12,21.1),
(A('camp'),A('meta'),21.28,23.7),(A('meta'),A('pres'),23.8,26.0),(A('pres'),A('like')+.1,26.12,29.75),
(A('frec')-.2,w('frec','Y')-.05,37.72,39.4),(w('frec','Y')-.05,A('prog'),39.75,41.9),(A('prog'),A('ubic'),42.1,46.65),(A('ubic'),A('pub'),46.85,55.05),
(A('pub'),w('pub','publicación')+.1,55.27,56.55),(w('pub','publicación')+.1,w('pub','selecciona')-.1,57.3,59.1),(w('pub','selecciona')-.1,w('pub','deseas'),59.3,60.1),(w('pub','deseas'),A('boton'),61.0,61.25),(A('boton'),A('fin'),61.42,63.65),(A('fin'),A('cta')+.1,64.95,66.1)]
def rec(t): # recorte x,y,ancho,alto (720:520)
    if t<18.07:return 0,718,720,520
    if t<21.2:return 112,806,608,439
    if t<23.75:return 0,806,608,439
    if t<39.53:return 96,806,608,439
    if t<42:return 0,740,720,520
    if t<46.73:return 96,806,608,439
    if t<55.17:return 0,735,720,520
    if t<59.2:return 96,806,608,439
    if t<61.33:return 112,851,580,419
    if t<64:return 96,832,580,419
    return 0,728,690,498
def tapar(t): # zonas borrosas (datos de la cuenta) y fotos que se cambian por el personaje
    B=[];F=[]
    if 10.8<t<16.25:B+=[(200,1222,360,1240)]
    if 10.8<t<14.15:B+=[(195,768,300,798)]
    if 16.25<t<18.07:B+=[(200,1222,420,1240),(114,728,215,752),(0,756,26,782),(200,808,300,872),(450,798,640,832),(450,932,720,948),(450,990,640,1072)]
    if 18.07<=t<21.2:B+=[(8,880,102,934),(690,808,720,834)]
    if 21.2<=t<23.75:B+=[(0,843,92,868)]
    if 37.5<t<39.53:B+=[(150,886,245,910)]
    if 55.1<t<56.72:B+=[(150,898,335,924),(396,984,528,1022),(530,980,660,1005),(530,1168,660,1186)];F+=[(399,1023,525,1149),(533,1005,659,1131)]
    if 56.72<=t<59.2:B+=[(150,858,335,882)]
    if 59.2<=t<60.2:B+=[(440,1008,535,1022),(425,1166,545,1181)];F+=[(124,1006,164,1050),(124,1056,164,1099),(124,1106,164,1138),(127,1164,150,1193)]
    if 60.2<=t<61.33:B+=[(312,1186,395,1204) if t<60.62 else (312,1192,395,1227)];F+=[(309,1044,360,1079)]
    if 61.33<=t<62.55:B+=[(152,982,238,1000)]
    if 61.33<=t<62.4:B+=[(575,1073,618,1129)]
    if 61.33<=t<64:B+=[(402,1018,502,1036)];F+=[(402,1036,521,1197),(533,1073,575,1129)]
    if t>=64:B+=[(271,876,402,901),(0,843,34,864)];F+=[(271,902,439,1127),(456,951,515,1030)]
    return B,F
mini=cv2.imread('mini.png') if os.path.exists('mini.png') else np.full((800,600,3),(60,60,230),np.uint8)
def foto(im,r):
    x,y,X,Y=r;a,b=X-x,Y-y;h,W=mini.shape[:2];k=max(a/W,b/h);m=cv2.resize(mini,(max(a,round(W*k)),max(b,round(h*k))),interpolation=cv2.INTER_AREA);o=(m.shape[1]-a)//2;im[y:Y,x:X]=m[:b,o:o+a]
def flecha(im,p,q):
    p,q=np.array(p,float),np.array(q,float);d=(q-p)/np.linalg.norm(q-p);n=np.array([-d[1],d[0]]);b=q-d*44
    P=np.array([p+n*3,b+n*7,b+n*24-d*8,q,b-n*24-d*8,b-n*7,p-n*3]);cv2.fillPoly(im,[np.round(P*16).astype(np.int32)],(20,0,235),cv2.LINE_AA,4)
def lista():
    M=[]
    for i in range(int(T['dur']*FPS)):
        t=i/FPS;s=None
        for a,b,x,y in C:
            if a<=t<b:s=x+(y-x)*(t-a)/(b-a)
        M.append(s)
    return M
if __name__=='__main__':
    if not os.path.isdir('src'):os.makedirs('src');subprocess.run('ffmpeg -v error -i in.mp4 -q:v 1 src/%05d.jpg',shell=True,check=True)
    os.makedirs('pan',exist_ok=True);M=lista();solo=[int(float(x)*FPS) for x in sys.argv[1:]];u=None;k=0
    for i,s in enumerate(M):
        if s is None or(solo and i not in solo):continue
        n=int(round(s*FPS));f=f'pan/{i:05d}.jpg'
        if n==u and not solo:os.path.exists(f) and os.remove(f);os.link(ult,f);continue
        im=cv2.imread(f'src/{n+1:05d}.jpg');t=n/FPS;B,F=tapar(t)
        for x,y,X,Y in B:im[y:Y,x:X]=cv2.GaussianBlur(cv2.resize(cv2.resize(im[y:Y,x:X],(max(2,(X-x)//11),max(1,(Y-y)//11)),interpolation=cv2.INTER_AREA),(X-x,Y-y)),(0,0),3)
        for r in F:foto(im,r)
        if t>=64:flecha(im,(432,1030),(583,1180))
        x,y,a,b=rec(t);c=cv2.resize(im[y:y+b,x:x+a],(1180,852),interpolation=cv2.INTER_CUBIC);c=cv2.addWeighted(c,1.55,cv2.GaussianBlur(c,(0,0),2.2),-.55,0)
        os.path.exists(f) and os.remove(f);cv2.imwrite(f,c,[1,92]);u=n;ult=f;k+=1
    print(k,'cuadros');json.dump([s is not None for s in M],open('pan.json','w'))
