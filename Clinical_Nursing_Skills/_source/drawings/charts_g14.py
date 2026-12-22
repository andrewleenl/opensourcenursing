"""Text charts for Chapters 14 and 15 (group g14 of the December 20, 2026 figure review). They keep only the teaching points
of the old drawings and of the chapter text beside them. Run: python charts_g14.py  (or  python charts_g14.py c14_gravity)."""
import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from charts import *
from svgkit import arrow

INK = "#1b2733"

def rows(y, items, label_w=250, h=64, size=17):
    """Rows with a bold label on the left and one or two lines of text on the right.
    items: (label, [lines], edge, fill). Returns (parts, next y)."""
    p = []
    for lab, lines, edge, fill in items:
        p += [rect(30, y, 900, h, fill, edge), text(50, y + h / 2 + 6.5, lab, 18, edge, "start", True)]
        y0 = y + h / 2 + 6 - (len(lines) - 1) * size * 1.3 / 2
        p.append(text(30 + label_w + 20, y0, lines, size, INK, "start", lead=1.3))
        y += h + 10
    return p, y

def nrows(y, items, h=58, size=18, head_w=200):
    """Numbered rows: (head, text, edge, fill)."""
    p = []
    for i, (hd, s, edge, fill) in enumerate(items):
        p += [rect(30, y, 900, h, fill, edge), badge(62, y + h / 2, i + 1, edge), text(96, y + h / 2 + 6.5, hd, 19, edge, "start", True),
              text(96 + head_w, y + h / 2 + 6.5, s, size, INK, "start")]
        y += h + 10
    return p, y

# ---------------------------------------------------------------- Chapter 14
def c14_sites():
    p = [title("Where to put a peripheral IV in an adult")]
    p += card(30, 66, 288, 190, "Forearm", ["First choice. Flat, no", "joint, less pain. Start", "low, above the wrist,", "and work up."], good=True, fill=OK, edge=GREEN)
    p += card(336, 66, 288, 190, "", ["It bends, so catheters", "fail early. Keep it for", "emergencies and for", "blood samples."], fill=AMBT, edge=AMBER)
    p += [text(356, 107, "Bend of the elbow", 20, AMBER, "start", True)]
    p += card(642, 66, 288, 190, "Wrist", ["Nerves lie close to the", "skin on the palm side", "and the thumb side.", "Avoid it."], good=False, fill=TINT, edge=RED)
    p += [text(W / 2, 288, "The hand is a second choice.", 18, NAVY, bold=True)]
    p += [rect(30, 306, 900, 200, PALE, NAVY), text(50, 342, "Arms to leave alone", 20, NAVY, "start", True)]
    p += [mark(66, 374, False), text(94, 380, "Never: an arm with a dialysis fistula or graft", 18, RED, "start", True)]
    p += bullets(56, 418, ["Use the other arm: swelling, lymphedema, infection, a burn, a fresh wound or a fracture",
                           "Use the other arm: weakness after a stroke, or a PICC in place",
                           "After breast surgery: use the other arm if you can"], 17, 30)
    p += [text(W / 2, 534, "If kidney disease is advanced, ask the team first. Forearm veins may be needed for a fistula.", 17, GREY)]
    save("cns14/cns14_sites_chart.svg", W, 554, "Where to put a peripheral IV in an adult",
         "Forearm, with a tick: first choice. Flat, no joint, less pain. Start low, above the wrist, and work up. Bend of the elbow: it bends, so catheters fail early. Keep it for emergencies and for blood samples. Wrist, with a cross: nerves lie close to the skin on the palm side and the thumb side. Avoid it. The hand is a second choice. Arms to leave alone. Never: an arm with a dialysis fistula or graft. Use the other arm: swelling, lymphedema, infection, a burn, a fresh wound or a fracture. Use the other arm: weakness after a stroke, or a PICC in place. After breast surgery: use the other arm if you can. If kidney disease is advanced, ask the team first. Forearm veins may be needed for a fistula.", p)

