"""Original drawings for Chapter 14: python drawings\\ch14.py"""
from svgkit import *

SKIN, SKINL, BED, OK, VEIN, VEINL, BLOOD, FLUID, STEEL, DARK, AMB, AMBL = "#D9A985", "#8A5A3C", "#D5DEE8", "#EAF3EE", "#7FA6CF", "#2F5D8C", "#A3262A", "#CFE4F2", "#AEB6BE", "#2B2B2B", "#FFF6E0", "#8A5A00"

def path(d, fill="none", stroke=NAVY, sw=3, extra=""): return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def ell(cx, cy, rx, ry, fill=SKIN, stroke=SKINL, sw=3, extra=""): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'
def line(x1, y1, x2, y2, c=NAVY, sw=3, dash=""): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
def num(x, y, n, c=NAVY): return f'<circle cx="{x}" cy="{y}" r="16" fill="{c}"/>' + text(x, y + 6, str(n), 18, "#ffffff", bold=True)
def tick(x, y, c=GREEN): return f'<circle cx="{x}" cy="{y}" r="17" fill="{c}"/>' + path(f"M{x-8},{y} l6,7 l11,-14", "none", "#ffffff", 4)
def cross(x, y, c=RED): return f'<circle cx="{x}" cy="{y}" r="17" fill="{c}"/>' + path(f"M{x-7},{y-7} l14,14 M{x+7},{y-7} l-14,14", "none", "#ffffff", 4)
def bag(x, y, w, h, level, label=None, fill=FLUID, c=NAVY):
    """x, y = top centre of the hook; level = share still full"""
    q = [path(f"M{x-8},{y} a8,8 0 1 1 16,0", "none", c, 3), rect(x - w / 2, y + 4, w, h, "#ffffff", c, 12, 3)]
    fh = (h - 8) * level
    q += [f'<rect x="{x-w/2+4}" y="{y+4+h-4-fh}" width="{w-8}" height="{fh}" rx="8" fill="{fill}"/>']
    if label: q += [text(x, y + 4 + h / 2, label, 16, bold=True)]
    return "".join(q)
def chamber(x, y, level=0.4, w=34, h=70, fill=FLUID, c=NAVY):
    fh = (h - 6) * level
    return rect(x - w / 2, y, w, h, "#ffffff", c, 7, 3) + (f'<rect x="{x-w/2+3}" y="{y+h-3-fh}" width="{w-6}" height="{fh}" rx="4" fill="{fill}"/>' if fh else "")

# 1. where to put a peripheral IV, and which arms to leave alone
p = [text(480, 34, "Where to put a peripheral IV in an adult", 24, bold=True),
     path("M30,128 C120,118 200,120 262,132 C330,120 420,122 500,132 C560,140 600,146 640,150 C668,140 690,118 716,112 q20,-2 18,14 C728,140 720,150 722,156 L840,150 q18,0 18,10 q0,9 -18,10 L868,172 q18,2 18,11 q0,10 -18,10 L862,196 q18,3 17,12 q-2,10 -18,9 L838,218 q14,4 12,13 q-3,9 -17,7 C780,236 720,240 690,232 C660,226 640,222 620,222 C540,236 420,246 330,240 C290,236 270,234 250,236 C180,244 100,244 30,240 z", SKIN, SKINL, 3)]
# veins
p += [path("M30,150 C120,140 200,142 262,158 C340,150 480,150 640,164", "none", VEINL, 4), path("M30,222 C120,222 190,214 250,212 C360,222 480,216 600,204", "none", VEINL, 4), path("M214,146 L290,212", "none", VEINL, 5)]
p += [rect(318, 136, 232, 92, "none", GREEN, 10, 4), rect(196, 128, 102, 108, "none", AMBL, 10, 4), rect(566, 140, 72, 86, "none", RED, 10, 4),
      tick(434, 182), cross(602, 184)]
p += [text(434, 116, "Forearm: first choice", 18, GREEN, bold=True), text(247, 110, "Bend of the elbow", 17, "#6B4500", bold=True), text(640, 90, "Wrist", 17, RED, bold=True), line(628, 98, 606, 136, RED, 3),
      text(60, 100, "Upper arm", 16, GREY, "start"), text(800, 136, "Hand", 16, GREY)]
p += [rect(30, 262, 284, 118, AMB, AMBL), text(172, 288, "Bend of the elbow", 17, "#6B4500", bold=True), text(172, 312, ["It bends, so catheters fail early.", "Keep it for emergencies and", "for blood samples."], 16, "#6B4500"),
      rect(330, 262, 284, 118, OK, GREEN), text(472, 288, "Forearm", 17, GREEN, bold=True), text(472, 312, ["Flat, no joint, less pain.", "Start low on the arm, above the", "wrist, and work up."], 16, NAVY),
      rect(630, 262, 300, 118, TINT, RED), text(780, 288, "Wrist", 17, RED, bold=True), text(780, 312, ["Nerves lie close to the skin on the", "palm side and the thumb side.", "Avoid it. The hand is a second choice."], 16, NAVY)]
