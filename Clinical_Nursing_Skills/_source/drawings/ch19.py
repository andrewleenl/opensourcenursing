"""Original drawings for Chapter 19: python drawings\\ch19.py"""
from svgkit import *

OK, BLUE, AMBER, AMBT = "#EAF3EE", "#2C6E9B", "#8A5A00", "#FFF6E0"
SKIN, SKIN_D, SHIRT, PANTS, HAIR = "#EBC3A0", "#8D5A3B", "#5B8DB8", "#3F5873", "#3A2A20"
def line(x1, y1, x2, y2, c=NAVY, sw=3, dash=""): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
def path(d, fill="none", stroke=NAVY, sw=3, extra=""): return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"{extra}/>'
def circle(x, y, r, fill, stroke=NAVY, sw=3): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def ell(x, y, rx, ry, fill, stroke=NAVY, sw=3): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def title(s): return text(480, 38, s, 24, bold=True)
def num(x, y, n, c=NAVY): return circle(x, y, 18, c, c) + text(x, y + 7, str(n), 20, "#FFFFFF", bold=True)
def group(tr, parts): return f'<g transform="{tr}">' + "".join(parts) + "</g>"
def limb(pts, c, w): return path("M" + " L".join(f"{x},{y}" for x, y in pts), "none", c, w)
def head(x, y, r=20, hair="up"):
    h = {"up": f"M{x-r},{y} A{r},{r} 0 0 1 {x+r},{y} Q{x},{y-r*0.7} {x-r},{y} Z", "left": f"M{x},{y-r} A{r},{r} 0 0 0 {x},{y+r} Q{x-r*0.7},{y} {x},{y-r} Z"}[hair]
    return circle(x, y, r, SKIN, SKIN_D, 3) + path(h, HAIR, HAIR, 1)

# 1. chain of survival
p = [title("One chain of survival, for every age and every setting")]
links = [("Recognize", "and call"), ("High-quality", "CPR"), ("Defibrillation", "(AED)"), ("Advanced", "resuscitation"), ("Care after", "the arrest"), ("Recovery and", "survivorship")]
for i in range(6): p.append(ell(100 + i * 152, 160, 88, 66, "none", NAVY if i > 2 else RED, 9))
for i, (a, b) in enumerate(links):
    x = 100 + i * 152
    p += [num(x, 84, i + 1, NAVY if i > 2 else RED), text(x + (5 if i == 5 else 0), 157, [a, b], 17, NAVY if i > 2 else RED, bold=True)]
p += [rect(24, 252, 912, 60, OK, GREEN), text(480, 289, "Before the chain: prevention and preparedness. See the decline, call early, know where the cart is.", 18.5, GREEN, bold=True)]
p += [text(480, 346, "Links 1, 2 and 3 (red) are yours. They start before anyone else arrives.", 19, RED, bold=True)]
save("cns19/cns19_chain.svg", 960, 366, "The single chain of survival, 2025", "Six linked rings. 1, recognize and call. 2, high-quality CPR. 3, defibrillation with an AED. 4, advanced resuscitation. 5, care after the arrest. 6, recovery and survivorship. A bar under the chain reads: before the chain, prevention and preparedness. Links 1, 2 and 3 are red: they start before anyone else arrives.", p)

# 2. ladder of escalation
p = [title("How fast, and who? Four levels of calling for help")]
rows = [("Something is changing", "NEWS2 of 1 to 4, or a small worry", "Tell the RN or nurse in charge. Check more often.", GREEN, OK),
        ("Urgent review now", "NEWS2 of 5 or 6, or 3 points in one sign", "Call the prescriber. Check at least every hour. Ask: sepsis?", AMBER, AMBT),
        ("Rapid response team", "NEWS2 of 7 or more, or any team criterion, or you are very worried", "Call the team number. Stay. Monitor without a break.", RED, TINT),
        ("Code blue", "Unresponsive and not breathing normally", "Call the code. Start CPR. Get the AED.", "#FFFFFF", RED)]
p = [title("How fast, and who? Four levels of calling for help")]
for i, (h, s, d, c, f) in enumerate(rows):
    y = 62 + i * 112; tc = "#FFFFFF" if f == RED else NAVY
    p += [rect(30, y, 900, 100, f, RED if f == RED else c), text(50, y + 58, h, 22, c, "start", True), text(316, y + 42, s, 18, tc, "start"), text(316, y + 74, d, 18, tc, "start", True)]
p += [text(480, 532, "You may skip a level at any time. Nobody needs permission to call the team or the code.", 19, RED, bold=True)]
save("cns19/cns19_ladder.svg", 960, 552, "Four levels of calling for help", "Four rows, from least to most urgent. 1, something is changing: NEWS2 of 1 to 4 or a small worry; tell the RN or nurse in charge and check more often. 2, urgent review now: NEWS2 of 5 or 6, or 3 points in one sign; call the prescriber, check at least every hour and ask about sepsis. 3, rapid response team: NEWS2 of 7 or more, or any team criterion, or you are very worried; call the team number, stay, and monitor without a break. 4, code blue: unresponsive and not breathing normally; call the code, start CPR and get the AED. You may skip a level at any time.", p)

