"""Text charts for Chapter 16 (group g16, December 20, 2026). They replace drawings that Andrew marked "Fix" or
"Replace with a photo", and keep only the teaching points of the old drawing and of the chapter text beside it.
Run: python charts_g16.py   Files: assets/img/cns16/cns16_<name>_chart.svg
"""
import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from charts import *

INK = "#1b2733"

def row2(y, n, head, lines, c=NAVY, f=PALE, h=None, hx=96):
    """A numbered row: a bold heading, then one or two lines of text under it."""
    h = h or (48 + 24 * len(lines))
    p = [rect(30, y, 900, h, f, c), badge(62, y + h / 2, n, c), text(hx, y + 32, head, 19, c, "start", True)]
    for i, s in enumerate(lines): p.append(text(hx, y + 58 + i * 24, s, 17, INK, "start"))
    return p, h


def bl(x, y, items, size=17, line=23, gap=33):
    """Bullets; an item may be a list of lines, with the bullet on the first line only. Returns parts and the next y."""
    p = []
    for it in items:
        ls = it if isinstance(it, list) else [it]
        p.append(f'<circle cx="{x}" cy="{y - 5.5}" r="4" fill="{NAVY}"/>')
        p.append(text(x + 14, y, ls, size, INK, "start", lead=line / size))
        y += line * (len(ls) - 1) + gap
    return p

def c16_cough():
    p = [title("Breathe, hold, support, then cough or huff")]
    rows = [("Breathe in slowly", ["Sit up, shoulders loose. Fill from the bottom of the ribs."]),
            ("Hold and support", ["Hold for about 3 seconds. Press a pillow firmly on the incision."]),
            ("Cough", ["Lean forward a little. Two or three short, sharp coughs."]),
            ("Or huff", ["Mouth open, a long, strong breath out, like fogging a mirror."])]
    y = 66
    for i, (hd, ls) in enumerate(rows):
        q, h = row2(y, i + 1, hd, ls); p += q; y += h + 10
    p += bar(y + 4, "The huff hurts less, and tires the client less.")
    save("cns16/cns16_cough_chart.svg", W, y + 74, "A splinted cough, and the huff",
         "Four steps. 1, breathe in slowly: sit up, shoulders loose, and fill from the bottom of the ribs. 2, hold and support: hold for about 3 seconds, and press a pillow firmly on the incision. 3, cough: lean forward a little, with two or three short, sharp coughs. 4, or huff: mouth open, a long, strong breath out, like fogging a mirror. The huff hurts less, and tires the client less.", p)

def c16_zones():
    p = [title("Zones from the client's own best (example: 400 L/min)")]
    bands = [("Green zone", "320 to 400", "80 to 100% of personal best", "Keep to the plan.", GREEN, OK),
             ("Yellow zone", "240 to 320", "60 to 80%: asthma is getting worse", "Follow the yellow steps.", AMBER, AMBT),
             ("Red zone", "Below 240", "Below 60%: danger", "Follow the red steps and get help now.", RED, TINT)]
    y = 66
    for nm, rng, pct, act, c, f in bands:
        p += [rect(30, y, 900, 88, f, c), text(56, y + 36, nm, 21, c, "start", True), text(56, y + 66, rng + " L/min", 19, c, "start", True),
              text(310, y + 36, pct, 18, c, "start", True), text(310, y + 66, act, 18, INK, "start")]
        y += 98
    p += card(30, y + 6, 444, 132, "Work it out", ["400 × 0.80 = 320 L/min", "400 × 0.60 = 240 L/min"])
    p += card(486, y + 6, 444, 132, "Plans differ", ["Some plans start the red zone below 50%.", "Use the numbers on the client's own plan."], fill=AMBT, edge=AMBER)
    save("cns16/cns16_zones_chart.svg", W, y + 158, "Peak flow zones",
         "Zones worked out from the client's own best, for an example of 400 litres per minute. Green zone, 320 to 400 L/min: 80 to 100% of personal best; keep to the plan. Yellow zone, 240 to 320 L/min: 60 to 80%, asthma is getting worse; follow the yellow steps. Red zone, below 240 L/min: below 60%, danger; follow the red steps and get help now. Work it out: 400 × 0.80 = 320 L/min, and 400 × 0.60 = 240 L/min. Plans differ: some plans start the red zone below 50%. Use the numbers on the client's own plan.", p)