p += [rect(30, 398, 900, 154, "#ffffff", RED), text(480, 426, "Arms to leave alone", 19, RED, bold=True),
      text(56, 456, ["Never: an arm with a dialysis fistula or graft", "Use the other arm: swelling, lymphedema, infection,", "a burn, a fresh wound or a fracture"], 16.5, NAVY, "start"),
      text(512, 456, ["Use the other arm: weakness after a stroke", "Use the other arm: a PICC is in place", "After breast surgery: use the other arm if you can (14.1)"], 16.5, NAVY, "start"),
      text(480, 536, "If kidney disease is advanced, ask the team first. Forearm veins may be needed for a fistula.", 16.5, NAVY, bold=True)]
save("cns14/cns14_sites.svg", 960, 570, "Peripheral IV sites in an adult arm", "An arm, palm up, with veins drawn in blue. A green box with a check mark on the forearm is labelled first choice. An amber box at the bend of the elbow says to keep it for emergencies and blood samples, because it bends and catheters fail early. A red box with a cross on the wrist says to avoid it, because nerves lie close to the skin. Below is a list of arms to leave alone: never an arm with a dialysis fistula or graft, and use the other arm for swelling, lymphedema, infection, a burn, a fresh wound, a fracture, weakness after a stroke, or a PICC.", p)

# 2. insertion in three steps
import math
p = [text(480, 34, "Getting the catheter into the vein, not through it", 24, bold=True)]
def at(tx, ty, deg):
    a = math.radians(deg); return lambda d: (round(tx - math.cos(a) * d, 1), round(ty - math.sin(a) * d, 1))
def seg(P, d0, d1, c, sw): return line(*P(d0), *P(d1), c, sw)
for x0, n, head, lines in ((20, 1, "Enter", ["Bevel up, 10° to 30°.", "Stop when you see the flash.", "The needle tip is in the vein, but the", "catheter tip may not be in yet."]),
                           (335, 2, "Lower and advance", ["Lower the angle until it is almost flat.", "Advance 1 to 2 mm more,", "so that the catheter tip", "is in the vein too."]),
                           (650, 3, "Slide the catheter off", ["Hold the needle still. Slide the", "catheter forward, up to the hub.", "Never push the needle back", "into the catheter."])):
    p += [rect(x0, 54, 290, 396, "#ffffff", NAVY), num(x0 + 28, 84, n), text(x0 + 54, 90, head, 18, anchor="start", bold=True),
          f'<rect x="{x0+3}" y="236" width="284" height="92" fill="{SKIN}"/>', line(x0 + 3, 236, x0 + 287, 236, SKINL, 4),
          f'<rect x="{x0+3}" y="254" width="284" height="36" fill="{VEIN}"/>', line(x0 + 3, 254, x0 + 287, 254, VEINL, 3), line(x0 + 3, 290, x0 + 287, 290, VEINL, 3),
          text(x0 + 30, 279, "vein", 16, "#10263F", bold=True), text(x0 + 262, 228, "skin", 16, SKINL, bold=True), text(x0 + 145, 360, lines, 16, NAVY)]
P = at(236, 272, 22)
p += [seg(P, 12, 112, "#E7A9C4", 9), seg(P, 0, 20, "#5B636B", 4), seg(P, 112, 136, "#C2457E", 18), seg(P, 146, 188, BLOOD, 15), text(34, 168, "10° to 30°", 18, anchor="start", bold=True), path("M40,236 A 76 76 0 0 1 62,204", "none", NAVY, 2), text(150, 150, "flash of blood", 16, BLOOD, "start", True), line(176, 158, 98, 196, BLOOD, 2)]
P = at(588, 270, 11)
p += [seg(P, 12, 176, "#E7A9C4", 9), seg(P, 0, 20, "#5B636B", 4), seg(P, 178, 200, "#C2457E", 18), seg(P, 208, 240, BLOOD, 13), arrow(462, 190, 520, 201, GREEN, 4), text(490, 170, "1 to 2 mm", 17, GREEN, bold=True)]
P = at(922, 270, 10)
p += [seg(P, 0, 192, "#E7A9C4", 9), seg(P, 110, 212, "#5B636B", 4), seg(P, 192, 212, "#C2457E", 18), seg(P, 212, 226, "#5B636B", 4), seg(P, 226, 254, BLOOD, 13), arrow(770, 190, 832, 201, GREEN, 4), text(800, 170, "catheter slides in", 16, GREEN, bold=True)]
p += [text(480, 486, "Grey: needle.  Pink: catheter and its hub.  Red: flash of blood.  Blue: vein.", 17, bold=True)]
save("cns14/cns14_insert.svg", 960, 506, "Three steps to place a peripheral catheter", "Three side views of skin with a vein below. One: enter with the bevel up at 10 to 30 degrees and stop when blood flashes back. Two: lower the angle until almost flat and advance 1 to 2 millimetres so the catheter tip is also in the vein. Three: hold the needle still and slide the catheter forward off the needle up to the hub. Never push the needle back into the catheter. Grey is the needle, pink is the catheter and its hub, red is the flash of blood, and blue is the vein.", p)

# 3. order of draw
p = [text(480, 34, "Order of draw", 24, bold=True)]
T = [("1", "Blood cultures", ["bottles", "first"], "#8A8F96", "bottle"), ("2", "Light blue", ["citrate:", "clotting tests"], "#7EC0E6", "t"), ("3", "Red or gold", ["plain or clot", "activator: serum"], "#C23B2E", "t"),
     ("4", "Green", ["heparin:", "plasma tests"], "#3C9A5F", "t"), ("5", "Lavender", ["EDTA: complete", "blood count"], "#9C7BC0", "t"), ("6", "Grey", ["stops sugar use:", "glucose"], "#8E9499", "t")]
