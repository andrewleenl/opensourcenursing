"""Drawings of equipment in use, for figures where no open photograph was clear enough.

    python drawings/practice.py
"""
from svgkit import *
from people import blob, line, circ, ell, pathd, curve, shape, group, title, clip, hand, client_above, staff_side, SKINS, SCRUB, SCRUB_D, TOP, TOP_D, PANTS, SHEET, WOOD, STEEL, HAIR
from equipment import tag, BLUE, BLUE_D, GLOVE, GLOVE_D, LIGHT, WATER, AMBER
PLASTIC = "#DDE5EC"

def pump():
    p = [title("One or two full pumps, into a dry palm")]
    p += [rect(330, 70, 150, 190, "#FFFFFF", NAVY, 14, 4), rect(350, 88, 110, 84, "#E3EEF6", BLUE, 8, 2.5), text(405, 122, "Hand rub", 18, BLUE, bold=True), text(405, 148, "Antiseptique", 16, BLUE), rect(370, 190, 70, 46, PLASTIC, NAVY, 8, 3), pathd("M394,260 H416 L412,278 H398 Z", STEEL, NAVY, 2.5)]
    p += [pathd("M405,290 C396,308 396,322 405,322 C414,322 414,308 405,290 Z", "#A8D3EC", BLUE, 2)]
    p += [group("translate(468 408) rotate(84) scale(1.25)", hand("mid", 1, wrist=230)), ell(406, 396, 30, 14, "#A8D3EC", BLUE, 2)]
    p += [tag(560, 130, ["Dispenser where care is given:", "in reach of the bed"], 480, 130), tag(620, 260, ["Wet hands thin it: start dry"], 540, 352), tag(660, 340, ["Enough to stay wet for at", "least 15 seconds of rubbing"], 436, 396, c=RED)]
    p += [text(40, 180, ["Rings and bracelets off.", "Sleeves above the wrist."], 18, NAVY, "start", True)]
    save("cns02/cns02_dry_palm.svg", 960, 500, "Taking hand rub from a dispenser", "A hand with the palm up under a wall dispenser of hand rub. A drop falls into the dry palm. One or two full pumps are enough to keep the hands wet for at least 15 seconds of rubbing. Rings and bracelets are off, and the sleeve is above the wrist.", p)

def puree():
    o, od = "#E79B4C", "#B56A22"
    p = [title("Level 4, pureed: three quick checks")]
    for i, (h, t) in enumerate((("1. Smooth", ["No lumps, skin, seeds", "or fibres. No chewing", "needed"]), ("2. Holds its shape", ["A fork leaves a clear", "pattern on the top"]), ("3. Not sticky, not runny", ["Slides off a tilted spoon", "with little left behind, and", "no thin liquid runs out"]))):
        x = 20 + i * 310
        p += [rect(x, 58, 300, 366, "#FFFFFF"), text(x + 150, 90, h, 21, bold=True), text(x + 150, 350, t, 18), ell(x + 150, 276, 116, 24, "#FFFFFF", STEEL, 3)]
    mound = lambda x, w=1: pathd(f"M{x-72*w},272 Q{x-70*w},214 {x-20*w},206 Q{x+40*w},196 {x+66*w},236 Q{x+78*w},262 {x+72*w},272 Q{x},288 {x-72*w},272 Z", o, od, 3)
    p += [mound(170), curve([(140, 226), (170, 216), (200, 222)], "#F7C893", 5), mound(480)] + [line(446 + k * 14, 214, 438 + k * 14, 250, od, 4) for k in range(5)]
    f = "".join(rect(k, -70, 8, 74, PLASTIC, NAVY, 4, 2) for k in (-40, -18, 4, 26)) + pathd("M-41,2 H35 Q34,40 8,48 V150 H-14 V48 Q-40,40 -41,2 Z", PLASTIC, NAVY, 2)
    p += [clip("pf", 332, 100, 296, 226, group("translate(540 176) rotate(212) scale(.9)", f))]
    p += [group("translate(806 166) rotate(-24)", ell(0, 0, 52, 17, PLASTIC, NAVY, 3) + pathd("M50,-4 L122,-13 L122,-5 L51,5 Z", PLASTIC, NAVY, 2.5)), group("translate(0 92) scale(1 .66)", mound(752, .62)), curve([(750, 186), (744, 202), (746, 222)], RED, 4, f' marker-end="url(#a{RED[1:]})"')]
    p += [rect(20, 438, 920, 46, TINT, RED), text(480, 468, "Lumps, or liquid that separates? Do not serve it. Call the kitchen.", 19, RED, bold=True)]
    save("cns08/cns08_pureed.svg", 960, 500, "Checks for level 4, pureed food", "Three checks of pureed food. 1, smooth: no lumps, skin, seeds or fibres, and no chewing needed. 2, it holds its shape: a fork leaves a clear pattern on the top. 3, not sticky and not runny: it slides off a tilted spoon with little left behind, and no thin liquid runs out. If there are lumps, or liquid that separates, do not serve it.", p)

