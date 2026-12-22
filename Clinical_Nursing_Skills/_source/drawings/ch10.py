"""Original drawings for Chapter 10: python drawings\\ch10.py"""
from svgkit import *

OK, BLUE, AMBER, AMBT = "#EAF3EE", "#2C6E9B", "#8A5A00", "#FFF6E0"
SKIN, SKIN_D, STOMA, WALL = "#E7B995", "#8D5A3B", "#C8483F", "#F2C4BC"
def line(x1, y1, x2, y2, c=NAVY, sw=3, dash=""): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
def path(d, fill="none", stroke=NAVY, sw=3): return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>'
def circle(x, y, r, fill, stroke=NAVY, sw=3): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def limb(pts, c, w): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def title(s): return text(480, 38, s, 24, bold=True)

# 1. position on the toilet
def sitter(ox, lean, knee, foot, stool):
    """side view facing right: hip at (ox, 300)"""
    hx, hy = ox, 292
    sx, sy = hx + lean, 194
    q = [rect(hx - 62, 306, 112, 18, "#FFFFFF", GREY, 8, 3), path(f"M{hx-40},324 L{hx+34},324 L{hx+20},420 L{hx-28},420 Z", "#FFFFFF", GREY, 3), rect(hx - 92, 214, 34, 118, "#FFFFFF", GREY, 6, 3)]
    if stool: q += [rect(foot[0] - 42, foot[1] + 13, 100, 420 - foot[1] - 13, "#E9D9BE", AMBER, 5, 3)]
    q += [limb([(hx, hy), knee, foot], "#4A6FA5", 34), limb([foot, (foot[0] + 30, foot[1] + 2)], "#333333", 20),
          limb([(hx, hy), (sx, sy)], BLUE, 46), circle(sx + 12 + lean * .12, sy - 50, 26, SKIN, SKIN_D)]
    q += [limb([(sx, sy + 6), (sx + 34, sy + 62), (knee[0] - 6, knee[1] - 24)], SKIN, 15)]
    return q
p = [title("A small footstool makes it easier to pass stool"), rect(20, 64, 440, 400, TINT, RED), rect(500, 64, 440, 400, OK, GREEN)]
p += [line(40, 421, 440, 421, GREY, 3), line(520, 421, 920, 421, GREY, 3)]
p += sitter(190, 6, (296, 306), (296, 402), False) + sitter(660, 46, (762, 246), (770, 350), True)
p += [text(240, 94, "Sitting upright", 19, RED, bold=True), text(720, 94, "Feet on a stool", 19, GREEN, bold=True)]
p += [line(150, 292, 345, 292, RED, 2, "6 6"), text(352, 272, ["Knees level", "with hips"], 17, RED, "start", True)]
p += [line(640, 292, 812, 292, GREEN, 2, "6 6"), text(806, 226, ["Knees higher", "than hips"], 17, GREEN, "start", True), text(806, 150, ["Lean forward,", "back straight"], 17, GREEN, "start", True), text(836, 376, ["Feet flat", "on the stool"], 16, NAVY, "start", True)]
p += [text(240, 448, "More straining", 17, RED, bold=True), text(720, 448, "Less straining", 17, GREEN, bold=True)]
p += [boxed(20, 480, 920, 46, "Stay within reach of anyone who could fall. Do not use a stool if the client cannot sit steadily.", 17, "#FFFFFF", NAVY, NAVY, True, wrap=110)]
save("cns10/cns10_footstool.svg", 960, 542, "Toilet position with and without a footstool",
     "Two side views of a person on a toilet. On the left the person sits upright with knees level with the hips, with more straining. On the right the feet rest flat on a low stool, the knees are higher than the hips and the person leans forward with a straight back, with less straining. A note says to stay within reach of anyone who could fall, and not to use a stool if the client cannot sit steadily.", p)

