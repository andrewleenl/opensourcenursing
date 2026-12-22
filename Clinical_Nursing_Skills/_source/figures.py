# Figures for Chapter 13. Each open figure was checked on Wikimedia Commons on December 19, 2026:
# licence (public domain, CC0, CC BY or CC BY-SA only), size (800 x 500 px or more, or SVG) and content.
# No figure is drawn for this book (Andrew, December 21, 2026): every one is an open image made by someone else.
# December 21, 2026: four drawings replaced by open images from other sources (licence key "PHOTO", credits in PHOTO below).

LIC = {
    "PD": ("Public domain", None),
    "CC0": ("CC0 1.0", "https://creativecommons.org/publicdomain/zero/1.0/"),
    "BY4": ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/"),
    "BYSA4": ("CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/"),
    "BYSA3": ("CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0/"),
    "BYSA25": ("CC BY-SA 2.5", "https://creativecommons.org/licenses/by-sa/2.5/"),
    "OWN": ("CC BY-NC-SA 4.0", "https://creativecommons.org/licenses/by-nc-sa/4.0/"),
    "PHOTO": ("see PHOTO", None),
}

# slug: (commons title or None for own, saved file name, artist, licence key, width, height, alt, caption)
FIGS = {
 "syringe_parts": ("Injection Syringe.png", "cns13_syringe_parts.png", "BruceBlaus", "BYSA4", 1024, 768,
   "Labelled drawing of a syringe and needle. From left to right the labels read plunger, barrel, needle hub and needle.",
   "Parts of a syringe. Keep the inside of the barrel, the shaft of the plunger, the hub and the needle sterile: touch only the outside of the barrel and the end of the plunger."),
 "needle_cap": ("Hypodermic needle with needle cap.jpeg", "cns13_needle_cap.jpg", "Fifo", "BYSA25", 1464, 600,
   "Photograph of a disposable hypodermic needle with a green plastic hub beside its clear protective cap.",
   "A 21 gauge hypodermic needle with its cap. The hub colour shows the gauge; the higher the gauge number, the finer the needle."),
 "bevel": ("Beveled tip of a hypodermic needle 20090714 001.JPG", "cns13_bevel.jpg", "Politikaner", "BYSA3", 1600, 1067,
   "Close-up photograph of the slanted, sharpened tip of a metal hypodermic needle against a white background.",
   "The bevel is the slanted tip of the needle. For an intradermal injection the bevel faces up, so the solution stays just under the epidermis."),
 "insulin_vs_tb": (None, "cns13_insulin_vs_tb_photo.jpg", None, "PHOTO", 1500, 1352,
   "Three photos of syringes, one above the other. 1, an insulin syringe with an orange cap, marked in units from 10 to 100, with a short line every 2 units. 2, a 1 mL syringe with a safety cap, marked from 0.1 to 1 mL, with a short line every 0.01 mL. 3, a 3 mL syringe marked from 0.5 to 3 mL, with a short line every 0.1 mL.",
   "1, an insulin syringe is marked in units. 2, a 1 mL (tuberculin) syringe and 3, a 3 mL syringe are marked in mL. Units are not millilitres: measure insulin only in an insulin syringe or a pen."),
 "angles": (None, "cns13_angles_photo.jpg", None, "PHOTO", 1696, 1376,
   "Drawing of three cross-sections of skin, fat and muscle. Intradermal: the syringe is almost flat, at 5 to 15 degrees, and the tip stops just under the surface, in the dermis. Subcutaneous: the needle goes in at 45 degrees and the medication stays in the fat; a note says that short needles go in at 90 degrees. Intramuscular: the needle goes in at 90 degrees, through the skin and fat, and the medication sits in the muscle.",
   "Needle angles and depth for intradermal, subcutaneous and intramuscular injections. A 4 to 6 mm needle for a subcutaneous injection goes in at 90 degrees (Table 13.2)."),
 "sharps_wall": ("Container for medical sharp and infectious waste.jpg", "cns13_sharps_line.jpg", "Stefan Bellini", "CC0", 1200, 1600,
   "Photograph of a yellow sharps container with its red lid open. A dashed line near the top is labelled: do not fill above this line. Below it is the word danger.",
   "A sharps container with its fill line marked. Check that one is within reach and has room before you start, so that you can drop the needle in at once."),
 "safety_needles": (None, "cns13_safety_needles_photo.jpg", None, "PHOTO", 1024, 718,
   "Photograph of two hypodermic needles lying on a wooden surface. The smaller one has an orange hub and a clear plastic shield hinged beside the needle. The larger one has a black hub and a pink shield hinged beside the needle.",
   "Two safety-engineered needles. Each has a hinged shield that covers the needle after use. Set off the safety device as soon as the injection is done, then drop the needle into a sharps container. Never recap."),
 "vial_insulin": ("Fiasp Vial.jpg", "cns13_vial_aspart.jpg", "MallardTV", "CC0", 1200, 1600,
   "Photograph of a small glass vial with a silver-grey cap, standing on a brown surface. The label reads Fiasp, insulin aspart injection, 100 units per mL, U-100, for subcutaneous or intravenous use, one 10 mL multiple-dose vial.",
   "A 10 mL vial of insulin aspart, a rapid-acting insulin. Read the name, because many insulins look alike, and read the concentration every time, because strengths other than 100 units in each mL exist. This label is from the United States and writes “units”, as you must in Canada. The cap shows that nobody has opened the vial; take it off, and scrub the stopper under it. When you open a vial, write the client's name and the date on it, and throw it out after 28 days, or when the maker says, whichever comes first."),
 "withdraw_dose": ("Insulin Step 2 Withdraw Dose.png", "cns13_withdraw_dose.png", "BruceBlaus", "BYSA4", 768, 1024,
   "Drawing of hands holding an upside-down vial at eye level with a syringe inserted from below, drawing liquid into the syringe.",
   "Withdrawing a dose: the vial is upside down, the needle tip is below the fluid level, and the plunger is read at eye level."),
 "ampule": ("Ampoule d’atropine.jpg", "cns13_ampule_plain.jpg", "CYP3A42D6", "BYSA4", 1600, 1200,
   "Photograph of a small clear glass ampule standing on a plain white surface. The label reads atropine 0.5 mg per 1 mL. Two blue rings and a blue dot mark the narrow neck.",
   "A 1 mL glass ampule. The dot and the rings mark the neck. Tap the fluid down from the top, then snap the neck away from you, protecting your fingers with gauze or an ampule opener."),
 "filter_needle": ("BD 5 Micron Filter Needle Up Close.jpg", "cns13_filter_needle.jpg", "Sietec", "BYSA3", 1600, 673,
   "Close-up photograph of a purple translucent needle hub containing a small white filter disc, attached to a needle.",
   "A 5 micron filter needle. The white disc inside the hub traps glass particles as you draw up from an ampule. Replace it with a regular needle before you inject."),
 "powder_vial": ("Ceftriaxone rocephine im.jpg", "cns13_powder_vial.jpg", "Grook Da Oger", "BYSA3", 1335, 1200,
   "Photograph of a French box of ceftriaxone, 1 g in 3.5 mL, beside a glass ampoule of diluent, a vial of powder with a green cap, and a wrapped syringe with a needle. A red band on the box and on the vial says, in French, do not inject by the intravenous route.",
   "A vial of dry powder, with the ampoule of diluent that comes with it. Read the whole label before you mix. This French product is for intramuscular or subcutaneous use only, and its red band says not to give it intravenously. The same 1 g makes different concentrations, so the amount of diluent for the route matters (Table 13.5). After mixing, write on the vial the concentration you made, the date and time, the time to discard it, and your initials."),
 "diluent": ("Vials with diluent.jpg", "cns13_diluent.jpg", "South Carolina National Guard", "PD", 1600, 1232,
   "Photograph of an open box of small glass vials with green caps, still partly wrapped in clear plastic. The box reads 10 mL single-dose, 0.9% sodium chloride injection, USP, for use as a sterile diluent, with a lot number and an expiry date.",
   "Single-dose vials of 0.9% sodium chloride, labelled for use as a sterile diluent. Read the name, the volume and the expiry date of the diluent as carefully as you read the drug. Small vials of sterile water, saline and lidocaine look alike."),
 "nph_vial": (None, "cns13_nph_vial_photo.jpg", None, "PHOTO", 1600, 1244,
   "Photograph of a 10 mL glass vial of milky white insulin with an insulin syringe lying in front of it. The label reads Novolin N, NPH, human insulin isophane suspension, U-100, 100 units per mL. The syringe has an orange cap and is marked in units up to 50.",
   "A vial of NPH insulin with an insulin syringe. NPH is the cloudy insulin, and the label gives its name and its strength, 100 units in each mL. Read both labels before you mix, because many insulins look alike."),
 "roll_bottle": ("Insulin Step 1 Roll Bottle.png", "cns13_roll_bottle.png", "BruceBlaus", "BYSA4", 1024, 768,
   "Drawing of a vial of insulin held between two flat palms with a circular arrow showing the vial being rolled.",
   "Roll a vial of cloudy insulin gently between your palms until it is evenly milky. Do not shake it."),
 "mixing": (None, "cns13_mixing_photo.jpg", None, "PHOTO", 1172, 1470,
   "Drawing in four steps with a 100-unit insulin syringe and two vials, NPH (vial A, coloured blue) and regular (vial B, clear). Step 1: 30 units of air are injected into the upright NPH vial. Step 2: 12 units of air are injected into the upright regular vial. Step 3: with the regular vial upside down, 12 units of regular insulin are withdrawn. Step 4: with the NPH vial upside down, 30 units of NPH are withdrawn, to a total of 42 units.",
   "Mixing regular and NPH insulin in one syringe. These doses (regular 12 units, NPH 30 units) differ from the example in the text, but the order is the same: air into cloudy, air into clear, draw up clear, then cloudy. The drawing colours the NPH blue; in the vial it is cloudy white."),
 "delivery_devices": ("Insulin Delivery Devices.png", "cns13_delivery_devices.png", "BruceBlaus", "BYSA4", 1200, 400,
   "Drawing of four devices side by side, labelled insulin syringe, insulin pen, jet injector and insulin pump.",
   "Insulin delivery devices. In Canadian hospitals and homes, the pen and the insulin syringe are the devices nurses use most."),
 "pen_labelled": ("Insulin pen (labeled).jpg", "cns13_pen_labelled.jpg", "Wesalius, labelled by Berchanhimez", "BY4", 1600, 383,
   "Photograph of a blue insulin pen on a yellow background with letters A to F marking its parts from tip to end.",
   "Parts of an insulin pen: A, tip where the pen needle screws on; B, insulin cartridge; C, plunger; D, dose window; E, dose selector; F, injection button."),
 "pen_needles": ("Accu-Fine Pen Needle 4 mm, 32 G and Accu-Fine Pen Needle 6 mm, 31 G next to eachother.jpg", "cns13_pen_needles.jpg", "Marius Vassnes", "BYSA4", 1600, 1200,
   "Photograph of two sealed pen needle packages side by side, one labelled 4 mm 32 G and the other 6 mm 31 G.",
   "Pen needles of 4 mm and 6 mm. A 4 mm needle at 90 degrees reaches the subcutaneous tissue in adults of any body size."),
 "mix_pen": ("Mixing Cloudy Insulin in Insulin Pen.png", "cns13_mix_pen.png", "BruceBlaus", "BYSA4", 1500, 1500,
   "Drawing of a hand tipping an insulin pen up and down through a half circle so that a small bead inside the cartridge moves from end to end.",
   "Resuspending cloudy insulin in a pen: roll it 10 times and tip it 10 times, so the glass bead travels the length of the cartridge."),
 "mixed_unmixed": ("Mixed and unmixed insulatard in insulin pens.jpg", "cns13_mixed_unmixed.jpg", "Marius Vassnes", "BYSA4", 1600, 1200,
   "Photograph of two insulin pens side by side. In one cartridge a clear layer sits above white sediment; in the other the insulin is evenly milky white.",
   "Cloudy NPH insulin that has settled into a clear layer and white sediment, beside insulin that has been resuspended and is evenly milky. Give it only when it is evenly milky."),
 "id_injection": ("Intradermal injection.jpg", "cns13_id_injection.jpg", "British Columbia Institute of Technology (Doyle & McCutcheon, 2015)", "BY4", 1024, 860,
   "Photograph of gloved hands holding a small safety syringe at a low angle over the inner forearm, with the needle tip just above the skin.",
   "Preparing to give an intradermal injection into the inner forearm. Keep the bevel up, and lower the syringe until it is almost flat against the skin before the needle goes in."),
 "tst_placing": ("Mantoux tuberculin skin test.jpg", "cns13_tst_placing.jpg", "Greg Knobloch, Centers for Disease Control and Prevention", "PD", 1600, 1050,
   "Photograph of a gloved hand inserting a fine needle just under the skin of a person's inner forearm, raising a small pale bump.",
   "Placing a tuberculin skin test. Correct placement raises a pale, firm wheal of 6 to 10 mm."),
 "tst_drawing": ("TB Skin Test.png", "cns13_tst_drawing.png", "BruceBlaus", "BYSA4", 1500, 1500,
   "Drawing of a gloved hand giving a tuberculin skin test into the inner forearm, with the forearm and needle labelled.",
   "The tuberculin skin test site: the inner (volar) forearm, about 10 cm below the elbow."),
 "tst_followup": ("TB Skin Test Followup.png", "cns13_tst_followup.png", "BruceBlaus", "BYSA4", 1500, 1500,
   "Drawing of a forearm with a small mark at the test site and a note reading: get TB test checked in 2 to 3 days.",
   "The client returns in 48 to 72 hours so a trained health care provider can read the test."),
 "tst_reading": ("Mantoux Test 48h.jpeg", "cns13_tst_reading.jpg", "Centers for Disease Control and Prevention (Donald Kopanoff)", "PD", 1600, 1032,
   "Photograph of a ruler held across a person's forearm to measure a raised area at a tuberculin skin test site.",
   "Reading a tuberculin skin test at 48 hours. Measure the induration (the firm, raised area) across the forearm, not the redness."),
 "sc_iac": ("Subcutaneous (Subcut) Injections.svg", "cns13_sc_iac.svg", "Immunization Action Coalition", "PD", 405, 347,
   "Line drawing of the back of a person's upper arm with the subcutaneous injection site shaded over the triceps area, and a cross-section showing a needle entering at 45 degrees into the subcutaneous tissue above the muscle.",
   "The upper outer arm (over the triceps) is used for subcutaneous vaccines. The needle enters at 45 degrees and stays above the muscle."),
 "sc_sites": ("Injection Sites Subcutaneous.png", "cns13_sc_sites.png", "BruceBlaus", "BYSA4", 768, 1024,
   "Drawing of the front and back of a standing adult with blue patches on the backs of the upper arms, the abdomen, the fronts of the thighs and the upper buttocks.",
   "Subcutaneous injection sites: abdomen, thighs, upper outer arms and upper buttocks."),
 "sc_posterior": ("Insulin Injection Sites (Posterior).png", "cns13_sc_posterior.png", "BruceBlaus", "BYSA4", 750, 1500,
   "Drawing of the back of a standing adult with blue patches on the backs of the upper arms, the flanks, the upper buttocks and the backs of the thighs.",
   "Insulin injection sites seen from the back. Clients who inject themselves usually use the abdomen and thighs; the back of the arm is hard to reach safely without help."),
 "sc_angles": ("Injection Subcutaneous Correct Angles.png", "cns13_sc_angles.png", "BruceBlaus", "BYSA4", 1024, 768,
   "Drawing of two hands each holding a syringe above a block of skin and fat: one syringe straight up and down, the other at 45 degrees.",
   "Subcutaneous angles: 90 degrees for short needles, 45 degrees when a lean client or a longer needle could reach muscle."),
 "pinch": ("Insulin Pinch & Inject.png", "cns13_pinch.png", "BruceBlaus", "BYSA4", 1024, 768,
   "Drawing of one hand gently lifting a fold of skin on the front of the thigh while the other hand inserts a syringe into the fold.",
   "A skin lift. Lift only skin and fat, keep the lift while you inject, then release it after the needle is out."),
 "sc_bcit": ("Subcutaneous injection with insulin needle.jpg", "cns13_sc_bcit.jpg", "British Columbia Institute of Technology (Doyle & McCutcheon, 2015)", "BY4", 1024, 634,
   "Photograph of gloved hands giving a subcutaneous injection into the upper arm with an insulin syringe.",
   "A subcutaneous injection with an insulin syringe into the upper outer arm."),
 "lmwh": ("Fragmin.jpg", "cns13_lmwh.jpg", "Whispyhistory", "BYSA4", 1600, 756,
   "Photograph of a single-dose prefilled syringe of dalteparin with an orange plunger and a needle guard, lying on a white surface.",
   "A prefilled syringe of a low molecular weight heparin. In the 30 mg and 40 mg sizes of enoxaparin, do not expel the air bubble."),
 "im_iac": ("Intramuscular (IM) Injections.svg", "cns13_im_iac.svg", "Immunization Action Coalition", "PD", 424, 412,
   "Line drawing of an adult's upper arm with the deltoid injection site shaded below the acromion process and above the level of the armpit, and a cross-section showing a needle at 90 degrees passing through skin and subcutaneous tissue into muscle.",
   "The deltoid site lies in the thick centre of the muscle, below the acromion and above the level of the armpit. The needle enters at 90 degrees."),
 "deltoid_cdc": ("IM injection site in the deltoid muscle.svg", "cns13_deltoid_cdc.svg", "Centers for Disease Control and Prevention", "PD", 300, 225,
   "Diagram of the shoulder showing the acromion process, scapula, humerus and the deltoid muscle as a shaded triangle, with the injection site at its centre above the level of the armpit.",
   "Deltoid landmarks. Stay in the centre of the triangle: too high risks the shoulder joint and bursa; too low risks the radial nerve."),
 "vg_hand_drawing": ("Injection Sites Intramuscular Hip.png", "cns13_vg_hand_drawing.png", "BruceBlaus", "BYSA4", 1024, 664,
   "Two drawings of the side of the hip. Left: the gluteal muscles with the front of the hipbone and the large bone at the hip labelled. Right: a hand placed with its palm on the large bone at the hip and fingers spread toward the front of the hipbone, outlining a V.",
   "Finding the ventrogluteal site. The heel of the hand rests on the greater trochanter (large bone at the hip), the index finger points to the anterior superior iliac spine (front of the hipbone), and the middle finger spreads toward the iliac crest. Inject into the centre of the V."),
 "vl_drawing": ("Injection Sites Intramuscular Thigh Adult.png", "cns13_vl_drawing.png", "BruceBlaus", "BYSA4", 940, 656,
   "Drawing of an adult's pelvis and thighs from the front with a box over the outer middle third of each thigh, labelled vastus lateralis.",
   "The vastus lateralis site: the outer (lateral) middle third of the thigh."),
 "vl_grid": ("Intramuscular site of adrenaline.jpg", "cns13_vl_grid.jpg", "Mikael Häggström", "CC0", 1200, 1593,
   "Anatomical drawing of the thigh with a grid dividing it into thirds; the outer middle third over the vastus lateralis is highlighted.",
   "Dividing the thigh into thirds, from the greater trochanter to the knee, locates the middle third of the vastus lateralis. This is also the site for epinephrine in anaphylaxis."),
 "z_track": (None, "cns13_z_track_photo.jpg", None, "PHOTO", 1860, 770,
   "Two drawings of skin, fat and muscle in cross-section. Left: a gloved hand pulls the skin and fat to one side, and a syringe filled with blue medication is held straight up and down above the site. Right: the hand has let go, the empty syringe is lifted away, and the needle track is a zigzag through the skin, fat and muscle, with the medication sealed in the muscle.",
   "The Z-track technique. Left: pull the skin and fat to one side, and hold them while you inject. Right: after the needle is out, let go. The layers slide back, and the broken track keeps the medication in the muscle."),
}