def call_pad():
    f, e = SKINS["light"]
    p = [title("A soft-touch call pad: put it where the client can move")]
    p += [rect(20, 58, 440, 330, "#FFFFFF"), text(240, 90, "Under the hand", 20, bold=True), rect(500, 58, 440, 330, "#FFFFFF"), text(720, 90, "Beside the cheek", 20, bold=True)]
    pad = lambda x, y: circ(x, y, 58, "#FFFFFF", NAVY, 4) + circ(x, y, 44, RED, "#FFFFFF", 3)
    nurse = lambda x, y: rect(x - 5, y - 17, 10, 34, "#FFFFFF", "none", 2, 0) + rect(x - 17, y - 5, 34, 10, "#FFFFFF", "none", 2, 0)
    p += [clip("c1", 24, 104, 432, 280, [rect(0, 180, 480, 230, SHEET, "#B9B09C", 0), pathd("M300,262 Q350,330 470,330", "none", NAVY, 5), pad(250, 260), group("translate(196 286) rotate(64) scale(1.15)", hand("light", -1, nails=True, wrist=230)), arrow(330, 150, 290, 206, GREEN, 5)]), text(352, 140, "Light pressure", 18, GREEN, bold=True)]
    p += [clip("c2", 504, 104, 432, 280, [rect(500, 320, 460, 90, SHEET, "#B9B09C", 0), rect(524, 150, 300, 210, "#FFFFFF", STEEL, 50, 3), pathd("M790,360 Q880,352 950,366", "none", TOP, 60), group("translate(650 250)", ell(0, 0, 66, 78, f, e, 3) + pathd("M-62,-26 A66,78 0 0 1 62,-26 Q30,-60 -62,-26 Z", "#8C8C8C", "#6A6A6A", 2) + circ(-22, -4, 4, HAIR) + circ(22, -4, 4, HAIR) + curve([(-2, 2), (-5, 18), (4, 20)], e, 2.5) + curve([(-16, 40), (0, 46), (16, 40)], "#8C3B32", 3.5)), pathd("M800,268 Q860,300 950,290", "none", NAVY, 5), pad(770, 252), nurse(770, 252), arrow(660, 152, 700, 180, GREEN, 5)]), text(640, 134, "Turn the head to press", 18, GREEN, bold=True)]
    p += [text(480, 424, "For a client who cannot press a button: a hand, an elbow or a cheek will do.", 19, bold=True), text(480, 454, "Watch the client use it before you leave.", 19, RED, bold=True)]
    save("cns01/cns01_soft_touch.svg", 960, 474, "Where to put a soft-touch call pad", "Two places for a round, soft call pad. Under the hand on the bed, where light pressure is enough. On the pillow beside the cheek, where the client turns the head to press it. It is for a client who cannot press a button. Watch the client use it before you leave.", p)

def ear_clip():
    f, e = SKINS["dark"]
    p = [title("An ear sensor goes on the fleshy lobe")]
    p += [clip("ec", 20, 56, 440, 400, [pathd("M20,40 H470 V470 H330 Q320,420 330,380 Q210,440 20,440 Z", f, "none", 0), pathd("M20,40 H470 V150 Q380,110 300,170 Q200,130 20,120 Z", HAIR, HAIR, 1)])]
    p += [pathd("M236,330 Q196,240 226,170 Q262,104 330,124 Q392,146 372,226 Q360,272 326,300 Q312,322 310,350 Q300,390 264,384 Q236,376 236,330 Z", "#9C6646", e, 4), pathd("M250,300 Q232,236 252,188 Q284,142 328,160 Q356,180 338,224 Q322,256 296,270 Q276,282 284,312", "none", e, 4)]
    p += [rect(222, 336, 56, 40, "#FFFFFF", NAVY, 8, 4), pathd("M222,346 H196 Q186,346 186,356 Q186,366 196,366 H222", "none", NAVY, 5), circ(250, 356, 8, RED), pathd("M196,366 Q150,420 170,470", "none", NAVY, 6)]
    p += [tag(500, 110, ["Not on the stiff upper part of the ear"], 352, 180), tag(500, 250, ["Clip with the light on one side", "and the detector on the other"], 278, 350, c=RED), tag(500, 350, ["Warm the lobe first, and take", "off earrings"], 296, 376)]
    p += [rect(490, 396, 450, 60, TINT, RED), text(715, 422, ["A finger sensor does not fit an ear. Use only", "a sensor that is made for the site."], 17.5, RED, bold=True)]
    save("cns05/cns05_ear_sensor.svg", 960, 474, "Where an ear sensor goes", "Side of a head with a pulse oximeter clip on the fleshy earlobe, and not on the stiff upper part of the ear. The clip has the light on one side of the lobe and the detector on the other. Warm the lobe first and take off earrings. A finger sensor does not fit an ear: use only a sensor that is made for the site.", p)

