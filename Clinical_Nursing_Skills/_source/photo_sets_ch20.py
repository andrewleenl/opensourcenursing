"""Make the photo figures of Chapter 20 from the downloads in photos/ (ch20_*.jpg), which are never changed.

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch20.py            (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch20.py length     (one figure)

The credit for each photo is in figures_ch20.py, under source=. After a change, run resolve_figures.py 20.
"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from photo_figures import photo, sheet, save, HERE

EW, EH = 1135, 1071
def skin():
    """Skin-to-skin contact: a baby minutes old, and a baby born early in a hospital in Cameroon."""
    from photo_figures import number
    s = Image.new("RGB", (1490, 740), "white")
    for i, (n, b) in enumerate((("skin2skin_crop", None), ("kangaroo_5086", (330, 330, 1282, 1282)))):
        im = Image.open(os.path.join(HERE, "photos", f"ch20_{n}.jpg")).convert("RGB"); im = im.crop(b) if b else im
        q = min(im.size); x = (im.width - q) // 2; y = (im.height - q) // 2
        s.paste(number(im.crop((x, y, x + q, y + q)).resize((740, 740), Image.LANCZOS), i + 1), (i * 750, 0))
    save("cns20/cns20_skin_pair_photo.jpg", s)


def measure():
    """OpenStax Figure 12.5: oral syringe, dosing cup, dropper and dosing spoon, numbered, two to a row."""
    from PIL import Image
    from photo_figures import number, HERE
    im = Image.open(os.path.join(HERE, "photos", "ch20_measure_os125.jpg")).convert("RGB"); W, rows, n = 840, [], 0
    for boxes in (((0, 0, 250, 407), (327, 72, 623, 407)), ((700, 72, 991, 407), (1069, 0, 1298, 407))):
        ps = [im.crop(x) for x in boxes]; h = round((W - 10) / sum(q.width / q.height for q in ps)); row = Image.new("RGB", (W, h), "white"); x = 0
        for q in ps:
            q = q.resize((round(h * q.width / q.height), h), Image.LANCZOS); n += 1; row.paste(number(q, n), (x, 0)); x += q.width + 10
        rows.append(row)
    s = Image.new("RGB", (W, rows[0].height + 10 + rows[1].height), "white"); s.paste(rows[0], (0, 0)); s.paste(rows[1], (0, rows[0].height + 10))
    save("cns20/cns20_measure_photo.jpg", s)

FIGS = dict(measure=measure, skin=skin, 
    # The four photos of the CDC sheet, without its words (they are in the caption).
    express=lambda: sheet("cns20/cns20_express_photo.jpg", [photo("ch20_express", 720, 515, (x / EW, y / EH, (x + 476) / EW, (y + 340) / EH)) for y in (66, 574) for x in (72, 648)], 2),
    # The foot end of a length board (CDC PHIL 30507), cropped so that the child's face is not shown.
    length=lambda: save("cns20/cns20_footboard_photo.jpg", photo("ch20_length", 930, 975, (.612, .35, .92, .675))),
    # OpenStax line drawings, 780 and 762 px wide: enlarged so that they print sharply.
    fundus=lambda: save("cns20/cns20_fundus_photo.jpg", photo("ch20_fundus", 1560, 1206)),
    twohand=lambda: save("cns20/cns20_twohand_photo.jpg", photo("ch20_massage", 1143, 1203)),
    # 1, cuffs from thigh size to newborn size (TMU); 2, a newborn cuff with its range marks (Commons).
    cuff=lambda: sheet("cns20/cns20_cuff_photo.jpg", [
        photo("ch20_cuff_sizes", 792, 594),
        photo("ch20_cuff_neonatal", 792, 594)], 2),
    # 1, the OpenStax drawing of the whole system (Medical-Surgical Nursing Fig 20.11, 764 px wide, enlarged);
    # 2, a three-way catheter with its balloon filled (Commons, CC0), cropped to the ports and the balloon.
    cbi=lambda: sheet("cns20/cns20_cbi_photo.jpg", [
        photo("ch20_openstax_cbi", 880, 1019),
        photo("ch20_cbi_catheter", 880, 1019, (.14, 0, .78, 1), mid=(.5, .5))], 2),
    # OpenStax Maternal-Newborn Nursing: Fig 18.7 (pads, as is), Fig 20.2 (empty margins cropped), Fig 20.11 (as is).
    lochiapads=lambda: save("cns20/cns20_lochiapads_photo.jpg", photo("ch20_openstax_lochiapads", 1350, 592)),
    bladder=lambda: save("cns20/cns20_bladder_photo.jpg", photo("ch20_openstax_bladder", 1334, 600, (0, .12, 1, .854))),
    latch=lambda: save("cns20/cns20_latch_steps_photo.jpg", photo("ch20_openstax_latch", 1299, 733)),
    peribottle=lambda: save("cns20/cns20_peribottle_photo.jpg", photo("ch20_openstax_peribottle", 650, 1015)),
)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
