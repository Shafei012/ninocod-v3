# builds ink/*.webp from Mohamed's two sample images (his own artwork), local test only
from PIL import Image
import numpy as np, json
def cut(img, box, name, pad=6):
    im=img.crop(box).convert('RGB'); a=np.asarray(im).astype(float)
    h,w,_=a.shape
    border=np.concatenate([a[:3].reshape(-1,3),a[-3:].reshape(-1,3),a[:,:3].reshape(-1,3),a[:,-3:].reshape(-1,3)])
    bg=np.median(border,axis=0)
    d=np.sqrt(((a-bg)**2).sum(2))
    al=np.clip((d-28)/70,0,1)
    al[:9]=0; al[-9:]=0; al[:,:9]=0; al[:,-9:]=0
    m=al>0.25
    ys,xs=np.where(m)
    if len(ys)<30: print('EMPTY',name); return
    y0,y1,x0,x1=max(ys.min()-pad,0),min(ys.max()+pad,h),max(xs.min()-pad,0),min(xs.max()+pad,w)
    out=np.dstack([a,al*255]).astype('uint8')[y0:y1,x0:x1]
    o=Image.fromarray(out,'RGBA'); o.thumbnail((200,200),Image.LANCZOS)
    o.save(f'ink/{name}.webp',quality=82,method=6)
g=Image.open('/downloads/image-d0103e0c.jpg'); s=Image.open('/downloads/image-229f51ba.jpg')
xs=[93,297,505,712,918]; ys=[63,220,380,538,697]; W=180; H=125
names={(0,1):'compass',(0,3):'scroll',(1,0):'locket',(1,1):'bottle',(1,2):'glasses',(1,3):'coin',(1,4):'pen',(2,0):'raven',(2,1):'gem',(2,2):'feather',(2,3):'inkwell',(2,4):'magnifier',(3,0):'journal',(3,1):'map',(3,2):'envelope',(3,3):'dividers',(3,4):'candle',(4,0):'satchel',(4,1):'box',(4,2):'hourglass',(4,4):'spyglass'}
for (r,c),n in names.items(): cut(g,(xs[c],ys[r],xs[c]+W,ys[r]+H),n)
for i,(x0,n) in enumerate([(420,'lighter'),(810,'key'),(1200,'watch'),(1590,'book')]): pass
cx=[(30,385),(420,775),(810,1165),(1200,1555)]
for (a,b),n in zip(cx,['lighter','key','watch','book']): cut(s,(a+20,60,b-20,560),n)
json.dump(sorted(list(names.values())+['lighter','key','watch','book']),open('ink/index.json','w'))
