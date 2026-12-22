"""Labelled drawings of equipment, for figures where no open photograph shows what the book teaches.

    python drawings/equipment.py
"""
from svgkit import *
from people import blob, line, circ, ell, pathd, curve, shape, group, title, clip, SKINS, SCRUB, SCRUB_D, TOP, TOP_D, SHEET, WOOD, STEEL, HAIR
BLUE, BLUE_D, GLOVE, GLOVE_D, LIGHT, WATER, AMBER = "#1F5F8B", "#174A6C", "#8FC1E3", "#2C6E9B", "#F7F9FB", "#BFDCEE", "#A86414"

def tag(x, y, lines, px, py, c=NAVY, side="start", size=18):
    """A label with a thin line from its edge to the part that it names."""
    n = len(lines) if isinstance(lines, list) else 1
    my = y + (n - 1) * size * .64 - size * .33
    long = max(map(len, lines if isinstance(lines, list) else [lines])) * size * .535
    x0 = x - 8 if px < x else min(x + long + 8, px)              # from the side of the words that faces the part
    if side == "start" and x < px < x + long:                    # the part is straight above or below the words
        x0, my = px, y - size if py < y else y + (n - 1) * size * 1.28 + 8
    return line(x0, my, px, py, c, 2) + circ(px, py, 4, c) + text(x, y, lines, size, c, side, True)

def sink():
    p = [title("A hand washing sink for staff")]
    p += [rect(20, 56, 920, 424, "#F3F6F9", "#C9D3DF"), line(20, 440, 940, 440, STEEL, 3)]
    # wall units
    p += [rect(330, 104, 64, 104, "#FFFFFF", NAVY, 8, 3), text(362, 150, "Soap", 16, bold=True), pathd("M352,208 H372 L366,222 H358 Z", STEEL, NAVY, 2)]
    p += [rect(560, 96, 110, 120, "#FFFFFF", NAVY, 8, 3), text(615, 150, ["Paper", "towels"], 16, bold=True), pathd("M584,216 H646 L640,250 H590 Z", "#FFFFFF", NAVY, 2)]
    # tap with long lever handles
    p += [pathd("M478,250 V196 Q478,166 450,166 Q430,166 430,190 V204", "none", NAVY, 15), pathd("M478,250 V196 Q478,166 450,166 Q430,166 430,190 V204", "none", "#DDE5EC", 10)]
    p += [curve([(478, 246), (520, 238), (556, 250)], NAVY, 11), curve([(478, 246), (520, 238), (556, 250)], "#DDE5EC", 6), pathd("M428,210 V256", "none", "#7FB7DA", 6)]
    # basin and drain pipe, nothing below
    p += [pathd("M352,258 H604 L586,322 Q578,346 548,346 H408 Q378,346 370,322 Z", "#FFFFFF", NAVY, 4), ell(478, 262, 116, 11, "#E4ECF3", NAVY, 2.5), pathd("M478,346 V376 Q478,390 492,390 H506 V372 H534", "none", STEEL, 9)]
    # bin
    p += [rect(640, 340, 84, 96, "#FFFFFF", NAVY, 6, 3), rect(634, 328, 96, 14, STEEL, NAVY, 5, 2.5), rect(664, 430, 36, 9, NAVY, NAVY, 3), text(682, 392, "Waste", 16, bold=True)]
    p += [tag(60, 148, ["Soap, within", "reach"], 330, 160), tag(770, 254, ["Long handles:", "use your elbow"], 552, 248), tag(770, 138, ["Clean towels", "from a dispenser"], 670, 140), tag(770, 360, ["Bin with a", "foot pedal"], 704, 434)]
    p += [tag(60, 300, ["Deep bowl, with no", "equipment in it"], 372, 310), tag(60, 392, ["No cupboard below"], 440, 392, c=GREEN)]
    p += [rect(20, 494, 920, 44, TINT, RED), text(480, 523, "For hand washing only. Hand rub hangs somewhere else, so that nobody mixes them up.", 18.5, RED, bold=True)]
    save("cns02/cns02_staff_sink.svg", 960, 552, "A hand washing sink for staff", "A sink on a wall with no cupboard below it. Soap and a paper towel dispenser are within reach, the tap has long handles that work with an elbow, and a waste bin with a foot pedal stands beside it. The bowl is deep and empty. The sink is for hand washing only, and hand rub hangs somewhere else.", p)

