# assassin-thorns is a closed wreath: build_clean()'s fill_holes step fills the ring's interior,
# so the card shows a bright disc in the middle. This clears the enclosed white region back to
# transparent (the interior of the wreath is background, not ink).
import numpy as np, scipy.ndimage as ndi
from PIL import Image
SRC="/downloads/muse-etch/assassin-thorns.png"
OUT="/downloads/ninocod-v3/ui-v2/themes/engraver/cards/sym-assassin-thorns.webp"
g=np.asarray(Image.open(SRC).convert("L")).astype(float)
white=g>235
lab,n=ndi.label(white)
edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
holes=[i for i in range(1,n+1) if i not in edge]
sz=ndi.sum(white,lab,holes) if holes else []
if len(holes):
    big=holes[int(np.argmax(sz))]
    hole=(lab==big)
else:
    hole=np.zeros_like(white)
im=Image.open(OUT).convert("RGBA")
m=np.asarray(Image.fromarray((hole*255).astype("uint8")).resize(im.size,Image.LANCZOS))>128
a=np.asarray(im).copy()
a[...,3]=np.where(m,0,a[...,3])
Image.fromarray(a,"RGBA").save(OUT,"WEBP",quality=92,method=6)
print("hole px",int(m.sum()),"of",m.size)
