"""Group g08: text charts for chapters 8 and 9 that replace drawings marked "Fix" or "Replace with a photo"
in the review of December 20, 2026. Same teaching points as the old drawings; no drawn people, hands, beds or chairs.
Run: python charts_g08.py
"""
import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
import math
from charts import *   # title, badge, mark, card, bar, bullets, steps_chart, W, OK, AMBER, AMBT; NAVY, RED, GREEN, GREY, PALE, TINT, text, rect, save

INK = "#1b2733"

def arrow_r(x1, y, x2, c=NAVY):
    return f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{c}" stroke-width="4" marker-end="url(#a{c[1:]})"/>'

def row(y, n, s, c=NAVY, f=PALE, h=50, size=18, x=30, w=900, bold=False):
    return [rect(x, y, w, h, f, c), badge(x + 32, y + h / 2, n, c), text(x + 66, y + h / 2 + 6.5, s, size, c if bold else INK, "start", bold)]

def blist(x, y, items, size=17, gap=32, c=INK):
    """Bullets; an item may be a tuple of lines, and only its first line gets a dot."""
    p = []
    for it in items:
        lines = it if isinstance(it, tuple) else (it,)
        p.append(f'<circle cx="{x}" cy="{y - 5.5}" r="4" fill="{NAVY if c == INK else c}"/>')
        for ln in lines: p.append(text(x + 14, y, ln, size, c, "start")); y += gap
    return p

def three_checks(path, head, cols, stop, name, desc):
    p = [title(head)]
    for i, (h, ls) in enumerate(cols): p += card(30 + i * 306, 70, 288, 172, h, ls, n=i + 1)
    p += bar(262, stop, RED, TINT)
    save(path, W, 332, name, desc, p)

# ---------------- Chapter 8 ----------------

def c08_feeding_position():
    p = [title("Sit up to eat, and sit down to help")]
    p += card(30, 70, 444, 260, "The client", [], fill=PALE, edge=NAVY)
    p += bullets(56, 150, ["In a chair if possible", "In bed: head up, as close to 90° as is safe", "Hips and knees bent, back supported", "Feet flat on the floor or a footrest", "Head in the middle, tipped slightly forward"], 17, 34)
    p += card(486, 70, 444, 260, "The helper", [], fill=PALE, edge=NAVY)
    p += blist(512, 150, ["Sit down, at the same eye level", "Bring the spoon from below the mouth", ("The client does not have to look up,", "so the head does not tip back")], 17, 34)
    p += bar(350, "Stay upright for at least 30 minutes after eating.", GREEN, OK)
    save("cns08/cns08_feeding_position_chart.svg", W, 420, "Position for eating",
         "Two panels. The client: in a chair if possible; in bed, head up, as close to 90 degrees as is safe; hips and knees bent, back supported; feet flat on the floor or a footrest; head in the middle, tipped slightly forward. The helper: sit down, at the same eye level; bring the spoon from below the mouth; the client does not have to look up, so the head does not tip back. Stay upright for at least 30 minutes after eating.", p)

def c08_pureed():
    three_checks("cns08/cns08_pureed_chart.svg", "Level 4, pureed: three quick checks",
        [("Smooth", ["No lumps, skin, seeds", "or fibres.", "No chewing needed."]),
         ("Holds its shape", ["A fork leaves a clear", "pattern on the top."]),
         ("Not sticky, not runny", ["Slides off a tilted spoon", "with little left behind.", "No thin liquid runs out."])],
        "Lumps, or liquid that separates? Do not serve it. Call the kitchen.", "Pureed food, level 4: three checks",
        "Three checks of pureed food, level 4. 1, smooth: no lumps, skin, seeds or fibres; no chewing needed. 2, holds its shape: a fork leaves a clear pattern on the top. 3, not sticky, not runny: it slides off a tilted spoon with little left behind, and no thin liquid runs out. Lumps, or liquid that separates? Do not serve it. Call the kitchen.")

def c08_minced_moist():
    three_checks("cns08/cns08_minced_moist_chart.svg", "Level 5, minced and moist: three quick checks",
        [("Small pieces", ["No wider than 4 mm for", "adults, about the gap", "between the prongs of", "a fork."]),
         ("Soft", ["Pieces squash easily", "under a fork, with only", "light pressure."]),
         ("Moist", ["Holds together on a spoon,", "slides off when tilted, and", "no thin liquid runs out."])],
        "Thin liquid around the food, or lumps you cannot squash? Do not serve it. Call the kitchen.", "Minced and moist food, level 5: three checks",
        "Three checks of minced and moist food, level 5. 1, small pieces: no wider than 4 mm for adults, about the gap between the prongs of a fork. 2, soft: the pieces squash easily under a fork, with only light pressure. 3, moist: it holds together on a spoon, slides off when tilted, and no thin liquid runs out. Thin liquid around the food, or lumps you cannot squash? Do not serve it. Call the kitchen.")

def c08_read_volume():
    p = [title("Read the volume at eye level")]
    items = ["Gloves on. Pour into a marked container.", "Set it on a flat surface.", "Bend down so that your eyes are level with the fluid.",
             "The top of the fluid curves. Read the bottom of the curve.", "Write the number at once, in millilitres (mL)."]
    y = 70
    for i, s in enumerate(items): p += row(y, i + 1, s); y += 60
    p += bar(y + 6, "Example: the bottom of the curve is at the 300 mark, so write 300 mL.", GREEN, OK)
    save("cns08/cns08_read_volume_chart.svg", W, y + 76, "Reading a volume",
         "Five steps. 1, gloves on; pour into a marked container. 2, set it on a flat surface. 3, bend down so that your eyes are level with the fluid. 4, the top of the fluid curves; read the bottom of the curve. 5, write the number at once, in millilitres (mL). Example: the bottom of the curve is at the 300 mark, so write 300 mL.", p)

def c08_tube_length():
    p = [title("How long should the tube be?")]
    marks_ = [("N", "Tip of the nose"), ("E", "Earlobe"), ("X", "Xiphoid: lower tip", "of the breastbone")]
    for i, m in enumerate(marks_):
        x = 30 + i * 310
        p += [rect(x, 66, 280, 92, PALE, NAVY), f'<circle cx="{x + 40}" cy="112" r="22" fill="{NAVY}"/>', text(x + 40, 120, m[0], 22, "#FFFFFF", bold=True),
              text(x + 76, 108 if len(m) == 3 else 119, m[1], 18, INK, "start")]
        if len(m) == 3: p.append(text(x + 76, 132, m[2], 18, INK, "start"))
        if i < 2: p.append(arrow_r(x + 282, 112, x + 308))
    p.append(text(W / 2, 194, "Example: nose to earlobe to xiphoid (NEX) measures 50 cm", 19, NAVY, bold=True))
    rows = [("NEX alone", "Often too short", "50 cm", RED, TINT),
            ("NEX or XEN, plus 10 cm", "Rarely too short, often too long", "60 cm", AMBER, AMBT),
            ("Corrected NEX (CoNEX)", "(50 × 0.38696) + 30.37 + 6", "55.7 cm", GREEN, OK)]
    y = 214
    for h, s, v, c, f in rows:
        p += [rect(30, y, 900, 62, f, c), text(54, y + 39, h, 19, c, "start", True), text(330, y + 39, s, 17, INK, "start"), text(906, y + 40, v, 21, c, "end", True)]
        y += 72
    p += bar(y + 4, "Use your agency's method. No method is safe without an X-ray check.", RED, TINT)
    save("cns08/cns08_tube_length_chart.svg", W, y + 74, "Measuring the length of a nasogastric tube",
         "Three landmarks: N, the tip of the nose; E, the earlobe; X, the xiphoid, the lower tip of the breastbone. Example: nose to earlobe to xiphoid (NEX) measures 50 cm. NEX alone gives 50 cm and is often too short. NEX or XEN, plus 10 cm, gives 60 cm: rarely too short, often too long. Corrected NEX (CoNEX), (50 times 0.38696) plus 30.37 plus 6, gives 55.7 cm. Use your agency's method. No method is safe without an X-ray check.", p)

def c08_crush_pouch():
    p = [title("One tablet, one pouch, one client")]
    p += card(30, 70, 288, 244, "Check", ["Can this one be crushed?", "Never crush these:"], n=1)
    p += [text(50, 202, "ER  XR  SR  CR  LA", 18, RED, "start", True), text(50, 228, "Coated tablets", 18, RED, "start", True),
          text(50, 264, "Not sure? Ask the", 17, INK, "start"), text(50, 287, "pharmacist first.", 17, INK, "start")]
    p += card(336, 70, 288, 244, "Crush in a pouch", ["Crush the tablet inside", "its own pouch, in the", "crusher, to a fine", "powder."], n=2)
    p += card(642, 70, 288, 244, "Empty it all", ["Tap the pouch empty", "into the cup, then throw", "the pouch away.", "Label the cup."], n=3)
    p += bar(334, "Powder left in a shared crusher goes into the next client's dose. Clean it every time.", RED, TINT, size=17)
    save("cns08/cns08_crush_pouch_chart.svg", W, 404, "Crushing a tablet in a pouch",
         "Three steps. 1, check: can this one be crushed? Never crush these: names that end in ER, XR, SR, CR or LA, and coated tablets. Not sure? Ask the pharmacist first. 2, crush in a pouch: crush the tablet inside its own pouch, in the crusher, to a fine powder. 3, empty it all: tap the pouch empty into the cup, then throw the pouch away; label the cup. Powder left in a shared crusher goes into the next client's dose. Clean it every time.", p)

def c08_bed_angle():
    p = [title("Head of the bed at 30° to 45° during feeding")]
    # gauge: flat line is the bed, two lines show the 30 and 45 degree limits
    p += [rect(30, 70, 340, 250, OK, GREEN)]
    cx, cy = 290, 270
    wedge = []
    for a in (30, 45):
        r = math.radians(a); ex, ey = cx - 200 * math.cos(r), cy - 200 * math.sin(r)
        wedge.append((ex, ey))
    p += [f'<path d="M{cx},{cy} L{wedge[0][0]:.1f},{wedge[0][1]:.1f} L{wedge[1][0]:.1f},{wedge[1][1]:.1f} z" fill="#CFE5D8"/>',
          f'<line x1="{cx - 230}" y1="{cy}" x2="{cx + 50}" y2="{cy}" stroke="{GREY}" stroke-width="4" stroke-linecap="round"/>']
    for ex, ey in wedge: p.append(f'<line x1="{cx}" y1="{cy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{GREEN}" stroke-width="5" stroke-linecap="round"/>')
    p += [text(110, 124, "45°", 20, GREEN, "middle", True), text(78, 186, "30°", 20, GREEN, "middle", True), text(200, 302, "bed flat", 17, GREY)]
    p += card(390, 70, 540, 250, "Before you start", [], fill=PALE, edge=NAVY)
    p += blist(416, 150, [("Label on the container: name, formula,", "date and time hung"), ("Follow the line with your hand, from the", "container to the client's tube"), "Check the pump rate against the order"], 17, 30)
    p += bar(340, "Stop the feed before you lay the bed flat.", RED, TINT)
    save("cns08/cns08_bed_angle_chart.svg", W, 410, "Head of the bed during tube feeding",
         "A gauge shows the head of the bed raised between 30 and 45 degrees from flat. Before you start: the label on the container shows the name, formula, and date and time hung; follow the line with your hand, from the container to the client's tube; check the pump rate against the order. Stop the feed before you lay the bed flat.", p)

# ---------------- Chapter 9 ----------------

def c09_bedpan_place():
    p = [title("Which end of the pan goes under the buttocks?")]
    p += card(30, 70, 444, 200, "Regular bedpan", [], fill=PALE, edge=NAVY)
    p += blist(56, 150, [("Wide, rounded shelf: under the buttocks,", "toward the head of the bed"), "Narrow, open end: toward the feet"], 17, 32)
    p += card(486, 70, 444, 200, "Fracture (slipper) pan", [], fill=PALE, edge=NAVY)
    p += blist(512, 150, [("Thin, flat end: under the buttocks,", "toward the head of the bed"), "Deep end and handle: toward the feet"], 17, 32)
    p += bar(290, "Use a fracture pan when the client cannot lift the hips, or after back or hip surgery.", NAVY, PALE, size=17)
    p += bar(354, "Never push a pan under the client. Roll the client onto it, or have them lift.", RED, TINT, size=17)
    save("cns09/cns09_bedpan_place_chart.svg", W, 424, "Placing a bedpan or a fracture pan",
         "Two panels. Regular bedpan: the wide, rounded shelf goes under the buttocks, toward the head of the bed; the narrow, open end points toward the feet. Fracture, or slipper, pan: the thin, flat end goes under the buttocks, toward the head of the bed; the deep end and the handle point toward the feet. Use a fracture pan when the client cannot lift the hips, or after back or hip surgery. Never push a pan under the client. Roll the client onto it, or have them lift.", p)

def c09_scan_probe():
    p = [title("Bladder scan: where to put the probe, and what to look for")]
    p += card(30, 70, 900, 150, "Placing the probe, client lying on the back", [], n=1)
    p += bullets(56, 150, ["Gel first, then the probe in the midline, about 3 cm above the pubic bone", "Angle the probe down toward the bladder, and hold it still while it scans"], 17, 36)
    p += card(30, 238, 444, 170, "Centred", ["The dark bladder is in the middle", "of the screen.", "A reading of 412 mL can be accepted."], good=True, fill=OK, edge=GREEN)
    p += card(486, 238, 444, 170, "Cut off", ["Part of the bladder is off the edge.", "The reading shows >412 mL: the true", "volume is larger. Aim again and rescan."], good=False, fill=TINT, edge=RED)
    p += bar(428, "Take 2 or 3 readings. Aim for the largest dark area.", NAVY, PALE)
    save("cns09/cns09_scan_probe_chart.svg", W, 498, "Bladder scan: probe position and screen",
         "1, placing the probe, client lying on the back: gel first, then the probe in the midline, about 3 cm above the pubic bone; angle the probe down toward the bladder, and hold it still while it scans. Centred, with a tick: the dark bladder is in the middle of the screen, and a reading of 412 mL can be accepted. Cut off, with a cross: part of the bladder is off the edge; the reading shows greater than 412 mL, so the true volume is larger; aim again and rescan. Take 2 or 3 readings. Aim for the largest dark area.", p)

def c09_scan_decide():
    p = [title("What to do with the bladder scan volume"), text(W / 2, 66, "Adult inpatient, unless ordered otherwise", 17, GREY)]
    p += [rect(190, 82, 580, 74, PALE, NAVY), text(W / 2, 112, "Any retention symptoms?", 20, NAVY, bold=True),
          text(W / 2, 140, "pain, fullness, urge but cannot void, leaking, small voids", 17, INK)]
    p += [f'<line x1="300" y1="156" x2="250" y2="188" stroke="{NAVY}" stroke-width="3" marker-end="url(#a{NAVY[1:]})"/>',
          f'<line x1="660" y1="156" x2="710" y2="188" stroke="{NAVY}" stroke-width="3" marker-end="url(#a{NAVY[1:]})"/>',
          text(236, 178, "Yes", 18, NAVY, "end", True), text(724, 178, "No", 18, NAVY, "start", True)]
    def col(x, head, rows):
        q = [rect(x, 194, 444, 46, NAVY, NAVY), text(x + 222, 224, head, 19, "#FFFFFF", bold=True)]
        y = 252
        for v, s1, s2, c, f in rows:
            q += [rect(x, y, 444, 68, f, c), text(x + 18, y + 41, v, 18, c, "start", True), text(x + 172, y + 30, s1, 17, INK, "start"), text(x + 172, y + 54, s2, 17, INK, "start")]
            y += 78
        return q
    p += col(30, "Scan now", [("300 mL or more", "Intermittent catheterization,", "as ordered", RED, TINT),
                              ("Under 300 mL", "Look for another cause of", "the symptoms. Scan again.", NAVY, PALE)])
    p += col(486, "Scan from 3 hours after the last void", [("500 mL or more", "Intermittent catheterization,", "as ordered", RED, TINT),
                                                             ("300 to 499 mL", "Help the client to void.", "Scan again soon.", AMBER, AMBT),
                                                             ("Under 300 mL", "Keep watching. Is the client", "drinking enough?", GREEN, OK)])
    p += [rect(30, 418, 444, 68, AMBT, AMBER), text(252, 446, "Urine output under 35 mL/h:", 17, AMBER, bold=True),
          text(252, 470, "call the prescriber. This is not retention.", 17, AMBER, bold=True)]
    p += [text(W / 2, 520, "Follow the order or directive when it gives different volumes. Your agency's numbers may differ.", 17, GREY)]
    save("cns09/cns09_scan_decide_chart.svg", W, 540, "What to do with the bladder scan volume",
         "A decision chart for an adult inpatient, unless ordered otherwise. Any retention symptoms: pain, fullness, urge but cannot void, leaking, small voids? Yes: scan now. 300 mL or more: intermittent catheterization, as ordered. Under 300 mL: look for another cause of the symptoms, and scan again. No: scan from 3 hours after the last void. 500 mL or more: intermittent catheterization, as ordered. 300 to 499 mL: help the client to void, and scan again soon. Under 300 mL: keep watching; is the client drinking enough? Urine output under 35 mL/h: call the prescriber; this is not retention. Follow the order or directive when it gives different volumes. Your agency's numbers may differ.", p)

def c09_female_land():
    p = [title("Female landmarks: cleaning order, and finding the urethra")]
    p += card(30, 70, 444, 296, "Clean: one stroke per swab", [], n=1)
    p += blist(56, 150, ["Swab 1: one side, front to back", "Swab 2: the other side, front to back", ("Swab 3: straight down over the", "urethral opening")], 17, 32)
    p += [text(56, 300, "Front to back.", 18, RED, "start", True), text(56, 328, "Never use a swab twice.", 18, RED, "start", True)]
    p += card(486, 70, 444, 296, "No urine? It may be in the vagina", [], n=2, hsize=19)
    p += blist(512, 150, [("Leave the first catheter in place", "as a marker."), ("Insert a new sterile catheter into", "the urethral opening, just above it.")], 17, 32)
    p += [text(512, 300, "Never reuse the catheter that", 18, RED, "start", True), text(512, 328, "was in the vagina.", 18, RED, "start", True)]
    save("cns09/cns09_female_land_chart.svg", W, 386, "Female landmarks: cleaning and finding the urethra",
         "Two panels. 1, clean, one stroke per swab: swab 1, one side, front to back; swab 2, the other side, front to back; swab 3, straight down over the urethral opening. Front to back. Never use a swab twice. 2, no urine? It may be in the vagina: leave the first catheter in place as a marker, and insert a new sterile catheter into the urethral opening, just above it. Never reuse the catheter that was in the vagina.", p)

def c09_male_balloon():
    p = [title("Penis: advance the catheter to the Y before you fill the balloon")]
    p += card(30, 70, 444, 230, "Wrong: stopped when urine appeared", [], good=False, fill=TINT, edge=RED, hsize=18)
    p += blist(56, 150, [("Urine can flow while the balloon is", "still in the prostate or urethra."), ("Filling it there causes pain, tearing", "and bleeding.")], 17, 32)
    p += card(486, 70, 444, 230, "Right: advanced to the Y", [], good=True, fill=OK, edge=GREEN, hsize=18)
    p += blist(512, 150, [("Advance until the Y (bifurcation) is", "at the tip of the penis."), "Now the balloon is inside the bladder.", ("Fill it, then pull back gently until", "it stops.")], 17, 32)
    p += bar(320, "First urine does not mean the balloon is in the bladder.", RED, TINT)
    save("cns09/cns09_male_balloon_chart.svg", W, 390, "Advance to the Y before filling the balloon",
         "Two panels. Wrong, stopped when urine appeared: urine can flow while the balloon is still in the prostate or urethra; filling it there causes pain, tearing and bleeding. Right, advanced to the Y: advance until the Y, the bifurcation, is at the tip of the penis; now the balloon is inside the bladder; fill it, then pull back gently until it stops. First urine does not mean the balloon is in the bladder.", p)

def c09_closed_system():
    p = [title("Follow the system from the client to the bag: 6 checks")]
    items = ["Site: clean, with no redness, sores or leaking", "Secured, with slack: no pull on the urethra", "Tubing: no kinks, no loops, the client is not lying on it",
             "Closed: never disconnected. Use the port for samples", "Bag below the bladder, hung on the bed frame, not the rail", "Bag off the floor. Spout closed, not touching anything"]
    y = 70
    for i, s in enumerate(items): p += row(y, i + 1, s); y += 60
    p += bar(y + 6, "Seventh check, every day: does this client still need a catheter?", RED, TINT)
    save("cns09/cns09_closed_system_chart.svg", W, y + 76, "Checking a closed drainage system",
         "Six checks, from the client to the bag. 1, site: clean, with no redness, sores or leaking. 2, secured, with slack: no pull on the urethra. 3, tubing: no kinks, no loops, the client is not lying on it. 4, closed: never disconnected; use the port for samples. 5, bag below the bladder, hung on the bed frame, not the rail. 6, bag off the floor; spout closed, not touching anything. Seventh check, every day: does this client still need a catheter?", p)

def c09_deflate():
    p = [title("Emptying the balloon before removal")]
    p += card(30, 70, 444, 200, "Let it empty by itself", ["Attach the syringe to the balloon", "port. The water flows in and", "pushes the plunger back.", "Empty the syringe, attach it again,", "and check."], good=True, fill=OK, edge=GREEN, hsize=19)
    p += card(486, 70, 444, 200, "Do not pull hard on the plunger", ["Strong suction can crease the", "balloon, and the creased balloon", "scrapes the urethra."], good=False, fill=TINT, edge=RED, hsize=19)
    p += bar(290, "Compare what comes out with the volume that was charted. Never cut the catheter.", NAVY, PALE, size=17)
    save("cns09/cns09_deflate_chart.svg", W, 360, "Emptying the balloon before removal",
         "Two panels. Let it empty by itself: attach the syringe to the balloon port; the water flows in and pushes the plunger back; empty the syringe, attach it again, and check. Do not pull hard on the plunger: strong suction can crease the balloon, and the creased balloon scrapes the urethra. Compare what comes out with the volume that was charted. Never cut the catheter.", p)

def c09_sheath():
    p = [title("External sheath catheter: three things to check")]
    p += card(30, 70, 288, 210, "Leave a gap", ["About 3 cm between the", "tip of the penis and the", "end of the sheath, so", "the tip does not rub."], good=True, fill=OK, edge=GREEN)
    p += card(336, 70, 288, 210, "Tape in a spiral", ["Use the stretchy tape", "that came with the", "sheath, wrapped in a", "spiral."], good=True, fill=OK, edge=GREEN)
    p += card(642, 70, 288, 210, "Never a full ring", ["A ring of tape acts as a", "tourniquet: swelling and", "lost blood supply."], good=False, fill=TINT, edge=RED)
    p += bar(300, "Look at the colour, swelling and drainage 30 minutes after you put it on.", NAVY, PALE, size=17)
    save("cns09/cns09_sheath_chart.svg", W, 370, "External sheath catheter: three checks",
         "Three panels. Leave a gap, with a tick: about 3 cm between the tip of the penis and the end of the sheath, so the tip does not rub. Tape in a spiral, with a tick: use the stretchy tape that came with the sheath, wrapped in a spiral. Never a full ring, with a cross: a ring of tape acts as a tourniquet, with swelling and lost blood supply. Look at the colour, swelling and drainage 30 minutes after you put it on.", p)

def c09_wick():
    p = [title("External device for a client with a vulva: where it goes")]
    p.append(text(W / 2, 68, "Client on the back. The device stays outside the body, and its tube runs from the top end to suction.", 17, GREY))
    items = ["Top end: level with the pubic bone", "Soft side against the body, between the labia", "Lower end: tucked between the buttocks"]
    y = 86
    for i, s in enumerate(items): p += row(y, i + 1, s); y += 60
    p += [rect(30, y + 6, 900, 120, TINT, RED), text(54, y + 40, "Never", 20, RED, "start", True)]
    p += bullets(70, y + 72, ["put it into the vagina or anus", "push or drag it on the skin"], 17, 32, RED)
    p += bullets(500, y + 72, ["use it with a bedpan", "use it for urinary retention"], 17, 32, RED)
    y += 146
    p += bar(y, "Keep the suction on until the device is fully out. Follow the maker's directions for changes.", NAVY, PALE, size=17)
    save("cns09/cns09_wick_chart.svg", W, y + 70, "Placing an external urine device for a client with a vulva",
         "With the client on the back. The device stays outside the body, and its tube runs from the top end to suction. 1, top end: level with the pubic bone. 2, soft side against the body, between the labia. 3, lower end: tucked between the buttocks. Never put it into the vagina or anus, push or drag it on the skin, use it with a bedpan, or use it for urinary retention. Keep the suction on until the device is fully out. Follow the maker's directions for changes.", p)

ALL = [c08_feeding_position, c08_pureed, c08_minced_moist, c08_read_volume, c08_tube_length, c08_crush_pouch, c08_bed_angle,
       c09_bedpan_place, c09_scan_probe, c09_scan_decide, c09_female_land, c09_male_balloon, c09_closed_system, c09_deflate, c09_sheath, c09_wick]
if __name__ == "__main__":
    want = sys.argv[1:]
    for f in ALL:
        if not want or any(w in f.__name__ for w in want): f()
