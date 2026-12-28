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

def clots():
    """1, Heilman's photo; 2, PHIL 1345, turned so that the foot is at the bottom. Both trimmed to one shape."""
    cells = []
    for n, turn in (("ch06_dvt", 0), ("ch06_clot_leg", 90)):
        im = Image.open(os.path.join(HERE, "photos", n + ".jpg")).convert("RGB").rotate(turn, expand=True); h = round(im.width * 1180 / 760)
        if h <= im.height: im = im.crop((0, im.height - h, im.width, im.height))
        else: w = round(im.height * 760 / 1180); im = im.crop(((im.width - w) // 2, 0, (im.width + w) // 2, im.height))
        cells.append(im.resize((760, 1180), Image.LANCZOS))
    sheet("cns06/cns06_clots_photo.jpg", cells, 2)

FIGS = dict(
    clots=clots,
    # 1 and 2, James Heilman's photo cut in two (thumb on, thumb off); 3, right half of Figure 1 in Pustake et al. (2022), without its letter B.
    pitting=lambda: sheet("cns06/cns06_pitting_set_photo.jpg", [
        photo("ch06_pitting", 620, 726, (0, 0, .496, .6)), photo("ch06_pitting", 620, 726, (.503, 0, 1, .6)),
        photo("ch06_pitting_brown", 620, 726, (.516, .1, .995, 1))], 3),
    # Open RN (CVTC) photos, 940 x 788: enlarged to 1200 px wide.
    lungs_back=lambda: save("cns06/cns06_lungs_back_photo.jpg", whole("ch06_lungs_back", 1200)),
    lungs_front=lambda: save("cns06/cns06_lungs_front_photo.jpg", whole("ch06_lungs_front", 1200)),
    # The side view with its labels, without the white margin.
    lungs_side=lambda: save("cns06/cns06_lungs_side_photo.jpg", whole("ch06_lungs_side", 1200, (20 / 1545, 190 / 2000, 1510 / 1545, 1810 / 2000))),
    heart_areas=lambda: save("cns06/cns06_heart_ribs_photo.jpg", photo("ch06_heart_ribs", 1166, 980, (0, .085, 1, .925))),
    # 1, dorsalis pedis (BCIT DSC_2314, the near foot); 2, posterior tibial (BCIT DSC_2315, the far foot).
    pulse_sites=lambda: sheet("cns06/cns06_pulse_sites_photo.jpg", [
        photo("ch06_pedal", 792, 594, (0, .34, .72, 1), mid=(.3, .5)),
        photo("ch06_tibial", 792, 594, (.42, 0, 1, .82), mid=(.5, .5))], 2),
    # Indirect percussion (Toronto Metropolitan University, CC BY-NC 4.0); pupil check and arm strength (Open RN, CC BY 4.0). Whole pictures, resized.
    percussion=lambda: save("cns06/cns06_percussion_photo.jpg", whole("ch06_percussion", 1380)),
    pupil_light=lambda: save("cns06/cns06_pupil_light_photo.jpg", whole("ch06_pupil_light", 1600)),
    arm_strength=lambda: save("cns06/cns06_arm_strength_photo.jpg", whole("ch06_arm_strength", 1600)),
    # Gray's Anatomy plates 812 and 814 (public domain, Commons SVG rendered on white): the hands only.
    hand_nerves=lambda: save("cns06/cns06_hand_nerves_photo.jpg", whole("ch06_arm_nerves", 1600, (0, .585, 1, 1))),
    # OpenStax Anatomy and Physiology 2e, Figure 23.14, whole.
    swallow_steps=lambda: save("cns06/cns06_swallow_steps_photo.jpg", whole("ch06_deglutition", 1017)),
)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
