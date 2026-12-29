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
_det = _lm = POINTS = None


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
    global POINTS
    POINTS = pts
    return cv2.convexHull(pts)[:, 0]


def yellow_lenses(img, b):
    """The host wears yellow lenses. True when this face does."""
    x, y, w, h = [int(v) for v in b]
    p = img[max(0, y + int(h * .15)):max(0, y + int(h * .55)), max(0, x):x + w]
    if p.size == 0:
        return False
    p = cv2.cvtColor(cv2.resize(p, (64, 32)), cv2.COLOR_BGR2YCrCb)
    # yellower than his own forehead, not only yellow: under a warm lamp a guest's whole face passes a fixed limit
    # (episode 2, 2026-12-29: the look landed on the guest for the full hour)
    f = img[max(0, y - int(h * .05)):max(1, y + int(h * .12)), max(0, x + int(w * .3)):x + int(w * .7)]
    ref = np.median(cv2.cvtColor(f, cv2.COLOR_BGR2YCrCb)[..., 2]) if f.size else 115
    return ((p[..., 2] < min(95, ref - 20)) & (p[..., 0] > 70)).mean() > 0.06


def host_face(img, host):
    """host: 'lenses' (default), 'only' (he is alone on screen, lenses or not),
    'left' or 'right' (his half of a two-speaker layout), 'all' (his own full-screen shot)."""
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


# the host in a conversation: shine off, colour warm and bronze, pores, lines, lips and lenses as recorded
BRONZE = dict(even=0.45, shine=0.88, knee=64, glint=0.9, hf_keep=0.92, sigma=20, Cr=1.5, Cb=-3.5)