for i, (n, nm, use, col, k) in enumerate(T):
    x = 90 + i * 156
    p += [num(x, 76, n)]
    if k == "bottle": p += [path(f"M{x-26},170 q0,-16 14,-20 v-22 h24 v22 q14,4 14,20 v96 h-52 z", "#F6EBDD", NAVY, 3), rect(x - 15, 112, 30, 20, col, NAVY, 4), f'<rect x="{x-23}" y="216" width="46" height="46" fill="#C98F55"/>']
    else: p += [rect(x - 18, 130, 36, 138, "#ffffff", NAVY, 14, 3), f'<rect x="{x-15}" y="180" width="30" height="85" rx="12" fill="{BLOOD}"/>', rect(x - 22, 106, 44, 32, col, NAVY, 5, 3)]
    p += [text(x, 298, nm, 18, bold=True), text(x, 322, use, 16)]
    if i < 5: p += [arrow(x + 52, 190, x + 104, 190, GREY, 3)]
p += [rect(30, 364, 900, 66, AMB, AMBL), text(480, 390, "Butterfly set and the blue tube is first? Fill and throw away a discard tube before it.", 17, "#6B4500", bold=True), text(480, 415, "The air in the tubing would leave the blue tube short of blood.", 17, "#6B4500"),
      text(480, 462, "Cap colours differ between makers and laboratories. Follow your laboratory's chart.", 17, RED, bold=True)]
save("cns14/cns14_order_draw.svg", 960, 482, "Order of draw for blood collection tubes", "Six containers in order from left to right: 1 blood culture bottles, 2 light blue citrate tube for clotting tests, 3 red or gold serum tube, 4 green heparin tube, 5 lavender EDTA tube for the complete blood count, 6 grey tube for glucose. With a butterfly set, if the blue tube is first, fill a discard tube before it. Cap colours differ, so follow the laboratory's chart.", p)

# 4. parts of the set and the drip chamber
p = [text(480, 34, "Parts of a primary IV set, from bag to client", 24, bold=True), bag(150, 66, 120, 130, 0.9, "IV bag"), line(150, 200, 150, 226, NAVY, 6), chamber(150, 226, 0.42), line(150, 296, 150, 560, "#6C8BA8", 5)]
p += [rect(136, 318, 28, 18, "#ffffff", NAVY, 4), path("M150,364 l26,-14", "none", NAVY, 8), rect(134, 402, 32, 52, "#ffffff", NAVY, 5), f'<circle cx="150" cy="420" r="10" fill="{GREY}"/>', path("M150,494 l26,-14", "none", NAVY, 8), rect(140, 556, 20, 24, "#ffffff", NAVY, 4)]
for y, yl, s, d in ((212, 212, "Spike", "sterile: goes into the bag port"), (262, 262, "Drip chamber", "squeeze, fill one third to one half"), (327, 312, "Back-check valve", "stops a piggyback flowing up (some sets)"), (354, 362, "Upper port", "above the pump: for the piggyback"),
                    (424, 412, "Roller clamp", "close it before you spike the bag"), (484, 462, "Lower port", "near the client: for IV push"), (568, 528, "Luer end", "sterile: keep the cap on until you connect")):
    p += [line(174, y, 214, yl, GREY, 2), text(222, yl + 6, s, 18, anchor="start", bold=True), text(222, yl + 28, d, 16, GREY, "start")]
p += [rect(560, 60, 370, 290, "#ffffff", NAVY), text(745, 90, "How full is the drip chamber?", 18, bold=True)]
for x, lv, lab, sub, c, mk in ((622, 0.42, "Right", "1/3 to 1/2", GREEN, tick), (745, 0.06, "Too low", "air gets in", RED, cross), (868, 1.0, "Too full", "no drops to see", RED, cross)):
    p += [line(x, 108, x, 122, NAVY, 6), chamber(x, 122, lv, 46, 112), line(x, 236, x, 252, NAVY, 5), mk(x, 274, c), text(x, 314, lab, 17, c, bold=True), text(x, 336, sub, 16)]
p += [rect(560, 368, 370, 212, OK, GREEN), text(745, 398, "Trace the line every time", 18, GREEN, bold=True), text(580, 428, ["1. Start at the client's IV site.", "2. Run your hand up the tubing.", "3. Stop at each port, clamp and pump.", "4. End at the bag and read its label.", "5. Label each line near the client", "    and near the bag."], 17, NAVY, "start")]
save("cns14/cns14_set.svg", 960, 604, "Parts of an IV set, drip chamber level and tracing the line", "Left: a drawing of an IV line from top to bottom: bag, spike, drip chamber, back-check valve, upper port for the piggyback, roller clamp, lower port for IV push, and the Luer end that connects to the client. Top right: the drip chamber should be one third to one half full. Too low lets air in, and too full hides the drops. Bottom right: trace the line from the client's site up to the bag, and label it near the client and near the bag.", p)

# 5. pump programming
p = [text(480, 34, "From the order to the pump, and back again", 24, bold=True), rect(30, 56, 270, 190, "#ffffff", NAVY), text(165, 84, "The order", 18, bold=True), text(165, 118, ["0.9% sodium chloride IV", "125 mL/h", "for 8 hours"], 18),
     text(165, 208, ["125 mL/h × 8 h", "= 1,000 mL in all"], 17, GREEN, bold=True), arrow(306, 150, 344, 150)]
