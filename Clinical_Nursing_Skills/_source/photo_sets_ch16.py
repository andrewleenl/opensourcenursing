"""Make the photo figures of Chapter 16 (Respiratory care) from the downloads in photos/.

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch16.py            (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch16.py chambers   (one figure)

The files in photos/ (ch16_*.jpg) are the pictures as downloaded; they are never changed. This script only crops,
places side by side, numbers, and (for np_path) draws the path of the catheter over an open illustration.
The credit for each picture is under source= in figures_ch16.py. Then run resolve_figures.py 16.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
from photo_figures import photo, sheet, save, number, GAP, HERE

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "cns16/cns16_{}_photo.jpg"


def flowmeter():
    # 1: the whole meter on its oxygen outlet; 2: close-up, the middle of the ball is on the 2 L/min line
    sheet(OUT.format("flowmeter"), [photo("ch16_flowmeter", 700, 1000, mid=(.5, .5)),
                                    photo("ch16_flowmeter", 700, 1000, (.40, .25, .75, .50))], 2)


def cylinder():
    sheet(OUT.format("cylinder"), [photo("ch16_cylinder1", 700, 1050, mid=(.5, .4)),
                                   photo("ch16_cylinder2", 700, 1050)], 2)


def yank_where():
    save(OUT.format("yank_where"), photo("ch16_yankauer_mouth", 1600, 1034, (0, .15, .82, .95)))


def trach_in():
    save(OUT.format("trach_in"), photo("ch16_trach_model", 1600, 1060, (.08, 0, 1, 1), mid=(.5, .5)))


def ties():
    sheet(OUT.format("ties"), [photo("ch16_ties_velcro", 880, 640), photo("ch16_ties_twill", 880, 640)], 2)


def chambers():
    """1 collection chamber (tall, left); 2 water seal and air leak meter; 3 dry suction control (stacked, right)."""
    a = number(photo("ch16_cdu_collection", 560, 960, mid=(.5, .6)), 1)
    b = number(photo("ch16_cdu_waterseal", 900, 472, mid=(.5, .5)), 2)
    c = number(photo("ch16_cdu_suction", 900, 472, mid=(.5, .95)), 3)
    s = Image.new("RGB", (560 + GAP + 900, 960), "white")
    s.paste(a, (0, 0)); s.paste(b, (560 + GAP, 0)); s.paste(c, (560 + GAP, 472 + GAP))
    save(OUT.format("chambers"), s)


def devices():
    """The middle row of the drawing, three people across and two down, with the name of each device on a white strip below it."""
    im = Image.open(os.path.join(HERE, "photos", "ch16_devices_pack.png")).convert("RGBA")
    im = Image.alpha_composite(Image.new("RGBA", im.size, "white"), im).convert("RGB")
    mid = (.087, .2525, .4175, .579, .745, .909)                            # the middle of each person
    names = ("Nasal prongs", "Simple mask", "Mask with reservoir bag", "Venturi mask", "High-flow nasal prongs", "Non-invasive ventilation mask")
    w = round(.165 * im.width); strip = 66; f = ImageFont.truetype("segoeuib.ttf", 36)
    rows = [(round(.362 * im.height), round(.600 * im.height)), (round(.362 * im.height), round(.632 * im.height))]
    s = Image.new("RGB", (3 * w, sum(b - t for t, b in rows) + 2 * strip + 26), "white"); d = ImageDraw.Draw(s); y = 0
    for r, (t, b) in enumerate(rows):
        for c in range(3):
            k = 3 * r + c; x = round(mid[k] * im.width - w / 2)
            s.paste(im.crop((max(0, x), t, x + w, b)), (c * w + max(0, -x), y))
            d.text((c * w + w // 2, y + b - t + 8), names[k], font=f, fill="#1a1a1a", anchor="ma")
        y += b - t + strip + 26
    save("cns16/cns16_devices_grid_photo.jpg", s)


def wall_suction():
    """One BCcampus photo, cut in two: 1, the regulator on the wall; 2, the canister below it."""
    sheet("cns16/cns16_wall_suction_photo.jpg", [photo("ch16_wall_suction", 760, 760, (0, 0, 1, .36)),
                                                 photo("ch16_wall_suction", 760, 760, (0, .56, 1, 1))], 2)

def suction_port():
    """1, the thumb is off the control port; 2, the thumb covers it."""
    sheet("cns16/cns16_suction_port_photo.jpg", [photo("ch16_port_open", 800, 600), photo("ch16_port_covered", 800, 600)], 2)

def trach_care():
    """1, the old dressing comes off; 2, cleaning beside the stoma."""
    sheet("cns16/cns16_trach_care_photo.jpg", [photo("ch16_trach_dressing_off", 800, 600, (.1, 0, 1, 1)), photo("ch16_trach_clean", 800, 600)], 2)

def trach_kit():
    """The BCcampus photo of the emergency supplies, made smaller."""
    im = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "photos", "ch16_trach_kit.jpg")).convert("RGB")
    im.thumbnail((1600, 1600), Image.LANCZOS); save("cns16/cns16_trach_kit_photo.jpg", im)

def suction_catheter():
    """The Commons photo at full size, cropped to the package and the connector end of the catheter (the printed label is left out)."""
    im = Image.open(os.path.join(HERE, "photos", "ch16_suction_catheter.jpg")).convert("RGB")
    im = im.crop((0, 0, int(im.width * .55), int(im.height * .62))); save(OUT.format("suction_catheter"), im)

def sputum():
    """Three sputum jars and the colour scale, from Figure 2 of Sandhaus et al. (2020), without the shelf above."""
    im = Image.open(os.path.join(HERE, "photos", "ch16_sputum.jpg")).convert("RGB"); w, h = im.size
    im = im.crop((0, round(.4 * h), round(.95 * w), h)); save("cns16/cns16_sputum_photo.jpg", im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS))

def dressing():
    """The two panels of the OpenStax drawing side by side (they came one above the other), with their labels."""
    im = Image.open(os.path.join(HERE, "photos", "ch16_openstax_dressing.jpg")).convert("RGB")
    a, b = im.crop((100, 18, 735, 366)), im.crop((88, 389, 534, 737))
    out = Image.new("RGB", (a.width + b.width + 45, a.height + 16), "white")
    out.paste(a, (12, 8)); out.paste(b, (a.width + 33, 8))
    save(OUT.format("dressing_pair"), out.resize((1600, round(out.height * 1600 / out.width)), Image.LANCZOS))

def zones():
    """The OpenStax drawing: the meter enlarged, beside the head and hand of the person who uses it."""
    im = Image.open(os.path.join(HERE, "photos", "ch16_openstax_zones.jpg")).convert("RGB")
    a, b = im.crop((0, 322, 530, 945)), im.crop((632, 0, 1160, 640))
    a = a.resize((round(a.width * 1.4), round(a.height * 1.4)), Image.LANCZOS)
    out = Image.new("RGB", (a.width + b.width + 24, a.height + 20), "white")
    out.paste(b, (a.width + 24, out.height - b.height)); out.paste(a, (8, 10))
    save(OUT.format("zones_large"), out)

def is_types():
    """Incentive spirometers: 1 volume type, 2 flow type."""
    sheet("cns16/cns16_is_types_photo.jpg", [photo("ch16_is_volume", 792, 660, (.12, .06, 1, 1), mid=(0, .5)), photo("ch16_is_flow", 792, 660, (.17, 0, .84, 1))], 2)


FIGS = dict(is_types=is_types, dressing=dressing, zones=zones, sputum=sputum, suction_catheter=suction_catheter, wall_suction=wall_suction, suction_port=suction_port, trach_care=trach_care, trach_kit=trach_kit, devices=devices, flowmeter=flowmeter, cylinder=cylinder, yank_where=yank_where, trach_in=trach_in,
            ties=ties, chambers=chambers)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