def c16_yank():
    p = [title("Oral suction: along the gums and cheeks")]
    p += card(30, 66, 444, 236, "Suction here", [], good=True, fill=OK, edge=GREEN)
    p += bl(56, 146, ["In at the side of the mouth", ["The pocket between the gum and", "the cheek, on both sides"], "Under the tongue", "Keep the tip moving"])
    p += card(486, 66, 444, 236, "Stay away", [], good=False, fill=TINT, edge=RED)
    p += bl(512, 146, [["The back of the throat: it makes", "the client gag and vomit"], ["Never force the tip between", "the teeth"]])
    p += card(30, 320, 900, 104, "Each pass", ["10 to 15 seconds at most. Then rest for 30 seconds to 1 minute."])
    save("cns16/cns16_yank_where_chart.svg", W, 444, "Where to suction the mouth",
         "Suction here: in at the side of the mouth; the pocket between the gum and the cheek, on both sides; under the tongue; keep the tip moving. Stay away from the back of the throat: it makes the client gag and vomit. Never force the tip between the teeth. Each pass: 10 to 15 seconds at most, then rest for 30 seconds to 1 minute.", p)

def c16_np():
    p = [title("Nasopharyngeal suction: off going in, on coming out")]
    p += card(30, 66, 444, 250, "In: port open, no suction", [], n=1, fill=OK, edge=GREEN)
    p += bl(56, 146, ["Catheter lubricated", ["Straight back along the floor of", "the nose, not up"], "About 13 to 15 cm in most adults", ["No force. The tip stays above", "the voice box."]])
    p += card(486, 66, 444, 250, "Out: port covered", [], n=2)
    p += bl(512, 146, [["Turn the catheter as you take", "it out"], "10 seconds is a safe aim", "Never over 15 seconds"])
    p += [rect(30, 334, 900, 96, TINT, RED), text(W / 2, 370, "Stop if the SpO₂ falls, the pulse slows, there is fresh blood", 18, RED, bold=True),
          text(W / 2, 400, "or noisy breathing, or the client says stop.", 18, RED, bold=True)]
    save("cns16/cns16_np_path_chart.svg", W, 450, "Nasopharyngeal suction",
         "1, in, with the port open and no suction: the catheter is lubricated; it goes straight back along the floor of the nose, not up; about 13 to 15 cm in most adults; no force, and the tip stays above the voice box. 2, out, with the port covered: turn the catheter as you take it out; 10 seconds is a safe aim, and never over 15 seconds. Stop if the SpO₂ falls, the pulse slows, there is fresh blood or noisy breathing, or the client says stop.", p)

def c16_ties():
    p = [title("Change the ties with two people")]
    cols = [("One person holds", ["A gloved helper holds", "the flange still the", "whole time."]),
            ("New on first", ["Fasten the new ties", "before the old ones", "come off. Cut the old", "ties last."]),
            ("Check the fit", ["One or two fingers fit", "under the ties. Use the", "number in your agency", "policy."])]
    for i, (h, ls) in enumerate(cols): p += card(30 + i * 306, 66, 288, 184, h, ls, n=i + 1)
    p += bar(268, "The tube is most likely to come out while the ties are being changed.", RED, TINT)
    save("cns16/cns16_ties_chart.svg", W, 338, "Changing tracheostomy ties",
         "Three steps. 1, one person holds: a gloved helper holds the flange still the whole time. 2, new on first: fasten the new ties before the old ones come off, and cut the old ties last. 3, check the fit: one or two fingers fit under the ties; use the number in your agency policy. The tube is most likely to come out while the ties are being changed.", p)

def c16_depth():
    p = [title("Shallow first: stop at the end of the tube")]
    p += card(30, 66, 444, 136, "Shallow: use this first", ["To the measured length of the", "tracheostomy tube, no further."], good=True, fill=OK, edge=GREEN)
    p += card(486, 66, 444, 136, "Deep: only if shallow fails", ["The catheter goes on until it", "touches. It can injure the airway."], fill=TINT, edge=RED)
    p += card(30, 220, 444, 158, "How wide? Half or less", ["The catheter fills half or less of", "the inside of the tube, so that", "air gets past it."])
    p += card(486, 220, 444, 158, "Worked example", ["Tube inside diameter: 8 mm", "Half is 4 mm. 1 Fr is about 0.33 mm,", "so 4 mm is 12 Fr: use 12 Fr or less."])
    save("cns16/cns16_depth_chart.svg", W, 398, "Suction depth and catheter size",
         "Shallow, use this first: to the measured length of the tracheostomy tube, no further. Deep, only if shallow fails: the catheter goes on until it touches, and it can injure the airway. How wide? The catheter fills half or less of the inside of the tube, so that air gets past it. Worked example: tube inside diameter 8 mm; half is 4 mm; 1 French is about 0.33 mm, so 4 mm is 12 French: use 12 French or less.", p)

