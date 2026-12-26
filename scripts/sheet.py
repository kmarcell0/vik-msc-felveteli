import sys,pymupdf
from PIL import Image
f,out,cols,dpi=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); pp=[int(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else None
d=pymupdf.open(f); ims=[]
for i in pp or range(len(d)):
    p=d[i].get_pixmap(dpi=dpi); ims.append(Image.frombytes('RGB',(p.width,p.height),p.samples))
w,h=ims[0].size; s=Image.new('RGB',(w*cols,h*-(-len(ims)//cols)),'white')
for k,i in enumerate(ims): s.paste(i,(k%cols*w,k//cols*h))
s.save(out); print(len(d),'pages')