# 2. suppository placement: the rectum drawn as a tube, client's outside at the left
def rectum(y, good):
    q = [path(f"M150,{y-58} L240,{y-34} C300,{y-74} 620,{y-96} 900,{y-70} L900,{y+70} C620,{y+96} 300,{y+74} 240,{y+34} L150,{y+58} Z", WALL, SKIN_D, 4)]
    q += [path(f"M196,{y-12} L262,{y-12} C330,{y-58} 620,{y-76} 900,{y-52} L900,{y+52} C620,{y+76} 330,{y+58} 262,{y+12} L196,{y+12} Z", "#FFF4F1", SKIN_D, 3)]
    q += [f'<ellipse cx="226" cy="{y-28}" rx="22" ry="13" fill="#A9605A"/>', f'<ellipse cx="226" cy="{y+28}" rx="22" ry="13" fill="#A9605A"/>']
    q += [path(f"M700,{y-38} C740,{y-64} 860,{y-58} 896,{y-40} L896,{y+42} C850,{y+60} 740,{y+58} 704,{y+36} C682,{y+10} 684,{y-14} 700,{y-38} Z", "#8A6239", "#5E4021", 3)]
    return q
def supp(x, y, c="#FFFFFF"): return path(f"M{x},{y-13} L{x+42},{y-13} C{x+62},{y-12} {x+72},{y-4} {x+76},{y} C{x+72},{y+4} {x+62},{y+12} {x+42},{y+13} L{x},{y+13} Z", c, NAVY, 3)
p = [title("Past the muscle, and against the wall")]
p += rectum(200, True) + [supp(560, 246)]
p += [text(60, 196, ["Outside", "the body"], 17), arrow(100, 202 + 34, 188, 206, NAVY), text(226, 108, ["Anal sphincter", "(muscle)"], 17, bold=True), text(800, 206, "Stool", 18, "#FFFFFF", bold=True)]
p += [text(598, 302, "YES: touching the rectal wall", 18, GREEN, bold=True), line(598, 284, 598, 264, GREEN, 3)]
p += [line(214, 330, 598, 330, GREEN, 4), line(214, 320, 214, 340, GREEN, 4), line(598, 320, 598, 340, GREEN, 4), text(406, 358, "about 7 to 10 cm in an adult", 18, GREEN, bold=True)]
p += rectum(480, False) + [supp(756, 480), supp(204, 480)]
p += [line(794, 498, 794, 566, RED, 3), text(794, 590, ["NO: inside the stool, a suppository", "cannot reach the bowel wall"], 17, RED, bold=True), line(242, 498, 242, 566, RED, 3), text(250, 590, ["NO: left in the sphincter,", "it will be pushed out"], 17, RED, bold=True)]
save("cns10/cns10_suppository.svg", 960, 632, "Where a suppository should sit",
     "Two drawings of the rectum as a tube, with the outside of the body on the left, the anal sphincter muscle, and a mass of stool on the right. In the top drawing a suppository lies past the sphincter, touching the wall of the rectum, about 7 to 10 centimetres in for an adult. This is correct. In the bottom drawing one suppository is buried in the stool, where it cannot reach the bowel wall, and another is stuck in the sphincter, where it will be pushed out. Both are wrong.", p)

