import json, numpy as np, subprocess, sys
from PIL import Image, ImageDraw
src={'04':'c04_c4v','07':'c07_c4v','08':'c08_c4v','11':'c11_c4v','12':'c12_rt'}
for n,f in src.items():
    R=json.load(open(f'/tmp/pick/{n}.json'))
    P=np.median([r['pitch'] for r in R]); Y=np.median([r['yaw'] for r in R]); S=np.median([r['sharp'] for r in R])
    for r in R:
        blink=max(r['blinkL'],r['blinkR']); 
        r['s']= -3*max(0,blink-0.15) -2*abs(r['blinkL']-r['blinkR']) -1.5*max(0,(r['sqL']+r['sqR'])/2-0.3) -2*max(0,r['look']-0.25) \
          -2.5*max(0,r['jaw']-0.06) +0.8*min(r['smile'],0.35) -1.5*r['smasym'] \
          -0.05*abs(r['yaw']) -0.08*abs(r['roll']) -0.04*abs(r['pitch']-P) +0.3*min(r['sharp']/S,1.3)
    R.sort(key=lambda r:-r['s']); pick=[]
    for r in R:
        if all(abs(r['t']-p['t'])>1.2 for p in pick): pick.append(r)
        if len(pick)==8: break
    sheet=Image.new('RGB',(8*270,520),(10,14,26)); d=ImageDraw.Draw(sheet)
    for i,p in enumerate(pick):
        subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',f"{p['t']:.3f}",'-i',f'/tmp/final/{f}.mp4','-frames:v','1',f"/tmp/pick/{n}_{i}.png"])
        im=Image.open(f"/tmp/pick/{n}_{i}.png").crop((0,0,1080,1330)).resize((270,332))
        sheet.paste(im,(i*270,0))
        im2=Image.open(f"/tmp/pick/{n}_{i}.png").crop((240,150,840,750)).resize((180,180)); sheet.paste(im2,(i*270+45,336))
        d.text((i*270+6,505),f"{i} t={p['t']:.2f} s={p['s']:.2f}",fill=(220,200,150))
    sheet.save(f'/tmp/pick/sheet_{n}.jpg',quality=88)
    json.dump(pick,open(f'/tmp/pick/pick_{n}.json','w'))
    print(n,[(round(p['t'],2),round(p['s'],2)) for p in pick])
