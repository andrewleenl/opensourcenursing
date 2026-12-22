"""Photo figures for Chapter 11, rebuilt from the downloads in photos/ (never changed).

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch11.py          (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch11.py np       (one figure)

Credits are in figures_ch11.py under source=. After a change, run resolve_figures.py 11.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from photo_figures import photo, sheet

FIGS = dict(
    # 1: lancets for a home lancing pen; 2: single-use safety lancets.
    lancets=lambda: sheet("cns11/cns11_lancet_types_photo.jpg", [photo("ch11_meter", 792, 594), photo("ch11_lancets", 792, 594)], 2),
    # Two crops of the Open RN photo of a closed drainage system (whole picture: Chapter 9): 1, the tubing on the leg; 2, the port close up.
    port=lambda: sheet("cns11/cns11_port_photo.jpg", [photo("ch09_closed_system", 792, 594, (.40, .02, .87, .37)),
                                                     photo("ch09_closed_system", 792, 594, (.60, .045, .77, .165))], 2),
    # 1: panel (b) of OpenStax Figure 10.13 (sides of the fingertips); 2: BCIT photo of a fingerstick (OpenStax Figure 10.12).
    finger=lambda: sheet("cns11/cns11_finger_photo.jpg", [photo("ch11_puncture_sites", 480, 600, (.345, 0, .655, .88)),
                                                         photo("ch11_fingerstick", 480, 600, mid=(.55, .5))], 2),
    # 1: the swab goes straight back (Navy Medicine photo); 2: the path inside the head (OpenStax Figure 10.6).
    # The OpenStax drawing (ch11_np_drawing) is no longer used: its swab points up and stops short of the nasopharynx.
    # 2 and 3 are the CDC's "proper" and "improper" swab placement, from its NP specimen collection guide.
    np=lambda: sheet("cns11/cns11_np_place_photo.jpg", [photo("ch11_np_photo", 700, 700, mid=(.45, .5)),
                                                       photo("ch11_np_proper", 700, 700), photo("ch11_np_improper", 700, 700)], 3),
)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
