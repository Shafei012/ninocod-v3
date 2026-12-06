s=open("sat.py").read().split('ssheet("#d2b88a"')[0];exec(s)
card=render_svgs([card_i("red",3,"#f0e6cf",'light')])[0]
o=colorize(objs["watch"],TINT["watch"],.35)
put2(card,o,(int(CW*.17),int(CH*.16),int(CW*.83),int(CH*.84)),True)
bg=Image.new("RGB",(CW+40,CH+40),"#1a1a1d");bg.paste(card,(20,20),card);bg.save("oneCard_big.png")
sm=card.resize((61,38),Image.LANCZOS);b2=Image.new("RGB",(61,38),"#1a1a1d");b2.paste(sm,(0,0),sm)
b2.resize((244,152),Image.NEAREST).save("oneCard_small_x4view.png");b2.save("oneCard_61x38.png")
print(card.size)
