"""Build the Chapter 3 photo figures from the downloads in photos/ (never changed).

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch03.py            (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch03.py logroll    (one figure)

The credits are in figures_ch03.py, under source=. After a change, run resolve_figures.py 3.
"""
import sys
import os
from PIL import Image
from photo_figures import HERE, photo, sheet, save

def corridor():
    """Three aids: 1 floor lift, 2 sit-to-stand lift, 3 wheelchair."""
    sheet("cns03/cns03_corridor_photo.jpg", [
        photo("ch03_aid_floorlift", 560, 700, (0, .02, 1, 1), mid=(.55, .5)),
        photo("sitstand", 560, 700, mid=(.62, .5)),
        photo("ch03_aid_wheelchair", 560, 700, (.02, .1, .56, 1), mid=(.5, .5))], 3)

def logroll():
    """1 the team rolls the client as one unit; 2 the person at the head holds the head and neck in line."""
    sheet("cns03/cns03_logroll_photo.jpg", [
        photo("ch03_logroll1", 640, 820, mid=(.5, .6)),
        photo("ch03_logroll2", 640, 820, mid=(.5, .55))], 2)

def load():
    """1 the BCcampus centre-of-gravity drawing, panels B (load held out) and C (load held close);
    the letters and panel A (with its labels) are left out;
    2 the BCcampus photo of a nurse carrying a box close to the body. Same height, side by side, numbered."""
    import os
    from PIL import Image
    from photo_figures import HERE, GAP, number
    H = 760
    d = Image.open(os.path.join(HERE, "photos", "ch03_load_centre_gravity.png")).convert("RGB")
    from PIL import ImageDraw
    ImageDraw.Draw(d).rectangle((150, 200, 238, 490), fill="white")  # the labels of panel A, which is left out
    d = d.crop((150, 34, 975, 490))
    d = d.resize((round(d.width * H / d.height), H), Image.LANCZOS)
    p = photo("ch03_load_close", 700, H, (0, .02, 1, 1), mid=(.5, .5))
    s = Image.new("RGB", (d.width + GAP + p.width, H), "white")
    s.paste(number(d, 1), (0, 0)); s.paste(number(p, 2), (d.width + GAP, 0))
    save("cns03/cns03_load_photo.jpg", s)

def rom():
    save("cns03/cns03_rom_photo.jpg", photo("ch03_rom_leg", 1600, 1200))

def shift():
    """1 weight on the front leg; 2 weight moved to the back leg (BCcampus)."""
    sheet("cns03/cns03_shift_photo.jpg", [photo("ch03_shift1", 792, 504), photo("ch03_shift2", 792, 504)], 2)

def chin():
    save("cns03/cns03_chin_tuck_photo.jpg", photo("ch03_chin_tuck", 1024, 547))

def dangle():
    """1 sitting on the side of the bed, the nurse in front; 2 sitting without support (BCcampus)."""
    sheet("cns03/cns03_dangle_photo.jpg", [photo("ch03_sit2", 640, 800, mid=(.5, .3)), photo("ch03_sit3", 640, 800, mid=(.5, .4))], 2)

def stand():
    """1 rocking, hands on the belt; 2 standing (BCcampus)."""
    sheet("cns03/cns03_stand_belt_photo.jpg", [photo("ch03_stand1", 640, 800, mid=(.5, .3)), photo("ch03_stand2", 640, 800, mid=(.5, .3))], 2)

def belt_apply():
    """Open RN Nursing Assistant Figure 8.12: two BCcampus photos side by side, as downloaded."""
    save("cns03/cns03_belt_apply_photo.jpg", photo("ch03_belt_apply", 2048, 669))

def _moves(out, a, b):
    """Two drawings of OpenStax "Body Movements II" side by side."""
    import os
    from PIL import Image
    from photo_figures import HERE
    d = Image.open(os.path.join(HERE, "photos", "ch03_body_movements2.jpg")).convert("RGB")
    p = [d.crop(x) for x in (a, b)]; H = max(x.height for x in p); s = Image.new("RGB", (p[0].width + p[1].width + 40, H), "white"); x = 0
    for i in p: s.paste(i, (x, (H - i.height) // 2)); x += i.width + 40
    save(out, s.resize((1500, round(1500 * s.height / s.width)), Image.LANCZOS))

def foot():
    """Ankle and foot: dorsiflexion and plantar flexion, inversion and eversion. The jaw movements, and the legends (h) and (i), are left out."""
    _moves("cns03/cns03_foot_moves_photo.jpg", (795, 200, 1620, 1250), (1629, 200, 2459, 1250))

def hand():
    """Forearm and thumb: pronation and supination, opposition. The legends (g) and (l) are left out."""
    _moves("cns03/cns03_hand_moves_photo.jpg", (0, 0, 800, 1240), (1639, 1400, 2459, 2585))

def crutchstairs():
    """Stairs with crutches: 1 up, 2 down. The titles at the bottom of the drawings are cut off."""
    c = []
    for n in ("up", "down"):
        im = Image.open(os.path.join(HERE, "photos", f"ch03_crutch{n}.png")).convert("RGB"); c.append(im.crop((0, 0, im.width, round(.905 * im.height))))
    sheet("cns03/cns03_crutchstairs_photo.jpg", c, 2)


def slide():
    """Panels a and c of Figure 1 in Wiggermann et al. (2020), without their letters."""
    w, h = 1417, 1180
    sheet("cns03/cns03_slide_photo.jpg", [photo("ch03_slide", 792, 652, (72 / w, 0, 772 / w, 577 / h)), photo("ch03_slide", 792, 652, (72 / w, 603 / h, 772 / w, 1))], 2)

def tilt():
    """Flat on the back and a 30-degree tilt, from Figure 1 of Caggiari et al. (2025). The third posture is left out."""
    import os
    from PIL import Image
    from photo_figures import HERE
    im = Image.open(os.path.join(HERE, "photos", "ch03_tilt.jpg")).convert("RGB")
    save("cns03/cns03_tilt_photo.jpg", im.crop((0, 0, 1004, 500)))

FIGS = dict(crutchstairs=crutchstairs, slide=slide, tilt=tilt, foot=foot, hand=hand, corridor=corridor, logroll=logroll, load=load, rom=rom, shift=shift, chin=chin, dangle=dangle, stand=stand, belt_apply=belt_apply)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
