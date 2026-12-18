# rtds.py in.mp4 out_video.mp4 smooth_amt [ss tt]
# optional skin smoothing (as rtv.py) + de-shine on Brian's face only (identified by his yellow lenses)
import sys; sys.path.insert(0,'/tmp/retouch')
import cv2, numpy as np, subprocess, time
from deshine2 import faces
import skin4
skin4.EVEN_SIG=24; skin4.GLINT=0.6
inp, outp, amt = sys.argv[1], sys.argv[2], float(sys.argv[3])
seek = ['-ss',sys.argv[4],'-t',sys.argv[5]] if len(sys.argv)>5 else []
W,H = [int(v) for v in subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',inp]).decode().strip().split(',')]
fps = subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=r_frame_rate','-of','csv=p=0',inp]).decode().strip()
vertical = H > W
def mask_small(sm):
    ycc = cv2.cvtColor(sm, cv2.COLOR_BGR2YCrCb)
    q = cv2.resize(ycc, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
    m = cv2.inRange(q, (70,138,88), (245,168,125))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3,3),np.uint8))
    return cv2.GaussianBlur(m, (0,0), 3)
def is_brian(img, b):
    x,y,w,h = [int(v) for v in b]
    x0,y0 = max(0,x), max(0,y+int(h*0.15)); x1,y1 = min(img.shape[1],x+w), min(img.shape[0],y+int(h*0.55))
    if x1<=x0 or y1<=y0: return False
    p = cv2.cvtColor(cv2.resize(img[y0:y1,x0:x1],(64,32)), cv2.COLOR_BGR2YCrCb)
    return ((p[...,2]<95)&(p[...,0]>90)).mean() > 0.06     # yellow lenses
dec = subprocess.Popen(['ffmpeg','-v','error']+seek+['-i',inp,'-f','rawvideo','-pix_fmt','bgr24','-'], stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',fps,'-i','-','-c:v','libx264','-preset','medium' if vertical else 'fast','-crf','16' if vertical else '17','-pix_fmt','yuv420p','-movflags','+faststart',outp], stdin=subprocess.PIPE)
n=0; t0=time.time(); k=int(amt*256); box=None; miss=0; st={}
while True:
    buf = dec.stdout.read(W*H*3)
    if len(buf) < W*H*3: break
    img = np.frombuffer(buf, np.uint8).reshape(H,W,3)
    if amt>0:
        sm = cv2.resize(img, (W//2,H//2), interpolation=cv2.INTER_AREA)
        bl = cv2.bilateralFilter(sm, 0, 22, 3.5)
        delta = bl.astype(np.int16) - sm.astype(np.int16)
        m = cv2.resize(mask_small(sm), (W//2,H//2), interpolation=cv2.INTER_LINEAR).astype(np.int16)
        delta = (delta * ((m*k)>>8)[:,:,None]) >> 8
        img = np.clip(img.astype(np.float32) + cv2.resize(delta.astype(np.float32),(W,H)), 0, 255).astype(np.uint8)
    if n % 2 == 0:
        fb = [b for b in faces(img) if is_brian(img,b)]
        if fb:
            nb = np.array(max(fb, key=lambda b:b[2]),np.float32)
            box = nb if box is None or np.abs(nb-box).max() > nb[2]*0.5 else 0.7*box+0.3*nb   # smooth, but follow layout jumps
            miss = 0
        else:
            miss += 1
            if miss > 12: box = None
    if box is not None:
        img = skin4.retouch(img, [tuple(box)], st=st, hf_keep=0.72, even=0.85, shine=0.85, kp=58)
    enc.stdin.write(np.ascontiguousarray(img).tobytes()); n+=1
enc.stdin.close(); enc.wait(); dec.wait()
print(n,'frames',round(time.time()-t0,1),'s')
