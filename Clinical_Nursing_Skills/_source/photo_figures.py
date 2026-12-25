"""Make the photo figures that hold more than one picture, or that come from an open textbook and not from Commons.

    python Clinical_Nursing_Skills\\_source\\photo_figures.py            (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_figures.py fall       (one figure)

The photos as downloaded are in photos/. Each figure only crops them, places them side by side and adds a number:
the pictures themselves are never changed. The credit for each one is in figures_chNN.py, under source=.
After a change, run resolve_figures.py for the chapter. Needs pillow and playwright.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__)); IMG = os.path.join(HERE, "..", "..", "assets", "img")
NAVY, GAP = "#1E3A5F", 16

def photo(name, w, h, crop=None, mid=(.5, .5)):
    """The part of a photo that fills w x h. crop: left, top, right, bottom (0 to 1). mid: what to keep in the middle."""
    im = Image.open(os.path.join(HERE, "photos", name + ".jpg")).convert("RGB")
    if crop: im = im.crop(tuple(round(c * s) for c, s in zip(crop, im.size * 2)))
    k = max(w / im.width, h / im.height); cw, ch = w / k, h / k
    x, y = max(0, im.width - cw) * mid[0], max(0, im.height - ch) * mid[1]
    return im.resize((w, h), Image.LANCZOS, box=(x, y, min(im.width, x + cw), min(im.height, y + ch)))

def number(im, n):
    d = ImageDraw.Draw(im); f = ImageFont.truetype("segoeuib.ttf", 44)
    d.ellipse((14, 14, 82, 82), fill=NAVY, outline="white", width=4); d.text((48, 47), str(n), font=f, fill="white", anchor="mm")
    return im

def sheet(out, cells, cols, numbers=True):
    w, h = cells[0].size; rows = -(-len(cells) // cols)
    s = Image.new("RGB", (cols * w + (cols - 1) * GAP, rows * h + (rows - 1) * GAP), "white")
    for i, c in enumerate(cells):
        s.paste(number(c, i + 1) if numbers else c, (i % cols * (w + GAP), i // cols * (h + GAP)))
    save(out, s)

def save(out, im):
    p = os.path.join(IMG, out); im.save(p, quality=88, optimize=True, progressive=True); print(out, im.size, os.path.getsize(p) // 1024, "KB")

FIGS = dict(
    walk=lambda: save("cns03/cns03_walking_photo.jpg", Image.open(os.path.join(HERE, "photos", "walk.jpg")).convert("RGB")),
    fall=lambda: sheet("cns03/cns03_fall_photo.jpg", [photo("fall1", 792, 792, mid=(.5, 0)), photo("fall2", 792, 792, mid=(.5, 0))], 2),
    sling=lambda: save("cns03/cns03_sling_photo.jpg", Image.open(os.path.join(HERE, "photos", "sling.jpg")).convert("RGB")),
    sitstand=lambda: save("cns03/cns03_sitstand_photo.jpg", Image.open(os.path.join(HERE, "photos", "sitstand.jpg")).convert("RGB")),
    corner=lambda: sheet("cns04/cns04_mitred_corner_photo.webp", [photo("corner1", 792, 594), photo("corner2", 792, 594), photo("corner3", 792, 594, mid=(.5, .0)), photo("corner4", 792, 594, mid=(.5, .45))], 2),
    bed=lambda: sheet("cns04/cns04_occupied_roll_photo.jpg", [photo("bed1", 792, 594), photo("bed2", 792, 594)], 2),
    roll=lambda: sheet("cns17/cns17_roll_photo.jpg", [photo("roll1", 522, 696, mid=(.35, 1)), photo("roll2", 522, 696, mid=(.4, 1)), photo("roll3", 522, 696, mid=(.5, 1))], 3),
    kit=lambda: sheet("cns15/cns15_openkit_photo.jpg", [photo("kit1", 792, 594, (0, .28, 1, 1), mid=(.5, 1)), photo("kit2", 792, 594, mid=(.8, .5)), photo("kit3", 792, 594, mid=(.5, .5)), photo("kit4", 792, 594)], 2),
    packing=lambda: sheet("cns15/cns15_packing_photo.jpg", [photo("pack1", 792, 594, mid=(.4, .5)), photo("pack2", 792, 594, (.36, .52, .80, .96), mid=(.55, 1))], 2),
    staple=lambda: sheet("cns15/cns15_staple_photo.jpg", [photo("staple1", 792, 594, (0, .05, .85, .95)), photo("staple2", 792, 594, (0, .05, .85, .95))], 2),
    drains=lambda: sheet("cns15/cns15_drains_photo.jpg", [photo("hemovac", 792, 594), photo("jackson", 792, 594)], 2),
    shave=lambda: sheet("cns04/cns04_razors_photo.jpg", [photo("shaver", 792, 594), photo("razor", 792, 594)], 2),
    steth=lambda: sheet("cns06/cns06_stethoscope_photo.jpg", [photo("diaphragm", 792, 594, (.22, .08, .88, .92)), photo("bell", 792, 594, (.22, .08, .88, .92))], 2),
    flat=lambda: sheet("cns15/cns15_hemovac_photo.jpg", [photo("flat1", 792, 594, mid=(.6, .5)), photo("flat2", 792, 594, (0, 0, .8, .95), mid=(.3, .5))], 2))

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