def minced():
    p = [title("Level 5, minced and moist: three quick checks")]
    meat, meat_d = "#B9825A", "#8A5A38"
    for i, (h, t) in enumerate((("1. Small pieces", ["No wider than 4 mm,", "about the gap between", "the prongs of a fork"]), ("2. Soft", ["Pieces squash easily", "under a fork, with", "only light pressure"]), ("3. Moist", ["Holds together on a spoon,", "slides off when tilted, and", "no thin liquid runs out"]))):
        x = 20 + i * 310
        p += [rect(x, 58, 300, 366, "#FFFFFF"), text(x + 150, 90, h, 21, bold=True), text(x + 150, 350, t, 18)]
    def fork(x, y, r):
        f = "".join(rect(k, -70, 8, 74, "#DDE5EC", NAVY, 4, 2) for k in (-40, -18, 4, 26)) + pathd("M-41,2 H35 Q34,40 8,48 V150 H-14 V48 Q-40,40 -41,2 Z", "#DDE5EC", NAVY, 2)
        return group(f"translate({x} {y}) rotate({r})", f)
    import random
    R = random.Random(4)
    bits = lambda cx, cy, w, h, n, s: "".join(ell(round(cx + R.uniform(-w, w), 1), round(cy + R.uniform(-h, h), 1), s, round(s * .72, 1), R.choice(("#C9956C", meat, "#A8734C")), meat_d, 1.2, R.randrange(180)) for _ in range(n))
    # 1
    p += [clip("fk1", 22, 100, 296, 226, fork(170, 190, 0)), "".join(ell(k, 168, 6.4, 5.2, meat, meat_d, 1.5) for k in (144.5, 166.5, 188.5)), arrow(86, 168, 134, 168, RED, 4), text(74, 150, "4 mm", 20, RED, bold=True)]
    # 2
    p += [ell(480, 270, 116, 26, "#FFFFFF", STEEL, 3), bits(480, 262, 62, 11, 70, 6), clip("fk2", 332, 100, 296, 226, fork(480, 178, 180)), arrow(566, 150, 566, 220, RED, 5)]
    # 3
    spoon = ell(0, 0, 52, 17, "#DDE5EC", NAVY, 3) + pathd("M50,-4 L150,-16 L150,-8 L51,5 Z", "#DDE5EC", NAVY, 2.5)
    p += [group("translate(760 164) translate(18 0) rotate(-24)", spoon), ell(752, 276, 92, 18, "#FFFFFF", STEEL, 3), bits(740, 254, 34, 15, 80, 6), curve([(722, 190), (718, 206), (724, 222)], RED, 4, f' marker-end="url(#a{RED[1:]})"')]
    p += [rect(20, 438, 920, 46, TINT, RED), text(480, 468, "Thin liquid around the food, or lumps you cannot squash? Do not serve it. Call the kitchen.", 19, RED, bold=True)]
    save("cns08/cns08_minced_moist.svg", 960, 500, "Checks for level 5, minced and moist food", "Three checks of minced and moist food. 1, small pieces: for adults no wider than 4 mm, about the gap between the prongs of a fork. 2, soft: the pieces squash easily under a fork with light pressure. 3, moist: the food holds together on a spoon, slides off when the spoon is tilted, and no thin liquid runs out. If there is thin liquid or a lump that does not squash, do not serve it.", p)

def enema_set():
    p = [title("A disposable set for a large-volume enema")]
    p += [line(150, 70, 310, 70, STEEL, 6), pathd("M230,70 V96", "none", STEEL, 5)]
    p += [pathd("M140,112 Q140,96 156,96 H304 Q320,96 320,112 V316 Q320,344 290,352 L246,364 H214 L170,352 Q140,344 140,316 Z", "#FFFFFF", NAVY, 4), pathd("M142,190 H318 V316 Q318,342 289,350 L246,362 H214 L171,350 Q142,342 142,316 Z", WATER, "none", 0), circ(230, 108, 7, "#FFFFFF", NAVY, 2.5)]
    for v, y in ((1000, 150), (750, 190), (500, 238), (250, 290)): p += [line(290, y, 318, y, NAVY, 2.5), text(284, y + 6, f"{v}", 16, NAVY, "end")]
    p += [text(180, 130, "mL", 16, NAVY, bold=True)]
    tube = "M230,364 V430 Q230,470 280,470 H500 Q552,470 552,420 V250 Q552,206 596,206 H676"
    p += [pathd(tube, "none", NAVY, 15), pathd(tube, "none", WATER, 10)]
    p += [rect(360, 450, 66, 40, "#FFFFFF", RED, 6, 4), rect(378, 440, 30, 60, RED, RED, 5)]
    p += [pathd("M676,196 H790 Q812,196 812,206 Q812,216 790,216 H676 Z", "#FFFFFF", NAVY, 3), ell(794, 206, 5, 3.5, NAVY), rect(664, 188, 18, 36, STEEL, NAVY, 4, 2.5)]
    p += [tag(370, 124, ["Bag with a scale in mL,", "used once and thrown out"], 320, 146), tag(360, 320, ["Warm solution:", "the amount ordered"], 310, 300), text(393, 530, "Clamp: closed until the tip is in place", 18, RED, bold=True), tag(610, 320, ["Tubing: run fluid through", "first, to clear the air"], 552, 330), text(742, 138, ["Tip: lubricate its", "whole length"], 18, NAVY, bold=True), line(742, 168, 742, 194)]
    p += [rect(620, 400, 320, 116, PALE), text(780, 430, "Height is pressure", 19, bold=True), text(780, 458, ["Start at hip level. Go no higher", "than 30 cm above the hip, unless", "a high enema is ordered."], 17)]
    save("cns10/cns10_enema_set.svg", 960, 562, "A disposable enema bag set", "A hanging plastic bag with a scale in millilitres and solution in it. Tubing runs from the bag, through a clamp, to a smooth tip. Labels: the bag is used once and thrown out; the clamp stays closed until the tip is in place; run fluid through the tubing first to clear the air; lubricate the whole length of the tip. Height is pressure: start at hip level, and go no higher than 30 cm above the hip unless a high enema is ordered.", p)

