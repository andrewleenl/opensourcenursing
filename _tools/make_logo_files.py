"""Make the site's icon, share image and logo files from the Aseprite logo pictures in _tools/logo.

    uv run --with pillow python _tools/make_logo_files.py        (from the site folder)

Run it after the logo is redrawn (Documents/OpenSourceNursing Logos/scripts/header-logo.ps1, then copy
png/header-*.png into _tools/logo). It writes icon.svg, icon-192.png, icon-512.png, og-image.png and
_tools/logo/mark-on-navy.png, which optimize_site.py uses for the chapter share images.
"""
from PIL import Image, ImageDraw
NAVY, RED = (0x1E, 0x3A, 0x5F), (0xB3, 0x26, 0x1E)
L = "_tools/logo/"

# The mark with a white edge, so it stands out on navy (48 x 44 pixels, saved 8 times larger)
small = Image.open(L + "header-mark.png").convert("RGBA").resize((46, 42), Image.NEAREST)
pad = Image.new("RGBA", (48, 44)); pad.paste(small, (1, 1))
edge = pad.copy()
for y in range(44):
    for x in range(48):
        if pad.getpixel((x, y))[3] == 0 and any(0 <= x + a < 48 and 0 <= y + b < 44 and pad.getpixel((x + a, y + b))[3] for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))):
            edge.putpixel((x, y), (255, 255, 255, 255))
edge.resize((384, 352), Image.NEAREST).save(L + "mark-on-navy.png")

# App icons: the mark on a navy square
tile = Image.new("RGB", (512, 512), NAVY)
m = edge.resize((48 * 8, 44 * 8), Image.NEAREST)
tile.paste(m, (64, 72), m)
tile.save("icon-512.png", optimize=True)
tile.resize((192, 192), Image.LANCZOS).save("icon-192.png", optimize=True)

# Browser tab icon: one rectangle for each run of same-coloured pixels
t = Image.open(L + "header-tab-icon.png").convert("RGBA")
rects = []
for y in range(t.height):
    x = 0
    while x < t.width:
        c, x1 = t.getpixel((x, y)), x
        while x1 < t.width and t.getpixel((x1, y)) == c:
            x1 += 1
        if c[3]:
            rects.append('<path fill="#%02X%02X%02X" d="M%d %dh%dv1h-%dz"/>' % (*c[:3], x, y, x1 - x, x1 - x))
        x = x1
with open("icon.svg", "w", encoding="utf-8", newline="\n") as fh:
    fh.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" shape-rendering="crispEdges">' + "".join(rects) + "</svg>\n")

# Share image for the homepage: the same card as before with the new logo at the top
og = Image.open("og-image.png").convert("RGB")
ImageDraw.Draw(og).rectangle((40, 40, 900, 215), fill=NAVY)
m = edge.resize((48 * 3, 44 * 3), Image.NEAREST); og.paste(m, (80, 60), m)
w = Image.open(L + "header-title-dark.png").convert("RGBA"); w = w.resize((w.width // 6 * 4, w.height // 6 * 4), Image.NEAREST)
og.paste(w, (244, 92), w)
og.save("og-image.png", optimize=True)
