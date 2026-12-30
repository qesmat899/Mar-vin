from studio import *
from ctypes import c_int,c_float,c_void_p,CDLL
from pathlib import Path
folder=Path(__file__).resolve().parent
lib=folder/'libfilm.so'
src=folder/'ring.cpp'
if not lib.exists() or src.stat().st_mtime>lib.stat().st_mtime:
    subprocess.run(['g++','-shared','-fPIC','-fopenmp','-O3','-ffast-math','-march=native','-o',lib,src],check=True)
water=CDLL(str(lib)).render
water.argtypes=[c_void_p]+[c_int]*3+[c_float]*6+[c_void_p,c_int,c_int]+[c_float]*4+[c_void_p]+[c_float]*5
water.restype=None
wall=np.ascontiguousarray(blur(read('produktion/1.png'),9))
from functools import lru_cache
FPS=24
N=162
check=Path('pruefen/ring')
def clock(n):
    t=n/FPS
    # Gleite in den letzten 1,1 s sanft in die Ruhe.
    f=max(0,1-(N-1-n)/27)
    return t-27/FPS*(f**3-.5*f**4), 1-f*f*(3-2*f)
def geometry(n,mobile,scale=1):
    t,speed=clock(n)
    q=1-(1-n/(N-1))**2.38
    W,H=(1080,1350) if mobile else (1920,1080)
    if mobile:
        cx,by,h=W*.50,H*(.608+.022*q),H*(.534+.042*q)
    else:
        cx,by,h=W*(.689+.014*q),H*(.626+.043*q),H*(.532+.079*q)
    D=(4.68 if mobile else 4.92)*(.576 if mobile else .611)*H/h
    return int(W*scale),int(H*scale),cx*scale,by*scale,h*scale,D,q
def product(q,t):
    # Optische Grundzeichnung aus der freigegebenen Calura-Aufnahme
    b=bottle(1,q,1.56+.80*t)
    rise=S(.02,2.32,t)
    strength=G(t-1.91,.59)
    intro=1-S(.12,2.44,t)
    b*=L(.64+.36*rise+(.135*intro)*S(88,215,lum)+.05*strength)
    # Kappe. Aufgehellte rechte Kante, reflektiertes Gold und linke Abschattung.
    top=b[:290]
    y=Y[:290]; x=X[:290]-325
    a=x/96
    u=lum[:290]
    m=S(78,80,y)*S(263-3*a**4,260-3*a**4,y)
    tex=u-blur(u,5)
    level=89+123*G(a-.26,.78)+29*G(a+.96,.14)+9*G(y-111,74)-9*G(y-247,30)
    level+=.8*tex
    cap=L(level)*rgb(1,.944,.855)
    cap+=L(G(a-.96,.165))*rgb(106,62,20)+L(G(a-.97,.045))*rgb(48,36,23)
    cap+=L(G(y-253,12))*rgb(14,9,2)
    cap*=.76+.24*rise
    # Eine gebogene, nach oben laufende Kaustik des Wassers streift den Zylinder.
    beam=246-254*(t-1.91)+38*a-41*a*a+9*sin(a*4.2+t*8)
    bounce=G(t-2.20,.397)*(.15+.85*G(a-.64,.56))
    cap+=L(bounce*(.42+1.32*G(y-beam,23)+.59*G(y-beam+33,10)))*rgb(91,52,12)
    top[:]=mix(top,cap,m)
    top+=L((1-m)*(.3+.7*u/255)*G(x-65+6*q,19)*(.38+1.33*G(t-2.46,.24)+.8*G(t-1.89,.18)))*rgb(116,78,31)
    top+=L((1-m)*G(x+51-14*q,6)*G(t-2.4,.24))*rgb(71,53,28)
    # Fuß. Das Wellenlicht wird entlang der beiden vorhandenen Brechungskanten gebündelt.
    y=Y[775:]; x=X[775:]-324
    foot=b[775:]
    f=G(t-1.70,.45)
    bar=x-94+460*(t-1.55)
    path=y-874+14*sin(x*.014+t*3.6)+.057*x
    lit=(.26+.74*lum[775:]/230)*G(bar,185)
    foot+=L(f*lit*(.65*G(path,40)+.6*G(path,10)+1.28*G(y-923+4*cos(.02*x+t*4),7)))*rgb(186,117,47)
    # Facetten und Flüssigkeit mit voneinander abweichenden Lichtwegen
    y=Y[290:845]; x=X[290:845]-324
    side=b[290:845]
    l=lum[290:845]/255
    ax=abs(x)
    wave=765-(t-1.52)*532+.185*x+32*sin(x*.014-3*t)
    side+=L(G(t-1.88,.52)*G(ax-244,52)*(.12+l*l)*(.54+1.37*G(y-wave,95)+.75*G(y-wave-92,29)))*rgb(169,109,47)
    side+=L(G(t-2.19,.29)*G(y-344,19)*G(x-84,199)*l**2)*rgb(174,109,44)
    axis=x+.36*(y-565)-100+423*(t-1.75)
    line=756-318*(t-1.52)-.22*x-.00085*x*x+14*sin(x*.015+4*t)
    flux=(.44*G(axis,168)+.42*G(y-line,126)*G(axis,215)+.16*G(y-line,36)*G(axis,178))
    flux+=.37*G(x-147,34)*G(y-586,191)*G(t-1.7,.34)+.28*G(x+142,35)*G(y-583,194)*G(t-2.26,.38)
    flux*=strength*box(x,y,-191,362,191,785,24)
    foil=gold[290:845]
    side+=L(flux*(1-foil)*(1-.48*blur(foil,3)))*rgb(107,59,16)
    side+=L(foil*strength*G(axis,82))*rgb(38,33,23)
    return np.ascontiguousarray(b)
