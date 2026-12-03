import os, sys
from PIL import Image, ImageDraw

RES = sys.argv[1] if len(sys.argv) > 1 else "android/app/src/main/res"
BG = (22, 78, 150)
FG = (255, 255, 255)
S = 4  # supersampling for smooth edges


GOLD = (232, 197, 106)


def wheel(size, radius_ratio, transparent):
    big = size * S
    img = Image.new("RGBA", (big, big), (0, 0, 0, 0) if transparent else BG + (255,))
    d = ImageDraw.Draw(img)
    k = radius_ratio / 0.34
    c = big / 2
    pw, ph = big * 0.21 * k, big * 0.34 * k   # each page
    gap = big * 0.012 * k
    top, bot = c - ph / 2, c + ph / 2
    lw = max(2, int(big * 0.05 * k))
    for sign in (-1, 1):
        x_in = c + sign * gap
        x_out = c + sign * (gap + pw)
        x0, x1 = min(x_in, x_out), max(x_in, x_out)
        d.rounded_rectangle([x0, top, x1, bot], radius=big * 0.035 * k, outline=FG, width=lw)
        for i in range(3):
            ly = top + ph * (0.25 + i * 0.2)
            d.line([x0 + pw * 0.2, ly, x1 - pw * 0.2, ly], fill=GOLD, width=max(2, int(lw * 0.7)))
    d.line([c, top, c, bot], fill=GOLD, width=max(2, int(lw * 0.8)))
    return img.resize((size, size), Image.LANCZOS)


SIZES = {"mdpi": (48, 108), "hdpi": (72, 162), "xhdpi": (96, 216), "xxhdpi": (144, 324), "xxxhdpi": (192, 432)}

for dens, (launcher, foreground) in SIZES.items():
    folder = os.path.join(RES, "mipmap-" + dens)
    if not os.path.isdir(folder):
        continue
    square = wheel(launcher, 0.34, False)
    square.save(os.path.join(folder, "ic_launcher.png"))
    mask = Image.new("L", (launcher, launcher), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, launcher - 1, launcher - 1], fill=255)
    rounded = Image.new("RGBA", (launcher, launcher), (0, 0, 0, 0))
    rounded.paste(square, (0, 0), mask)
    rounded.save(os.path.join(folder, "ic_launcher_round.png"))
    wheel(foreground, 0.22, True).save(os.path.join(folder, "ic_launcher_foreground.png"))

values = os.path.join(RES, "values")
if os.path.isdir(values):
    with open(os.path.join(values, "ic_launcher_background.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#164E96</color>\n</resources>\n')
print("icons done")
