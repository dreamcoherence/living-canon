import sys, io, cairosvg
from PIL import Image, ImageDraw, ImageFont
fr_in, title, out = sys.argv[1], sys.argv[2], sys.argv[3]
W,H=1920,1080; NIGHT=(10,14,26); MOON=(240,239,232); SOFT=(216,185,120)
im=Image.open(fr_in).convert('RGB').resize((W,H))
grad=Image.new('L',(W,H),0); g=ImageDraw.Draw(grad)
f0,f1=560,800
for y in range(f0,H):
    a=235 if y>=f1 else int(235*((y-f0)/(f1-f0))**1.5); g.line([(0,y),(W,y)],fill=a)
im=Image.composite(Image.new('RGB',(W,H),NIGHT),im,grad); d=ImageDraw.Draw(im)
fs=124
while True:
    fr=ImageFont.truetype('/tmp/dcfonts/Fraunces-Italic%5BSOFT,WONK,opsz,wght%5D.ttf',fs)
    try: fr.set_variation_by_axes([0,0,72,400])
    except Exception: pass
    if d.textlength(title,font=fr)<=1660: break
    fs-=4
try: fr.set_variation_by_axes([0,0,72,400])
except Exception: pass
inter=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf',30)
def tracked(text,y,font,fill,track=6):
    ws=[d.textlength(c,font=font) for c in text]; tw=sum(ws)+track*(len(text)-1); x=(W-tw)/2
    for c,wd in zip(text,ws): d.text((x,y),c,font=font,fill=fill); x+=wd+track
tracked('DREAM COHERENCE CONVERSATIONS · 01',790,inter,SOFT)
tw=d.textlength(title,font=fr); d.text(((W-tw)/2,850),title,font=fr,fill=MOON)
im.resize((1280,720),Image.LANCZOS).save(out,quality=95)
