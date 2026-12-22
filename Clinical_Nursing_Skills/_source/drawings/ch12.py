"""Original drawings for Chapter 12: python drawings\\ch12.py"""
from svgkit import *

SKIN, SKINL, HAIR, OK = "#C08A63", "#7A4E30", "#3A2A20", "#EAF3EE"
DROP, BOTTLE, PINK, PINKD, GUM = "#5B8DB8", "#DDE7F1", "#E7A9A2", "#A8544C", "#D98880"

def path(d, fill="none", stroke=NAVY, sw=3, extra=""): return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def ell(cx, cy, rx, ry, fill=SKIN, stroke=SKINL, sw=3): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def line(x1, y1, x2, y2, c=NAVY, sw=3, dash=""): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
def num(x, y, n, c=NAVY, r=19): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' + text(x, y + 7, str(n), 20, "#ffffff", bold=True)
def group(tr, parts): return f'<g transform="{tr}">' + "".join(parts) + "</g>"
def drop(x, y, s=1.0): return path(f"M{x},{y} q{-9*s},{16*s} 0,{20*s} q{9*s},{-4*s} 0,{-20*s} z", DROP, "#2F5F86", 1.5)

# 1. three checks
p = [text(480, 38, "Three checks: compare the label with the MAR each time", 24, bold=True)]
cols = [("When you take it out", "of the drawer, cart or", "dispensing cabinet"), ("Before you open", "the package or pour", "the liquid"), ("After you prepare it,", "before the client", "takes it")]
for i, ls in enumerate(cols):
    x = 30 + i * 310
    p += [rect(x, 62, 280, 262, PALE), num(x + 32, 94, i + 1), text(x + 150, 254, list(ls), 19, bold=True)]
# icon 1: drawer unit with a unit-dose package lifted out
p += [rect(112, 120, 116, 100, "#ffffff", NAVY, 6, 3), line(112, 153, 228, 153), line(112, 186, 228, 186), line(158, 137, 182, 137, NAVY, 5), line(158, 170, 182, 170, NAVY, 5), line(158, 203, 182, 203, NAVY, 5),
      rect(246, 100, 48, 34, "#ffffff", GREEN, 4, 3), '<circle cx="270" cy="117" r="9" fill="#F2C94C" stroke="#8A6D1B" stroke-width="2"/>']
# icon 2: sealed package beside the MAR screen
p += [rect(408, 116, 92, 72, "#ffffff", NAVY, 6, 3), text(454, 145, "MAR", 20, bold=True), line(424, 162, 484, 162, GREY, 3), line(424, 174, 470, 174, GREY, 3), line(454, 188, 454, 208, NAVY, 5), line(430, 210, 478, 210, NAVY, 5),
      path("M512,158 h22 M526,150 l9,8 l-9,8", "none", GREEN, 4), path("M534,158 h-22 M520,150 l-9,8 l9,8", "none", GREEN, 4),
      rect(546, 138, 56, 42, "#ffffff", GREEN, 4, 3), '<circle cx="574" cy="159" r="11" fill="#F2C94C" stroke="#8A6D1B" stroke-width="2"/>']
# icon 3: wristband, cup, package kept
p += [path("M716,214 q-6,-60 14,-88 q34,-18 66,0 q16,30 10,88", SKIN, SKINL, 3), rect(704, 158, 114, 30, "#ffffff", NAVY, 6, 3), text(761, 179, "NAME · DOB", 15, bold=True),
      path("M846,176 h48 l-7,40 h-34 z", "#ffffff", NAVY, 3), '<circle cx="862" cy="172" r="9" fill="#F2C94C" stroke="#8A6D1B" stroke-width="2"/>', '<circle cx="880" cy="172" r="9" fill="#F2C94C" stroke="#8A6D1B" stroke-width="2"/>']
p += [arrow(312, 190, 336, 190), arrow(622, 190, 646, 190)]
p += [rect(30, 344, 900, 92, OK, GREEN), text(480, 374, "At every check, confirm the first five of the 10 rights", 20, GREEN, bold=True),
      text(480, 408, "client  ·  medication  ·  dose  ·  route  ·  time", 21, bold=True)]
save("cns12/cns12_threechecks.svg", 960, 456, "The three label checks", "Three panels. Check 1: when you take the medication out of the drawer, cart or dispensing cabinet. Check 2: before you open the package or pour the liquid. Check 3: after you prepare it, before the client takes it. At every check, compare the label with the medication administration record for the first five of the 10 rights: client, medication, dose, route and time.", p)

