"""Aufruf aus hero, siehe FILM.md."""
from ring import *
from PIL import Image
def target(mobile):
    return 'azizam-hero-ring-'+('mobil' if mobile else 'desktop')
def raw(m,n):
    return check/target(m)/f'{n:03d}.rgb'
def render(m,start,stop):
    raw(m,0).parent.mkdir(exist_ok=True,parents=True)
    for n in range(start,stop):
        starttime=time.monotonic()
        f=raw(m,n)
        if f.exists():continue
        im=frame(n,m)
        tmp=f.with_suffix('.temp')
        np.clip(im*257+.5,0,65535).astype('<u2').tofile(tmp)
        tmp.replace(f)
        if n%5==0: print(f,n,time.monotonic()-starttime,flush=True)
def encode(m,rate):
    name=target(m)
    W,H=geometry(0,m)[:2]
    dest=Path('film')/name
    for n,tag in [(0,'start'),(N-1,'ende')]:
        img=np.fromfile(raw(m,n),'<u2').reshape(H,W,3)
        Image.fromarray(np.rint(img/257).astype('uint8')).save(f'{dest}-{tag}.jpg',quality=90,subsampling=0)
    # RGB48 -> planare 16-Bit-Kanäle -> 709 mit Fehlerdiffusion bei der 8-Bit-Wandlung
    cmd=f'ffmpeg -y -v error -f rawvideo -video_size {W}x{H} -pixel_format rgb48le -framerate {FPS} -i - -an -filter_threads 3 -vf format=gbrp16le,zscale=matrix=709:range=limited:dither=error_diffusion,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -profile:v high -preset slow -threads 4 -b:v {rate}k -x264-params aq-mode=3:aq-strength=0.84:deblock=-1,-1:keyint=180:scenecut=0 -passlogfile {check/name}/pass'.split()
    for p in (1,2):
        args=cmd+['-pass',str(p)]+(['-f','null','-'] if p==1 else ['-movflags','+faststart',f'{dest}.mp4'])
        with subprocess.Popen(args,stdin=subprocess.PIPE) as proc:
            for n in range(N):
                data=raw(m,n).read_bytes()
                assert len(data)==W*H*6
                proc.stdin.write(data)
            proc.stdin.close()
            assert proc.wait()==0
    assert dest.with_suffix('.mp4').stat().st_size < 4000000
if __name__=='__main__':
    m=sys.argv[1]=='mobil'
    if sys.argv[2]=='encode':encode(m,int(sys.argv[3]))
    else:render(m,int(sys.argv[2]),int(sys.argv[3]))
