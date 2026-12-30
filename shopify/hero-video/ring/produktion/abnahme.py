from film import *
import json, csv
def high(im):
    x=cv.cvtColor(im.astype('f'),cv.COLOR_RGB2GRAY)
    return blur(x,.82)-blur(x,3.4)
def sim(a,b):
    return np.sum(a*b)/sqrt(np.sum(a*a)*np.sum(b*b))
areas=[(174,467,478,548),(249,555,402,678),(174,686,477,727)]
def quality(im,m,n):
    W,H,cx,by,h,_,_=geometry(n,m)
    y,x=np.indices((290,330),dtype='f')
    patch=sample(im,cx+(x+159-324)*h/909,by+(y+450-952)*h/909)
    label=high(patch)
    ref=high(photo[450:740,159:489])
    metrics=[]
    for x1,y1,x2,y2 in areas:
        rect=np.s_[y1-450:y2-450,x1-159:x2-159]
        metrics.append(sim(label[rect],ref[rect]))
    return metrics,patch
def analyze(m):
    file=Path('film')/(target(m)+'.mp4')
    hdr=json.loads(subprocess.check_output(['ffprobe','-loglevel','error','-print_format','json','-show_streams','-show_format',file]))
    assert len(hdr['streams'])==1
    s=hdr['streams'][0]
    W,H=geometry(0,m)[:2]
    assert (s['width'],s['height'])==(W,H)
    assert int(s['nb_frames'])==N and s['r_frame_rate']=='24/1' and float(s['duration'])==N/FPS
    assert s['profile']=='High' and s['pix_fmt']=='yuv420p' and s['codec_name']=='h264'
    b=file.read_bytes()
    assert len(b)<4000000 and 0<b.find(b'moov')<b.find(b'mdat')
    for tag in ('start','ende'):
        jpg=Image.open(file.with_name(file.stem+'-'+tag+'.jpg'))
        assert jpg.size==(W,H) and jpg.format=='JPEG'
    print(s['codec_name'],s['profile'],s['pix_fmt'],s['r_frame_rate'],s['duration'],s['nb_frames'],W,H,len(b))
    dec=subprocess.Popen(['ffmpeg','-v','error','-i',file,'-filter_threads','2','-vf','scale=in_color_matrix=bt709:in_range=tv,format=rgb24','-f','rawvideo','-'], stdout=subprocess.PIPE)
    rows=[]; previews=[]; track=[]; prev=None
    for n in range(N):
        im=np.frombuffer(dec.stdout.read(W*H*3),np.uint8).reshape(H,W,3)
        stats,patch=quality(im,m,n)
        _,_,cx,by,h,_,_=geometry(n,m)
        if n in [0,26,37,41,46,50,54,60,72,96,126,161]:
            previews.append(im[int(by-h*.547):int(by-h*.547)+238,int(cx)-146:int(cx)+146])
        if n in [0,38,47,54,90,161]:
            save(str(check/f'{file.stem}-{n}.png'),im[:int(by+50),int(cx)-330:int(cx)+330])
        if n in [0,N-1]:
            tag='start' if n==0 else 'ende'
            jpg=read(str(file.with_name(file.stem+'-'+tag+'.jpg')))
            print('JPEG',tag,'MAE',np.mean(abs(im-jpg)))
        track.append(cv.resize(patch,(140,123),interpolation=cv.INTER_AREA))
        gray=im[:,:,1]
        diff=cv.absdiff(prev,gray).mean() if prev is not None else 0
        prev=gray.copy()
        metrics=[]
        for l,t,r,bot in [(-.096,-.95,.096,-.76),(-.15,-.63,.15,-.21),(-.246,-.105,.246,-.01),(.33,-.064,.55,.072)]:
            metrics.append(gray[int(by+t*h):int(by+bot*h),int(cx+l*h):int(cx+r*h)].mean())
        rows.append([n,n/24,*stats,diff,*metrics])
    assert dec.stdout.read()==b'' and dec.wait()==0
    with open(check/(file.stem+'.csv'),'w') as f:
        report=csv.writer(f)
        report.writerow(['frame','seconds','azizam','emblem','fragrances','abs-diff','cap','liquid','foot','water'])
        report.writerows(rows)
    d=np.array(rows)
    print('min corr',d[:,2:5].min(0),'frames',d[:,2:5].argmin(0),'mean',d[:,2:5].mean(0))
    print('max delta label',abs(np.diff(d[:,2:5],axis=0)).max(0))
    print('diff',d[1:,5].min(),d[1:,5].max(),'final 10',d[-10:,5])
    print('peak times',d[:,6:].argmax(0)/24,'intensity start peak end',d[0,6:],d[:,6:].max(0),d[-1,6:])
    save(str(check/(file.stem+'-praegung.png')),np.stack(previews).reshape(4,3,238,292,3).transpose(0,2,1,3,4).reshape(952,876,3))
    save(str(check/(file.stem+'-folge.png')),np.stack(track).reshape(18,9,123,140,3).transpose(0,2,1,3,4).reshape(2214,1260,3))
if __name__=='__main__':
    for mode in sys.argv[1:]:analyze(mode=='mobil')
