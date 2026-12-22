"""Make the photo figures of Chapter 9 from the downloads in photos/ (ch09_*.jpg), which are never changed.

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch09.py                (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch09.py closed_system  (one figure)

The credit for each photo is in figures_ch09.py, under source=. After a change, run resolve_figures.py 09.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from photo_figures import photo, sheet, save, HERE

FIGS = dict(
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
    remove_steps=lambda: sheet("cns09/cns09_remove_steps_photo.jpg", [
        photo("ch09_remove_secure", 792, 594), photo("ch09_remove_pull", 792, 594)], 2),
    deflate=lambda: save("cns09/cns09_deflate_photo.jpg", photo("ch09_deflate", 1600, 1000, (.0, .05, 1, 1), mid=(.6, .5))),
)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
