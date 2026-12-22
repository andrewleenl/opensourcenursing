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

FIGS = dict(set_parts=set_parts, piggyback=piggyback, site_problems=site_problems)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
