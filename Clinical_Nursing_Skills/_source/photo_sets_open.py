"""Figures made from open images that replaced the last drawings made for this book (December 21, 2026).

    python Clinical_Nursing_Skills\\_source\\photo_sets_open.py            (every figure)

The downloads are in photos/open_* and are never changed. Credits are under source= in figures_chNN.py.
"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from photo_figures import photo, sheet, save, HERE

def whole(name, w=0, h=0):
    """The whole picture, centred on white when the page (w x h) is larger."""
    im = Image.open(os.path.join(HERE, "photos", name + ".jpg")).convert("RGB")
    page = Image.new("RGB", (max(w, im.width), max(h, im.height)), "white")
    page.paste(im, ((page.width - im.width) // 2, (page.height - im.height) // 2)); return page

def breaths():
    """The four graphs without the notes beside them: normal, Biot, Kussmaul, Cheyne-Stokes."""
    cells = []
    for y in (.03, .27, .513, .766):
        page = Image.new("RGB", (900, 432), "white"); page.paste(photo("open_breath", 800, 432, (.03, y, .53, y + .191)), (100, 0)); cells.append(page)
    sheet("cns05/cns05_breaths_photo.jpg", cells, 2)

FIGS = dict(
    seal=lambda: save("cns02/cns02_seal_photo.jpg", whole("open_n95")),
    breaths=breaths,
    motor=lambda: save("cns06/cns06_motor_photo.jpg", whole("open_motor")),
    np_path=lambda: save("cns16/cns16_airway_photo.jpg", photo("ch16_blausen_upper_airway", 1800, 1387, (0, 0, 1, .876))),
    zones=lambda: save("cns16/cns16_zones_photo.jpg", whole("open_zones")),
    ct_emerg=lambda: save("cns16/cns16_dressing_photo.jpg", whole("open_tempd", 820, 760)),
    hands=lambda: save("cns19/cns19_compress_photo.jpg", photo("compress", 1010, 1235, (0, 0, .526, .9))),
    nasal=lambda: save("cns19/cns19_nasal_photo.jpg", whole("open_nasal", 1200, 500)),
    diapers=lambda: sheet("cns20/cns20_diapers_photo.jpg", [photo("open_mec", 650, 867), photo("open_bfst", 650, 867)], 2),
)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
