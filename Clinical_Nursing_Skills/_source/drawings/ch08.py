"""Original drawings for Chapter 8: python drawings\\ch08.py"""
from svgkit import *

SKIN, SKINL, HAIR, BED, BLUE, OK = "#C08A63", "#7A4E30", "#3A2A20", "#D5DEE8", "#5B8DB8", "#EAF3EE"
SHIRT, TROUS, SHIRT2, PURPLE, FEED = "#A9C3DA", "#6E7F91", "#9CC3AF", "#6B4A9A", "#E9D9B8"

def path(d, fill="none", stroke=NAVY, sw=3, extra=""): return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def ell(cx, cy, rx, ry, fill=SKIN, stroke=SKINL, sw=3): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def line(x1, y1, x2, y2, c=NAVY, sw=3, dash=""): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"

def limb(pts, color, w):
    """A thick rounded line with a darker outline, for arms and legs."""
    d = "M" + " L".join(f"{x},{y}" for x, y in pts)
    return path(d, "none", NAVY, w + 5) + path(d, "none", color, w)

# 1. position for eating
p = [text(480, 36, "Sit up to eat, and sit down to help", 24, bold=True)]
p += [line(40, 470, 620, 470, GREY, 4)]
# chair of the client (faces right)
p += [rect(92, 200, 16, 190, "#B9A58A", NAVY, 4), rect(92, 374, 150, 18, "#B9A58A", NAVY, 4), line(104, 392, 104, 468, NAVY, 7), line(232, 392, 232, 468, NAVY, 7)]
p += [limb([(150, 352), (262, 352), (262, 446)], TROUS, 40), path("M240,452 h56 q8,0 8,14 h-64 z", "#444444", NAVY, 2),
      path("M116,372 q-6,-110 12,-150 q30,-22 58,0 q16,60 8,150 z", SHIRT, NAVY, 3), rect(146, 184, 24, 36, SKIN, SKINL, 6),
      ell(164, 152, 36, 42), path("M128,152 q-4,-50 38,-50 q30,0 34,30 q-34,-6 -44,12 q-2,20 -12,34 q-14,-4 -16,-26 z", HAIR, HAIR, 2),
      path("M199,150 q14,12 2,16", SKIN, SKINL, 3), ell(184, 144, 3, 3, "#222222", "#222222", 1), line(186, 174, 196, 172, "#7A2E2E", 3)]
p += [limb([(158, 240), (196, 296), (276, 296)], SHIRT, 22), ell(284, 296, 11, 10)]
# table
p += [rect(252, 308, 180, 14, "#CDB48F", NAVY, 3), line(342, 322, 342, 468, NAVY, 8), path("M300,308 q4,-18 14,-18 h40 q10,0 14,18 z", "#FFFFFF", NAVY, 2)]
# helper (faces left), seated
p += [rect(552, 226, 14, 164, "#B9A58A", NAVY, 4), rect(436, 374, 130, 18, "#B9A58A", NAVY, 4), line(448, 392, 448, 468, NAVY, 7), line(556, 392, 556, 468, NAVY, 7)]
p += [limb([(512, 352), (412, 352), (412, 446)], TROUS, 38), path("M434,452 h-56 q-8,0 -8,14 h64 z", "#444444", NAVY, 2),
      path("M546,372 q6,-110 -12,-150 q-30,-22 -58,0 q-16,60 -8,150 z", SHIRT2, NAVY, 3), rect(492, 184, 24, 36, "#8D5A3B", "#5E3A25", 6),
      ell(498, 152, 36, 42, "#8D5A3B", "#5E3A25"), path("M534,156 q6,-54 -36,-54 q-32,0 -36,30 q34,-8 46,12 q0,20 12,36 q12,-4 14,-24 z", HAIR, HAIR, 2),
      path("M463,150 q-14,12 -2,16", "#8D5A3B", "#5E3A25", 3), ell(478, 144, 3, 3, "#222222", "#222222", 1), path("M466,174 q8,6 16,2", "none", "#4A1E1E", 3)]
