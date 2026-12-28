"""Make the photo figures of Chapter 18 (Safety) from the downloads in photos/.

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch18.py         (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch18.py zones   (one figure)

The files in photos/ (ch18_*.jpg) are the pictures as downloaded; they are never changed (the FDA drawing was taken
out of the PDF as PNG and saved as JPG). This script only crops, places side by side and numbers. The credit for each
picture is under source= in figures_ch18.py. Then run resolve_figures.py 18.
"""
import sys
from photo_figures import photo, sheet, save

OUT = "cns18/cns18_{}_photo.jpg"


def room():
    # 1: a ready room, the lower part of a tall photo; 2: the client's own shoe, put on with the heel in
    sheet(OUT.format("room"), [photo("ch18_patient_room", 800, 760, (0, .40, 1, 1), mid=(.5, .6)),
                               photo("ch18_footwear", 800, 760, mid=(.55, .5))], 2)


def zones():
    save(OUT.format("zones"), photo("ch18_fda_zones", 800, 710))


def recovery():
    """1 the turn, 2 the finished position. Chapter 19 uses the same file."""
    for out in (OUT.format("recovery"), "cns19/cns19_recovery_photo.jpg"):
        sheet(out, [
            photo("ch18_recovery_turn", 900, 640, (.08, .24, .87, .96), mid=(.5, 1)),
            photo("ch18_recovery_done", 900, 640, (.08, .24, .87, .96), mid=(.5, 1))], 2)


def quick_tie():
    sheet("cns18/cns18_tie_photo.jpg", [photo("ch18_tie1", 522, 500, mid=(.3, .5)), photo("ch18_tie2", 522, 500, mid=(.4, .5)), photo("ch18_tie3", 522, 500, mid=(.3, .5))], 3, numbers=False)


SETS = dict(quick_tie=quick_tie, room=room, zones=zones, recovery=recovery)

if __name__ == "__main__":
    for k in sys.argv[1:] or SETS: SETS[k]()