def c14_gravity():
    p = [title("Same order, two sets: 125 mL/h by gravity")]
    p += [rect(30, 64, 900, 60, PALE, NAVY), text(W / 2, 101, "drops per minute = mL per hour × drop factor ÷ 60", 21, NAVY, bold=True)]
    for i, (hd, sum_, ans, cnt) in enumerate([("Macrodrip set: 20 drops make 1 mL", "125 × 20 ÷ 60 = 41.7, round to 42", "42 drops a minute", "Count for 15 seconds: 10 to 11 drops"),
                                               ("Microdrip set: 60 drops make 1 mL", "125 × 60 ÷ 60 = 125", "125 drops a minute", "Count for 15 seconds: about 31 drops")]):
        x = 30 + i * 456
        p += [rect(x, 142, 444, 196, PALE, NAVY), text(x + 222, 180, hd, 20, NAVY, bold=True), text(x + 222, 222, sum_, 18, INK),
              text(x + 222, 266, ans, 26, GREEN, bold=True), text(x + 222, 310, cnt, 17, INK)]
    p += bar(356, "Check again for a full minute before you leave.", NAVY, PALE)
    p += bar(422, "The drop factor is printed on the tubing package. Never guess it from the look of the set.", RED, TINT, size=17)
    save("cns14/cns14_gravity_chart.svg", W, 492, "Drops per minute with two different sets",
         "Same order, two sets: 125 mL/h by gravity. Drops per minute equals mL per hour times drop factor divided by 60. Macrodrip set, 20 drops make 1 mL: 125 times 20 divided by 60 equals 41.7, round to 42. 42 drops a minute. Count for 15 seconds: 10 to 11 drops. Microdrip set, 60 drops make 1 mL: 125 times 60 divided by 60 equals 125. 125 drops a minute. Count for 15 seconds: about 31 drops. Check again for a full minute before you leave. The drop factor is printed on the tubing package. Never guess it from the look of the set.", p)

def c14_air():
    p = [title("Air embolism: first actions")]
    p += [rect(30, 64, 900, 150, TINT, RED), text(50, 98, "Suspect it when a line came apart or was just removed, and the client suddenly has:", 18, RED, "start", True)]
    p += bullets(56, 136, ["Shortness of breath or cough", "Chest, neck or shoulder pain"], 17, 32)
    p += bullets(496, 136, ["Dizziness, confusion, fear", "Fast heart rate, low blood pressure"], 17, 32)
    p += [text(50, 200, "Most people tolerate small bubbles. Still, remove all the air you can.", 17, GREY, "start")]
    q, y = nrows(232, [("Seal it", "Clamp the line, or cover the hole.", RED, TINT),
                       ("Call", "The emergency team, now.", NAVY, PALE),
                       ("Position", "Left side, with the head lower than the heart.", NAVY, PALE),
                       ("Oxygen", "100%, by order or directive.", NAVY, PALE),
                       ("Stay", "Vital signs. Report, and document.", NAVY, PALE)], head_w=150)
    p += q
    p += bar(y + 4, "Never sit the client up.", RED, TINT)
    p += [text(W / 2, y + 86, "The position is the usual teaching, but the proof for it is weak.", 17, GREY),
          text(W / 2, y + 110, "Sealing the opening and getting help come first.", 17, GREY)]
    save("cns14/cns14_air_chart.svg", W, y + 128, "Air embolism: first actions",
         "Suspect it when a line came apart or was just removed, and the client suddenly has shortness of breath or cough; chest, neck or shoulder pain; dizziness, confusion, fear; or a fast heart rate and low blood pressure. Most people tolerate small bubbles. Still, remove all the air you can. Five actions in order. 1, seal it: clamp the line, or cover the hole. 2, call the emergency team, now. 3, position: left side, with the head lower than the heart. 4, oxygen: 100%, by order or directive. 5, stay: vital signs, report, and document. Never sit the client up. The position is the usual teaching, but the proof for it is weak. Sealing the opening and getting help come first.", p)