def crusher():
    p = [title("One tablet, one pouch, one client")]
    for i, h in enumerate(("1. Check", "2. Crush in a pouch", "3. Empty it all")): p += [rect(20 + i * 310, 58, 300, 350, "#FFFFFF"), text(170 + i * 310, 90, h, 20, bold=True)]
    tab = lambda x, y, c="#FFFFFF": ell(x, y, 26, 15, c, NAVY, 3) + line(x, y - 14, x, y + 14, STEEL, 2)
    p += [tab(170, 130), text(170, 174, "Can this one be crushed?", 18, NAVY, bold=True), rect(60, 204, 220, 38, TINT, RED, 8), text(170, 229, "ER  XR  SR  CR  LA", 18, RED, bold=True), rect(60, 250, 220, 38, TINT, RED, 8), text(170, 275, "Coated tablets", 18, RED, bold=True), text(170, 322, "Never crush these", 19, RED, bold=True), text(170, 354, ["Not sure? Ask the", "pharmacist first."], 18)]
    # lever crusher
    p += [rect(360, 296, 240, 22, PLASTIC, NAVY, 6, 3.5), rect(560, 190, 24, 108, PLASTIC, NAVY, 4, 3.5), group("translate(572 196) rotate(-18)", rect(-226, -11, 240, 22, BLUE, BLUE_D, 10, 3)), circ(572, 196, 8, "#FFFFFF", NAVY, 3), rect(428, 236, 34, 34, STEEL, NAVY, 4, 3), line(445, 238, 452, 232, NAVY, 8), rect(400, 274, 92, 22, "#FFFFFF", BLUE, 3, 2.5), ell(445, 286, 22, 5, "#F1E7C4", AMBER, 1.5), arrow(356, 160, 356, 216, RED, 5)]
    p += [text(480, 350, ["A fine powder, with the", "tablet sealed in the pouch"], 18)]
    p += [pathd("M724,140 L802,160 L784,226 L706,206 Z", "#FFFFFF", BLUE, 3), pathd("M786,222 L792,240 M776,222 L784,246 M766,218 L776,240", "none", "#D9C98B", 5), pathd("M744,256 H836 L826,316 H754 Z", "#FFFFFF", NAVY, 3.5), pathd("M749,286 H831 L826,315 H754 Z", "#F1E7C4", "none", 0), text(790, 350, ["Tap the pouch, then throw it", "away. Label the cup."], 18)]
    p += [rect(20, 422, 920, 46, TINT, RED), text(480, 452, "Powder left in a shared crusher goes into the next client’s dose. Clean it every time.", 19, RED, bold=True)]
    save("cns08/cns08_crush_pouch.svg", 960, 484, "Crushing a tablet in its own pouch", "Three steps. 1, check that the tablet can be crushed: never crush extended-release tablets, with names that end in ER, XR, SR, CR or LA, or coated tablets, and ask the pharmacist if you are not sure. 2, crush the tablet to a fine powder inside its own pouch in a lever crusher. 3, empty the pouch into a labelled cup and throw the pouch away. Powder left in a shared crusher goes into the next client's dose, so clean it every time.", p)

def neb_mask():
    f, e = SKINS["mid"]
    p = [title("Nebulizer with a mask: upright, snug and misting")]
    # pillow and raised bed head
    p += [group("translate(300 320) rotate(-72)", rect(-190, -2, 420, 46, SHEET, "#B9B09C", 14, 3))]
    p += [pathd("M60,520 Q70,380 130,342 Q170,322 200,330 Q262,350 276,520 Z", TOP, TOP_D, 4), blob([([(186, 330), (190, 290)], 56)], f, e)]
    p += [pathd("M132,190 Q128,150 160,128 Q204,102 244,134 Q274,164 266,220 Q258,270 224,292 Q190,310 160,304 Q142,298 142,276 L138,262 Q128,258 134,246 L120,232 Q114,226 122,214 Z", f, e, 4)]
    p += [pathd("M132,186 Q124,138 166,118 Q220,96 256,138 Q282,172 262,232 Q248,224 250,200 Q226,170 186,164 Q150,160 132,186 Z", HAIR, HAIR, 1), ell(224, 214, 13, 20, f, e, 3), circ(156, 200, 4.5, HAIR), curve([(146, 186), (156, 182), (168, 186)], HAIR, 4)]
    p += [pathd("M140,196 L88,228 Q80,256 100,282 L148,296 Q166,250 140,196 Z", "#CFE6F3", BLUE, 4).replace('fill="#CFE6F3"', 'fill="#CFE6F3" fill-opacity="0.75"'), pathd("M150,240 Q200,236 258,206", "none", GREEN, 5)]
    p += [rect(76, 282, 34, 22, PLASTIC, NAVY, 4, 3), rect(66, 300, 54, 60, "#FFFFFF", NAVY, 10, 3.5), rect(70, 334, 46, 23, "#A8D3EC", "none", 6, 0), pathd("M93,360 V420 Q93,470 150,486 H340 Q380,486 380,450 V420", "none", NAVY, 7), pathd("M93,360 V420 Q93,470 150,486 H340 Q380,486 380,450 V420", "none", "#FFFFFF", 3)]
    p += [rect(326, 340, 120, 82, PLASTIC, NAVY, 10, 4), circ(356, 372, 9, GREEN, NAVY, 2), text(400, 378, "Air", 18, bold=True)]
    p += [circ(62 + k * 9, 214 - (k % 2) * 12, 3, "#7FB7DA") for k in range(3)]
    p += [tag(500, 110, ["Mask snug on the nose and cheeks:", "it keeps the mist out of the eyes"], 140, 212, c=RED), tag(500, 200, ["Strap behind the head"], 240, 218), tag(500, 270, ["Cup upright, or the mist stops"], 120, 322), tag(500, 340, ["Clean air or oxygen, as ordered"], 446, 372)]
    p += [rect(490, 372, 450, 112, PALE), text(510, 402, "Use a mask when", 19, NAVY, "start", True), text(510, 430, ["the client cannot hold a mouthpiece or", "keep the lips closed around it. Sit the client", "upright. Slow, normal breaths."], 17.5, NAVY, "start")]
    save("cns12/cns12_neb_with_mask.svg", 960, 512, "Giving a nebulizer with a mask", "A client sits upright and wears a clear nebulizer mask that fits snugly on the nose and cheeks, with a strap behind the head. The medication cup hangs upright below the mask, and tubing runs to an air source. Use a mask when the client cannot hold a mouthpiece or keep the lips closed around it. Breathe slowly and normally.", p)

