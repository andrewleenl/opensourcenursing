"""Make the photo figures of Chapter 20 from the downloads in photos/ (ch20_*.jpg), which are never changed.

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch20.py            (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch20.py length     (one figure)

The credit for each photo is in figures_ch20.py, under source=. After a change, run resolve_figures.py 20.
"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from photo_figures import photo, sheet, save, HERE

FIGS = dict(
    # A child measured lying down on a length board (CDC PHIL 30507), cropped to the board.
    length=lambda: save("cns20/cns20_length_photo.jpg", photo("ch20_length", 1800, 822, (0, .26, 1, .72))),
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
    peribottle=lambda: save("cns20/cns20_peribottle_photo.jpg", photo("ch20_openstax_peribottle", 650, 1015)),
)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