def contact(bg,cx,by,h,t,light):
    # Leichte konkave Benetzung, gebrochene Spiegelung und schmaler, unterbrochener Saum
    x0=int(cx-.34*h); y0=int(by-.058*h)
    reg=bg[y0:int(by+.021*h),x0:int(cx+.34*h)]
    y,x=np.indices(reg.shape[:2],dtype='f')
    u=(x+x0-cx)*909/h
    v=(y+y0-by)*909/h
    edge=mx(abs(u)-203,0)
    d=v+edge*.266+.0014*edge**2+2.1+.72*sin(.042*u+3*t)+.35*cos(.086*u+1.7*t)
    glue=S(286,268,abs(u))
    bent=sample(reg,x,y+3.7*h/909)
    reg[:]=mix(reg,bent,G(d-1,2.8)*glue*.38)
    reg*=L(1-.34*glue*G(d,2.7))
    glint=(.12+.88*G(abs(u)-239,38)+.33*G(u+98,88))
    reg+=L(glue*light*(G(d,1.52)+.24*G(d-3,2.8))*glint*(.65+.35*sin(u*.044+t*3.2)))*rgb(204,142,59)
@lru_cache(maxsize=2)
def grid(w,h):
    y,x=np.indices((h,w),dtype='f')
    grain=np.random.default_rng(901).standard_normal((h,w),dtype='f')
    return x,y,blur(grain,.82)*2.8
def frame(n,mobile=False,scale=1):
    t,speed=clock(n)
    W,H,cx,by,h,D,q=geometry(n,mobile,scale)
    eye=.676
    k=h*D/(D+3.2)
    yback=by-h*eye+eye*k
    y0=int(yback-.045*H)
    dx,dy=(357,634) if mobile else (310,551)
    u0=1105 if mobile else 1097
    v0=892
    x,y,grain=grid(W,H)
    rise=S(.07,2.42,t)
    pulse=G(t-1.58,.343)
    # Geringe Bewegung der breiten, unscharfen Lichtreflexe auf der Rückwand
    u=u0+(x-cx)*dx/k
    v=v0+(y-yback)*dy/k
    v+=6.8*sin(.012*u+.008*v+1.82*t)+4.1*sin(.006*u-.013*v-2.18*t)
    bg=sample(wall,u,v)
    bg*=.445+.555*rise+.14*G(t-1.94,.66)
    img=product(q,t)
    surf=np.empty((H-y0,W,3),'f')
    ws=(.23+.89*S(.04,1.07,t))*(1-.86*S(2.43,4.82,t))
    light=.385+.615*rise+.26*pulse
    drift=.52+.48*S(.07,1.86,t)-.17*S(3.54,6.25,t)
    water(surf.ctypes.data,W,H-y0,y0,cx,by,h,D,eye,t,wall.ctypes.data,wall.shape[1],wall.shape[0],u0,v0,dx,dy,img.ctypes.data,speed,ws,light,pulse,drift)
    df=abs((y[y0:]-by)/h)
    a=blur(surf,1.5*scale)
    b=blur(surf,4.8*scale)
    c=cv.resize(blur(cv.resize(surf,(W//3,len(surf)//3),interpolation=cv.INTER_AREA),4*scale),(W,len(surf)))
    surf=mix(mix(mix(surf,a,S(.005,.070,df)),b,S(.032,.19,df)),c,S(.13,.49,df))
    bg[y0:]=mix(bg[y0:],surf,S(yback-H*.041,yback+.034*H,y[y0:]))
    compose(bg,img,cx,by,h)
    contact(bg,cx,by,h,t,light)
    if mobile: bg*=L(1-.89*S(.64,.92,y/H))
    else: bg*=L((1-.54*S(.766,1.06,y/H))*(.56+.44*S(.22,.59,x/W)))
    im=finish(bg,690+n)
    im+=L(grain*.85)
    return im
if __name__=='__main__':
    for s in sys.argv[1:]:
        n=int(s.strip('m'))
        a=frame(n,'m' in s,.5)
        save(str(check/f't{s}.png'),a)
