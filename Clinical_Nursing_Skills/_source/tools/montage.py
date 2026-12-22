"""montage.py OUT.jpg WIDTH shot.png[:y0-y1] ... : put page screenshots side by side"""
import sys
from PIL import Image
out,w=sys.argv[1],int(sys.argv[2]); ims=[]
for a in sys.argv[3:]:
    c=None
    if a.rsplit(":",1)[-1].replace("-","").isdigit(): a,r=a.rsplit(":",1); c=[int(x) for x in r.split("-")]
    im=Image.open(a).convert("RGB")
    if c: im=im.crop((0,min(c[0],im.height-10),im.width,min(c[1],im.height)))
    ims.append(im.resize((w,int(im.height*w/im.width))))
H=max(i.height for i in ims); s=Image.new("RGB",(sum(i.width+8 for i in ims),H),"#888"); x=0
for i in ims: s.paste(i,(x,0)); x+=i.width+8
s.save(out,quality=82); print(s.size)