# 3. enema height, position, depth
p = [title("Large-volume enema: low and slow")]
p += [rect(40, 396, 600, 26, "#DCE6F0", NAVY, 6), line(90, 422, 90, 490, GREY, 6), line(590, 422, 590, 490, GREY, 6)]
p += [rect(52, 346, 130, 50, "#FFFFFF", NAVY, 20), circle(128, 320, 34, "#5B4636", "#3B2A1E")]                     # back of head on pillow
p += [path("M160,392 C164,322 214,306 290,318 C360,326 392,282 452,292 C512,304 524,342 516,392 Z", "#BFD3E6", NAVY, 3)]   # body under a drape, seen from behind
p += [path("M516,392 C540,372 580,372 606,392 Z", "#BFD3E6", NAVY, 3)]
p += [text(318, 366, "On the left side, knees bent,", 17, bold=True), text(318, 386, "covered by a drape", 17, bold=True)]
p += [line(760, 76, 760, 490, GREY, 7), line(720, 490, 800, 490, GREY, 7), line(716, 80, 760, 80, GREY, 6)]
p += [rect(676, 92, 72, 96, "#E4F0FA", BLUE, 10, 3), rect(680, 120, 64, 64, "#A9CDE8", "#A9CDE8", 6, 1)]
p += [path("M712,188 C712,300 640,300 590,330 C560,348 536,346 514,344", "none", BLUE, 7), rect(650, 268, 34, 16, "#FFFFFF", RED, 4, 3), text(630, 262, "Clamp", 17, RED, "end", True)]
p += [line(500, 292, 930, 292, NAVY, 2, "7 7"), text(934, 316, "Hip level: start here", 17, NAVY, "end", True)]
p += [line(800, 288, 800, 190, GREEN, 4), line(788, 190, 812, 190, GREEN, 4), line(788, 290, 812, 290, GREEN, 4), text(822, 226, ["Raise slowly,", "to 30 cm", "above the hip"], 17, GREEN, "start", True)]
p += [line(788, 118, 812, 118, RED, 4), text(822, 106, ["Never above", "46 cm"], 17, RED, "start", True)]
p += [boxed(40, 76, 290, 92, ["Insert 7.5 to 10 cm", "in an adult, aimed", "toward the navel"], 18, OK, GREEN, GREEN, True), boxed(350, 76, 290, 92, ["Cramps? Clamp and wait.", "Resistance, bleeding or", "severe pain? Stop."], 18, TINT, RED, RED, True)]
p += [boxed(40, 188, 290, 62, ["Lukewarm: about 40 °C,", "measured with a thermometer"], 17, "#FFFFFF", NAVY)]
p += [text(480, 528, "Heights and depths are from teaching texts, not trials. Agency policy and the product label come first.", 17, bold=True)]
save("cns10/cns10_enema.svg", 960, 548, "Giving a large-volume enema safely",
     "A client lies on the left side with knees bent, covered by a drape and seen from behind. Tubing with a clamp runs from a bag on a pole. The bag starts at hip level and is raised slowly to 30 centimetres above the hip, and never above 46 centimetres. Notes say: insert 7.5 to 10 centimetres in an adult, aimed toward the navel; use lukewarm solution of about 40 degrees Celsius, measured with a thermometer; clamp and wait if there are cramps; stop for resistance, bleeding or severe pain. The heights and depths come from teaching texts, not trials, so agency policy and the product label come first.", p)

# 4. autonomic dysreflexia
p = [title("Spinal cord injury at T6 or above: know autonomic dysreflexia")]
p += [rect(24, 64, 400, 338, TINT, RED), text(224, 98, "WHAT YOU MAY SEE", 19, RED, bold=True)]
for i, s in enumerate(["Sudden, pounding headache", "Sweating or flushing above the injury", "Goose bumps, stuffy nose", "Blurred vision", "Anxiety", "Systolic blood pressure more than", "20 mmHg above the client's usual"]):
    y = 136 + i * 32 + (8 if i >= 5 else 0)
    p += ([circle(50, y - 6, 4, RED, RED, 1)] if i != 6 else []) + [text(66, y - (6 if i == 6 else 0), s, 18, anchor="start", bold=i in (0, 5, 6))]
p += [text(224, 386, "It can also be silent. Check the pressure.", 17, RED, bold=True)]
acts = [("1", "Stop. Take your finger out."), ("2", "Sit them up, legs down."), ("3", "Loosen clothing, binders and straps."), ("4", "Call for help. Take the blood pressure", "every 1 to 2 minutes."), ("5", "Find the cause: bladder first", "(full, or a blocked catheter), then bowel.")]
y = 64
for a in acts:
    h = 54 if len(a) == 2 else 76
    p += [rect(450, y, 486, h, "#FFFFFF", NAVY), circle(482, y + h / 2, 19, NAVY), text(482, y + h / 2 + 7, a[0], 20, "#FFFFFF", bold=True),
          text(514, y + h / 2 + (6 if h == 54 else -7), list(a[1:]), 18, anchor="start", bold=True)]
    y += h + 6
