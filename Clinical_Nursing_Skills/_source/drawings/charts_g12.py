"""Text charts for Chapters 12 and 13 (group g12): replacements for drawings marked "Fix" or "Replace with a photo"
in the review of December 20, 2026. Same teaching points as the old drawings; no drawn people, hands or body parts.
Run: python charts_g12.py
"""
import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from charts import *
from svgkit import arrow

INK = "#1b2733"

def c12_cart():
    p = [title("Before you step away from the medication cart")]
    rows = [("Top clear", "No pills, and no papers with names on them"),
            ("Screen locked", "Or logged out"),
            ("Drawers closed", "Every drawer pushed in"),
            ("Lock pushed in", "The cart is locked"),
            ("Controlled substances", "Behind a second lock inside the cart"),
            ("Sharps container", "Within reach, on the side of the cart")]
    y = 70
    for h, s in rows:
        p += [rect(30, y, 900, 56, PALE, NAVY), mark(66, y + 28, True), text(98, y + 35, h, 19, NAVY, "start", True), text(352, y + 35, s, 18, INK, "start")]
        y += 66
    p += bar(y + 4, "Lock it every time you step away, even for one minute.", RED, TINT)
    save("cns12/cns12_cart_chart.svg", W, y + 70, "A medication cart that is safe to leave",
         "A checklist for a medication cart before you step away. Top clear: no pills, and no papers with names on them. Screen locked, or logged out. "
         "Drawers closed: every drawer pushed in. Lock pushed in: the cart is locked. Controlled substances: behind a second lock inside the cart. "
         "Sharps container: within reach, on the side of the cart. Lock it every time you step away, even for one minute.", p)

def c12_threechecks():
    p = [title("Three checks: compare the label with the MAR each time")]
    cols = [("Check 1", ["When you take it out of", "the drawer, cart or", "dispensing cabinet"]),
            ("Check 2", ["Before you open the", "package or pour the", "liquid"]),
            ("Check 3", ["After you prepare it,", "before the client", "takes it"])]
    for i, (h, ls) in enumerate(cols):
        x = 30 + i * 316
        p += card(x, 70, 268, 150, h, ls, n=i + 1)
        if i < 2: p.append(arrow(x + 274, 145, x + 310, 145))
    p += [rect(30, 240, 900, 96, OK, GREEN), text(W / 2, 276, "At every check, confirm the first five of the 10 rights:", 19, GREEN, bold=True),
          text(W / 2, 312, "client, medication, dose, route and time", 19, INK)]
    p += bar(356, "Read the label against the MAR word by word, not at a glance.", NAVY, PALE)
    save("cns12/cns12_threechecks_chart.svg", W, 420, "The three label checks",
         "Three numbered panels joined by arrows. Check 1: when you take it out of the drawer, cart or dispensing cabinet. "
         "Check 2: before you open the package or pour the liquid. Check 3: after you prepare it, before the client takes it. "
         "At every check, confirm the first five of the 10 rights: client, medication, dose, route and time. "
         "Read the label against the MAR word by word, not at a glance.", p)

def c12_label():
    p = [title("What to read on a label (made-up example)")]
    p += [rect(30, 62, 380, 40, NAVY, NAVY), text(220, 89, "On the label", 19, "#FFFFFF", bold=True),
          rect(420, 62, 510, 40, NAVY, NAVY), text(675, 89, "What it tells you", 19, "#FFFFFF", bold=True)]
    rows = [(["Acetaminophen"], ["Name: generic name first.", "Match every letter."], False),
            (["Oral suspension"], ["Form and route: for the mouth,", "not a vein."], False),
            (["160 mg / 5 mL", "(32 mg/mL)"], ["Strength: how much in each mL.", "The total in the bottle is not the dose."], True),
            (["100 mL"], ["Total volume in the bottle."], False),
            (["Shake well before use", "Store at 15 °C to 30 °C"], ["Directions and storage."], False),
            (["DIN 00000000"], ["Drug Identification Number: 8 digits, on", "every medication approved for sale in Canada."], False),
            (["LOT A1234", "EXP 2027-08"], ["Lot number and expiry date."], False)]
    y = 112
    for left, right, red in rows:
        h = 66
        p += [rect(30, y, 380, h, TINT if red else PALE, RED if red else NAVY), rect(420, y, 510, h, TINT if red else "#FFFFFF", RED if red else NAVY)]
        n = len(left); ly = y + h / 2 + 6 - (n - 1) * 12
        p.append(text(220, ly, left, 19 if n == 1 else 18, RED if red else NAVY, bold=True, lead=1.3))
        n = len(right); ry = y + h / 2 + 6 - (n - 1) * 11.5
        p.append(text(440, ry, right, 17, RED if red else INK, "start", lead=1.33))
        y += h + 8
    p += [rect(30, y + 6, 900, 64, OK, GREEN), text(W / 2, y + 34, "Order: 480 mg.   480 mg ÷ 32 mg/mL = 15 mL", 19, GREEN, bold=True),
          text(W / 2, y + 59, "Does it make sense?", 17, INK)]
    save("cns12/cns12_label_chart.svg", W, y + 86, "How to read a medication label",
         "A table for a made-up label. Acetaminophen: the name; generic name first; match every letter. Oral suspension: form and route, for the mouth, not a vein. "
         "160 mg / 5 mL, which is 32 mg/mL: the strength, how much in each mL; the total in the bottle is not the dose. 100 mL: total volume in the bottle. "
         "Shake well before use, store at 15 °C to 30 °C: directions and storage. DIN 00000000: Drug Identification Number, 8 digits, on every medication approved for sale in Canada. "
         "LOT A1234, EXP 2027-08: lot number and expiry date. Worked example: order 480 mg; 480 mg divided by 32 mg/mL is 15 mL. Does it make sense?", p)

