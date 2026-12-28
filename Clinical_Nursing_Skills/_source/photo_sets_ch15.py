"""Chapter 15: build the photo figures from the downloads in photos/ (never changed).

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch15.py          (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch15.py tissue   (one figure)

The credits are in figures_ch15.py, under source=. After a change, run resolve_figures.py 15.
The figures openkit, packing, staple, drains and hemovac are made by photo_figures.py.
"""
import os, sys
from PIL import Image
from photo_figures import photo, sheet, save, number, GAP, HERE

P = os.path.join(HERE, "photos")

def field():
    """The BCcampus sterile field on an overbed table, cropped to the table."""
    save("cns15/cns15_field_photo.jpg", photo("ch15_sterile_field", 1300, 1400, (0, .14, 1, .88)))

def suture():
    """1, cut under the knot at the skin; 2, pull out by the knot."""
    sheet("cns15/cns15_suture_photo.jpg", [photo("ch15_suture_cut", 860, 640, (0, .1, .8, 1), mid=(.5, .6)),
                                           photo("ch15_suture_pull", 860, 640, (0, 0, .85, 1), mid=(.5, .5))], 2)

def tissue():
    """1, granulation; 2, slough; 3, eschar."""
    sheet("cns15/cns15_tissue_photo.jpg", [photo("ch15_granulation", 580, 580, (.25, .3, 1, .9), mid=(.4, .5)),
                                           photo("ch15_slough", 580, 580, (.3, .1, .75, .75)),
                                           photo("ch15_eschar", 580, 580, (.12, .1, .88, 1))], 3)

def infection():
    """1, red streaks spreading from a wound; 2, the edge of spreading redness marked with a pen."""
    sheet("cns15/cns15_infection_photo.jpg", [photo("ch15_cellulitis_streaks", 860, 640),
                                              photo("ch15_cellulitis_marked", 860, 640, (0, 0, 1, .62))], 2)

def evisceration():
    """The OpenStax drawing, with a white margin."""
    im = Image.open(os.path.join(P, "ch15_dehiscence_drawing.jpg")).convert("RGB"); im = im.resize((im.width * 3 // 2, im.height * 3 // 2), Image.LANCZOS)
    s = Image.new("RGB", (im.width + 60, im.height + 60), "white"); s.paste(im, (30, 30)); save("cns15/cns15_evisceration_photo.jpg", s)

def npwt():
    """1, film sealed over the foam; 2, the pump and its canister."""
    sheet("cns15/cns15_npwt_photo.jpg", [photo("ch15_npwt_dressing", 820, 700), photo("ch15_npwt_pump", 820, 700, mid=(.9, .5))], 2)

def measure():
    """The OpenStax Medical-Surgical Nursing drawing (Fig 28.12), enlarged, with a white margin."""
    im = Image.open(os.path.join(P, "ch15_openstax_woundmeasure.jpg")).convert("RGB"); im = im.resize((im.width * 13 // 10, im.height * 13 // 10), Image.LANCZOS)
    s = Image.new("RGB", (im.width + 60, im.height + 60), "white"); s.paste(im, (30, 30)); save("cns15/cns15_measure_photo.jpg", s)

def plain(name, out, crop=None, longest=1600):
    """One photo, cropped (fractions) and made smaller."""
    im = Image.open(os.path.join(P, name + ".jpg")).convert("RGB")
    if crop: im = im.crop((int(crop[0] * im.width), int(crop[1] * im.height), int(crop[2] * im.width), int(crop[3] * im.height)))
    im.thumbnail((longest, longest), Image.LANCZOS); save(out, im)

def old_dressing():
    """BCcampus: lifting the outer dressing with clean gloves."""
    plain("ch15_old_dressing", "cns15/cns15_old_dressing_photo.jpg", (0, .12, 1, 1))

def wound_ruler():
    """BCcampus: a swab in the wound and a paper measuring guide beside it."""
    plain("ch15_wound_ruler", "cns15/cns15_wound_ruler_photo.jpg")

def pack_change():
    """1, the cover dressing comes off; 2, the old packing comes out; 3, new gauze is moistened."""
    sheet("cns15/cns15_pack_change_photo.jpg", [photo("ch15_pack_cover_off", 720, 560), photo("ch15_pack_out", 720, 560),
                                                photo("ch15_pack_moisten", 720, 560)], 3)

def jp():
    """Jackson-Pratt bulb: 1 emptying it, 2 closing it while it is squeezed. The titles inside the drawings are cut off."""
    c = []
    for n, box in (("ch15_jpempty", (0, .071, 1, 1)), ("ch15_jpclosed", (0, 0, 1, .928))):
        im = photo(n, 750, 700, box); s = Image.new("RGB", (840, 700), "white"); s.paste(im, (90, 0)); c.append(s)
    sheet("cns15/cns15_jp_empty_close_photo.jpg", c, 2)


def gloving():
    """Open gloving in five steps. Steps 4 and 5, where the thumb can slip, are larger."""
    c = [photo("ch15_glove%d" % (i + 1), 522 if i < 3 else 791, 392 if i < 3 else 560) for i in range(5)]
    s = Image.new("RGB", (1598, 392 + GAP + 560), "white")
    for i in range(5):
        s.paste(number(c[i], i + 1), (i * (522 + GAP), 0) if i < 3 else ((i - 3) * (791 + GAP), 392 + GAP))
    save("cns15/cns15_gloving_photo.jpg", s)


def clean():
    """The centre of the incision, one end, the other end, and the drain. The hands are cropped out: they have no gloves."""
    sheet("cns15/cns15_clean_strokes_photo.jpg", [photo("ch15_clean_centre", 792, 440, (.14, .305, .735, .805)), photo("ch15_clean_end1", 792, 440, (.155, .405, .765, .92)), photo("ch15_clean_end2", 792, 440, (.155, .30, .75, .80)), photo("ch15_clean_drain", 792, 440, (.32, .53, .745, .885))], 2, numbers=False)


FIGS = dict(clean=clean, jp=jp, gloving=gloving, old_dressing=old_dressing, wound_ruler=wound_ruler, pack_change=pack_change, measure=measure, field=field, suture=suture, tissue=tissue, infection=infection, evisceration=evisceration, npwt=npwt)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
