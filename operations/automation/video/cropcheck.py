# cropcheck.py clip.mp4 sheet.png
# Contact sheet for the hook-placement check: the full 9:16 frame at 2 s, the
# Instagram 4:5 feed crop (y 285-1635), the 3:4 profile-grid crop
# (y 240-1680), and the full frame at 5.5 s. The hook must read whole in the
# two crops and touch no face in any panel.
import sys, subprocess, tempfile, os
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
tmp = tempfile.mkdtemp()
ims = []
for t in ['2', '5.5']:
    pth = os.path.join(tmp, f's{t}.png')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', t, '-i', src, '-frames:v', '1', pth], check=True)
    ims.append(Image.open(pth))
a = ims[0]
W = 360
sc = lambda im: im.resize((W, int(im.height * W / im.width)))
parts = [sc(a), sc(a.crop((0, 285, 1080, 1635))), sc(a.crop((0, 240, 1080, 1680))), sc(ims[1])]
H = max(p.height for p in parts)
o = Image.new('RGB', (W * 4 + 30, H), 'white')
for i, p in enumerate(parts):
    o.paste(p, (i * (W + 10), 0))
o.save(out)