p += [rect(352, 56, 256, 190, "#5B6673", NAVY, 16), rect(370, 74, 220, 124, "#DDF0E2", DARK, 6), text(384, 98, ["Care area: Medicine", "0.9% sodium chloride", "Rate: 125 mL/h", "VTBI: 1,000 mL", "Time: 8 h 0 min"], 16, DARK, "start", lead=1.32)]
for i, c in enumerate(("#E9EDF1", "#E9EDF1", "#E9EDF1", "#2F6B4F", "#B3261E")): p += [rect(376 + i * 44, 210, 32, 22, c, DARK, 5, 1.5)]
p += [arrow(614, 150, 652, 150), rect(660, 56, 270, 190, OK, GREEN), text(795, 84, "Before you press Start", 18, GREEN, bold=True), text(676, 114, ["1. Right care area and drug", "2. Rate matches the order", "3. Volume is not more than", "    the bag holds", "4. The time makes sense"], 16.5, NAVY, "start")]
p += [rect(30, 266, 900, 116, TINT, RED), text(480, 294, "The pump does what you tell it. It does not know the order, the client or the line.", 18, RED, bold=True),
      text(480, 322, ["1,000 typed for 100.0, or mL/h typed as mg/h, can be fatal. Read the screen aloud, one field at a time,", "against the order and the bag label. A drug library warning means: stop and check, not press again."], 16.5, NAVY),
      text(480, 372, "VTBI = volume to be infused", 16, GREY)]
p += [text(480, 412, "Then trace the line, open the clamps and watch the drip chamber for the first drops.", 18, bold=True)]
save("cns14/cns14_pump.svg", 960, 432, "Programming a pump and checking it", "Left: an order for 0.9 percent sodium chloride at 125 millilitres an hour for 8 hours, which is 1,000 millilitres in all. Centre: a pump screen that shows the care area, fluid, rate of 125, volume to be infused of 1,000 and time of 8 hours. Right: checks before pressing start: the right care area and drug, rate matches the order, volume is not more than the bag holds, and the time makes sense. A warning says that the pump does not know the order, the client or the line.", p)

# 6. gravity drip
p = [text(480, 34, "Same order, two sets: 125 mL/h by gravity", 24, bold=True)]
for x0, nm, df, n, q15, s, c in ((30, "Macrodrip set", 20, 42, "10 to 11", ["125 × 20 ÷ 60 = 41.7", "Round to 42 drops a minute"], NAVY), (500, "Microdrip set", 60, 125, "about 31", ["125 × 60 ÷ 60 = 125", "125 drops a minute"], NAVY)):
    p += [rect(x0, 56, 430, 282, "#ffffff", NAVY), text(x0 + 215, 86, f"{nm}: {df} drops make 1 mL", 19, bold=True), line(x0 + 70, 104, x0 + 70, 118, NAVY, 6 if df == 20 else 3), chamber(x0 + 70, 118, 0.42, 64, 150), line(x0 + 70, 270, x0 + 70, 300, NAVY, 5)]
    if df == 20: p += [path(f"M{x0+70},134 q12,16 0,22 q-12,-6 0,-22 z", VEIN, VEINL, 2)]
    else: p += [path(f"M{x0+70},{y} q5,7 0,10 q-5,-3 0,-10 z", VEIN, VEINL, 1.5) for y in (126, 146, 166)]
    p += [text(x0 + 130, 134, s, 18, anchor="start", bold=True), text(x0 + 130, 208, ["Count for 15 seconds:", f"{q15} drops"], 18, GREEN, "start", True), text(x0 + 130, 276, ["Check again for a full minute", "before you leave."], 16.5, GREY, "start")]
p += [boxed(150, 356, 660, 62, ["drops per minute = mL per hour × drop factor ÷ 60 minutes"], 20, PALE, NAVY, NAVY, True),
      text(480, 448, "The drop factor is printed on the tubing package. Never guess it from the look of the set.", 17, RED, bold=True)]
save("cns14/cns14_gravity.svg", 960, 468, "Counting drops for a gravity infusion", "Two drip chambers for the same order of 125 millilitres an hour. The macrodrip set makes 20 drops in a millilitre: 125 times 20 divided by 60 is 41.7, rounded to 42 drops a minute, or 10 to 11 drops in 15 seconds. The microdrip set makes 60 drops in a millilitre: 125 drops a minute, or about 31 drops in 15 seconds. The formula is drops per minute equals millilitres per hour times drop factor divided by 60.", p)

# 7. flushing
p = [text(480, 34, "Flush, drug, flush, and lock", 24, bold=True)]
for i, (h, s, c, f) in enumerate((("Saline", ["Look for a blood return.", "Flush. No pain, swelling", "or resistance."], NAVY, FLUID), ("Drug", ["Give it at its own rate.", "Watch the client and", "the site."], AMBL, "#F6DFA8"), ("Saline", ["First part: same rate", "as the drug. The tubing", "still holds drug."], NAVY, FLUID), ("Lock", ["Finish with push-pause.", "Clamp and disconnect", "in the cap's order."], GREEN, "#CFE7D8"))):
    x = 30 + i * 230
    p += [rect(x, 56, 210, 170, f, c), num(x + 26, 84, i + 1, c), text(x + 105, 90, h, 20, c, bold=True), text(x + 105, 138, s, 16.5)]
    if i < 3: p += [arrow(x + 211, 140, x + 229, 140, GREY, 4)]
