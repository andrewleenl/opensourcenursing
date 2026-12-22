"""Make the photo figures of Chapter 19 from the downloads in photos/ (ch19_*.jpg), which are never changed.

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch19.py            (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch19.py fifteen    (one figure)

The credit for each photo is in figures_ch19.py, under source=. After a change, run resolve_figures.py 19.
"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from photo_figures import photo, sheet, save, HERE

def fit(name, w, h, crop=None):
    """The whole photo (or its crop), made smaller to fit inside w x h, on its own background colour (the top left corner)."""
    im = Image.open(os.path.join(HERE, "photos", name + ".jpg")).convert("RGB")
    if crop: im = im.crop(tuple(round(c * s) for c, s in zip(crop, im.size * 2)))
    k = min(w / im.width, h / im.height); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    c = Image.new("RGB", (w, h), im.getpixel((4, 4))); c.paste(im, ((w - im.width) // 2, (h - im.height) // 2))
    return c

FIGS = dict(
    # 1, glucose tablets (CDC PHIL 13555); 2, a cup of apple juice; 3, sugar packets; 4, honey.
    fifteen=lambda: sheet("cns19/cns19_fifteen_photo.jpg", [
        fit("ch19_glucose", 720, 720, (0, .17, 1, .96)),
        photo("ch19_juice", 720, 720),
        photo("ch19_sugar", 720, 720, mid=(0, .5)),
        photo("ch19_honey", 720, 720, mid=(0, .5))], 2),
)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