# 2. label
p = [text(480, 38, "What to read on a label (made-up example)", 24, bold=True)]
p += [rect(290, 66, 380, 372, "#ffffff", NAVY, 14, 4), rect(290, 66, 380, 58, NAVY, NAVY, 14, 4), text(480, 103, "Acetaminophen", 27, "#ffffff", bold=True),
      text(480, 162, "Oral suspension", 22, bold=True), rect(330, 182, 300, 62, TINT, RED, 8, 3), text(480, 208, "160 mg / 5 mL", 24, RED, bold=True), text(480, 234, "(32 mg / mL)", 18, RED, bold=True),
      text(480, 278, "100 mL", 22, bold=True), text(480, 310, "Shake well before use", 18), text(480, 336, "Store at 15 °C to 30 °C", 18),
      text(480, 372, "DIN 00000000", 18), text(480, 398, "LOT A1234", 18), text(480, 424, "EXP 2027-08", 18, bold=True)]
L = [(95, "Name: generic name first.", "Match every letter"), (166, "Form and route", "(for the mouth, not a vein)"), (214, "Strength: how much in", "each mL. The total in the", "bottle is not the dose")]
def note(x, y, ls, anchor, c=NAVY): return text(x, y, list(ls), 17, c, anchor, True)
p += [note(24, 88, L[0][1:], "start"), line(246, 94, 290, 94, GREY, 2), note(24, 154, L[1][1:], "start"), line(246, 160, 388, 160, GREY, 2), note(24, 222, L[2][1:], "start", RED), line(246, 214, 330, 214, RED, 2)]
p += [note(700, 268, ("Total volume in", "the bottle"), "start"), line(522, 272, 692, 272, GREY, 2), note(700, 318, ("Directions and storage",), "start"), line(584, 312, 692, 312, GREY, 2),
      note(700, 352, ("Drug Identification Number:", "8 digits, on every medication", "approved for sale in Canada"), "start"), line(546, 366, 692, 366, GREY, 2), text(700, 430, "Lot number and expiry date", 17, NAVY, "start", True), line(544, 418, 692, 424, GREY, 2)]
p += [rect(30, 316, 232, 122, OK, GREEN), text(146, 344, ["Order: 480 mg", "480 mg ÷ 32 mg/mL", "= 15 mL"], 18, GREEN, bold=True), text(146, 424, "Does it make sense?", 17, GREEN)]
save("cns12/cns12_label.svg", 960, 456, "Reading a medication label", "A made-up label: acetaminophen oral suspension, 160 mg per 5 mL, which is 32 mg per mL; 100 mL; shake well before use; store at 15 to 30 degrees Celsius; DIN 00000000; lot A1234; expiry 2027-08. Notes point to the name, the form and route, the strength in each millilitre, the total volume, the directions, the 8-digit Drug Identification Number, the lot and the expiry date. Worked example: an order for 480 mg divided by 32 mg per mL is 15 mL.", p)

# 3. independent double check
p = [text(480, 38, "Independent means: two people, two separate answers", 24, bold=True)]
for x, t, c in ((40, "First nurse", NAVY), (520, "Second nurse", GREEN)):
    p += [rect(x, 62, 400, 46, c, c), text(x + 200, 92, t, 21, "#ffffff", bold=True)]
    f = PALE if c == NAVY else OK
    for i, s in enumerate(["Reads the order", "Works out the dose alone", "Checks the label and the dose"]):
        p.append(boxed(x, 122 + i * 62, 400, 46, s, 19, f, c, c, True))
        if i < 2: p.append(arrow(x + 200, 168 + i * 62, x + 200, 182 + i * 62, c))
p += [line(480, 66, 480, 288, RED, 4, "10 8"), rect(446, 152, 68, 60, "#ffffff", RED, 8, 3), text(480, 177, ["no", "hints"], 18, RED, bold=True)]
p += [arrow(240, 294, 400, 326, NAVY), arrow(720, 294, 560, 326, GREEN), boxed(270, 330, 420, 50, "Now compare. Same answer? Both sign.", 19, "#ffffff", NAVY, NAVY, True)]
p += [rect(40, 400, 880, 54, TINT, RED), text(480, 433, "Not independent: “I drew up 4 units. Can you sign for me?”", 20, RED, bold=True)]
save("cns12/cns12_idc.svg", 960, 474, "Independent double check", "Two columns separated by a line marked no hints. The first nurse and the second nurse each read the order, work out the dose alone, and check the label and the dose. Only then do they compare. If the answers are the same, both sign. Below, an example that is not independent: I drew up 4 units, can you sign for me?", p)

