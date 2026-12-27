"""The C+ skin look (founder approved 2026-12-17, "c looks good"), and face finding.

Same maths as episode 1's skin4.py and rtc4.py. Two changes, neither visible:
the tone-evening filter runs at quarter size on an already blurred layer, and a
long file is worked in pieces side by side. Parameters are the approved ones; do
not change them without the A/B/C comparison in operations/PUBLICATION_QC.md.
"""
import os
import subprocess
import sys

import cv2
import numpy as np

HOME = os.environ.get("DC_HOME", os.path.expanduser("~/.dc-video"))
CPLUS = dict(even=0.85, shine=0.85, knee=58, glint=0.6, hf_keep=0.72, sigma=24)
_det = _lm = None


def faces(img):
    """Face boxes (x, y, w, h) in pixels."""
    global _det
    import mediapipe as mp
    from mediapipe.tasks.python import BaseOptions, vision
    if _det is None:
        _det = vision.FaceDetector.create_from_options(vision.FaceDetectorOptions(
            base_options=BaseOptions(model_asset_path=f"{HOME}/face.tflite"),
            min_detection_confidence=0.5))
    s = 640 / max(img.shape[:2])
    small = cv2.cvtColor(cv2.resize(img, None, fx=s, fy=s, interpolation=cv2.INTER_AREA),
                         cv2.COLOR_BGR2RGB)
    r = _det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(small)))
    return [tuple(v / s for v in (d.bounding_box.origin_x, d.bounding_box.origin_y,
                                  d.bounding_box.width, d.bounding_box.height))
            for d in r.detections]


def face_oval(img, b):
    """Outline of the face itself, for a phone video where sky or a wall sits right beside the skin."""
    global _lm
    import mediapipe as mp
    from mediapipe.tasks.python import BaseOptions, vision
    if _lm is None:
        _lm = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(
            base_options=BaseOptions(model_asset_path=f"{HOME}/face_landmarker.task"), num_faces=1))
    x, y, w, h = b
    x0, y0 = int(max(0, x - .4 * w)), int(max(0, y - .6 * h))
    c = img[y0:int(y + 1.4 * h), x0:int(x + 1.4 * w)]
    s = 320 / max(c.shape[:2])
    small = cv2.cvtColor(cv2.resize(c, None, fx=s, fy=s, interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB)
    r = _lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(small)))
    if not r.face_landmarks:
        return None
    pts = np.array([(q.x * c.shape[1] + x0, q.y * c.shape[0] + y0) for q in r.face_landmarks[0]], np.float32)
    return cv2.convexHull(pts)[:, 0]


def yellow_lenses(img, b):
    """The host wears yellow lenses. True when this face does."""
    x, y, w, h = [int(v) for v in b]
    p = img[max(0, y + int(h * .15)):max(0, y + int(h * .55)), max(0, x):x + w]
    if p.size == 0:
        return False
    p = cv2.cvtColor(cv2.resize(p, (64, 32)), cv2.COLOR_BGR2YCrCb)
    return ((p[..., 2] < 95) & (p[..., 0] > 90)).mean() > 0.06


def host_face(img, host):
    """host: 'lenses' (default), 'only' (he is alone on screen, lenses or not),
    'left' or 'right' (his half of a two-speaker layout)."""
    fb = faces(img)
    mid = img.shape[1] / 2
    if host == "lenses":
        fb = [b for b in fb if yellow_lenses(img, b)]
    elif host == "left":
        fb = [b for b in fb if b[0] + b[2] / 2 < mid]
    elif host == "right":
        fb = [b for b in fb if b[0] + b[2] / 2 >= mid]
    return max(fb, key=lambda b: b[2]) if fb else None