p += [limb([(498, 240), (440, 280), (352, 238)], SHIRT2, 22), ell(344, 234, 11, 10, "#8D5A3B", "#5E3A25"), line(340, 230, 232, 190, GREY, 5), ell(226, 187, 13, 6, "#E8E8E8", GREY, 2)]
p += [line(206, 144, 456, 144, GREEN, 3, "8 7"), text(331, 132, "same eye level", 18, GREEN, bold=True)]
notes = ["Hips and knees bent,", "back supported", "", "Head in the middle,", "tipped slightly forward", "", "Feet flat on the floor", "or a footrest", "", "Spoon comes from", "below the mouth", "", "Stay upright for at least", "30 minutes after eating"]
p.append(rect(660, 70, 270, 402, PALE))
y = 104
for s in notes:
    if s: p.append(text(680, y, s, 18, GREEN if s.startswith(("Stay", "30")) else NAVY, "start", True)); y += 26
    else: y += 14
save("cns08/cns08_feeding_position.svg", 960, 496, "Position for eating", "A client sits upright in a chair at a table with hips and knees bent and feet flat on the floor. The head is in the middle and tipped slightly forward. A helper sits beside the table at the same eye level and offers a spoon from below the mouth. The client stays upright for at least 30 minutes after eating.", p)

# 2. before, during, stop
p = [text(480, 36, "Check before, watch during, stop at the first warning sign", 24, bold=True)]
cols = [("BEFORE", GREEN, OK, ["Awake and alert", "Upright, head forward", "Mouth clean and moist", "Dentures in, if worn", "Right texture and", "right thickness", "Suction working, if", "the plan calls for it"]),
        ("DURING", NAVY, PALE, ["One small mouthful", "Wait for the swallow", "Mouth clear before", "the next mouthful", "No talking with food", "in the mouth", "Their pace, not yours", "Voice still clear?"]),
        ("STOP", RED, TINT, ["Coughing or choking", "Wet, gurgling voice", "Short of breath", "Change of colour", "Drop in oxygen level", "Food held in the cheeks", "Too sleepy to eat", "Stay, and call for help"])]
for i, (h, c, f, items) in enumerate(cols):
    x = 30 + i * 306
    p += [rect(x, 62, 288, 330, f, c), rect(x, 62, 288, 44, c, c), text(x + 144, 91, h, 20, "#ffffff", bold=True)]
    cont = {"right thickness", "the plan calls for it", "the next mouthful", "in the mouth"}
    y = 138
    for s in items:
        p.append(text(x + (40 if s in cont else 22), y, s if s in cont else "• " + s, 18, c, "start", s.startswith("Stay")))
        y += 26 if s in cont else 33
        if items.index(s) + 1 < len(items) and items[items.index(s) + 1] in cont: y -= 8
save("cns08/cns08_meal_stop.svg", 960, 412, "Before, during and when to stop", "Before: awake and alert; upright with the head forward; mouth clean and moist; dentures in, if worn; right texture and thickness; suction working if the plan calls for it. During: one small mouthful; wait for the swallow; mouth clear before the next mouthful; no talking with food in the mouth; the client's pace; a clear voice. Stop for coughing or choking, a wet gurgling voice, shortness of breath, a change of colour, a drop in oxygen level, food held in the cheeks, or a client too sleepy to eat. Stay, and call for help.", p)

# 3. reading a volume
p = [text(480, 36, "Read the volume at eye level", 24, bold=True), line(60, 430, 620, 430, GREY, 5)]
X0, X1, YB, K = 360, 540, 420, 0.56      # 0 mL at y = YB, K px per mL
Y = lambda v: YB - v * K
p += [path(f"M{X0},{Y(300)-10} Q{(X0+X1)/2},{Y(300)+10} {X1},{Y(300)-10} V{YB} H{X0} z", "#F2DE9B", "#B08B25", 2), path(f"M{X0},80 V{YB} H{X1} V80", "none", NAVY, 5)]
for v in range(0, 551, 50):
    big = v % 100 == 0
    p.append(line(X1, Y(v), X1 - (38 if big else 20), Y(v), NAVY, 3 if big else 2))
    if big: p.append(text(X1 + 12, Y(v) + 6, f"{v}", 17, anchor="start", bold=True))
p += [text(X1 + 12, Y(550) - 6, "mL", 17, anchor="start", bold=True)]
ey = Y(300)
p += [path(f"M70,{ey} q50,-44 100,0 q-50,44 -100,0 z", "#FFFFFF", NAVY, 4), ell(128, ey, 20, 20, "#4A3020", "#2B1B10"), ell(134, ey, 8, 8, "#111111", "#111111"), line(182, ey, X0 - 8, ey, GREEN, 4, "10 8"), line(X0, ey, X1 - 40, ey, GREEN, 3, "10 8"),
      text(120, ey - 56, "eyes level", 18, GREEN, bold=True), text(120, ey + 70, "with the fluid", 18, GREEN, bold=True)]
