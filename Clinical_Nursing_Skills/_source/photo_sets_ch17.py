"""Make the photo figures of Chapter 17 (Surgical care) from the downloads in photos/.

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch17.py            (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch17.py applyaes   (one figure)

The files in photos/ (ch17_*.jpg) are the pictures as downloaded; they are never changed (the two PNG downloads
were saved as JPG). This script only crops, places side by side and numbers. The credit for each picture is under
source= in figures_ch17.py. Then run resolve_figures.py 17.
"""
import sys
from PIL import Image
from photo_figures import photo, sheet, save

OUT = "cns17/cns17_{}_photo.jpg"


def applyaes():
    # 1: the stocking turned inside out as far as the heel (the right one of Open RN's three);
    # 2: the heel marker on the heel; 3: drawn up, smooth, the foot covered (the first of Open RN's three toe photos)
    sheet(OUT.format("applyaes"), [photo("ch17_ted_methods", 520, 700, (.655, 0, 1, 1), mid=(.5, .5)),
                                   photo("ch17_ted_heel_on", 520, 700, mid=(.5, .6)),
                                   photo("ch17_ted_toes", 520, 700, (0, 0, .345, 1), mid=(.6, .5))], 3)


def evis():
    im = photo("ch17_openstax_dehiscence", 1202, 561)
    s = Image.new("RGB", (im.width + 40, im.height + 36), "white"); s.paste(im, (20, 20)); save(OUT.format("evis_margin"), s)


def scd():
    # The OpenStax Medical-Surgical Nursing drawing (Fig 16.6), 1022 px wide: enlarged so that it prints sharply.
    save(OUT.format("scd"), photo("ch17_openstax_scd", 1533, 1118))

def splint():
    """OpenStax Maternal-Newborn Nursing, Figure 21.8: the pillow drawing, then the three steps of getting up, one below the other."""
    from PIL import Image, ImageChops
    from photo_figures import number, HERE
    import os
    sp = Image.open(os.path.join(HERE, "photos", "ch17_openstax_splint.jpg")).convert("RGB")
    a = sp.crop((490, 0, 835, 505)); a = a.resize((round(345 * 1000 / 505), 1000), Image.LANCZOS); steps = []
    for x in (0, 447, 896):
        q = sp.crop((x, 595, x + 410, 908)); box = ImageChops.difference(q, Image.new("RGB", q.size, "white")).convert("L").point(lambda v: 255 * (v > 25)).getbbox()
        q = q.crop((0, max(0, box[1] - 4), 410, min(313, box[3] + 4))); steps.append(q.resize((590, round(q.height * 590 / 410)), Image.LANCZOS))
    gap = (1000 - sum(q.height for q in steps)) // 2; s = Image.new("RGB", (a.width + 90 + 590, 1000), "white"); s.paste(number(a, 1), (0, 0)); y = 0
    for i, q in enumerate(steps):
        s.paste(q, (a.width + 90, y)); s.paste(number(Image.new("RGB", (84, 84), "white"), i + 2), (a.width + 12, y)); y += q.height + gap
    save("cns17/cns17_splint_steps_photo.jpg", s)

def healing():
    # The same stitched elbow incision 4, 9 and 15 days after surgery (three Commons photos by one author).
    sheet(OUT.format("healing"), [photo("ch17_elbow_day4", 520, 700, (.12, .08, .95, .95), mid=(.5, .4)),
                                  photo("ch17_elbow_day9", 520, 700, (.2, .08, 1, .95), mid=(.5, .4)),
                                  photo("ch17_elbow_day15", 520, 700, (.12, .1, .95, .97), mid=(.5, .4))], 3)


SETS = dict(applyaes=applyaes, evis=evis, scd=scd, splint=splint, healing=healing)

if __name__ == "__main__":
    for k in sys.argv[1:] or SETS: SETS[k]()