def stoma_side():
    skin, fat, mus, red, red_d = "#EBC3A0", "#F6DC8C", "#C4705C", "#CF4A45", "#8F2A28"
    p = [title("Why an ileostomy has a spout")]
    for i, (h, c) in enumerate((("With a spout", GREEN), ("Flat with the skin", RED))):
        x = 20 + i * 470; m = x + 190
        p += [rect(x, 58, 450, 356, "#FFFFFF", c, 12, 3), text(x + 225, 90, h, 21, c, bold=True)]
        up = 70 if i == 0 else 8
        p += [rect(x + 3, 230, 444, 26, skin, "none", 0, 0), rect(x + 3, 256, 444, 44, fat, "none", 0, 0), rect(x + 3, 300, 444, 26, mus, "none", 0, 0), line(x + 3, 230, x + 447, 230, "#9C6A48", 3)]
        p += [pathd(f"M{m-36},360 V{236-up} Q{m-36},{218-up} {m-16},{218-up} H{m+16} Q{m+36},{218-up} {m+36},{236-up} V360 Z", red, red_d, 3.5), pathd(f"M{m-10},360 V{218-up} H{m+10} V360 Z", "#7A2220", "none", 0)]
        # pouch barrier and pouch
        p += [rect(m - 150, 216, 104, 14, "#E9D9B8", AMBER, 4, 2.5), rect(m + 46, 216, 104, 14, "#E9D9B8", AMBER, 4, 2.5), pathd(f"M{m-150},214 Q{m-140},106 {m},104 Q{m+140},106 {m+150},214", "none", BLUE, 3.5)]
        if i == 0: p += [curve([(m + 4, 146), (m + 40, 134), (m + 84, 150), (m + 100, 182)], "#8A7A2A", 5, ' marker-end="url(#a444444)"'), tag(x + 320, 130, ["Pouch"], m + 118, 146, size=17), tag(x + 350, 200, ["Barrier"], m + 130, 222, size=17), text(m, 388, "Liquid stool falls into the pouch", 18.5, GREEN, bold=True)]
        else: p += [pathd(f"M{m+8},210 Q{m+30},202 {m+40},222 H{m+96} V232 H{m+36}", "#A8932F", "#7A6A1E", 2), arrow(m + 52, 176, m + 62, 214, RED, 5), text(x + 225, 388, "Stool gets under the barrier and burns the skin", 18.5, RED, bold=True)]
        p += [text(x + 372, 249, "Skin", 16, NAVY, "start", True), text(x + 372, 284, "Fat", 16, NAVY, "start", True), text(x + 372, 319, "Muscle", 16, "#FFFFFF", "start", True)]
    p += [text(480, 446, "Chart how far it stands out. Report a stoma that sinks, or one that grows much longer.", 19, bold=True)]
    save("cns10/cns10_spout.svg", 960, 464, "Why an ileostomy has a spout", "Two cut-away side views of a stoma under its pouch. With a spout, the bowel stands out above the skin and liquid stool falls into the pouch. When the stoma is flat with the skin, stool gets under the barrier and burns the skin. Chart how far the stoma stands out, and report one that sinks or grows much longer.", p)

def pca():
    p = [title("A PCA pump: what to check, and who may press")]
    p += [rect(60, 40 + 30, 14, 420, STEEL, NAVY, 3, 2.5), rect(90, 84, 250, 320, "#FFFFFF", NAVY, 16, 5), rect(112, 106, 206, 92, "#26364C", NAVY, 8, 3), text(215, 140, "Running", 19, "#BFE6CF", bold=True), text(215, 170, "Dose · lockout · limit", 17, "#FFFFFF")]
    p += [rect(112, 214, 206, 124, "#F8F2DF", AMBER, 8, 3), text(215, 240, "Drug name", 18, NAVY, bold=True), text(215, 264, "Strength in mg/mL", 17), text(215, 288, "IV route", 17), rect(130, 300, 170, 28, "#FFFFFF", STEEL, 6, 2), rect(134, 304, 96, 20, "#BFDCEE", "none", 3, 0)]
    p += [circ(215, 370, 15, AMBER, NAVY, 3), rect(212, 362, 6, 16, NAVY, "none", 2, 0), rect(74, 230, 18, 40, STEEL, NAVY, 3, 2)]
    p += [pathd("M340,360 Q420,370 430,430", "none", NAVY, 5), blob([([(430, 436), (430, 470)], 34)], PLASTIC, NAVY), circ(430, 430, 13, GREEN, NAVY, 3)]
    p += [tag(400, 116, ["Settings match the order:", "two nurses check, if policy says"], 318, 140), tag(400, 222, ["Label: drug, strength and route", "match the order"], 318, 250, c=RED), tag(400, 320, ["Locked: the key stays with staff"], 230, 368), tag(500, 440, ["Button: only the client presses it.", "Not family, not visitors, not you."], 444, 432, c=GREEN)]
    p += [text(480, 520, "A client who is too sleepy stops pressing. That is the safeguard.", 18, NAVY, bold=True)]
    save("cns07/cns07_pca_parts.svg", 960, 530, "The parts of a PCA pump to check", "A patient-controlled analgesia pump on a pole. Check that the settings on the screen match the order, and that the drug, strength and route on the label match the order. The pump is locked, and the key stays with staff. Only the client presses the button: not family, not visitors and not the nurse. A client who is too sleepy stops pressing, and that is the safeguard.", p)

