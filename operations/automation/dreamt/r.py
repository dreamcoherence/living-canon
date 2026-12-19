from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
F='/tmp/fonts/'; W,H=1080,1350
INK=(0x1a,0x17,0x14); PAPER=(0xF4,0xEE,0xE2); NIGHT=(0x0E,0x0D,0x0C); MUTED=(0x7a,0x6e,0x60)
def gar(sz,it=False,w=420):
    f=ImageFont.truetype(F+('EBGaramond-Italic%5Bwght%5D.ttf' if it else 'EBGaramond%5Bwght%5D.ttf'),sz); f.set_variation_by_axes([w]); return f
LAB=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf',20)
def paper():
    rng=np.random.default_rng(7); n=rng.normal(0,1,(H//4,W//4)).astype(np.float32)
    n=np.asarray(Image.fromarray(n).resize((W,H),Image.BICUBIC)); g=rng.normal(0,2.2,(H,W))
    a=np.array(PAPER,np.float32)[None,None,:]+(n*2.5+g)[...,None]
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
def wrap(d,text,f,maxw):
    out=[]
    for para in text.split('\n'):
        words=para.split(' '); line=''
        for w_ in words:
            t=(line+' '+w_).strip()
            if d.textlength(t,font=f)<=maxw: line=t
            else: out.append(line); line=w_
        out.append(line)
    return out
def label(d,t,y,fill,center=True):
    tr=4; w=sum(d.textlength(c,font=LAB)+tr for c in t)-tr; x=W/2-w/2
    for c in t: d.text((x,y),c,font=LAB,fill=fill); x+=d.textlength(c,font=LAB)+tr
def artifact(src,out,cap=None,ground=NIGHT,capfill=(200,190,175)):
    im=Image.new('RGB',(W,H),ground); a=Image.open(src).convert('RGB')
    mw,mh=W-160,H-260; s=min(mw/a.size[0],mh/a.size[1]); a=a.resize((int(a.size[0]*s),int(a.size[1]*s)),Image.LANCZOS)
    x=(W-a.size[0])//2; y=(H-a.size[1])//2-30; im.paste(a,(x,y)); d=ImageDraw.Draw(im)
    if cap:
        f=gar(30,True); 
        for i,l in enumerate(cap.split('\n')):
            w=d.textlength(l,font=f); d.text((W/2-w/2,y+a.size[1]+34+i*40),l,font=f,fill=capfill)
    im.save(out,quality=93)
def page(blocks,out,src_line=None,top=None):
    im=paper(); d=ImageDraw.Draw(im); y=top or 200; L=130; maxw=W-2*L
    for t,kind in blocks:
        f={'body':gar(44),'it':gar(44,True),'head':gar(34,False,500),'small':gar(32,True)}[kind]
        lh=int(f.size*1.45)
        for l in wrap(d,t,f,maxw): d.text((L,y),l,font=f,fill=INK if kind!='small' else MUTED); y+=lh
        y+=int(f.size*0.8)
    if src_line:
        f=gar(28,True); w=d.textlength(src_line,font=f); d.text((W-L-w,H-150),src_line,font=f,fill=MUTED)
    im.save(out,quality=93)
