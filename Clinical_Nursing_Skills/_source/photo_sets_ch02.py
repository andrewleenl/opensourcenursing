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


def ppe_order():
    """The four pieces in the order they go on: 1 gown, 2 mask, 3 visor, 4 gloves. The two wide photos stand one above the other."""
    h = 900; m = (h - GAP) // 2
    c = [photo("ch02_auckland_gown", 560, h, mid=(.5, .5)), photo("ch02_auckland_mask", 780, m, (0, .055, 1, .715)),
         photo("ch02_auckland_visor", 780, m, (.1, .295, .86, .835)), photo("ch02_auckland_gloves", 620, h, (.065, .12, 1, 1), mid=(.5, .3))]
    s = Image.new("RGB", (560 + 780 + 620 + 2 * GAP, h), "white")
    for i, (x, y) in enumerate([(0, 0), (560 + GAP, 0), (560 + GAP, m + GAP), (560 + 780 + 2 * GAP, 0)]):
        s.paste(number(c[i], i + 1), (x, y))
    save("cns02/cns02_ppe_order_photo.jpg", s)


def needle():
    """The same safety syringe: 1 needle exposed, 2 shield locked over it."""
    row("cns02/cns02_needle_photo.jpg", [photo("ch02_needle_open", 1000, 740), photo("ch02_needle_shut", 680, 740, (0, .045, .59, 1))])


def n95():
    """Two shapes of N95 respirator: 1 cup shape from outside, 2 cup shape from inside, 3 duckbill, folded flat."""
    row("cns02/cns02_n95_photo.jpg", [photo("ch02_n95_front", 420, 560, (.195, .11, .775, .67)), photo("ch02_n95_inside", 560, 560, (.185, .2, .815, .64)), photo("ch02_duckbill", 751, 560)])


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


def doff():
    """Three strips of drawings cut from the CDC poster "Sequence for Putting On and Removing PPE" (pages rendered at
    300 dpi, kept whole in photos/): 1 taking off gloves (Example 1), 2 taking off eye protection (Example 2, where the
    gown is already off), 3 taking off a mask or respirator (Example 1). Only cropped, stacked and numbered."""
    W = 1080
    def strip(name, box):
        im = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "photos", name + ".jpg")).convert("RGB").crop(box)
        return im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
    cells = [strip("ch02_cdc_ppe_p1", (1365, 489, 2436, 1035)), strip("ch02_cdc_ppe_p2", (1356, 1581, 2436, 1866)),
             strip("ch02_cdc_ppe_p1", (1365, 2100, 2436, 2466))]
    s = Image.new("RGB", (W, sum(c.height for c in cells) + GAP * (len(cells) - 1)), "white")
    y = 0
    for i, c in enumerate(cells):
        s.paste(number(c, i + 1), (0, y)); y += c.height + GAP
    save("cns02/cns02_doff_photo.jpg", s)


def signs():
    """The three CDC door signs (contact, droplet, airborne), each a whole page rendered at 200 dpi, side by side."""
    cells = [photo("ch02_cdc_sign_" + n, 800, 1035) for n in ("contact", "droplet", "airborne")]
    s = Image.new("RGB", (800 * 3 + GAP * 2, 1035), "white")
    for i, c in enumerate(cells): s.paste(c, (i * (800 + GAP), 0))
    save("cns02/cns02_signs_photo.webp", s)


FIGS = dict(ppe_order=ppe_order, n95=n95, needle=needle, hamper=hamper, rub=rub, monitor=monitor, doff=doff, signs=signs)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