# Figures that are not used whole from Commons (licence key "PHOTO"): built by photo_sets_ch13.py from photos/;
# the credit is written by figlib.photo_credit, as in the other chapters.
BCIT = "Glynda Rees Doyle and Jodie Anita McCutcheon"
BY4 = "https://creativecommons.org/licenses/by/4.0/"
BYSA4 = "https://creativecommons.org/licenses/by-sa/4.0/"
PHOTO = {
 "insulin_vs_tb": dict(source=[
   dict(kind="Photos", title="Insulin syringe white background", author="Wesalius", prep="via", place="Wikimedia Commons",
        url="https://commons.wikimedia.org/wiki/File:Insulin_syringe_white_background.jpg", licence="CC BY 4.0", licence_url=BY4),
   dict(title="TB syringe (Figure 7.13)", author=BCIT, place="Clinical Procedures for Safer Patient Care",
        url="https://opentextbc.ca/clinicalskills/chapter/6-7-intradermal-subcutaneous-and-intramuscular-injections/", licence="CC BY 4.0", licence_url=BY4),
   dict(title="Syringes 3I3A0446.jpg", author="Deanna Hoyord, Chippewa Valley Technical College", place="Nursing Skills (Open RN)",
        url="https://wtcs.pressbooks.pub/nursingskills/chapter/5-2-math-basic-concepts/", licence="CC BY 4.0", licence_url=BY4)],
   change="Cropped, turned, numbered and placed one above the other."),
 "angles": dict(source=dict(kind="Image", title="Angulos das injecoes pt-BR", author="Elivan da Silva", prep="via", place="Wikimedia Commons",
   url="https://commons.wikimedia.org/wiki/File:Angulos_das_injecoes_pt-BR.svg", licence="CC BY-SA 4.0", licence_url=BYSA4),
   change="Translated into English, the intravenous panel removed and the panels reordered; this version is CC BY-SA 4.0."),
 "mixing": dict(source=dict(kind="Image", title="Mixing Insulin (Figure 18.26)", author="Meredith Pomietlo for Chippewa Valley Technical College",
   place="Nursing Skills (Open RN)", url="https://wtcs.pressbooks.pub/nursingskills/chapter/18-5-administering-subcutaneous-medication/",
   licence="CC BY 4.0", licence_url=BY4), change="White margin added."),
 "z_track": dict(source=dict(kind="Image", title="Z-track Method (Figure 18.38), from Z-track-process-1 and Z-track-process-3", author="British Columbia Institute of Technology",
   place="Nursing Skills (Open RN)", url="https://wtcs.pressbooks.pub/nursingskills/chapter/18-6-administering-intramuscular-medications/",
   licence="CC BY 4.0", licence_url=BY4), change="Cropped."),
 "safety_needles": dict(source=dict(kind="Photo", title="Types of needles with safety shields (Figure 7.11)", author=BCIT, place="Clinical Procedures for Safer Patient Care",
   url="https://opentextbc.ca/clinicalskills/chapter/safe-injection-administration-and-preparing-medication-from-ampules-and-vials/", licence="CC BY 4.0", licence_url=BY4)),
 "nph_vial": dict(source=dict(kind="Photo", title="insulin-syringe", author="biologycorner", prep="via", place="Flickr",
   url="https://www.flickr.com/photos/biologycorner/31950868730/", licence="CC BY-NC 2.0", licence_url="https://creativecommons.org/licenses/by-nc/2.0/")),
}

