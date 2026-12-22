"""Chapter 14: build the photo figures from the downloads in photos/ (never changed).

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch14.py            (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch14.py piggyback  (one figure)

The credits are in figures_ch14.py, under source=. After a change, run resolve_figures.py 14.
"""
import os, sys
from PIL import Image
from photo_figures import photo, sheet, save, HERE

P = os.path.join(HERE, "photos")

def margin(name, out, pad=40, longest=1800):
    im = Image.open(os.path.join(P, name)).convert("RGB"); im.thumbnail((longest, longest), Image.LANCZOS)
    s = Image.new("RGB", (im.width + 2 * pad, im.height + 2 * pad), "white"); s.paste(im, (pad, pad)); save(out, s)

def set_parts():
    """The OpenStax labelled drawing of a primary and a secondary set, as it is, with a white margin."""
    margin("ch14_tubing_setup.jpg", "cns14/cns14_set_parts_photo.jpg")

def piggyback():
    """1, the drug bag hung higher than the primary bag; 2, the secondary line joined at the upper port."""
    sheet("cns14/cns14_piggyback_photo.jpg", [photo("ch14_piggyback_hung", 700, 1000, (0, .02, 1, .97), mid=(.5, .3)),
                                              photo("ch14_piggyback_port", 700, 1000, (.22, 0, .82, 1), mid=(.5, .5))], 2)

def site_problems():
    """1, infiltration; 2, extravasation: two OpenStax drawings at the same height."""
    sheet("cns14/cns14_site_problems_photo.jpg", [photo("ch14_infiltration_drawing", 1200, 603), photo("ch14_extravasation_drawing", 1200, 603, mid=(.5, .5))], 1)

def plain(name, out, crop=None, longest=1600):
    """One open photo, whole or cropped (left, top, right, bottom, from 0 to 1), no larger than the book needs."""
    im = Image.open(os.path.join(P, name)).convert("RGB")
    if crop: im = im.crop(tuple(round(c * s) for c, s in zip(crop, im.size * 2)))
    im.thumbnail((longest, longest), Image.LANCZOS); save(out, im)

def flush_steps():
    """1, air out of the prefilled syringe; 2, scrub the cap; 3, flush."""
    sheet("cns14/cns14_flush_steps_photo.jpg", [photo("ch14_flush_syringe", 700, 700, mid=(.5, .2)), photo("ch14_flush_scrub", 700, 700, mid=(.45, .4)),
                                                photo("ch14_flush_push", 700, 700, mid=(.3, .6))], 3)

def iv_push():
    plain("ch14_iv_push.jpg", "cns14/cns14_iv_push_photo.jpg")

def removal():
    """1, the dressing comes off; 2, gauze over the site as the catheter slides out; 3, pressure."""
    sheet("cns14/cns14_removal_photo.jpg", [photo("ch14_remove_dressing", 792, 594), photo("ch14_remove_catheter", 792, 594), photo("ch14_remove_press", 792, 594)], 3)

def blood_check():
    plain("ch14_blood_check.jpg", "cns14/cns14_blood_check_photo.jpg")

def pump_channels():
    plain("ch14_pump_channels.jpg", "cns14/cns14_pump_channels_photo.jpg", (0, .04, 1, .80), 1400)

def tubing_label():
    """1, the label below the drip chamber; 2, the same photo, closer."""
    from photo_figures import number
    im = Image.open(os.path.join(P, "ch14_tubing_label.jpg")).convert("RGB"); W, H = im.size; b = im.crop((round(.18 * W), 0, round(.92 * W), round(.95 * H))); k = b.width / 722
    a = b.crop((round(150 * k), round(60 * k), round(640 * k), b.height)); c = b.crop((round(200 * k), round(1020 * k), round(500 * k), round(1290 * k)))
    a, c = (i.resize((round(i.width * 900 / i.height), 900), Image.LANCZOS) for i in (a, c)); s = Image.new("RGB", (a.width + 10 + c.width, 900), "white")
    s.paste(number(a, 1), (0, 0)); s.paste(number(c, 2), (a.width + 10, 0)); save("cns14/cns14_tubing_label_close_photo.jpg", s)

FIGS = dict(bag_level=lambda: save("cns14/cns14_bag_level_photo.jpg", photo("ch14_two_bags", 864, 570, (.03, .335, .57, .715))),
    set_parts=set_parts, piggyback=piggyback, site_problems=site_problems, flush_steps=flush_steps, iv_push=iv_push, removal=removal,
            blood_check=blood_check, pump_channels=pump_channels, tubing_label=tubing_label)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