def chair(x, g, k=1.0, person=True):
    """A wheelchair facing right, g is the floor."""
    o = []
    X = lambda a: x + a * k
    Y = lambda b: g - b * k
    if person:
        f, e = SKINS["dark"]
        o += [blob([([(X(-8), Y(100)), (X(70), Y(98)), (X(84), Y(34))], 30 * k)], PANTS, "#26364C"), blob([([(X(80), Y(24)), (X(104), Y(22))], 16 * k)], "#333333", "#333333", 0), blob([([(X(-12), Y(108)), (X(-8), Y(190))], 48 * k)], TOP, TOP_D), blob([([(X(-6), Y(212)), (X(-4), Y(226))], 20 * k)], f, e), circ(X(2), Y(250), 27 * k, f, e, 2.5), pathd(f"M{X(14)},{Y(274)} A{27*k},{27*k} 0 0 0 {X(-18)},{Y(232)} Q{X(-10)},{Y(262)} {X(14)},{Y(274)} Z", HAIR, HAIR, 1), circ(X(16), Y(252), 3, HAIR), blob([([(X(-4), Y(186)), (X(14), Y(140)), (X(50), Y(128))], 16 * k)], f, e), blob([([(X(-4), Y(186)), (X(4), Y(162))], 24 * k)], TOP, TOP_D)]
    o += [line(X(-40), Y(190), X(-36), Y(86), NAVY, 6), line(X(-40), Y(190), X(-62), Y(192), NAVY, 7), line(X(-36), Y(86), X(62), Y(86), NAVY, 8), line(X(-30), Y(122), X(52), Y(122), NAVY, 5), line(X(62), Y(86), X(84), Y(18), NAVY, 5), line(X(80), Y(16), X(112), Y(16), NAVY, 6), circ(X(-14), Y(50), 50 * k, "none", "#333333", 6), circ(X(-14), Y(50), 7, NAVY), circ(X(64), Y(16), 16 * k, "none", "#333333", 5)]
    return o

def scale():
    p = [title("Weigh both, weigh the chair, then subtract")]
    for i, (h, w) in enumerate((("1. Client and chair", "86.4 kg"), ("2. Empty chair", "18.2 kg"))):
        x = 20 + i * 330
        p += [rect(x, 58, 318, 392, "#FFFFFF"), text(x + 159, 90, h, 20, bold=True), pathd(f"M{x+16},430 L{x+50},406 H{x+262} L{x+300},430 Z", PLASTIC, NAVY, 3)]
        p += chair(x + 136, 404, 1.0, i == 0)
        p += [line(x + 278, 412, x + 278, 190, NAVY, 5), rect(x + 222, 136, 92, 56, "#26364C", NAVY, 8, 3), text(x + 268, 171, w, 18, "#BFE6CF", bold=True)]
    p += [rect(680, 58, 260, 392, "#EAF3EE", GREEN), text(810, 90, "3. Subtract", 20, GREEN, bold=True), text(900, 150, "86.4", 28, NAVY, "end", True), text(900, 190, "− 18.2", 28, NAVY, "end", True), line(760, 206, 906, 206, NAVY, 4), text(900, 246, "68.2 kg", 28, GREEN, "end", True), text(810, 300, ["Same chair both times:", "cushion, footrests and", "bags the same.", "Brakes on, feet on the", "footrests, nobody", "touching the rails."], 18)]
    p += [text(480, 482, "Set the scale to zero before each reading. Chart the weight in kg, and the type of scale.", 18.5, bold=True)]
    save("cns05/cns05_wheelchair_scale.svg", 960, 500, "Using a wheelchair scale", "Three steps on a flat scale with a ramp at each end. 1, the client in the wheelchair weighs 86.4 kg. 2, the empty wheelchair weighs 18.2 kg. 3, subtract: 86.4 minus 18.2 is 68.2 kg. Keep the cushion, footrests and bags the same both times. Put the brakes on, with nobody touching the rails. Set the scale to zero before each reading, and chart the weight in kg and the type of scale.", p)

def ceiling():
    f, e = SKINS["light"]
    p = [title("A ceiling lift: the track carries the weight")]
    p += [rect(20, 62, 920, 20, PLASTIC, NAVY, 4, 3), rect(300, 80, 120, 46, "#FFFFFF", NAVY, 10, 4), circ(326, 84, 8, "#333333"), circ(394, 84, 8, "#333333"), circ(402, 106, 7, RED), line(360, 126, 360, 190, NAVY, 5), pathd("M280,214 Q280,192 300,192 H420 Q440,192 440,214", "none", NAVY, 9)]
    p += [pathd("M418,120 Q480,180 470,250", "none", NAVY, 4), rect(456, 250, 30, 62, "#FFFFFF", NAVY, 6, 3), circ(471, 268, 5, GREEN), circ(471, 284, 5, NAVY)]
    # sitting client in a sling
    p += [line(282, 216, 262, 330, BLUE_D, 5), line(438, 216, 440, 352, BLUE_D, 5), line(282, 216, 300, 300, BLUE_D, 4)]
    p += [blob([([(300, 382), (392, 366), (410, 446)], 38)], PANTS, "#26364C"), blob([([(408, 454), (432, 456)], 18)], "#333333", "#333333", 0), blob([([(300, 376), (290, 300)], 54)], TOP, TOP_D), blob([([(290, 268), (292, 258)], 22)], f, e), circ(298, 236, 29, f, e, 2.5), pathd("M312,210 A29,29 0 0 0 276,256 Q284,224 312,210 Z", "#8C8C8C", "#6A6A6A", 1), circ(314, 234, 3, HAIR), blob([([(292, 306), (330, 336), (318, 350)], 18)], f, e)]
    p += [pathd("M258,322 Q250,400 300,412 Q370,412 442,352 Q420,396 392,400 Q350,436 290,430 Q232,420 246,322 Z", "#8FB6D6", BLUE_D, 3)]
    p += [line(20, 500, 600, 500, STEEL, 4), rect(40, 420, 130, 24, SHEET, "#B9B09C", 8, 3), rect(48, 444, 114, 14, STEEL, NAVY, 3, 2), line(64, 458, 64, 496, NAVY, 6), line(146, 458, 146, 496, NAVY, 6), text(105, 408, "Bed, locked", 16, bold=True)]
    p += [tag(560, 130, ["Track in the ceiling: nothing to push", "across the floor"], 500, 82), tag(560, 210, ["Motor, with an emergency stop"], 410, 106, c=RED), tag(560, 282, ["Hand control"], 486, 284), tag(560, 346, ["Sling from the care plan: the right", "size, type and loops"], 440, 372)]
    p += [rect(550, 404, 390, 92, PALE), text(570, 434, "The same checks as a floor lift", 19, NAVY, "start", True), text(570, 462, ["Trained staff, sling not damaged, weight", "under the limit, receiving chair locked."], 17.5, NAVY, "start")]
    save("cns03/cns03_ceiling_track.svg", 960, 516, "The parts of a ceiling lift", "A client sits in a sling that hangs from a bar. The bar hangs from a motor that runs along a track in the ceiling, so nothing is pushed across the floor. Labels: track; motor with an emergency stop; hand control; sling of the size, type and loops in the care plan. The checks are the same as for a floor lift: trained staff, a sling that is not damaged, a weight under the limit and a locked receiving chair.", p)

