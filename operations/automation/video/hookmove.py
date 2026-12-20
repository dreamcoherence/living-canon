# hookmove.py hook.png final.mp4 clean.mp4 out.mp4
# Repair for a clip whose hook was burned too high (episode 1, 2026-12-20).
# final.mp4 = the published final with the old hook; clean.mp4 = the same edit
# exported from a Riverside clone with the hook overlay deleted (same cuts,
# same frame count). For each frame in the first 20 s where the top band
# differs (mean abs diff of rows 40-300 > 6, i.e. the old hook is showing),
# rows 0-348 are replaced from the clean plate (feathered over 318-348) and
# the new hook is drawn at y TOP (env, default 330; 300 for two lines).
# Audio is copied from the final. Check with cropcheck.py before upload.
import sys, os, subprocess
import cv2, numpy as np
from PIL import Image
hookpng, fin, cln, out = sys.argv[1:5]
TOP = int(os.environ.get('TOP', '330'))
SCALE = 0.2867
R0, R1 = 318, 348
h = Image.open(hookpng)
h = h.resize((round(h.width * SCALE), round(h.height * SCALE)), Image.LANCZOS)
ha = np.asarray(h).astype(np.float32)
hx = (1080 - h.width) // 2
a = ha[..., 3:4] / 255.0
hrgb = ha[..., :3][..., ::-1]
cf, cc = cv2.VideoCapture(fin), cv2.VideoCapture(cln)
fps = cf.get(cv2.CAP_PROP_FPS)
w = np.ones((R1, 1, 1), np.float32)
w[R0:R1, 0, 0] = np.linspace(1, 0, R1 - R0)
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24',
                      '-s', '1080x1920', '-r', str(fps), '-i', '-', '-i', fin,
                      '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium',
                      '-crf', '17', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
                      '-c:a', 'copy', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
i, last, shown = 0, -1, 0
while True:
    ok, f = cf.read()
    if not ok:
        break
    ok2, c = cc.read()
    if ok2 and i < fps * 20:
        d = np.abs(f[40:300].astype(np.int16) - c[40:300].astype(np.int16)).mean()
        if d > 6:
            last = i
            f[:R1] = (c[:R1] * w + f[:R1] * (1 - w)).astype(np.uint8)
    if last == i:
        reg = f[TOP:TOP + h.height, hx:hx + h.width].astype(np.float32)
        f[TOP:TOP + h.height, hx:hx + h.width] = (hrgb * a + reg * (1 - a)).astype(np.uint8)
        shown += 1
    p.stdin.write(f.tobytes())
    i += 1
p.stdin.close()
p.wait()
print('frames', i, 'hook frames', shown)
