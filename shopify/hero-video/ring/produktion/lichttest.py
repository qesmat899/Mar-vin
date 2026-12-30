from ring import *
proc=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pixel_format rgb24 -video_size 960x540 -framerate 24 -i - -an -pix_fmt yuv420p -c:v libx264 -preset fast -crf 13 -movflags +faststart pruefen/ring/lichttest.mp4'.split(),stdin=subprocess.PIPE)
for n in range(24,72):
    pix=frame(n,False,.5)
    proc.stdin.write(np.clip(np.rint(pix),0,255).astype('uint8').tobytes())
proc.stdin.close()
assert proc.wait()==0
