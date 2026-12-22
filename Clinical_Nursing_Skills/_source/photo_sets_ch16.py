"""Make the photo figures of Chapter 16 (Respiratory care) from the downloads in photos/.

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch16.py            (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch16.py chambers   (one figure)

The files in photos/ (ch16_*.jpg) are the pictures as downloaded; they are never changed. This script only crops,
places side by side, numbers, and (for np_path) draws the path of the catheter over an open illustration.
The credit for each picture is under source= in figures_ch16.py. Then run resolve_figures.py 16.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
from photo_figures import photo, sheet, save, number, GAP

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
    """The middle row of the drawing, with the name of each device on a white strip below it (Andrew, December 21, 2026)."""
    im = Image.open(os.path.join(HERE, "photos", "ch16_devices_pack.png")).convert("RGBA")
    im = Image.alpha_composite(Image.new("RGBA", im.size, "white"), im).convert("RGB")
    row = im.crop((0, round(.355 * im.height), im.width, round(.627 * im.height)))
    row = row.resize((2400, round(2400 * row.height / row.width)), Image.LANCZOS)
    s = Image.new("RGB", (2400, row.height + 136), "white"); s.paste(row, (0, 0))
    d = ImageDraw.Draw(s); f = ImageFont.truetype("segoeuib.ttf", 45)
    names = ("Nasal\nprongs", "Simple\nmask", "Mask with\nreservoir bag", "Venturi\nmask", "High-flow\nnasal prongs", "Non-invasive\nventilation mask")
    for x, name in zip((.087, .2525, .4175, .579, .745, .909), names):       # the middle of each person
        d.multiline_text((x * 2400, row.height + 8), name, font=f, fill="#1a1a1a", anchor="ma", align="center", spacing=6)
    save("cns16/cns16_devices_row_photo.jpg", s)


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

FIGS = dict(suction_catheter=suction_catheter, wall_suction=wall_suction, suction_port=suction_port, trach_care=trach_care, trach_kit=trach_kit, devices=devices, flowmeter=flowmeter, cylinder=cylinder, yank_where=yank_where, trach_in=trach_in,
            ties=ties, chambers=chambers)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
