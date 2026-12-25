"""Make the photo figures of Chapter 5 from the downloads in photos/ (ch05_*.jpg), which are never changed.

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch05.py            (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch05.py cuff_fit   (one figure)

The credit for each photo is in figures_ch05.py, under source=. After a change, run resolve_figures.py 05.
"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from photo_figures import photo, sheet, save, HERE

def bp_position():
    im = Image.open(os.path.join(HERE, "photos", "ch05_bp_seated.png")).convert("RGBA"); w = Image.new("RGBA", im.size, "white"); w.alpha_composite(im)
    save("cns05/cns05_bp_seated_photo.jpg", w.convert("RGB").crop((0, 270, 1600, 1330)))

def oral_pair():
    """1, the heat pockets (OpenStax labels), whole; 2, an oral temperature being taken. Side by side, at one height."""
    from photo_figures import number
    a = number(photo("ch05_heat_pocket", 1093, 520), 1); b = number(photo("ch05_oral_taken", 660, 520, mid=(.55, .3)), 2)
    s = Image.new("RGB", (1093 + 16 + 660, 520), "white"); s.paste(a, (0, 0)); s.paste(b, (1109, 0)); save("cns05/cns05_oral_pair_photo.jpg", s)

FIGS = dict(
    oral_pair=oral_pair,
    # 1, cuff sizes (Vital Sign Measurement Across the Lifespan); 2, the artery mark over the brachial artery (U.S. Marine Corps).
    cuff_fit=lambda: sheet("cns05/cns05_cuff_fit_photo.jpg", [
        photo("ch05_cuff_sizes", 792, 528),
        photo("ch05_cuff_artery", 792, 528)], 2),
    # The photos below are from Vital Sign Measurement Across the Lifespan (Toronto Metropolitan University, CC BY 4.0).
    # 1, electronic thermometer with the blue (oral and axillary) probe; 2, the same device with the red (rectal) probe.
    temp_probes=lambda: sheet("cns05/cns05_temp_probes_photo.jpg", [
        photo("ch05_probe_oral", 792, 528),
        photo("ch05_probe_rectal", 792, 528, mid=(.5, .3))], 2),
    temp_oral=lambda: save("cns05/cns05_temp_oral_photo.jpg", photo("ch05_oral_taken", 1500, 1000)),
    # 1, a tympanic thermometer with a probe cover on; 2, the top of the ear pulled up and back.
    temp_tympanic=lambda: sheet("cns05/cns05_temp_tympanic_photo.jpg", [
        photo("ch05_tympanic_device", 792, 594),
        photo("ch05_tympanic_taken", 792, 594)], 2),
    temp_axillary=lambda: save("cns05/cns05_temp_axillary_photo.jpg", photo("ch05_axillary_taken", 1289, 1000)),
    # The rib cage and its labels, without most of the empty paper around them.
    apical_landmarks=lambda: save("cns05/cns05_apical_close_photo.webp", photo("ch05_apical_drawing", 1400, 1329, (.09, .06, .99, .9))),
    # The two people and the table, without the empty space above and below.
    bp_position=bp_position,
    apical_listen=lambda: save("cns05/cns05_apical_listen_photo.jpg", photo("ch05_apical_listen", 1500, 997)),
    bp_auto_seated=lambda: save("cns05/cns05_bp_auto_seated_photo.jpg", photo("ch05_bp_automatic", 1500, 962)),
)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
