"""Original drawings for Chapter 18: python drawings\\ch18.py"""
from svgkit import *
import textwrap

OK, BLUE, AMBER, AMBT = "#EAF3EE", "#2C6E9B", "#8A5A00", "#FFF6E0"
SKIN, SKIN_D, STEEL, SHEET, GOWN, WOOD = "#D9A27C", "#7A4A2E", "#B8C2CC", "#FFFFFF", "#9CC3DD", "#D8B98A"
def line(x1, y1, x2, y2, c=NAVY, sw=3, dash=""): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
def path(d, fill="none", stroke=NAVY, sw=3, extra=""): return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"{extra}/>'
def circle(x, y, r, fill, stroke=NAVY, sw=3): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def ell(x, y, rx, ry, fill, stroke=NAVY, sw=3, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"' + (f' transform="rotate({rot} {x} {y})"' if rot else "") + "/>"
def limb(pts, c, w, edge=NAVY):
    d = "M" + " L".join(f"{x},{y}" for x, y in pts)
    return path(d, "none", edge, w + 5) + path(d, "none", c, w)
def title(s): return text(480, 38, s, 24, bold=True)
def num(x, y, n, c=NAVY, r=17): return circle(x, y, r, c, c) + text(x, y + 6, str(n), 18, "#FFFFFF", bold=True)
def tick(x, y, c=GREEN, s=1): return path(f"M{x-9*s},{y} L{x-2*s},{y+8*s} L{x+11*s},{y-9*s}", "none", c, 5 * s)
def cross(x, y, c=RED, s=1): return line(x - 9*s, y - 9*s, x + 9*s, y + 9*s, c, 5*s) + line(x + 9*s, y - 9*s, x - 9*s, y + 9*s, c, 5*s)
def both(x1, y1, x2, y2, c=NAVY, sw=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" marker-start="url(#a{c[1:]})" marker-end="url(#a{c[1:]})"/>'

# 1. a room that is ready
p = [title("A room that is ready: fall precautions for everyone")]
p += [rect(20, 60, 560, 410, "#FFFFFF", NAVY), rect(22, 400, 556, 68, "#EFE6D6", "#EFE6D6", 0, 0), line(22, 400, 578, 400, GREY, 2)]
# window light / night light
p += [rect(452, 130, 112, 268, "#F3F6F9", GREY, 3, 3), circle(464, 268, 5, GREY, GREY), text(508, 162, "Toilet", 18, bold=True), rect(200, 92, 130, 100, "#D6ECF8", NAVY, 4, 3), line(265, 92, 265, 192, NAVY, 2), line(200, 142, 330, 142, NAVY, 2)]
p += [rect(408, 226, 22, 30, "#FFE9A8", AMBER, 4, 2), path("M404,220 L396,212 M434,220 L442,212 M419,216 L419,206", "none", AMBER, 3)]
# bed
p += [rect(130, 262, 14, 120, WOOD, NAVY, 4, 2), rect(432, 300, 12, 82, WOOD, NAVY, 4, 2), rect(144, 346, 288, 20, STEEL, NAVY, 3, 2), rect(144, 318, 288, 28, SHEET, NAVY, 8, 2),
      path("M148,318 Q152,292 196,296 Q210,300 206,318 Z", "#F4F9FD", NAVY, 2), circle(160, 392, 10, GREY, GREY), circle(416, 392, 10, GREY, GREY), line(176, 366, 176, 384, NAVY, 4), line(400, 366, 400, 384, NAVY, 4)]
p += [both(290, 369, 290, 399, GREEN, 3)]
# call bell on pillow
p += [path("M140,250 Q190,232 192,290", "none", RED, 3), rect(184, 284, 16, 24, RED, RED, 5, 1)]
# table
p += [rect(52, 300, 62, 10, WOOD, NAVY, 2, 2), line(60, 310, 60, 398, NAVY, 4), line(106, 310, 106, 398, NAVY, 4), path("M60,280 L64,299 L78,299 L82,280 Z", "#D6ECF8", BLUE, 2), circle(94, 292, 6, "none", NAVY, 2), circle(107, 292, 6, "none", NAVY, 2)]
# walker
p += [path("M470,398 L478,312 L524,312 L534,398 M474,352 L529,352", "none", "#6B7780", 6), line(472, 312, 486, 312, NAVY, 8), line(516, 312, 530, 312, NAVY, 8)]
# shoes
p += [path("M318,430 q2,-16 18,-12 l22,8 q8,4 4,10 l-44,0 Z", BLUE, NAVY, 2), path("M372,430 q2,-16 18,-12 l22,8 q8,4 4,10 l-44,0 Z", BLUE, NAVY, 2)]
M = [(222, 268, 1), (318, 386, 2), (82, 262, 3), (502, 286, 4), (366, 458, 5), (386, 244, 6), (180, 440, 7)]
p += [num(x, y, n) for x, y, n in M]
L = [("Call bell where the hand rests,", "and the client has shown you how"), ("Bed low, brakes on.", "Raise it only while you give care"), ("Glasses, water, phone, hearing aids", "within reach"), ("The client's own walking aid", "within reach"),
     ("Own shoes that fit,", "with a back and a non-slip sole"), ("A light at night", "on the way to the toilet"), ("Clear, dry floor.", "No cords, tubes or spills")]
p += [rect(600, 60, 340, 410, PALE, NAVY)]
for i, (a, b) in enumerate(L):
    y = 94 + i * 54
    p += [num(626, y, i + 1), text(652, y - 2, a, 16, NAVY, "start", True), text(652, y + 18, b, 16, NAVY, "start")]
save("cns18/cns18_room.svg", 960, 486, "A room with fall precautions in place",
     "A bed seen from the side with seven numbered points. 1, call bell on the pillow. 2, bed low with brakes on. 3, glasses, water and phone within reach. 4, the client's own walking aid within reach. 5, the client's own shoes. 6, a light at night. 7, a clear, dry floor.", p)

# 2. after a fall: a short chart. The signs for each path are in Table 18.6
p = [title("After a fall: assess before you move")]
p += [boxed(30, 58, 900, 56, "Stay. Call for help. Say: \"Keep still.\"", 23, RED, RED, "#FFFFFF", True), arrow(480, 114, 480, 138, NAVY)]
p += [boxed(30, 142, 900, 76, ["Airway, breathing, circulation, alertness, bleeding", "Then head, neck, spine, hips and limbs"], 21, PALE, NAVY, NAVY, True)]
C = [(30, RED, TINT, "Not stable", ["Call the code", "team, or 911"]), (261, RED, TINT, "Neck or spine", ["Hold the head", "still. Wait for a", "trained team"]),
     (492, AMBER, AMBT, "Hip, pelvis or leg", ["Do not stand or", "sit them up. Use", "a flat lift"]), (723, GREEN, OK, "No sign of injury", ["A chair to lean on,", "or a mechanical lift"])]
for x, c, t, h, b in C: p += [arrow(x + 103, 218, x + 103, 246, NAVY), rect(x, 250, 207, 138, t, c), text(x + 103, 282, h, 21, c, bold=True), text(x + 103, 316, b, 20, NAVY)]
p += [boxed(30, 406, 900, 52, "Hit the head, or nobody saw? Start neurological checks.", 21, PALE, NAVY, NAVY, True)]
save("cns18/cns18_afterfall.svg", 960, 474, "What to do after a fall", "Flow chart. Stay, call for help, and say: keep still. Check airway, breathing, circulation, alertness and bleeding, then the head, neck, spine, hips and limbs. Four paths. Not stable: call the code team or 911. Neck or spine: hold the head still and wait for a trained team. Hip, pelvis or leg: do not stand or sit the client up, and use a flat lift. No sign of injury: a chair to lean on, or a mechanical lift. If the client hit the head, or nobody saw the fall, start neurological checks.", p)

# 3. the hip fracture leg
p = [title("The leg after a hip fracture")]
p += [rect(20, 60, 560, 400, "#FFFFFF", NAVY), text(300, 88, "Client lying on their back, seen from above", 17, GREY)]
p += [path("M190,108 L410,108 Q428,150 414,196 L186,196 Q172,150 190,108 Z", GOWN, NAVY, 3)]
# left side of picture: usual leg
p += [limb([(246, 194), (246, 300), (246, 398)], SKIN, 46), ell(246, 296, 15, 18, "#EBC3A4", SKIN_D, 2), path("M228,398 Q226,434 246,438 Q266,434 264,398 Z", SKIN, NAVY, 3), line(246, 416, 246, 434, SKIN_D, 2)]
# right side of picture: short and turned out
p += [limb([(354, 194), (358, 284), (362, 362)], SKIN, 46), ell(374, 280, 13, 18, "#EBC3A4", SKIN_D, 2), path("M342,362 Q344,390 366,392 L420,400 Q436,396 428,382 L384,360 Z", SKIN, NAVY, 3)]
p += [line(196, 438, 300, 438, GREY, 2, "6 6"), line(308, 398, 474, 398, RED, 2, "6 6"), both(470, 400, 470, 437, RED, 3), line(440, 438, 490, 438, GREY, 2, "6 6"), text(484, 424, "shorter", 17, RED, "start", True)]
p += [path("M404,306 Q452,318 446,366", "none", RED, 4, ' marker-end="url(#aB3261E)"'), text(456, 318, "turned out", 17, RED, "start", True)]
p += [text(120, 300, ["Usual:", "kneecap and", "toes point up"], 16, GREEN, bold=True)]
p += [rect(600, 60, 340, 400, TINT, RED), text(770, 92, "Suspect a hip fracture if:", 19, RED, bold=True)]
for i, a in enumerate([["Pain in the groin, hip or thigh.", "Knee pain can come from the hip."], ["The leg is shorter, or the foot", "and knee are turned out"], ["It hurts to roll or move the leg"], ["The client cannot lift the leg", "or put weight on it"]]):
    p += [circle(624, 124 + i * 60, 6, RED, RED), text(642, 130 + i * 60, a, 17, NAVY, "start")]
p += [rect(616, 364, 308, 82, "#FFFFFF", RED), text(770, 390, ["Some broken hips look normal.", "Pain is enough: keep the leg still,", "and call."], 17, RED, bold=True)]
save("cns18/cns18_hipleg.svg", 960, 478, "Signs of a hip fracture",
     "Two legs seen from above. The usual leg has the kneecap and toes pointing up. The injured leg is shorter, and the knee and foot are turned out. Suspect a hip fracture with pain in the groin, hip or thigh, a short or turned leg, pain on moving the leg, or no weight bearing. Some broken hips look normal, so pain is enough.", p)

# 4. entrapment zones
p = [title("Seven places where a body can be trapped in a bed")]
p += [rect(20, 56, 600, 350, "#FFFFFF", NAVY)]
p += [rect(52, 120, 22, 200, WOOD, NAVY, 5, 2), rect(566, 150, 22, 170, WOOD, NAVY, 5, 2), rect(74, 276, 492, 22, STEEL, NAVY, 2, 2), rect(94, 226, 450, 50, "#DCE9F3", NAVY, 10, 2), text(320, 258, "mattress", 16, GREY)]
def rail(x, w):
    q = [f'<rect x="{x}" y="130" width="{w}" height="82" rx="14" fill="none" stroke="{NAVY}" stroke-width="9"/>']
    for k in range(1, 4): q.append(line(x + w * k / 4, 132, x + w * k / 4, 210, NAVY, 5))
    q += [line(x + w * .3, 212, x + w * .3, 288, NAVY, 7), line(x + w * .7, 212, x + w * .7, 288, NAVY, 7)]
    return "".join(q)
p += [rail(104, 176), rail(356, 176)]
p += [circle(110, 350, 13, GREY, GREY), circle(530, 350, 13, GREY, GREY), line(110, 298, 110, 340, NAVY, 5), line(530, 298, 530, 340, NAVY, 5)]
p += [num(170, 170, 1, RED), num(192, 244, 2, RED), num(262, 238, 4, RED), num(318, 170, 5, RED), num(548, 190, 6, RED, 14), num(82, 251, 7, RED, 14), num(89, 170, 6, RED, 14)]
p += [rect(230, 318, 180, 76, PALE, NAVY, 6, 2), text(238, 338, "End view", 15, GREY, "start"), rect(262, 352, 84, 24, "#DCE9F3", NAVY, 5, 2), rect(366, 330, 9, 56, NAVY, NAVY, 3, 1), num(356, 344, 3, RED, 11)]
Z = [("Inside the rail, between the bars", 1), ("Under the rail, between its supports", 1), ("Between the rail and the mattress", 1), ("Under the rail, at its end", 1), ("Between two half rails", 0), ("Between the rail and the head or foot board", 0), ("Between the mattress and the head or foot board", 0)]
p += [rect(636, 56, 304, 350, PALE, NAVY)]
y = 80
for i, (a, _) in enumerate(Z):
    ls = textwrap.wrap(a, 30)
    p += [num(660, y, i + 1, RED, 14), text(684, y + 5, ls, 16, NAVY, "start")]; y += 35 + 17 * (len(ls) - 1)
p += [rect(20, 418, 920, 56, TINT, RED), text(480, 442, ["Zones 1 to 4 made up 72.5% of the entrapments reported to Health Canada, and 73% of the deaths.", "Never mix rails, mattress and bed frame without a safety check."], 17, RED, bold=True)]
save("cns18/cns18_zones.svg", 960, 488, "The seven bed entrapment zones",
     "A hospital bed seen from the side with two half rails. Zone 1, inside the rail. Zone 2, under the rail between its supports. Zone 3, between the rail and the mattress, shown in an end view. Zone 4, under the rail at its end. Zone 5, between two half rails. Zone 6, between the end of the rail and the head or foot board. Zone 7, between the mattress and the head or foot board. Zones 1 to 4 made up 72.5% of reported entrapments and 73% of deaths.", p)

# 5. where the strap goes
p = [title("Where to attach a restraint strap")]
p += [rect(20, 56, 600, 384, "#FFFFFF", NAVY)]
# fixed base
p += [rect(90, 344, 440, 18, STEEL, NAVY, 3, 2), circle(120, 386, 14, GREY, GREY), circle(500, 386, 14, GREY, GREY), line(120, 360, 120, 374, NAVY, 6), line(500, 360, 500, 374, NAVY, 6), line(300, 300, 270, 344, NAVY, 6), line(420, 300, 450, 344, NAVY, 6)]
# moving deck (head raised)
p += [path("M290,292 L536,292", "none", GREEN, 12), path("M290,292 L128,176", "none", GREEN, 12), path("M296,276 L536,276 Q546,262 536,250 L302,250 L152,142 Q136,146 132,160 Z", "#DCE9F3", NAVY, 2)]
p += [rect(552, 210, 16, 130, WOOD, NAVY, 4, 2)]
# side rail
p += [f'<rect x="330" y="176" width="150" height="56" rx="12" fill="none" stroke="{RED}" stroke-width="8"/>', line(380, 178, 380, 230, RED, 4), line(430, 178, 430, 230, RED, 4)]
# strap from wrist to deck
p += [path("M236,196 L222,244", "none", NAVY, 6), circle(236, 190, 13, SKIN, NAVY, 3), circle(220, 246, 9, "none", NAVY, 5)]
p += [tick(188, 262, GREEN, 1.3), text(60, 258, ["Yes: the part", "that moves up", "with the client"], 16, GREEN, "start", True), cross(405, 152, RED, 1.2), text(405, 128, "No: side rail", 17, RED, bold=True), cross(560, 190, RED, 1.2), text(560, 166, ["No: head or", "foot board"], 16, RED, bold=True).replace('y="166"', 'y="154"'), cross(316, 384, RED, 1.2), text(316, 418, "No: fixed base frame", 17, RED, bold=True)]
p += [rect(636, 56, 304, 384, PALE, NAVY), text(788, 86, "Why it matters", 19, bold=True)]
for i, a in enumerate([["Fixed base: when the head of the", "bed goes up, the strap pulls tight", "on the limb."], ["Side rail: lowering it pulls the", "limb, and the strap can slide."], ["Tie out of the client's reach, with", "a quick-release tie or buckle that", "opens with one pull."], ["Then raise and lower the bed a", "little, and check the strap again."]]):
    y = 122 + [0, 82, 144, 226][i]
    p += [circle(656, y - 6, 6, NAVY, NAVY), text(672, y, a, 16, NAVY, "start")]
p += [text(788, 412, "Keep scissors close by.", 17, RED, bold=True)]
save("cns18/cns18_strap.svg", 960, 456, "Where to attach a restraint strap on a bed",
     "A bed with the head raised, seen from the side. The strap goes to the green frame that moves up with the client. It does not go to the side rail, the head or foot board, or the fixed base frame. A strap on the fixed base pulls tight when the head of the bed goes up. Use a quick-release tie or buckle out of the client's reach, and keep scissors close by.", p)

# 6. breathing in a restraint
p = [title("Can this person breathe?")]
def bedline(x, w, y=250): return rect(x, y, w, 16, "#DCE9F3", NAVY, 4, 2)
def body_back(x, y):   # on the back, head of bed raised
    return path(f"M{x+74},{y+46} L{x+10},{y+6} L{x+2},{y+18} L{x+68},{y+62} L{x+236},{y+62} L{x+236},{y+46} Z", "#DCE9F3", NAVY, 2) + limb([(x + 36, y + 6), (x + 88, y + 32), (x + 222, y + 34)], GOWN, 24) + circle(x + 20, y - 12, 17, SKIN)
P = [(20, True, "On the back, head up", ["Face in view. A pillow under", "the head. Nothing on the chest."]), (332, True, "Or on the side", ["If the client may vomit or is", "drowsy. Mouth points down."]), (644, False, "Never face down", ["The weight of the body and the", "belly press on the lungs."]),
     (20, False, "Never weight on the body", ["No hands, knees or straps", "on the chest, back or belly"]), (332, False, "Never across the neck", ["A belt rides up when a", "client slides down"]), (644, False, "Never over the face", ["No towel, pillow or hand", "on the mouth or nose"])]
for i, (x, good, h, t) in enumerate(P):
    y = 58 if i < 3 else 274; c = GREEN if good else RED
    p += [rect(x, y, 296, 204, OK if good else TINT, c), (tick if good else cross)(x + 26, y + 26, c), text(x + 48, y + 32, h, 18, c, "start", True), text(x + 148, y + 166, t, 16)]
    X, Y = x + 30, y + (74 if i == 4 else 84)
    if i == 0: p += [body_back(X, Y)]
    elif i == 1: p += [bedline(X, 236, Y + 46), limb([(X + 50, Y + 28), (X + 130, Y + 28), (X + 176, Y + 8), (X + 206, Y + 34)], GOWN, 24), circle(X + 24, Y + 22, 17, SKIN), path(f"M{X+10},{Y+30} q4,8 10,4", "none", SKIN_D, 3)]
    elif i == 2: p += [bedline(X, 236, Y + 46), limb([(X + 50, Y + 30), (X + 222, Y + 30)], GOWN, 24), circle(X + 24, Y + 28, 17, SKIN), path(f"M{X+8},{Y+22} Q{X+24},{Y+4} {X+42},{Y+20}", "#4A3527", "#4A3527", 2)]
    elif i == 3: p += [bedline(X, 236, Y + 46), limb([(X + 50, Y + 30), (X + 222, Y + 30)], GOWN, 24), circle(X + 24, Y + 28, 17, SKIN), limb([(X + 130, Y - 26), (X + 96, Y + 8)], SKIN, 10), arrow(X + 160, Y - 24, X + 160, Y + 14, RED, 5)]
    elif i == 4: p += [path(f"M{X+60},{Y-20} L{X+60},{Y+62} L{X+190},{Y+62} M{X+60},{Y+30} L{X+170},{Y+30}", "none", STEEL, 10), limb([(X + 92, Y + 32), (X + 150, Y + 40), (X + 196, Y + 58)], GOWN, 22), circle(X + 80, Y + 6, 17, SKIN), path(f"M{X+56},{Y+24} Q{X+84},{Y+36} {X+112},{Y+14}", "none", RED, 8)]
    else: p += [bedline(X, 236, Y + 46), limb([(X + 50, Y + 30), (X + 222, Y + 30)], GOWN, 24), circle(X + 24, Y + 28, 17, SKIN), path(f"M{X-4},{Y+14} L{X+50},{Y+2} L{X+54},{Y+18} L{X},{Y+34} Z", "#FFFFFF", RED, 3)]
save("cns18/cns18_breathe.svg", 960, 494, "Safe and unsafe body positions during a restraint",
     "Six panels. Safe: on the back with the head up, face in view and nothing on the chest; or on the side if the client may vomit or is drowsy. Never: face down, weight on the chest, back or belly, a belt across the neck, or anything over the mouth or nose.", p)

# 7. seizure first aid
p = [title("During a seizure: do four things, and avoid two")]
S = [("Time it", ["Note the start and the end.", "Stay with the client."]), ("Protect the head", ["Something soft and flat.", "Clear the space. Glasses off."]), ("Turn to the side", ["As soon as you can without", "force. Loosen the collar."]), ("Watch", ["Breathing, colour, which", "side started, how long"]),
     ("Nothing in the mouth", ["No airway, spoon, fingers,", "pills or drink"]), ("Do not hold down", ["Holding on can injure", "the client, and you"])]
for i, (h, t) in enumerate(S):
    x, y = 20 + (i % 3) * 312, 58 + (i // 3) * 216; good = i < 4; c = GREEN if good else RED
    p += [rect(x, y, 296, 204, OK if good else TINT, c), num(x + 26, y + 26, i + 1, c) if good else cross(x + 26, y + 26, c), text(x + 52, y + 33, h, 19, c, "start", True), text(x + 148, y + 166, t, 16)]
    X, Y = x + 30, y + 84
    if i == 0: p += [circle(x + 148, y + 98, 40, "#FFFFFF", NAVY, 5), line(x + 148, y + 98, x + 148, y + 70, NAVY, 5), line(x + 148, y + 98, x + 168, y + 108, RED, 4), rect(x + 141, y + 48, 14, 10, NAVY, NAVY, 2, 1)]
    elif i == 1: p += [line(X, Y + 52, X + 236, Y + 52, GREY, 3), rect(X + 2, Y + 38, 56, 13, BLUE, NAVY, 5, 2), circle(X + 30, Y + 20, 17, SKIN), limb([(X + 64, Y + 30), (X + 220, Y + 34)], GOWN, 24)]
    elif i == 2: p += [line(X, Y + 52, X + 236, Y + 52, GREY, 3), limb([(X + 56, Y + 34), (X + 130, Y + 34), (X + 178, Y + 10), (X + 210, Y + 38)], GOWN, 24), circle(X + 30, Y + 28, 17, SKIN), path(f"M{X+14},{Y+34} q4,8 10,4", "none", SKIN_D, 3), path(f"M{X+104},{Y-8} q34,-20 60,2", "none", GREEN, 5, ' marker-end="url(#a2F6B4F)"')]
    elif i == 3: p += [path(f"M{x+88},{y+98} Q{x+148},{y+52} {x+208},{y+98} Q{x+148},{y+142} {x+88},{y+98} Z", "#FFFFFF", NAVY, 4), circle(x + 148, y + 97, 20, BLUE), circle(x + 148, y + 97, 9, NAVY)]
    elif i == 4: p += [circle(x + 130, y + 96, 36, SKIN), ell(x + 152, y + 106, 10, 7, "#5A1F1B", NAVY, 2), line(x + 160, y + 106, x + 222, y + 92, STEEL, 9), cross(x + 206, y + 96, RED, 1.8), circle(x + 136, y + 86, 3, NAVY, NAVY, 1)]
    else: p += [line(X, Y + 52, X + 236, Y + 52, GREY, 3), circle(X + 30, Y + 28, 17, SKIN), limb([(X + 60, Y + 34), (X + 220, Y + 34)], GOWN, 24), limb([(X + 92, Y - 22), (X + 92, Y + 14)], SKIN_D, 11), limb([(X + 170, Y - 22), (X + 170, Y + 14)], SKIN_D, 11), cross(X + 131, Y - 2, RED, 1.8)]
save("cns18/cns18_seizure.svg", 960, 494, "Care during a seizure",
     "Six panels. Do: 1, time it and stay. 2, protect the head with something soft and flat, clear the space and take off glasses. 3, turn the client to the side as soon as you can without force, and loosen the collar. 4, watch breathing, colour, which side started and how long. Do not put anything in the mouth. Do not hold the client down.", p)

# 8. the seizure clock
p = [title("The seizure clock: act by the minute")]
p += [f'<rect x="60" y="120" width="300" height="26" fill="{GREEN}"/>', f'<rect x="360" y="120" width="300" height="26" fill="{AMBER}"/>', f'<rect x="660" y="120" width="240" height="26" fill="{RED}"/>']
for x, t in ((60, "0 min"), (360, "5 min"), (660, "10 min")): p += [line(x, 108, x, 158, NAVY, 4), text(x, 98, t, 20, bold=True)]
p += [text(892, 98, "and on", 18, anchor="end", bold=True)]
B = [(30, 300, GREEN, OK, "First 5 minutes", ["Time it. Protect. Side-lying.", "Call for help.", "Suction and oxygen ready.", "Check glucose as soon as", "you safely can.", "Get the ordered rescue", "medication to the bedside."]),
     (340, 300, AMBER, AMBT, "At 5 minutes: emergency", ["Call the code or rapid", "response team, or 911.", "Give the benzodiazepine", "that is ordered, or in the", "directive or seizure plan.", "Then watch the breathing:", "it can slow down."]),
     (650, 290, RED, TINT, "Still going", ["If the first dose has not", "worked in 5 to 10 minutes,", "a second dose is usual, if", "it is ordered.", "Next: medication by vein,", "and a search for the cause."])]
for x, w, c, t, h, a in B:
    p += [rect(x, 176, w, 226, t, c), text(x + w / 2, 206, h, 19, c, bold=True), text(x + w / 2, 236, a, 17)]
p += [rect(30, 418, 910, 56, TINT, RED), text(485, 442, ["Do not wait for 5 minutes if it is a first seizure, the client is pregnant or injured, breathing is in trouble,", "or a second seizure starts before full recovery."], 16, RED, bold=True)]
save("cns18/cns18_clock.svg", 960, 490, "What to do at each minute of a seizure",
     "Timeline. First 5 minutes: time it, protect, side-lying, call for help, suction and oxygen ready, check glucose, bring the rescue medication. At 5 minutes it is an emergency: call the team or 911, and give the ordered benzodiazepine, then watch the breathing. If the first dose has not worked in 5 to 10 minutes, a second dose is usual, if it is ordered. Call at once for a first seizure, pregnancy, injury, trouble breathing, or a second seizure before recovery.", p)

# 9. where to stand
p = [title("Where to stand, seen from above")]
p += [rect(20, 56, 580, 400, "#FFFFFF", NAVY, 4, 5), f'<rect x="90" y="446" width="110" height="18" fill="#FFFFFF"/>', path("M90,454 A110,110 0 0 1 200,344", "none", GREY, 2, ' stroke-dasharray="6 6"'), line(90, 454, 200, 344, WOOD, 6).replace('x1="90" y1="454" x2="200" y2="344"', 'x1="90" y1="454" x2="90" y2="346"'), text(145, 482, "Door", 18, bold=True)]
def person(x, y, rot, c, hand=True):
    g = f'<g transform="translate({x} {y}) rotate({rot})">' + ell(0, 0, 46, 22, c, NAVY, 3)
    if hand: g += limb([(-38, 4), (-32, 34)], SKIN, 9) + limb([(38, 4), (32, 34)], SKIN, 9)
    return g + circle(0, 2, 18, "#6B4A35", NAVY, 3) + path("M-6,20 L0,28 L6,20 Z", SKIN, NAVY, 2) + "</g>"
p += [person(448, 170, 60, GOWN, False), person(224, 300, -90, "#7FB59A")]
p += [text(470, 118, "Client", 18, bold=True), text(104, 232, ["You, at an", "angle, hands", "open and", "in view"], 17, GREEN, bold=True)]
p += [both(262, 280, 410, 194, GREEN, 4), text(280, 176, ["At least 2", "arm's lengths"], 17, GREEN, bold=True)]
p += [path("M180,318 Q150,350 146,420", "none", GREEN, 4, ' stroke-dasharray="9 7" marker-end="url(#a2F6B4F)"'), path("M440,206 Q410,420 196,424", "none", BLUE, 4, ' stroke-dasharray="9 7"'), path("M206,418 L194,424 L206,431", "none", BLUE, 4), text(452, 392, ["The client's way", "out is open too"], 17, BLUE, bold=True)]
p += [rect(616, 56, 324, 400, PALE, NAVY), text(778, 88, "Your body talks first", 19, bold=True)]
for i, (a, b) in enumerate([("Both of you can reach the door.", "Never block it."), ("Stand at an angle,", "knees a little bent."), ("Hands open and in view.", "Do not point or fold your arms."), ("Normal eye contact. Do not stare.", "Some cultures look away in respect."), ("Do not touch without asking.", ""), ("One person talks.", "Others stay back and stay calm.")]):
    y = 122 + i * 56
    p += [num(640, y, i + 1, NAVY, 14), text(662, y + (-2 if b else 5), a, 15.5, NAVY, "start", True)] + ([text(662, y + 18, b, 15.5, NAVY, "start")] if b else [])
save("cns18/cns18_stance.svg", 960, 496, "Where to stand when a person is agitated",
     "A room seen from above. The nurse stands at an angle to the client, at least two arm's lengths away, with open hands in view. Both the nurse and the client have a clear way to the door. Six tips: do not block the door, stand at an angle, keep hands open, do not stare, do not touch without asking, and let one person talk.", p)
