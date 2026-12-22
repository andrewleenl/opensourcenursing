"""Make the photo figures of Chapter 5 from the downloads in photos/ (ch05_*.jpg), which are never changed.

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch05.py            (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch05.py cuff_fit   (one figure)

The credit for each photo is in figures_ch05.py, under source=. After a change, run resolve_figures.py 05.
"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from photo_figures import photo, sheet, save, HERE

FIGS = dict(
    # 1, cuff sizes (Vital Sign Measurement Across the Lifespan); 2, the artery mark over the brachial artery (U.S. Marine Corps).
    cuff_fit=lambda: sheet("cns05/cns05_cuff_fit_photo.jpg", [
        photo("ch05_cuff_sizes", 792, 528),
        photo("ch05_cuff_artery", 792, 528)], 2),
)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