def panel():
    p = [title("Read the active ingredient, not the front of the box")]
    p += [rect(30, 66, 260, 330, "#E3EEF6", BLUE, 8, 3), rect(30, 66, 260, 62, BLUE, BLUE, 8), text(160, 106, "LAXATIVE ENEMA", 21, "#FFFFFF", bold=True), text(160, 160, "Ready to use", 18), pathd("M112,206 Q112,190 128,190 H176 Q200,190 208,212 L236,226 V238 L208,250 Q200,272 176,272 H128 Q112,272 112,256 Z", "#FFFFFF", NAVY, 3), text(160, 312, "Single dose", 18), text(160, 372, "Front of an example box", 16, GREY)]
    p += [arrow(304, 230, 352, 230, NAVY, 5), text(328, 212, "Turn it", 16, bold=True)]
    p += [rect(366, 66, 574, 330, "#FFFFFF", NAVY, 8, 3), text(390, 102, "Drug Facts", 24, NAVY, "start", True), line(386, 116, 920, 116, NAVY, 5)]
    p += [rect(380, 128, 546, 84, TINT, RED, 8, 4), text(392, 154, "Active ingredients", 19, NAVY, "start", True), text(912, 154, "Purpose", 19, NAVY, "end", True), text(392, 178, "Sodium phosphate, monobasic", 18, NAVY, "start"), text(392, 202, "Sodium phosphate, dibasic", 18, NAVY, "start"), text(912, 190, "Laxative", 18, NAVY, "end")]
    p += [line(386, 224, 920, 224, NAVY, 2), text(392, 250, "Warnings", 19, NAVY, "start", True)]
    for i, t in enumerate(("Kidney disease, heart problems or dehydration: do not use", "Children under 2 years: do not use", "More than one enema in 24 hours can be harmful", "No fluid out after 30 minutes: get medical help")): p += [circ(402, 272 + i * 28, 4, RED), text(416, 278 + i * 28, t, 17.5, NAVY, "start")]
    p += [text(912, 102, "Example only: real labels differ", 16, GREY, "end")]
    p += [rect(30, 412, 910, 52, RED, RED), text(485, 445, "“Phosphate” on this line? Check the kidneys, the heart and the last enema given.", 20, "#FFFFFF", bold=True)]
    save("cns10/cns10_phosphate_label.svg", 960, 482, "The active ingredient panel of a sodium phosphate enema", "The front of an example box says only laxative enema. The Drug Facts panel on the back lists the active ingredients: sodium phosphate, monobasic and dibasic. Its warnings: do not use with kidney disease, heart problems or dehydration, or in children under 2 years; more than one enema in 24 hours can be harmful; if no fluid is out after 30 minutes, get medical help. If the panel says phosphate, check the kidneys, the heart and the last enema given.", p)

def strip():
    p = [title("Hold the strip beside its own chart, and do not let them touch")]
    P = [("Glucose", ("#7FD0C8", "#8CBF6A", "#A79A3A", "#8A5A2B")), ("Ketones", ("#EBC7B0", "#D99AA0", "#B0527A", "#6E2350")), ("Blood", ("#E9B93A", "#B8B04A", "#6F9A56", "#2F5F4A")), ("Protein", ("#E6DF6A", "#C3D07A", "#93BF8A", "#5FA59A")), ("Nitrite", ("#FBF7F0", "#E08AA5")), ("Leukocytes", ("#F0E6C8", "#D8C6C0", "#A98BB0", "#6E4A86"))]
    pick = (0, 0, 1, 0, 1, 2)
    p += [rect(430, 60, 400, 26, "#FFFFFF", NAVY, 6, 3), rect(410, 84, 440, 372, "#FFFFFF", NAVY, 14, 4), text(566, 118, "Negative", 16, NAVY, bold=True), text(790, 118, "Most", 16, NAVY, bold=True), arrow(618, 112, 756, 112, NAVY, 3)]
    for i, (n, cs) in enumerate(P):
        y = 130 + i * 52
        p += [text(424, y + 26, n, 18, NAVY, "start", True)] + [rect(534 + j * 76, y, 62, 38, c, RED if j == pick[i] else "#8A97A6", 4, 5 if j == pick[i] else 1.5) for j, c in enumerate(cs)]
    p += [rect(330, 118, 44, 400, "#FFFFFF", NAVY, 4, 3)] + [rect(335, 130 + i * 52, 34, 38, cs[pick[i]], "#5C6B7A", 2, 1.5) for i, (n, cs) in enumerate(P)]
    # gloved hand: fingers behind, thumb in front
    p = p[:1] + [blob([([(386, 474), (330, 480), (280, 494)], 34), ([(384, 506), (330, 512), (280, 516)], 34), ([(280, 506), (190, 520), (60, 540)], 92)], GLOVE, GLOVE_D)] + p[1:]
    p += [blob([([(240, 486), (300, 468), (352, 476)], 36)], GLOVE, GLOVE_D), pathd("M236,470 Q262,470 268,476", "none", GLOVE, 6)]
    p += [tag(40, 440, ["Gloves"], 180, 500), tag(40, 170, ["Pads in line", "with the chart"], 330, 176), tag(40, 270, ["Strip just clear", "of the bottle"], 330, 300), text(640, 486, "Chart on the bottle the strip came from", 18, NAVY, bold=True)]
    p += [text(660, 520, ["Read each pad at its own time. Example colours:", "use only the chart for your own strips."], 17, GREY)]
    save("cns11/cns11_strip_chart.svg", 960, 566, "Comparing a urine strip with the chart on its bottle", "A gloved hand holds a urine test strip upright beside the chart on its own bottle, close but not touching. The six pads, glucose, ketones, blood, protein, nitrite and leukocytes, line up with the rows of the chart, and the matching block in each row is outlined. Read each pad at its own time. The colours are examples: use only the chart for your own strips.", p)

