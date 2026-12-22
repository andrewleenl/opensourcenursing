"""Make the photo figures of Chapter 9 from the downloads in photos/ (ch09_*.jpg), which are never changed.

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch09.py                (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch09.py closed_system  (one figure)

The credit for each photo is in figures_ch09.py, under source=. After a change, run resolve_figures.py 09.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from photo_figures import photo, sheet, save, HERE

def wick():
    """Figure 1 (a) and (b) of Calle Medina et al. (2025): each whole, centred on a white panel of the same size."""
    cells = []
    for n in ("ch09_wick", "ch09_wick_pump"):
        im = Image.open(os.path.join(HERE, "photos", n + ".jpg")).convert("RGB"); k = min(680 / im.width, 500 / im.height)
        im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS); c = Image.new("RGB", (700, 540), "white"); c.paste(im, ((700 - im.width) // 2, (540 - im.height) // 2)); cells.append(c)
    sheet("cns09/cns09_wick_photo.jpg", cells, 2)

W, H = 1417, 1011
FIGS = dict(
    wick=wick,
    # Panels A and B of Figure 1 in Wright et al. (2025), without their letters.
    scan_screen=lambda: sheet("cns09/cns09_scan_screen_photo.jpg", [
        photo("ch09_bladder_scan", 720, 654, (150 / W, 95 / H, 745 / W, 636 / H)), photo("ch09_bladder_scan", 720, 654, (862 / W, 90 / H, 1302 / W, 490 / H))], 2),
    # BCcampus DSC_1800 and DSC_1801 (female manikin, sterile gloves): 1, labia held apart, cleaning with a swab in
    # forceps; 2, labia still held apart, catheter going into the urethral opening.
    female_land=lambda: sheet("cns09/cns09_female_land_photo.jpg", [
        photo("ch09_cath_clean", 792, 700, (.05, 0, 1, .85), mid=(.5, .5)),
        photo("ch09_cath_insert", 792, 700, (0, .05, .95, .95), mid=(.5, .5))], 2),
    # Open RN Nursing Assistant, Landon Cerny: catheter strapped to the thigh, tubing to a bag on the bed frame.
    closed_system=lambda: save("cns09/cns09_closed_system_photo.jpg", photo("ch09_closed_system", 1300, 1382)),
    # BCcampus DSC_1773: syringe on the balloon port, water coming back into it.
    # Commons, 26RIJNA2020 (CC0): drainage bag with blood in the urine. The photo was taken sideways: turned upright.
    blood_bag=lambda: save("cns09/cns09_blood_bag_photo.jpg", photo("ch09_blood_bag", 1600, 1200).transpose(Image.ROTATE_90)),
    # BCcampus DSC_1770 and DSC_1774: 1, undoing the securement device; 2, drawing the catheter out.
    # Taking out a catheter, in order (female manikin): 1 securement device, 2 balloon, 3 catheter.
    removal=lambda: sheet("cns09/cns09_removal_photo.jpg", [
        photo("ch09_remove_secure", 660, 520, mid=(.7, .5)), photo("ch09_deflate", 660, 520, mid=(.9, .5)), photo("ch09_remove_pull", 660, 520, mid=(.2, .5))], 3),
)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
