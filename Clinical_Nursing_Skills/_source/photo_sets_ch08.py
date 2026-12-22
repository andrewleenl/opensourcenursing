"""Make the photo figures of Chapter 8 from the downloads in photos/ (ch08_*.jpg), which are never changed.

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch08.py              (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch08.py tube_length  (one figure)

The credit for each photo is in figures_ch08.py, under source=. After a change, run resolve_figures.py 08.

The IDDSI pictures (ch08_iddsi_*) come from the IDDSI Testing Methods document (2019). IDDSI's licence
(CC BY-SA 4.0) does not allow derivative works beyond translation, so they are used WHOLE: each one is only
resized and placed beside the others, with its number in the white margin above it, never on the picture.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from photo_figures import photo, sheet, save, HERE, NAVY, GAP

def whole(name, h=None, w=None):
    im = Image.open(os.path.join(HERE, "photos", name + ".jpg")).convert("RGB")
    if h: return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    return im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)

def badge(d, x, y, n):
    f = ImageFont.truetype("segoeuib.ttf", 40)
    d.ellipse((x, y, x + 60, y + 60), fill=NAVY); d.text((x + 30, y + 31), str(n), font=f, fill="white", anchor="mm")

def rows(out, layout, h):
    """layout: list of rows, each a list of photo names. Every picture is kept whole, scaled to height h.
    Its number sits in a white band above it."""
    band = 72; pics = [[whole(n, h) for n in r] for r in layout]
    W = max(sum(p.width for p in r) + GAP * (len(r) - 1) for r in pics)
    s = Image.new("RGB", (W, len(pics) * (band + h) + GAP * (len(pics) - 1)), "white"); d = ImageDraw.Draw(s); k = 0
    for i, r in enumerate(pics):
        x = (W - (sum(p.width for p in r) + GAP * (len(r) - 1))) // 2; y = i * (band + h + GAP)
        for p in r:
            k += 1; badge(d, x, y + 4, k); s.paste(p, (x, y + band)); x += p.width + GAP
    save(out, s)

def gauge():
    """Hill-Rom side rail (Commons, BrokenSphere): turned 28 degrees so the word Bed is level, cropped and lightened."""
    from PIL import ImageEnhance
    im = Image.open(os.path.join(HERE, "photos", "ch08_bed_gauge.jpg")).convert("RGB").rotate(-28, resample=Image.BICUBIC)
    W, H = im.size; im = im.crop((int(.08 * W), int(.15 * H), int(.76 * W), int(.62 * H)))
    im = ImageEnhance.Brightness(im).enhance(1.25).resize((1500, round(1500 * im.height / im.width)), Image.LANCZOS)
    save("cns08/cns08_bed_angle_photo.jpg", im)

FIGS = dict(
    # Figure 3 of Chen et al. (2014), whole.
    tube_holes=lambda: save("cns08/cns08_tube_holes_photo.jpg", whole("ch08_tube_holes", w=1029)),
    # The angle gauge on a bed's side rail: the ball sits between 30 and 45 degrees.
    bed_angle=gauge,
    # IDDSI level 5: 1, minced meat whose pieces fit the gap between the prongs; 2, a lump too big for the gap;
    # 3, the fork pressure test (thumb on the fork until the nail blanches).
    minced_mash=lambda: rows("cns08/cns08_minced_mash_photo.jpg",
        [["ch08_iddsi_minced_fork", "ch08_iddsi_minced_lump", "ch08_iddsi_fork_pressure"]], 760),
    # IDDSI level 4, spoon tilt test: 1 to 3, a safe sample holds its shape, slides off whole and leaves little;
    # 4, an unsafe sample that is firm and sticky.
    puree=lambda: rows("cns08/cns08_puree_photo.jpg",
        [["ch08_iddsi_spoon_94", "ch08_iddsi_spoon_96"], ["ch08_iddsi_spoon_98", "ch08_iddsi_spoon_116"]], 520),
    # 1, an empty graduated container (Open RN, Landon Cerny); 2, the curved surface of water in a burette at 21.00 mL.
    read_volume=lambda: sheet("cns08/cns08_read_volume_photo.jpg", [
        photo("ch08_graduated", 700, 900, (.2, .02, .8, .98)),
        photo("ch08_meniscus", 700, 900, (0, .25, 1, .75), mid=(.5, .5))], 2),
    # BCcampus DSC_2210 and DSC_2211: 1, nose tip to earlobe; 2, earlobe to xiphoid.
    tube_length=lambda: sheet("cns08/cns08_tube_length_photo.jpg", [
        photo("ch08_nex_nose_ear", 792, 640, (.05, .05, .80, .95), mid=(.5, .5)),
        photo("ch08_nex_ear_xiphoid", 792, 640, (.05, 0, .85, 1), mid=(.5, .5))], 2),
    # Silent Knight lever crusher (Commons), the box of crushing pouches behind it.
    # A 60 mL syringe on a double-lumen (sump) NG tube (BCcampus, CC BY 4.0), cropped to the hands and the tube.
    sump_syringe=lambda: save("cns08/cns08_sump_syringe_photo.jpg", photo("ch08_sump_syringe", 1600, 1100, (0, .03, 1, 1), mid=(.5, .5))),
    crushers=lambda: save("cns08/cns08_crushers_photo.jpg", photo("ch08_silent_knight", 1600, 720, (0, .14, 1, 1), mid=(.5, .5))),
)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