def c16_chambers():
    p = [title("The three jobs of a chest drainage unit (wet suction type)"),
         text(W - 30, 84, "From the client", 18, NAVY, "end", True), text(30, 84, "To the wall suction", 18, NAVY, "start", True)]
    cols = [("Suction control", ["Holds 20 cm of water.", "The water level or a", "dial sets the suction,", "not the wall gauge.", "Gentle bubbling is", "normal here."]),
            ("Water seal", ["Water to the 2 cm line.", "A one-way door: air", "out, none back in.", "The level moves with", "breathing. Top it up", "to the 2 cm line."]),
            ("Collection", ["Takes the drainage", "from the client.", "Marked in mL. Look at", "the amount, the colour", "and the change over", "time."])]
    for i, (h, ls) in enumerate(cols):
        x = 30 + i * 308
        p += card(x, 104, 284, 236, h, ls, n=3 - i)
        if i < 2: p.append(f'<line x1="{x + 306}" y1="222" x2="{x + 288}" y2="222" stroke="{NAVY}" stroke-width="3" marker-end="url(#a{NAVY[1:]})"/>')
    p += bar(356, "The order sets the suction, through the water level or the dial. The wall gauge does not.", NAVY, PALE, size=17)
    save("cns16/cns16_chambers_chart.svg", W, 426, "The three chambers of a chest drainage unit",
         "Drainage comes from the client on the right and moves to the left, toward the wall suction. 1, collection: takes the drainage from the client; marked in mL; look at the amount, the colour and the change over time. 2, water seal: water to the 2 cm line; a one-way door, air out and none back in; the level moves with breathing; top it up to the 2 cm line. 3, suction control: holds 20 cm of water; the water level or a dial sets the suction, not the wall gauge; gentle bubbling is normal here. The order sets the suction, through the water level or the dial. The wall gauge does not.", p)

def c16_seal():
    p = [title("What the water seal tells you"),
         text(W / 2, 70, "Turn the suction off for a moment to look, if the order allows.", 17, GREY)]
    rows = [("Rises and falls with each breath", ["Normal. It is called tidaling. The tube is open and in the pleural space."], GREEN, OK),
            ("Bubbles now and then, on a cough or a breath out", ["Expected while a pneumothorax is leaving. Note it at each check."], NAVY, PALE),
            ("Bubbles all the time", ["An air leak: in the system, at the site or in the lung.", "Check each connection. Report a new leak."], AMBER, AMBT),
            ("Does not move", ["A kink, a clot, a clamp, or a lung that is full again.", "Look at the client first, then at the tubing."], AMBER, AMBT)]
    y = 88
    for i, (hd, ls, c, f) in enumerate(rows):
        q, h = row2(y, i + 1, hd, ls, c, f); p += q; y += h + 10
    p += bar(y + 4, "Trouble breathing with any of these? Help first, then find the cause.", RED, TINT)
    save("cns16/cns16_seal_chart.svg", W, y + 74, "What the water seal tells you",
         "Turn the suction off for a moment to look, if the order allows. 1, rises and falls with each breath: normal, called tidaling; the tube is open and in the pleural space. 2, bubbles now and then, on a cough or a breath out: expected while a pneumothorax is leaving; note it at each check. 3, bubbles all the time: an air leak, in the system, at the site or in the lung; check each connection and report a new leak. 4, does not move: a kink, a clot, a clamp, or a lung that is full again; look at the client first, then at the tubing. Trouble breathing with any of these? Help first, then find the cause.", p)

