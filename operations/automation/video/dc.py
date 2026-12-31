#!/usr/bin/env python3
"""One tool from Riverside export to finished, checked file.

  dc.py setup                         fetch models and fonts, install packages (once per container)
  dc.py captions in.srt out.srt       re-time and wrap captions to the house rules, fix known names
  dc.py draft JOB.json [ID ...]       rough cut in seconds, before any finishing: small file, plan, every join
  dc.py joins FILE.mp4                the frame before and after every cut in any finished file
  dc.py clip JOB.json [ID ...]        finish vertical clips: skin, captions, hook, sound, QC
  dc.py episode JOB.json [12:30 ...]  finish the full episode: skin, sound, podcast audio, QC
                                      with times: only 20 seconds from each, to look at before the long run
  dc.py frames JOB.json ID            rank cover frames, skin already applied; choose by eye
  dc.py cover JOB.json ID FRAME [DY]  vertical cover from a chosen frame
  dc.py thumb JOB.json FRAME.png      long-form thumbnail
  dc.py cards JOB.json                opening sting, end card and vertical end frame
  dc.py qc FILE.mp4 [--source SRC]    measure a finished file on its own

JOB.json is described in README.md. Everything is written under the job's "out" folder.
The bar is operations/PUBLICATION_QC.md; the measured part of it is qc() below.
"""
import glob
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(f"{HERE}/../../..")
HOME = os.environ.get("DC_HOME", os.path.expanduser("~/.dc-video"))
NIGHT, MOON, SOFT = (10, 14, 26), (240, 239, 232), (216, 185, 120)
SMALL = {"a", "an", "the", "of", "to", "and", "or", "in", "on", "at", "by", "for", "is", "it", "i", "my", "we",
         "that", "with", "as", "but", "so", "if", "our", "your", "this", "be", "are", "was", "from", "you"}
CAP_W, CAP_BOTTOM, HOOK_W = 790, 1474, 1000

GF = "https://raw.githubusercontent.com/google/fonts/main/ofl/"
MP = "https://storage.googleapis.com/mediapipe-models/"
ASSETS = {
    "face.tflite": MP + "face_detector/blaze_face_short_range/float16/1/blaze_face_short_range.tflite",
    "face_landmarker.task": MP + "face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "Fraunces-Italic.ttf": GF + "fraunces/Fraunces-Italic%5BSOFT%2CWONK%2Copsz%2Cwght%5D.ttf",
    "EBGaramond.ttf": GF + "ebgaramond/EBGaramond%5Bwght%5D.ttf",
    "EBGaramond-Italic.ttf": GF + "ebgaramond/EBGaramond-Italic%5Bwght%5D.ttf",
    "Inter.ttf": GF + "inter/Inter%5Bopsz%2Cwght%5D.ttf",
}


def run(*a, **k):
    return subprocess.run([str(x) for x in a], check=True, **k)


def ff(*a):
    run("ffmpeg", "-nostdin", "-v", "error", "-y", *a)


def probe(f):
    d = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", f]))
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in d["streams"] if s["codec_type"] == "audio"), None)
    p = dict(dur=float(d["format"]["duration"]), rate=int(a["sample_rate"]) if a else 0)
    if v:
        p.update(W=v["width"], H=v["height"], fps=v["r_frame_rate"], avg=v["avg_frame_rate"],
                 frames=int(v.get("nb_frames") or 0), trc=v.get("color_transfer", ""))
        if any(abs(sd.get("rotation", 0)) in (90, 270) for sd in v.get("side_data_list", [])):
            p["W"], p["H"] = p["H"], p["W"]
    return p


def setup():
    os.makedirs(f"{HOME}/fonts", exist_ok=True)
    try:
        import cairosvg, cv2, fontTools, mediapipe, PIL  # noqa: F401,E401
    except ImportError:
        run(sys.executable, "-m", "pip", "install", "-q", "opencv-python-headless", "mediapipe", "pillow",
            "numpy", "cairosvg", "fonttools")
    if subprocess.run("ldconfig -p | grep -q libEGL.so.1", shell=True).returncode:
        # mediapipe will not load without these
        run("apt-get", "update", "-q", stdout=subprocess.DEVNULL)
        run("apt-get", "install", "-y", "-q", "libegl1", "libgles2", stdout=subprocess.DEVNULL)
    for name, url in ASSETS.items():
        if not os.path.exists(f"{HOME}/{name}"):
            urllib.request.urlretrieve(url, f"{HOME}/{name}.part")
            os.replace(f"{HOME}/{name}.part", f"{HOME}/{name}")
    from fontTools.ttLib import TTFont
    from fontTools.varLib.instancer import instantiateVariableFont
    for fam, w in (("DCGaramondSB", 600), ("DCGaramondMD", 500)):
        out = f"{HOME}/fonts/{fam}.ttf"
        if os.path.exists(out):
            continue
        f = instantiateVariableFont(TTFont(f"{HOME}/EBGaramond.ttf"), {"wght": w})
        for rec in f["name"].names:
            if rec.nameID in (1, 4, 6, 16):
                rec.string = fam
            if rec.nameID in (2, 17):
                rec.string = "Regular"
        f["OS/2"].usWeightClass = 400
        f.save(out)
    print("ready:", HOME)


def font(name, size, axes=None):
    from PIL import ImageFont
    f = ImageFont.truetype(f"{HOME}/{name}", size)
    if axes:
        f.set_variation_by_axes(axes)
    return f


def fraunces(size, weight):
    return font("Fraunces-Italic.ttf", size, [0, 0, 72, weight])


# ---------------------------------------------------------------- captions

def cap_width(t, _c={}):
    # ASS "Fontsize 60" is line height, not em size; scale by the face's own metrics
    if "f" not in _c:
        from fontTools.ttLib import TTFont
        tt = TTFont(f"{HOME}/fonts/DCGaramondSB.ttf")
        box = tt["OS/2"].usWinAscent + tt["OS/2"].usWinDescent
        _c["f"], _c["k"] = font("fonts/DCGaramondSB.ttf", 200), 60 * tt["head"].unitsPerEm / box / 200
    return _c["f"].getlength(t) * _c["k"]


def read_srt(path):
    cues = []
    for b in re.split(r"\n\s*\n", open(path, encoding="utf-8-sig").read().replace("\r", "").strip()):
        ln = b.split("\n")
        i = next((k for k, l in enumerate(ln) if "-->" in l), None)
        if i is None:
            continue
        s, e = [sum(float(x) * m for x, m in zip(t.strip().replace(",", ".").split(":"), (3600, 60, 1)))
                for t in ln[i].split("-->")]
        cues.append((s, e, " ".join(x.strip() for x in ln[i + 1:] if x.strip())))
    return cues