def cart():
    p = [title("Before you step away: top clear, screen locked, drawers locked")]
    p += [rect(250, 190, 400, 300, "#FFFFFF", NAVY, 12, 4), rect(232, 170, 436, 24, "#DDE5EC", NAVY, 8, 4)]
    for i in range(4): p += [rect(270, 210 + i * 66, 360, 56, PALE, NAVY, 6, 2.5), rect(400, 220 + i * 66, 100, 10, STEEL, NAVY, 5, 2)]
    for x in (290, 610): p += [circ(x, 510, 18, "#333333"), circ(x, 510, 7, STEEL)]
    p += [rect(520, 76, 128, 82, "#26364C", NAVY, 8, 3), rect(576, 158, 16, 14, STEEL, NAVY, 2, 2), rect(574, 112, 22, 18, "#FFFFFF", "#FFFFFF", 3), pathd("M578,112 V104 A7,7 0 0 1 592,104 V112", "none", "#FFFFFF", 4)]
    p += [pathd("M226,200 Q196,200 196,226 V270", "none", NAVY, 8), rect(654, 250, 46, 90, "#F4C430", AMBER, 6, 3)]
    p += [circ(596, 238, 15, RED, NAVY, 2.5), rect(593, 231, 6, 14, "#FFFFFF", "none", 2, 0)]
    p += [tag(40, 120, ["Top clear: no pills, no", "papers with names"], 330, 170, c=GREEN), tag(40, 290, ["Drawers closed"], 270, 300), tag(720, 110, ["Screen locked", "or logged out"], 648, 116), tag(740, 200, ["Lock pushed in"], 610, 236, c=RED), tag(740, 300, ["Sharps container,", "within reach"], 700, 300)]
    p += [tag(40, 400, ["Controlled substances:", "a second lock inside"], 270, 436)]
    p += [text(450, 560, "Locked every time, even for one minute.", 20, RED, bold=True)]
    save("cns12/cns12_cart_ready.svg", 960, 580, "A medication cart that is ready to be left", "A medication cart with a clear top, closed drawers, a lock that is pushed in and a screen that is locked. A sharps container hangs on the side. Controlled substances are behind a second lock inside. Lock the cart every time you step away, even for one minute.", p)

def patch_arm():
    f, e = SKINS["mid"]; p = [title("A patch on the upper arm: flat, sealed and in plain view")]
    arm = "M150,60 Q98,90 92,190 L96,360 Q98,430 118,520 L262,520 Q276,430 280,360 L288,220 Q290,200 300,190"
    p += [clip("arm", 20, 58, 420, 440, [pathd("M300,190 L300,520 H470 V40 H150 Q98,90 92,190 Q140,214 300,190 Z", TOP, TOP_D, 3), pathd("M92,186 L96,360 Q98,430 118,520 L262,520 Q276,430 280,360 L288,190 Z", f, e, 3.5), pathd("M150,50 Q80,90 78,232 Q180,262 302,232 L306,190 Q330,90 300,40 Z", TOP, TOP_D, 3.5)])]
    p += [rect(140, 286, 96, 82, "#F3E3C6", "#A98A58", 14, 3), rect(147, 293, 82, 68, "none", "#C9AE80", 10, 1.5)]
    p += [tag(470, 150, ["Flat, dry, healthy skin with little hair.", "Not where the last patch was."], 252, 268), tag(470, 250, ["Every edge sealed"], 237, 320), tag(470, 320, ["Nothing written on the patch"], 200, 345)]
    p += [rect(470, 364, 470, 122, "#EAF3EE", GREEN), text(490, 396, "Then", 19, GREEN, "start", True), text(490, 424, ["Press it flat with your palm (fentanyl: at least", "30 seconds). Chart the time, strength and site.", "Check on every shift that it is still there."], 18, NAVY, "start")]
    save("cns12/cns12_patch_arm.svg", 960, 514, "A medication patch on the upper arm", "A plain patch on the outer side of the upper arm, below a short sleeve. It lies flat on dry, healthy skin with little hair, away from the site of the last patch. Every edge is sealed and nothing is written on it. Press it flat with the palm, for at least 30 seconds for fentanyl. Chart the time, strength and site, and check on every shift that it is still there.", p)