def c12_measure():
    p = [title("Measure liquids exactly, in millilitres")]
    p += card(30, 70, 444, 230, "Medicine cup", [], n=1)
    p += bullets(56, 150, ["For larger volumes", "Set it on a hard, flat surface", "Bend down to eye level", "Read the lowest part of the curve"], 18, 36)
    p += card(486, 70, 444, 230, "Oral syringe", [], n=2)
    p += bullets(512, 150, ["For small doses", "Marked in mL", "Read at the edge of the plunger"], 18, 36)
    p.append(text(526, 258, "that touches the liquid", 18, INK, "start"))
    p += bar(320, "Never use a syringe made for a needle or an intravenous line.", RED, TINT)
    save("cns12/cns12_measure_chart.svg", W, 390, "Measuring a liquid medication",
         "Two numbered panels. 1, medicine cup: for larger volumes; set it on a hard, flat surface; bend down to eye level; read the lowest part of the curve. "
         "2, oral syringe: for small doses; marked in mL; read at the edge of the plunger that touches the liquid. "
         "Never use a syringe made for a needle or an intravenous line.", p)

def c12_sublingual():
    p = [title("Under the tongue, or between the cheek and the gum")]
    p += card(30, 70, 444, 148, "Sublingual (SL)", ["The client lifts the tongue.", "Place the tablet under the tongue,", "on the floor of the mouth."], n=1)
    p += card(486, 70, 444, 148, "Buccal", ["Place the tablet between the", "cheek and the gum."], n=2)
    p += bar(238, "Let it dissolve where it is. Do not chew it, crush it or swallow it whole.", RED, TINT, size=17.5)
    save("cns12/cns12_sublingual_chart.svg", W, 308, "Sublingual and buccal placement",
         "Two numbered panels. 1, sublingual (SL): the client lifts the tongue; place the tablet under the tongue, on the floor of the mouth. "
         "2, buccal: place the tablet between the cheek and the gum. Let it dissolve where it is. Do not chew it, crush it or swallow it whole.", p)

def c12_patch():
    p = [title("Changing a patch: the old one comes off first")]
    cols = [("Remove, fold", ["Fold the old patch", "sticky sides together,", "then into the secure", "container."], ["Never cut it.", "Find every old patch."]),
            ("New, dry site", ["Not where the old", "patch was. Clean with", "water only for opioid", "patches. Clip hair,", "do not shave."], []),
            ("Press flat", ["Press with the palm", "of the hand: 30", "seconds for fentanyl.", "Seal every edge."], []),
            ("Record", ["Date, time and site", "on the MAR. Label the", "patch as your policy", "says."], [])]
    for i, (h, ls, red) in enumerate(cols):
        x = 30 + i * 228
        p += card(x, 70, 216, 256, h, ls, n=i + 1, hsize=19)
        for j, s in enumerate(red): p.append(text(x + 20, 266 + j * 26, s, 17, RED, "start", True))
    p += bar(346, "No heat on the patch, ever. After an opioid patch, rinse your hands with water only.", RED, TINT, size=17)
    save("cns12/cns12_patch_chart.svg", W, 416, "Changing a transdermal patch",
         "Four numbered panels. 1, remove and fold: fold the old patch sticky sides together, then into the secure container. Never cut it. Find every old patch. "
         "2, new, dry site: not where the old patch was; clean with water only for opioid patches; clip hair, do not shave. "
         "3, press flat: press with the palm of the hand, 30 seconds for fentanyl; seal every edge. "
         "4, record: date, time and site on the MAR; label the patch as your policy says. "
         "No heat on the patch, ever. After an opioid patch, rinse your hands with water only.", p)