def c14_transfusion_time():
    p = [title("One unit of red cells: the 4-hour clock")]
    q, y = rows(66, [
        ("Before pickup", ["Order, consent, an IV that works, and baseline", "vital signs, 30 minutes or less before the start"], NAVY, PALE),
        ("0 h: blood issued", ["The clock starts when the blood leaves the blood bank."], NAVY, PALE),
        ("Start", ["Bedside check first. 50 mL/h.", "Stay with the client, and watch closely."], AMBER, AMBT),
        ("15 min after start", ["Vital signs. If well, go up to the ordered rate."], AMBER, AMBT),
        ("Usual end", ["About 2 hours. Vital signs. Flush with saline."], NAVY, PALE),
        ("4 h after issue", ["Must be finished. Stop if any is left."], RED, TINT)])
    p += q
    p += card(30, y + 8, 444, 164, "In the line", ["Only 0.9% sodium chloride. No drugs.", "Blood set with a filter (170 to 260", "microns). New set after 4 units or 4 hours."])
    p += card(486, y + 8, 444, 164, "After the unit", ["Keep watching for at least 30 minutes.", "Reactions can start up to 4 hours later,", "and breathing problems up to 24 hours later."], fill=AMBT, edge=AMBER)
    save("cns14/cns14_transfusion_time_chart.svg", W, y + 192, "The 4-hour clock for one unit of red cells",
         "One unit of red cells: the 4-hour clock. Before pickup: order, consent, an IV that works, and baseline vital signs, 30 minutes or less before the start. 0 hours, blood issued: the clock starts when the blood leaves the blood bank. Start: bedside check first; 50 mL/h; stay with the client, and watch closely. 15 minutes after the start: vital signs; if well, go up to the ordered rate. Usual end: about 2 hours; vital signs; flush with saline. 4 hours after issue: must be finished; stop if any is left. In the line: only 0.9% sodium chloride, no drugs; a blood set with a filter of 170 to 260 microns; a new set after 4 units or 4 hours. After the unit: keep watching for at least 30 minutes. Reactions can start up to 4 hours later, and breathing problems up to 24 hours later.", p)

def c14_site_problems():
    p = [title("Three site problems, and what to do first")]
    cols = [("Infiltration", "Ordinary fluid in the tissue", ["Swollen, tight, cool, pale", "Leaking, slow flow, alarms"], ["Stop.", "Take the catheter out.", "Raise the arm. Report."], AMBER, AMBT),
            ("Phlebitis", "The vein is inflamed", ["Sore, warm, red", "Red line or hard cord", "along the vein"], ["Stop.", "Take the catheter out.", "Report. Use the other arm."], AMBER, AMBT),
            ("Extravasation", "A harmful drug in the tissue", ["Burning, stinging pain,", "then blisters, dead skin"], ["Stop. LEAVE the catheter in.", "Do not flush. Aspirate.", "Call for help now."], RED, TINT)]
    for i, (hd, what, signs, do, edge, fill) in enumerate(cols):
        x = 30 + i * 306
        p += [rect(x, 66, 288, 352, fill, edge), text(x + 144, 104, hd, 21, edge, bold=True), text(x + 144, 134, what, 17, INK, bold=True)]
        p.append(text(x + 20, 176, signs, 17, INK, "start", lead=1.35))
        p += [rect(x + 12, 250, 264, 154, "#FFFFFF", edge), text(x + 144, 282, "Do first", 18, edge, bold=True), text(x + 26, 318, do, 17, INK, "start", lead=1.4)]
    p += [rect(30, 436, 900, 76, PALE, NAVY), text(W / 2, 468, "Redness is harder to see on brown or black skin.", 18, NAVY, bold=True),
          text(W / 2, 496, "Feel for warmth, swelling, hardness and pain, and compare both arms.", 18, NAVY, bold=True)]
    save("cns14/cns14_site_problems_chart.svg", W, 532, "Infiltration, phlebitis and extravasation",
         "Three site problems, and what to do first. Infiltration: ordinary fluid in the tissue; swollen, tight, cool, pale; leaking, slow flow, alarms. Do first: stop, take the catheter out, raise the arm, report. Phlebitis: the vein is inflamed; sore, warm, red; a red line or hard cord along the vein. Do first: stop, take the catheter out, report, use the other arm. Extravasation: a harmful drug in the tissue; burning, stinging pain, then blisters and dead skin. Do first: stop, leave the catheter in, do not flush, aspirate, call for help now. Redness is harder to see on brown or black skin. Feel for warmth, swelling, hardness and pain, and compare both arms.", p)