# 4. measuring liquids
p = [text(480, 38, "Measure liquids exactly", 24, bold=True)]
p += [rect(30, 60, 440, 330, PALE), text(250, 92, "Medicine cup: flat surface, eye level", 19, bold=True)]
p += [line(60, 340, 440, 340, GREY, 5), path("M170,150 L196,338 H324 L350,150", "#ffffff", NAVY, 4), path("M183,240 Q260,262 337,240 L324,336 H196 Z", "#D9A04E", "#8A5A12", 2)]
for y, s in ((190, "20 mL"), (251, "15 mL"), (296, "10 mL")):
    e = 170 + (y - 150) * 26 / 188
    p += [line(e - 22, y, e, y, NAVY, 3), text(e - 28, y + 6, s, 17, NAVY, "end", True)]
p += [line(352, 251, 438, 251, GREEN, 3, "7 6"), path("M386,222 q26,-22 52,0 q-26,20 -52,0 z", "#ffffff", NAVY, 3), '<circle cx="408" cy="221" r="8" fill="#3A2A20"/>', text(250, 372, "Read the lowest part of the curve: 15 mL", 18, GREEN, bold=True)]
p += [rect(490, 60, 440, 330, PALE), text(710, 92, "Small doses: oral syringe, marked in mL", 19, bold=True)]
p += [rect(540, 160, 260, 54, "#ffffff", NAVY, 6, 4), rect(544, 164, 130, 46, "#D9A04E", "#D9A04E", 2, 0), path("M540,176 h-26 v22 h26", "#ffffff", NAVY, 4), rect(674, 163, 14, 48, "#444444", "#222222", 2, 2), rect(688, 178, 170, 18, "#ffffff", NAVY, 2, 3), rect(856, 154, 14, 66, "#ffffff", NAVY, 3, 3)]
for i in range(6): p += [line(544 + i * 50 + (2 if i == 0 else 0), 214, 544 + i * 50 + (2 if i == 0 else 0), 232, NAVY, 3), text(544 + i * 50, 252, str(i), 17, bold=True)]
for i in range(5): p.append(line(569 + i * 50, 214, 569 + i * 50, 224, NAVY, 2))
p += [text(822, 252, "mL", 17, NAVY, "start", True), line(674, 130, 674, 158, GREEN, 4), text(674, 122, "read here: 2.6 mL", 18, GREEN, bold=True)]
p += [text(710, 300, ["Read at the edge of the plunger", "that touches the liquid.", "Never use a syringe made for a", "needle or an intravenous line."], 18, NAVY, bold=True)]
save("cns12/cns12_measure.svg", 960, 410, "Measuring a liquid medication", "Left: a medicine cup on a flat surface, read at eye level at the lowest part of the curved surface, at 15 mL. Right: an oral syringe marked from 0 to 5 mL, read at the edge of the plunger that touches the liquid, at 2.6 mL. Never use a syringe made for a needle or an intravenous line.", p)

# 5. sublingual and buccal
p = [text(480, 38, "Under the tongue, or between cheek and gum", 24, bold=True)]
def mouth(cx, cy):
    q = [path(f"M{cx-150},{cy} Q{cx-70},{cy-110} {cx},{cy-82} Q{cx+70},{cy-110} {cx+150},{cy} Q{cx+80},{cy+112} {cx},{cy+112} Q{cx-80},{cy+112} {cx-150},{cy} z", PINK, PINKD, 4),
         path(f"M{cx-122},{cy} Q{cx-60},{cy-70} {cx},{cy-60} Q{cx+60},{cy-70} {cx+122},{cy} Q{cx+70},{cy+84} {cx},{cy+84} Q{cx-70},{cy+84} {cx-122},{cy} z", "#6E2B28", PINKD, 3)]
    q += [path(f"M{cx-96},{cy-26} Q{cx},{cy-76} {cx+96},{cy-26} Q{cx+60},{cy-34} {cx},{cy-38} Q{cx-60},{cy-34} {cx-96},{cy-26} z", "#ffffff", GREY, 2)]
    for d in (-60, -32, 0, 32, 60): q.append(line(cx + d, cy - 52 + abs(d) * .25, cx + d, cy - 37 + abs(d) * .08, GREY, 1.5))
    return q