def cylinder():
    p = [title("Ready for a trip: upright, held and full enough")]
    p += [line(60, 520, 500, 520, STEEL, 4)]
    # holder: frame and wheels
    p += [pathd("M330,500 V130 Q330,96 372,96 H392", "none", NAVY, 9), pathd("M160,500 H342", "none", NAVY, 10), circ(322, 500, 20, "#333333"), circ(322, 500, 8, STEEL), rect(168, 490, 20, 28, NAVY, NAVY, 4)]
    p += [pathd("M190,490 V220 Q190,176 226,170 H262 Q298,176 298,220 V490 Z", "#FFFFFF", NAVY, 4), text(244, 350, "OXYGEN", 21, bold=True), text(244, 376, "OXYGÈNE", 18, bold=True)]
    for y in (262, 430): p += [rect(184, y, 150, 18, "#DDE5EC", NAVY, 6, 3)]
    # post, regulator, gauge and flow dial
    p += [rect(226, 126, 36, 46, "#DDE5EC", NAVY, 4, 3), rect(176, 132, 96, 26, "#C6D0DA", NAVY, 6, 3), circ(150, 110, 40, "#FFFFFF", NAVY, 4), rect(268, 138, 34, 14, "#C6D0DA", NAVY, 3, 2.5), rect(234, 108, 20, 20, STEEL, NAVY, 3, 2.5)]
    p += [pathd("M120,126 A34,34 0 0 1 122,91", "none", RED, 7), pathd("M128,84 A34,34 0 0 1 180,126", "none", GREEN, 7), line(150, 110, 170, 90, NAVY, 3.5), circ(150, 110, 5, NAVY)]
    p += [tag(480, 110, ["Gauge: read it before every trip.", "Change the cylinder when it is low."], 190, 112, c=RED), tag(480, 190, ["Regulator: sets the flow in L/min"], 272, 148), tag(480, 258, ["Straps hold the cylinder upright"], 334, 271), tag(480, 326, ["Holder with wheels, or the rack", "on the bed or wheelchair"], 334, 400)]
    p += [rect(470, 376, 470, 130, PALE), text(490, 408, "How long will it last?", 19, NAVY, "start", True), text(490, 436, ["A small (E) cylinder at 500 psi holds about 140 L.", "At 4 L/min: 140 ÷ 4 = 35 minutes.", "Add time for delays."], 18, NAVY, "start")]
    p += [text(480, 552, "Never lay it loose on the floor, on the bed or across a client’s legs.", 19, RED, bold=True)]
    save("cns16/cns16_cylinder_ready.svg", 960, 570, "A portable oxygen cylinder ready for a trip", "A small oxygen cylinder stands upright in a wheeled holder, held by two straps. Its regulator has a pressure gauge with the needle in the green part. Read the gauge before every trip and change the cylinder when it is low. A small (E) cylinder at 500 psi holds about 140 litres, which is 35 minutes at 4 litres a minute. Never lay a cylinder loose on the floor, on the bed or across a client's legs.", p)

def aed_ready():
    p = [title("Five seconds, two checks: is the AED ready?")]
    p += [rect(60, 96, 400, 340, "#FFFFFF", NAVY, 30, 5), pathd("M180,96 V78 Q180,62 200,62 H320 Q340,62 340,78 V96", "none", NAVY, 10), text(260, 160, "AED", 38, NAVY, bold=True), text(260, 186, "DEA", 20, NAVY, bold=True)]
    p += [pathd("M260,262 C236,216 176,228 190,274 C200,304 240,320 260,344 C280,320 320,304 330,274 C344,228 284,216 260,262 Z", RED, RED), pathd("M268,246 L242,288 H260 L250,322 L282,274 H262 Z", "#FFFFFF", "#FFFFFF", 1)]
    p += [rect(330, 112, 106, 64, "#EAF3EE", GREEN, 10, 4), circ(358, 144, 15, GREEN), pathd("M350,144 L356,151 L367,137", "none", "#FFFFFF", 4), text(404, 150, "OK", 21, GREEN, bold=True)]
    p += [rect(110, 352, 300, 66, "#F5F0DC", AMBER, 8, 3), text(124, 380, "Adult pads, sealed", 18, NAVY, "start", True), text(124, 405, "Use by 2029-04", 18, NAVY, "start"), rect(119, 387, 140, 24, "none", RED, 12, 3)]
    p += [circ(540, 116, 17, RED), text(540, 123, "1", 20, "#FFFFFF", bold=True), text(570, 112, "Status light", 21, NAVY, "start", True), text(570, 138, ["It shows ready: a tick, a green light or", "“OK”. Learn the sign on your model."], 18, NAVY, "start"), line(438, 132, 520, 118, RED, 2)]
    p += [circ(540, 222, 17, RED), text(540, 229, "2", 20, "#FFFFFF", bold=True), text(570, 218, "Date on the pads", 21, NAVY, "start", True), text(570, 244, ["Sealed, and the date has not passed.", "Dried gel does not stick."], 18, NAVY, "start"), line(412, 384, 520, 232, RED, 2)]
    p += [text(570, 312, "Look too", 19, NAVY, "start", True), text(570, 338, ["Battery in date. Child pads there.", "Cabinet not locked."], 18, NAVY, "start")]
    p += [rect(510, 380, 430, 76, TINT, RED), text(725, 410, ["Warning light, or a date that has passed?", "Take it out of service, replace it, report it."], 19, RED, bold=True)]
    save("cns19/cns19_aed_ready.svg", 960, 478, "Two quick checks of an AED", "An AED in its case. Check 1, the status light: it shows ready, with a tick, a green light or OK. Check 2, the date on the pads: they are sealed and the example date, April 2029, has not passed. Look too at the battery date, the child pads and that the cabinet is not locked. If there is a warning light or a date has passed, take the AED out of service, replace it and report it.", p)

