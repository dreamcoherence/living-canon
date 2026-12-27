# Dreamt v11 renderer. python3 ex11.py   -> 4:5 carousel in out11/
#                       python3 ex11.py v -> 9:16 frames in out11v/
import os, sys, json
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r.py')).read())
from PIL import ImageOps
VERT = len(sys.argv) > 1 and sys.argv[1] == 'v'
if VERT: W, H = 1080, 1920
O = '/tmp/dreamt/out11v/' if VERT else '/tmp/dreamt/out11/'
os.makedirs(O, exist_ok=True)
S = os.environ.get('DREAMT_SRC', '/tmp/dreamt/src/')
INTER = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
QUOTE = (0x4a, 0x42, 0x3a)
SIG = 'DREAMT \u00b7 @dreamcoherence'

def inter(sz): return ImageFont.truetype(INTER, sz)
def tc(d, t, y, f, fill, tr):
    w = sum(d.textlength(c, font=f) + tr for c in t) - tr; x = W / 2 - w / 2
    for c in t: d.text((x, y), c, font=f, fill=fill); x += d.textlength(c, font=f) + tr
def nowidow(d, t, f, mw):
    m = mw; ls = wrap(d, t, f, m)
    while len(ls) > 1 and len(ls[-1].split()) < 2 and m > mw * 0.7: m -= 20; ls = wrap(d, t, f, m)
    return ls
DUO = ['richards.jpg', 'gandhi', 'edison', 'vaneeden', 'abloh', 'hankang', 'cheval']
MULT = ['rem_crop', 'babfront', 'kekule']
def load(img, mw, mh):
    a = Image.open(S + img); a = ImageOps.exif_transpose(a).convert('RGB')
    if any(k in img for k in DUO):
        a = ImageOps.colorize(ImageOps.autocontrast(a.convert('L'), cutoff=0.5), black=(0x1e, 0x1a, 0x16), white=(0xF2, 0xEA, 0xDC), mid=(0x8a, 0x7c, 0x6a))
    s = min(mw / a.size[0], mh / a.size[1]); return a.resize((int(a.size[0] * s), int(a.size[1] * s)), Image.LANCZOS)
def put(im, a, x, y, img):
    if any(k in img for k in MULT):
        reg = im.crop((x, y, x + a.size[0], y + a.size[1])); g = a.convert('L')
        a = Image.composite(Image.new('RGB', a.size, INK), reg, Image.eval(g, lambda v: 255 - v))
    im.paste(a, (x, y))
def center_lines(d, y, lines, f, fill, lh):
    for l in lines: w = d.textlength(l, font=f); d.text((W / 2 - w / 2, y), l, font=f, fill=fill); y += lh
    return y
def left_lines(d, y, lines, f, fill, lh, x):
    for l in lines: d.text((x, y), l, font=f, fill=fill); y += lh
    return y

E = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stories11.json')))

