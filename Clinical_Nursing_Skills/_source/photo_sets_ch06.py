"""Make the photo figures of Chapter 6 from the downloads in photos/ (ch06_*.jpg), which are never changed.

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch06.py            (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch06.py lungs_back (one figure)

The credit for each photo is in figures_ch06.py, under source=. After a change, run resolve_figures.py 06.
"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from photo_figures import photo, sheet, save, HERE

def whole(name, w, crop=None):
    """The photo, cropped (fractions) if asked, resized to w pixels wide."""
    im = Image.open(os.path.join(HERE, "photos", name + ".jpg")).convert("RGB")
    if crop: im = im.crop(tuple(round(c * s) for c, s in zip(crop, im.size * 2)))
    return im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)

FIGS = dict(
    # Open RN (CVTC) photos, 940 x 788: enlarged to 1200 px wide.
    lungs_back=lambda: save("cns06/cns06_lungs_back_photo.jpg", whole("ch06_lungs_back", 1200)),
    lungs_front=lambda: save("cns06/cns06_lungs_front_photo.jpg", whole("ch06_lungs_front", 1200)),
    # The side view with its labels, without the white margin.
    lungs_side=lambda: save("cns06/cns06_lungs_side_photo.jpg", whole("ch06_lungs_side", 1200, (20 / 1545, 190 / 2000, 1510 / 1545, 1810 / 2000))),
    heart_areas=lambda: save("cns06/cns06_heart_areas_photo.jpg", whole("ch06_heart_areas", 1400, (0, .2, 1, 1))),
    # 1, dorsalis pedis (BCIT DSC_2314, the near foot); 2, posterior tibial (BCIT DSC_2315, the far foot).
    pulse_sites=lambda: sheet("cns06/cns06_pulse_sites_photo.jpg", [
        photo("ch06_pedal", 792, 594, (0, .34, .72, 1), mid=(.3, .5)),
        photo("ch06_tibial", 792, 594, (.42, 0, 1, .82), mid=(.5, .5))], 2),
)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
