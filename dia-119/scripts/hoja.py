import sys,glob
from PIL import Image
f,n,h=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);fs=sorted(glob.glob(f'salida/{f}-*.jpg'));I=[Image.open(x) for x in fs];w=int(I[0].width*h/I[0].height)
s=Image.new('RGB',(w*n,h*-(-len(I)//n)))
for i,x in enumerate(I):s.paste(x.resize((w,h)),(i%n*w,i//n*h))
s.save(f'hoja-{f}.jpg',quality=88)
