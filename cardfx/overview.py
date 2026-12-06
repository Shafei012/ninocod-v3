
from PIL import Image,ImageDraw,ImageFont
src=[("card-designs.png",4,[0],"A Flat reference"),("engr-card-designs.png",4,[3],"H Edge hatch"),("ref-card-designs.png",2,[0,1],""),("dir-card-designs.png",4,[1,3],"")]
rows=[]
for f,n,idx,_ in src:
    im=Image.open(f).convert("RGB");h=im.height//n
    for i in idx: rows.append(im.crop((0,i*h,im.width,(i+1)*h)))
W=1500;rows=[r.resize((W,int(r.height*W/r.width))) for r in rows]
S=Image.new("RGB",(W,sum(r.height for r in rows)+10*len(rows)),"#1a1a1d");y=0
for r in rows:S.paste(r,(0,y));y+=r.height+10
S.save("overview-all.png");print(S.size)
