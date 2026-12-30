# Etikett: Wortmarke + Emblem (Markendateien) + FRAGRANCES, Lage wie auf dem Produktfoto
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'material'))
S=8; x0,y0,W,H=620,725,360,290   # Ausschnitt im Produktfoto (Sombre)
out=Image.new('RGBA',(W*S,H*S),(0,0,0,0))
def put(f,box):
    im=Image.open(f).convert('RGBA'); a=np.asarray(im)[...,3]
    ys,xs=np.where(a>100); im=im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
    b=[(box[0]-x0)*S,(box[1]-y0)*S,(box[2]-x0)*S,(box[3]-y0)*S]
    im=im.resize((b[2]-b[0],b[3]-b[1]),Image.LANCZOS); out.alpha_composite(im,(b[0],b[1]))
put('word.png',(643,741,955,816))
put('emblem.png',(724,834,874,958))
ft=ImageFont.truetype('cinzel.ttf',int(35*S)); ft.set_variation_by_axes([560])
t='FRAGRANCES'; d=ImageDraw.Draw(out); w=[d.textlength(c,font=ft) for c in t]
tot=(949-652)*S; gap=(tot-sum(w))/(len(t)-1); x=(652-x0)*S
bb=d.textbbox((0,0),'E',font=ft)
for c,ww in zip(t,w):
    d.text((x,(976-y0)*S-bb[1]),c,font=ft,fill=(222,160,50,255)); x+=ww+gap
out.save('label.png'); print(out.size)
