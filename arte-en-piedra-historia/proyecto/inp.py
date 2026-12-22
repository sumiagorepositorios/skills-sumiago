# extrae clips a 30fps, limpia el texto quemado y corrige color
import cv2,numpy as np,subprocess,json
SZ={2:(464,832),3:(464,832),4:(720,1280),5:(464,832)}
def clip(s,a,d,sp=1.0,W=0,H=0,z=1.0,fx=.5,fy=.5):
    w,h=SZ[s];n=int(round(d*30))+2
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-i',f's{s}.mp4','-t',str(d*sp+.3),'-vf',f'setpts=PTS/{sp},fps=30,scale={w}:{h}','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    F=np.frombuffer(r,np.uint8).reshape(-1,h,w,3);out=[]
    for f in F[:n]:
        f=f.copy()
        if s!=5:
            y0,y1=int(h*.735),int(h*.80);x0,x1=int(w*.2),int(w*.8);b=f[y0:y1,x0:x1];k=max(9,int(w*.028))|1
            mn=b.min(2);th=cv2.morphologyEx(mn,cv2.MORPH_TOPHAT,np.ones((k,k),np.uint8))
            m=((th>60)&(mn>165)).astype(np.uint8)*255
            if m.any(): m=cv2.dilate(m,np.ones((5,5),np.uint8));f[y0:y1,x0:x1]=cv2.inpaint(b,m,4,cv2.INPAINT_TELEA)
        out.append(f)
    return out
if __name__=='__main__':
    ims=[clip(s,a,.1)[0] for s,a in [(2,5.2),(2,13.3),(2,17.5),(2,14.5),(4,1.2),(4,7.5),(4,13),(4,22),(4,25.2),(3,5.2),(3,9),(3,16.6),(3,19)]]
    ims=[cv2.resize(i,(270,480)) for i in ims];ims+=[ims[0]*0]
    cv2.imwrite('chk/inp.jpg',np.vstack([np.hstack(ims[:7]),np.hstack(ims[7:14])]))
