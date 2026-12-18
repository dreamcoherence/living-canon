import sys, cv2, numpy as np, mediapipe as mp, json
from mediapipe.tasks.python import vision, BaseOptions
lm = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path='/tmp/face_landmarker.task'), output_face_blendshapes=True, output_facial_transformation_matrixes=True, num_faces=1))
src, tag = sys.argv[1], sys.argv[2]
cap = cv2.VideoCapture(src); fps = cap.get(5); i=0; rows=[]
while True:
    ok = cap.grab()
    if not ok: break
    if i % 3 == 0:
        ok, img = cap.retrieve()
        sm = cv2.resize(img,(540,960)); rgb = cv2.cvtColor(sm, cv2.COLOR_BGR2RGB)
        r = lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb))
        if r.face_blendshapes:
            b = {c.category_name:c.score for c in r.face_blendshapes[0]}
            M = np.array(r.facial_transformation_matrixes[0])[:3,:3]
            yaw = np.degrees(np.arctan2(-M[2,0], np.hypot(M[2,1],M[2,2])))
            pitch = np.degrees(np.arctan2(M[2,1], M[2,2])); roll = np.degrees(np.arctan2(M[1,0], M[0,0]))
            pts = np.array([[p.x*540,p.y*960] for p in r.face_landmarks[0]])
            x0,y0 = pts.min(0).astype(int); x1,y1 = pts.max(0).astype(int)
            face = cv2.cvtColor(sm[max(y0,0):y1, max(x0,0):x1], cv2.COLOR_BGR2GRAY)
            sharp = cv2.Laplacian(face, cv2.CV_64F).var() if face.size else 0
            rows.append(dict(t=i/fps, blinkL=b['eyeBlinkLeft'], blinkR=b['eyeBlinkRight'], sqL=b['eyeSquintLeft'], sqR=b['eyeSquintRight'],
              look=max(b[k+s] for k in ['eyeLookIn','eyeLookOut','eyeLookUp','eyeLookDown'] for s in ['Left','Right']),
              jaw=b['jawOpen'], smile=(b['mouthSmileLeft']+b['mouthSmileRight'])/2, smasym=abs(b['mouthSmileLeft']-b['mouthSmileRight']),
              browUp=b['browInnerUp'], browOut=(b['browOuterUpLeft']+b['browOuterUpRight'])/2, lookUp=max(b['eyeLookUpLeft'],b['eyeLookUpRight']), lookDown=max(b['eyeLookDownLeft'],b['eyeLookDownRight']), yaw=yaw, pitch=pitch, roll=roll, sharp=sharp))
    i += 1
json.dump(rows, open(f'/tmp/pick/{tag}.json','w'), default=float); print(tag, len(rows))
