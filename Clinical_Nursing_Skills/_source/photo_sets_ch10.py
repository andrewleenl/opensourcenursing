"""Photo figures for Chapter 10, rebuilt from the downloads in photos/ (never changed).

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch10.py          (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch10.py side     (one figure)

Credits are in figures_ch10.py under source=. After a change, run resolve_figures.py 10.
"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from photo_figures import photo, sheet, save, HERE

def whole(name):
    return Image.open(os.path.join(HERE, "photos", name + ".jpg")).convert("RGB")

FIGS = dict(
    # BCIT drawing as printed in OpenStax Clinical Nursing Skills, Figure 14.26 (880 x 619): used as it is.
    supp_place=lambda: save("cns10/cns10_supp_place_photo.jpg", whole("ch10_supp_rectal")),
    # Two photos of one ileostomy: from the front at an angle, and from the side.
    side=lambda: sheet("cns10/cns10_side_photo.jpg", [photo("ch10_spout_front", 760, 760, (.15, .1, .85, .95), mid=(.5, .55)),
                                                     photo("ch10_spout_side", 760, 760, (.05, .2, .9, .95), mid=(.6, .55))], 2),
    # Second pass. BCIT DSC_1284: gloved hands cutting the barrier opening along the printed size guide.
    sizing=lambda: save("cns10/cns10_sizing_photo.jpg", photo("ch10_sizing_cut", 1500, 1000, (.12, 0, 1, 1), mid=(.5, .5))),
    # Second pass. 1, healthy ileostomy (Salicyna, Commons); 2, ischemia and necrosis (Tsujinaka et al. 2023, Cureus Fig 3).
    colours=lambda: sheet("cns10/cns10_colours_pair_photo.jpg", [photo("ch10_stoma_healthy", 740, 560, (.1, .05, .9, .95), mid=(.5, .5)),
                                                           photo("ch10_stoma_ischemia", 740, 560, (.02, .04, 1, 1))], 2),
)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