p += [rect(30, 60, 440, 320, PALE), text(250, 90, "Sublingual (SL)", 21, bold=True)]
p += mouth(250, 205)
p += [path("M178,262 Q176,196 226,186 Q250,180 274,186 Q324,196 322,262 Q250,284 178,262 z", "#E58C86", PINKD, 3), path("M250,206 L250,252", "none", PINKD, 3), path("M214,206 q-10,24 -6,44 M286,206 q10,24 6,44", "none", "#7C6AA8", 3),
      ell(226, 266, 13, 7, "#ffffff", NAVY, 3), line(120, 336, 220, 274, GREY, 2), text(250, 356, "Tongue up: tablet on the floor of the mouth", 18, bold=True)]
p += [rect(490, 60, 440, 320, PALE), text(710, 90, "Buccal", 21, bold=True)]
p += mouth(710, 205)
p += [path("M640,262 Q636,208 710,206 Q784,208 780,262 Q710,288 640,262 z", "#E58C86", PINKD, 3), line(710, 220, 710, 262, PINKD, 2)]
p += [path("M800,212 q14,20 -6,44", "none", GUM, 12), ell(826, 226, 8, 13, "#ffffff", NAVY, 3), path("M828,178 q40,44 4,92", "none", PINKD, 4), text(710, 356, "Tablet between the cheek and the gum", 18, bold=True), line(872, 326, 832, 240, GREY, 2)]
p += [text(480, 410, "Let it dissolve. Do not chew it, crush it or swallow it whole.", 20, RED, bold=True)]
save("cns12/cns12_sublingual.svg", 960, 430, "Sublingual and buccal placement", "Two drawings of an open mouth. Left, sublingual: the tongue is lifted and a small tablet lies under it, on the floor of the mouth, where veins are close to the surface. Right, buccal: a tablet sits between the cheek and the gum. Let it dissolve. Do not chew it, crush it or swallow it whole.", p)

# 6. patch
p = [text(480, 38, "Changing a patch: old one off first", 24, bold=True)]
T = [("1. Remove and fold", ["Sticky sides together,", "then into the secure", "container"]), ("2. New, flat, dry site", ["Clean with water only for", "opioid patches. Clip hair,", "do not shave"]), ("3. Press flat", ["Palm of the hand,", "30 seconds for fentanyl,", "edges sealed"]), ("4. Record", ["Date, time and site on", "the MAR; label the patch", "as policy says"])]
for i, (h, ls) in enumerate(T):
    x = 24 + i * 232
    p += [rect(x, 60, 216, 318, PALE), text(x + 108, 92, h, 19, bold=True), text(x + 108, 306, ls, 17)]
# 1 folded patch
p += [path("M86,206 L178,206 L150,150 L58,150 z", "#F0DDB8", NAVY, 3), path("M58,150 L150,150 L178,206 q-20,-44 -46,-46 L70,168 z", "#E5C78E", NAVY, 2), path("M196,150 q26,40 -8,70", "none", GREEN, 4, 'marker-end="url(#a2F6B4F)"'), text(132, 250, "never cut it", 18, RED, bold=True), text(132, 272, "find every old patch", 18, RED, bold=True)]
# 2 back with sites
p += [path("M300,274 q-12,-90 10,-134 q16,-16 34,-18 l0,-14 h40 l0,14 q18,2 34,18 q22,44 10,134 z", SKIN, SKINL, 3), line(364, 136, 364, 262, SKINL, 2),
      rect(316, 148, 32, 28, "none", RED, 4, 3), line(318, 150, 346, 174, RED, 3), line(346, 150, 318, 174, RED, 3), rect(380, 148, 32, 28, "#F0DDB8", GREEN, 4, 4), text(330, 196, "old", 16, "#ffffff", bold=True), text(396, 196, "new", 16, "#ffffff", bold=True)]
