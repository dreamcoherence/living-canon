exec(open('/tmp/dreamt/r.py').read())
import os
O='/tmp/dreamt/out3/'
YOFF=0; IMH=520; QF=42; QT=58; TOPMIN=170; CF=21; HF=46; SHOWSRC=False; SHOWQ=True; DUO=['page.jpg','richards.jpg','linklater','gandhi','edison']
def tc(d,t,y,f,fill,tr):
    w=sum(d.textlength(c,font=f)+tr for c in t)-tr; x=W/2-w/2
    for c in t: d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+tr
SM=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf',19)
def entry(n,part,quote,who,src,img=None,out=None,credit=None,head=None):
    im=paper(); d=ImageDraw.Draw(im)
    tc(d,part,96,SM,MUTED,5)
    L=110; maxw=W-2*L
    a=None
    if img:
        mult=img.endswith('.png') or 'babfront' in img; a=Image.open(img).convert('RGB'); mw,mh=W-2*90,IMH
        if any(k in img for k in DUO):
            from PIL import ImageOps
            a=ImageOps.colorize(ImageOps.autocontrast(a.convert('L'),cutoff=0.5),black=(0x1e,0x1a,0x16),white=(0xF2,0xEA,0xDC),mid=(0x8a,0x7c,0x6a))
        s=min(mw/a.size[0],mh/a.size[1]); a=a.resize((int(a.size[0]*s),int(a.size[1]*s)),Image.LANCZOS)
        f=gar(QF,True)
    else: f=gar(QT,True)
    mw2=maxw
    lines=wrap(d,quote,f,mw2) if SHOWQ else []
    while SHOWQ and len(lines)>1 and ' ' not in lines[-1].strip() and mw2>maxw*0.7:
        mw2-=20; lines=wrap(d,quote,f,mw2)
    lh=int(f.size*1.42)
    f2=gar(34); f3=gar(26,True)
    whol=wrap(d,who,f2,maxw)
    fh=gar(HF,False,520); hl=wrap(d,head,fh,maxw) if head else []
    mw3=maxw
    while len(hl)>1 and len(hl[-1].split())<2 and mw3>maxw*0.7:
        mw3-=20; hl=wrap(d,head,fh,mw3)
    hlh=int(fh.size*1.25); headh=len(hl)*hlh+(50 if hl else 0)
    blockh=headh+(a.size[1]+64 if a else 0)+len(lines)*lh+(74 if SHOWQ else 0)+len(whol)*48
    y=max(TOPMIN,(H-blockh)//2+10+YOFF)
    for l in hl: w=d.textlength(l,font=fh); d.text((W/2-w/2,y),l,font=fh,fill=INK); y+=hlh
    if hl: y+=50
    if a:
        if mult:
            from PIL import ImageChops
            box=((W-a.size[0])//2,y,(W-a.size[0])//2+a.size[0],y+a.size[1]); reg=im.crop(box)
            g=a.convert('L'); ink=Image.new('RGB',a.size,INK); a=Image.composite(ink,reg,Image.eval(g,lambda v:255-v))
        im.paste(a,((W-a.size[0])//2,y)); y+=a.size[1]+64
    for l in lines: w=d.textlength(l,font=f); d.text((W/2-w/2,y),l,font=f,fill=INK); y+=lh
    if SHOWQ: y+=40; d.line([(W/2-28,y),(W/2+28,y)],fill=MUTED,width=1); y+=34
    for l in whol: w=d.textlength(l,font=f2); d.text((W/2-w/2,y),l,font=f2,fill=INK); y+=48
    if SHOWSRC:
      y+=4; w=d.textlength(src,font=f3); d.text((W/2-w/2,y),src,font=f3,fill=MUTED)
    if credit and SHOWSRC:
        f4=gar(CF); w=d.textlength(credit,font=f4); d.text((W/2-w/2,y+40),credit,font=f4,fill=(0x9a,0x8f,0x82))
    im.save(O+out,quality=93)
S='/tmp/dreamt/src/'
HEADS={'Larry Page, on Google': 'Google began as a dream Larry Page had at 23.', 'Mary Shelley, on Frankenstein': 'Frankenstein began as Mary Shelley’s “waking dream.”', 'Keith Richards, on “Satisfaction”': 'The riff of “Satisfaction” came to Keith Richards in his sleep.', 'Albrecht Dürer, on the dream he painted that morning': 'Albrecht Dürer woke from a nightmare and painted it.', 'Charles Babbage, on the calculating engine': 'The idea of a calculating machine came to Charles Babbage half asleep.', 'The Sphinx to Thutmose IV, in his sleep': 'A prince dreamt the Sphinx promised him the throne if he freed it from the sand. He became pharaoh.', 'Elizabeth Gaskell, on Charlotte Brontë': 'Charlotte Brontë took her stuck plots to bed and woke with them solved.', 'Robert Louis Stevenson, on Jekyll and Hyde': 'Jekyll and Hyde came to Robert Louis Stevenson in a dream.', 'Mohandas Gandhi, on the 1919 hartal': 'Gandhi’s first nationwide strike came to him on the edge of sleep.', 'Lacaux and colleagues, Paris Brain Institute': 'Scientists found the first moments of sleep triple the chance of a breakthrough.', 'Keith Hearne, on the first signal sent from inside a lucid dream': 'In 1975, a sleeper sent the first signal from inside a lucid dream.', 'Richard Linklater, on Waking Life': 'Richard Linklater turned his own lucid dreams into Waking Life.'}
im=paper(); d=ImageDraw.Draw(im)
_top=(H-1350)//2
tc(d,'DREAMT',_top+120,gar(96,False,430),INK,22)
_a=Image.open(S+'durer_top.jpg').convert('RGB'); _w=W-200; _a=_a.resize((_w,int(_a.size[1]*_w/_a.size[0])),Image.LANCZOS)
im.paste(_a,(100,_top+270)); _y=_top+270+_a.size[1]+60
for i,l in enumerate(['Google. Frankenstein. \u201cSatisfaction.\u201d','Each began in a dream.']):
    f=gar(50,True); w=d.textlength(l,font=f); d.text((W/2-w/2,_y+i*68),l,font=f,fill=INK)
tc(d,'TWELVE TRUE STORIES, FROM THE RECORD',_y+190,SM,MUTED,5)
tc(d,'DREAM COHERENCE',_top+1265,LAB,MUTED,5); im.save(O+'T01.jpg',quality=93)
E=[('BY CHANCE','I had one of those dreams\nwhen I was 23 \u2026 what if\nwe could download the whole web,\nand just keep the links','Larry Page, on Google','Commencement address, University of Michigan, 2009',S+'page.jpg','Page and Brin, 2003. Photo: Ehud Kenan, CC BY 2.0, toned'),
('BY CHANCE','I saw the pale student of unhallowed arts kneeling beside the thing he had put together.','Mary Shelley, on Frankenstein','Introduction to the 1831 edition',S+'frontis.jpg'),
('BY CHANCE','I actually dreamt the damned thing.','Keith Richards, on \u201cSatisfaction\u201d','Fresh Air, NPR, 2010',S+'richards.jpg','Richards in 1965, the year of the song. Photo: Los Angeles Times, CC BY 4.0, toned'),
('BY CHANCE','I was so frightened when I awoke that my whole body trembled.','Albrecht D\u00fcrer, on the dream he painted that morning','Inscription on the watercolour, 1525',S+'durer.jpg'),
('BY CHANCE','I am thinking that all these Tables \u2026 might be calculated by machinery.','Charles Babbage, on the calculating engine','Passages from the Life of a Philosopher, 1864',S+'babfront.jpg'),
('BY CHANCE','Look upon me, contemplate me, O my son Thothmos.','The Sphinx to Thutmose IV, in his sleep','The Dream Stele, Giza, c. 1401 BC',S+'sphinx_sand.jpg','The Sphinx still half in sand, Maison Bonfils, c. 1870s'),
('ON PURPOSE','She wakened up in the morning with all clear before her.','Elizabeth Gaskell, on Charlotte Bront\u00eb','The Life of Charlotte Bront\u00eb, 1857',S+'villette.jpg'),
('ON PURPOSE','My Brownies, God bless them! who do one-half my work for me while I am fast asleep.','Robert Louis Stevenson, on Jekyll and Hyde','A Chapter on Dreams, 1888',S+'jekyll.jpg'),
('ON PURPOSE','The idea came to me last night in a dream that we should call upon the country to observe a general hartal.','Mohandas Gandhi, on the 1919 hartal','An Autobiography, 1927. Photograph, 1918',S+'gandhi.jpg'),
('ON PURPOSE','Sleep onset is a creative sweet spot.','Lacaux and colleagues, Paris Brain Institute','Science Advances, 2021',(S+'edison_crop.jpg' if os.path.exists(S+'edison_crop.jpg') else None),('Their method came from Edison, here napping, 1912. National Park Service' if os.path.exists(S+'edison_crop.jpg') else None)),
('AWAKE','It was like getting SETI signals from another solar system.','Keith Hearne, on the first signal sent from inside a lucid dream','Hull, 12 April 1975',S+'rem_crop.png','Eye movements in REM sleep. Image: NascarEd, CC BY-SA 3.0, adapted'),
('AWAKE','To me, it was about becoming aware in your dreams.','Richard Linklater, on Waking Life','PopMatters, 2001',S+'linklater_crop.jpg','Photo: Sarah K Joyce, CC BY-SA 4.0, toned')]
for i,e in enumerate(E): entry(i+1,*e[:5],out='T%02d.jpg'%(i+2),credit=(e[5] if len(e)>5 else None),head=HEADS[e[2]])
im=paper(); d=ImageDraw.Draw(im)
for i,(l,f,fill) in enumerate([('And the secret is withheld from no one:',gar(52,True),INK),('each night, it is told in full.',gar(52,True),INK)]):
    w=d.textlength(l,font=f); d.text((W/2-w/2,560+i*78),l,font=f,fill=fill)
f=gar(32); w=d.textlength('Foundation',font=f); d.text((W/2-w/2,760),'Foundation',font=f,fill=MUTED)
tc(d,'DREAM COHERENCE',1150,LAB,MUTED,5); im.save(O+'T14.jpg',quality=93)
names=sorted(x for x in os.listdir(O) if x.startswith('T'))
ims=[Image.open(O+n).resize((324,405)) for n in names]
cols=7; rows=(len(ims)+cols-1)//cols; s=Image.new('RGB',(cols*334+10,rows*415+10),(40,40,40))
for i,m in enumerate(ims): s.paste(m,(10+(i%cols)*334,10+(i//cols)*415))
s.save(O+'trailer_sheet.jpg',quality=90)
