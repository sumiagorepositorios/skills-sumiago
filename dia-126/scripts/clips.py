# recortes de los en vivos: 540x1080 con rostros, nombres, chat y teléfonos tapados
import cv2,numpy as np
U='/mnt/user-data/uploads/'
# (archivo, desde, cajas de rostro [x0,y0,x1,y1] en 1080x2400, otras zonas)
C={'canta':('bce14212-1000931516',0,1.4,[(270,520,640,900),(690,460,1050,820)],[(0,1170,1080,1540)]),
   'moto':('47fedac8-1000931515',0,3.6,[],[(0,0,1080,620),(230,1200,870,1520)]),
   'clase':('24b83653-1000931514',27.6,5,[(150,470,760,1300)],[(640,330,1080,1050)]),
   'panel':('24b83653-1000931514',19.2,5,[],[])}
for k,(f,a,d,car,otr) in C.items():
    v=cv2.VideoCapture(U+f+'.mp4');v.set(cv2.CAP_PROP_POS_MSEC,a*1000);fps=v.get(5);n=0;q=None;t0=None
    fr=[]
    while True:
        ok,im=v.read();t=v.get(cv2.CAP_PROP_POS_MSEC)/1000-a
        if not ok or t>d:break
        fr.append((t,im))
    ts=np.array([x[0] for x in fr]);ts-=ts[0]
    for i in range(int(min(d,ts[-1])*30)):
        im=fr[int(np.abs(ts-i/30).argmin())][1].copy();b=cv2.GaussianBlur(cv2.resize(im,(135,300)),(0,0),5);b=cv2.resize(b,(1080,2400))
        m=np.zeros((2400,1080),np.float32)
        for x0,y0,x1,y1 in [(0,0,1080,330),(0,1540,1080,2400)]+otr:m[y0:y1,x0:x1]=1
        px=cv2.resize(cv2.resize(im,(15,33),interpolation=cv2.INTER_AREA),(1080,2400),interpolation=cv2.INTER_NEAREST)
        m=cv2.GaussianBlur(m,(0,0),14)[...,None];o=im*(1-m)+b*m
        e=np.zeros((2400,1080),np.uint8)
        for x0,y0,x1,y1 in car:cv2.ellipse(e,((x0+x1)//2,(y0+y1)//2),((x1-x0)//2,(y1-y0)//2),0,0,360,255,-1)
        o=np.where(e[...,None]>0,px,o)
        o=cv2.resize(o[120:2280].astype(np.uint8),(540,1080),interpolation=cv2.INTER_AREA)
        cv2.imwrite(f'fr/{k}_{i:03d}.jpg',o,[1,90]);n=i+1
    print(k,n)
