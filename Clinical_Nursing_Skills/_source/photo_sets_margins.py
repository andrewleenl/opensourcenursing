"""Add a thin white margin to figures whose labels touch the edge of the picture. Nothing in the picture changes.

    python Clinical_Nursing_Skills\\_source\\photo_sets_margins.py

Run it after the photo_sets_chNN.py that makes the picture on the left. The book uses the file on the right.
"""
import os
from PIL import Image
from photo_figures import save, IMG

# picture made by photo_sets_chNN.py: (left, top, right, bottom), in hundredths of its width
MARGINS = {
    "cns04/cns04_stages_photo.jpg": (1, 0, 3, 0),
    "cns05/cns05_oral_pair_photo.jpg": (2, 0, 0, 0),
    "cns06/cns06_motor_photo.jpg": (3, 3, 3, 3),
    "cns11/cns11_np_place_photo.jpg": (0, 0, 1, 1),
    "cns11/cns11_levine_cut.jpg": (3, 0, 5, 0),
    "cns12/cns12_sublingual_photo.jpg": (0, 0, 3, 0),
    "cns20/cns20_fundus_photo.jpg": (3, 0, 3, 0),
    "cns20/cns20_bladder_photo.jpg": (3, 0, 3, 0),
    "cns20/cns20_cbi_photo.jpg": (2, 0, 0, 0),
}

def new_name(p): return p.replace("_photo.jpg", "_margin_photo.jpg").replace("_cut.jpg", "_margin_photo.jpg")

if __name__ == "__main__":
    for p, m in MARGINS.items():
        im = Image.open(os.path.join(IMG, p)).convert("RGB"); l, t, r, b = (round(x * im.width / 100) for x in m)
        s = Image.new("RGB", (im.width + l + r, im.height + t + b), "white"); s.paste(im, (l, t)); save(new_name(p), s)