# 3 hand pressing
p += [rect(500, 214, 192, 46, SKIN, SKINL, 10, 3), rect(556, 203, 80, 11, "#F0DDB8", NAVY, 3, 2), path("M552,200 q-6,-22 14,-26 h52 q36,0 58,-22 l18,22 q-26,30 -62,30 h-74 q-6,0 -6,-4 z", "#8D5A3B", "#5E3A25", 3), arrow(596, 130, 596, 162, GREEN, 4), text(596, 122, "press", 18, GREEN, bold=True)]
# 4 record
p += [rect(752, 122, 152, 138, "#ffffff", NAVY, 6, 3), text(828, 146, "Patch record", 17, bold=True), text(764, 172, ["On: 0900, Feb 4", "Site: R upper back", "Off: ________", "Witness: ____"], 16, anchor="start")]
p += [text(480, 410, "No heat on the patch, ever. After an opioid patch, rinse your hands with water only.", 20, RED, bold=True)]
save("cns12/cns12_patch.svg", 960, 430, "Changing a transdermal patch", "Four panels. 1: remove the old patch and fold it with the sticky sides together, then put it into the secure container; never cut it, and find every old patch. 2: choose a new, flat, dry site; clean with water only for opioid patches; clip hair, do not shave. 3: press flat with the palm, 30 seconds for fentanyl, edges sealed. 4: record the date, time and site on the MAR, and label the patch as policy says. No heat on the patch. After an opioid patch, rinse your hands with water only.", p)

# 7. eye
p = [text(480, 38, "Into the lower pouch, then close and press", 24, bold=True)]
p += [rect(30, 60, 440, 340, PALE), text(250, 90, "1. One drop into the pouch (side view)", 19, bold=True)]
p += [ell(270, 244, 84, 84, "#ffffff", NAVY, 3), path("M214,181 Q176,206 176,244 Q176,282 214,307 Q200,276 200,244 Q200,212 214,181 z", "#BFD6E8", NAVY, 3), path("M212,210 Q202,244 212,278", "none", "#5B3A1E", 8),
      path("M256,148 Q208,150 190,184 Q186,196 198,194 Q214,172 256,161 z", SKIN, SKINL, 3), path("M262,348 Q188,346 136,302 Q128,292 140,289 Q156,294 178,311 Q214,334 262,338 z", SKIN, SKINL, 3)]
p += [path("M138,293 q-14,4 -22,14", "none", HAIR, 3), drop(154, 226, 1),
      group("translate(154 150) rotate(0)", [path("M-9,60 L9,60 L14,38 H-14 z", "#ffffff", NAVY, 3), rect(-26, -34, 52, 72, BOTTLE, NAVY, 8, 3), text(0, 8, "EYE", 17, bold=True)]), arrow(116, 322, 110, 354, GREEN, 4), text(60, 384, "gently pull the lower lid down", 17, GREEN, "start", True)]
p += [text(392, 130, ["Tip close,", "never", "touching"], 17, RED, bold=True), line(350, 142, 170, 204, RED, 2)]
p += [rect(490, 60, 440, 340, PALE), text(710, 90, "2. Close the eye, press the inner corner", 19, bold=True)]
p += [path("M560,210 Q640,172 730,206", "none", HAIR, 9), path("M570,262 Q650,300 736,258", "none", SKINL, 5), path("M570,262 Q650,226 736,258 Q650,300 570,262 z", SKIN, SKINL, 3), path("M590,274 l-6,12 M620,282 l-4,13 M652,284 l0,13 M684,280 l4,13 M712,271 l7,11", "none", HAIR, 3)]
p += [path("M800,130 Q792,250 776,300 Q768,336 806,344 Q842,350 862,336", "none", SKINL, 5), path("M744,262 q16,10 12,34 q-2,26 14,40", "none", DROP, 6, 'stroke-dasharray="9 7"'), ell(748, 258, 9, 9, RED, "#ffffff", 2)]
p += [path("M716,396 Q706,330 734,270 Q744,256 758,268 Q766,276 760,292 Q748,340 766,396 z", "#8D5A3B", "#5E3A25", 3), text(866, 190, ["The tear duct", "drains to the", "nose and", "throat"], 17, "#2F5F86", bold=True), line(836, 262, 770, 312, "#2F5F86", 2)]
save("cns12/cns12_eye.svg", 960, 420, "Where an eye drop goes", "Left, side view of the eye: the lower lid is pulled gently down to make a pouch, and one drop falls from a bottle into the pouch. The tip is close but never touches. Right: the eye is closed, and a finger presses on the inner corner beside the nose, over the tear duct that drains to the nose and throat.", p)