# 3. roles at the bedside
p = [title("Who stands where: one job each, said out loud")]
p += [rect(330, 120, 300, 340, "#FFFFFF", NAVY, 14, 4), rect(400, 132, 160, 62, "#DDE7F1", GREY, 14, 2), circle(480, 176, 34, SKIN, SKIN_D, 3), path("M430,222 Q480,206 530,222 L524,360 L514,444 H446 L436,360 Z", SHIRT, NAVY, 3), ell(480, 268, 24, 16, SKIN, SKIN_D, 3)]
roles = [(480, 88, 230, 40, "Airway and breaths", None), (172, 228, 270, 84, "Compressor", "Changes every 2 minutes"), (788, 228, 270, 84, "AED or defibrillator", "Also the next compressor"),
         (172, 350, 270, 84, "Medications, IV", "Reads every order back"), (788, 350, 270, 84, "Recorder", "Says the time out loud"), (480, 506, 300, 62, "Team leader", "Stands back, sees everything")]
for x, y, w, h, a, b in roles:
    lead = a == "Team leader"
    p += [rect(x - w / 2, y - h / 2, w, h, NAVY if lead else PALE, NAVY), text(x, y + 7 if not b else y - 5, a, 19, "#FFFFFF" if lead else NAVY, bold=True)] + ([text(x, y + 21, b, 17, "#FFFFFF" if lead else NAVY)] if b else [])
p += [arrow(310, 250, 440, 264, RED), arrow(650, 250, 548, 250, RED)]
p += [rect(36, 468, 250, 78, OK, GREEN), text(161, 500, "Family support", 19, GREEN, bold=True), text(161, 526, "One person, beside them", 17)]
p += [rect(674, 468, 250, 78, OK, GREEN), text(799, 500, "Door and other clients", 19, GREEN, bold=True), text(799, 526, "Clear space, guide the team", 17)]
save("cns19/cns19_roles.svg", 960, 564, "Roles around the bed at a resuscitation", "A bed seen from above with a client on it. At the head: airway and breaths. On the left: the compressor, who changes every 2 minutes, and the medication nurse, who reads every order back. On the right: the AED or defibrillator, who is also the next compressor, and the recorder, who says the time out loud. At the foot: the team leader, who stands back and sees everything. Two more people: family support, and one for the door and the other clients.", p)

# 4. BLS sequence
p = [title("Adult basic life support for nurses")]
S = [("Safe?", ["Look around. Gloves."], PALE, NAVY), ("Unresponsive?", ["Tap the shoulders.", "Shout: “Are you OK?”"], PALE, NAVY), ("Call", ["Code button, or 911.", "Send for the AED."], TINT, RED),
     ("Breath, pulse", ["Both, 10 seconds at most.", "Gasping is not breathing."], PALE, NAVY)]
for i, (h, t, f, c) in enumerate(S):
    x = 24 + i * 232
    p += [rect(x, 62, 216, 128, f, c), num(x + 26, 90, i + 1, c), text(x + 52, 97, h, 18 if len(h) > 15 else 19, c, "start", True), text(x + 108, 138, t, 16.5, lead=1.4)]
    if i < 3: p.append(arrow(x + 217, 126, x + 231, 126))
B = [(24, "Breathing normally, pulse", ["Recovery position if it is safe.", "Watch the breathing."], GREEN, OK), (332, "Pulse, not breathing normally", ["1 breath every 6 seconds.", "Check the pulse every 2 minutes.", "Opioid possible? Naloxone."], AMBER, AMBT), (640, "No pulse, or not sure", ["Start CPR now.", "Use the AED as soon as it comes.", "Opioid possible? Naloxone too."], RED, TINT)]
p += [path("M828,190 V216 H178 M486,216 V216 M792,216", "none", NAVY, 3)]
for x, h, t, c, f in B:
    p += [arrow(x + 148, 216, x + 148, 240, NAVY), rect(x, 242, 296, 138, f, c), text(x + 148, 272, h, 18.5, c, bold=True), text(x + 148, 304, t, 17, lead=1.45)]