# ---------------------------------------------------------------- Chapter 15
def c15_clean():
    p = [title("Clean from the cleanest part outward")]
    p += card(30, 66, 540, 252, "Closed incision", [], fill=PALE, edge=NAVY)
    for i, (hd, s) in enumerate([("Along the incision", "From the centre to each end"), ("Close beside it", "From one end to the other"), ("Farther out", "Straight lines, moving away each time")]):
        y = 140 + i * 60
        p += [badge(66, y - 6, i + 1), text(96, y, hd, 18, NAVY, "start", True), text(96, y + 24, s, 17, INK, "start")]
    p += card(588, 66, 342, 252, "Drain site", ["Start right beside the drain,", "and circle outward."], fill=PALE, edge=NAVY)
    p += bar(338, "One gauze, one stroke, then throw it away. Never go back over a clean part.", RED, TINT)
    save("cns15/cns15_clean_chart.svg", W, 408, "Cleaning an incision and a drain site",
         "Clean from the cleanest part outward. Closed incision: 1, along the incision, from the centre to each end. 2, close beside it, from one end to the other. 3, farther out, in straight lines, moving away each time. Drain site: start right beside the drain, and circle outward. One gauze, one stroke, then throw it away. Never go back over a clean part.", p)

def c15_packing():
    p = [title("Packing a deep wound")]
    p += card(30, 66, 288, 220, "Right", ["Loose, and touching", "every wall. One piece,", "with a tail that you can", "see, taped to the skin."], good=True, fill=OK, edge=GREEN)
    p += card(336, 66, 288, 220, "Too tight", ["Presses on the walls,", "hurts, and slows", "healing."], good=False, fill=TINT, edge=RED)
    p += card(642, 66, 288, 220, "Gap and no tail", ["Fluid pools in the space.", "The piece can be lost", "inside."], good=False, fill=TINT, edge=RED)
    p += bar(306, "Count it in, count it out, and chart both numbers.", NAVY, PALE)
    p += bar(370, "A piece is missing? Tell the prescriber now.", RED, TINT)
    save("cns15/cns15_packing_chart.svg", W, 440, "Packing a deep wound",
         "Right, with a tick: loose, and touching every wall; one piece, with a tail that you can see, taped to the skin. Too tight, with a cross: presses on the walls, hurts, and slows healing. Gap and no tail, with a cross: fluid pools in the space, and the piece can be lost inside. Count it in, count it out, and chart both numbers. A piece is missing? Tell the prescriber now.", p)