def hamper():
    p = [title("Open it with your foot, and drop it in")]
    p += [line(40, 452, 920, 452, STEEL, 4)]
    for x, n, fr, c, lid in ((110, "Soiled linen", "Linge souillé", BLUE, -1), (390, "Waste", "Déchets", "#4A5560", -1)):
        p += [pathd(f"M{x},190 V440 M{x+200},190 V440", "none", NAVY, 8), pathd(f"M{x+10},196 H{x+190} L{x+178},420 Q{x+100},440 {x+22},420 Z", "#DCE8F1" if c == BLUE else "#E7EAED", c, 4), rect(x - 6, 180, 212, 18, STEEL, NAVY, 6, 3)]
        p += [group(f"translate({x+204} 180) rotate(38)", rect(-196, -18, 196, 16, "#FFFFFF", NAVY, 6, 3)), text(x + 100, 306, n, 23, c, bold=True), text(x + 100, 334, fr, 18, c, bold=True)]
        p += [circ(x, 446, 9, "#333333"), circ(x + 200, 446, 9, "#333333"), rect(x + 60, 436, 80, 12, RED, RED, 5), arrow(x + 100, 392, x + 100, 430, RED, 5)]
    p += [text(700, 112, ["Lids open with the pedal,", "so clean hands stay clean"], 18.5, GREEN, "start", True), text(700, 216, ["Linen: roll it away from", "you, and do not shake it"], 18, NAVY, "start", True), tag(700, 310, ["Change the bag before", "it is full"], 576, 330), tag(700, 412, ["Foot pedal"], 530, 442, c=RED)]
    save("cns02/cns02_foot_pedals.svg", 960, 474, "Linen hamper and waste bin with foot pedals", "A soiled linen hamper and a waste bin, with labels in English and French. A foot pedal opens each lid, so nobody touches it. Roll linen away from you and do not shake it, and change the bag before it is full.", p)

def ph_chart():
    cs = (("4.0", "#F2B233"), ("4.5", "#E5BE3B"), ("5.0", "#CFC24A"), ("5.5", "#A9B74E"), ("6.0", "#7FA556"), ("6.5", "#4F8F66"), ("7.0", "#2F7A78"))
    p = [title("Read the strip against the chart on its own pack")]
    p += [rect(40, 70, 880, 190, "#FFFFFF", NAVY, 12, 4), text(480, 104, "pH strips for gastric fluid", 20, bold=True)]
    for i, (v, c) in enumerate(cs): p += [rect(70 + i * 118, 124, 106, 70, c, "#5C6B7A", 6, 2), text(123 + i * 118, 226, v, 22, bold=True)]
    p += [rect(60, 116, 480, 126, "none", GREEN, 10, 5)]
    p += [rect(400, 286, 54, 200, "#FFFFFF", NAVY, 4, 3), rect(405, 292, 44, 60, "#A9B74E", "#5C6B7A", 2, 2)]
    p += [text(200, 300, ["5.5 or lower", "fits with the stomach"], 20, GREEN, bold=True), text(200, 360, ["Some agencies use 5.0.", "Follow your own limit."], 18), tag(500, 320, ["The wet pad matches 5.5"], 454, 318)]
    p += [text(740, 356, ["Above the limit", "Do not use the tube yet"], 20, RED, bold=True), text(740, 412, ["Wait, try again if your policy", "allows, and ask for an X-ray."], 18)]
    p += [text(740, 476, "Example colours only", 16, GREY), text(200, 440, ["Steps of 0.5 make the", "line easier to see."], 18)]
    save("cns08/cns08_ph_chart.svg", 960, 500, "Reading a gastric pH strip", "A pH strip with one wet pad below a colour chart that runs from 4.0 to 7.0 in steps of 0.5. The pad matches 5.5. A pH of 5.5 or lower fits with the stomach; some agencies use 5.0. Above the limit, do not use the tube yet: wait, try again if policy allows, and ask for an X-ray. The colours are examples.", p)