p += [rect(24, 400, 912, 132, RED, RED), text(480, 434, "CPR: 30 compressions, then 2 breaths", 23, "#FFFFFF", bold=True)]
p += [text(480, 468, "100 to 120 a minute   •   at least 5 cm, not more than 6 cm   •   full recoil", 19, "#FFFFFF"), text(480, 502, "Pauses under 10 seconds   •   change compressor every 2 minutes   •   each breath 1 second, chest just rises", 18, "#FFFFFF")]
save("cns19/cns19_bls.svg", 960, 550, "Adult basic life support sequence", "Four boxes in a row. 1, is it safe? 2, unresponsive? Tap and shout. 3, call: shout, press the code button or call 911, and send for the AED. 4, check breathing and pulse together, for at most 10 seconds; gasping is not breathing. Three results follow. Breathing normally with a pulse: recovery position if it is safe, and watch the breathing. Pulse but not breathing normally: 1 breath every 6 seconds, check the pulse every 2 minutes, and naloxone if an opioid is possible. No pulse or not sure: start CPR and use the AED as soon as it comes. CPR is 30 compressions then 2 breaths, 100 to 120 a minute, at least 5 cm and not more than 6 cm, full recoil, pauses under 10 seconds, change compressor every 2 minutes, each breath 1 second.", p)

# 5. hand position and depth
p = [title("Where to push, and how far")]
p += [rect(24, 60, 440, 420, PALE), text(244, 92, "Lower half of the breastbone", 20, bold=True)]
p += [path("M214,112 C214,138 206,150 176,158 C128,170 104,184 96,232 L92,300 M274,112 C274,138 282,150 312,158 C360,170 384,184 392,232 L396,300 M138,250 C134,320 142,390 148,440 H340 C346,390 354,320 350,250", "none", SKIN_D, 4)]
p += [rect(230, 172, 28, 140, "#FFFFFF", NAVY, 10, 3), path("M236,312 L244,336 L252,312 Z", "#FFFFFF", NAVY, 3)]
for i in range(6):
    y = 184 + i * 22
    p += [path(f"M230,{y} C200,{y-8} 168,{y+4} {156-i*2},{y+34}", "none", GREY, 3), path(f"M258,{y} C288,{y-8} 320,{y+4} {332+i*2},{y+34}", "none", GREY, 3)]
p += [ell(244, 276, 34, 26, RED, RED, 2), text(244, 283, "heel", 18, "#FFFFFF", bold=True), text(244, 366, "Keep off the soft tip", 17), text(244, 388, "and off the ribs.", 17), text(244, 462, "Other hand on top, fingers laced and lifted.", 17, bold=True)]
p += [rect(484, 60, 452, 420, PALE), text(710, 92, "In a bed", 20, bold=True)]
p += [rect(500, 400, 420, 44, "#C9D6E3", NAVY, 8, 3), text(710, 428, "Mattress: press the CPR release", 17), rect(540, 382, 340, 16, AMBER, AMBER, 3, 1), text(710, 470, "Board under the back, if you use one (brown)", 17, AMBER, bold=True)]
p += [path("M540,380 V318 Q620,268 690,300 Q710,318 730,300 Q800,268 880,318 V380 Z", SKIN, SKIN_D, 4), path("M560,296 Q710,236 860,296", "none", SKIN_D, 3, ' stroke-dasharray="8 7"')]
p += [path("M690,130 L700,262 M730,130 L720,262", "none", SKIN_D, 26), path("M690,130 L700,262 M730,130 L720,262", "none", SKIN, 20), ell(710, 284, 40, 22, SKIN, SKIN_D, 3)]
p += [arrow(624, 150, 624, 236, RED, 6), text(560, 180, ["Straight", "arms"], 17, RED, bold=True), line(742, 266, 800, 266, RED, 3), line(742, 306, 800, 306, RED, 3), arrow(786, 282, 786, 268, RED, 3), arrow(786, 290, 786, 304, RED, 3), text(806, 252, "5 to 6 cm", 20, RED, "start", True), text(866, 180, ["Let the chest", "come all the", "way back up"], 17, GREEN, bold=True)]
save("cns19/cns19_hands.svg", 960, 496, "Hand position and compression depth", "Left: a chest from the front with the breastbone and ribs. A red oval marks the heel of the hand on the lower half of the breastbone, above the soft tip. The other hand goes on top, fingers laced and lifted. Right: a chest from the side on a bed. Straight arms push the chest down 5 to 6 centimetres, and the chest must come all the way back up. A board may lie under the back. Press the CPR release to firm up the mattress.", p)