def c16_ct_emerg():
    p = [title("Two emergencies: know the first move")]
    sets = [("Off the drainage unit", NAVY, PALE, [["Put the open end of the tube in", "sterile water, 2 to 5 cm under."], ["Call for help. Watch the", "breathing."], ["Clean the ends. Connect a new", "unit."]]),
            ("Out of the chest", RED, TINT, [["Cover the hole with a gloved", "hand."], ["Call for help now."], ["Dressing: taped on three sides,", "or as your agency policy says."]])]
    for k, (h, c, f, steps) in enumerate(sets):
        x = 30 + k * 456
        p += [rect(x, 66, 444, 262, f, c), text(x + 222, 104, "The tube comes " + h.lower(), 19, c, bold=True)]
        y = 150
        for i, ls in enumerate(steps):
            p += [badge(x + 36, y - 6, i + 1, c), text(x + 66, y, ls, 17, INK, "start")]
            y += 20 + 22 * len(ls)
    p += bar(346, "Keep sterile water, clamps, gauze and tape at the bedside.", NAVY, PALE)
    save("cns16/cns16_ct_emerg_chart.svg", W, 416, "Two chest tube emergencies",
         "The tube comes off the drainage unit: 1, put the open end of the tube in sterile water, 2 to 5 cm under; 2, call for help and watch the breathing; 3, clean the ends and connect a new unit. The tube comes out of the chest: 1, cover the hole with a gloved hand; 2, call for help now; 3, dressing, taped on three sides, or as your agency policy says. Keep sterile water, clamps, gauze and tape at the bedside.", p)

def c16_sputum():
    p = [title("Sputum, not saliva")]
    steps = [("Wake up", "Early morning is best, before food and drink."),
             ("Rinse?", "For a culture, rinse with water. For TB, no tap water."),
             ("Breathe", "Two or three slow, deep breaths."),
             ("Cough", "From deep in the chest, into the container."),
             ("Close and label", "Lid on at once. Label at the bedside. Send it.")]
    y = 66
    for i, (h, s) in enumerate(steps):
        p += [rect(30, y, 900, 50, PALE, NAVY), badge(62, y + 25, i + 1), text(96, y + 31, h, 18, NAVY, "start", True), text(270, y + 31, s, 18, INK, "start")]
        y += 60
    p += card(30, y + 8, 444, 150, "Good: from the lungs", ["Thick. Clear, white, yellow, green,", "rusty or bloody. Came up with a", "deep cough. For TB, 5 to 10 mL."], good=True, fill=OK, edge=GREEN)
    p += card(486, y + 8, 444, 150, "Poor: from the mouth", ["Thin, clear and foamy. Spit, or drool", "from the nose or mouth. The lab", "may reject it. Try again."], good=False, fill=TINT, edge=RED)
    save("cns16/cns16_sputum_chart.svg", W, y + 178, "Collecting a sputum sample",
         "Five steps. 1, wake up: early morning is best, before food and drink. 2, rinse? For a culture, rinse with water; for TB, no tap water. 3, breathe: two or three slow, deep breaths. 4, cough: from deep in the chest, into the container. 5, close and label: lid on at once, label at the bedside, and send it. Good, from the lungs: thick; clear, white, yellow, green, rusty or bloody; came up with a deep cough; for TB, 5 to 10 mL. Poor, from the mouth: thin, clear and foamy; spit, or drool from the nose or mouth. The lab may reject it: try again.", p)

def c16_flowmeter():
    p = [title("Read the flow meter at the middle of the ball")]
    p += card(30, 66, 444, 132, "Eye level", ["Look straight at the ball, not from", "above or below."], n=1)
    p += card(486, 66, 444, 132, "Right gas", ["Medical air meters look similar. Read", "the label on the meter and the outlet."], n=2, edge=RED, fill=TINT)
    p += card(30, 216, 444, 132, "Trace it", ["Follow the tubing from the outlet to", "the client. Feel the flow at the device."], n=3)
    p += card(486, 216, 444, 132, "On after the flow", ["For a reservoir mask, fill the bag", "before it goes on the face."], n=4)
    p += bar(366, "Example: the middle of the ball is on the 3 line, so the flow is 3 L/min.", NAVY, PALE)
    save("cns16/cns16_flowmeter_chart.svg", W, 436, "Reading a flow meter",
         "Read the flow meter at the middle of the ball. 1, eye level: look straight at the ball, not from above or below. 2, right gas: medical air meters look similar, so read the label on the meter and the outlet. 3, trace it: follow the tubing from the outlet to the client, and feel the flow at the device. 4, on after the flow: for a reservoir mask, fill the bag before it goes on the face. Example: the middle of the ball is on the 3 line, so the flow is 3 L/min.", p)

ALL = [c16_flowmeter, c16_cough, c16_zones, c16_yank, c16_np, c16_ties, c16_depth, c16_chambers, c16_seal, c16_ct_emerg, c16_sputum]
if __name__ == "__main__":
    for f in ALL: f()
