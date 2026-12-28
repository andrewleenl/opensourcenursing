"""Chapter 13: build the photo and open-illustration figures from the downloads in photos/ (never changed).

    python Clinical_Nursing_Skills\\_source\\photo_sets_ch13.py            (every figure)
    python Clinical_Nursing_Skills\\_source\\photo_sets_ch13.py angles     (one figure)

The credits are in figures.py (PHOTO). Chapter 13 has no resolve step: figures.py reads the size of each file.
Needs pillow, and playwright with Edge for the translated angles drawing.
"""
import os, re, sys, io
from PIL import Image
from photo_figures import sheet, save, HERE

P = os.path.join(HERE, "photos")

def fit(im, w, h, mid=(.5, .5)):
    """Cover w x h with im, cutting the overflow around mid (as photo_figures.photo does)."""
    k = max(w / im.width, h / im.height); cw, ch = w / k, h / k
    x, y = max(0, im.width - cw) * mid[0], max(0, im.height - ch) * mid[1]
    return im.resize((w, h), Image.LANCZOS, box=(x, y, min(im.width, x + cw), min(im.height, y + ch)))

def contain(im, w, h, bg="white"):
    """Fit all of im inside w x h, on a plain background."""
    im = im.copy(); im.thumbnail((w, h), Image.LANCZOS)
    s = Image.new("RGB", (w, h), bg); s.paste(im, ((w - im.width) // 2, (h - im.height) // 2)); return s

def part(name, crop=None, turn=0):
    im = Image.open(os.path.join(P, name)).convert("RGB")
    if crop: im = im.crop(tuple(round(c * s) for c, s in zip(crop, im.size * 2)))
    return im.rotate(turn, expand=True) if turn else im

def syringes():
    """1, insulin syringe (units); 2, 1 mL tuberculin syringe; 3, 3 mL syringe, cut from the Open RN row of syringes."""
    w, h = 1500, 440
    a = fit(part("ch13_insulin_syringe.jpg"), w, h)
    b = fit(part("ch13_tb_syringe.jpg", (0, .08, 1, .92), turn=180), w, h)
    c = part("ch13_syringe_sizes.jpg", (.222, .455, .315, .98), turn=90)
    c = contain(c, w, h, c.getpixel((4, 4)))
    sheet("cns13/cns13_insulin_vs_tb_photo.jpg", [a, b, c], 1)

def white(im):
    """Flatten a PNG with transparency onto white."""
    im = Image.open(os.path.join(P, im))
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA"); bg = Image.new("RGB", im.size, "white"); bg.paste(im, mask=im.split()[3]); return bg
    return im.convert("RGB")

def mixing():
    im = white("ch13_mixing_insulin.png")
    s = Image.new("RGB", (im.width + 80, im.height + 60), "white"); s.paste(im, (40, 30)); save("cns13/cns13_mixing_photo.jpg", s)

def ztrack():
    im = white("ch13_ztrack.png")
    im = im.crop((0, round(.012 * im.height), im.width, im.height))          # a thin black line runs along the top edge
    im.thumbnail((1800, 1800), Image.LANCZOS)
    s = Image.new("RGB", (im.width + 60, im.height + 60), "white"); s.paste(im, (30, 30)); save("cns13/cns13_z_track_photo.jpg", s)

# English for the Portuguese drawing (CC BY-SA 4.0, so the translation stays CC BY-SA 4.0)
EN = [("Ângulos de administração das injeções", "Needle angles for injections"),
      ("Inclinação da agulha em relação à superfície da pele, segundo a via de administração", "The angle between the needle and the skin, by route"),
      ("ângulo entre a agulha e a pele", "angle between the needle and the skin"),
      ("Intramuscular (IM)", "Intramuscular (IM)"), ("Subcutânea (SC)", "Subcutaneous (subcut)"), ("Intradérmica (ID)", "Intradermal (ID)"),
      ("Alvo: músculo", "Target: muscle"),
      ("A agulha atravessa a pele e o tecido", "The needle goes through skin"),
      ("subcutâneo até chegar ao músculo.", "and fat, into the muscle."),
      ("Alvo: tecido subcutâneo", "Target: subcutaneous fat"),
      ("O medicamento fica sob a derme,", "The medication stays in the"),
      ("acima do músculo.", "fat. Short needles: 90°."),
      ("Alvo: derme superficial", "Target: upper dermis"),
      ("Agulha quase paralela à pele; forma", "Almost flat to the skin."),
      ("uma pápula (pequena elevação).", "The fluid raises a bleb."),
      (">Epiderme<", ">Epidermis<"), (">Derme<", ">Dermis<"), (">Tecido subcutâneo<", ">Subcutaneous fat<"),
      (">Músculo<", ">Muscle<"), (">Depósito do medicamento<", ">Medication<"),
      ("Esquema didático, fora de escala. Os ângulos são valores usuais e podem variar conforme a técnica, o calibre e o comprimento da agulha, o local de aplicação e o protocolo da instituição.",
       "Not to scale. These are the usual angles: the right one depends on the needle, the site, the client's body size and agency policy.")]

def angles():
    """Translate the drawing into English, drop the intravenous panel, and put the panels in order of depth: ID, subcut, IM."""
    s = open(os.path.join(P, "ch13_angles_ptBR.svg"), encoding="utf-8").read()
    s = re.sub(r"<title>.*?</title>", "<title>Needle angles for injections</title>", s, flags=re.S)
    s = re.sub(r"<desc>.*?</desc>", "", s, flags=re.S)
    m = ['<g transform="translate(27,0)">', '<g transform="translate(367,0)">', '<g transform="translate(707,0)">', '<g transform="translate(1047,0)">', '<rect x="40" y="764"']
    i = [s.index(x) for x in m]
    im_, sc, iv, id_ = (s[i[k]:i[k + 1]] for k in range(4))
    id_ = id_.replace(m[3], m[0], 1); im_ = im_.replace(m[0], m[2], 1)
    legend = s[i[4]:]
    legend = re.sub(r'<rect x="613" y="764"[^>]*/>\s*<text x="643"[^>]*>Veia</text>\s*', "", legend)
    legend = legend.replace('<ellipse cx="722"', '<ellipse cx="626"').replace('<text x="743" y="778"', '<text x="647" y="778"')
    s = s[:i[0]] + id_ + sc + im_ + legend
    for a, b in EN: s = s.replace(a, b)
    # Larger lettering, because the figure is shown small. The title, the repeated line and the note are left to the caption.
    for y in ("62", "94", "830", "248"): s = re.sub(r'<text x="(?:40|20)" y="%s"[^>]*>.*?</text>' % y, "", s, flags=re.S)
    for a, b in (('y="655" font-size="17"', 'y="652" font-size="23"'), ('y="680" font-size="14" fill="#475569"', 'y="679" font-size="20" fill="#334155"'),
                 ('y="700" font-size="14" fill="#475569"', 'y="703" font-size="20" fill="#334155"'), ('y="778" font-size="15"', 'y="780" font-size="21"')): s = s.replace(a, b)
    s = s.replace('width="1400" height="880" viewBox="0 0 1400 880"', 'width="1060" height="700" viewBox="0 108 1060 700"')
    assert "Veia" not in s and "ã" not in s, "translation incomplete"
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge"); g = b.new_page(viewport={"width": 1060, "height": 700}, device_scale_factor=1.6)
        g.set_content(f"<body style='margin:0'>{s}</body>"); d = g.locator("svg").screenshot(); b.close()
    save("cns13/cns13_angles_clear_photo.jpg", Image.open(io.BytesIO(d)).convert("RGB"))

def plain(name, out, longest=1600):
    """An open photo as it is, no larger than the book needs."""
    im = Image.open(os.path.join(P, name)).convert("RGB"); im.thumbnail((longest, longest), Image.LANCZOS); save(out, im)

def safety_needles():
    """Two safety-engineered needles (BCcampus, Figure 7.11), as it is."""
    plain("ch13_safety_needles.jpg", "cns13/cns13_safety_needles_photo.jpg")

def nph_vial():
    """A vial of NPH insulin with an insulin syringe (biologycorner on Flickr), as it is."""
    plain("ch13_nph_vial.jpg", "cns13/cns13_nph_vial_photo.jpg")

def vg_hand_drawing():
    """Left, gluteus medius from the side; right, the hand on the hip with the marked site."""
    m = Image.open(os.path.join(HERE, "photos", "ch13_vg_muscle.jpg")).convert("RGB").crop((1330, 1600, 2830, 3100))
    p = Image.open(os.path.join(HERE, "photos", "ch13_vg_marked.jpg")).convert("RGB").crop((20, 240, 670, 890))
    sheet("cns13/cns13_vg_muscle_hand_photo.jpg", [m.resize((650, 650), Image.LANCZOS), p], 2, numbers=False)


FIGS = dict(vg_hand_drawing=vg_hand_drawing, syringes=syringes, mixing=mixing, ztrack=ztrack, angles=angles, safety_needles=safety_needles, nph_vial=nph_vial)

if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS): FIGS[k]()