p += [rect(650, 80, 280, 340, PALE)]
for i, s in enumerate(["1. Gloves on. Pour into a", "    marked container.", "2. Set it on a flat surface.", "3. Bend down so your eyes", "    are level with the fluid.", "4. Read the bottom of", "    the curve.", "5. Write the number at once,", "    in millilitres (mL)."]):
    p.append(text(668, 118 + i * 30, s.replace("    ", "\u00a0\u00a0\u00a0\u00a0"), 18, anchor="start", bold=s[0].isdigit()))
p.append(text(790, 402, "This reads 300 mL", 19, GREEN, bold=True))
save("cns08/cns08_read_volume.svg", 960, 452, "Reading a volume at eye level", "A measuring cylinder marked from 0 to 500 mL stands on a flat surface. An eye is level with the surface of the fluid. The surface is curved, and the lowest point of the curve is at 300 mL. Pour with gloves on, set the container on a flat surface, read at eye level, read the bottom of the curve, and write the number at once in millilitres.", p)

# 4. intake and output worked example
p = [text(480, 36, "Intake and output for one 8-hour shift", 24, bold=True)]
I = [("Tea", 180), ("Juice", 120), ("Ice chips, 200 mL cup", 100), ("Gelatin", 120), ("Water with pills", 60), ("IV fluid, 75 mL/h for 8 h", 600), ("IV antibiotic", 100)]
O = [("Urine, 325 + 250 + 275", 850), ("Emesis", 120), ("Wound drain", 45)]
assert sum(v for _, v in I) == 1280 and sum(v for _, v in O) == 1015
for x, h, rows, c, f in ((30, "INTAKE (mL)", I, NAVY, PALE), (500, "OUTPUT (mL)", O, "#7A5A12", "#FBF4DF")):
    p += [rect(x, 58, 430, 330, f, c), text(x + 215, 90, h, 20, c, bold=True), line(x + 16, 102, x + 414, 102, c, 2)]
    for i, (s, v) in enumerate(rows):
        p += [text(x + 20, 132 + i * 30, s, 18, NAVY, "start"), text(x + 410, 132 + i * 30, str(v), 18, NAVY, "end", True)]
    p += [line(x + 16, 340, x + 414, 340, c, 2), text(x + 20, 370, "Total", 20, c, "start", True), text(x + 410, 370, str(sum(v for _, v in rows)), 20, c, "end", True)]
p += [rect(30, 406, 900, 60, OK, GREEN), text(480, 444, "Balance = intake − output = 1280 − 1015 = +265 mL", 22, GREEN, bold=True)]
save("cns08/cns08_io_balance.svg", 960, 484, "Intake and output, a worked example", "Intake in millilitres: tea 180, juice 120, ice chips 100 for a 200 mL cup, gelatin 120, water with pills 60, IV fluid 600 for 75 mL per hour for 8 hours, IV antibiotic 100, total 1280. Output in millilitres: urine 850, emesis 120, wound drain 45, total 1015. The balance is intake minus output, 1280 minus 1015, which is plus 265 mL.", p)

# 5. tube length
p = [text(480, 36, "How long should the tube be?", 24, bold=True)]
# head in profile, facing right, and upper body
p += [path("M60,480 V300 Q70,262 150,252 L166,226 H236 L250,256 Q330,268 344,310 V480 z", SHIRT, NAVY, 3),
      path("M150,252 L166,214 H238 L250,256 Q200,286 150,252 z", SKIN, SKINL, 3),
      path("M130,150 Q122,62 206,58 Q282,60 280,120 Q280,132 284,140 L304,166 Q306,176 288,178 Q290,190 284,194 Q288,204 280,208 Q282,236 246,236 Q206,238 180,226 Q134,206 130,150 z", SKIN, SKINL, 3),
      path("M130,158 Q112,50 210,50 Q276,52 280,100 Q240,94 226,112 Q222,140 204,138 Q190,132 182,152 Q180,192 168,204 Q136,190 130,158 z", HAIR, HAIR, 2),
      ell(262, 138, 4, 4, "#222222", "#222222", 1), path("M280,200 q-14,4 -20,0", "none", "#7A2E2E", 3), path("M196,146 q22,-10 22,12 q0,20 -14,28 q-8,-4 -6,-18 z", SKIN, SKINL, 3)]