p += [rect(30, 246, 590, 190, "#ffffff", NAVY), text(325, 274, "Push-pause (pulsing) flush", 18, bold=True)]
for i in range(6): p += [rect(60 + i * 88, 300, 50, 44, VEIN, VEINL, 6), text(85 + i * 88, 328, "push", 16, "#10263F", bold=True)]
p += [text(325, 372, "1 mL at a time, with a short stop between.", 17, bold=True), text(325, 400, ["The swirl cleans the catheter wall better in laboratory tests.", "There is little proof yet in clients."], 16, GREY)]
p += [rect(640, 246, 290, 190, TINT, RED), text(785, 274, "Stop if it will not flush", 18, RED, bold=True), text(785, 304, ["Check the clamps and kinks.", "Do not force it.", "Force can split the catheter or", "push a clot into the blood.", "For a central line, use a", "10 mL size syringe."], 16.5)]
save("cns14/cns14_flush.svg", 960, 456, "Flushing before and after an IV drug", "Four boxes in order: 1 saline, look for a blood return and flush without pain, swelling or resistance; 2 drug, at its own rate; 3 saline, the first part at the same rate as the drug because the tubing still holds drug; 4 lock, finish with push-pause, then clamp and disconnect in the order for that cap. Below, push-pause means 1 millilitre at a time with a short stop between. Stop if it will not flush, and do not force it.", p)

# 8. piggyback
p = [text(480, 34, "Piggyback: the higher bag runs first", 24, bold=True), line(250, 60, 250, 470, GREY, 8), line(130, 66, 400, 66, GREY, 6), line(340, 66, 340, 76, NAVY, 3), bag(340, 84, 92, 92, 0.85, "Drug", "#F6DFA8", AMBL)]
p += [line(160, 66, 160, 152, NAVY, 3), bag(160, 160, 120, 130, 0.85, "Primary"), line(340, 182, 340, 196, NAVY, 5), chamber(340, 196, 0.42, 30, 54, "#F6DFA8"), line(160, 296, 160, 306, NAVY, 5), chamber(160, 306, 0.42, 30, 54)]
p += [line(160, 362, 160, 560, "#6C8BA8", 5), path("M340,252 V350 Q340,420 166,426", "none", AMBL, 5), rect(325, 282, 30, 44, "#ffffff", NAVY, 5), f'<circle cx="340" cy="297" r="9" fill="{GREEN}"/>', rect(146, 376, 28, 20, "#ffffff", NAVY, 4), f'<circle cx="160" cy="426" r="9" fill="{NAVY}"/>', rect(108, 456, 104, 66, "#5B6673", NAVY, 8), text(160, 495, "Pump", 17, "#ffffff", bold=True), text(160, 584, "to the client", 16, GREY)]
p += [num(404, 130, 1), num(378, 304, 2), num(124, 386, 3), num(124, 428, 4), num(378, 224, 5), arrow(66, 160, 66, 92, RED, 4), line(52, 84, 290, 84, RED, 2, "6 6"), line(52, 164, 96, 164, RED, 2, "6 6"), text(60, 196, ["height", "gap"], 16, RED, bold=True)]
for n, y, h, d, x2, y2 in ((1, 84, "Hang the drug bag higher", "Lower the primary bag with its hanger. A pump cannot see the height.", 388, 110), (2, 170, "Open the clamp on the drug line", "If it stays closed, the primary runs at the drug's rate. No alarm.", 358, 300), (3, 256, "The back-check valve must be there", "It stops the drug from running up into the primary bag.", 176, 386), (4, 342, "Connect at the port above the pump", "Below the pump, the drug runs by gravity, uncontrolled.", 172, 426), (5, 428, "Watch both drip chambers", "Drug chamber drips. Primary chamber is still.", 0, 0)):
    p += [num(462, y + 10, n), text(490, y + 12, h, 18, anchor="start", bold=True), text(490, y + 38, d, 16, GREY, "start", wrap=54)]
p += [rect(440, 500, 490, 78, TINT, RED), text(685, 528, "Not compatible, or you are not sure?", 18, RED, bold=True), text(685, 556, "Do not connect it here. Ask pharmacy. Use another line.", 17)]
save("cns14/cns14_piggyback.svg", 960, 604, "Setting up a secondary infusion", "An IV pole with a small drug bag hung higher than the primary bag. The drug line has an open roller clamp and joins the primary line at a port above the pump and below a back-check valve. Five numbered checks: hang the drug bag higher; open the clamp on the drug line, because if it stays closed the primary runs at the drug's rate without an alarm; the back-check valve must be there; connect at the port above the pump; and watch both drip chambers, where the drug drips and the primary is still. If the drug is not compatible or you are not sure, use another line.", p)