def write_srt(cues, path):
    ts = lambda t: f"{int(t // 3600):02}:{int(t // 60 % 60):02}:{int(t % 60):02},{int(round(t % 1 * 1000)) % 1000:03}"
    with open(path, "w", encoding="utf-8") as f:
        for i, (s, e, lines) in enumerate(cues, 1):
            f.write(f"{i}\n{ts(s)} --> {ts(e)}\n" + "\n".join(lines) + "\n\n")


def fix_terms(t):
    terms = {k: v for k, v in json.load(open(f"{HERE}/terms.json")).items() if k != "_about"}
    for k in sorted(terms, key=len, reverse=True):
        t = re.sub(rf"\b{re.escape(k)}\b", terms[k], t, flags=re.I)
    t = t.replace("...", "…").replace("--", ", ").replace("\u2014", ", ").replace(" ,", ",")
    t = re.sub(r"(^|[\s(])\"", r"\1“", t).replace('"', "”")
    return re.sub(r"(^|[\s(])'", r"\1‘", t).replace("'", "’")


def two_lines(words):
    """Best wrap of a cue into one or two lines, or None when it does not fit."""
    one = " ".join(words)
    if cap_width(one) <= CAP_W:
        return [one]
    best = None
    for i in range(1, len(words)):
        a, b = " ".join(words[:i]), " ".join(words[i:])
        wa, wb = cap_width(a), cap_width(b)
        if max(wa, wb) > CAP_W:
            continue
        cost = abs(wa - wb) + (300 if words[i - 1].lower().strip(",.") in SMALL else 0) \
            - (200 if words[i - 1][-1] in ",;:.?!" else 0)
        if best is None or cost < best[0]:
            best = (cost, [a, b])
    return best and best[1]