xx, xy = 204, 432
p += [line(304, 170, 208, 184, RED, 5), line(204, 186, xx, xy, RED, 5), ell(304, 170, 7, 7, RED, RED, 1), ell(206, 186, 7, 7, RED, RED, 1), ell(xx, xy, 7, 7, RED, RED, 1)]
p += [text(318, 168, "N: tip of the nose", 18, RED, "start", True), line(118, 200, 196, 188, RED, 2), text(16, 196, "E: earlobe", 18, RED, "start", True),
      text(218, 428, "X: xiphoid,", 18, RED, "start", True), text(218, 452, "lower tip of the", 17, RED, "start"), text(218, 474, "breastbone", 17, RED, "start")]
p += [rect(500, 66, 430, 396, PALE), text(715, 98, "Example: N to E to X measures 50 cm", 20, bold=True)]
rows = [("NEX alone", "50 cm", "Often too short", RED, "#FFFFFF"), ("NEX or XEN, plus 10 cm", "60 cm", "Rarely too short, often too long", NAVY, "#FFFFFF"), ("Corrected NEX (CoNEX)", "55.7 cm", "(50 × 0.38696) + 30.37 + 6", GREEN, OK)]
for i, (a, b, c, col, f) in enumerate(rows):
    y = 118 + i * 82
    p += [rect(516, y, 398, 70, f, col), text(532, y + 30, a, 19, col, "start", True), text(898, y + 30, b, 20, col, "end", True), text(532, y + 56, c, 17, NAVY, "start")]
p += [text(715, 396, "Use your agency's method.", 19, bold=True), text(715, 428, "No method is safe without", 19, RED, bold=True), text(715, 452, "an X-ray check.", 19, RED, bold=True)]
save("cns08/cns08_tube_length.svg", 960, 484, "Measuring the length of a nasogastric tube", "A head and chest in profile. A red line goes from the tip of the nose, N, to the earlobe, E, and down to the xiphoid, X, the lower tip of the breastbone. For a measure of 50 cm: NEX alone gives 50 cm and is often too short; NEX or XEN plus 10 cm gives 60 cm and is rarely too short but often too long; corrected NEX, or CoNEX, which is 50 times 0.38696 plus 30.37 plus 6, gives 55.7 cm. Use your agency's method. No method is safe without an X-ray check.", p)

# 6. placement decision path
p = [text(480, 36, "Is this tube safe to use?", 24, bold=True)]
p += [boxed(40, 62, 400, 56, "New tube, placed blindly", 20, NAVY, NAVY, "#ffffff", True), boxed(520, 62, 400, 56, "Tube already confirmed by X-ray", 20, NAVY, NAVY, "#ffffff", True), arrow(240, 118, 240, 146), arrow(720, 118, 720, 146)]
p += [boxed(40, 150, 400, 88, ["X-ray that shows the whole tube,", "read by a qualified person,", "with the result in the record"], 18), boxed(520, 150, 400, 178, ["Check every time before use, and every", "4 hours during a continuous feed:", "• mark still at the nostril, same length", "• tube not coiled in the mouth", "• client breathing as usual", "• pH, if policy says so (5.5 or lower)"], 18)]
p += [arrow(240, 238, 240, 270), boxed(40, 274, 400, 54, ["Mark the tube at the nostril. Record cm."], 18)]
p += [arrow(150, 328, 150, 366, GREEN), arrow(620, 328, 620, 350, GREEN), path("M620,346 H400 V362", "none", GREEN, 3), arrow(400, 346, 400, 366, GREEN), arrow(820, 328, 820, 366, RED)]
p = [s for s in p if 'x1="620" y1="328"' not in s] + [line(620, 328, 620, 346, GREEN, 3)]
p += [text(640, 350, "all as expected", 17, GREEN, "start", True), boxed(40, 370, 440, 56, "Safe to use", 22, OK, GREEN, GREEN, True),
      boxed(560, 370, 360, 84, ["Anything different, or any doubt:", "do not use. Ask for an X-ray."], 19, TINT, RED, RED, True)]
