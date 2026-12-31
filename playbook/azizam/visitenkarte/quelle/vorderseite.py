"""Vorderseite rechnen: goldener Schriftzug hinter dem Flakon -> front.jpg (800 dpi).
Aufruf in diesem Ordner: python3 vorderseite.py [Skalierung, z. B. 0.45 als schnelle Vorschau]. Braucht numpy, scipy, Pillow."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter as gf
import sys
Q=float(sys.argv[1]) if len(sys.argv)>1 else 1
W,H=int(2866*Q),int(1921*Q)   # 91 x 61 mm bei 800 dpi
Q*=.76                          # Fasen und Unschärfen passend zur Schriftgröße
_g=gf
def gf(a,s): return _g(a,tuple(x*Q for x in s) if isinstance(s,tuple) else s*Q)
L,T,CW,CH=306,-50,1492,1000
src=Image.open('flakon.jpg').convert('RGB')
# 50 px Luft über der Kappe: glatten Hintergrund nach oben spiegeln
_p=np.pad(np.asarray(src),((50,0),(0,0),(0,0)),'reflect')
bg=Image.fromarray(_p).resize((W,H),Image.LANCZOS,box=(L,0,L+CW,CH)).filter(ImageFilter.UnsharpMask(5,55,2))
B=np.asarray(bg).astype(float)/255
S=W/CW
def P(pts): return [((x-L)*S,(y-T)*S) for x,y in pts]
def mask(polys,blur=3):
    m=Image.new('L',(W,H),0);d=ImageDraw.Draw(m)
    for p in polys:d.polygon(P(p),fill=255)
    return gf(np.asarray(m).astype(float)/255,blur)
cap=[(1282,72),(1300,64),(1351,61),(1402,64),(1421,72),(1421,223),(1282,223)]
neck=[(1295,220),(1409,220),(1409,240),(1295,240)]
body=[(1147,268),(1150,258),(1230,248),(1293,238),(1410,238),(1470,248),(1549,258),(1552,268),(1552,702),(1500,718),(1195,718),(1148,702)]
solid=mask([cap,neck]); glass=mask([body])
# word
w=Image.open('schriftzug.png').convert('L');w=w.crop(w.getbbox())
ww=int(W*.55);wh=int(ww*w.height/w.width)
x0=int(W*.079); y1=int(H*.772); y0=y1-wh
M=np.zeros((H,W));M[y0:y1,x0:x0+ww]=np.asarray(w.resize((ww,wh),Image.LANCZOS))/255
print('word mm',ww/W*91,wh/H*61,'top',y0/H)
# bevel
D=edt(M>.5)/Q
h=gf(D*.95,5*Q/Q)                       # gemeisselter Grat statt Wulst
gy,gx=np.gradient(h); gy/=Q; gx/=Q
n=np.dstack([-gx,-gy,np.ones_like(h)*.85]); n/=np.linalg.norm(n,axis=2,keepdims=True)
X=np.linspace(0,1,W)[None,:]; Y=np.linspace(0,1,H)[:,None]
def lam(v): v=np.array(v,float);v/=np.linalg.norm(v);return np.clip((n*v).sum(2),0,1)
key=lam((.85,-.35,.45)); spec=lam((.55,-.55,.75))**22
u=n[...,0]*1.1-n[...,1]*.8+X*2.2+Y*1.1            # Umgebung: weiche Lichtbaender im Metall
band=.5+.5*np.sin(u*5.2)
amb=.74+.40*np.clip(X/.62,0,1)
t=np.clip((.25+.64*key**1.15+.20*band*(.3+key))*amb,0,1)
stops=np.array([0,.2,.42,.64,.84,1]);cols=np.array([[34,14,3],[104,54,10],[184,112,26],[226,164,58],[250,212,122],[255,242,196]])/255
G=np.dstack([np.interp(t,stops,cols[:,i]) for i in range(3)])
G=np.clip(G+(spec*amb*.55)[...,None]*np.array([1,.9,.68]),0,1)
rim=np.exp(-((D-3.5)/2.6)**2)*(lam((.8,-.5,.2))+.35)*amb; G=np.minimum(G,np.array([1,.93,.74]));G=np.clip(G+rim[...,None]*.34*np.array([1,.8,.45]),0,1)
rng=np.random.default_rng(1);
# Schimmer hinter dem Wort
glow=gf(M,120)*.30
C=B+glow[...,None]*np.array([.62,.33,.10])*(1-glass-solid).clip(0,1)[...,None]
sh=np.roll(gf(M,16),(int(14*Q),int(-10*Q)),(0,1))*.45*(1-np.clip(glass+solid,0,1)); C*=1-sh[...,None]
# Spiegelung im Wasser
wl=y1-6; ref=np.zeros((H,W));rg=np.zeros((H,W,3)); k=min(H-wl,wl)
sq=1.0
ref[wl:wl+k]=M[wl-k:wl][::-1]; rg[wl:wl+k]=G[wl-k:wl][::-1]
yy=np.arange(H)[:,None]; rip=Q*(9*np.sin(yy/Q/17.)+6*np.sin(yy/Q/7.3+1))
xx=(np.arange(W)[None,:]+rip.astype(int)).clip(0,W-1); ref=ref[yy,xx]; rg=rg[yy,xx]
ref=gf(ref,(20,7)); rg=np.dstack([gf(rg[...,i],(14,7)) for i in range(3)])
fade=np.clip(1-(yy-wl)/(H*.17),0,1)**1.5*(yy>=wl)*.42
a=(ref*fade*(1-glass-solid).clip(0,1))[...,None]; C=C*(1-a)+rg*a
# Wort: vor Hintergrund, hinter Flakon; durchs Glas gedämpft und leicht gebrochen
sx=int(20*Q); Mr=np.roll(M,-sx,1); Gr=np.roll(G,-sx,1)
Mr=gf(Mr,2.2);Gr=np.dstack([gf(Gr[...,i],2.2) for i in range(3)])
aw=(M*(1-np.clip(glass+solid,0,1)))[...,None]; C=C*(1-aw)+G*aw
lum=B.mean(2); keep=np.clip((lum-.30)/.30,0,1)   # Glanzkanten des Glases bleiben vorn
ag=(Mr*glass*(1-solid)*.66*(1-keep))[...,None]; C=C*(1-ag)+Gr*np.array([1,.80,.52])*ag
C=np.clip(C+rng.normal(0,.006,(H,W,1)),0,1)
Image.fromarray((C*255).astype('uint8')).save('front.jpg',quality=95,subsampling=0,dpi=(800,800))
