"""Chapter 15: build the photo figures from the downloads in photos/ (never changed).

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch15.py          (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch15.py tissue   (one figure)

The credits are in figures_ch15.py, under source=. After a change, run resolve_figures.py 15.
The figures openkit, packing, staple, drains and hemovac are made by photo_figures.py.
"""
import os, sys
from PIL import Image
from photo_figures import photo, sheet, save, HERE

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

FIGS = dict(measure=measure, field=field, suture=suture, tissue=tissue, infection=infection, evisceration=evisceration, npwt=npwt)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