p += [text(250, 452, "Never use: air and a stethoscope, or bubbles in water", 17, RED, bold=True)]
save("cns08/cns08_placement_path.svg", 960, 474, "Is this tube safe to use?", "Flow chart with two starting points. A new tube that was placed blindly needs an X-ray that shows the whole tube, read by a qualified person, with the result in the record; then mark the tube at the nostril and record the length; then it is safe to use. A tube already confirmed by X-ray is checked every time before use and every 4 hours during a continuous feed: mark at the nostril, tube not coiled in the mouth, breathing as usual, and pH of 5.5 or lower if policy says so. If all is as expected it is safe to use. If anything is different, or there is any doubt, do not use it and ask for an X-ray. Never use air and a stethoscope, or bubbles in water.", p)

# 7. bed angle and line
p = [text(480, 36, "Head of the bed at 30° to 45° during feeding", 24, bold=True)]
import math
hx, hy = 330, 330
a = math.radians(38)
ux, uy = -math.cos(a), -math.sin(a)          # along the raised back, toward the head
nx, ny = math.sin(a) * -1 * -1, -math.cos(a)  # up from the mattress
L = 250
def pt(d, n): return hx + ux * d + nx * n, hy + uy * d + ny * n
q = [pt(0, 0), pt(L, 0), pt(L, -26), pt(0, -26)]
p += [rect(40, 356, 620, 16, "#8FA3B8", NAVY, 4), line(80, 372, 80, 440, NAVY, 8), line(630, 372, 630, 440, NAVY, 8), line(40, 442, 900, 442, GREY, 4),
      path("M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in q) + " z", BED, NAVY, 3), rect(330, 330, 320, 26, BED, NAVY, 4)]
# body
t0, t1 = pt(-6, 22), pt(150, 22); hd = pt(206, 34); nose = (hd[0] + 34, hd[1] - 22)
p += [limb([(t0[0], t0[1]), (470, 302), (610, 310)], TROUS, 34), limb([t0, t1], SHIRT, 48), ell(round(hd[0]), round(hd[1]), 36, 34), path(f"M{hd[0]-34:.0f},{hd[1]+12:.0f} q-10,-48 34,-48 q20,0 26,10 q-30,6 -30,44 q-18,12 -30,-6 z", HAIR, HAIR, 2),
      ell(round(hd[0] + 20), round(hd[1] - 14), 3, 3, "#222222", "#222222", 1)]
p += [path("M372,324 H650 V338 H372 Z", "#FFFFFF", NAVY, 2)]
# angle
p += [line(330, 330, 110, 330, GREY, 2, "7 6"), path(f"M{330-120},330 A120,120 0 0 1 {330-120*math.cos(a):.0f},{330-120*math.sin(a):.0f}", "none", GREEN, 4), rect(84, 284, 104, 36, OK, GREEN, 6, 2), text(136, 309, "30° to 45°", 18, GREEN, bold=True)]
# pole, container, pump
p += [line(800, 70, 800, 440, NAVY, 6), line(760, 440, 840, 440, NAVY, 7), line(770, 74, 800, 74, NAVY, 5), rect(740, 84, 60, 96, FEED, NAVY, 8), rect(740, 84, 60, 22, PURPLE, NAVY, 6), rect(756, 246, 92, 70, "#FFFFFF", NAVY, 8), rect(768, 256, 68, 26, OK, GREEN, 4, 2), text(802, 276, "60", 18, GREEN, bold=True), text(802, 306, "mL/h", 15)]
p += [path("M770,180 C770,214 786,220 788,246", "none", PURPLE, 5), path(f"M756,290 C660,300 560,240 470,200 C400,168 300,110 {nose[0]:.0f},{nose[1]+6:.0f}", "none", PURPLE, 5)]
p += [text(560, 112, "label: name, formula,", 17, anchor="start", bold=True), text(560, 134, "date and time hung", 17, anchor="start", bold=True), text(560, 178, "follow the line from", 18, PURPLE, "start", True), text(560, 202, "container to client", 18, PURPLE, "start", True), text(860, 276, "feeding", 17, anchor="start", bold=True), text(860, 298, "pump", 17, anchor="start", bold=True)]
p += [text(360, 420, "Stop the feed before you lay the bed flat.", 19, RED, bold=True)]
save("cns08/cns08_bed_angle.svg", 960, 460, "Head of the bed during tube feeding", "A client lies in bed with the head of the bed raised between 30 and 45 degrees. A labelled formula container hangs from a pole. A purple feeding line runs from the container through a feeding pump, set at 60 mL per hour, to a tube in the client's nose. Follow the line from the container to the client. Stop the feed before you lay the bed flat.", p)

# 8. medication sequence
p = [text(480, 36, "One medication at a time, with water in between", 24, bold=True)]
seq = [(["Stop", "the feed"], PALE, NAVY), (["Check", "the tube"], PALE, NAVY), (["Water", "flush"], "#DCEBF7", "#1F5E8C"), (["Medication", "1"], TINT, RED), (["Water", "flush"], "#DCEBF7", "#1F5E8C"), (["Medication", "2"], TINT, RED), (["Water", "flush"], "#DCEBF7", "#1F5E8C")]
for i, (s, f, c) in enumerate(seq):
    x = 20 + i * 134
    p.append(boxed(x, 64, 112, 84, s, 18, f, c, c, True))
    if i < 6: p.append(arrow(x + 113, 106, x + 133, 106))
p += [rect(20, 172, 448, 190, OK, GREEN), text(244, 204, "Do", 20, GREEN, bold=True)]
for i, s in enumerate(["Use the flush volume in the order or policy", "Give each one by itself, in its own cup", "Use enteral syringes only", "Count all the water as intake", "Restart the feed when it is safe to"]): p.append(text(40, 236 + i * 28, "• " + s, 18, GREEN, "start"))
p += [rect(492, 172, 448, 190, TINT, RED), text(716, 204, "Never", 20, RED, bold=True)]
for i, s in enumerate(["Mix medications together", "Add medication to the formula", "Crush extended-release or enteric-coated", "Use an IV (luer) syringe", "Force a blocked tube"]): p.append(text(512, 236 + i * 28, "• " + s, 18, RED, "start"))
save("cns08/cns08_med_sequence.svg", 960, 382, "Giving medications through an enteral tube", "Seven steps in order: stop the feed, check the tube, water flush, medication 1, water flush, medication 2, water flush. Do: use the flush volume in the order or policy; give each one by itself, in its own cup; use enteral syringes only; count all the water as intake; restart the feed when it is safe to. Never: mix medications together; add medication to the formula; crush extended-release or enteric-coated products; use an IV luer syringe; or force a blocked tube.", p)

# 9. gastrostomy tube out
p = [text(480, 36, "The gastrostomy tube has come out", 24, bold=True), boxed(130, 58, 700, 62, ["Stop the feed. Cover the opening with a clean dressing.", "Find out when the tube was first inserted. Call for help now."], 18, NAVY, NAVY, "#ffffff", True),
     arrow(300, 120, 250, 152, RED), arrow(660, 120, 710, 152)]
p += [boxed(30, 156, 430, 50, "Less than 4 weeks ago, or not known", 20, RED, RED, "#ffffff", True), rect(30, 206, 430, 152, TINT, RED)]
for i, s in enumerate(["This is an emergency.", "The stomach may not be sealed to the", "abdominal wall, so formula can leak inside.", "Put NOTHING in the opening.", "The physician replaces the tube."]): p.append(text(50, 236 + i * 27, s, 18, RED, "start", i in (0, 3)))
p += [boxed(500, 156, 430, 50, "More than 4 weeks ago", 20, NAVY, NAVY, "#ffffff", True), rect(500, 206, 430, 152, PALE)]
for i, s in enumerate(["Urgent: the opening starts to close", "very soon.", "A trained person replaces the tube, or", "holds the tract open, by order and policy.", "If nobody can do this, send to emergency."]): p.append(text(520, 236 + i * 27, s, 18, NAVY, "start", i in (0, 1)))
p += [arrow(245, 358, 245, 384, RED), arrow(715, 358, 715, 384), boxed(30, 388, 900, 50, "Do not use the new tube until its position has been confirmed.", 20, OK, GREEN, GREEN, True)]
save("cns08/cns08_tube_out.svg", 960, 456, "What to do when a gastrostomy tube comes out", "Stop the feed. Cover the opening with a clean dressing. Find out when the tube was first inserted and call for help now. If it was less than 4 weeks ago, or not known, this is an emergency: the stomach may not be sealed to the abdominal wall, so formula can leak inside. Put nothing in the opening. The physician replaces the tube. If it was more than 4 weeks ago, it is urgent because the opening starts to close very soon: a trained person replaces the tube, or holds the tract open, by order and policy. If nobody can do this, send the client to emergency. In both cases, do not use the new tube until its position has been confirmed.", p)