def cbi_bag():
    p = [title("A large drainage bag for bladder irrigation")]
    pink, red = "#F2C9BE", "#C4614F"
    p += [line(120, 70, 400, 70, STEEL, 8), pathd("M170,70 V100 M350,70 V100", "none", STEEL, 6), pathd("M260,70 V104", "none", NAVY, 14), pathd("M260,66 V104", "none", pink, 9)]
    p += [rect(110, 100, 300, 372, "#FFFFFF", NAVY, 22, 4), pathd("M112,270 H408 V450 Q408,470 388,470 H132 Q112,470 112,450 Z", pink, "none", 0)]
    for v, y in ((5000, 136), (4000, 203), (3000, 270), (2000, 337), (1000, 404)): p += [line(364, y, 406, y, NAVY, 3), text(356, y + 6, str(v), 17, NAVY, "end")]
    p += [text(150, 136, "mL", 17, NAVY, bold=True), line(112, 220, 408, 220, RED, 4, "12 8")]
    p += [rect(244, 472, 32, 26, STEEL, NAVY, 4, 3), rect(226, 496, 68, 14, RED, RED, 5), pathd("M260,510 V530", "none", NAVY, 9)]
    p += [tag(480, 118, ["From the catheter"], 268, 90), tag(480, 196, ["Empty it before this line,", "three-quarters full"], 408, 220, c=RED), tag(480, 290, ["Write down the amount each time"], 408, 270), tag(480, 500, ["Outlet: closed again, and wiped"], 294, 503)]
    p += [rect(480, 330, 460, 124, PALE), text(500, 362, "It fills fast", 19, NAVY, "start", True), text(500, 390, ["At 1 L an hour, it passes the line in under 4 hours.", "The bag holds urine and irrigation fluid together:", "take away the fluid that ran in."], 18, NAVY, "start")]
    save("cns20/cns20_cbi_bag.svg", 960, 548, "A large drainage bag for continuous bladder irrigation", "A 5-litre drainage bag hangs from a rail, with a scale in millilitres. It holds 3000 mL of pink fluid. A dashed line marks three-quarters full: empty the bag before it gets there, and write down the amount each time. At 1 litre an hour, a 4-litre bag is full in 4 hours. The bag holds urine and irrigation fluid together, so take away the fluid that ran in.", p)

def vial(x, cap, body, level, lab):
    """A vial, x is its middle. cap and fluid colours; lab is the label."""
    o = [rect(x - 46, 84, 92, 24, cap, NAVY, 6, 3), rect(x - 50, 106, 100, 30, "#C6D0DA", NAVY, 4, 3), pathd(f"M{x-40},136 V158 Q{x-40},172 {x-72},184 Q{x-104},196 {x-104},226 V456 Q{x-104},476 {x-84},476 H{x+84} Q{x+104},476 {x+104},456 V226 Q{x+104},196 {x+72},184 Q{x+40},172 {x+40},158 V136 Z", "#F7FBFD", NAVY, 4)]
    return o + [pathd(f"M{x-102},{level} H{x+102} V455 Q{x+102},474 {x+83},474 H{x-83} Q{x-102},474 {x-102},455 Z", body, "none", 0), rect(x - 104, 236, 208, 190, "#FFFFFF", NAVY, 0, 3)] + lab

def insulin_vial():
    x = 220
    p = [title("An insulin vial: read the name, and the units in each mL")]
    p += vial(x, "#E58A2E", "#EAF4FA", 212, [rect(x - 104, 236, 208, 34, AMBER, AMBER, 0), text(x, 260, "INSULIN REGULAR", 18, "#FFFFFF", bold=True), text(x, 292, "Insulin régulière", 16), rect(x - 92, 304, 184, 36, TINT, RED, 6, 3), text(x, 329, "100 units/mL", 21, RED, bold=True), text(x, 362, "10 mL · multi-dose", 16), text(x, 386, "DIN 00000000", 15, GREY), text(x, 410, "EXP 2029-04  LOT A123", 15, GREY)])
    p += [tag(400, 104, ["Cap: shows that nobody has opened it.", "It comes off, and the stopper under it is scrubbed."], 266, 96), tag(400, 206, ["Name: many insulins look alike"], 324, 250), tag(400, 276, ["Concentration: 100 units in every mL.", "Other strengths exist, so read it every time."], 312, 322, c=RED), tag(400, 372, ["Expiry date"], 324, 404)]
    p += [rect(390, 400, 550, 92, "#EAF3EE", GREEN), text(410, 430, "Write on it when you open it", 19, GREEN, "start", True), text(410, 458, ["The client’s name and the date. Throw it out after 28 days, or", "when the maker says, whichever comes first."], 17.5, NAVY, "start")]
    save("cns13/cns13_insulin_vial.svg", 960, 512, "How to read the label on an insulin vial", "An example vial of regular insulin with a label in English and French and no brand. It reads 100 units per mL, 10 mL, multi-dose, with an expiry date. Labels: the cap shows that nobody has opened the vial; read the name, because many insulins look alike; read the concentration every time, because other strengths exist. When you open it, write the client's name and the date, and throw it out after 28 days or when the maker says, whichever comes first.", p)