def bronze(img, box, st, pts, strength=1.0, p=BRONZE):
    """Shine-free, warm skin for the host. Works only on skin inside his own outline."""
    x, y, w, h = [float(v) for v in box]
    o = cv2.convexHull(pts.astype(np.float32))[:, 0].copy()
    brow = y + h * .25                      # the landmarks stop short of the hairline, where most of the shine is
    up = o[:, 1] < brow
    o[up, 1] -= (brow - o[up, 1]) * .55
    cx = (o[:, 0].min() + o[:, 0].max()) / 2
    o[:, 0] = cx + (o[:, 0] - cx) * 1.03
    out = retouch(img, tuple(box), st, p=p, oval=o)
    x0, y0 = int(max(0, o[:, 0].min() - 8)), int(max(0, o[:, 1].min() - 8))
    x1, y1 = int(min(img.shape[1], o[:, 0].max() + 8)), int(min(img.shape[0], o[:, 1].max() + 8))
    a, b = img[y0:y1, x0:x1], out[y0:y1, x0:x1]
    hh, ww = a.shape[:2]
    m = np.zeros((hh // 2 + 1, ww // 2 + 1), np.uint8)
    at = lambda q: ((q - (x0, y0)) / 2).astype(np.int32)
    cv2.fillConvexPoly(m, cv2.convexHull(at(o)), 255)
    for lid, brow_ in ((KEEP[0], KEEP[1]), (KEEP[2], KEEP[3])):     # his lenses and eyes stay exactly as recorded
        c = pts[lid].mean(0)
        c = c + (c - pts[[33, 133, 362, 263]].mean(0)) * .12        # a lens sits a little outside the eye
        cv2.ellipse(m, tuple(int(v) for v in at(c + (0, w * .035))), (int(w * .19 / 2), int(w * .185 / 2)), 0, 0, 360, 0, -1)
    cv2.fillConvexPoly(m, cv2.convexHull(at(pts[[168, 122, 351, 131, 360, 98, 327, 2]])), 255)    # the nose goes with the face
    cv2.fillConvexPoly(m, cv2.convexHull(at(pts[KEEP[4]])), 0)
    m = cv2.GaussianBlur(m, (0, 0), w / 90).astype(np.float32) / 255
    q = cv2.resize(cv2.cvtColor(b, cv2.COLOR_BGR2YCrCb), (m.shape[1], m.shape[0]), interpolation=cv2.INTER_AREA).astype(np.float32)
    k = np.clip((q[..., 1] - 134) / 10, 0, 1) * np.clip((q[..., 2] - 86) / 8, 0, 1)
    k = cv2.resize(cv2.GaussianBlur(k, (0, 0), 2) * m, (ww, hh))[..., None] * strength
    m = cv2.resize(m, (ww, hh))[..., None] * strength
    f = cv2.cvtColor(b, cv2.COLOR_BGR2YCrCb).astype(np.float32) + np.array([0, p["Cr"], p["Cb"]], np.float32) * k
    g = cv2.cvtColor(np.clip(f + .5, 0, 255).astype(np.uint8), cv2.COLOR_YCrCb2BGR)
    res = img.copy()
    res[y0:y1, x0:x1] = np.clip(a + (g.astype(np.float32) - a) * m + .5, 0, 255).astype(np.uint8)
    return res


TONE=dict(Cr=153., Cb=113.8, Y=140.)   # his own skin in the best-lit shot (IMG_0830), so every shot sits near it


def tone(img, box, st, oval, amount=.6, learn=True):
    """Bring his face part of the way to one skin tone and one brightness, with a wide soft edge."""
    H, W = img.shape[:2]
    x, y, w, h = [float(v) for v in box]
    q = cv2.cvtColor(cv2.resize(img, (W // 4, H // 4), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2YCrCb)
    hard = np.zeros(q.shape[:2], np.uint8)
    cv2.fillConvexPoly(hard, (oval / 4).astype(np.int32), 1)
    sk = (hard > 0) & (cv2.inRange(q, (50, 128, 75), (245, 180, 136)) > 0)
    if sk.sum() < 80:
        return img
    v = np.median(q[sk].astype(np.float32), 0)
    if "tone" not in st:
        st["tone"] = v
    elif learn:
        st["tone"] = .96 * st["tone"] + .04 * v
    Y, Cr, Cb = st["tone"]
    dCr, dCb = np.clip((TONE["Cr"] - Cr) * amount, -9, 9), np.clip((TONE["Cb"] - Cb) * amount, -9, 9)
    dY = np.clip((TONE["Y"] - Y) * amount, -8, 26)
    # light falls wider than the face, so there is no edge to see; colour stays on skin
    lm = cv2.GaussianBlur(hard.astype(np.float32), (0, 0), max(4., w / 4 * .11))
    skin = cv2.inRange(q, (25, 128, 70), (250, 182, 137)).astype(np.float32) / 255
    cm = cv2.GaussianBlur(skin, (0, 0), 2.5) * lm
    lm, cm = (cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR) for m in (lm, cm))
    f = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb).astype(np.float32)
    n = f[..., 0] / 255
    f[..., 0] += dY * 4 * n * (1 - n) * lm
    f[..., 1] += dCr * cm
    f[..., 2] += dCb * cm
    return cv2.cvtColor(np.clip(f, 0, 255).astype(np.uint8), cv2.COLOR_YCrCb2BGR)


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


CLEAN = dict(spots=.68, texture=.95, colour=.55, shine=.35)
# landmark rings: right eye with brow, left eye with brow, lips, nostrils
KEEP = ([33, 7, 163, 144, 145, 153, 154, 155, 133, 173, 157, 158, 159, 160, 161, 246], [70, 63, 105, 66, 107, 55, 65, 52, 53, 46],
        [362, 382, 381, 380, 374, 373, 390, 249, 263, 466, 388, 387, 386, 385, 384, 398], [300, 293, 334, 296, 336, 285, 295, 282, 283, 276],
        [61, 146, 91, 181, 84, 17, 314, 405, 321, 375, 291, 409, 270, 269, 267, 0, 37, 39, 40, 185], [98, 97, 2, 326, 327, 294, 64])


def clean(img, box, st, oval, pts, strength=1., p=CLEAN, learn=True):
    """Clear skin that still reads as skin: spots and blotches go, pores, lines, beard, eyes and lips stay."""
    H, W = img.shape[:2]
    x, y, w, h = box
    x0, x1 = int(max(0, oval[:, 0].min() - .05 * w)), int(min(W, oval[:, 0].max() + .05 * w))
    y0, y1 = int(max(0, oval[:, 1].min() - .05 * w)), int(min(H, oval[:, 1].max() + .05 * w))
    if x1 - x0 < 80 or y1 - y0 < 80:
        return img
    src = img[y0:y1, x0:x1]
    hh, ww = src.shape[:2]
    f = 220. / w                                    # work at one size, whatever the framing
    q = cv2.cvtColor(cv2.resize(src, None, fx=f, fy=f, interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2YCrCb)
    at = lambda a: ((a - (x0, y0)) * f).astype(np.int32)
    m = np.zeros(q.shape[:2], np.uint8)
    cv2.fillConvexPoly(m, at(oval), 255)
    m = cv2.erode(m, np.ones((5, 5), np.uint8))
    for r in KEEP:
        k = np.zeros_like(m)
        cv2.fillConvexPoly(k, cv2.convexHull(at(pts[r])), 255)
        m[cv2.dilate(k, np.ones((5, 5), np.uint8)) > 0] = 0
    Q = cv2.GaussianBlur(q, (0, 0), 1.5).astype(np.float32)
    sk = (m > 0) & (cv2.inRange(q, (40, 130, 75), (250, 180, 136)) > 0)
    if sk.sum() < 200:
        return img
    v = np.array([np.percentile(Q[sk][:, 0], 55), np.median(Q[sk][:, 1]), np.median(Q[sk][:, 2]), np.percentile(Q[sk][:, 0], 82)])
    st["skin"] = v if "skin" not in st else (.94 * st["skin"] + .06 * v if learn else st["skin"])
    mid, mCr, mCb, hi = st["skin"]
    # hair and deep shadow drop out softly
    wide = cv2.GaussianBlur(Q[..., 0], (0, 0), 6)
    soft = cv2.GaussianBlur((m / 255.).astype(np.float32) * np.clip((Q[..., 0] - .42 * mid) / (.2 * mid), 0, 1) *
                            np.clip((Q[..., 1] - 129) / 6, 0, 1), (0, 0), 2.) * strength
    # the beard keeps every hair: from the cheeks down, only bright, smooth skin is touched
    n0, n1 = at(pts[2:3])[0].astype(np.float32), at(pts[152:153])[0].astype(np.float32)
    ax = (n1 - n0) / max(1., float(np.hypot(*(n1 - n0))))
    gy, gx = np.mgrid[0:q.shape[0], 0:q.shape[1]].astype(np.float32)
    L = max(1., float(np.hypot(*(n1 - n0))))
    t = ((gx - n0[0]) * ax[0] + (gy - n0[1]) * ax[1]) / L
    side = np.abs((gx - n0[0]) * ax[1] - (gy - n0[1]) * ax[0]) / L
    down = np.clip((t + .55) / .3, 0, 1) * np.maximum(np.clip((side - .22) / .12, 0, 1), np.clip((t - .12) / .1, 0, 1))
    g = q[..., 0].astype(np.float32)
    grain = cv2.GaussianBlur(np.abs(g - cv2.GaussianBlur(g, (0, 0), 1.6)), (0, 0), 4) / (mid / 130)
    bare = np.clip((Q[..., 0] - .8 * mid) / (.14 * mid), 0, 1) * np.clip((3.4 - grain) / 1.4, 0, 1)
    lit = np.clip((Q[..., 0] - .72 * mid) / (.14 * mid), 0, 1)
    tint = soft * cv2.GaussianBlur(1 - down * (1 - lit), (0, 0), 2.)
    soft = soft * cv2.GaussianBlur(1 - down * (1 - bare), (0, 0), 2.)
    small = cv2.GaussianBlur(q, (0, 0), .8)
    base = cv2.GaussianBlur(cv2.medianBlur(cv2.medianBlur(small, 13), 9), (0, 0), 1.5).astype(np.float32)
    d = base - small.astype(np.float32)
    d[..., 0] = np.clip(d[..., 0], -18, 18) * p["spots"]
    d[..., 1:] = np.clip(d[..., 1:], -14, 14) * .9
    d[..., 1] += (mCr - base[..., 1]) * p["colour"]
    d[..., 2] += (mCb - base[..., 2]) * p["colour"]
    ex = np.maximum(base[..., 0] - hi, 0)
    d[..., 0] -= ex * p["shine"]
    d[..., 0] *= soft
    d[..., 1:] *= tint[..., None]
    D = cv2.resize(d, (ww, hh), interpolation=cv2.INTER_CUBIC)
    M = cv2.resize(soft, (ww, hh))
    y8 = cv2.cvtColor(src, cv2.COLOR_BGR2YCrCb).astype(np.float32)
    fine = y8 - cv2.GaussianBlur(y8, (0, 0), 1 / f)
    out = y8 + D - fine * (1 - p["texture"]) * M[..., None]
    res = img.copy()
    res[y0:y1, x0:x1] = cv2.cvtColor(np.clip(out + .5, 0, 255).astype(np.uint8), cv2.COLOR_YCrCb2BGR)
    return res


class Tracker:
    """Applies the look frame by frame, following the face without jitter."""

    def __init__(self, host="lenses", guest=0.0, strength=1.0, cuts=(), frame=0, who=()):
        self.host, self.guest, self.strength = host, guest, strength
        self.cuts, self.frame, self.hits, self.thumb = set(cuts), frame, 0, None
        self.who, self.side = list(who), host       # who: [(first frame, 'all' | 'left' | 'right' | 'none')], from the edit
        self.fresh()

    def fresh(self):
        self.box, self.miss, self.n, self.st, self.oval, self.at, self.w = None, 0, 0, {}, None, None, None
        self.clear = self.top = self.was = None
        self.off = 0
        self.pts = None

    def __call__(self, img):
        if self.who:            # the edit says whose shot this is, so nothing is guessed and a guest is never touched
            self.side = [m for a, m in self.who if a <= self.frame][-1]
        if self.frame in self.cuts:
            self.fresh()            # a new shot has its own light
        elif self.host not in ("only", "none"):
            # a switch to the other speaker: let go at once, or his look lands on the guest for a second
            now = cv2.resize(img, (32, 18), interpolation=cv2.INTER_AREA).astype(np.float32)
            if self.thumb is not None and np.abs(now - self.thumb).mean() > 35:
                self.fresh()
            self.thumb = now
        self.frame += 1
        if self.guest:
            img = soften_guest(img, self.guest)
        if self.host == "none" or self.side == "none":
            return img
        if self.n % 2 == 0:
            b = host_face(img, self.side)
            if b:
                b = np.array(b, np.float32)
                jump = self.box is None or np.abs(b - self.box).max() > b[2] * .5
                self.box = b if jump else .7 * self.box + .3 * b
                self.miss = 0
            else:
                self.miss += 1
                if self.miss > 12 and self.host != "only":
                    self.box = None
        self.n += 1
        if self.box is None:
            return img
        if self.host != "only":
            new = POINTS if face_oval(img, self.box) is not None else None
            if new is not None:
                step = np.abs(new - self.pts).max() if self.pts is not None else 1e9
                # still face: steady the outline. moving face: follow it at once
                a = float(np.clip(step / (.04 * self.box[2]), .45, 1))
                self.pts = new if self.pts is None else self.pts + a * (new - self.pts)
            if self.pts is None:
                return img
            seen = new is not None and self.miss == 0
            self.w = (1. if seen else 0.) if self.w is None else float(np.clip(self.w + (1 if seen else -1) / 12, 0, 1))
            if self.w == 0:
                return img
            self.hits += 1
            return bronze(img, tuple(self.box), self.st, self.pts, self.strength * self.w)
        # alone on screen: when he turns to profile or the sun flares, carry the last outline along and fade
        o = face_oval(img, self.box) if self.miss == 0 else None
        # one bad outline in a run of good ones is a misread, not his face
        if o is not None and self.oval is not None and self.off < 10:
            was = self.oval + (self.box[:2] - self.at)
            if max(np.abs(o.min(0) - was.min(0)).max(), np.abs(o.max(0) - was.max(0)).max()) > .22 * self.box[2]:
                o, self.off = None, self.off + 1
        if o is not None:
            self.off = 0
            self.oval, self.at, self.pts = o, self.box[:2].copy(), POINTS
        good = o is not None
        if self.w is None:
            self.w = 1. if good else 0.
        else:
            self.w = float(np.clip(self.w + (1 if good else -1) / 16, 0, 1))
        # sun straight into the lens lifts the blacks and hides the skin: leave those frames as they are
        x, y, w, h = [int(max(0, v)) for v in self.box]
        g = img[y:y + h, x:x + w][::4, ::4]
        veil = float(np.percentile(g @ np.array([.114, .587, .299]), 5)) if g.size else 0.
        clear = float(np.clip((68 - veil) / 16, 0, 1))
        # a flare often lands on the brow first, while the beard is still dark: watch the upper half on its own
        top = float(np.percentile(g[:len(g) * 45 // 100] @ np.array([.114, .587, .299]), 5)) if len(g) > 4 else 0.
        if self.top is None:
            self.top = self.was = top
        burst, self.was = top - self.was > 18, top
        if burst or self.clear == 0:
            clear = min(clear, float(np.clip(1 - (top - self.top - 8) / 14, 0, 1)))
        if clear > .95:
            self.top = .95 * self.top + .05 * top
        if self.clear is None or burst:
            self.clear = clear                      # it arrives in one frame, so the retouch leaves in one
        else:
            self.clear = float(np.clip(clear, self.clear - 1 / 6, self.clear + 1 / 12))
        k = self.w * self.clear
        if k < .05 or self.oval is None:
            return img
        self.hits += 1
        o = (self.oval + (self.box[:2] - self.at)).astype(np.float32)
        img = tone(img, tuple(self.box), self.st, o, .7 * k, learn=clear > .95)
        return clean(img, tuple(self.box), self.st, o, self.pts + (self.box[:2] - self.at), self.strength * k, learn=clear > .95)


def worker(src, out, first, count, W, H, fps, host, guest, strength):
    """Treat frames first..first+count of src. Two seconds of run-up settle the tracker.
    An .mkv piece is near-lossless, for a later encode. An .mp4 piece is the finished picture."""
    cv2.setNumThreads(1)
    num, den = map(int, fps.split("/"))
    pre = min(first, round(2 * num / den))
    # an untagged HD file is bt709; ffmpeg would otherwise guess bt601 and shift the colour
    tag = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                   "stream=color_space", "-of", "csv=p=0", src], text=True).strip().strip(",")
    exact = "flags=accurate_rnd+full_chroma_int+full_chroma_inp"      # without it every frame lands 2 levels darker
    fix = ["-vf", "scale=" + ("in_color_matrix=bt709:" if tag in ("", "unknown") else "") + exact]
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{max(0, (first - pre - .05) * den / num):.6f}",
                            "-i", src, *fix, "-frames:v", str(count + pre), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                           stdout=subprocess.PIPE)
    final = out.endswith(".mp4")
    tmp = out + (".part.mp4" if final else ".part.mkv")
    q = ["-preset", "faster", "-crf", "16", "-profile:v", "high", "-video_track_timescale", str(num * 512)] if final \
        else ["-preset", "veryfast", "-crf", "10"]
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                            "-r", fps, "-i", "-", "-vf", f"scale=out_color_matrix=bt709:out_range=tv:{exact}",
                            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                            "-c:v", "libx264", "-threads", "1", *q,
                            "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    cuts = [int(x) for x in open(src + ".cuts").read().split()] if os.path.exists(src + ".cuts") else ()
    who = [(int(q.split()[0]), q.split()[1]) for q in open(src + ".host")] if os.path.exists(src + ".host") else ()
    t, n = Tracker(host, guest, strength, cuts, first - pre, who), 0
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
