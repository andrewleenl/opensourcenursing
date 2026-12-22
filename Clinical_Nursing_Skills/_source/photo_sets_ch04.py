"""Make the photo figures of Chapter 4 from the downloads in photos/ (ch04_*.jpg), which are never changed.

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch04.py              (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch04.py float_heels  (one figure)

The credit for each photo is in figures_ch04.py, under source=. After a change, run resolve_figures.py 04.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from photo_figures import photo, sheet, save

FIGS = dict(
    # Open RN Nursing Assistant Figure 8.6 is two photos side by side (1009 x 572): split, enlarged and numbered.
    float_heels=lambda: sheet("cns04/cns04_float_heels_photo.jpg", [
        photo("ch04_foam_boot", 640, 714, (0, 0, 513 / 1009, 1)),
        photo("ch04_foam_boot", 640, 714, (518 / 1009, 0, 1, 1))], 2),
)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