def controls():
    p = [title("Know these parts before anyone is in the sling")]
    p += [line(40, 500, 520, 500, STEEL, 4)]
    p += [rect(392, 150, 26, 320, PLASTIC, NAVY, 5, 4), pathd("M404,168 Q330,96 190,110", "none", NAVY, 24), pathd("M404,168 Q330,96 190,110", "none", PLASTIC, 16), line(398, 300, 320, 138, NAVY, 14), line(398, 300, 320, 138, STEEL, 8)]
    p += [line(190, 118, 190, 158, NAVY, 7), pathd("M118,196 Q110,176 126,172 H254 Q270,176 262,196", "none", NAVY, 10)]
    p += [pathd("M418,210 H470 V250", "none", NAVY, 8), rect(418, 270, 70, 92, "#FFFFFF", NAVY, 8, 4), circ(453, 296, 14, RED, NAVY, 3), rect(432, 324, 42, 10, GREEN, NAVY, 3, 2), pathd("M450,362 Q452,420 490,410 Q520,400 512,360", "none", NAVY, 4), rect(498, 290, 30, 72, "#FFFFFF", NAVY, 6, 3.5), pathd("M513,300 L522,314 H504 Z M513,350 L522,336 H504 Z", NAVY, NAVY, 1)]
    p += [pathd("M405,470 L120,486 M405,470 L230,452", "none", NAVY, 14), circ(116, 490, 12, "#333333"), circ(226, 462, 12, "#333333"), circ(412, 488, 14, "#333333"), line(418, 452, 462, 436, NAVY, 6)]
    p += [tag(50, 260, ["Hanger bar:", "the sling loops", "hook here"], 150, 178), tag(60, 400, ["Base legs open", "wide before you lift"], 170, 482)]
    p += [tag(580, 130, ["Boom: goes up and down"], 330, 116), tag(580, 206, ["Control box, with the battery level"], 474, 330), tag(580, 266, ["Emergency stop: usually the red button"], 466, 296, c=RED), tag(580, 330, ["Hand control: up and down"], 528, 330), tag(580, 394, ["Lever or pedal that opens the base"], 462, 436)]
    p += [rect(570, 424, 370, 80, TINT, RED), text(755, 454, ["Also find the emergency lowering control,", "and try both before you need them."], 17.5, RED, bold=True)]
    save("cns03/cns03_lift_parts.svg", 960, 520, "The parts of a floor lift", "A floor lift from the side, with its parts named: the hanger bar, where the sling loops hook on; the boom, which goes up and down; the control box, with the battery level; the emergency stop, usually a red button; the hand control, for up and down; the lever or pedal that opens the base; and the base legs, which open wide before you lift. Also find the emergency lowering control, and try both before you need them.", p)

def rail():
    """Ch 1: bed controls on the inside of the rail."""
    p = [title("On the bed rail: what each button does")]
    p += [pathd("M60,470 V120 Q60,76 104,76 H520 Q564,76 564,120 V470", "none", NAVY, 34), pathd("M60,470 V120 Q60,76 104,76 H520 Q564,76 564,120 V470", "none", PLASTIC, 27), rect(112, 120, 400, 300, "#FFFFFF", NAVY, 22, 4)]
    def two(x, y, what):
        up = f"M{x},{y-15} L{x+15},{y+9} H{x-15} Z"; dn = f"M{x+76},{y+15} L{x+91},{y-9} H{x+61} Z"
        return [text(x + 38, y - 40, what, 18, bold=True), circ(x, y, 27, LIGHT, NAVY, 3), circ(x + 76, y, 27, LIGHT, NAVY, 3), pathd(up, NAVY, NAVY, 1), pathd(dn, NAVY, NAVY, 1)]
    p += two(168, 196, "Head") + two(168, 316, "Knees") + [line(308, 144, 308, 396, STEEL, 2)]
    p += [circ(412, 222, 50, RED, NAVY, 4), circ(412, 206, 12, "#FFFFFF"), pathd("M390,246 Q390,222 412,222 Q434,222 434,246 Z", "#FFFFFF", "#FFFFFF", 1), text(412, 300, "Nurse", 18, RED, bold=True)]
    p += [circ(370, 356, 24, "#FFF6DC", NAVY, 3), circ(370, 354, 9, "#E0A21B"), text(370, 402, "Light", 16), circ(454, 356, 24, LIGHT, NAVY, 3), rect(442, 347, 24, 16, NAVY, NAVY, 2, 1), text(454, 402, "TV", 16)]
    p += [tag(630, 120, ["Raise or lower the head", "and the knees"], 262, 172), tag(630, 284, ["Calls the nurse. Ask the", "client to press it now."], 462, 226, c=RED), tag(630, 372, ["Light and television"], 478, 356)]
    p += [text(630, 440, ["Layouts differ. Look at", "the bed in front of you."], 18, NAVY, "start", True)]
    save("cns01/cns01_rail_controls.svg", 960, 490, "Controls on a bed rail", "The control panel on the inside of a hospital bed rail. Buttons with arrows raise and lower the head and the knees. A large red button with a picture of a person calls the nurse. Smaller buttons work the light and the television. Layouts differ from bed to bed.", p)