# 9. IV push timing
p = [text(480, 34, "Timing an IV push: 4 mL over 2 minutes", 24, bold=True), text(480, 64, "4 mL ÷ 2 min = 2 mL a minute, so 1 mL every 30 seconds", 18, GREEN, bold=True)]
X0, W1 = 60, 112
for i in range(4): p += [rect(X0 + i * W1, 96, W1, 62, "#F6DFA8", AMBL, 4), text(X0 + i * W1 + W1 / 2, 133, "1 mL", 18, "#6B4500", bold=True)]
p += [rect(X0 + 4 * W1, 96, W1, 62, FLUID, NAVY, 4), text(X0 + 4.5 * W1, 122, ["1 mL", "flush"], 16, bold=True), rect(X0 + 5 * W1, 96, 250, 62, FLUID, NAVY, 4), text(X0 + 5 * W1 + 125, 122, ["the rest of the flush,", "push-pause"], 16, bold=True)]
for i, t in enumerate(("0:00", "0:30", "1:00", "1:30", "2:00", "2:30")): p += [line(X0 + i * W1, 158, X0 + i * W1, 174, NAVY, 2), text(X0 + i * W1, 194, t, 17, bold=True)]
p += [text(X0 + 2 * W1, 226, "the drug", 18, "#6B4500", bold=True), text(X0 + 4.5 * W1, 226, "same rate", 18, NAVY, bold=True), arrow(X0 + 4.5 * W1, 300, X0 + 4.5 * W1, 240, NAVY),
      rect(350, 302, 580, 92, PALE, NAVY), text(640, 330, "Why the first part of the flush is slow", 18, bold=True), text(640, 356, ["About 1 mL of drug is still in the extension tubing.", "A fast flush would push that drug in all at once."], 17),
      rect(30, 302, 300, 92, TINT, RED), text(180, 330, "Use a clock", 18, RED, bold=True), text(180, 356, ["Watch the second hand.", "Do not count in your head."], 17)]
p += [text(480, 428, "This is an example only. The rate comes from your agency's IV drug manual.", 17, RED, bold=True)]
save("cns14/cns14_push_time.svg", 960, 448, "Timing an IV push drug and its flush", "A time line. A 4 millilitre dose is given over 2 minutes, 1 millilitre every 30 seconds, from 0 to 2 minutes. The first 1 millilitre of the saline flush is given at the same rate, from 2 minutes to 2 minutes 30 seconds, because the extension tubing still holds about 1 millilitre of drug. The rest of the flush is given with push-pause. Use a clock. The rate comes from the agency's IV drug manual.", p)

# 10. three site problems
p = [text(480, 34, "Three site problems, and what to do first", 24, bold=True)]
def arm(x, y): return path(f"M{x},{y+20} C{x+60},{y+8} {x+130},{y+6} {x+190},{y+16} L{x+262},{y+22} V{y+84} L{x+190},{y+92} C{x+130},{y+100} {x+60},{y+98} {x},{y+90} z", SKIN, SKINL, 3)
def cathx(x, y): return line(x, y, x + 62, y, "#C2457E", 8) + line(x + 62, y, x + 92, y, NAVY, 5)
for i, (h, c, fl, signs, act) in enumerate((("Infiltration", NAVY, PALE, ["Ordinary fluid in the tissue", "Swollen, tight, cool, pale", "Leaking, slow flow, alarms"], ["Stop.", "Take the catheter out.", "Raise the arm. Report."]),
      ("Phlebitis", AMBL, AMB, ["The vein is inflamed", "Sore, warm, red", "Red line or hard cord", "along the vein"], ["Stop.", "Take the catheter out.", "Report. Use the other arm."]),
      ("Extravasation", RED, TINT, ["A harmful drug in the tissue", "Burning, stinging pain,", "then blisters, dead skin"], ["Stop. Leave the catheter in.", "Do not flush. Aspirate.", "Call for help now."]))):
    x = 20 + i * 312
    p += [rect(x, 54, 296, 426, "#ffffff", c, 10, 3), text(x + 148, 86, h, 21, c, bold=True), arm(x + 17, 98)]
    if i == 0: p += [ell(x + 140, 152, 70, 34, "#F3E3D8", "#B98E70", 3), line(x + 24, 152, x + 110, 152, VEINL, 5)]
    if i == 1: p += [line(x + 24, 152, x + 150, 152, "#C0392B", 22), line(x + 24, 152, x + 150, 152, "#7E1F16", 6)]
    if i == 2: p += [ell(x + 140, 152, 64, 32, "#C9605A", "#7E1F16", 3), ell(x + 118, 146, 12, 9, "#F3D9B0", "#7E1F16", 2), ell(x + 152, 162, 10, 8, "#F3D9B0", "#7E1F16", 2), line(x + 24, 152, x + 84, 152, VEINL, 5)]
    p += [cathx(x + 140, 152), text(x + 148, 234, signs, 16.5), rect(x + 14, 338, 268, 128, fl, c), text(x + 148, 366, "Do first", 17, c, bold=True), text(x + 148, 396, act, 17, NAVY, bold=True)]
p += [text(480, 512, "Redness is harder to see on brown or black skin. Feel for warmth, swelling, hardness and pain, and compare both arms.", 16, bold=True)]
save("cns14/cns14_site_problems.svg", 960, 532, "Infiltration, phlebitis and extravasation", "Three panels, each with a forearm and a catheter. Infiltration: ordinary fluid in the tissue; swollen, tight, cool and pale; stop, take the catheter out, raise the arm and report. Phlebitis: the vein is inflamed; sore, warm and red, with a red line or hard cord; stop, take the catheter out, report and use the other arm. Extravasation: a harmful drug in the tissue; burning pain, then blisters and dead skin; stop, leave the catheter in, do not flush, aspirate, and call for help now.", p)

