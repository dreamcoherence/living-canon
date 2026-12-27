"""Render Golden Artifact cards (strategy/GOLDEN_ARTIFACTS.md section 7).

Usage: python3 render.py artifacts.json out_dir
artifacts.json: {"GA-01": {"lines": ["line", "", "line"], "ground": "gold"|"night"}, ...}
An empty string is a stanza break. Line breaks are kept exactly as written.
Fonts: Fraunces Italic (Google Fonts, OFL) is fetched into ~/.cache/dc-fonts on first run.
Inter Medium is read from the system or the same cache.
"""
import json, os, sys, urllib.request
from PIL import Image, ImageDraw, ImageFont

CACHE = os.path.expanduser("~/.cache/dc-fonts")
FONTS = {
    "fraunces_italic": "https://raw.githubusercontent.com/google/fonts/main/ofl/fraunces/Fraunces-Italic%5BSOFT,WONK,opsz,wght%5D.ttf",
    "inter": "https://raw.githubusercontent.com/google/fonts/main/ofl/inter/Inter%5Bopsz,wght%5D.ttf",
}
GOLD, NIGHT, MOON, SOFT_GOLD = (0xEC, 0xCD, 0x7C), (0x0A, 0x0E, 0x1A), (0xF0, 0xEF, 0xE8), (0xD8, 0xB9, 0x78)
W, H, LEFT, MAX_W = 1080, 1350, 120, 840


def font_path(key):
    os.makedirs(CACHE, exist_ok=True)
    p = os.path.join(CACHE, key + ".ttf")
    if not os.path.exists(p):
        urllib.request.urlretrieve(FONTS[key], p)
    return p


def poem_font(size):
    f = ImageFont.truetype(font_path("fraunces_italic"), size)
    f.set_variation_by_axes([72, 380, 50, 0])  # opsz, wght, SOFT, WONK
    return f


def label_font():
    sys_inter = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
    if os.path.exists(sys_inter):
        return ImageFont.truetype(sys_inter, 22)
    f = ImageFont.truetype(font_path("inter"), 22)
    f.set_variation_by_axes([14, 500])
    return f


def tracked_center(d, y, text, f, fill, track=6):
    w = sum(d.textlength(c, font=f) + track for c in text) - track
    x = W / 2 - w / 2
    for c in text:
        d.text((x, y), c, font=f, fill=fill)
        x += d.textlength(c, font=f) + track


def card(lines, out, ground="gold"):
    bg, fg, lab = (GOLD, NIGHT, NIGHT) if ground == "gold" else (NIGHT, MOON, SOFT_GOLD)
    im = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(im)
    size = 92 if len([l for l in lines if l]) <= 2 else 70
    f = poem_font(size)
    while max(d.textlength(l, font=f) for l in lines if l) > MAX_W and size > 40:
        size -= 2
        f = poem_font(size)
    lh = int(size * 1.42)
    y = (H - lh * len(lines)) // 2 - 20
    for l in lines:
        if l:
            d.text((LEFT, y), l, font=f, fill=fg)
        y += lh
    tracked_center(d, 96, "DREAM COHERENCE", label_font(), lab)
    d.line([(W / 2 - 30, H - 110), (W / 2 + 30, H - 110)], fill=lab, width=2)
    im.save(out)


if __name__ == "__main__":
    data = json.load(open(sys.argv[1]))
    out_dir = sys.argv[2] if len(sys.argv) > 2 else "."
    os.makedirs(out_dir, exist_ok=True)
    for key, v in data.items():
        card(v["lines"], os.path.join(out_dir, key + ".png"), v.get("ground", "gold"))
        print("wrote", key)