p += [rect(24, 418, 912, 66, OK, GREEN), text(480, 446, "Missed bowel care is itself a common cause.", 19, GREEN, bold=True), text(480, 471, "Keep the client's usual routine going, in hospital too.", 18, GREEN, bold=True)]
save("cns10/cns10_ad.svg", 960, 500, "Autonomic dysreflexia during bowel care",
     "Left: signs of autonomic dysreflexia in a client with a spinal cord injury at T6 or above: sudden pounding headache, sweating or flushing above the injury, goose bumps, stuffy nose, blurred vision, anxiety, and a systolic blood pressure more than 20 mmHg above usual. It can also be silent. Right: five actions. 1, stop and take your finger out. 2, sit the client up with the legs down. 3, loosen clothing, binders and straps. 4, call for help and take the blood pressure every 1 to 2 minutes. 5, find the cause, bladder first, then bowel. Missed bowel care is itself a common cause, so keep the usual routine going.", p)

# 5. ileostomy output
p = [title("Ileostomy output: how much is too much?")]
X = lambda ml: 70 + ml * 0.42
p += [rect(X(0), 190, X(500) - X(0), 46, "#FFFFFF", NAVY, 4), rect(X(500), 190, X(1200) - X(500), 46, "#CFE5D8", GREEN, 4), rect(X(1200), 190, X(1500) - X(1200), 46, "#FFE3A8", AMBER, 4), rect(X(1500), 190, X(2000) - X(1500), 46, "#F3C9C5", RED, 4)]
for v, s in ((0, "0"), (500, "500"), (1200, "1200"), (1500, "1500"), (2000, "2000 mL")):
    p += [line(X(v), 236, X(v), 250, NAVY, 3), text(X(v), 272, s, 18, bold=True)]
p += [line(X(600), 182, X(800), 182, GREEN, 5), text(X(690), 148, ["Once healed:", "600 to 800 mL"], 17, GREEN, bold=True)]
p += [line(X(1000), 182, X(1196), 182, GREEN, 5), text(X(1060), 126, ["Early: 1000", "to 1200 mL"], 17, GREEN, bold=True)]
p += [text(X(1350), 104, ["Over 1200 mL", "in 24 hours:", "call"], 18, AMBER, bold=True), text(X(1750), 126, ["Over 1500 mL:", "high output"], 18, RED, bold=True), text(X(230), 148, ["Little or none, with", "cramps: think blockage"], 17, NAVY, bold=True)]
p += [rect(40, 300, 430, 146, TINT, RED), text(255, 332, "Look for dehydration", 19, RED, bold=True), text(255, 364, ["Thirst, dry mouth, dizziness, headache,", "nausea, muscle cramps, tiredness,", "confusion, little or dark urine"], 17), rect(490, 300, 430, 146, OK, GREEN), text(705, 332, "Do not answer it with plain water", 19, GREEN, bold=True), text(705, 364, ["Large amounts of water, tea or juice", "can make high output worse. Ask about", "an oral rehydration solution."], 17)]
save("cns10/cns10_output.svg", 960, 466, "Ileostomy output in 24 hours",
     "A scale from 0 to 2000 millilitres in 24 hours. Little or no output with cramps suggests a blockage. Usual output once healed is 600 to 800 millilitres, and up to 1000 to 1200 millilitres in the early weeks. Over 1200 millilitres, call. Over 1500 millilitres is high output. Signs of dehydration are thirst, dry mouth, dizziness, headache, nausea, muscle cramps, tiredness, confusion, and little or dark urine. Do not answer high output with plain water, because large amounts of water, tea or juice can make it worse. Ask about an oral rehydration solution.", p)