def equipment():
    """Ch 3: three aids, side by side, with the client that each one is for."""
    p = [title("Three aids: know where yours are kept")]
    for i, (h, t) in enumerate((("Total lift", ["For a client who cannot", "stand. The sling carries", "all of the weight."]), ("Sit-to-stand lift", ["For a client who can bear", "some weight and hold on", "with at least one hand."]), ("Wheelchair", ["For travel. Brakes on and", "footrests away before", "any transfer."]))):
        x = 20 + i * 310; p += [rect(x, 58, 300, 440, "#FFFFFF"), text(x + 150, 90, h, 21, bold=True), text(x + 150, 428, t, 18), line(x + 20, 388, x + 280, 388, STEEL, 3)]
    # total lift
    p += [rect(234, 150, 18, 216, PLASTIC, NAVY, 4, 3), pathd("M242,160 Q190,104 108,116", "none", NAVY, 18), pathd("M242,160 Q190,104 108,116", "none", PLASTIC, 11), line(240, 250, 190, 140, NAVY, 9), line(108, 122, 108, 150, NAVY, 5), pathd("M62,176 Q58,160 70,158 H146 Q158,160 154,176", "none", NAVY, 7)]
    p += [pathd("M64,176 Q60,250 84,278 Q108,296 132,278 Q156,250 152,176 L140,214 Q108,238 76,214 Z", "#7FB0D6", BLUE_D, 3), pathd("M252,186 H284 V214", "none", NAVY, 6), pathd("M242,364 L62,374 M242,364 L130,352", "none", NAVY, 10)] + [circ(a, b, 9, "#333333") for a, b in ((62, 378), (128, 360), (246, 378))]
    # sit-to-stand lift: foot plate, knee pad, arms with grips, belt sling
    p += [rect(548, 170, 18, 196, PLASTIC, NAVY, 4, 3), pathd("M556,180 Q520,150 424,168", "none", NAVY, 18), pathd("M556,180 Q520,150 424,168", "none", PLASTIC, 11), pathd("M448,164 V128 H470", "none", NAVY, 8), line(548, 290, 506, 290, NAVY, 9), rect(484, 256, 26, 70, BLUE, NAVY, 10, 3), rect(404, 352, 130, 12, PLASTIC, NAVY, 3, 3), pathd("M556,368 L392,376", "none", NAVY, 10), circ(394, 379, 9, "#333333"), circ(558, 379, 9, "#333333")]
    p += [pathd("M424,172 Q372,178 362,206 M424,172 Q384,206 366,244", "none", BLUE_D, 4), pathd("M352,196 Q344,222 352,250 L378,250 Q370,222 378,196 Z", "#7FB0D6", BLUE_D, 3)]
    p += [text(430, 118, "Hand grips", 16, NAVY, "end", True), line(434, 114, 450, 126, NAVY, 2), text(466, 238, "Knee pad", 16, NAVY, "end", True), line(462, 244, 486, 268, NAVY, 2), text(474, 340, "Foot plate", 16, NAVY, "end", True), text(350, 280, "Belt sling", 16, NAVY, "start", True)]
    # wheelchair, facing left
    p += [line(856, 130, 846, 290, NAVY, 10), line(854, 134, 888, 128, NAVY, 10), rect(744, 262, 110, 20, BLUE, NAVY, 6, 3), rect(838, 150, 16, 116, BLUE, NAVY, 6, 3), pathd("M748,220 H842 M762,220 V264", "none", NAVY, 8), line(748, 280, 716, 356, NAVY, 8), line(728, 358, 690, 352, NAVY, 10), line(752, 284, 760, 344, NAVY, 7), circ(760, 364, 19, "none", NAVY, 7), circ(844, 318, 65, "none", NAVY, 8), circ(844, 318, 8, NAVY), line(786, 262, 776, 238, RED, 7), text(764, 206, "Brake", 16, RED, "middle", True)]
    p[-2] = line(806, 284, 788, 246, RED, 7)
    save("cns03/cns03_three_aids.svg", 960, 516, "Three aids for moving a client", "Three drawings side by side. A total lift has a sling that carries all of the client's weight, for a client who cannot stand. A sit-to-stand lift has hand grips, a knee pad, a foot plate and a belt sling, for a client who can bear some weight and hold on with at least one hand. A wheelchair is for travel; put the brakes on and move the footrests away before any transfer.", p)