# 8. ear
p = [text(480, 38, "Straighten the ear canal", 24, bold=True)]
def ear(x0, head, sub, adult):
    q = [rect(x0, 60, 440, 336, PALE), text(x0 + 220, 90, head, 20, bold=True), text(x0 + 220, 376, sub, 18, GREEN, bold=True)]
    cx, cy = x0 + 110, 226
    q += [path(f"M{cx+16},{cy+88} Q{cx-6},{cy+104} {cx-24},{cy+84} Q{cx-34},{cy+48} {cx-58},{cy+10} Q{cx-86},{cy-70} {cx-24},{cy-98} Q{cx+34},{cy-112} {cx+38},{cy-44} Q{cx+38},{cy-22} {cx+26},{cy-14} L{cx+26},{cy+18} Q{cx+34},{cy+60} {cx+16},{cy+88} z", SKIN, SKINL, 4),
          path(f"M{cx+18},{cy-66} Q{cx-30},{cy-84} {cx-38},{cy-36} Q{cx-38},{cy} {cx-14},{cy+24}", "none", SKINL, 4)]
    if adult:
        q += [path(f"M{cx+24},{cy-16} Q{cx+80},{cy-42} {cx+130},{cy-22} Q{cx+170},{cy-8} {cx+206},{cy+8}", "none", SKINL, 4), path(f"M{cx+24},{cy+20} Q{cx+84},{cy-6} {cx+128},{cy+16} Q{cx+164},{cy+34} {cx+198},{cy+46}", "none", SKINL, 4),
              path(f"M{cx+208},{cy+4} Q{cx+190},{cy+28} {cx+196},{cy+50}", "none", RED, 6), path(f"M{cx-20},{cy-64} Q{cx-44},{cy-84} {cx-58},{cy-104}", "none", GREEN, 6, 'marker-end="url(#a2F6B4F)"')]
        q += [text(x0 + 336, 304, "ear drum", 17, RED, bold=True), text(x0 + 258, 166, "curved canal", 17, SKINL, bold=True)]
    else:
        q += [path(f"M{cx+24},{cy-14} Q{cx+80},{cy+4} {cx+132},{cy-18}", "none", SKINL, 4), path(f"M{cx+24},{cy+16} Q{cx+80},{cy+36} {cx+128},{cy+18}", "none", SKINL, 4), path(f"M{cx+136},{cy-22} Q{cx+120},{cy} {cx+126},{cy+22}", "none", RED, 6),
              path(f"M{cx-12},{cy+66} Q{cx-30},{cy+92} {cx-46},{cy+112}", "none", GREEN, 6, 'marker-end="url(#a2F6B4F)"'), text(x0 + 266, 290, "ear drum", 17, RED, bold=True), text(x0 + 224, 180, "shorter canal", 17, SKINL, bold=True)]
    return q
p += ear(30, "Adults, and children over 3 years", "Pull the top of the ear up and back", True) + ear(490, "Children under 3 years", "Pull the ear lobe down and back", False)
p += [text(480, 424, "The age limit differs between sources. Follow your agency’s policy.", 18, GREY)]
save("cns12/cns12_ear.svg", 960, 444, "Straightening the ear canal", "Two drawings of an ear with the canal leading to the ear drum. Left, adults and children over 3 years: the canal is curved, and the top of the ear is pulled up and back. Right, children under 3 years: the canal is shorter, and the ear lobe is pulled down and back. The age limit differs between sources, so follow agency policy.", p)