def powder():
    x = 220
    p = [title("A powder vial: the label says how to mix it")]
    p += vial(x, "#7FB08E", "#FFFFFF", 470, [pathd(f"M{x-101},444 Q{x-50},430 {x},440 Q{x+50},450 {x+101},436 V455 Q{x+101},473 {x+83},473 H{x-83} Q{x-101},473 {x-101},455 Z", "#F1E7C4", "#CDBE8C", 2), rect(x - 104, 236, 208, 34, NAVY, NAVY, 0), text(x, 260, "CEFTRIAXONE", 19, "#FFFFFF", bold=True), text(x, 292, "for injection, USP", 16), text(x, 326, "1 g per vial", 22, RED, bold=True), text(x, 354, "IM or IV use · Voie IM ou IV", 15), text(x, 382, "DIN 00000000", 15, GREY), text(x, 408, "EXP 2029-04  LOT B456", 15, GREY)])
    p += [text(400, 104, "The same 1 g vial, mixed three ways", 20, NAVY, "start", True)]
    p += [rect(400, 120, 540, 40, NAVY, NAVY, 6)] + [text(tx, 146, t, 18, "#FFFFFF", "start", True) for tx, t in ((416, "Route"), (600, "Add"), (740, "You get"))]
    for i, row in enumerate((("IM, regular volume", "3.3 mL", "250 mg/mL"), ("IM, low volume", "2.2 mL", "350 mg/mL"), ("IV", "9.6 mL", "100 mg/mL"))):
        y = 160 + i * 44
        p += [rect(400, y, 540, 44, "#FFFFFF" if i % 2 else PALE, "#C9D3DF", 0, 1.5), text(416, y + 28, row[0], 18, NAVY, "start"), text(600, y + 28, row[1], 18, NAVY, "start", True), text(740, y + 28, row[2], 18, RED, "start", True)]
    p += [tag(400, 340, ["Amount of drug in the whole vial"], 290, 320), tag(400, 390, ["Dry powder: it needs a diluent"], 300, 452)]
    p += [rect(390, 420, 550, 72, "#EAF3EE", GREEN), text(410, 450, ["After mixing, write on it: the concentration you made,", "the date and time, the time to discard it, and your initials."], 17.5, NAVY, "start", True)]
    save("cns13/cns13_powder_label.svg", 960, 512, "The label on a vial of powder", "An example vial of dry ceftriaxone powder with no brand. The label says 1 g per vial, for intramuscular or intravenous use. A table beside it shows the same vial mixed three ways: 3.3 mL makes 250 mg/mL and 2.2 mL makes 350 mg/mL for intramuscular use, and 9.6 mL makes 100 mg/mL for intravenous use. After mixing, write the concentration, the date and time, and your initials on it.", p)

def syringes():
    p = [title("Three syringes, three scales: read the barrel before you draw up")]
    def syr(y, h, L, col, plunger):
        x0 = 250
        return [rect(x0 - 108 if plunger else x0 - 60, y - 5, 112, 10, "#DDE5EC", NAVY, 2, 2.5), rect(x0 - 116, y - h * .45, 12, h * .9, "#DDE5EC", NAVY, 3, 2.5), rect(x0 - 8, y - h * .8, 10, h * 1.6, "#DDE5EC", NAVY, 3, 2.5), rect(x0, y - h / 2, L, h, "#FFFFFF", NAVY, 4, 3), rect(x0 + 2, y - h / 2 + 3, 14, h - 6, "#444444", "#444444", 2), rect(x0 + L, y - 8, 22, 16, col, NAVY, 3, 2), line(x0 + L + 22, y, x0 + L + 90, y, STEEL, 3)]
    def ticks(y, h, L, n, every, labels, half=0):
        o = []
        for i in range(n + 1):
            x = 250 + L - 10 - i * (L - 56) / n
            o.append(line(x, y - h / 2 + 2, x, y - h / 2 + (h * .5 if i % every == 0 else h * .38 if half and i % half == 0 else h * .28), NAVY, 1.8 if i % every == 0 else 1.1))
        for i, t in labels: o.append(text(250 + L - 10 - i * (L - 56) / n, y + h / 2 - 5, t, 16, NAVY, bold=True))
        return o
    p += syr(116, 46, 470, "#E58A2E", 1) + ticks(116, 46, 470, 50, 5, [(i, str(i * 2)) for i in range(5, 51, 5)])
    p += syr(256, 46, 470, STEEL, 1) + ticks(256, 46, 470, 100, 10, [(i, f"{i/100:.1f}") for i in range(10, 101, 10)], 5)
    p += syr(396, 62, 400, STEEL, 1) + ticks(396, 62, 400, 30, 5, [(i, t) for i, t in ((5, "½"), (10, "1"), (15, "1½"), (20, "2"), (25, "2½"), (30, "3"))])
    for y, h, c, t in ((70, "Insulin syringe: units", RED, "Insulin only. Each line here is 2 units."), (210, "1 mL (tuberculin) syringe: mL", NAVY, "Small doses, not insulin. Each line is 0.01 mL."), (340, "3 mL syringe: mL", NAVY, "Most other injections. Each line is 0.1 mL.")):
        p += [text(250, y + 6, h, 20, c, "start", True), text(250 + len(h) * 10.6 + 16, y + 6, t, 17, NAVY, "start")]
    p += [text(60, 124, ["100", "units"], 20, RED, bold=True), text(60, 264, ["1", "mL"], 20, NAVY, bold=True), text(60, 404, ["3", "mL"], 20, NAVY, bold=True)]
    p += [rect(20, 452, 920, 44, TINT, RED), text(480, 481, "Units are not millilitres. Insulin in the wrong syringe can mean ten times the dose.", 19.5, RED, bold=True)]
    save("cns13/cns13_three_syringes.svg", 960, 512, "Insulin, 1 mL and 3 mL syringes compared", "Three syringes side by side. The insulin syringe is marked in units, from 10 to 100, and each line is 2 units: use it for insulin only. The 1 mL or tuberculin syringe is marked from 0.1 to 1.0 mL, and each line is 0.01 mL. The 3 mL syringe is marked from one half to 3 mL, and each line is 0.1 mL. Units are not millilitres: insulin in the wrong syringe can mean ten times the dose.", p)

if __name__ == "__main__":
    for d in (sink, minced, enema_set, panel, strip, cart, patch_arm, cylinder, aed_ready, hamper, ph_chart, cbi_bag, insulin_vial, powder, syringes): d()
