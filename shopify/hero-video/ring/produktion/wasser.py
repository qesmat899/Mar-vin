from studio import *
from ctypes import c_int,c_float,c_void_p,CDLL
from pathlib import Path
folder=Path(__file__).resolve().parent
lib=folder/'libwelle.so'
src=folder/'wasser.cpp'
if not lib.exists() or src.stat().st_mtime>lib.stat().st_mtime:
    subprocess.run(['g++','-shared','-fPIC','-fopenmp','-O3','-ffast-math','-o',lib,src],check=True)
water=CDLL(str(lib)).render
water.argtypes=[c_void_p]+[c_int]*3+[c_float]*6+[c_void_p,c_int,c_int]+[c_float]*4+[c_void_p]
water.restype=None
wall=np.ascontiguousarray(blur(read('produktion/1.png'),9))
def frame(t,mobile=False):
    W,H=(1080,1350) if mobile else (1920,1080)
    q=1-max(0,1-t/6.60)**2.38
    if mobile:
        cx,by,h=W*.50,H*(.594+.036*q),H*(.496+.080*q)
    else:
        cx,by,h=W*(.689+.014*q),H*(.626+.043*q),H*(.532+.079*q)
    D=(4.68 if mobile else 4.92)*(.576 if mobile else .611)*H/h
    eye=.676
    zback=3.2
    horizon=by-h*eye
    yback=horizon+h*eye*D/(D+zback)
    y0=int(yback-.045*H)
    # Unterschiedliches Bildfeld bei Hochformat. Die Rückwand hat einen eigenen Fluchtpunkt.
    k=h*D/(D+zback)
    dx=(357 if mobile else 310)
    dy=(634 if mobile else 551)
    u0=1105 if mobile else 1097
    v0=892
    y,x=np.indices((H,W),dtype='f')
    bg=sample(wall,u0+(x-cx)*dx/k,v0+(y-yback)*dy/k)
    product=np.ascontiguousarray(bottle(1,q,t))
    surf=np.zeros((H-y0,W,3),'f')
    water(surf.ctypes.data,W,H-y0,y0,cx,by,h,D,eye,t,wall.ctypes.data,wall.shape[1],wall.shape[0],u0,v0,dx,dy,product.ctypes.data)
    # Tiefenschärfe fällt vor und hinter der Fokusebene ab
    z=(y[y0:]-by)/h
    df=abs(z)
    a=blur(surf,1.5)
    b=blur(surf,4.8)
    c=blur(surf,12)
    surf=mix(mix(mix(surf,a,S(.005,.070,df)),b,S(.032,.19,df)),c,S(.13,.49,df))
    bg[y0:]=mix(bg[y0:],surf,S(yback-H*.041,yback+.034*H,y[y0:]))
    compose(bg,product,cx,by,h)
    if mobile: bg*=L(1-.89*S(.64,.92,y/H))
    else: bg*=L((1-.54*S(.766,1.06,y/H))*(.56+.44*S(.22,.59,x/W)))
    return finish(bg,50+int(24*t+.5))
if __name__=='__main__':
    for n in sys.argv[1:]:
        t=float(n.strip('m'))
        a=frame(t,'m' in n)
        save('pruefen/w'+n+'.png',a)