def c15_clock():
    p = [title("Use a clock face to say where")]
    cx, cy, r = 220, 280, 150
    p += [rect(30, 66, 380, 430, PALE, NAVY), f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFFFF" stroke="{NAVY}" stroke-width="3"/>']
    import math
    for h in range(1, 13):
        a = math.radians(h * 30 - 90); x, y = cx + (r - 26) * math.cos(a), cy + (r - 26) * math.sin(a)
        p.append(text(round(x, 1), round(y + 7, 1), str(h), 20, NAVY, bold=h in (12, 3, 6, 9)))
    p += [text(cx, 100, "Toward the head", 17, NAVY, bold=True), text(cx, 476, "Toward the feet", 17, NAVY, bold=True)]
    p += card(428, 66, 502, 136, "Undermining", ["A shelf of space under the edge.", "\"2 cm deep, from 2 to 5 o'clock\""])
    p += card(428, 216, 502, 136, "Tunnel (sinus)", ["A narrow path in one direction.", "\"3 cm long, at 9 o'clock\""])
    p += card(428, 366, 502, 130, "12 o'clock is toward the head", ["On a foot, write down where you put 12."], fill=OK, edge=GREEN, hsize=19)
    p += bar(516, "Probe gently. Stop when you meet resistance, or if you cannot feel the end.", RED, TINT, size=17)
    save("cns15/cns15_clock_chart.svg", W, 586, "Using a clock face to describe a wound",
         "A clock face, with 12 toward the head and 6 toward the feet. Undermining: a shelf of space under the edge, for example 2 cm deep, from 2 to 5 o'clock. Tunnel, or sinus: a narrow path in one direction, for example 3 cm long, at 9 o'clock. 12 o'clock is toward the head. On a foot, write down where you put 12. Probe gently. Stop when you meet resistance, or if you cannot feel the end.", p)

def c15_infection():
    p = [title("Local or spreading infection?")]
    p += [rect(30, 66, 444, 360, AMBT, AMBER), text(252, 104, "Local: within 2 cm of the edge", 19, AMBER, bold=True)]
    p += bullets(56, 146, ["More drainage, new smell", "New or more pain", "Red, warm, swollen edge", "Pus, or a bigger wound", "Bleeds easily", "Healing has stopped"], 17, 31)
    p += [text(252, 352, "Report the same shift.", 18, AMBER, bold=True), text(252, 380, "Clean well, and keep watching the edge.", 17, INK),
          text(252, 404, "Ask about an antimicrobial dressing.", 17, INK)]
    p += [rect(486, 66, 444, 360, TINT, RED), text(708, 104, "Spreading: more than 2 cm", 19, RED, bold=True)]
    p += bullets(512, 146, ["Redness or colour change growing", "Firm, swollen skin", "Red streaks, sore glands", "Crackling under the skin", "Fever, or feels unwell", "The wound breaks open"], 17, 31)
    p += [text(708, 352, "Report now.", 18, RED, bold=True), text(708, 380, "Seen today; may need antibiotics.", 17, INK),
          text(708, 404, "Check vital signs. Think of sepsis.", 17, INK)]
    p += bar(446, "On brown or black skin, look for any colour change, and feel for heat, swelling and firmness.", NAVY, PALE, size=17)
    save("cns15/cns15_infection_chart.svg", W, 516, "Local or spreading wound infection",
         "Local infection, within 2 cm of the edge: more drainage, new smell; new or more pain; red, warm, swollen edge; pus, or a bigger wound; bleeds easily; healing has stopped. Report the same shift. Clean well, and keep watching the edge. Ask about an antimicrobial dressing. Spreading infection, more than 2 cm: redness or colour change growing; firm, swollen skin; red streaks, sore glands; crackling under the skin; fever, or feels unwell; the wound breaks open. Report now. The client needs to be seen today, and may need antibiotics. Check vital signs. Think of sepsis. On brown or black skin, look for any colour change, and feel for heat, swelling and firmness.", p)

def c15_evisceration():
    p = [title("The wound has opened: the first minutes")]
    p += [rect(30, 64, 900, 64, TINT, RED), text(W / 2, 104, "\"Something gave way.\"  A sudden gush of pink fluid.  Edges apart, or bowel showing.", 18, RED, bold=True)]
    q, y = nrows(146, [("Call for help", "Surgeon and rapid response, now. Send someone else.", NAVY, PALE),
                       ("Position", "Head only slightly raised, knees bent: less pull on the abdomen.", NAVY, PALE),
                       ("Cover", "Sterile dressings soaked in sterile saline. Keep them moist.", NAVY, PALE),
                       ("Nothing by mouth", "Surgery is likely. Keep the IV running, or ask for one.", NAVY, PALE),
                       ("Watch", "Vital signs, colour, bleeding, pain. Speak calmly.", NAVY, PALE)], head_w=190, size=17)
    p += q
    p += bar(y + 4, "Stay with the client. Do not push anything back in.", RED, TINT)
    save("cns15/cns15_evisceration_chart.svg", W, y + 74, "When an abdominal wound opens",
         "Warning signs: the client says that something gave way; a sudden gush of pink fluid; edges apart, or bowel showing. Five actions. 1, call for help: surgeon and rapid response, now; send someone else. 2, position: head only slightly raised, knees bent, which takes the pull off the abdomen. 3, cover: sterile dressings soaked in sterile saline; keep them moist. 4, nothing by mouth: surgery is likely; keep the IV running, or ask for one. 5, watch: vital signs, colour, bleeding, pain; speak calmly. Stay with the client. Do not push anything back in.", p)

def c14_set():
    p = [title("Parts of a primary IV set, from bag to client")]
    parts = [("Spike", "Sterile: it goes into the port of the bag."), ("Drip chamber", "Squeeze it, and fill it one third to one half."),
             ("Back-check valve", "Stops a piggyback from flowing up (some sets)."), ("Upper port", "Above the pump: for the piggyback."),
             ("Roller clamp", "Close it before you spike the bag."), ("Lower port", "Near the client: for IV push."),
             ("Luer end", "Sterile: keep the cap on until you connect.")]
    y = 66
    for i, (hd, s) in enumerate(parts):
        p += [rect(30, y, 900, 48, PALE, NAVY), badge(62, y + 24, i + 1), text(96, y + 30, hd, 18, NAVY, "start", True), text(290, y + 30, s, 17, INK, "start")]
        y += 56
    p += [text(W / 2, y + 26, "How full is the drip chamber?", 19, NAVY, bold=True)]
    y += 42
    for i, (hd, s, c, f) in enumerate([("Right", "one third to one half", GREEN, OK), ("Too low", "air gets in", RED, TINT), ("Too full", "no drops to see", RED, TINT)]):
        x = 30 + i * 306; p += [rect(x, y, 288, 76, f, c), text(x + 144, y + 32, hd, 19, c, bold=True), text(x + 144, y + 60, s, 17, INK)]
    y += 94
    p += [rect(30, y, 900, 100, PALE, NAVY), text(W / 2, y + 32, "Trace the line every time you touch it", 19, NAVY, bold=True),
          text(W / 2, y + 60, "From the client's IV site, up the tubing, past each port, clamp and pump, to the bag label.", 17, INK),
          text(W / 2, y + 85, "Label each line near the client and near the bag.", 17, INK)]
    save("cns14/cns14_set_chart.svg", W, y + 120, "Parts of a primary IV set",
         "Parts of a primary IV set, from bag to client. 1, spike: sterile, it goes into the port of the bag. 2, drip chamber: squeeze it, and fill it one third to one half. 3, back-check valve: stops a piggyback from flowing up, in some sets. 4, upper port: above the pump, for the piggyback. 5, roller clamp: close it before you spike the bag. 6, lower port: near the client, for IV push. 7, Luer end: sterile, keep the cap on until you connect. How full is the drip chamber? Right: one third to one half. Too low: air gets in. Too full: no drops to see. Trace the line every time you touch it: from the client's IV site, up the tubing, past each port, clamp and pump, to the bag label. Label each line near the client and near the bag.", p)

def c15_field():
    p = [title("The sterile field: what counts as sterile")]
    p += [rect(30, 64, 444, 112, TINT, RED), text(50, 100, "Outer 2.5 cm: not sterile", 19, RED, "start", True),
          text(50, 130, "The border is the only part", 17, INK, "start"), text(50, 154, "that bare hands may touch.", 17, INK, "start")]
    p += [rect(486, 64, 444, 112, OK, GREEN), text(506, 100, "Inside the border: sterile", 19, GREEN, "start", True),
          text(506, 130, "Keep every item in here.", 17, INK, "start")]
    rules = [("Set up just before you need it.", "Best supported by evidence"), ("Keep it dry. Wet or torn means not sterile.", "Expert consensus"),
             ("Waist height or higher, and always in sight.", "Expert consensus"), ("Do not reach, cough or talk over it.", "Expert consensus"),
             ("Not sure? Then it is not sterile.", "Expert consensus")]
    y = 194
    for i, (s, ev) in enumerate(rules):
        strong = i == 0
        p += [rect(30, y, 900, 50, OK if strong else PALE, GREEN if strong else NAVY), badge(62, y + 25, i + 1, GREEN if strong else NAVY),
              text(96, y + 31, s, 18, INK, "start"), text(910, y + 31, ev, 16, GREEN if strong else GREY, "end", strong)]
        y += 60
    save("cns15/cns15_field_chart.svg", W, y + 6, "What counts as sterile on a sterile field",
         "The outer 2.5 cm of the wrap is not sterile: the border is the only part that bare hands may touch. Inside the border is sterile: keep every item in here. Five rules. 1, set up just before you need it; this rule is best supported by evidence. 2, keep it dry; wet or torn means not sterile. 3, waist height or higher, and always in sight. 4, do not reach, cough or talk over it. 5, not sure? Then it is not sterile. Rules 2 to 5 rest on expert consensus.", p)

def c15_measure():
    p = [title("Length, width and depth")]
    p += card(30, 66, 288, 176, "Method A: longest", ["Longest line = length.", "Widest line at a right", "angle to it = width."], n="A")
    p += card(336, 66, 288, 176, "Method B: head to toe", ["Head to toe = length.", "Side to side = width."], n="B")
    p += card(642, 66, 288, 176, "Depth", ["Moist swab, straight down", "to the deepest point. Mark", "the swab level with the", "skin, then measure it."])
    p += bar(262, "Two methods give different numbers. Use your agency's method, the same way every time.", NAVY, PALE, size=17)
    save("cns15/cns15_measure_chart.svg", W, 332, "Measuring a wound",
         "Method A, longest: the longest line is the length, and the widest line at a right angle to it is the width. Method B, head to toe: head to toe is the length, and side to side is the width. Depth: a moist swab goes straight down to the deepest point; mark the swab level with the skin, then measure it. Two methods give different numbers. Use your agency's method, the same way every time.", p)

def c15_irrigate():
    p = [title("Irrigating a wound")]
    def items(x, lst):
        q = []; y = 146
        for first, more in lst:
            q += [f'<circle cx="{x}" cy="{y - 5.5}" r="4" fill="{NAVY}"/>', text(x + 14, y, first, 17, INK, "start")]
            if more: q.append(text(x + 14, y + 24, more, 17, GREY if more.startswith("(") else INK, "start"))
            y += 56
        return q
    p += card(30, 66, 444, 300, "What you need", [], fill=PALE, edge=NAVY)
    p += items(56, [("30 to 35 mL syringe, with a blunt", "18 or 19 gauge tip"), ("About 100 to 150 mL, or until", "the fluid runs clear"),
                    ("Room or body temperature", "(cold fluid hurts)"), ("Gloves, gown and face shield", "(expect splashes)")])
    p += card(486, 66, 444, 300, "How", [], fill=PALE, edge=NAVY)
    p += items(512, [("Tip 10 to 15 cm above the wound", ""), ("Aim from the clean side, so that", "it runs away from healthy skin"),
                     ("Basin below, to catch and", "measure the fluid"), ("Never push the tip into the tissue", "")])
    p += bar(386, "All the fluid must come out.", NAVY, PALE)
    p += bar(450, "No known end to it? Do not irrigate. Ask.", RED, TINT)
    save("cns15/cns15_irrigate_chart.svg", W, 520, "Irrigating a wound",
         "What you need: a 30 to 35 mL syringe with a blunt 18 or 19 gauge tip; about 100 to 150 mL, or until the fluid runs clear; fluid at room or body temperature, because cold fluid hurts; gloves, gown and face shield, because irrigation splashes. How: hold the tip 10 to 15 cm above the wound; aim from the clean side, so that it runs away from healthy skin; a basin below, to catch and measure the fluid; never push the tip into the tissue. All the fluid must come out. No known end to it? Do not irrigate. Ask.", p)

def c15_drains():
    p = [title("Three common surgical drains")]
    p += card(30, 66, 288, 200, "Jackson-Pratt (JP)", ["Closed, with suction.", "A squeezed bulb pulls", "fluid out. For smaller", "amounts."])
    p += card(336, 66, 288, 200, "Hemovac", ["Closed, with suction.", "A flattened spring", "container pulls fluid", "out. Holds up to 500 mL."])
    p += card(642, 66, 288, 200, "Penrose", ["Open, with no suction.", "A soft, flat tube with a", "safety pin. Fluid runs", "onto gauze: weigh or", "describe it."], fill=AMBT, edge=AMBER)
    p += bar(286, "Closed drains pull only while they are flat. After you empty one, squeeze it flat again.", NAVY, PALE, size=17)
    save("cns15/cns15_drains_chart.svg", W, 356, "Three common surgical drains",
         "Jackson-Pratt, or JP: closed, with suction; a squeezed bulb pulls fluid out; for smaller amounts. Hemovac: closed, with suction; a flattened spring container pulls fluid out; holds up to 500 mL. Penrose: open, with no suction; a soft, flat tube with a safety pin; fluid runs onto gauze, and you weigh or describe it. Closed drains pull only while they are flat. After you empty one, squeeze it flat again.", p)

ALL = [c14_sites, c14_set, c14_gravity, c14_site_problems, c14_air, c14_transfusion_time, c15_field, c15_measure, c15_clean, c15_irrigate, c15_packing, c15_drains, c15_clock, c15_infection, c15_evisceration]
if __name__ == "__main__":
    for f in ALL:
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]: f()