def c12_ear():
    p = [title("Straighten the ear canal before the drops")]
    p += card(30, 70, 444, 172, "Adults, and children over 3", ["The canal is curved.", "", "Hold the top of the ear and pull", "it gently up and back."], n=1)
    p += card(486, 70, 444, 172, "Children under 3 years", ["The canal is shorter.", "", "Hold the ear lobe and pull it", "gently down and back."], n=2)
    p += bar(262, "The age limit differs between sources. Follow your agency's policy.", NAVY, PALE)
    save("cns12/cns12_ear_chart.svg", W, 332, "Straightening the ear canal",
         "Two numbered panels. 1, adults, and children over 3: the canal is curved; hold the top of the ear and pull it gently up and back. "
         "2, children under 3 years: the canal is shorter; hold the ear lobe and pull it gently down and back. "
         "The age limit differs between sources. Follow your agency's policy.", p)

def c12_nose():
    p = [title("Nasal spray: aim away from the middle of the nose")]
    p += card(30, 70, 420, 330, "Opposite hand, aim out", [], fill=OK, edge=GREEN)
    p += [text(56, 150, "Right nostril: left hand.", 19, INK, "start", True), text(56, 184, "Left nostril: right hand.", 19, INK, "start", True),
          text(56, 236, "Point the tip up and toward the", 18, INK, "start"), text(56, 262, "outer side of the nostril, away", 18, INK, "start"),
          text(56, 288, "from the septum (the wall in the", 18, INK, "start"), text(56, 314, "middle of the nose).", 18, INK, "start"),
          text(56, 366, "Spraying straight up the middle", 17, RED, "start", True), text(56, 390 - 2, "can cause nosebleeds.", 17, RED, "start", True)]
    steps = ["Blow the nose gently", "Sit up, head slightly forward", "Tip just inside, not touching", "Opposite hand", "Aim up and out",
             "Spray, with a gentle breath in", "No hard sniff", "Wipe the tip, put on the cap"]
    p += [rect(470, 70, 460, 330, PALE, NAVY)]
    for i, s in enumerate(steps):
        y = 104 + i * 38; red = s == "No hard sniff"
        p += [badge(500, y, i + 1, RED if red else NAVY), text(530, y + 6.5, s, 18, RED if red else INK, "start", red)]
    save("cns12/cns12_nose_chart.svg", W, 420, "Nasal spray: aim away from the septum",
         "Left panel, opposite hand, aim out: right nostril, left hand; left nostril, right hand. Point the tip up and toward the outer side of the nostril, "
         "away from the septum, the wall in the middle of the nose. Spraying straight up the middle can cause nosebleeds. "
         "Right panel, eight steps: 1, blow the nose gently. 2, sit up, head slightly forward. 3, tip just inside, not touching. 4, opposite hand. "
         "5, aim up and out. 6, spray, with a gentle breath in. 7, no hard sniff. 8, wipe the tip, put on the cap.", p)

def c12_mdi():
    p = [title("Metered-dose inhaler with a spacer: one puff at a time")]
    st = [("Shake", ["5 or 6 times, before", "every puff."]), ("Breathe out", ["Normally, away from", "the spacer."]),
          ("Seal, press once", ["Lips around the", "mouthpiece. One puff."]), ("Breathe in slowly", ["About 5 seconds.", "No whistle."]),
          ("Hold", ["10 seconds, or as", "long as they can."]), ("Wait, then repeat", ["30 to 60 seconds", "between puffs."])]
    for i, (h, ls) in enumerate(st):
        x, y = 30 + i % 3 * 306, 70 + i // 3 * 150
        p += card(x, y, 288, 136, h, ls, n=i + 1, hsize=19)
    p += bar(378, "After a corticosteroid: rinse, gargle and spit.", GREEN, OK)
    save("cns12/cns12_mdi_chart.svg", W, 448, "Metered-dose inhaler with a spacer",
         "Six numbered panels. 1, shake: 5 or 6 times, before every puff. 2, breathe out: normally, away from the spacer. "
         "3, seal and press once: lips around the mouthpiece, one puff. 4, breathe in slowly: about 5 seconds, no whistle. "
         "5, hold: 10 seconds, or as long as they can. 6, wait, then repeat: 30 to 60 seconds between puffs. "
         "After a corticosteroid: rinse, gargle and spit.", p)

