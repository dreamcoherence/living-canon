# cover2.py frame.png "Title" out.jpg  -- 1080x1920 vertical cover, Visual Canon
import sys, cairosvg, io
from PIL import Image, ImageDraw, ImageFont
frame, title, out = sys.argv[1], sys.argv[2], sys.argv[3]
OFF = int(sys.argv[4]) if len(sys.argv)>4 else 0
W,H = 1080,1920
NIGHT=(10,14,26); MOON=(240,239,232); SOFT=(216,185,120)
src = Image.open(frame).convert('RGB').resize((W,H))
canvas = Image.new('RGB',(W,H),NIGHT)
PH=1330
canvas.paste(src.crop((0,OFF,W,PH+OFF)),(0,0))
grad = Image.new('L',(W,H),0); g=ImageDraw.Draw(grad)
f0,f1 = 1170, PH
for y in range(f0,H):
    a = 255 if y>=f1 else int(255*((y-f0)/(f1-f0))**1.5)
    g.line([(0,y),(W,y)],fill=a)
canvas = Image.composite(Image.new('RGB',(W,H),NIGHT),canvas,grad)
d = ImageDraw.Draw(canvas)
fr = ImageFont.truetype('/tmp/dcfonts/Fraunces-Italic%5BSOFT,WONK,opsz,wght%5D.ttf', 96)
try: fr.set_variation_by_axes([0,0,72,380])
except Exception: pass
inter = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf', 25)
MK=120
png = cairosvg.svg2png(url='/tmp/brand2/mark_t.svg', output_width=MK, output_height=MK)
mk = Image.open(io.BytesIO(png)).convert('RGBA')
lines=[]; cur=''
if '|' in title:
    lines=[x.strip() for x in title.split('|')]; words=[]
else:
    words=title.split()
for w in words:
    t=(cur+' '+w).strip()
    if d.textlength(t,font=fr)>880 and cur: lines.append(cur); cur=w
    else: cur=t
if words: lines.append(cur)
if words and len(lines)>1 and len(lines[-1].split())==1:
    a=lines[-2].split(); lines[-1]=a[-1]+' '+lines[-1]; lines[-2]=' '.join(a[:-1])
lh=112
block_h = 25+44+lh*len(lines)
# keep the whole block inside the 3:4 grid crop (y 240..1680)
top = 1330 + max(0,(1670-1330-block_h)//2)
def tracked(text,y,font,fill,track=6):
    widths=[d.textlength(c,font=font) for c in text]; tw=sum(widths)+track*(len(text)-1)
    x=(W-tw)/2
    for c,wd in zip(text,widths): d.text((x,y),c,font=font,fill=fill); x+=wd+track
tracked('DREAM COHERENCE CONVERSATIONS', top, inter, SOFT)
y = top+25+44
for ln in lines:
    tw=d.textlength(ln,font=fr); d.text(((W-tw)/2,y),ln,font=fr,fill=MOON); y+=lh
print(out, 'block', top, y)
canvas.save(out, quality=94)
