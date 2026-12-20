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
DUO=['richards.jpg','gandhi','edison','vaneeden','abloh']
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
    fh=gar(int(50*K),False,520); fb=gar(int(33*K)); fq=gar(int(32*K),True); fn=gar(int(26*K))
    hl=nowidow(d,head,fh,mw); bl=nowidow(d,body,fb,mw); ql=nowidow(d,quote,fq,mw-60)
    a=load(S+img,W-140,int(imh*(1.75 if VERT else 1.7)*K)); mult=('rem_crop' in img) or ('babfront' in img) or ('kekule' in img)
    hlh=int(fh.size*1.22); blh=int(fb.size*1.45); qlh=int(fq.size*1.4)
    tot=len(hl)*hlh+40+a.size[1]+44+len(bl)*blh+30+len(ql)*qlh+16+fn.size
    print(out,tot,H)
    top=110 if not VERT else 300
    y=max(top,(H-tot)//2+(25 if not VERT else -60))
    tc(d,part,y-int(70*K),ImageFont.truetype(INTER,int(19*K)),MUTED,5)
    y=text_block(d,y,hl,fh,INK,hlh)+40
    put(im,a,(W-a.size[0])//2,y,mult); y+=a.size[1]+44
    y=text_block(d,y,bl,fb,INK,blh)+30
    y=text_block(d,y,ql,fq,(0x4a,0x42,0x3a),qlh)+16
    w=d.textlength(who,font=fn); d.text((W/2-w/2,y),who,font=fn,fill=MUTED)
    im.save(O+out,quality=93)

def entry_v(out,part,head,body,quote,who,img,imh):
    base=out[:-4]
    # A: headline + big image
    im=paper(); d=ImageDraw.Draw(im); mw=W-2*90
    fh=gar(66,False,520); hl=nowidow(d,head,fh,mw); hlh=int(fh.size*1.22)
    a=load(S+img,W-120,860); mult=('rem_crop' in img) or ('babfront' in img) or ('kekule' in img)
    fn=gar(34)
    tot=len(hl)*hlh+50+a.size[1]+50+fn.size
    y=max(300,(1500+250-tot)//2)
    tc(d,part,y-80,ImageFont.truetype(INTER,26),MUTED,6)
    y=text_block(d,y,hl,fh,INK,hlh)+50
    put(im,a,(W-a.size[0])//2,y,mult); y+=a.size[1]+50
    w=d.textlength(who,font=fn); d.text((W/2-w/2,y),who,font=fn,fill=MUTED)
    im.save(O+base+'a.jpg',quality=93)
    # B: story + quote
    im=paper(); d=ImageDraw.Draw(im); mw=W-2*100
    fh2=gar(50,False,520); fb=gar(44); fq=gar(42,True)
    hl=nowidow(d,head,fh2,mw); bl=nowidow(d,body,fb,mw); ql=nowidow(d,quote,fq,mw-40)
    h1=int(fh2.size*1.22); h2=int(fb.size*1.45); h3=int(fq.size*1.4)
    tot=len(hl)*h1+50+len(bl)*h2+50+len(ql)*h3+20+fn.size
    y=max(220,(1520+220-tot)//2)
    y=text_block(d,y,hl,fh2,INK,h1)+50
    y=text_block(d,y,bl,fb,INK,h2)+50
    y=text_block(d,y,ql,fq,(0x4a,0x42,0x3a),h3)+20
    w=d.textlength(who,font=fn); d.text((W/2-w/2,y),who,font=fn,fill=MUTED)
    print(base,'B end',y+fn.size)
    im.save(O+base+'b.jpg',quality=93)
def centered(out,lines,label=None,sig=True,img=None,stripn=None):
    im=paper(); d=ImageDraw.Draw(im)
    blocks=[]
    tot=0
    for t,f,fill,gap in lines:
        ls=nowidow(d,t,f,W-2*130) if t else []
        blocks.append((ls,f,fill,gap)); tot+=len(ls)*int(f.size*1.35)+gap
    a=None
    if img: a=load(S+img,W-(100 if VERT else 200),int(400*K)); tot+=a.size[1]+60
    sti=None
    if stripn: sti=strip(stripn,int(200*K),int(12*K),W-int(120*K)); tot+=max(i.size[1] for i in sti)+int(80*K)
    y=(H-tot)//2-(40 if not VERT else 80)
    if a: put(im,a,(W-a.size[0])//2,y,False); y+=a.size[1]+60
    if sti: y=paste_strip(im,sti,y,int(12*K))+int(80*K)
    for ls,f,fill,gap in blocks:
        y=text_block(d,y,ls,f,fill,int(f.size*1.35))+gap
    if label: tc(d,label,y+10,ImageFont.truetype(INTER,int(19*K)),MUTED,5)
    if sig: tc(d,'DREAM COHERENCE',H-(200 if not VERT else 360),LAB,MUTED,5)
    im.save(O+out,quality=93)

# 1 cover
def strip(names,h,gap,maxw):
    ims=[load(S+n,4000,h) for n in names]
    tw=sum(i.size[0] for i in ims)+gap*(len(ims)-1)
    if tw>maxw:
        sc=maxw/tw; ims=[i.resize((int(i.size[0]*sc),int(i.size[1]*sc)),Image.LANCZOS) for i in ims]
    return ims
def paste_strip(im,ims,y,gap):
    tw=sum(i.size[0] for i in ims)+gap*(len(ims)-1); x=(W-tw)//2
    for i in ims: im.paste(i,(x,y+(max(j.size[1] for j in ims)-i.size[1])//2)); x+=i.size[0]+gap
    return y+max(i.size[1] for i in ims)
im=paper(); d=ImageDraw.Draw(im)
st=strip(['google_crop.jpg','frontis.jpg','mccartney.jpg'],int(330*K),int(18*K),W-int(120*K))
fh=gar(int(60*K),True); hook=['Google, Frankenstein','and \u201cYesterday\u201d','all began as dreams.'] if VERT else ['Google, Frankenstein and \u201cYesterday\u201d','all began as dreams.']
sh=max(i.size[1] for i in st)
tot=int(110*K)+int(70*K)+sh+int(64*K)+len(hook)*int(fh.size*1.32)+int(40*K)+int(20*K)
y=(H-tot)//2-(30 if not VERT else 40)
tc(d,'DREAMT',y,gar(int(110*K),False,430),INK,int(24*K)); y+=int(110*K)+int(70*K)
y=paste_strip(im,st,y,int(18*K))+int(64*K)
for l in hook:
    w=d.textlength(l,font=fh); d.text((W/2-w/2,y),l,font=fh,fill=INK); y+=int(fh.size*1.32)
tc(d,'FIFTEEN TRUE STORIES OF HOW DREAMS SHAPE THE WORLD',y+int(40*K),ImageFont.truetype(INTER,int(17*K)),MUTED,4)
tc(d,'DREAM COHERENCE',H-(150 if not VERT else 360),LAB,MUTED,5)
im.save(O+'D01.jpg',quality=93)

# 2 intro
centered('D02.jpg',[
 ("Every night the mind builds a whole world out of nothing.",gar(int(50*K),False,460),INK,44),
 ("Now and then, something from that world comes back with the dreamer: a story, a song, a machine, a movement, a kingdom.",gar(int(42*K)),INK,0)],stripn=['sphinx_sand.jpg','durer.jpg','loewi_crop.jpg','gandhi.jpg','abloh_crop.jpg'])

def context(out):
    im=paper(); d=ImageDraw.Draw(im); mw=W-2*120
    fi=gar(int(40*K)); fl=ImageFont.truetype(INTER,int(20*K)); fp=gar(int(36*K),True)
    intro=nowidow(d,"Here are fifteen of them, from ancient Egypt to a Paris runway, told from the record and in the dreamers\u2019 own words. They fall into four kinds:",fi,mw)
    parts=[('BY CHANCE','Dreams that arrived uninvited.'),('ON PURPOSE','People who learned to ask the night for an answer.'),('AWAKE','People who became aware inside the dream itself.'),('EYES OPEN','A dream held by day until the world caught up.')]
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
 "Stanford, 1996. Larry Page, a 23-year-old graduate student, woke in the night from a vivid dream with an idea: download the entire web and keep only the links between pages. He grabbed a pen and scribbled out the details through the night. Ranking pages by their links became the heart of Google. Its first machine sat in a case built from Lego.",
 "\u201cWhen a really great dream shows up, grab it!\u201d",'Larry Page','google_crop.jpg',330),
('BY CHANCE','\u201cYesterday\u201d began as a dream.',
 "London, around 1964. Paul McCartney was living in an attic room with a piano beside his bed. One morning he woke with a whole melody in his head. Sure he must have heard it somewhere, he played it to friends for weeks, asking if anyone knew it. No one did. He called it \u201cScrambled Eggs\u201d until the words came. It became one of the most recorded songs ever written.",
 "\u201cI couldn\u2019t have written it because I dreamt it.\u201d",'Paul McCartney','mccartney.jpg',330),
('BY CHANCE','Frankenstein began as a waking dream.',
 "Lake Geneva, June 1816. Incessant rain kept Lord Byron\u2019s guests indoors, and he dared each of them to write a ghost story. For days Mary Shelley, eighteen, had nothing. Then one night, after a long talk about galvanism and the spark of life, she lay awake and saw it with her eyes shut. She began writing the next morning.",
 "\u201cI saw the pale student of unhallowed arts kneeling beside the thing he had put together.\u201d",'Mary Shelley','frontis.jpg',340),
('BY CHANCE','A Nobel Prize began with a dream.',
 "Graz, Austria, Easter 1921. For years Otto Loewi had suspected that nerves speak to the heart with chemicals, but no one could prove it. The night before Easter Sunday he woke with an experiment in mind, scribbled it down and fell back asleep. By morning he could not read his own notes. The next night the idea returned, and he went straight to his laboratory. Fifteen years later it won the Nobel Prize.",
 "\u201cThe next night, at three o\u2019clock, the idea returned.\u201d",'Otto Loewi','loewi_crop.jpg',330),
('BY CHANCE','\u201cSatisfaction\u201d began as a dream.',
 "Clearwater, Florida, May 1965. The Rolling Stones were on their American tour, and Keith Richards kept a cassette recorder by his bed. He woke in the night, played a riff and a line into it, and fell back asleep. In the morning the tape held the opening of \u201cSatisfaction,\u201d then forty minutes of snoring. By July it was number one in America.",
 "\u201cI actually dreamt the damned thing.\u201d",'Keith Richards','richards.jpg',340),
('BY CHANCE','A golf champion found his swing in a dream.',
 "June 1964. Jack Nicklaus, 24, already a Masters and U.S. Open champion, had lost his form; by his own account a 76 felt like a good round. Then one night he dreamt he was swinging beautifully, and noticed he was holding the club differently. The next morning he tried the grip from the dream. He shot 68, then 65. He went on to win 18 major championships, more than anyone in history.",
 "\u201cAll at once I realized I wasn\u2019t holding the club the way I\u2019ve actually been holding it lately.\u201d",'Jack Nicklaus, to a reporter, 1964','nicklaus_cover.jpg',340),
('BY CHANCE','A painting began as a nightmare.',
 "Nuremberg, 1525. Albrecht D\u00fcrer, the most celebrated artist in Germany, dreamt that vast columns of water fell from the sky, the first striking the earth miles away with a terrible roar. He woke shaking. That morning he painted what he had seen and wrote the dream beneath it in his own hand. It may be the oldest surviving painting of a dream by the dreamer.",
 "\u201cI was so frightened when I awoke that my whole body trembled.\u201d",'Albrecht D\u00fcrer','durer.jpg',330),
('BY CHANCE','A chemist saw a snake seize its own tail.',
 "Ghent, Belgium, 1860s. Chemists knew benzene held six carbon atoms, but no one could see how they fit together. As August Kekul\u00e9 told it, he dozed by the fire and watched atoms dance in long rows, twisting like snakes, until one seized its own tail. He woke and worked out the ring. He told the story 25 years later, and some historians doubt it. The ring is now in every chemistry textbook.",
 "\u201cLet us learn to dream, gentlemen, then perhaps we shall find the truth.\u201d",'August Kekul\u00e9','kekule_ring.png',290),
('BY CHANCE','A pharaoh\u2019s reign began with a dream.',
 "Giza, around 1401 BC. The Great Sphinx lay buried to its neck in drifting sand. A young prince, out hunting, rested in its shadow at midday and fell asleep. In his dream the Sphinx spoke as a god: clear away the sand, and the throne is yours. He became Thutmose IV, and had the dream carved on a granite slab between its paws, where it still stands.",
 "\u201cLook upon me, contemplate me, O my son.\u201d",'The Sphinx, on the Dream Stele','sphinx_sand.jpg',320),
('ON PURPOSE','Jekyll and Hyde came from a dream he went looking for.',
 "Bournemouth, 1885. Robert Louis Stevenson was ill, short of money and in need of a story. For years he had wanted to write about the double nature in every person. For two days he searched for a plot. On the second night he dreamt the key scenes. The book appeared in January 1886 and was a sensation, soon on stage on both sides of the Atlantic.",
 "\u201cHyde, pursued for some crime, took the powder and underwent the change in the presence of his pursuers.\u201d",'Robert Louis Stevenson','mansfield_crop.jpg',320),
('ON PURPOSE','A nation\u2019s protest came at the edge of sleep.',
 "Madras, March 1919. The British had just passed the Rowlatt Act, allowing Indians to be imprisoned without trial. Gandhi, staying with a friend, had searched for days for a form of resistance the whole country could join. Then, in the twilight between sleep and waking, it came: a day when all of India would stop work to fast and pray. On 6 April, millions did.",
 "\u201cThe idea came to me last night in a dream.\u201d",'Mohandas Gandhi','gandhi.jpg',330),
('ON PURPOSE','Scientists measured the edge of sleep.',
 "Paris Brain Institute, 2021. Thomas Edison was said to nap holding steel balls, so that as he dropped off they would fall and wake him with his ideas still fresh. Researchers put the trick to the test. 103 people tackled a number puzzle with a hidden shortcut, then rested holding a bottle. Those who slipped into the first moments of sleep were nearly three times as likely to find it.",
 "\u201cSleep onset is a creative sweet spot.\u201d",'Lacaux and colleagues, Science Advances','edison_crop.jpg',300),
('AWAKE','A doctor gave lucid dreams their name.',
 "Bussum, the Netherlands, June 1897. Frederik van Eeden, a psychiatrist and novelist, had been keeping a diary of his dreams. One night he realised, inside a dream, that he was dreaming, and looked around with full awareness. Over fifteen years he recorded 352 such dreams. In 1913 he named them: lucid dreams.",
 "\u201cThe sleeper remembers day-life and his own condition, reaches a state of perfect awareness.\u201d",'Frederik van Eeden','vaneeden.png',340),
('AWAKE','A dreamer sent a message from inside the dream.',
 "Hull University, 12 April 1975. Many scientists doubted anyone could truly be aware while dreaming. Keith Hearne set a test: a lucid dreamer, Alan Worsley, would move his eyes left and right the moment he realised he was dreaming. At 8:07 that morning, out of the random flicker of REM sleep, the deliberate zig-zags appeared on the chart.",
 "\u201cIt was like getting SETI signals from another solar system.\u201d",'Keith Hearne','rem_crop.png',220),
('EYES OPEN','A designer dreamt his way to Paris.',
 "Paris, 2018. Louis Vuitton named Virgil Abloh artistic director of its menswear, the first Black American to hold the role. Nine years earlier he had been an intern at Fendi in Rome, on $500 a month. Trained as an architect, never schooled in fashion, he had pictured this for years. When Naomi Campbell asked him for British Vogue how he got the job, this was his answer.",
 "\u201cI dreamt about it\u2026 willed it into fruition.\u201d",'Virgil Abloh, to Naomi Campbell','abloh_crop.jpg',330),
]
for i,e in enumerate(E): (entry_v if VERT else entry)('D%02d.jpg'%(i+4),*e)

# closing (founder's questions, lightly shaped)
centered('D%02d.jpg'%(len(E)+4),[
 ("How have dreams shaped your life?",gar(int(56*K),True),INK,56),
 ("And how are you learning to bring their power into your waking world?",gar(int(44*K),True),INK,0)])
centered('D%02d.jpg'%(len(E)+5),[("Live the dream awake.",gar(int(72*K),False,430),INK,0)])

if not VERT:
    names=sorted(x for x in os.listdir(O) if x.startswith('D'))
    ims=[Image.open(O+n).resize((324,405)) for n in names]
    cols=6; rows=(len(ims)+cols-1)//cols; s=Image.new('RGB',(cols*334+10,rows*415+10),(40,40,40))
    for i,m in enumerate(ims): s.paste(m,(10+(i%cols)*334,10+(i//cols)*415))
    s.save(O+'sheet.jpg',quality=90)