def recaption(cues):
    """Whole sentences where they fit, broken at punctuation, never after a small word."""
    words = []
    for s, e, text in cues:
        w = fix_terms(text).split()
        total = sum(len(x) + 1 for x in w) or 1
        t = s
        for x in w:
            d = (e - s) * (len(x) + 1) / total
            words.append((t, t + d, x))
            t += d
    out, cur = [], []

    def flush(n):
        nonlocal cur
        head, cur = cur[:n], cur[n:]
        if head:
            out.append([head[0][0], head[-1][1], two_lines([w[2] for w in head])])
    for w in words:
        if cur and w[0] - cur[-1][1] > .7:
            flush(len(cur))
        cur.append(w)
        while two_lines([x[2] for x in cur]) is None:
            n = len(cur) - 1
            cut = next((i for i in range(n, n // 2, -1) if cur[i - 1][2][-1] in ",;:"), None) \
                or next((i for i in range(n, 1, -1) if cur[i - 1][2].lower() not in SMALL), n)
            flush(cut)
        if cur[-1][2].rstrip("”’")[-1:] in ".?!…":
            flush(len(cur))
    flush(len(cur))
    for i, c in enumerate(out):   # hold each cue a breath, never into the next
        nxt = out[i + 1][0] if i + 1 < len(out) else c[1] + .35
        c[1] = max(c[1], min(nxt, c[1] + .35))
    return out


def write_ass(cues, path, handle=None):
    """handle: (length of the clip, y). "@dreamcoherence" for the first and last three seconds
    (strategy/BRAND_PRESENCE.md). Drawn here, not as another looped picture: that froze the opening second."""
    ts = lambda t: f"{int(t // 3600)}:{int(t // 60 % 60):02}:{t % 60:05.2f}"
    with open(path, "w", encoding="utf-8") as f:
        f.write("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n"
                "ScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, "
                "SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, "
                "Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
                "Style: DC,DCGaramondSB,60,&H00FFFFFF,&H00FFFFFF,&H201A0E0A,&H60000000,0,0,0,0,100,100,0.3,0,1,"
                f"2.6,1.4,2,40,60,{1920 - CAP_BOTTOM},1\n"
                "Style: Name,DCGaramondMD,52,&H26E2EEF4,&H26E2EEF4,&H701A0E0A,&H70000000,0,0,0,0,100,100,0.6,0,1,"
                "1.6,1,5,0,0,0,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, "
                "MarginL, MarginR, MarginV, Effect, Text\n")
        for s, e, lines in cues:
            f.write(f"Dialogue: 0,{ts(s)},{ts(e)},DC,,0,0,0,,{{\\blur0.4}}" + "\\N".join(lines) + "\n")
        for s, e in ((0, 3), (handle[0] - 3, handle[0])) if handle else ():
            f.write(f"Dialogue: 1,{ts(s)},{ts(e)},Name,,0,0,0,,{{\\pos(540,{handle[1]})\\fad(400,400)\\blur1.2}}@dreamcoherence\n")


def caption_problems(cues):
    bad = []
    text = " ".join(" ".join(c[2]) for c in cues)
    for i, (s, e, lines) in enumerate(cues):
        t = " ".join(lines)
        prev = " ".join(cues[i - 1][2]) if i else "."
        if prev.rstrip("”’")[-1:] in ".?!" and t[:1].islower():
            bad.append(f"{s:.1f}s sentence starts in lower case: {t[:40]}")
        if len(t) / max(e - s, .1) > 24:
            bad.append(f"{s:.1f}s too fast to read ({len(t) / (e - s):.0f} characters a second): {t[:40]}")
    for m in re.finditer(r"\b(\w+) \1\b|\b(um|uh|erm|hmm)\b", text, re.I):
        bad.append(f"check the words: …{text[max(0, m.start() - 20):m.end() + 20]}…")
    if text and text.rstrip("”’")[-1] not in ".?!…":
        bad.append("does not end on a finished sentence")
    return bad


# ---------------------------------------------------------------- hook, covers, cards

def hook(text, out, top=None):
    """Transparent 1080-wide strip, white Fraunces Italic with a soft Night halo. Returns (top, height)."""
    from PIL import Image, ImageDraw, ImageFilter
    f = font("Fraunces-Italic.ttf", 99, [100, 0, 72, 600])
    words, lines = text.split(), [text]
    if f.getlength(text) > HOOK_W:
        lines = min(([" ".join(words[:i]), " ".join(words[i:])] for i in range(1, len(words))),
                    key=lambda p: max(map(f.getlength, p)))
        if max(map(f.getlength, lines)) > HOOK_W:
            sys.exit(f"hook too long for two lines: {text}")
    lh, top = 112, top or (330 if len(lines) == 1 else 300)
    H = lh * len(lines) + 34

    def mask(stroke):
        m = Image.new("L", (1080, H), 0)
        d = ImageDraw.Draw(m)
        for i, l in enumerate(lines):
            d.text(((1080 - f.getlength(l)) / 2, 14 + i * lh), l, font=f, fill=255, stroke_width=stroke, stroke_fill=255)
        return m
    img = Image.new("RGBA", (1080, H), NIGHT + (0,))
    for m in (mask(2).filter(ImageFilter.GaussianBlur(8)).point(lambda v: int(v * .9)),
              mask(3).filter(ImageFilter.GaussianBlur(1.5))):
        layer = Image.new("RGBA", (1080, H), NIGHT + (0,))
        layer.putalpha(m)
        img = Image.alpha_composite(img, layer)
    t = Image.new("RGBA", (1080, H), (255, 255, 255, 0))
    t.putalpha(mask(0))
    Image.alpha_composite(img, t).save(out)
    x = int((1080 - max(map(f.getlength, lines))) / 2)
    return [x, top + 14, 1080 - x, top + 14 + lh * len(lines)]


def tracked(d, text, y, f, fill, W, track=6):
    ws = [d.textlength(c, font=f) for c in text]
    x = (W - sum(ws) - track * (len(text) - 1)) / 2
    for c, w in zip(text, ws):
        d.text((x, y), c, font=f, fill=fill)
        x += w + track


def night_fade(im, y0, y1, peak):
    from PIL import Image, ImageDraw
    g = Image.new("L", im.size, 0)
    d = ImageDraw.Draw(g)
    for y in range(y0, im.height):
        d.line([(0, y), (im.width, y)], fill=peak if y >= y1 else int(peak * ((y - y0) / (y1 - y0)) ** 1.5))
    return Image.composite(Image.new("RGB", im.size, NIGHT), im, g)


def cover(frame, title, out, dy=0, label="DREAM COHERENCE CONVERSATIONS"):
    from PIL import Image, ImageDraw
    src = Image.open(frame).convert("RGB").resize((1080, 1920))
    im = Image.new("RGB", (1080, 1920), NIGHT)
    im.paste(src.crop((0, dy, 1080, 1330 + dy)), (0, 0))
    im = night_fade(im, 1170, 1330, 255)
    d, f = ImageDraw.Draw(im), fraunces(96, 380)
    lines = [x.strip() for x in title.split("|")]
    if len(lines) == 1 and f.getlength(title) > 880:
        w = title.split()
        lines = min(([" ".join(w[:i]), " ".join(w[i:])] for i in range(1, len(w))),
                    key=lambda p: max(map(f.getlength, p)))
    if max(map(f.getlength, lines)) > 960:
        sys.exit("cover title too long; use three to five words")
    y = 1330 + max(0, (340 - 69 - 112 * len(lines)) // 2)      # inside the 3:4 grid crop
    tracked(d, label, y, font("Inter.ttf", 25, [14, 500]), SOFT, 1080)
    for i, l in enumerate(lines):
        d.text(((1080 - d.textlength(l, font=f)) / 2, y + 69 + 112 * i), l, font=f, fill=MOON)
    im.save(out, quality=94)


def thumb(frame, title, number, out):
    from PIL import Image, ImageDraw
    if len(title.split()) > 5:
        print("note: thumbnail titles are five words or fewer")
    im = night_fade(Image.open(frame).convert("RGB").resize((1920, 1080)), 560, 800, 235)
    d, size = ImageDraw.Draw(im), 124
    while fraunces(size, 400).getlength(title) > 1660:
        size -= 4
    f = fraunces(size, 400)
    tracked(d, f"DREAM COHERENCE CONVERSATIONS · {number}", 790, font("Inter.ttf", 30, [14, 500]), SOFT, 1920)
    d.text(((1920 - d.textlength(title, font=f)) / 2, 850), title, font=f, fill=MOON)
    im.resize((1280, 720), Image.LANCZOS).save(out, quality=95)


def cards(job):
    """Sting (5 s), end card (20 s, for the YouTube end screen) and vertical end frame (1.5 s)."""
    import cairosvg
    from PIL import Image, ImageDraw, ImageFont
    out = f"{job['out']}/brand"
    os.makedirs(out, exist_ok=True)

    def mark(size):     # always the master path
        svg = re.sub(r"<rect[^>]*/>", "", open(f"{REPO}/assets/DC_mark_master.svg").read(), count=1)
        return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=size, output_height=size)))

    def card(W, H, cy, size, label_y, rows):
        im = Image.new("RGB", (W, H), NIGHT)
        m = mark(size)
        im.paste(m, ((W - size) // 2, cy - size // 2), m)
        d = ImageDraw.Draw(im)
        tracked(d, "DREAM COHERENCE", label_y, font("Inter.ttf", 27, [14, 500]), SOFT, W, 10)
        for y, text, f in rows:
            d.text((W / 2, y), text, font=f, fill=MOON, anchor="ms")
        return im
    ital = font("EBGaramond-Italic.ttf", 54, [500])
    sting = card(1920, 1080, 352, 335, 525, [(690, "Conversations", fraunces(134, 300)),
                                             (820, f"with {job['guest_first']}", ital)] if job.get("guest_first")
                 else [(690, "Conversations", fraunces(134, 300))])
    end = card(1920, 1080, 416, 420, 605, [(725, "Live the dream awake", ital)])
    d = ImageDraw.Draw(end)      # strategy/BRAND_PRESENCE.md section 1
    d.text((960, 812), "@dreamcoherence", font=ImageFont.truetype(f"{HOME}/fonts/DCGaramondMD.ttf", 38), fill="#D2CDC4", anchor="ms")
    tall = card(1080, 1920, 900, 460, 1115, [])
    for name, im, dur in (("sting", sting, 5), ("endcard", end, 20), ("endframe", tall, 1.5)):
        im.save(f"{out}/{name}.png")
        fade = f"fade=in:st=0:d=0.6,fade=out:st={dur - .6}:d=0.6" if dur > 2 else "fade=in:st=0:d=0.4"
        ff("-loop", 1, "-framerate", 30, "-t", dur, "-i", f"{out}/{name}.png", "-f", "lavfi", "-t", dur, "-i",
           "anullsrc=r=48000:cl=stereo", "-vf", fade, "-c:v", "libx264", "-crf", 14, "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-shortest", f"{out}/{name}.mp4")
    print(out)


# ---------------------------------------------------------------- render

def treat(src, work, host, guest, strength=1.0, piece=None, final=False):
    """Skin pass in parallel pieces. Finished pieces are kept, so a stopped run resumes.
    final: the pieces are the finished picture, joined later without another encode."""
    ext = "mp4" if final else "mkv"
    p, n = probe(src), os.cpu_count() or 4
    if p["fps"] != p["avg"] or p["trc"] in ("arib-std-b67", "smpte2084"):
        sys.exit(f"{src}: variable frame rate or HDR. Import it to Riverside and use the export.")
    if host == "none" and not guest:
        return src
    os.makedirs(work, exist_ok=True)
    key = f"{os.path.getsize(src)} {os.path.getmtime(src)} {host} {guest} {strength} " + hashlib.md5(open(f"{HERE}/look.py", "rb").read()).hexdigest() + (open(src + ".host").read() if os.path.exists(src + ".host") else "")
    if not os.path.exists(f"{work}/key") or open(f"{work}/key").read() != key:
        for f in glob.glob(f"{work}/p[0-9]*.m*"):
            os.remove(f)
        open(f"{work}/key", "w").write(key)
    size = piece or -(-p["frames"] // n)
    jobs = [(i, min(size, p["frames"] - i)) for i in range(0, p["frames"], size)]
    todo = [j for j in jobs if not os.path.exists(f"{work}/p{j[0]:07}.{ext}")]
    live, failed = [], False
    while todo or live:
        while todo and len(live) < n:
            i, c = todo.pop(0)
            live.append((i, c, subprocess.Popen(
                [sys.executable, f"{HERE}/look.py", src, f"{work}/p{i:07}.{ext}", str(i), str(c), str(p["W"]), str(p["H"]),
                 p["fps"], host, str(guest), str(strength)], stdout=subprocess.PIPE, stderr=open(f"{work}/log{i}", "w"), text=True)))
        i, c, proc = live.pop(0)
        so = proc.communicate()[0].split()
        if proc.returncode:
            failed = True
            print(f"piece {i} failed: {open(f'{work}/log{i}').read()[-400:]}")
        else:
            open(f"{work}/hits{i}", "w").write(so[-1])
    if failed:
        sys.exit("skin pass incomplete; run again to finish the missing pieces")
    hits = sum(int(open(f"{work}/hits{i}").read()) for i, _ in jobs)
    print(f"  skin on {min(1, hits / p['frames']):.0%} of frames")
    if host != "none" and hits < .2 * p["frames"]:
        print("  WARNING: his face was rarely found. If he is alone on screen use \"host\": \"only\"; "
              "in a two-speaker layout without the yellow lenses use \"left\" or \"right\".")
    with open(f"{work}/list", "w") as f:
        f.writelines(f"file 'p{i:07}.{ext}'\n" for i, _ in jobs)
    return f"{work}/list"


def loud(src, target):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-i", src, "-vn", "-af",
                        f"loudnorm=I={target}:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    return (f"loudnorm=I={target}:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
            f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:"
            "linear=true,aresample=48000")


def join(src, video, out, target=-14):
    """Finished pieces and levelled sound into one file. The picture is copied, never encoded again."""
    ff("-f", "concat", "-safe", "0", "-i", video, "-i", src, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
       "-af", loud(src, target), "-c:a", "aac", "-b:a", "256k", "-ar", 48000, "-movflags", "+faststart", out)


def render(src, video, out, ass=None, hookpng=None, hook_top=0, hook_s=0, target=-14, crf=17):
    p = probe(src)
    inp = (["-r", p["fps"], "-f", "concat", "-safe", "0"] if video.endswith("list") else []) + ["-i", video, "-i", src]
    chain, last = [], "[0:v]"
    if hookpng:
        inp += ["-loop", 1, "-framerate", p["fps"], "-t", hook_s, "-i", hookpng]
        chain += [f"[2:v]format=rgba,fade=t=out:st={hook_s - .3}:d=0.3:alpha=1[h]",
                  f"{last}[h]overlay=0:{hook_top}:eof_action=pass[v1]"]
        last = "[v1]"
    if ass:
        chain += [f"{last}ass={ass}:fontsdir={HOME}/fonts[v2]"]
        last = "[v2]"
    chain += [f"{last}scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]"]
    ff(*inp, "-filter_complex", ";".join(chain), "-map", "[v]", "-map", "1:a", "-frames:v", p["frames"],
       "-af", loud(src, target), "-c:v", "libx264", "-preset", "medium", "-crf", crf, "-profile:v", "high",
       "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
       "-c:a", "aac", "-b:a", "256k", "-ar", 48000, "-movflags", "+faststart", out)


def load(path):
    global CAP_BOTTOM
    job = json.load(open(path))
    CAP_BOTTOM = job.get("cap_bottom", CAP_BOTTOM)      # 1550 at most: below that the apps draw their own words
    base = os.path.dirname(os.path.abspath(path))
    job["out"], job["base"] = os.path.join(base, job.get("out", ".")), base
    for c in job.get("clips", []) + ([job["episode"]] if "episode" in job else []):
        for k in ("src", "srt"):
            if c.get(k):
                c[k] = os.path.join(base, c[k])
    os.makedirs(job["out"], exist_ok=True)
    return job


def get(job, cid):
    c = next((c for c in job["clips"] if c["id"] == cid), None)
    return c or sys.exit(f"no clip {cid} in the job file")


def look_for(job, c):
    return (c.get("host", job.get("host", "lenses")), float(c.get("guest_smooth", 0)),
            float(c.get("skin", job.get("skin", 1))))


def assemble(job, c, W):
    """Join pieces of raw exports named in "cut" and carry their captions onto the new timeline."""
    base, cues, joints, at, inp, chain = job["base"], [], [], 0, [], []
    key = json.dumps([c.get("voice"), VOICE] + [[k, os.path.getmtime(os.path.join(base, k["src"]))] for k in c["cut"]])
    p0, n, overs = probe(os.path.join(base, c["cut"][0]["src"])), len(c["cut"]), []
    for i, k in enumerate(c["cut"]):
        a, b = float(k["from"]), float(k["to"])
        inp += ["-ss", a, "-t", b - a, "-i", os.path.join(base, k["src"])]
        d = round((b - a) * eval_fps(p0["fps"])) / eval_fps(p0["fps"])
        near = "crop=trunc(iw*0.446)*2:trunc(ih*0.446)*2:(iw-ow)/2:(ih-oh)*0.3," if k.get("tight") else ""
        size = f"fps={p0['fps']},{near}scale={p0['W']}:{p0['H']}:flags=lanczos,setsar=1"
        o = k.get("over")
        shot = f"[b{i}]" if o else f"[v{i}]"
        chain.append(f"[{i}:v]{size},{lift(k.get('light', 0))}trim=duration={d},setpts=PTS-STARTPTS{shot};"
                     f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,{VOICE if c.get('voice') else ''}apad,atrim=duration={d},"
                     f"afade=t=in:d=0.04:curve=qsin,afade=t=out:st={d - .04}:d=0.04:curve=qsin[a{i}];")
        if o:       # another real picture over his words: seconds into this piece, and how long it stays
            s, length = float(o.get("at", 0)), float(o["length"])
            if s + length > d + .02:
                sys.exit(f"{c['id']}: the picture over {a} to {b} runs past the piece")
            overs.append(["-ss", o["from"], "-t", length + .2, "-i", os.path.join(base, o["src"])])
            chain.append(f"[{n + len(overs) - 1}:v]fps={p0['fps']},scale={p0['W']}:{p0['H']}:force_original_aspect_ratio=increase,"
                         f"crop={p0['W']}:{p0['H']},setsar=1,setpts=PTS-STARTPTS+{s}/TB[o{i}];"
                         f"[b{i}][o{i}]overlay=enable='between(t,{s},{s + length - .001})':eof_action=pass[v{i}];")
            joints += [round((at + s) * eval_fps(p0["fps"])), round((at + s + length) * eval_fps(p0["fps"]))]
        for s, e, text in read_srt(os.path.join(base, k["srt"])) if k.get("srt") else []:
            if s < b - .1 and e > a + .1:
                if s < a - .3 or e > b + .3:
                    sys.exit(f"{c['id']}: the cut {a} to {b} splits the caption at {s:.2f}s: {text}")
                cues.append((at + max(0, s - a), at + min(d, e - a), text))
        joints.append(round(at * eval_fps(p0["fps"])))
        at += d
    joints = sorted(set(joints))
    if not (os.path.exists(f"{W}/cut.mov") and os.path.exists(f"{W}/cut.key") and open(f"{W}/cut.key").read() == key):
        ff(*inp, *[x for o in overs for x in o], "-filter_complex", "".join(chain) + "".join(f"[v{i}][a{i}]" for i in range(n)) +
           f"concat=n={n}:v=1:a=1[v][a]", "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", 10,
           "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", f"{W}/cut.mov")
        with open(f"{W}/cut.mov.cuts", "w") as f:   # first frame of each shot, for look.py
            f.write(" ".join(str(x) for x in joints[1:]))
        open(f"{W}/cut.key", "w").write(key)        # same cut again: keep it, and the finished skin with it
    write_srt([(s, e, [t]) for s, e, t in cues], f"{W}/cut.srt")
    c.update(src=f"{W}/cut.mov", srt=f"{W}/cut.srt")


# the voice of the dark room films: a little body, less box, softer s, gentle levelling
VOICE = ("highpass=f=75,afftdn=nr=8:nf=-45:tn=1,equalizer=f=140:t=q:w=1:g=2,equalizer=f=360:t=q:w=1.1:g=-2,"
         "equalizer=f=3400:t=q:w=1:g=1.5,deesser=i=0.25,acompressor=threshold=-24dB:ratio=2:attack=12:release=180:makeup=1,")


def lift(amount):
    """Raise the mid-tones of a backlit piece (0.07 is plenty). Black, white and colour balance stay put."""
    return f"curves=all='0/0 0.35/{.35 + amount:.3f} 1/1'," if amount else ""


def eval_fps(r):
    a, b = r.split("/")
    return int(a) / int(b)


def plan_notes(job, c):
    """What the cut list itself can show before anything is rendered."""
    notes, seen = [], []
    for i, k in enumerate(c["cut"], 1):
        o = k.get("over")
        if o:
            notes += [f"piece {i}: the picture over his words has no \"{w}\"" for w in ("why", "source") if not o.get(w)]
        for kind, x, a, b in [("his picture", k, float(k["from"]), float(k["to"]))] + \
                ([("the picture over his words", o, float(o["from"]), float(o["from"]) + float(o["length"]))] if o else []):
            f = os.path.normpath(os.path.join(job["base"], x["src"]))
            notes += [f"piece {i}: {kind} was already used in piece {j}, {os.path.basename(f)} {max(a, s):.1f}s to {min(b, e):.1f}s"
                      for j, g, s, e in seen if g == f and a < e - .04 and b > s + .04]
            seen.append((i, f, a, b))
    return notes


def draft(job, c):
    """The cut before the finish: judge the order, the pictures and the joins while a change still costs seconds."""
    if not c.get("cut"):
        return print(f"clip {c['id']}: no \"cut\" list, nothing to draft")
    W, D = f"{job['out']}/work/{c['id']}", f"{job['out']}/draft"
    os.makedirs(W, exist_ok=True)
    os.makedirs(D, exist_ok=True)
    print(f"draft {c['id']}: {c['title']}")
    for x in plan_notes(job, c):
        print("  look:", x)
    assemble(job, c, W)
    ff("-i", c["src"], "-vf", "scale=-2:960", "-c:v", "libx264", "-preset", "veryfast", "-crf", 26, "-pix_fmt", "yuv420p",
       "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", f"{D}/{c['id']}.mp4")
    n = joins(c["src"], f"{D}/{c['id']}-joins.jpg", cut_frames(c["src"]))
    print(f"  {D}/{c['id']}.mp4, {n} joins on the sheet")


def finish_clip(job, c):
    cid, W = c["id"], f"{job['out']}/work/{c['id']}"
    os.makedirs(W, exist_ok=True)
    print(f"clip {cid}: {c['title']}")
    if c.get("cut"):
        assemble(job, c, W)
    cues = recaption(read_srt(c["srt"])) if not c.get("captions_final") else \
        [[s, e, two_lines(t.split()) or sys.exit(f"caption too long at {s}s")] for s, e, t in read_srt(c["srt"])]
    p = probe(c["src"])     # founder, 2026-12-31: our name at the opening and the close, never pushed
    write_ass(cues, f"{W}/captions.ass", job.get("handle", True) and (p["frames"] / eval_fps(p["fps"]), c.get("handle_y", 300)))
    write_srt(cues, f"{job['out']}/{cid}.srt")
    box, secs = None, float(c.get("hook_seconds", 5))
    if c.get("hook"):
        box = hook(c["hook"], f"{W}/hook.png", c.get("hook_y"))
    v = treat(c["src"], f"{W}/skin", *look_for(job, c))
    out = f"{job['out']}/{job.get('prefix', 'dcc')}-{cid}.mp4"
    render(c["src"], v, out, f"{W}/captions.ass", c.get("hook") and f"{W}/hook.png", box and box[1] - 14, secs)
    return qc(out, c["src"], cues, box and (box, secs), f"{job['out']}/qc/{cid}")


def sample_episode(job, at, secs=20):
    """The episode's own finish on its hardest moments, before an hour of rendering is spent on a wrong look."""
    e, W = job["episode"], f"{job['out']}/sample"
    os.makedirs(W, exist_ok=True)
    p, ok = probe(e["src"]), True
    fps = eval_fps(p["fps"])
    for t in at:
        s = 0
        for x in t.split(":"):
            s = s * 60 + float(x)
        first, name = round(s * fps), t.replace(":", "-")
        if first >= p["frames"]:
            sys.exit(f"{t} is past the end of the episode")
        f = f"{W}/{name}-source.mov"
        ff("-ss", f"{first / fps:.4f}", "-t", secs, "-i", e["src"], "-c:v", "libx264", "-preset", "veryfast", "-crf", 10,
           "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", f)
        for ext in (".cuts", ".host"):      # what the edit says about each shot, moved onto the sample's own clock
            if os.path.exists(f + ext):
                os.remove(f + ext)
            if not os.path.exists(e["src"] + ext):
                continue
            if ext == ".cuts":
                got = [int(x) - first for x in open(e["src"] + ext).read().split()]
                text = " ".join(str(x) for x in got if 0 < x < secs * fps)
            else:
                rows = [q.split() for q in open(e["src"] + ext) if q.strip()]
                now = [r for r in rows if int(r[0]) <= first][-1:]
                text = "".join(f"{max(0, int(r[0]) - first)} {r[1]}\n" for r in now + [r for r in rows if first < int(r[0]) < first + secs * fps])
            open(f + ext, "w").write(text)
        v = treat(f, f"{W}/{name}", e.get("host", job.get("host", "lenses")), float(e.get("guest_smooth", 0)),
                  float(e.get("skin", job.get("skin", 1))))
        render(f, v, f"{W}/{name}.mp4")
        ok &= qc(f"{W}/{name}.mp4", f, None, None, f"{W}/qc/{name}")
    print(f"  look at the sheets in {W}/qc: faces before and after, and the guest's must not have changed")
    return ok


def finish_episode(job):
    e = job["episode"]
    v = treat(e["src"], f"{job['out']}/work/episode", e.get("host", job.get("host", "lenses")),
              float(e.get("guest_smooth", 0)), float(e.get("skin", job.get("skin", 1))), piece=1440, final=True)
    out = f"{job['out']}/{job.get('prefix', 'dcc')}-full.mp4"
    (join if v.endswith("list") else render)(e["src"], v, out)
    ff("-i", e["src"], "-vn", "-af", loud(e["src"], -16), "-ar", 48000, "-c:a", "libmp3lame", "-b:a", "192k",
       out.replace(".mp4", "-podcast.mp3"))
    return qc(out, e["src"], None, None, f"{job['out']}/qc/full")


# ---------------------------------------------------------------- the measured part of the triple check

def cut_frames(src):
    """First frame of each shot: from the cut list when there is one, otherwise found in the picture."""
    if os.path.exists(src + ".cuts"):
        return [int(x) for x in open(src + ".cuts").read().split()]
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", src, "-an", "-vf", "scale=320:-2,select='gt(scene,0.25)',showinfo",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    return [round(float(t) * eval_fps(probe(src)["fps"])) for t in re.findall(r"pts_time:\s*([\d.]+)", r)]


def joins(f, out, at):
    """One sheet: the last frame of each shot beside the first frame of the next, at about phone size."""
    from PIL import Image, ImageDraw
    fps, pairs = eval_fps(probe(f)["fps"]), []
    for n in at:
        two = [grab(f, (n - back) / fps) for back in (1.25, .25)]
        if all(two):
            pairs.append((n / fps, two))
    if not pairs:
        return 0
    w = 240 if pairs[0][1][0].height > pairs[0][1][0].width else 400
    h = round(pairs[0][1][0].height * w / pairs[0][1][0].width)
    cols = min(3, len(pairs))
    cw, ch = 2 * w + 24, h + 30
    sheet = Image.new("RGB", (cw * cols, ch * -(-len(pairs) // cols)), "white")
    d = ImageDraw.Draw(sheet)
    for i, (t, two) in enumerate(pairs):
        x, y = i % cols * cw, i // cols * ch
        d.text((x + 4, y + 8), f"{int(t // 60)}:{t % 60:05.2f}", fill="black")
        for j, im in enumerate(two):
            sheet.paste(im.resize((w, h)), (x + 4 + j * (w + 2), y + 26))
    sheet.save(out, quality=88)
    return len(pairs)


def grab(src, t, vf=None):
    from PIL import Image
    d = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{max(0, t):.3f}", "-i", src, "-frames:v", "1",
                        *(["-vf", vf] if vf else []), "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True).stdout
    return Image.open(io.BytesIO(d)).convert("RGB") if d else None


def picture_offset(src, f, fps, at, n=60, k=6):
    """Frames by which the finished picture runs behind (+) or ahead (-) of its source at a given second,
    read from movement, so colour, skin and captions do not matter. None when nothing moves."""
    import numpy as np

    def moves(p):
        r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{at:.3f}", "-i", p, "-frames:v", str(n), "-vf",
                            f"fps={fps},crop=iw*0.7:ih*0.4:iw*0.15:ih*0.2,scale=160:120,format=gray", "-f", "rawvideo", "-"],
                           capture_output=True).stdout
        return np.diff(np.frombuffer(r, np.uint8).reshape(-1, 120, 160).astype(np.float32), axis=0)
    a, b = moves(src), moves(f)
    m = min(len(a), len(b))
    if m < 3 * k:
        return None
    score = {}
    for s in range(-k, k + 1):
        x, y = a[max(0, -s):m - max(0, s)], b[max(0, s):m - max(0, -s)]
        score[s] = float((x * y).sum() / np.sqrt((x * x).sum() * (y * y).sum() + 1e-9))
    best = max(score, key=score.get)
    return best if score[best] > .5 else None


def qc(f, src=None, cues=None, hookbox=None, tag=None):
    import numpy as np
    from PIL import Image
    p, fail, look_at = probe(f), [], []
    vertical = p["H"] > p["W"]
    # pass 1, sound
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", f, "-vn", "-af",
                        "silencedetect=n=-45dB:d=1.5,ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    end = r[r.rindex("Summary:"):]
    I, TP = float(re.search(r"I:\s+(-?[\d.]+)", end)[1]), float(re.search(r"Peak:\s+(-?[\d.]+|-inf)", end)[1])
    if abs(I + 14) > 1:
        fail.append(f"loudness {I} LUFS, target -14")
    if TP > -1:
        fail.append(f"true peak {TP} dBTP, limit -1")
    if p["rate"] != 48000:
        fail.append(f"audio at {p['rate']} Hz")
    for m in re.finditer(r"silence_start: (-?[\d.]+)[\s\S]*?silence_duration: ([\d.]+)", r):
        look_at.append(f"{float(m[2]):.1f}s of silence at {float(m[1]):.1f}s")
    # pass 2, picture
    if (p["W"], p["H"]) not in ((1080, 1920), (1920, 1080), (3840, 2160)):
        fail.append(f"size {p['W']}x{p['H']}")
    if src and probe(src)["frames"] != p["frames"]:
        fail.append(f"{p['frames']} frames, source has {probe(src)['frames']}")
    if src:         # the sound comes straight from the source, so a late picture is a late mouth
        long = p["frames"] / eval_fps(p["fps"])
        off = [picture_offset(src, f, p["fps"], long * x) for x in (.15, .5, .8)]
        if any(off):
            fail.append(f"picture and sound out of step, frames late at three points: {off}")
        elif None in off:
            look_at.append("too little movement to check picture against sound at every point")
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", f, "-an", "-vf",
                        "scale=320:-2,blackdetect=d=0.15:pix_th=0.06,freezedetect=n=-60dB:d=1", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    for m in re.finditer(r"black_start:([\d.]+).*?black_duration:([\d.]+)", r):
        look_at.append(f"black for {float(m[2]):.1f}s at {float(m[1]):.1f}s")
    for m in re.finditer(r"freeze_start: ([\d.]+)", r):
        look_at.append(f"picture frozen at {float(m[1]):.1f}s")
    # pass 3, words and placement
    if cues is not None:
        fail += [f"caption line too wide: {l}" for c in cues for l in c[2] if cap_width(l) > CAP_W + 2]
        look_at += caption_problems(cues)
    if vertical and (cues or hookbox) and src:
        import look
        k, W, H = 2, p["W"] // 2, p["H"] // 2
        raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", src, "-vf", f"select=not(mod(n\\,{round(eval_fps(p['fps']))})),scale={W}:{H}",
                              "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
        for t in range(len(raw) // (W * H * 3)):
            im = np.frombuffer(raw, np.uint8, W * H * 3, t * W * H * 3).reshape(H, W, 3)
            fb = [tuple(v * k for v in b) for b in look.faces(im)]
            boxes = []
            if hookbox and t < hookbox[1]:
                boxes.append(("hook", hookbox[0], .12))     # a hook may cross hair, never the forehead
            for s, e, lines in cues or []:
                if s <= t < e:
                    w = max(map(cap_width, lines))
                    boxes.append(("captions", [530 - w / 2, CAP_BOTTOM - 60 * len(lines), 530 + w / 2, CAP_BOTTOM], 0))
            for x, y, w, h in fb:
                for name, b, up in boxes:
                    # the detector's box runs from the brows to the chin; reach up for the forehead
                    if b[0] < x + w * .85 and b[2] > x + w * .15 and b[1] < y + h and b[3] > y - up * h:
                        fail.append(f"{name} touches a face at {t:.0f}s")
        fail = list(dict.fromkeys(fail))
    # a check that did not run is said out loud, never counted as passed
    skipped = [] if src else ["frame count against the source"]
    if cues is None:
        skipped.append("captions")
    if not (vertical and (cues or hookbox) and src):
        skipped.append("text over a face")
    rep = dict(file=os.path.basename(f), passed=not fail, not_checked=skipped, loudness=I, true_peak=TP, seconds=round(p["dur"], 2),
               fix=fail, look=look_at)
    if tag:
        os.makedirs(os.path.dirname(tag), exist_ok=True)
        json.dump(rep, open(f"{tag}.json", "w"), indent=1, ensure_ascii=False)
        ims = []
        if vertical:
            a = grab(f, 1.5)
            ims = [a, a.crop((0, 285, 1080, 1635)), a.crop((0, 240, 1080, 1680))]   # full, 4:5 feed, 3:4 grid
        ims += [x for x in (grab(f, t) for t in np.linspace(.05, p["dur"] - .15, 5 if vertical else 12)) if x]
        ims = [im.resize((270 if vertical else 480, int(im.height * (270 if vertical else 480) / im.width))) for im in ims]
        cols = len(ims) if vertical else 4
        cw, ch = ims[0].width + 6, max(i.height for i in ims) + 6
        sheet = Image.new("RGB", (cw * cols, ch * -(-len(ims) // cols)), "white")
        for i, im in enumerate(ims):
            sheet.paste(im, (i % cols * cw, i // cols * ch))
        sheet.save(f"{tag}.jpg", quality=88)
        if src and os.path.exists(src + ".cuts"):
            joins(f, f"{tag}-joins.jpg", cut_frames(src))
        if src:     # before and after at face size
            import cv2
            import look
            pairs = []
            for t in np.linspace(p["dur"] * .15, p["dur"] * .85, 4):
                a, b = grab(src, t), grab(f, t)
                fb = look.faces(cv2.cvtColor(np.asarray(a), cv2.COLOR_RGB2BGR)) if a and b else []
                for x, y, w, h in sorted(sorted(fb, key=lambda q: -q[2])[:2]):      # both speakers, when both are there
                    c = tuple(int(v) for v in (x - .15 * w, y - .4 * h, x + 1.15 * w, y + 1.1 * h))
                    pairs.append([i.crop(c).resize((400, 460)) for i in (a, b)])
            if pairs:
                s = Image.new("RGB", (406 * len(pairs), 926), "white")
                for i, (a, b) in enumerate(pairs):
                    s.paste(a, (i * 406, 0))
                    s.paste(b, (i * 406, 466))
                s.save(f"{tag}-face.jpg", quality=92)
    print(f"  {'PASS' if not fail else 'FAIL'}  {I} LUFS, {TP} dBTP")
    for x in fail:
        print("  fix:", x)
    for x in look_at:
        print("  look:", x)
    for x in skipped:
        print("  not checked:", x)
    return not fail


# ---------------------------------------------------------------- cover frames

def frames(job, c):
    """Score every eighth of a second for a relaxed smile, open level eyes, an easy brow and a square head."""
    import cv2
    import mediapipe as mp
    import numpy as np
    from mediapipe.tasks.python import BaseOptions, vision
    from PIL import Image, ImageDraw
    import look
    lm = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(
        base_options=BaseOptions(model_asset_path=f"{HOME}/face_landmarker.task"), output_face_blendshapes=True,
        output_facial_transformation_matrixes=True, num_faces=1))
    cap, rows, i = cv2.VideoCapture(c["src"]), [], 0
    fps = cap.get(cv2.CAP_PROP_FPS)
    while cap.grab():
        i += 1
        if (i - 1) % 3:
            continue
        img = cv2.resize(cap.retrieve()[1], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)
        r = lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(img, cv2.COLOR_BGR2RGB)))
        if not r.face_blendshapes:
            continue
        b = {k.category_name: k.score for k in r.face_blendshapes[0]}
        M = np.array(r.facial_transformation_matrixes[0])[:3, :3]
        pts = np.array([[q.x * img.shape[1], q.y * img.shape[0]] for q in r.face_landmarks[0]])
        (x0, y0), (x1, y1) = np.maximum(pts.min(0), 0).astype(int), pts.max(0).astype(int)
        two = lambda k: (b[k + "Left"], b[k + "Right"])
        rows.append(dict(
            t=(i - 1) / fps, blink=max(two("eyeBlink")), wink=abs(np.subtract(*two("eyeBlink"))),
            squint=np.mean(two("eyeSquint")), smile=np.mean(two("mouthSmile")), crooked=abs(np.subtract(*two("mouthSmile"))),
            away=max(max(two("eyeLook" + d)) for d in ("In", "Out", "Up", "Down")), jaw=b["jawOpen"],
            brow=max(b["browInnerUp"], *two("browOuterUp"), *two("browDown")),
            box=[int(v) * 2 for v in (x0, y0, x1, y1)],
            yaw=abs(np.degrees(np.arctan2(-M[2, 0], np.hypot(M[2, 1], M[2, 2])))),
            pitch=np.degrees(np.arctan2(M[2, 1], M[2, 2])), roll=abs(np.degrees(np.arctan2(M[1, 0], M[0, 0]))),
            sharp=cv2.Laplacian(cv2.cvtColor(img[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY), cv2.CV_64F).var()))
    lm.close()
    if not rows:
        sys.exit("no face found in this clip")
    P, S = np.median([r["pitch"] for r in rows]), np.median([r["sharp"] for r in rows])
    for r in rows:
        r["s"] = (-3 * max(0, r["blink"] - .15) - 2 * r["wink"] - 1.5 * max(0, r["squint"] - .3) - 2 * max(0, r["away"] - .25)
                  - 2.5 * max(0, r["jaw"] - .06 - .2 * r["smile"]) + 1.8 * min(r["smile"], .5) - 1.5 * r["crooked"] - 1.5 * max(0, r["brow"] - .2)
                  - .05 * r["yaw"] - .08 * r["roll"] - .04 * abs(r["pitch"] - P) + .3 * min(r["sharp"] / S, 1.3))
    pick = []
    for r in sorted(rows, key=lambda r: -r["s"]):
        if all(abs(r["t"] - q["t"]) > 1.2 for q in pick):
            pick.append(r)
        if len(pick) == 8:
            break
    d = f"{job['out']}/frames"
    os.makedirs(d, exist_ok=True)
    sheet = Image.new("RGB", (8 * 270, 560), NIGHT)
    for k, r in enumerate(pick):
        t = look.Tracker(*look_for(job, c))
        im = Image.fromarray(cv2.cvtColor(t(cv2.cvtColor(np.asarray(grab(c["src"], r["t"])), cv2.COLOR_RGB2BGR)), cv2.COLOR_BGR2RGB))
        im.save(f"{d}/{c['id']}_{k}.png")
        sheet.paste(im.crop((0, 0, 1080, 1330)).resize((264, 325)), (k * 270, 0))
        x0, y0, x1, y1 = r["box"]
        h = int((y1 - y0) * .75)        # the face itself, larger than life, to judge the eyes and brows
        cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
        sheet.paste(im.crop((cx - int(h * .81), cy - h, cx + int(h * .81), cy + h)).resize((170, 210)), (k * 270 + 47, 330))
        ImageDraw.Draw(sheet).text((k * 270 + 6, 545), f"{k}   {r['t']:.1f}s", fill=SOFT)
    sheet.save(f"{d}/{c['id']}_sheet.jpg", quality=90)
    print(f"{d}/{c['id']}_sheet.jpg")


def main(a):
    if not a or a[0] in ("-h", "--help"):
        return print(__doc__)
    if a[0] == "setup":
        return setup()
    if a[0] == "joins":
        out = os.path.splitext(a[1])[0] + "-joins.jpg"
        n = joins(a[1], out, cut_frames(a[1]))
        return print(f"{n} joins, {out}" if n else "no cuts found")
    if a[0] == "draft":     # needs no models or fonts
        job = load(a[1])
        for c in job["clips"]:
            if not a[2:] or c["id"] in a[2:]:
                draft(job, c)
        return
    if not os.path.exists(f"{HOME}/fonts/DCGaramondMD.ttf"):
        setup()
    sys.path.insert(0, HERE)
    if a[0] == "captions":
        cues = recaption(read_srt(a[1]))
        write_srt(cues, a[2])
        return print("\n".join(caption_problems(cues)) or "clean")
    if a[0] == "qc":
        src = a[a.index("--source") + 1] if "--source" in a else None
        return sys.exit(not qc(a[1], src, tag=os.path.splitext(a[1])[0] + "-qc"))
    job = load(a[1])
    if a[0] == "clip":
        ok = [finish_clip(job, c) for c in job["clips"] if not a[2:] or c["id"] in a[2:]]
        sys.exit(not all(ok))
    elif a[0] == "episode":
        sys.exit(not (sample_episode(job, a[2:]) if a[2:] else finish_episode(job)))
    elif a[0] == "frames":
        c = get(job, a[2])
        if c.get("cut"):
            c["src"] = f"{job['out']}/work/{c['id']}/cut.mov"      # made by "clip"
        frames(job, c)
    elif a[0] == "cover":
        c = get(job, a[2])
        os.makedirs(f"{job['out']}/covers", exist_ok=True)
        cover(a[3], c.get("cover_title", c["title"]), f"{job['out']}/covers/{c['id']}.jpg",
              int(a[4]) if len(a) > 4 else 0, job.get("label", "DREAM COHERENCE CONVERSATIONS"))
    elif a[0] == "thumb":
        thumb(a[2], job["episode"].get("thumb_title", job["episode"]["title"]), f"{job['number']:02}", f"{job['out']}/thumb.jpg")
    elif a[0] == "cards":
        cards(job)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
