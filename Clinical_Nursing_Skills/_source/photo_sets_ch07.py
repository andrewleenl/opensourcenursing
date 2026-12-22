"""Make the photo figures of Chapter 7 from the downloads in photos/ (ch07_*.jpg), which are never changed.

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch07.py            (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch07.py pca_pump   (one figure)

The credit for each photo is in figures_ch07.py, under source=. After a change, run resolve_figures.py 07.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from photo_figures import photo, sheet, save, HERE

FIGS = dict(
    # 1, an IV morphine PCA pump with its cassette and the client's button on a cord (Commons PCA-02.JPG);
    # 2, an epidural PCA pump whose screen shows the PCA dose, lockout and 1-hour limit (Commons PCA-01.JPG).
    pca_pump=lambda: sheet("cns07/cns07_pca_pump_photo.jpg", [
        photo("ch07_pca_iv", 760, 900, (.04, 0, 1, 1), mid=(.75, .5)),
        photo("ch07_pca_epidural", 760, 900, (0, .03, 1, .98), mid=(.5, .3))], 2),
    # 1, a hydromorphone 2 mg/mL vial; 2, a morphine 5 mg/mL vial (both Commons, Vaprotan, CC BY-SA 3.0).
    opioid_vials=lambda: sheet("cns07/cns07_opioid_vials_photo.jpg", [
        photo("ch07_vial_hydromorphone", 792, 594),
        photo("ch07_vial_morphine", 792, 594)], 2),
)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