# 6. sizing the opening
p = [title("Cut the opening to fit the stoma")]
def panel(x, col, tint, head, hole, note, squeeze=False):
    cx, cy = x + 145, 232
    q = [rect(x, 64, 290, 372, tint, col), text(cx, 96, head, 20, col, bold=True), circle(cx, cy, 112, SKIN, SKIN_D, 2),
         f'<path d="M{cx-100},{cy} a100,100 0 1,0 200,0 a100,100 0 1,0 -200,0 M{cx-hole},{cy} a{hole},{hole} 0 1,1 {2*hole},0 a{hole},{hole} 0 1,1 {-2*hole},0" fill="#F6E3B4" fill-rule="evenodd" stroke="{AMBER}" stroke-width="3"/>']
    q += [circle(cx, cy, 44 if not squeeze else hole, STOMA, "#7E211B", 3), circle(cx, cy, 8, "#7E211B", "#7E211B", 1)]
    if squeeze: q += [arrow(cx - 78, cy, cx - 40, cy, RED, 4), arrow(cx + 78, cy, cx + 40, cy, RED, 4)]
    return q + [text(cx, 372, note, 17, col, bold=True)]
p += panel(20, RED, TINT, "Too big", 78, ["Stool sits on bare skin", "and burns it"])
p += panel(335, GREEN, OK, "Right", 50, ["1 to 2 mm of skin", "shows all the way round"])
p += panel(650, RED, TINT, "Too small", 34, ["The edge rubs, cuts or", "squeezes the stoma"], True)
p += [text(480, 468, "Red = stoma.   Yellow = skin barrier.   Brown = the client's skin.", 17, bold=True), text(480, 496, "Measure at each change for the first 6 to 8 weeks, because the stoma shrinks. (Not drawn to scale.)", 17)]
save("cns10/cns10_sizing.svg", 960, 512, "Sizing the opening in the skin barrier",
     "Three drawings of a red stoma inside a hole in a yellow skin barrier. Too big: a wide ring of bare skin shows, and stool burns it. Right: 1 to 2 millimetres of skin shows all the way round. Too small: the edge rubs, cuts or squeezes the stoma. Measure at each change for the first 6 to 8 weeks, because the stoma shrinks. Not drawn to scale.", p)

# 7. stoma colours
p = [title("Read the colour of the stoma")]
cols = [("#D9534F", "#8E2A25", "Pink to red, moist, shiny", "Healthy", GREEN, ["Chart it. A little", "bleeding when wiped", "is normal."]),
        ("#EBC7C0", "#B08A83", "Pale", "Not enough blood?", RED, ["Report now. Check", "vital signs and", "look for bleeding."]),
        ("#6A2346", "#3E1229", "Dusky: dark red, purple or blue", "Losing blood supply", RED, ["Report now. Do not", "wait for the next", "check."]),
        ("#33302F", "#111111", "Brown, grey or black", "Tissue may be dying", RED, ["Emergency. Call the", "surgeon now and stay", "with the client."])]
for i, (c, e, lab, mean, k, act) in enumerate(cols):
    x = 20 + i * 235; cx = x + 108
    p += [rect(x, 64, 216, 350, OK if k == GREEN else TINT, k), circle(cx, 146, 62, SKIN, SKIN_D, 2), circle(cx, 146, 46, c, e, 4), circle(cx, 146, 7, e, e, 1)]
    if i == 0: p += [f'<ellipse cx="{cx-18}" cy="126" rx="12" ry="6" fill="#FFFFFF" opacity="0.7"/>']
    p += [text(cx, 240, lab, 18, bold=True, wrap=18), text(cx, 300, mean, 17, k, bold=True, wrap=20), text(cx, 338, act, 17)]
p += [text(480, 446, "On any skin tone, the stoma itself should look like the healthy lining of the mouth. Use a good light.", 17, bold=True)]
save("cns10/cns10_colours.svg", 960, 464, "Stoma colour guide",
     "Four stomas. Pink to red, moist and shiny: healthy; chart it, and a little bleeding when wiped is normal. Pale: perhaps not enough blood; report now, check vital signs and look for bleeding. Dusky, meaning dark red, purple or blue: losing blood supply; report now and do not wait for the next check. Brown, grey or black: tissue may be dying; an emergency, so call the surgeon now and stay with the client. On any skin tone the stoma should look like the healthy lining of the mouth.", p)