# 6. pads
def torso(x, small=False, back=False):
    k = 0.8 if small else 1
    g = [path("M-26,-96 C-26,-66 -34,-56 -62,-48 C-112,-36 -128,-14 -132,40 L-92,40 C-96,90 -88,140 -84,180 H84 C88,140 96,90 92,40 L132,40 C128,-14 112,-36 62,-48 C34,-56 26,-66 26,-96 Z", "#FFFFFF", "#FFFFFF", 1), path("M-26,-96 C-26,-66 -34,-56 -62,-48 C-112,-36 -128,-14 -132,40 M26,-96 C26,-66 34,-56 62,-48 C112,-36 128,-14 132,40 M-92,28 C-96,90 -88,140 -84,180 H84 C88,140 96,90 92,28", "none", SKIN_D, 4)]
    if back: g += [line(0, -40, 0, 170, "#C9B5A5", 4, "2 12"), path("M-66,-18 L-30,-10 L-44,50 Z M66,-18 L30,-10 L44,50 Z", "none", "#C9B5A5", 3)]
    else: g += [path("M-60,-34 Q-30,-22 -8,-28 M60,-34 Q30,-22 8,-28", "none", "#B99", 4), circle(-44, 48, 5, "#D9A58C", "#D9A58C", 1), circle(44, 48, 5, "#D9A58C", "#D9A58C", 1)]
    return g, k
p = [title("Pads on bare, dry skin")]
for x, w in ((24, 440), (484, 452)): p.append(rect(x, 60, w, 400, PALE))
p += [text(244, 92, "Adult, and child over 8 years or 25 kg", 20, bold=True), text(710, 92, "Small child: one front, one back", 20, bold=True)]
g, k = torso(0); p.append(group("translate(244 220)", g))
p += [rect(150, 194, 50, 76, RED, RED, 8), text(175, 238, "1", 24, "#FFFFFF", bold=True), rect(290, 300, 76, 50, RED, RED, 8), text(328, 333, "2", 24, "#FFFFFF", bold=True)]
p += [text(244, 426, ["1: client's right, under the collarbone", "2: client's left side, below the armpit"], 17)]
g, k = torso(0, True); p.append(group("translate(600 230) scale(.72)", g)); g, k = torso(0, True, True); p.append(group("translate(826 230) scale(.72)", g))
p += [rect(574, 232, 52, 60, RED, RED, 8), text(600, 270, "1", 24, "#FFFFFF", bold=True), rect(800, 226, 52, 60, RED, RED, 8), text(826, 264, "2", 24, "#FFFFFF", bold=True), text(600, 388, "Front", 18, bold=True), text(826, 388, "Back", 18, bold=True)]
p += [text(710, 426, ["Use child pads or the child switch. If there are none,", "use adult pads. They must not touch."], 17)]
p += [rect(24, 476, 912, 46, TINT, RED), text(480, 506, "Look first: wet skin? a patch? a pacemaker lump? oxygen close by? thick hair?", 19, RED, bold=True)]
save("cns19/cns19_pads.svg", 960, 538, "AED pad positions for adults and children", "Left: adult, or child over 8 years or 25 kilograms. Pad 1 is upright on the client's right upper chest under the collarbone. Pad 2 lies sideways on the client's left side below the armpit. Right: small child. Pad 1 is on the middle of the chest and pad 2 is on the middle of the back, and the pads do not touch. Use child pads or the child switch. If there are none, use adult pads. Check first for a wet chest, a patch, a pacemaker lump, oxygen and thick hair.", p)

# 7. choking: a short chart. The details are in Table 19.9
p = [title("Choking: can they cough, speak or breathe?")]
p += [rect(24, 58, 296, 104, OK, GREEN), text(172, 98, "Yes: mild", 23, GREEN, bold=True), text(172, 132, "\u201cKeep coughing.\u201d Stay close.", 20)]
p += [rect(340, 58, 596, 104, TINT, RED), text(638, 98, "No: severe", 23, RED, bold=True), text(638, 132, "Call for help and act now", 20)]
p += [line(638, 162, 638, 178, RED), line(172, 178, 788, 178, RED)]
C = [(24, ["Adult, or child", "over 1 year"], "5 abdominal thrusts", ""), (332, ["Late pregnancy, or your", "arms do not reach around"], "5 chest thrusts", ""), (640, ["Baby", "under 1 year"], "5 chest thrusts", "Never abdominal")]
for x, h, t, a in C:
    p += [arrow(x + 148, 178, x + 148, 202, RED), rect(x, 206, 296, 178, PALE), text(x + 148, 240, h, 21, bold=True), text(x + 148, 306, ["5 back blows, then", t], 22, RED, bold=True)]
    if a: p.append(text(x + 148, 366, a, 19, bold=True))
p += [text(480, 416, "Repeat 5 and 5 until the object comes out", 21, bold=True)]
p += [rect(24, 434, 912, 84, RED, RED), text(480, 469, "Goes limp? Start CPR with 30 compressions.", 23, "#FFFFFF", bold=True), text(480, 501, "Look in the mouth before the breaths.", 20, "#FFFFFF")]
save("cns19/cns19_choke.svg", 960, 534, "What to do when someone is choking", "Flow chart. Can the person cough, speak or breathe? Yes, mild: encourage coughing and stay close. No, severe: call for help and act now. Adult or child over 1 year: 5 back blows, then 5 abdominal thrusts. Late pregnancy, or your arms do not reach around: 5 back blows, then 5 chest thrusts. Baby under 1 year: 5 back blows, then 5 chest thrusts, never abdominal thrusts. Repeat until the object comes out. If the person goes limp: start CPR, and look in the mouth before the breaths.", p)

