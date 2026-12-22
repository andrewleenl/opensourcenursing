"""Make the photo figures of Chapter 2 from the downloads in photos/ (ch02_*.jpg), which are never changed.

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch02.py           (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch02.py hamper    (one figure)

The credit for each photo is in figures_ch02.py, under source=. After a change, run resolve_figures.py 02.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageOps
from photo_figures import photo, sheet, save, number, GAP


def row(out, cells):
    """Pictures of the same height but different widths, side by side, numbered."""
    s = Image.new("RGB", (sum(c.width for c in cells) + GAP * (len(cells) - 1), cells[0].height), "white")
    x = 0
    for i, c in enumerate(cells):
        s.paste(number(c, i + 1), (x, 0)); x += c.width + GAP
    save(out, s)


def hamper():
    """1 a foot on the pedal of a metal bin, lid open; 2 two pedal bins in a hospital washroom (general and clinical waste)."""
    row("cns02/cns02_hamper_photo.jpg", [
        photo("ch02_pedal_bin_open", 675, 900),
        photo("ch02_hospital_bins", 960, 900, (.1, 0, .9, 1))])


def rub():
    """The eight pictures around the clock of Hegasy's poster, in order. The tan poster background becomes grey."""
    import numpy as np
    im = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "photos", "ch02_hegasy_handrub.jpg")).convert("RGB")
    k = im.width / 845; cells = []
    for i, (x, y) in enumerate([(359, 65), (505, 114), (563, 250), (508, 386), (362, 433), (216, 386), (160, 250), (215, 115)]):
        a = np.array(im.crop([round(v * k) for v in (x, y, x + 127, y + 125)]).resize((488, 480), Image.LANCZOS)).astype(int)
        a[np.abs(a - (216, 197, 168)).sum(axis=2) < 48] = (229, 229, 229)
        c = Image.new("RGB", (488, 570), (229, 229, 229)); c.paste(Image.fromarray(a.astype("uint8")), (0, 90)); cells.append(c)
    sheet("cns02/cns02_rubsteps_photo.jpg", cells, 4)


def monitor():
    """The lit screen of the room pressure monitor and its two lights. The download is stored on its side (EXIF)."""
    im = ImageOps.exif_transpose(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "photos", "ch02_room_monitor.jpg"))).convert("RGB")
    save("cns02/cns02_monitor_screen_photo.jpg", im.crop([round(c * s) for c, s in zip((.272, .492, .520, .628), im.size * 2)]))


FIGS = dict(hamper=hamper, rub=rub, monitor=monitor)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
