src=open("mkfaces.py").read().split("import os")[0]
src=src.replace("amp=3.4","amp=AMP").replace("o=rrect(3,3,W-6,H-6,13,amp*.8,seed)","o=rrect(8,8,W-16,H-16,13,amp*.8,seed)").replace("rim=5 ","rim=RIM ").replace("oa,ob=outline(3+rim+2,3+rim+2,W-2*(3+rim+2),H-2*(3+rim+2)","oa,ob=outline(8+rim+2,8+rim+2,W-2*(8+rim+2),H-2*(8+rim+2)")
AMP=5.5;RIM=5
exec(src)
render_svgs([card_i("cream",3,"#d2b88a","light")])[0].save("faceV4fix.png")