# 8. positions in anaphylaxis
p = [title("Position in anaphylaxis: lie down, and stay down")]
def panel(x, y, h, c, f, t): return [rect(x, y, 446, 196, f, c), text(x + 223, y + 30, h, 19, c, bold=True), text(x + 223, y + 184, t, 17)]
p += panel(24, 60, "Most people: flat, legs raised", GREEN, OK, "Blood goes back to the heart.")
p += [line(60, 206, 440, 206, GREY, 5), head(96, 184, 20, "left"), limb([(130, 188), (250, 188)], SHIRT, 34), limb([(258, 188), (330, 158), (410, 146)], PANTS, 22), rect(340, 166, 90, 38, "#FFFFFF", NAVY, 8, 3)]
p += panel(490, 60, "Hard to breathe: sit up, legs straight out", BLUE, PALE, "Breathing comes first. Not on a chair.")
p += [line(526, 206, 906, 206, GREY, 5), limb([(652, 190), (634, 152)], SHIRT, 34), head(624, 122, 18), limb([(662, 192), (820, 192)], PANTS, 22), limb([(640, 156), (672, 176), (706, 178)], SHIRT, 13), path("M606,204 L576,122", "none", NAVY, 10)]
p += panel(24, 270, "Vomiting, or limp but breathing: on the side", BLUE, PALE, "Keeps the airway clear. Check the breathing.")
p += [line(60, 416, 440, 416, GREY, 5), head(96, 394, 20, "left"), limb([(130, 396), (250, 396)], SHIRT, 36), limb([(260, 400), (330, 402), (420, 402)], PANTS, 20), limb([(260, 386), (322, 362), (356, 400)], PANTS, 20), limb([(150, 392), (132, 408), (112, 412)], SKIN, 12)]
p += panel(490, 270, "Pregnant: on the LEFT side", BLUE, PALE, "Takes the womb off the large blood vessels.")
p += [line(526, 416, 906, 416, GREY, 5), head(562, 394, 20, "left"), limb([(596, 396), (716, 396)], SHIRT, 36), ell(676, 384, 42, 32, SHIRT, SHIRT, 1), limb([(728, 400), (800, 402), (888, 402)], PANTS, 20), limb([(728, 388), (790, 366), (822, 400)], PANTS, 20)]
p += [rect(24, 482, 912, 70, TINT, RED), text(480, 510, "Do not let the person stand, walk or sit up suddenly, even if they feel better.", 20, RED, bold=True), text(480, 538, "The blood pressure can crash and the heart can stop. Move them lying down, on a stretcher.", 18)]
save("cns19/cns19_position.svg", 960, 568, "Body position in anaphylaxis", "Four panels. Most people: lie flat with the legs raised. Hard to breathe: sit up with the legs straight out, not on a chair. Vomiting, or limp but breathing: on the side, to keep the airway clear. Pregnant: on the left side, to take the womb off the large blood vessels. A red bar warns: do not let the person stand, walk or sit up suddenly, even if they feel better. Death can follow within seconds. Move them lying down on a stretcher.", p)

# 9. auto-injector
p = [title("Auto-injector with a blue cap and an orange tip")]
def pen(cap=True, ext=False):
    g = [rect(-14, -74, 28, 120, "#F4F1E6", NAVY, 5, 3), rect(-14, -40, 28, 56, "#F3D34A", NAVY, 0, 2), path("M-11,46 H11 L8,78 H-8 Z" if not ext else "M-11,46 H11 V104 H-11 Z", "#E8731C", NAVY, 3)]
    return g + ([rect(-11, -94, 22, 20, "#1F6FB5", NAVY, 4, 3)] if cap else [])
