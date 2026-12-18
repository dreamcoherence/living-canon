# toass.py in.srt out.ass
import sys,re
blocks=open(sys.argv[1]).read().strip().split('\n\n')
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: DC,DCGaramondSB,60,&H00FFFFFF,&H00FFFFFF,&H201A0E0A,&H60000000,0,0,0,0,100,100,0.3,0,1,2.6,1.4,2,40,60,446,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def t(s):
    h,m,r=s.split(':'); sec,ms=r.split(',')
    return f"{int(h)}:{m}:{sec}.{ms[:2]}"
ev=[]
for b in blocks:
    l=b.split('\n'); a,z=l[1].split(' --> ')
    ev.append(f"Dialogue: 0,{t(a)},{t(z)},DC,,0,0,0,,{chr(92)}blur1.1"[:-len('\\blur0.4')]+"{\\blur0.4}"+'\\N'.join(x.strip() for x in l[2:]))
open(sys.argv[2],'w').write(hdr+'\n'.join(ev)+'\n')