def credit(slug):
    if slug in PHOTO:
        import figlib
        return figlib.photo_credit(PHOTO[slug])
    t, fn, artist, lic, w, h, alt, cap = FIGS[slug]
    lname, lurl = LIC[lic]
    if t is None:
        raise SystemExit(f"{slug}: no source. Every figure in this book is an open image made by someone else; never draw one.")
    page = "https://commons.wikimedia.org/wiki/File:" + t.replace(" ", "_").replace("&", "%26")
    title = t.rsplit(".", 1)[0]
    lic_html = lname if not lurl else f'<a href="{lurl}">{lname}</a>'
    note = " Cropped." if slug in CROP else ""
    return f'Image: "{esc(title)}" by {esc(artist)}, via <a href="{esc(page)}">Wikimedia Commons</a>, {lic_html}.{note}'

def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

# original sizes on Commons; rasters are saved with the longest side at most 1600 px
ORIG = {"syringe_parts":(1024,768),"needle_cap":(1464,600),"bevel":(4272,2848),
 "sharps_wall":(3672,4896),"vial_insulin":(3024,4032),"withdraw_dose":(768,1024),"ampule":(4032,3024),
 "filter_needle":(3352,1409),"powder_vial":(1335,1200),"roll_bottle":(1024,768),"delivery_devices":(1200,400),
 "pen_labelled":(3210,769),"pen_needles":(4032,3024),"mix_pen":(1500,1500),"mixed_unmixed":(4032,3024),
 "id_injection":(1024,860),"tst_placing":(2000,1312),"tst_drawing":(1500,1500),"tst_followup":(1500,1500),
 "tst_reading":(1776,1146),"sc_sites":(768,1024),"sc_posterior":(750,1500),"sc_angles":(1024,768),"pinch":(1024,768),
 "sc_bcit":(1024,634),"lmwh":(3024,1428),"vg_hand_drawing":(1024,664),"vl_drawing":(940,656),
 "vl_grid":(2075,2755),"diluent":(2655,2045),}
# the part of a picture that the book uses: left, top, right, bottom, from 0 to 1 (the same numbers are in figures_ch13.json)
CROP = {"vl_grid": (0, .178, 1, 1), "sc_posterior": (0, 0, 1, .88), "diluent": (.05, .10, 1, .935)}
MAXSIDE = 1600
def dims(slug):
    f = FIGS[slug]
    if slug in PHOTO:                                            # the size of the built file
        import os
        from PIL import Image
        return Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "cns13", f[1])).size
    if slug not in ORIG:
        return f[4], f[5]
    w, h = ORIG[slug]
    s = min(1.0, MAXSIDE / max(w, h))
    l, t, r, b = CROP.get(slug, (0, 0, 1, 1))
    return round(round(w * s) * (r - l)), round(round(h * s) * (b - t))
