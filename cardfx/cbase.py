import math,random,colorsys
W,H=340,230
FILL={"red":(123,31,39),"blue":(52,80,111),"black":(20,20,22),"cream":(232,220,192)}
PAPER="#f0e6cf"
def hexc(c):return "#%02x%02x%02x"%tuple(int(max(0,min(255,v))) for v in c)
def tint(c,name):
    if name=="cream":return hexc([v*0.55 for v in c])
    return hexc([v+(255-v)*0.42 for v in c])
class N:
    def __init__(s,seed):
        r=random.Random(seed);s.p=[(r.uniform(.5,2.5)*k,r.uniform(0,6.28)) for k in (1,2.3,4.1,7.7)];s.a=[1,.55,.3,.18]
    def __call__(s,t):return sum(a*math.sin(f*t+ph) for (f,ph),a in zip(s.p,s.a))
def rrect(x,y,w,h,r,amp,seed,steps=240):
    n1,n2=N(seed),N(seed+9);pts=[];per=2*(w+h)-8*r+2*math.pi*r
    for i in range(steps):
        d=per*i/steps;
        segs=[(w-2*r,"t"),(math.pi*r/2,"a1"),(h-2*r,"r"),(math.pi*r/2,"a2"),(w-2*r,"b"),(math.pi*r/2,"a3"),(h-2*r,"l"),(math.pi*r/2,"a4")]
        for L,k in segs:
            if d<=L:break
            d-=L
        if k=="t":px,py,nx,ny=x+r+d,y,0,-1
        elif k=="r":px,py,nx,ny=x+w,y+r+d,1,0
        elif k=="b":px,py,nx,ny=x+w-r-d,y+h,0,1
        elif k=="l":px,py,nx,ny=x,y+h-r-d,-1,0
        else:
            a=d/r;c={"a1":(x+w-r,y+r,-math.pi/2),"a2":(x+w-r,y+h-r,0),"a3":(x+r,y+h-r,math.pi/2),"a4":(x+r,y+r,math.pi)}[k]
            th=c[2]+a;px,py=c[0]+r*math.cos(th),c[1]+r*math.sin(th);nx,ny=math.cos(th),math.sin(th)
        t=i/steps*6.283;o=amp*(n1(t*3)*.75+n2(t*5)*.25)
        pts.append((px+nx*o,py+ny*o))
    return "M"+"L".join(f"{a:.1f} {b:.1f}" for a,b in pts)+"Z"
def wl(x1,y1,x2,y2,amp,seed,steps=14):
    n=N(seed);pts=[]
