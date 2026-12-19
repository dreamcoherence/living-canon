import os, sys
exec(open('/tmp/dreamt/r.py').read())
from PIL import ImageOps
VERT = len(sys.argv)>1 and sys.argv[1]=='v'
if VERT: W,H=1080,1920
O='/tmp/dreamt/out5/' if VERT else '/tmp/dreamt/out4/'
os.makedirs(O,exist_ok=True)
S='/tmp/dreamt/src/'
INTER='/usr/share/fonts/opentype/inter/Inter-Medium.otf'
K=1.3 if VERT else 1.0
def tc(d,t,y,f,fill,tr):
    w=sum(d.textlength(c,font=f)+tr for c in t)-tr; x=W/2-w/2
    for c in t: d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+tr
def nowidow(d,t,f,mw):
    m=mw; ls=wrap(d,t,f,m)
    while len(ls)>1 and len(ls[-1].split())<2 and m>mw*0.7: m-=20; ls=wrap(d,t,f,m)
    return ls
DUO=['page.jpg','richards.jpg','linklater','gandhi','edison']
def load(img,mw,mh):
    a=Image.open(img).convert('RGB')
    if any(k in img for k in DUO):
        a=ImageOps.colorize(ImageOps.autocontrast(a.convert('L'),cutoff=0.5),black=(0x1e,0x1a,0x16),white=(0xF2,0xEA,0xDC),mid=(0x8a,0x7c,0x6a))
    s=min(mw/a.size[0],mh/a.size[1]); return a.resize((int(a.size[0]*s),int(a.size[1]*s)),Image.LANCZOS)
def put(im,a,x,y,mult):
    if mult:
        reg=im.crop((x,y,x+a.size[0],y+a.size[1])); g=a.convert('L')
        a=Image.composite(Image.new('RGB',a.size,INK),reg,Image.eval(g,lambda v:255-v))
    im.paste(a,(x,y))
def text_block(d,y,lines,f,fill,lh):
    for l in lines: w=d.textlength(l,font=f); d.text((W/2-w/2,y),l,font=f,fill=fill); y+=lh
    return y
