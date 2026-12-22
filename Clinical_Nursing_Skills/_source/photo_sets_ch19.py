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

def hives():
    """The upper two photos of Figure 1 in Carter et al. (2026): hives on the leg."""
    im = Image.open(os.path.join(HERE, "photos", "ch19_hives_brown.jpg")).convert("RGB")
    save("cns19/cns19_hives_brown_photo.jpg", im.crop((6, 8, 1494, 562)))

FIGS = dict(
    # The same crash cart, closed (1) and with the top drawer open (2).
    cart=lambda: sheet("cns19/cns19_cart_open_photo.jpg", [photo("ch19_cart", 792, 594), photo("ch19_drawer", 792, 594)], 2),
    hives=hives,
    # The lower two photos of Figure 1 in Staerk et al. (2017): the rescuer kneels at the manikin's left side, seen from each side.
    aedpads=lambda: sheet("cns19/cns19_aedpads_photo.jpg", [
        photo("ch19_aedpads", 640, 580, (.02, .51, .4, 1)), photo("ch19_aedpads", 640, 580, (.62, .51, 1, 1))], 2),
    # An epinephrine auto-injector: 1, cap off (a trainer); 2, tip pressed against the outer thigh.
    injector=lambda: sheet("cns19/cns19_injector_photo.jpg", [photo("ch19_trainer", 792, 720, mid=(.5, .4)), photo("ch19_pen", 792, 720, mid=(.5, .2))], 2),
    # 1, glucose tablets (CDC PHIL 13555); 2, a cup of apple juice; 3, sugar packets; 4, honey.
    fifteen=lambda: sheet("cns19/cns19_fifteen_photo.jpg", [
        fit("ch19_glucose", 720, 720, (0, .17, 1, .96)),
        photo("ch19_juice", 720, 720),
        photo("ch19_sugar", 720, 720, mid=(0, .5)),
        photo("ch19_honey", 720, 720, mid=(0, .5))], 2),
)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