# 11. air embolism
p = [text(480, 34, "Air embolism: first actions", 24, bold=True), rect(30, 56, 500, 300, "#ffffff", NAVY), text(280, 84, "Left side, head down", 19, bold=True)]
p += [f'<g transform="translate(560,0) scale(-1,1) rotate(-12 280 230)">' + rect(60, 252, 440, 24, BED, GREY, 5) + ell(112, 214, 32, 32) + path("M146,196 C200,170 270,172 318,188 C372,196 430,210 474,226 q12,8 2,20 C420,252 220,256 150,248 C136,232 136,208 146,196 z", "#A9C2DC", NAVY, 3) + path("M196,200 C226,214 238,232 214,246", "none", SKINL, 12) + "</g>",
      text(420, 338, "head lower than heart", 16, RED, bold=True), text(120, 338, "left side down", 16, GREY)]
p += [rect(550, 56, 380, 300, TINT, RED), text(740, 84, "Suspect it when", 18, RED, bold=True), text(740, 112, ["A line came apart, or was just removed,", "and the client has sudden:"], 16.5), text(580, 168, ["• shortness of breath or cough", "• chest, neck or shoulder pain", "• dizziness, confusion, fear", "• fast heart rate, low blood pressure"], 17, NAVY, "start"),
      text(740, 288, ["Most people tolerate small bubbles.", "Still, remove all the air you can."], 16, GREY)]
for i, (a, b) in enumerate((("Seal it", "Clamp the line or cover the hole"), ("Call", "Emergency team now"), ("Position", "Left side, head down"), ("Oxygen", "100%, by order or directive"), ("Stay", "Vital signs, report, document"))):
    x = 30 + i * 182
    p += [rect(x, 374, 172, 128, PALE, NAVY), num(x + 26, 400, i + 1, RED if i < 2 else NAVY), text(x + 98, 407, a, 18, bold=True), text(x + 86, 444, b, 16.5, wrap=18)]
p += [text(480, 532, "The position is the usual teaching, but the proof for it is weak. Sealing the opening and getting help come first.", 16.5, bold=True)]
save("cns14/cns14_air.svg", 960, 552, "First actions for an air embolism", "Left: a person lies on the left side on a bed tilted so that the head is lower than the heart. Right: suspect an air embolism when a line came apart or was just removed and the client has sudden shortness of breath, cough, chest pain, dizziness, confusion, a fast heart rate or low blood pressure. Below are five actions: 1 seal the opening by clamping or covering it, 2 call the emergency team, 3 position on the left side with the head down, 4 give 100 percent oxygen by order or directive, 5 stay, take vital signs, report and document.", p)

# 12. central line dressing
p = [text(480, 34, "What to look at before and after a PICC dressing change", 23, bold=True), path("M20,150 C160,124 330,118 620,132 V400 C330,424 160,418 20,396 z", SKIN, SKINL, 3), text(34, 176, "Upper arm", 16, "#5A3722", "start", True)]
p += [rect(150, 160, 380, 206, "#ffffff", "#8FA3B7", 16, 3).replace('fill="#ffffff"', 'fill="#ffffff" fill-opacity="0.55"'), line(60, 262, 290, 262, VEINL, 5, "9 8"), rect(262, 236, 60, 52, "#DFF1E5", GREEN, 8, 3), f'<circle cx="292" cy="262" r="5" fill="{DARK}"/>', line(292, 262, 420, 262, "#7A4FA0", 7), rect(410, 228, 62, 68, "#E7EDF3", NAVY, 10, 3), path("M472,254 C520,250 560,226 600,220", "none", "#7A4FA0", 7), path("M472,270 C520,276 560,302 600,308", "none", "#7A4FA0", 7), rect(596, 208, 34, 22, "#ffffff", NAVY, 5), rect(596, 298, 34, 22, "#ffffff", NAVY, 5),
      rect(172, 330, 130, 28, "#ffffff", NAVY, 4, 2), text(237, 350, "date, initials", 15)]
p += [line(292, 312, 292, 322, RED, 3), line(410, 312, 410, 322, RED, 3), line(292, 317, 410, 317, RED, 3)]
def tag(n, x1, y1, x2, y2): return line(x1, y1, x2, y2, NAVY, 2) + num(x1, y1, n)
p += [tag(1, 246, 206, 280, 246), tag(2, 351, 342, 351, 320), tag(3, 441, 194, 441, 226), tag(4, 560, 344, 600, 318), tag(5, 190, 206, 190, 162)]
for i, (a, b) in enumerate((("Site, under the antiseptic pad", "Redness, swelling, pus, pain, bleeding?"), ("Length outside the skin", "Measure it. Has it changed since last time?"), ("Securement device", "Holds the catheter still. Change it as policy says."), ("Caps and clamps", "One cap on each lumen. Clamped if not in use."), ("Clear dressing", "Dry, sealed on all sides, dated."))):
    y = 78 + i * 74
    p += [num(670, y, i + 1), text(696, y + 2, a, 17, anchor="start", bold=True), text(696, y + 25, b, 15.5, GREY, "start", wrap=32)]
p += [rect(30, 436, 900, 64, TINT, RED), text(480, 463, "Moved more than 4 cm out or 2 cm in? Stop the infusion and call.", 18, RED, bold=True), text(480, 488, "The tip may no longer be in the large vein near the heart.", 17)]
save("cns14/cns14_picc_check.svg", 960, 520, "Checking a PICC site and dressing", "A PICC in an upper arm under a clear dressing. Numbered parts: 1 the site, under an antiseptic pad: look for redness, swelling, pus, pain or bleeding; 2 the length of catheter outside the skin, which is measured and compared; 3 the securement device; 4 caps and clamps on each lumen; 5 the clear dressing, dry, sealed and dated. If the catheter has moved more than 4 centimetres out or 2 centimetres in, stop the infusion and call.", p)