X = [24, 332, 640]
H = ["Blue to the sky: pull off", "Orange to the thigh: push", "Take it out, note the time"]
T = [["Hold it in your fist. Pull the blue", "cap straight up. Keep your thumb", "and fingers off both ends."], ["Middle of the outer thigh, at 90°.", "Through clothing if needed. Push", "until it pops. Hold for 3 seconds."], ["The orange cover slides over the", "needle. Say the time out loud. Give", "the used pen to the paramedics."]]
for i, x in enumerate(X): p += [rect(x, 60, 296, 420, PALE), num(x + 28, 92, i + 1), text(x + 54, 99, H[i], 18, anchor="start", bold=True), text(x + 148, 410, T[i], 17, lead=1.4)]
p += [group("translate(172 270) scale(1.25)", pen(False) + [rect(-11, -116, 22, 20, "#1F6FB5", NAVY, 4, 3)]), arrow(228, 176, 228, 126, RED, 5)]
p += [path("M478,180 H626 V352 H478 Q454,266 478,180 Z", PANTS, NAVY, 3), text(566, 262, ["outer", "thigh"], 18, "#FFFFFF", bold=True), group("translate(400 268) rotate(-90) scale(.84)", pen(False)), arrow(350, 214, 440, 214, RED, 5), text(396, 344, "3 seconds", 20, RED, bold=True)]
p += [group("translate(730 250) scale(1.15)", pen(False, True)), circle(842, 240, 58, "#FFFFFF", NAVY, 5), line(842, 240, 842, 200, NAVY, 5), line(842, 240, 870, 254, NAVY, 5), text(842, 334, ["No better in 5 min?", "Give another"], 17, RED, bold=True)]
save("cns19/cns19_pen.svg", 960, 496, "Using an epinephrine auto-injector", "Three panels. 1, blue to the sky: hold the auto-injector in your fist, pull the blue cap straight up, and keep your thumb and fingers off both ends. 2, orange to the thigh: push against the middle of the outer thigh at 90 degrees, through clothing if needed, until it pops, and hold for 3 seconds. 3, take it out and note the time: the orange cover slides over the needle; give the used pen to the paramedics. If no better in 5 minutes, give another.", p)

# 10. epinephrine timeline
p = [title("After the first dose: the next hours")]
p += [line(60, 150, 900, 150, NAVY, 6)]
for x, a, c in ((90, "0 min", RED), (270, "5 min", RED), (450, "10 min", RED), (640, "Hours", NAVY), (860, "Up to 48 h", NAVY)): p += [circle(x, 150, 13, c, c), text(x, 116, a, 20, c, bold=True)]
D = [(20, 168, RED, TINT, "Dose 1", ["Outer thigh, IM.", "Lie down. Call.", "Write the time."]), (200, 168, RED, TINT, "Dose 2", ["If signs stay or", "come back. Other", "thigh if you can."]), (380, 168, RED, TINT, "Dose 3", ["Still not better:", "IV fluid, oxygen,", "physician now."]), (560, 168, NAVY, PALE, "Hospital", ["Go, even when", "feeling well.", "Watch for hours."]), (740, 196, NAVY, PALE, "Second wave", ["It can return without", "a new trigger.", "Keep 2 devices close."])]
for x, w, c, f, h, t in D: p += [rect(x, 182, w, 152, f, c), text(x + w / 2, 214, h, 20, c, bold=True), text(x + w / 2, 246, t, 17, lead=1.45)]
p += [text(480, 370, "Epinephrine first. Antihistamines and steroids never replace it, and never delay it.", 19, RED, bold=True)]
save("cns19/cns19_epitime.svg", 960, 392, "Timeline after the first dose of epinephrine", "A time line. At 0 minutes, dose 1 into the outer thigh, lie down, call, and write the time. At 5 minutes, dose 2 if signs stay or come back, in the other thigh if you can. At 10 minutes, dose 3: IV fluid, oxygen, and a physician now. Over the next hours: everyone goes to hospital, even if they feel well. For up to 48 hours: a second wave can return without a new trigger, so keep 2 devices close. Epinephrine first: antihistamines and steroids never replace it or delay it.", p)

# 11. opioid response
p = [title("Suspected opioid toxicity: breathing first")]
p += [rect(150, 60, 660, 84, TINT, RED), text(480, 92, "Will not wake, slow or no breathing, snoring or gurgling, blue or grey lips", 18.5, RED, bold=True), text(480, 124, "Shout their name, rub the breastbone. Call the code or 911. Open the airway.", 18)]
p += [arrow(300, 144, 250, 176), arrow(660, 144, 710, 176)]
p += [rect(24, 180, 446, 214, AMBT, AMBER), text(247, 212, "Definite pulse, not breathing normally", 19.5, AMBER, bold=True)]
for i, t in enumerate(["1 breath every 6 seconds, with oxygen", "Naloxone, while the breaths go on", "Check the pulse every 2 minutes", "Breathe for them until they breathe well"]): p += [num(54, 246 + i * 38, i + 1, AMBER), text(84, 252 + i * 38, t, 18, anchor="start")]
p += [rect(490, 180, 446, 214, TINT, RED), text(713, 212, "No pulse, or you are not sure", 19.5, RED, bold=True)]
for i, t in enumerate(["CPR 30:2, with breaths", "AED as soon as it arrives", "Naloxone, only if CPR does not stop for it", "Go on until help takes over"]): p += [num(520, 246 + i * 38, i + 1, RED), text(550, 252 + i * 38, t, 18, anchor="start")]
p += [rect(24, 412, 912, 76, PALE), text(480, 441, "No better in 2 to 3 minutes? Another dose, and keep breathing for them.", 19, bold=True), text(480, 471, "The goal is good breathing, not a wide-awake person. Other sedatives can keep them asleep.", 18)]
p += [rect(24, 504, 912, 48, OK, GREEN), text(480, 535, "Breathing well: recovery position, stay, and watch. Naloxone wears off before many opioids do.", 18, GREEN, bold=True)]
save("cns19/cns19_opioid.svg", 960, 568, "Response to suspected opioid toxicity", "Signs: will not wake, slow or no breathing, snoring or gurgling, blue or grey lips. Shout their name, rub the breastbone, call the code or 911 and open the airway. If there is a definite pulse but no normal breathing: 1, give 1 breath every 6 seconds with oxygen; 2, naloxone while the breaths go on; 3, check the pulse every 2 minutes; 4, breathe for them until they breathe well. If there is no pulse or you are not sure: 1, CPR 30 to 2 with breaths; 2, AED as soon as it arrives; 3, naloxone only if CPR does not stop for it; 4, go on until help takes over. No better in 2 to 3 minutes: another dose. The goal is good breathing, not a wide-awake person. When breathing well: recovery position, stay and watch, because naloxone wears off before many opioids do.", p)

