# hook.py "Hook text" out.png [--two]
# Renders a clip hook as a transparent PNG at 3.49x scale (Fraunces Italic,
# white, soft Night halo). Burn it with hookburn.py at y 330 (one line) or
# y 300 (two lines), scale 0.2867. One line is the default: it is used
# whenever it fits inside 1000 px of the 1080 frame. --two splits the text
# into the most balanced pair of lines.
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
text, out = sys.argv[1], sys.argv[2]
two = '--two' in sys.argv
f = ImageFont.truetype('/tmp/dcfonts/Fraunces-Italic%5BSOFT,WONK,opsz,wght%5D.ttf', 345)
f.set_variation_by_axes([100, 0, 72, 600])
W = 3500
d0 = ImageDraw.Draw(Image.new('RGBA', (1, 1)))
tw = lambda t: d0.textlength(t, font=f)
words = text.split()
if not two:
    lines = [text]
    if tw(text) * 0.2867 > 1000:
        print('warning: one line is wider than 1000 px at burn scale; use --two', file=sys.stderr)
else:
    best = None
    for i in range(1, len(words)):
        a, b = ' '.join(words[:i]), ' '.join(words[i:])
        m = max(tw(a), tw(b))
        if len(words[i:]) > 1 and (best is None or m < best[0]):
            best = (m, [a, b])
    lines = best[1]
lh = 390
H = lh * len(lines) + 120
def mask(stroke):
    m = Image.new('L', (W, H), 0)
    dm = ImageDraw.Draw(m)
    for i, l in enumerate(lines):
        x = (W - dm.textlength(l, font=f)) / 2
        dm.text((x, 50 + i * lh), l, font=f, fill=255, stroke_width=stroke, stroke_fill=255)
    return m
night = (10, 14, 26)
wide = mask(6).filter(ImageFilter.GaussianBlur(28)).point(lambda v: int(v * 0.9))
tight = mask(11).filter(ImageFilter.GaussianBlur(5))
img = Image.new('RGBA', (W, H), night + (0,))
for a in (wide, tight):
    L = Image.new('RGBA', (W, H), night + (0,))
    L.putalpha(a)
    img = Image.alpha_composite(img, L)
t = Image.new('RGBA', (W, H), (255, 255, 255, 0))
t.putalpha(mask(0))
img = Image.alpha_composite(img, t)
img.save(out)
print(img.size, lines)