def shavers():
    """Ch 4: which shaver, and where the blade goes."""
    p = [title("Electric shaver or blade?")]
    p += [rect(20, 58, 455, 366, "#FFFFFF", GREEN, 10, 3), rect(485, 58, 455, 366, "#FFFFFF"), text(247, 92, "Electric shaver", 21, GREEN, bold=True), text(712, 92, "New disposable razor", 21, bold=True)]
    p += [pathd("M200,190 Q196,170 214,166 H282 Q300,170 296,190 L286,330 Q284,346 268,346 H228 Q212,346 210,330 Z", "#4A5560", NAVY, 4), rect(196, 124, 104, 46, PLASTIC, NAVY, 14, 4)] + [circ(a, 146, 15, "#FFFFFF", NAVY, 3) for a in (220, 248, 276)] + [circ(a, 146, 5, STEEL) for a in (220, 248, 276)] + [rect(232, 208, 32, 46, GREEN, NAVY, 12, 3), rect(236, 212, 24, 18, "#FFFFFF", NAVY, 8, 2)]
    p += [text(247, 378, ["Use this one for any bleeding risk.", "Never near oxygen."], 18, GREEN, bold=True)]
    p += [group("translate(600 246) rotate(24)", pathd("M-10,-60 Q-16,40 -11,104 Q0,114 11,104 Q16,40 10,-60 Z", "#F2C94C", NAVY, 3.5) + rect(-46, -94, 92, 34, "#F2C94C", NAVY, 7, 3.5) + line(-38, -84, 38, -84, STEEL, 5) + line(-38, -74, 38, -74, STEEL, 5))]
    p += [arrow(682, 236, 748, 236, RED, 5), rect(770, 200, 130, 138, "#F5C518", NAVY, 10, 4), rect(760, 170, 150, 38, RED, NAVY, 8, 4), rect(800, 180, 70, 12, "#4B1512", NAVY, 5, 2), text(835, 270, ["Sharps", "container"], 18, bold=True)]
    p += [text(712, 378, ["After use: straight into the sharps", "container. Do not put the cap back on."], 18, RED, bold=True)]
    p += [text(480, 458, "One client, one shaver or razor. Never share.", 19, NAVY, bold=True)]
    save("cns04/cns04_shaver_choice.svg", 960, 480, "Electric shaver or disposable razor", "On the left, an electric shaver: use it for any client with a bleeding risk, and never near oxygen. On the right, a new disposable razor, with an arrow to a sharps container: after use it goes straight in, without putting the cap back on. Never share a shaver or a razor between clients.", p)

def oral():
    """Ch 12: a client sitting upright takes a tablet from a medication cup, with water ready."""
    f, e = SKINS["mid"]; g, ge = SKINS["dark"]
    p = [title("Giving a tablet: upright, awake, one at a time")]
    p += [rect(20, 56, 920, 400, "#F3F6F9", "#C9D3DF")]
    p += [line(60, 428, 560, 428, STEEL, 4), rect(70, 370, 470, 34, "#D5DCE4", STEEL, 8), group("translate(176 372) rotate(-76)", rect(0, -20, 268, 34, "#D5DCE4", STEEL, 8)), group("translate(196 250) rotate(-76)", rect(0, -22, 110, 40, SHEET, STEEL, 14))]
    p += [blob([([(250, 244), (236, 300), (232, 346)], 70)], TOP, TOP_D), blob([([(262, 202), (258, 222)], 28)], f, e), circ(272, 168, 36, f, e, 2.5), pathd("M284,134 A36,36 0 1 0 248,194 Q258,176 254,160 Q274,158 284,134 Z", HAIR, HAIR, 1), circ(291, 164, 3.4, HAIR), curve([(287, 184), (295, 185), (301, 182)], e, 3), curve([(307, 162), (313, 172), (306, 175)], e, 2.5)]
    p += [pathd("M214,372 Q210,326 262,326 L452,330 Q534,334 536,372 Z", "#FFFFFF", STEEL, 3), blob([([(256, 250), (296, 300), (352, 282)], 21), ([(352, 282), (372, 270)], 17)], f, e)]
    p += [pathd("M362,238 H398 L392,272 H368 Z", "#FFFFFF", NAVY, 3), ell(380, 246, 9, 5, RED, NAVY, 1.5)]
    # the nurse, standing on the other side of the table
    p += [clip("nu", 600, 190, 200, 264, blob([([(690, 244), (690, 330), (690, 520)], 92)], SCRUB, SCRUB_D)), blob([([(690, 186), (690, 210)], 28)], g, ge), circ(680, 152, 36, g, ge, 2.5), pathd("M660,122 A36,36 0 1 1 708,174 Q700,154 702,140 Q678,140 660,122 Z", HAIR, HAIR, 1), circ(661, 148, 3.4, HAIR), curve([(652, 166), (659, 170), (667, 169)], ge, 3), curve([(645, 146), (639, 156), (646, 159)], ge, 2.5)]
    p += [rect(440, 318, 150, 12, WOOD, NAVY, 3, 2.5), line(574, 330, 574, 452, STEEL, 8), pathd("M470,274 H506 L501,316 H475 Z", "#FFFFFF", BLUE, 3), pathd("M472,288 H504 L500,315 H476 Z", "#A8D3EC", BLUE, 1), blob([([(660, 246), (610, 300), (530, 296)], 24), ([(530, 296), (508, 296)], 18)], g, ge)]
    p += [tag(60, 92, ["Sitting upright"], 246, 148), tag(400, 120, ["One tablet at a time,", "from the cup"], 384, 238), tag(470, 226, ["Water ready"], 488, 276), tag(770, 200, ["Stay until it", "is swallowed"], 712, 200, c=RED)]
    p += [text(480, 490, "Check first: awake, able to sit up, and allowed to take things by mouth.", 18.5, RED, bold=True)]
    save("cns12/cns12_oral_upright.svg", 960, 512, "Giving a tablet to a client who is sitting upright", "A client sits upright in bed and holds a medication cup with one tablet in it. A nurse stands beside the bed with a cup of water ready on the table. Labels say: sitting upright; one tablet at a time, from the cup; water ready; stay until it is swallowed.", p)

if __name__ == "__main__":
    for d in (pump, puree, call_pad, ear_clip, crusher, neb_mask, stoma_side, pca, scale, ceiling, controls, rail, equipment, shavers, oral): d()