# 12. nasal naloxone
p = [title("Naloxone nasal spray: peel, place, press")]
H = ["Peel and hold", "Place", "Press"]
T = [["Thumb under the plunger, two fingers", "on the sides of the nozzle. Do not", "test or prime it. One spray only."], ["On the back, head tilted, neck", "supported. Slide the tip in until your", "fingers touch the nose."], ["Push the plunger all the way. Note", "the time. Still not breathing well in", "2 to 3 min? New one, other nostril."]]
def spray(): return [path("M-9,-64 Q0,-76 9,-64 L12,-18 H-12 Z", "#FFFFFF", NAVY, 3), rect(-34, -18, 68, 22, "#FFFFFF", NAVY, 8, 3), rect(-18, 4, 36, 46, "#FFFFFF", NAVY, 4, 3), rect(-9, 50, 18, 22, RED, RED, 3, 2)]
for i, x in enumerate(X): p += [rect(x, 60, 296, 404, PALE), num(x + 28, 92, i + 1), text(x + 54, 99, H[i], 19, anchor="start", bold=True), text(x + 148, 396, T[i], 16.5, lead=1.4)]
p += [group("translate(172 206) scale(1.25)", spray() + [limb([(-70, 12), (-40, -24)], SKIN_D, 18), limb([(-70, 12), (-40, -24)], SKIN, 13), limb([(70, 12), (40, -24)], SKIN_D, 18), limb([(70, 12), (40, -24)], SKIN, 13), limb([(-44, 100), (0, 83)], SKIN_D, 20), limb([(-44, 100), (0, 83)], SKIN, 15)])]
def face(x): return [path(f"M{x-118},300 C{x-112},236 {x-80},214 {x-40},214 C{x-26},214 {x-24},206 {x-16},188 C{x-8},174 {x+6},180 {x+8},200 C{x+10},212 {x+20},212 {x+26},208 C{x+34},204 {x+38},214 {x+36},220 C{x+50},216 {x+66},222 {x+70},240 C{x+84},262 {x+100},282 {x+122},286 V340 H{x-96} C{x-110},330 {x-118},316 {x-118},300 Z", SKIN, SKIN_D, 4), path(f"M{x-118},300 C{x-112},250 {x-92},228 {x-70},220 C{x-60},260 {x-70},310 {x-92},340 C{x-110},330 {x-118},316 {x-118},300 Z", HAIR, HAIR, 1), path(f"M{x-40},236 q10,8 20,2", "none", HAIR, 3)]
for k, x in ((0, 480), (1, 788)):
    p += face(x)
    p += [group(f"translate({x + 46} {150 if k == 0 else 156}) rotate({-142}) scale(.9)", spray())]
p += [arrow(900, 92, 872, 116, RED, 6)]
save("cns19/cns19_nasal.svg", 960, 480, "Giving naloxone nasal spray", "Three panels. 1, peel and hold: thumb under the plunger, two fingers on the sides of the nozzle; do not test or prime it, because there is one spray only. 2, place: the person lies on the back with the head tilted and the neck supported; slide the tip into a nostril until your fingers touch the nose. 3, press: push the plunger all the way and note the time. If the person is still not breathing well in 2 to 3 minutes, use a new device in the other nostril.", p)