def retouch(img, box, st, p=CPLUS, strength=1.0, oval=None):
    H, W = img.shape[:2]
    x, y, w, h = box
    x0, x1 = int(max(0, x - .3 * w)), int(min(W, x + 1.3 * w))
    y0, y1 = int(max(0, y - .5 * h)), int(min(H, y + 1.2 * h))
    src = img[y0:y1, x0:x1]
    hh, ww = src.shape[:2]
    # feathered ellipse over the face, forehead included
    fm = np.zeros((hh // 4 + 1, ww // 4 + 1), np.float32)
    if oval is None:
        cv2.ellipse(fm, (int((x + w / 2 - x0) / 4), int((y + h * .42 - y0) / 4)),
                    (int(w * .5 / 4), int(h * .74 / 4)), 0, 0, 360, 1, -1)
        fm = cv2.GaussianBlur(fm, (0, 0), 3)
    else:       # kept inside the outline, so nothing beside the face is touched
        cv2.fillConvexPoly(fm, ((oval - (x0, y0)) / 4).astype(np.int32), 1)
        n = max(3, int(w / 40)) | 1
        fm = cv2.GaussianBlur(cv2.erode(fm, np.ones((n, n), np.uint8)), (0, 0), n / 3)
    fm = cv2.resize(fm, (ww, hh)) * strength
    y8 = cv2.cvtColor(src, cv2.COLOR_BGR2YCrCb)
    Y, Cr, Cb = cv2.split(y8)
    skin = cv2.inRange(y8, (56, 129, 79), (255, 177, 135)) // 255
    hot = ((Y > 160) & (cv2.absdiff(Cr, np.full_like(Cr, 128)) < 20) & (Cb > 100) & (Cb < 145))
    near = cv2.dilate(skin, np.ones((9, 9), np.uint8)) > 0
    skin = np.maximum(skin, (hot & near).astype(np.uint8))
    skin = cv2.morphologyEx(skin, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)).astype(np.float32)
    m = cv2.GaussianBlur(skin, (0, 0), w / 60) * fm
    reg = (m > .5 * strength) & ~hot
    if reg.sum() < 50:
        return img
    ycc = y8.astype(np.float32)
    s = max(2.0, w / 45)
    half = cv2.resize(ycc, (ww // 2, hh // 2), interpolation=cv2.INTER_AREA)
    lq = cv2.GaussianBlur(half, (0, 0), s / 2)
    low = cv2.resize(lq, (ww, hh))
    q4 = cv2.resize(lq, (ww // 4, hh // 4), interpolation=cv2.INTER_AREA)
    lowe = cv2.resize(cv2.bilateralFilter(q4, 0, p["sigma"], s * .625), (ww, hh))
    r = reg[::2, ::2]
    lr = low[::2, ::2][r]
    now = dict(kY=np.percentile(lr[:, 0], p["knee"]), mCr=np.median(lr[:, 1]), mCb=np.median(lr[:, 2]))
    for k, v in now.items():
        st[k] = v if k not in st else .9 * st[k] + .1 * v
    nl = cv2.addWeighted(low, 1 - p["even"], lowe, p["even"], 0)
    # shine eases back into the face's own skin colour; it is never darkened to grey
    ex = np.maximum(nl[..., 0] - st["kY"], 0)
    a = np.minimum(ex / 35, 1) * p["shine"]
    out = np.empty_like(nl)
    keep = p["hf_keep"] * (1 - np.clip((ycc[..., 0] - st["kY"] - 8) / 30, 0, 1) * p["glint"])
    out[..., 0] = nl[..., 0] - ex * p["shine"] * .6
    out[..., 1] = nl[..., 1] * (1 - a) + st["mCr"] * a
    out[..., 2] = nl[..., 2] * (1 - a) + st["mCb"] * a
    out += (ycc - low) * keep[..., None]
    out = ycc + (out - ycc) * m[..., None]
    res = img.copy()
    res[y0:y1, x0:x1] = cv2.cvtColor(np.clip(out, 0, 255).astype(np.uint8), cv2.COLOR_YCrCb2BGR)
    return res


def soften_guest(img, amount):
    """Light smoothing for the guest's skin in clips (0.6 on episode 1)."""
    H, W = img.shape[:2]
    sm = cv2.resize(img, (W // 2, H // 2), interpolation=cv2.INTER_AREA)
    delta = cv2.bilateralFilter(sm, 0, 22, 3.5).astype(np.int16) - sm.astype(np.int16)
    q = cv2.resize(cv2.cvtColor(sm, cv2.COLOR_BGR2YCrCb), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)
    m = cv2.morphologyEx(cv2.inRange(q, (70, 138, 88), (245, 168, 125)), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 3), (W // 2, H // 2)).astype(np.int16)
    delta = (delta * ((m * int(amount * 256)) >> 8)[:, :, None]) >> 8
    return np.clip(img.astype(np.int16) + cv2.resize(delta, (W, H)), 0, 255).astype(np.uint8)


class Tracker:
    """Applies the look frame by frame, following the face without jitter."""

    def __init__(self, host="lenses", guest=0.0, strength=1.0):
        self.host, self.guest, self.strength, self.oval = host, guest, strength, None
        self.box, self.miss, self.n, self.st, self.hits = None, 0, 0, {}, 0

    def __call__(self, img):
        if self.guest:
            img = soften_guest(img, self.guest)
        if self.host == "none":
            return img
        if self.n % 2 == 0:
            b = host_face(img, self.host)
            if b:
                b = np.array(b, np.float32)
                jump = self.box is None or np.abs(b - self.box).max() > b[2] * .5
                self.box = b if jump else .7 * self.box + .3 * b
                self.miss = 0
            else:
                self.miss += 1
                if self.miss > 12:
                    self.box = None
        self.n += 1
        if self.box is None:
            return img
        self.hits += 1
        if self.host == "only":
            self.oval = o = face_oval(img, self.box)
            if o is None:
                return img
        return retouch(img, tuple(self.box), self.st, strength=self.strength, oval=self.oval)


def worker(src, out, first, count, W, H, fps, host, guest, strength):
    """Treat frames first..first+count of src. Two seconds of run-up settle the tracker."""
    cv2.setNumThreads(1)
    num, den = map(int, fps.split("/"))
    pre = min(first, round(2 * num / den))
    # an untagged HD file is bt709; ffmpeg would otherwise guess bt601 and shift the colour
    tag = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                   "stream=color_space", "-of", "csv=p=0", src], text=True).strip().strip(",")
    fix = ["-vf", "scale=in_color_matrix=bt709"] if tag in ("", "unknown") else []
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{max(0, (first - pre - .5) * den / num):.6f}",
                            "-i", src, *fix, "-frames:v", str(count + pre), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                           stdout=subprocess.PIPE)
    tmp = out + ".part.mkv"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                            "-r", fps, "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv",
                            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "10",
                            "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    t, n = Tracker(host, guest, strength), 0
    while True:
        buf = dec.stdout.read(W * H * 3)
        if len(buf) < W * H * 3:
            break
        img = t(np.frombuffer(buf, np.uint8).reshape(H, W, 3))
        n += 1
        if n == pre:
            t.hits = 0      # count only the frames that are kept
        if n > pre:
            enc.stdin.write(np.ascontiguousarray(img).data)
    enc.stdin.close()
    if enc.wait() or dec.wait() or n != count + pre:
        sys.exit(f"piece at frame {first}: {n - pre} of {count} frames")
    os.replace(tmp, out)
    print(n - pre, t.hits)


if __name__ == "__main__":
    a = sys.argv
    worker(a[1], a[2], int(a[3]), int(a[4]), int(a[5]), int(a[6]), a[7], a[8], float(a[9]), float(a[10]))
