# skin3: frequency-separation retouch on the face. Evens tone (blemishes), lifts shine into matching skin colour
# (no darkening into grey, no added red), keeps fine texture.
import sys; sys.path.insert(0,'/tmp/retouch')
import cv2, numpy as np
from deshine2 import faces, face_mask
EVEN_SIG=18
GLINT=0.0
def retouch(img, boxes, st=None, hf_keep=0.8, even=0.65, shine=0.55, kp=70):
    H,W = img.shape[:2]
    fm4 = face_mask(img.shape, boxes)            # quarter-res feathered ellipse
    if fm4.max()==0: return img
    fw = max(b[2] for b in boxes)
    x0=int(max(0,min(b[0]-0.3*b[2] for b in boxes))); x1=int(min(W,max(b[0]+1.3*b[2] for b in boxes)))
    y0=int(max(0,min(b[1]-0.5*b[3] for b in boxes))); y1=int(min(H,max(b[1]+1.2*b[3] for b in boxes)))
    roi = img[y0:y1,x0:x1].astype(np.float32)
    fm = cv2.resize(fm4,(W,H))[y0:y1,x0:x1]
    ycc = cv2.cvtColor(img[y0:y1,x0:x1], cv2.COLOR_BGR2YCrCb).astype(np.float32)
    Y,Cr,Cb = ycc[...,0],ycc[...,1],ycc[...,2]
    skin = ((Cr>128)&(Cr<178)&(Cb>78)&(Cb<136)&(Y>55)).astype(np.float32)
    hot = (Y>160)&(np.abs(Cr-128)<20)&(Cb>100)&(Cb<145)
    skin = np.maximum(skin, (hot & (cv2.dilate(skin,np.ones((9,9)))>0)).astype(np.float32))
    skin = cv2.morphologyEx(skin, cv2.MORPH_OPEN, np.ones((3,3)))
    w = cv2.GaussianBlur(skin,(0,0),fw/60)*fm
    if w.max()==0: return img
    s = max(2.0, fw/45)
    hh,ww = ycc.shape[:2]
    yq = cv2.resize(ycc,(ww//2,hh//2),interpolation=cv2.INTER_AREA)
    lq = cv2.GaussianBlur(yq,(0,0),s/2)
    low = cv2.resize(lq,(ww,hh),interpolation=cv2.INTER_LINEAR); high = ycc-low
    lowe = cv2.resize(cv2.bilateralFilter(lq, 0, EVEN_SIG, s*1.25),(ww,hh),interpolation=cv2.INTER_LINEAR)
    reg = (w>0.5)&(~hot)
    if reg.sum()<50: return img
    mY = np.percentile(low[...,0][reg],50); kY = np.percentile(low[...,0][reg],kp)
    mCr = np.median(low[...,1][reg]); mCb = np.median(low[...,2][reg])
    if st is not None:
        for k,v in (('mY',mY),('kY',kY),('mCr',mCr),('mCb',mCb)):
            st[k] = v if k not in st else 0.9*st[k]+0.1*v
        mY,kY,mCr,mCb = st['mY'],st['kY'],st['mCr'],st['mCb']
    nl = low*(1-even) + lowe*even
    # shine: luma above the 70th pct is eased back toward it, and its colour moves to the face's own skin colour
    ex = np.clip(nl[...,0]-kY,0,None)
    a = np.clip(ex/35,0,1)*shine
    nl[...,0] = nl[...,0] - ex*shine*0.6
    nl[...,1] = nl[...,1]*(1-a) + mCr*a
    nl[...,2] = nl[...,2]*(1-a) + mCb*a
    gl = np.clip((ycc[...,0]-kY-8)/30,0,1)*GLINT   # specular glints: soften fine detail only where it is bright
    out = nl + high*(hf_keep*(1-gl))[...,None]
    out = out*w[...,None] + ycc*(1-w[...,None])
    bgr = cv2.cvtColor(np.clip(out,0,255).astype(np.uint8), cv2.COLOR_YCrCb2BGR)
    res = img.copy(); res[y0:y1,x0:x1] = bgr
    return res
if __name__=='__main__':
    im = cv2.imread(sys.argv[1]); b = faces(im)
    b = [max(b,key=lambda q:q[2])] if b else []
    cv2.imwrite(sys.argv[2], retouch(im,b))