# 9. nose
p = [text(480, 38, "Aim away from the middle of the nose", 24, bold=True)]
p += [rect(30, 60, 560, 350, PALE)]
p += [path("M186,168 Q226,146 262,168 M358,168 Q394,146 434,168", "none", HAIR, 6), path("M184,198 Q224,176 260,198 Q224,216 184,198 z M360,198 Q396,176 436,198 Q396,216 360,198 z", "#ffffff", SKINL, 3), '<circle cx="222" cy="197" r="9" fill="#3A2A20"/><circle cx="398" cy="197" r="9" fill="#3A2A20"/>']
p += [path("M286,150 Q280,236 256,272 Q238,304 268,318 Q290,324 310,332 Q330,324 352,318 Q382,304 364,272 Q340,236 334,150", "#D9A985", SKINL, 4), ell(282, 308, 15, 9, "#4A2A22", SKINL, 2), ell(338, 308, 15, 9, "#4A2A22", SKINL, 2), line(310, 190, 310, 322, RED, 6)]
p += [text(310, 100, "septum", 18, RED, bold=True), line(310, 108, 310, 184, RED, 2)]
p += [arrow(280, 298, 246, 218, GREEN, 5), arrow(340, 298, 374, 218, GREEN, 5), text(110, 250, ["toward the", "outer side"], 18, GREEN, bold=True), text(508, 250, ["toward the", "outer side"], 18, GREEN, bold=True)]
p += [path("M270,332 L288,320 L306,388 L282,396 z", "#ffffff", NAVY, 3), text(176, 366, ["right nostril:", "left hand"], 18, bold=True), text(440, 366, ["left nostril:", "right hand"], 18, bold=True)]
p += [rect(612, 60, 318, 350, "#ffffff")]
y = 96
for s, c in (("Blow the nose gently", NAVY), ("Sit up, head slightly forward", NAVY), ("Tip just inside, not touching", NAVY), ("Opposite hand", NAVY), ("Aim up and out", GREEN), ("Spray, with a gentle breath in", NAVY), ("No hard sniff", RED), ("Wipe the tip, put on the cap", NAVY)):
    p.append(text(632, y + 6, "• " + s, 18, c, "start", True)); y += 40
save("cns12/cns12_nose.svg", 960, 430, "Direction of a nasal spray", "Front view of the nose. The septum is marked in red in the middle. Green arrows from each nostril point up and toward the outer side, away from the septum. Use the left hand for the right nostril and the right hand for the left nostril. List: blow the nose gently; sit up, head slightly forward; tip just inside, not touching; opposite hand; aim up and out; spray, with a gentle breath in; no hard sniff; wipe the tip and put on the cap.", p)