# 13. transfusion timeline
p = [text(480, 34, "One unit of red cells: the 4-hour clock", 24, bold=True), line(70, 170, 900, 170, NAVY, 6)]
for x, t, s, c, up in ((70, "Before pickup", ["Order, consent, IV that", "works, baseline vital", "signs (30 min or less", "before the start)"], NAVY, 0), (230, "0 h: blood issued", ["The clock starts when", "the blood leaves", "the blood bank."], RED, 1), (400, "Start", ["Bedside check first.", "50 mL/h. Stay with", "the client."], NAVY, 0), (560, "15 min after start", ["Vital signs. If well, go", "up to the ordered rate."], GREEN, 1), (720, "Usual end", ["About 2 hours.", "Vital signs. Flush", "with saline."], NAVY, 0), (880, "4 h", ["Must be finished.", "Stop if any is left."], RED, 1)):
    p += [f'<circle cx="{x}" cy="170" r="12" fill="{c}"/>']
    a = "start" if x < 100 else "end" if x > 800 else "middle"; xx = 30 if x < 100 else 930 if x > 800 else x
    if up: p += [text(xx, 90, t, 17, c, a, True), text(xx, 112, s, 15.5, NAVY, a, lead=1.2)] if len(s) < 3 else [text(xx, 78, t, 17, c, a, True), text(xx, 99, s, 15.5, NAVY, a, lead=1.2)]
    else: p += [text(xx, 212, t, 17, c, a, True), text(xx, 236, s, 15.5, NAVY, a, lead=1.25)]
p += [rect(400, 163, 160, 14, AMBL, AMBL, 4, 1), text(480, 156, "watch closely", 15.5, "#6B4500", bold=True)]
p += [rect(30, 330, 440, 122, PALE, NAVY), text(250, 358, "In the line", 18, bold=True), text(250, 386, ["Only 0.9% sodium chloride. No drugs.", "Blood set with a filter (170 to 260 microns).", "New set after 4 units or 4 hours."], 16.5),
      rect(490, 330, 440, 122, AMB, AMBL), text(710, 358, "After the unit", 18, "#6B4500", bold=True), text(710, 386, ["Keep watching for at least 30 minutes.", "Reactions can start up to 4 hours later,", "and breathing problems up to 24 hours later."], 16.5)]
save("cns14/cns14_transfusion_time.svg", 960, 472, "Timeline for one unit of red blood cells", "A time line. Before pickup: order, consent, a working IV, and baseline vital signs 30 minutes or less before the start. Zero hours: blood is issued and the clock starts. Start: bedside check first, then 50 millilitres an hour while you stay with the client. Fifteen minutes after the start: vital signs, then go up to the ordered rate if the client is well. Usual end: about 2 hours, with vital signs and a saline flush. Four hours: must be finished. Only 0.9 percent sodium chloride goes in the line, through a filtered blood set. Keep watching for at least 30 minutes afterward.", p)

# 14. reaction
p = [text(480, 34, "Suspected transfusion reaction: do these in order", 24, bold=True)]
A = [("Stop", "the transfusion."), ("Keep the IV open", "with 0.9% sodium chloride and new tubing. Do not flush the blood in the line into the client."), ("Vital signs", "and oxygen saturation. Stay with the client."), ("Check the name", "Armband against the blood label and the papers."), ("Check the unit", "Unit number and blood group against the papers."), ("Call", "the prescriber. Call the emergency team if breathing, blood pressure or airway is in danger."), ("Blood bank", "Report every reaction. Keep the bag and tubing."), ("Document", "signs, times, volume given, who you called.")]
for i, (a, b) in enumerate(A):
    x, y = 30 + (i % 4) * 228, 56 + (i // 4) * 168
    c = RED if i in (0, 5) else NAVY
    p += [rect(x, y, 216, 154, TINT if i in (0, 5) else PALE, c), num(x + 26, y + 28, i + 1, c), text(x + 48, y + 34, a, 17.5, c, "start", True), text(x + 108, y + 66, b, 16, NAVY, wrap=25)]
p += [rect(30, 396, 900, 78, AMB, AMBL), text(480, 423, "Fever, chills, hives, itching, breathing trouble, low or high blood pressure, back or chest pain, red urine,", 16.5, "#6B4500", bold=True), text(480, 448, "or \"I feel that something is wrong\": think reaction, and stop first.", 16.5, "#6B4500", bold=True)]
save("cns14/cns14_reaction.svg", 960, 492, "First actions for a suspected transfusion reaction", "Eight numbered actions in order: 1 stop the transfusion; 2 keep the IV open with 0.9 percent sodium chloride and new tubing, without flushing the blood in the line into the client; 3 take vital signs and oxygen saturation and stay with the client; 4 check the armband against the blood label and papers; 5 check the unit number and blood group; 6 call the prescriber, or the emergency team if breathing, blood pressure or airway is in danger; 7 report to the blood bank and keep the bag and tubing; 8 document. Signs include fever, chills, hives, breathing trouble, changed blood pressure, pain, red urine, or a feeling that something is wrong.", p)