# 13. hypoglycemia
p = [title("Low blood sugar: below 3.9 mmol/L, or signs with no meter")]
C = [(24, "Awake, can treat themselves", GREEN, OK, ["15 g of fast sugar", "by mouth"], ["Level 1: 3.0 to 3.9 mmol/L", "Level 2: below 3.0 mmol/L"]), (332, "Needs help, can swallow", AMBER, AMBT, ["20 g of fast sugar", "by mouth"], ["Level 3: confused or drowsy,", "at any number. Call for help."]), (640, "Cannot swallow, or will not wake", RED, TINT, ["NOTHING by mouth", "Glucagon or IV glucose"], ["Level 3. Call the team or 911.", "On the side, airway open."])]
for x, h, c, f, t, s in C: p += [rect(x, 60, 296, 196, f, c), text(x + 148, 92, h, 17.5, c, bold=True), text(x + 148, 130, t, 21, c, bold=True), text(x + 148, 206, s, 17, lead=1.45)]
p += [arrow(172, 256, 172, 284), arrow(480, 256, 480, 284), arrow(788, 256, 788, 284)]
p += [rect(24, 286, 604, 76, PALE), text(326, 317, "Wait 15 minutes. Test again. Still below 3.9? 15 g more.", 20, bold=True), text(326, 346, "Repeat until it is 3.9 mmol/L or higher.", 17), rect(640, 286, 296, 76, TINT, RED), text(788, 317, "Test again in 15 minutes", 19, RED, bold=True), text(788, 346, "Awake again? Sugar by mouth.", 17)]
p += [arrow(326, 362, 326, 388), arrow(788, 362, 788, 388), rect(24, 390, 912, 78, OK, GREEN), text(480, 420, "Back to a safe level: have the next meal if it is due.", 19, GREEN, bold=True), text(480, 450, "Meal more than 1 hour away: a snack with 15 g of carbohydrate and some protein. Then ask why it happened.", 17.5)]
save("cns19/cns19_hypo.svg", 960, 484, "Treating low blood sugar", "Low blood sugar is below 3.9 millimoles per litre, or signs with no meter. Three columns. Awake and can treat themselves: 15 grams of fast sugar by mouth. Needs help but can swallow: 20 grams by mouth and call for help. Cannot swallow or will not wake: nothing by mouth, glucagon or IV glucose, call the team or 911, on the side with the airway open. Wait 15 minutes and test again. If it is still below 3.9, give 15 grams more, and repeat until it is 3.9 or higher. At a safe level, have the next meal if it is due. If the meal is more than 1 hour away, have a snack with 15 grams of carbohydrate and some protein. Then ask why it happened.", p)

# 14. 15 grams
p = [title("What 15 grams of fast sugar looks like")]
it = [(24, "Glucose tablets", ["4 tablets", "of 4 g each"]), (254, "Juice or regular pop", ["150 mL", "(2/3 cup)"]), (484, "Table sugar in water", ["15 mL (3 teaspoons)", "or 3 packets"]), (714, "Honey", ["15 mL", "(1 tablespoon)"])]
for x, h, t in it: p += [rect(x, 60, 222, 262, PALE), text(x + 111, 90, h, 19, bold=True), text(x + 111, 280, t, 19, RED, bold=True)]
for i in range(4): p += [ell(88 + (i % 2) * 92, 146 + (i // 2) * 66, 34, 24, "#FFFFFF", NAVY, 4), text(88 + (i % 2) * 92, 152 + (i // 2) * 66, "4 g", 16, bold=True)]
p += [path("M320,116 H410 L400,244 H330 Z", "#FFFFFF", NAVY, 4), path("M324,164 H406 L399,241 H331 Z", "#E3C565", "#E3C565", 1)]
for i in range(3): p += [rect(508 + i * 60, 130, 50, 72, "#FFFFFF", NAVY, 4, 3), text(533 + i * 60, 172, "sugar", 15)]
p += [text(595, 236, "stir into water", 17)]
p += [path("M772,190 C772,160 868,160 868,190 C868,224 772,224 772,190 Z", "#E9A520", NAVY, 4), path("M866,186 L920,146", "none", NAVY, 9)]
p += [rect(24, 338, 450, 112, TINT, RED), text(249, 368, "Slower: not your first choice", 19, RED, bold=True), text(249, 398, ["Milk, orange juice and glucose gel raise", "the sugar more slowly than tablets."], 17.5)]
p += [rect(486, 338, 450, 112, AMBT, AMBER), text(711, 368, "On acarbose?", 19, AMBER, bold=True), text(711, 398, ["Only glucose (dextrose) works well.", "This drug slows down table sugar."], 17.5)]
save("cns19/cns19_fifteen.svg", 960, 466, "Fifteen grams of fast-acting carbohydrate", "Four choices that each give 15 grams. Glucose tablets: 4 tablets of 4 grams each. Juice or regular pop: 150 millilitres, two thirds of a cup. Table sugar in water: 15 millilitres, 3 teaspoons or 3 packets. Honey: 15 millilitres, 1 tablespoon. Slower, so not the first choice: milk, orange juice and glucose gel. For a client who takes acarbose, only glucose, also called dextrose, works well, because the drug slows down table sugar.", p)