# 10. MDI with spacer
p = [text(480, 38, "Metered-dose inhaler with a spacer: one puff at a time", 24, bold=True)]
S = [("Shake", ["5 or 6 times, before", "every puff"]), ("Breathe out", ["normally, away from", "the spacer"]), ("Seal and press once", ["lips around the", "mouthpiece"]), ("Breathe in slowly", ["about 5 seconds;", "no whistle"]), ("Hold", ["10 seconds,", "or as long as they can"]), ("Wait, then repeat", ["30 to 60 seconds", "between puffs"])]
def mdi(x, y): return [path(f"M{x},{y} v54 h-30 v22 h52 v-76 z", "#7FB2D6", NAVY, 3), rect(x + 2, y - 22, 18, 24, "#E8E8E8", NAVY, 3, 3)]
def spacer(x, y): return [rect(x, y, 78, 34, "#F4F8FB", NAVY, 8, 3), path(f"M{x},{y+9} h-18 v16 h18", "#F4F8FB", NAVY, 3)]
def face(x, y): return [path(f"M{x-66},{y+64} Q{x-84},{y-50} {x-20},{y-58} Q{x+18},{y-58} {x+20},{y-22} L{x+34},{y+4} L{x+20},{y+10} L{x+22},{y+20} L{x+16},{y+26} L{x+20},{y+36} Q{x+18},{y+50} {x-8},{y+50} L{x-10},{y+64}", SKIN, SKINL, 3), path(f"M{x-70},{y+30} Q{x-96},{y-74} {x-18},{y-66} Q{x+16},{y-64} {x+14},{y-44} Q{x-20},{y-48} {x-26},{y-14} Q{x-40},{y+14} {x-44},{y+30} z", HAIR, HAIR, 2), '<circle cx="%d" cy="%d" r="4" fill="#222"/>' % (x + 8, y - 14)]
for i, (h, ls) in enumerate(S):
    x, y = 30 + (i % 3) * 306, 60 + (i // 3) * 246
    p += [rect(x, y, 288, 232, PALE), num(x + 28, y + 28, i + 1), text(x + 160, y + 36, h, 20, bold=True), text(x + 144, y + 196, ls, 18)]
p += mdi(176, 138) + [path("M128,140 q-14,24 0,48 M112,132 q-20,32 0,64 M222,140 q14,24 0,48 M238,132 q20,32 0,64", "none", GREEN, 4)]
p += face(440, 176) + [arrow(480, 200, 560, 200, "#1E3A5F", 4), text(526, 188, "out", 17, bold=True)]
p += face(744, 176) + spacer(786, 186) + [path("M884,140 v44 h-20 v20 h40 v-64 z", "#7FB2D6", NAVY, 3), rect(885, 120, 18, 22, "#E8E8E8", NAVY, 3, 3)]
p += face(130, 424) + spacer(172, 434) + [path("M270,388 v44 h-20 v20 h40 v-64 z", "#7FB2D6", NAVY, 3), rect(271, 368, 18, 22, "#E8E8E8", NAVY, 3, 3), arrow(240, 451, 182, 451, GREEN, 5)]
p += [ell(480, 416, 50, 50, "#ffffff", NAVY, 4), line(480, 416, 480, 380, NAVY, 5), line(480, 416, 504, 430, NAVY, 4), text(480, 452, "10 s", 18, GREEN, bold=True)]
p += [ell(742, 416, 46, 46, "#ffffff", NAVY, 4), line(742, 416, 742, 382, NAVY, 5), line(742, 416, 742, 448, GREEN, 4), path("M812,438 q42,-58 72,-10 M884,428 l4,-22 M884,428 l-22,-4", "none", GREEN, 5)]
p = [s for s in p if s]
p += [rect(30, 560, 900, 46, OK, GREEN), text(480, 590, "After a corticosteroid: rinse, gargle and spit", 20, GREEN, bold=True)]
save("cns12/cns12_mdi.svg", 960, 622, "Using a metered-dose inhaler with a spacer", "Six steps. 1: shake 5 or 6 times, before every puff. 2: breathe out normally, away from the spacer. 3: seal the lips around the mouthpiece and press once. 4: breathe in slowly, about 5 seconds, with no whistle. 5: hold for 10 seconds, or as long as they can. 6: wait 30 to 60 seconds between puffs, then repeat. After a corticosteroid, rinse, gargle and spit.", p)

# 11. vaginal medication: direction
p = [text(480, 38, "Vaginal medication: follow the back wall", 24, bold=True)]
p += [rect(30, 60, 560, 350, PALE), text(52, 92, "front", 18, GREY, "start", True), text(568, 92, "back", 18, GREY, "end", True)]
p += [path("M120,130 Q96,250 150,330 Q176,360 214,352", "none", SKINL, 4), path("M500,120 Q536,230 500,300 Q470,350 400,368", "none", SKINL, 4)]
p += [ell(206, 222, 58, 42, "#F3E3B3", "#8A6D1B", 3), text(206, 228, "bladder", 17, "#5E4A10", bold=True), path("M222,262 Q240,310 236,352", "none", "#8A6D1B", 6)]
p += [path("M322,190 Q300,120 246,118 Q206,120 214,156 Q240,180 290,196 z", PINK, PINKD, 3), text(262, 156, "uterus", 17, "#6E2B28", bold=True)]
p += [path("M348,186 Q318,262 272,356", "none", PINKD, 26), path("M348,186 Q318,262 272,356", "none", "#F6D9D5", 18)]
p += [path("M452,120 Q470,210 420,276 Q390,316 382,366", "none", "#8B5E3C", 30), path("M452,120 Q470,210 420,276 Q390,316 382,366", "none", "#E9CDB0", 22), text(446, 98, "rectum", 17, "#5E3A25", bold=True)]
p += [group("translate(338 222) rotate(22)", [ell(0, 0, 9, 17, "#ffffff", NAVY, 3)]), path("M262,392 Q296,320 320,262", "none", GREEN, 5, 'marker-end="url(#a2F6B4F)"'), text(60, 388, "toward the lower back", 18, GREEN, "start", True)]
p += [line(356, 216, 392, 150, GREY, 2), text(372, 136, "medication", 17, bold=True)]
p += [rect(612, 60, 318, 350, "#ffffff")]
y = 96
for s, c in (("Offer: can the client do it?", GREEN), ("Empty the bladder first", NAVY), ("On the back, knees bent", NAVY), ("Gloves and water-based gel", NAVY), ("Along the back wall", NAVY), ("As far as is comfortable", NAVY), ("Resistance or pain: stop", RED), ("Stay lying down after", NAVY)):
    p.append(text(632, y + 6, "• " + s, 18, c, "start", True)); y += 40
save("cns12/cns12_vaginal.svg", 960, 430, "Direction for a vaginal medication", "Side view of the pelvis with the bladder at the front, the uterus above, the vagina in the middle and the rectum behind. A green arrow shows the medication moving along the back wall of the vagina, toward the lower back. List: offer, can the client do it; empty the bladder first; on the back, knees bent; gloves and water-based gel; along the back wall; as far as is comfortable; resistance or pain, stop; stay lying down after.", p)
