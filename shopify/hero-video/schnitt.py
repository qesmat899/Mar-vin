"""Aus jedem zweiten gerenderten Bild den fertigen Film machen: Zwischenbilder per optischem Fluss, dann MP4 (H.264, ohne Ton).
Aufruf: python schnitt.py <Bilder-Präfix> <Ziel.mp4> <Breite>x<Höhe>"""
import os, subprocess, sys
import cv2, numpy as np
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)

def mitte(a, b, t=.5):
    g = lambda x: cv2.cvtColor(np.clip(np.sqrt(x.astype(np.float32) / 255) * 255, 0, 255).astype('uint8'), cv2.COLOR_BGR2GRAY)
    A, B = g(a), g(b)
    f, r = (cv2.GaussianBlur(q, (0, 0), 4) for q in (dis.calc(A, B, None), dis.calc(B, A, None)))
    h, w = A.shape
    X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    zieh = lambda bild, q, s: cv2.remap(bild, X - s * q[..., 0], Y - s * q[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    return np.clip((1 - t) * zieh(a, f, t) + t * zieh(b, r, 1 - t), 0, 255).astype('uint8')

if __name__ == '__main__':
    praefix, ziel, groesse = sys.argv[1:4]
    W, H = map(int, groesse.split('x')); N = int(sys.argv[4]) if len(sys.argv) > 4 else 144
    lies = lambda i: cv2.imread(f'{praefix}_{i:04d}.png') if os.path.exists(f'{praefix}_{i:04d}.png') else None
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', groesse, '-r', '24', '-i', '-',
        '-vf', 'unsharp=5:5:0.35:3:3:0,noise=alls=3:allf=t', '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', '20', '-profile:v', 'high',
        '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-movflags', '+faststart', ziel], stdin=subprocess.PIPE)
    for i in range(N):
        b = lies(i)
        if b is None: b = mitte(lies(i - 1), lies(i + 1))
        p.stdin.write(cv2.resize(b, (W, H), interpolation=cv2.INTER_LANCZOS4).tobytes())
    p.stdin.close(); sys.exit(p.wait())
