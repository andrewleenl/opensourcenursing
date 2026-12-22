"""Photo figures for Chapter 12, rebuilt from the downloads in photos/ (never changed).

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch12.py              (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch12.py sublingual   (one figure)

Credits are in figures_ch12.py under source=. After a change, run resolve_figures.py 12.
"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from photo_figures import photo, sheet, save, HERE

def padded(name, w, h):
    """The whole picture, centred on a white page of w x h (it is not enlarged)."""
    im = Image.open(os.path.join(HERE, "photos", name + ".jpg")).convert("RGB")
    page = Image.new("RGB", (w, h), "white"); page.paste(im, ((w - im.width) // 2, (h - im.height) // 2)); return page

FIGS = dict(
    # OpenStax Figures 12.2 and 12.3 (their own labels), one above the other.
    sublingual=lambda: sheet("cns12/cns12_sublingual_photo.jpg", [photo("ch12_sublingual", 875, 454), photo("ch12_buccal", 875, 454, mid=(1, .5))], 1),
    # OpenStax Figure 14.12 (its own labels, a and b).
    ear=lambda: save("cns12/cns12_ear_ages_photo.jpg", photo("ch12_openstax_ear", 1600, 671)),
    # OpenStax Figure 14.23 (696 x 798), on a white margin so the page is 800 x 860.
    # OpenStax Figure 11.7 (1301 x 1257), as it is: an eMAR entry for a made-up client.
    emar=lambda: save("cns12/cns12_emar_photo.jpg", photo("ch12_emar", 1301, 1257)),
    vaginal=lambda: save("cns12/cns12_vaginal_photo.jpg", padded("ch12_vaginal_applicator", 800, 860)),
)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