def c13_syringes():
    p = [title("Three syringes, three scales: read the barrel first")]
    hx = [30, 290, 520, 690]; hw = [250, 220, 160, 240]
    heads = ["Syringe", "Marked in", "Each line", "Use for"]
    for x, w, h in zip(hx, hw, heads): p += [rect(x, 62, w, 40, NAVY, NAVY), text(x + w / 2, 89, h, 19, "#FFFFFF", bold=True)]
    rows = [(["Insulin syringe", "(100 units)"], ["Units", "10 to 100"], "2 units", ["Insulin only"], True),
            (["1 mL (tuberculin)", "syringe"], ["mL", "0.1 to 1.0"], "0.01 mL", ["Small doses,", "not insulin"], False),
            (["3 mL syringe"], ["mL", "½ to 3"], "0.1 mL", ["Most other", "injections"], False)]
    y = 112
    for a, b, c, d, ins in rows:
        h = 76; f = OK if ins else PALE; e = GREEN if ins else NAVY
        for x, w in zip(hx, hw): p.append(rect(x, y, w, h, f, e))
        for x, w, s, bold in ((hx[0], hw[0], a, True), (hx[1], hw[1], b, False), (hx[2], hw[2], [c], True), (hx[3], hw[3], d, False)):
            n = len(s); ty = y + h / 2 + 6.5 - (n - 1) * 12
            p.append(text(x + w / 2, ty, s, 19 if bold else 18, (GREEN if ins else NAVY) if bold else INK, bold=bold, lead=1.3))
        y += h + 8
    p += bar(y + 8, "Units are not millilitres. Insulin in the wrong syringe can mean ten times the dose.", RED, TINT, size=17.5)
    p += [text(W / 2, y + 96, "Measure insulin only in an insulin syringe or an insulin pen.", 17, NAVY, bold=True)]
    save("cns13/cns13_syringes_chart.svg", W, y + 116, "Insulin, 1 mL and 3 mL syringes",
         "A table of three syringes. Insulin syringe, 100 units: marked in units, 10 to 100; each line is 2 units; insulin only. "
         "1 mL (tuberculin) syringe: marked in mL, 0.1 to 1.0; each line is 0.01 mL; small doses, not insulin. "
         "3 mL syringe: marked in mL, one half to 3; each line is 0.1 mL; most other injections. "
         "Units are not millilitres. Insulin in the wrong syringe can mean ten times the dose. Measure insulin only in an insulin syringe or an insulin pen.", p)

def c13_mixing():
    p = [title("Mixing regular and NPH insulin: clear before cloudy"),
         text(W / 2, 70, "Example order: regular insulin 6 units and NPH insulin 14 units, in one insulin syringe", 17, INK)]
    st = [("Air into cloudy", ["NPH vial upright.", "Inject 14 units of air,", "needle above the", "insulin."]),
          ("Air into clear", ["Regular vial upright.", "Inject 6 units of air."]),
          ("Draw up clear", ["Regular vial upside", "down. Withdraw", "6 units."]),
          ("Then cloudy", ["NPH vial upside down.", "Withdraw 14 units:", "total 20 units."])]
    for i, (h, ls) in enumerate(st):
        x = 30 + i * 228
        p += card(x, 90, 216, 188, h, ls, n=i + 1, hsize=19, fill=OK if i == 3 else PALE, edge=GREEN if i == 3 else NAVY)
    p += bar(298, "Clear before cloudy, so that no NPH gets into the regular vial.", NAVY, PALE)
    p += bar(362, "Never mix glargine, detemir or degludec with any other insulin.", RED, TINT)
    save("cns13/cns13_mixing_chart.svg", W, 432, "Mixing regular and NPH insulin in one syringe",
         "Example order: regular insulin 6 units and NPH insulin 14 units, in one insulin syringe. Four numbered panels. "
         "1, air into cloudy: NPH vial upright; inject 14 units of air, needle above the insulin. 2, air into clear: regular vial upright; inject 6 units of air. "
         "3, draw up clear: regular vial upside down; withdraw 6 units. 4, then cloudy: NPH vial upside down; withdraw 14 units, total 20 units. "
         "Clear before cloudy, so that no NPH gets into the regular vial. Never mix glargine, detemir or degludec with any other insulin.", p)

if __name__ == "__main__":
    for f in (c12_cart, c12_threechecks, c12_label, c12_measure, c12_sublingual, c12_patch, c12_ear, c12_nose, c12_mdi, c13_syringes, c13_mixing): f()
