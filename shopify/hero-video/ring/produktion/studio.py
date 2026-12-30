"""Reproduzierbares Compositing. Aufruf aus hero mit dem Python aus AUFTRAG.md."""
import numpy as np
from numpy import exp, sin, cos, sqrt, pi, abs, maximum as mx, minimum as mn
import cv2 as cv
import sys, time, subprocess
cv.setNumThreads(3)
def read(path):
    return cv.imread(path)[:,:,::-1].astype('f')
def save(path,img):
    cv.imwrite(path,np.clip(np.rint(img[:,:,::-1]),0,255).astype('uint8'))
def rgb(*a): return np.array(a,'f')
def C(x): return np.clip(x,0.,1.)
def L(x): return x[...,None]
def mix(x,y,s): return x+(y-x)*L(s)
def S(l,r,x):
    a=C((x-l)/(r-l))
    return a*a*(3-2*a)
def G(x,w): return exp(-(x/w)**2)
def blur(im,s): return cv.GaussianBlur(im,(0,0),s)
def sample(im,x,y):
    return cv.remap(im,x.astype('f'),y.astype('f'),cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
def box(x,y,l,t,r,b,s):
    return S(l-s,l+s,x)*S(t-s,t+s,y)*S(r+s,r-s,x)*S(b+s,b-s,y)
# Nachgezeichnete Kontur der Originalaufnahme. Keine neu gesetzten Buchstaben.
photo=read('material/p-calura.jpg')[260:1220,480:1120].copy()
p=rgb((248,54),(263,50),(284,46),(309,43.8),(330,43.5),(352,44.5),(375,47.5),(402,54.2),(419,55),(421,56),(422,61),(421.5,255),(420,258),(406,261),(404.5,262),(404.5,284),(402,286),(405,288.5),(507,302),(568,311),(584,313),(596,322),(602,329),(603,334),(601,852),(600.5,914),(597,920),(582,933),(531,950.5),(514,952),(129,952),(114,950),(70,936),(50,920),(48.5,915),(46,813),(44,474),(43,332),(45,326),(57,313),(70,311.2),(148,301),(241,289),(249,287),(248,284),(249,262),(233,259),(231,257),(229,79),(231,78),(231,58),(233,56))
a=np.zeros((960*4,640*4),np.uint8)
cv.fillPoly(a,[np.rint((p+.5)*4).astype(np.int32)],255)
alpha=blur(cv.resize(a,(640,960),interpolation=cv.INTER_AREA).astype('f')/255,.6)
del a
Y,X=np.indices(alpha.shape,dtype='f')
R,A,B=photo.transpose(2,0,1)
lum=(R*.31+A*.59+B*.10)
gold=box(X,Y,168,462,481,730,5)*S(19,52,A-B)*S(69,129,R)
def bottle(idea,q=0,t=0):
    x=X-324
    y=Y
    # Optische Dichte der klaren Kanten, Flüssigkeit und Goldfolie getrennt.
    l=lum/255
    u=S(.09,1.06,l)
    surf=L(7+l*27+219*u**2.35)*rgb(1,.855,.676)+L((R-A)*u)*rgb(.80,.17,-.42)
    core=box(x,y,-180,365,179,780,7)
    amber=(A-43)*.92+29
    light=[0,1,.78,1.13][idea]
    v=(x*.005+y*.003)
    beam=x*.79+y*.53-366+q*40
    # Schräges Gegenlicht fällt durch die Flüssigkeit, das Steigrohr bleibt erhalten.
    warm=light*(21+54*G(beam,132)+34*G(x+134,38)+42*G(y-755,36))
    if idea==2: warm=light*(11+101*G(x-y*.33+220,92)+33*G(y-763,61))
    if idea==3: warm=light*(40+88*G(x-107,88)+37*G(y-745,50)-25*G(x+46,64))
    fluid=L(mx(0,amber+warm-42))*rgb(1,.48,.173)+rgb(9,4,4)+L(mx(0,warm-64))*rgb(.1,.20,.075)
    detail=lum-blur(lum,3)
    fluid+=L(mx(detail,-8)*.37)*rgb(1,.83,.64)
    fluid+=L(G(x+126,36)*G(y-712,86))*rgb(23,11,4)
    transmission=S(24,-7,A-B)*S(143,90,A)*box(x,y,-216,360,218,784,10)
    surf=mix(surf,fluid,mx(core,transmission)*S(32,8,A-B))
    # Rücklicht an den Facetten und optische Abdunklung durch den Fuß
    base=S(766,844,y)
    foot=L(9+166*u**3.65+30*G(y-917,8)+22*G(y-931,13)*G(x-84,138))*rgb(1,.70,.41)
    surf=mix(surf,foot,base*.93)
    edge=abs(x)
    d=(.68+.39*G(x-243,62)+.30*G(x+250,46)+.30*G(y-351,19))
    d+=.31*G(x-190,19)+.17*G(x+201,13)
    surf*=L(1+(d-1)*S(40,124,lum)*S(265,319,y))
    # Subtile Lichtkanten im Glas
    lines=G(x-269+q*2.5,2.55)*.94+G(x-257+q*5,8)*.29+G(x+268+q*2,3)*.55+G(x+206,2.4)*.44
    surf+=L(lines*S(319,414,y)*S(942,788,y)*(.16+.84*l))*rgb(163,124,78)
    surf+=L((G(x+243,24)*G(y-337,38)+G(x-247,23)*G(y-786,98))*(.14+l**3))*rgb(151,109,60)
    surf+=L((G(y-355,8)+G(y-791,16))*(.55+.45*sin(x*.037+q))*(l**2))*rgb(114,74,31)
    # Weiße Kappe und die beiden originalen Goldringe
    caplight=.61+.37*G(x+59+4*q,63)+.25*G(x-91,10)
    cap=L((lum-120)*1.31+104)*L(caplight)*rgb(1,.948,.854)+rgb(10,6,4)
    cap+=L(39*G(x-91,4)+8*G(y-252,8))*rgb(1,.84,.67)
    surf=mix(surf,cap,S(78,80,y)*S(263-3*(x/92)**4,260-3*(x/92)**4,y))
    surf=mix(surf,photo*rgb(.98,.913,.81),S(55,52,y))
    ring=S(76,82,y)+S(263,258,y)
    metal=photo*rgb(1.05,.955,.79)*L(.84+.28*u)
    metal+=L((G(x+46+q*11,5)+G(x-68+q*5,13))*u)*rgb(56,51,36)
    surf=mix(surf,metal,S(54,56,y)*S(289,283,y)*S(1.98,1.05,ring))
    foil=photo*rgb(1.014,.982,.96)
    foil+=L(G(x+122-q*218,48)*S(128,198,R))*rgb(29,30,21)
    foilzone=blur(gold,2.1)
    surf+=L(foilzone*(1-gold))*rgb(69,28,9)
    surf=mix(surf,foil,gold)
    if idea==1:
        # Gerichtetes Licht aus der anlaufenden Wasserwelle streift den Schliff.
        flash=G(t-.43,.34)
        scatter=G(x-216,42)*G(y-763,90)+G(x+245,31)*G(y-826,28)
        surf+=L(scatter*flash*(.1+1.4*u**2))*rgb(186,119,58)
        surf+=L(flash*G(x-67,110)*G(y-767+.085*x,40))*rgb(63,32,9)
        surf+=L(flash*G(x+219,64)*G(y-339,20)*u)*rgb(89,67,36)
        # Die helle Wasserlinie spiegelt sich in beiden Schliffflächen des Fußes.
        # In den inneren Facetten fällt ein weicher gebündelter Reflex nach oben.
        ax=abs(x)
        fall=G(y-828,149)
        phase=.014*x+.010*y+t*2.61
        conf=.61+.16*sin(phase)+.13*cos(phase*1.4+.012*y)
        lit=G(y-862+x*.045-21*sin(.012*x+1.9*t),19)*G(ax-100,97)
        surf+=L(lit*(.15+l*l)*.97)*rgb(206,130,45)
        band=G(y-924-6*cos(x*.009+1.74*t),4.4)*G(x-78,159)
        surf+=L(band*conf+G(y-944,2.3)*G(x+122,96)*.64)*rgb(199,125,48)
        high=.57*G(x-256,6)+.77*G(x+261,4)+.6*G(x+188,2.9)+.52*G(x-196,2.9)
        surf+=L(fall*conf*high*(.19+u**2))*rgb(196,147,92)
        surf+=L((.38+.55*u)*G(y-780,36)*conf*G(x-84,87))*rgb(90,53,22)
        surf+=L(G(y-816,102)*G(ax-211,57)*conf*u**2)*rgb(98,69,37)
        surf+=L(G(y-762,24)*G(x+63,98)*conf)*rgb(33,15,4)
        # Bündelung durch den gewölbten inneren Schliff.
        curve=748-.13*x-.0008*x*x-19*sin(.009*x+t*2.4)
        surf+=L(G(y-curve,19)*G(x-76,84)*conf)*rgb(45,22,5)
    return surf
def compose(bg,img,cx,by,h):
    W=bg.shape[1]
    y0=max(0,int(by-1.02*h))
    y1=min(len(bg),int(by+.01*h))
    x0=max(0,int(cx-.34*h))
    x1=min(W,int(cx+.34*h))
    y,x=np.indices((y1-y0,x1-x0),dtype='f')
    x=(x+x0-cx)*909/h+324
    y=(y+y0-by)*909/h+952
    region=bg[y0:y1,x0:x1]
    region[:]=mix(region,sample(img,x,y),sample(alpha,x,y))
def finish(im,seed=62):
    h,w=im.shape[:2]
    # Rolloff und dezente Überstrahlung an Spitzlichtern
    br=mx(im-149,0)
    tiny=cv.resize(br,(w//5,h//5),interpolation=cv.INTER_AREA)
    im+=.13*cv.resize(blur(tiny,2),(w,h))+.078*cv.resize(blur(tiny,7),(w,h))
    im=mn(im,217)+39*(1-exp(-mx(0,im-217)/39))
    im=im*.987+rgb(4.5,3.6,3.15)
    im=blur(im,.49)
    grain=np.random.default_rng(seed).standard_normal((h,w),dtype='f')
    im+=L(grain*(.72+1.45*S(10,115,im[:,:,1])))
    return im
def solid(i):
    W,H=1920,1080
    y,x=np.indices((H,W),dtype='f')
    cx,by,h=(1287,747,663) if i==2 else (1346,742,672)
    im=read('produktion/%s.png'%i)
    im=sample(im,x*im.shape[1]/W,(y+77-78*S(786,1092,y))*im.shape[0]/H)
    bg=blur(im,2.8 if i==2 else 4.3)
    im=mix(im,bg,S(686,624,y))
    im*=L(1-.61*S(792,1033,y))
    product=bottle(i,.6)
    # Kontaktschatten und längerer Schlagschatten zur Kamera hin
    dx,dy=(x-cx)/h,(y-by)/h
    wide=G(mx(abs(dx)-.245,0),.08)
    if i==3:
        sh=S(.36,.255,abs(dx))*S(-.05,0,dy)*S(.52,-.01,dy)*.94
        refl=sample(product,dx*909+324,952-dy*909)
        refl=mix(blur(refl,1.7),blur(refl,9),S(0,.21,dy))
        im=mix(im,refl*rgb(.86,.77,.65),sh)
    else:
        intensity=.72*S(-.06,.002,dy)*S(.105,.023,dy)*S(.34,.24,abs(dx+dy*1.65))
        im*=L(1-intensity)
        caustic=(G(dy+.01+.066*(dx+.3),.009)+.52*G(dy-.034-.12*dx,.004))*G(dx+.42,.138)
        im+=L(caustic)*im*1.33
    edge=dy+mx(abs(dx)-.218,0)*.282
    im*=L(1-wide*(.5*G(edge,.035)+.49*G(edge,.007)))
    compose(im,product,cx,by,h)
    return finish(im)
if __name__=='__main__':
    for i in [2,3]:
        save('phase1/idee-%d.png'%i,solid(i))