def story_45(out, e, imcap=None, shift=0):
    im = paper(); d = ImageDraw.Draw(im); M = 84; mw = W - 2 * M
    fl = inter(21); fh = gar(52, False, 520); fb = gar(41); fq = gar(36, True); fn = gar(31); fc = gar(29, True); fs = inter(22)
    hl = nowidow(d, e['head'], fh, mw); bl = wrap(d, e['body'], fb, mw); ql = nowidow(d, e['quote'], fq, mw - 40)
    hlh = int(fh.size * 1.18); blh = int(fb.size * 1.36); qlh = int(fq.size * 1.32)
    top = 58; fixed = top + 44 + len(hl) * hlh + 26 + 10 + 30 + 26 + len(bl) * blh + 24 + len(ql) * qlh + 8 + 34 + 40 + 30
    imh = max(250, min(imcap or 600, H - fixed))
    a = load(e['img'], mw, imh)
    y = top; tc(d, e['part'], y, fl, MUTED, 5); y += 44 + shift
    y = center_lines(d, y, hl, fh, INK, hlh) + 26
    put(im, a, (W - a.size[0]) // 2, y, e['img']); y += a.size[1] + 10
    y = center_lines(d, y, [e['cap']], fc, MUTED, 30) + 26
    y = left_lines(d, y, bl, fb, INK, blh, M) + 24
    y = center_lines(d, y, ql, fq, QUOTE, qlh) + 8
    y = center_lines(d, y, [e['who']], fn, MUTED, 34)
    tc(d, SIG, H - 52, fs, MUTED, 3)
    print(out, 'end', y, 'img', a.size[1])
    if y > H - 95 and imcap is None: return story_45(out, e, a.size[1] - (y - (H - 95)))
    if shift == 0 and y < H - 135: return story_45(out, e, imcap, (H - 95 - y) // 2)
    im.save(O + out, quality=93)

def story_v(base, e):
    # beat a: label, headline, large artifact, image caption
    im = paper(); d = ImageDraw.Draw(im); mw = W - 2 * 90
    fh = gar(68, False, 520); hl = nowidow(d, e['head'], fh, mw); hlh = int(fh.size * 1.18)
    a = load(e['img'], W - 120, 820); fc = gar(34, True)
    capl = nowidow(d, e['cap'], fc, W - 200)
    tot = 60 + len(hl) * hlh + 44 + a.size[1] + 20 + len(capl) * 40
    y = max(260, (1520 + 220 - tot) // 2)
    tc(d, e['part'], y, inter(26), MUTED, 6); y += 60
    y = center_lines(d, y, hl, fh, INK, hlh) + 44
    put(im, a, (W - a.size[0]) // 2, y, e['img']); y += a.size[1] + 20
    center_lines(d, y, capl, fc, MUTED, 40)
    tc(d, SIG, 1560, inter(24), MUTED, 3)
    im.save(O + base + 'a.jpg', quality=93)
    # beat b: the story, left aligned, large type
    im = paper(); d = ImageDraw.Draw(im); M = 100; mw = W - 2 * M
    fh2 = gar(54, False, 520); fb = gar(50); fq = gar(46, True); fn = gar(34)
    hl = nowidow(d, e['head'], fh2, mw); bl = wrap(d, e['body'], fb, mw); ql = nowidow(d, e['quote'], fq, mw - 20)
    h1 = int(fh2.size * 1.18); h2 = int(fb.size * 1.36); h3 = int(fq.size * 1.3)
    tot = len(hl) * h1 + 46 + len(bl) * h2 + 46 + len(ql) * h3 + 18 + fn.size
    y = max(230, (1520 + 230 - tot) // 2)
    y = center_lines(d, y, hl, fh2, INK, h1) + 46
    y = left_lines(d, y, bl, fb, INK, h2, M) + 46
    y = center_lines(d, y, ql, fq, QUOTE, h3) + 18
    y = center_lines(d, y, [e['who']], fn, MUTED, 40)
    tc(d, SIG, 1560, inter(24), MUTED, 3)
    print(base, 'b end', y)
    im.save(O + base + 'b.jpg', quality=93)

def strip(names, h, gap, maxw):
    ims = [load(n, 4000, h) for n in names]
    tw = sum(i.size[0] for i in ims) + gap * (len(ims) - 1)
    if tw > maxw:
        sc = maxw / tw; ims = [i.resize((int(i.size[0] * sc), int(i.size[1] * sc)), Image.LANCZOS) for i in ims]
    return ims
def paste_strip(im, ims, y, gap):
    tw = sum(i.size[0] for i in ims) + gap * (len(ims) - 1); x = (W - tw) // 2; mh = max(i.size[1] for i in ims)
    for i in ims: im.paste(i, (x, y + (mh - i.size[1]) // 2)); x += i.size[0] + gap
    return y + mh

K = 1.3 if VERT else 1.0
# 1 cover
im = paper(); d = ImageDraw.Draw(im)
st = strip(['google_crop.jpg', 'frontis.jpg', 'mccartney.jpg'], int(330 * K), int(18 * K), W - int(120 * K))
fh = gar(int(60 * K), True)
hook = ['Google, Frankenstein', 'and \u201cYesterday\u201d', 'all began as dreams.'] if VERT else ['Google, Frankenstein and \u201cYesterday\u201d', 'all began as dreams.']
sh = max(i.size[1] for i in st)
tot = int(110 * K) + int(70 * K) + sh + int(64 * K) + len(hook) * int(fh.size * 1.32) + int(40 * K) + int(22 * K)
y = (H - tot) // 2 - (30 if not VERT else 40)
tc(d, 'DREAMT', y, gar(int(110 * K), False, 430), INK, int(24 * K)); y += int(110 * K) + int(70 * K)
y = paste_strip(im, st, y, int(18 * K)) + int(64 * K)
y = center_lines(d, y, hook, fh, INK, int(fh.size * 1.32))
tc(d, 'SIXTEEN STORIES FROM THE RECORD', y + int(40 * K), inter(int(20 * K)), MUTED, 5)
tc(d, 'DREAM COHERENCE', H - (110 if not VERT else 360), inter(int(19 * K)), MUTED, 5)
im.save(O + 'D01.jpg', quality=93)

if not VERT:
    # 2 orientation (intro and context merged)
    im = paper(); d = ImageDraw.Draw(im); M = 110; mw = W - 2 * M
    st = strip(['sphinx_sand.jpg', 'durer.jpg', 'loewi_crop.jpg', 'gandhi.jpg', 'abloh_crop.jpg'], 170, 12, W - 140)
    f1 = gar(50, False, 470); f2 = gar(38); fl = inter(19); fp = gar(33, True)
    l1 = nowidow(d, 'Every night the mind builds a world.', f1, mw)
    l2 = nowidow(d, 'Now and then, the dreamer brings something back: a melody, a scene, an experiment, a plan. Here are sixteen of them, from ancient Egypt to a postman’s palace, and what each person did with what they found.', f2, mw)
    parts = [('BY CHANCE', 'Dreams that arrived uninvited.'), ('ON PURPOSE', 'Questions carried into sleep.'), ('LUCID', 'Becoming aware inside the dream.'), ('EYES OPEN', 'A vision held by day.')]
    y = 120; y = paste_strip(im, st, y, 12) + 60
    y = center_lines(d, y, l1, f1, INK, int(f1.size * 1.25)) + 26
    y = center_lines(d, y, l2, f2, INK, int(f2.size * 1.4)) + 50
    for lab, t in parts:
        tc(d, lab, y, fl, MUTED, 6); y += 30
        y = center_lines(d, y, [t], fp, INK, int(fp.size * 1.3)) + 22
    tc(d, 'DREAM COHERENCE', H - 110, inter(19), MUTED, 5)
    print('D02 end', y)
    im.save(O + 'D02.jpg', quality=93)

for i, e in enumerate(E):
    if VERT: story_v('D%02d' % (i + 3), e)
    else: story_45('D%02d.jpg' % (i + 3), e)

# close (questions and line merged)
n = len(E) + 3
im = paper(); d = ImageDraw.Draw(im); mw = W - 2 * 130
fq1 = gar(int(56 * K), True); fq2 = gar(int(44 * K), True); fl = gar(int(72 * K), False, 430)
a = nowidow(d, 'How have dreams shaped your life?', fq1, mw)
b = nowidow(d, 'And how are you learning to bring their power into your waking world?', fq2, mw)
tot = len(a) * int(fq1.size * 1.3) + 40 + len(b) * int(fq2.size * 1.35) + int(170 * K) + fl.size
y = (H - tot) // 2 - (20 if not VERT else 80)
y = center_lines(d, y, a, fq1, INK, int(fq1.size * 1.3)) + 40
y = center_lines(d, y, b, fq2, INK, int(fq2.size * 1.35)) + int(170 * K)
center_lines(d, y, ['Live the dream awake.'], fl, INK, fl.size)
tc(d, 'DREAM COHERENCE', H - (110 if not VERT else 360), inter(int(19 * K)), MUTED, 5)
im.save(O + 'D%02d.jpg' % n, quality=93)

if not VERT:
    names = sorted(x for x in os.listdir(O) if x.startswith('D'))
    ims = [Image.open(O + nm).resize((324, 405)) for nm in names]
    cols = 6; rows = (len(ims) + cols - 1) // cols; s = Image.new('RGB', (cols * 334 + 10, rows * 415 + 10), (40, 40, 40))
    for i, m in enumerate(ims): s.paste(m, (10 + (i % cols) * 334, 10 + (i // cols) * 415))
    s.save(O + 'sheet.jpg', quality=90)
