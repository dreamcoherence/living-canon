import cv2, numpy as np
import mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
_det = vision.FaceDetector.create_from_options(vision.FaceDetectorOptions(base_options=BaseOptions(model_asset_path='/tmp/models/face.tflite'), min_detection_confidence=0.5))
def faces(img):
    H,W = img.shape[:2]; s = 640/max(H,W)
    sm = cv2.cvtColor(cv2.resize(img,None,fx=s,fy=s,interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB)
    r = _det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(sm)))
    out=[]
    for d in r.detections:
        b=d.bounding_box; out.append((b.origin_x/s, b.origin_y/s, b.width/s, b.height/s))
    return out
def face_mask(shape, boxes):
    H,W = shape[:2]; m = np.zeros((H//4,W//4), np.float32)
    for (x,y,w,h) in boxes:
        cx,cy = (x+w/2)/4, (y+h*0.42)/4      # include forehead
        cv2.ellipse(m, (int(cx),int(cy)), (int(w*0.50/4), int(h*0.74/4)), 0, 0, 360, 1, -1)
    return cv2.GaussianBlur(m, (0,0), 3)
def deshine(img, boxes, ratio=0.35, pct=55, state=None):
    """Highlight compressor on facial skin: the soft sheen above the face's own mid-tone is compressed,
    fine texture is kept, and a touch of warmth replaces the grey of the sheen."""
    H,W = img.shape[:2]
    fm = face_mask(img.shape, boxes)
    if fm.max() == 0: return img, fm
    q = cv2.resize(img, (W//4,H//4), interpolation=cv2.INTER_AREA)
    ycc = cv2.cvtColor(q, cv2.COLOR_BGR2YCrCb).astype(np.float32)
    Y,Cr,Cb = ycc[...,0],ycc[...,1],ycc[...,2]
    skin = ((Cr>130)&(Cr<175)&(Cb>80)&(Cb<134)&(Y>60)).astype(np.float32)
    near_skin = cv2.dilate(skin, np.ones((7,7),np.uint8)) > 0
    hot = (Y>165)&(np.abs(Cr-128)<16)&(Cb>108)&(Cb<142)&near_skin    # blown specular spots inside the skin
    skin = np.maximum(skin, hot.astype(np.float32))
    region = (fm>0.5)&(skin>0)&(~hot)
    if region.sum() < 50: return img, fm*0
    knee = np.percentile(Y[region], pct)
    if state is not None:
        if 'knee' in state and abs(knee-state['knee'])<25: knee = 0.92*state['knee']+0.08*knee
        state['knee'] = knee
    fw = max(b[2] for b in boxes)/4
    Ylow = cv2.GaussianBlur(Y,(0,0),max(1.5,fw/40))
    exc = np.clip(Ylow-knee,0,None)
    sk = cv2.GaussianBlur(skin,(0,0),1.5)
    w = fm*sk
    dY = -exc*(1-ratio)*w
    a = np.clip(exc/20,0,1)*w
    dCr = 3.0*a + 6.0*np.clip(exc/80,0,1)*w; dCb = -2.5*a - 5.0*np.clip(exc/80,0,1)*w   # blown spots get the skin's warmth back
    dR = dY + 1.403*dCr; dG = dY - 0.714*dCr - 0.344*dCb; dB = dY + 1.773*dCb
    d = cv2.resize(np.dstack([dB,dG,dR]), (W,H), interpolation=cv2.INTER_CUBIC)
    return np.clip(img.astype(np.float32)+d,0,255).astype(np.uint8), exc*w/30
