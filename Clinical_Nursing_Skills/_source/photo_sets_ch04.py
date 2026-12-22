"""Make the photo figures of Chapter 4 from the downloads in photos/ (ch04_*.jpg), which are never changed.

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch04.py              (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch04.py float_heels  (one figure)

The credit for each photo is in figures_ch04.py, under source=. After a change, run resolve_figures.py 04.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from photo_figures import photo, sheet, save

def shear2():
    """The two Open RN shear drawings as two figures, so that the words can be read: the client sliding down in bed, and the close-up."""
    import os
    from PIL import Image
    from photo_figures import HERE
    d = Image.open(os.path.join(HERE, "photos", "ch04_shear.jpg")).convert("RGB")
    a = d.crop((14, 14, 592, 672)); save("cns04/cns04_shear_slide_photo.jpg", a.resize((a.width * 2, a.height * 2), Image.LANCZOS))
    save("cns04/cns04_shear_close_photo.jpg", d.crop((596, 0, 2048, 789)))

def stages():
    """OpenStax Figures 8.2 to 8.6 with their labels: stage 1 (two skin tones) on top, then stages 2, 3, 4 and unstageable."""
    from PIL import Image
    from photo_figures import number, HERE
    def fit(n, w, h, box=None):
        im = Image.open(os.path.join(HERE, "photos", f"ch04_stage_os8{n}.jpg")).convert("RGB"); im = im.crop(box) if box else im; k = min(w / im.width, h / im.height)
        im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS); c = Image.new("RGB", (w, h), "white"); c.paste(im, ((w - im.width) // 2, (h - im.height) // 2)); return c
    s = Image.new("RGB", (1640, 1500), "white"); top = fit(2, 1500, 520, (0, 0, 1123, 396)); s.paste(top, (100, 0))
    for i, (n, x, y) in enumerate(((3, 100, 540), (4, 900, 540), (5, 100, 1030), (6, 900, 1030))):
        s.paste(fit(n, 800 if n == 6 else 700, 460, (0, 90, 618, 485) if n == 4 else None), (840 if n == 6 else x, y))
    for i, at in enumerate(((112, 418), (967, 418), (100, 896), (900, 906), (100, 1392), (905, 1392))):  # the empty corner under each block
        s.paste(number(Image.new("RGB", (84, 84), "white"), i + 1), at)
    save("cns04/cns04_stages_photo.jpg", s.crop((80, 0, 1640, 1490)))

FIGS = dict(stages=stages, shear2=shear2, 
    # Open RN Nursing Assistant Figure 8.6 is two photos side by side (1009 x 572): split, enlarged and numbered.
    float_heels=lambda: sheet("cns04/cns04_float_heels_photo.jpg", [
        photo("ch04_foam_boot", 640, 714, (0, 0, 513 / 1009, 1)),
        photo("ch04_foam_boot", 640, 714, (518 / 1009, 0, 1, 1))], 2),
    # Open RN Nursing Assistant Figure 5.25 (wash basin) and Figure 8.1 (friction and shear), as downloaded, only resized.
    basin=lambda: save("cns04/cns04_wash_basin_photo.jpg", photo("ch04_wash_basin", 1600, 1122)),
    shear=lambda: save("cns04/cns04_shear_photo.jpg", photo("ch04_shear", 2048, 789)),
)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