def entry(out,part,head,body,quote,who,img,imh):
    im=paper(); d=ImageDraw.Draw(im); mw=W-2*int(80)
    fh=gar(int(54*K),False,520); fb=gar(int(37*K)); fq=gar(int(35*K),True); fn=gar(int(27*K))
    hl=nowidow(d,head,fh,mw); bl=[] if VERT else nowidow(d,body,fb,mw); ql=[] if VERT else nowidow(d,quote,fq,mw-60)
    if VERT: fn=gar(int(30*K))
    a=load(S+img,W-160,int(imh*1.2*K)); mult=img.endswith('.png') or 'babfront' in img
    hlh=int(fh.size*1.22); blh=int(fb.size*1.45); qlh=int(fq.size*1.4)
    tot=len(hl)*hlh+40+a.size[1]+44+len(bl)*blh+30+len(ql)*qlh+16+fn.size
    if VERT: a=load(S+img,W-120,int(imh*2.1)); tot=len(hl)*hlh+40+a.size[1]+44+fn.size
    top=170 if not VERT else 300
    y=max(top,(H-tot)//2+(20 if not VERT else -60))
    tc(d,part,y-int(70*K),ImageFont.truetype(INTER,int(19*K)),MUTED,5)
    y=text_block(d,y,hl,fh,INK,hlh)+40
    put(im,a,(W-a.size[0])//2,y,mult); y+=a.size[1]+44
    y=text_block(d,y,bl,fb,INK,blh)+30
    y=text_block(d,y,ql,fq,(0x4a,0x42,0x3a),qlh)+16
    w=d.textlength(who,font=fn); d.text((W/2-w/2,y),who,font=fn,fill=MUTED)
    im.save(O+out,quality=93)
def centered(out,lines,label=None,sig=True,img=None):
    im=paper(); d=ImageDraw.Draw(im)
    blocks=[]
    tot=0
    for t,f,fill,gap in lines:
        ls=nowidow(d,t,f,W-2*130) if t else []
        blocks.append((ls,f,fill,gap)); tot+=len(ls)*int(f.size*1.35)+gap
    a=None
    if img: a=load(S+img,W-(100 if VERT else 200),int(400*K)); tot+=a.size[1]+60
    y=(H-tot)//2-(40 if not VERT else 80)
    if a: put(im,a,(W-a.size[0])//2,y,False); y+=a.size[1]+60
    for ls,f,fill,gap in blocks:
        y=text_block(d,y,ls,f,fill,int(f.size*1.35))+gap
    if label: tc(d,label,y+10,ImageFont.truetype(INTER,int(19*K)),MUTED,5)
    if sig: tc(d,'DREAM COHERENCE',H-(200 if not VERT else 360),LAB,MUTED,5)
    im.save(O+out,quality=93)

# 1 cover
im=paper(); d=ImageDraw.Draw(im)
a=load(S+'durer_top.jpg',W-(100 if VERT else 160),2000)
tot=int(110*K)+60+a.size[1]+70+int(56*K)*2
y=(H-tot)//2-(30 if not VERT else 120)
tc(d,'DREAMT',y,gar(int(110*K),False,430),INK,int(24*K)); y+=int(110*K)+80
put(im,a,(W-a.size[0])//2,y,False); y+=a.size[1]+70
f=gar(int(54*K),True)
for l in ['How dreams shape the world']:
    w=d.textlength(l,font=f); d.text((W/2-w/2,y),l,font=f,fill=INK); y+=int(f.size*1.4)
tc(d,'TWELVE TRUE STORIES',y+20,ImageFont.truetype(INTER,int(20*K)),MUTED,6)
tc(d,'DREAM COHERENCE',H-(150 if not VERT else 360),LAB,MUTED,5)
im.save(O+'D01.jpg',quality=93)

# 2 intro
centered('D02.jpg',[
 ("Every night the mind builds a whole world out of nothing.",gar(int(50*K),False,460),INK,44),
 ("Now and then, something from that world comes back with the dreamer: a story, a song, a machine, a movement, a kingdom.",gar(int(42*K)),INK,0)])

def context(out):
    im=paper(); d=ImageDraw.Draw(im); mw=W-2*120
    fi=gar(int(40*K)); fl=ImageFont.truetype(INTER,int(20*K)); fp=gar(int(36*K),True)
    intro=nowidow(d,"Here are twelve of them, from ancient Egypt to a Paris sleep lab, told from the record and in the dreamers\u2019 own words. They fall into three kinds:",fi,mw)
    parts=[('BY CHANCE','Dreams that arrived uninvited.'),('ON PURPOSE','People who learned to ask the night for an answer.'),('AWAKE','People who became aware inside the dream itself.')]
    lh=int(fi.size*1.42); tot=len(intro)*lh+60
    pl=[(lab,nowidow(d,t,fp,mw)) for lab,t in parts]
    for lab,ls in pl: tot+=int(fl.size*1.2)+18+len(ls)*int(fp.size*1.35)+46
    y=(H-tot)//2-(30 if not VERT else 80)
    y=text_block(d,y,intro,fi,INK,lh)+60
    for lab,ls in pl:
        tc(d,lab,y,fl,MUTED,6); y+=int(fl.size*1.2)+18
        y=text_block(d,y,ls,fp,INK,int(fp.size*1.35))+46
    tc(d,'DREAM COHERENCE',H-(150 if not VERT else 360),LAB,MUTED,5)
    im.save(O+out,quality=93)
context('D03.jpg')

E=[
('BY CHANCE','Google began as a dream.',
 "Stanford, 1996. Larry Page, a 23-year-old graduate student, woke in the night with an idea: download the whole web and keep only the links. Those links became the core of Google.",
 "\u201cI grabbed a pen and started writing!\u201d",'Larry Page','page.jpg',380),
('BY CHANCE','Frankenstein began as a waking dream.',
 "June 1816, Lake Geneva. Lord Byron dared his guests to write a ghost story. Mary Shelley, eighteen, lay awake in the dark and saw a scientist kneeling beside the creature he had made. She began writing the next day.",
 "\u201cI saw the pale student of unhallowed arts kneeling beside the thing he had put together.\u201d",'Mary Shelley','frontis.jpg',400),
('BY CHANCE','\u201cSatisfaction\u201d began as a dream.',
 "May 1965, a hotel room in Clearwater, Florida. Keith Richards woke in the night, played a riff into a cassette recorder and fell back asleep. In the morning the tape held the opening of \u201cSatisfaction,\u201d then forty minutes of snoring.",
 "\u201cI actually dreamt the damned thing.\u201d",'Keith Richards','richards.jpg',400),
('BY CHANCE','A painting began as a nightmare.',
 "Nuremberg, 1525. One night Albrecht D\u00fcrer dreamt that great waters were falling from the sky. He woke shaking, painted what he had seen, and wrote the dream down beneath it in his own hand.",
 "\u201cI was so frightened when I awoke that my whole body trembled.\u201d",'Albrecht D\u00fcrer','durer.jpg',400),
('BY CHANCE','A calculating machine began half asleep.',
 "Cambridge, around 1812. A friend found Charles Babbage dozing over a book of logarithm tables and asked what he was dreaming about. His answer: the tables could be calculated by a machine. He spent his life designing it.",
 "\u201cI am thinking that all these Tables \u2026 might be calculated by machinery.\u201d",'Charles Babbage','babfront.jpg',400),
('BY CHANCE','A pharaoh\u2019s reign began with a dream.',
 "Giza, around 1401 BC. A young prince fell asleep in the shadow of the Sphinx, buried to its neck in sand. In his dream it promised him the throne if he cleared it away. He became Thutmose IV and set the dream in stone between its paws.",
 "\u201cLook upon me, contemplate me, O my son.\u201d",'The Sphinx, on the Dream Stele','sphinx_sand.jpg',380),
('ON PURPOSE','A novelist learned to sleep on her scenes.',
 "Yorkshire, the 1840s and 50s. When a scene in Charlotte Bront\u00eb\u2019s novels would not come, she held it in mind night after night as she fell asleep. Often she woke with it clear, as if she had lived it, and wrote it down. Her friend Elizabeth Gaskell recorded the habit.",
 "\u201cShe wakened up in the morning with all clear before her.\u201d",'Elizabeth Gaskell, on Charlotte Bront\u00eb','villette.jpg',380),
('ON PURPOSE','Jekyll and Hyde came from a dream he went looking for.',
 "Bournemouth, 1885. Robert Louis Stevenson had spent two days hunting for a story about a man\u2019s double nature. On the second night he dreamt the key scenes, including the transformation, and wrote the first draft in a matter of days.",
 "\u201cOn the second night I dreamed the scene at the window.\u201d",'Robert Louis Stevenson','jekyll.jpg',380),
('ON PURPOSE','A nation\u2019s protest came at the edge of sleep.',
 "Madras, March 1919. A new British law allowed imprisonment without trial in India. Gandhi lay between sleep and waking, searching for a response, when it came: the whole country should stop work for a day. The hartal of April 1919 moved millions.",
 "\u201cThe idea came to me last night in a dream.\u201d",'Mohandas Gandhi','gandhi.jpg',380),
('ON PURPOSE','Scientists measured the edge of sleep.',
 "Paris, 2021. 103 people were set a number puzzle with a hidden shortcut, then rested holding a bottle, Edison\u2019s old trick for waking as sleep begins. Those who drifted into the first stage of sleep were nearly three times as likely to find the shortcut.",
 "\u201cSleep onset is a creative sweet spot.\u201d",'Lacaux and colleagues, Science Advances','edison_crop.jpg',360),
('AWAKE','A dreamer sent a message from inside the dream.',
 "12 April 1975, Hull University. A sleeper named Alan Worsley had agreed to move his eyes left and right if he realised he was dreaming. At 8:07 that morning, the zig-zags appeared on the chart. Keith Hearne was watching.",
 "\u201cIt was like getting SETI signals from another solar system.\u201d",'Keith Hearne','rem_crop.png',230),
('AWAKE','A film was made from lucid dreams.',
 "Years before the film, Richard Linklater had a lucid dream that seemed to last for weeks, waking again and again into another dream. He built Waking Life from it: a man who cannot tell if he is awake.",
 "\u201cTo me, it was about becoming aware in your dreams.\u201d",'Richard Linklater','linklater_crop.jpg',380),
]
for i,e in enumerate(E): entry('D%02d.jpg'%(i+4),*e)

# closing (founder's questions, lightly shaped)
centered('D16.jpg',[
 ("How have dreams shaped your life?",gar(int(56*K),True),INK,56),
 ("And how are you learning to bring their power into your waking world?",gar(int(44*K),True),INK,0)])
centered('D17.jpg',[("Live the dream awake.",gar(int(72*K),False,430),INK,0)])

if not VERT:
    names=sorted(x for x in os.listdir(O) if x.startswith('D'))
    ims=[Image.open(O+n).resize((324,405)) for n in names]
    cols=6; rows=(len(ims)+cols-1)//cols; s=Image.new('RGB',(cols*334+10,rows*415+10),(40,40,40))
    for i,m in enumerate(ims): s.paste(m,(10+(i%cols)*334,10+(i//cols)*415))
    s.save(O+'sheet.jpg',quality=90)
