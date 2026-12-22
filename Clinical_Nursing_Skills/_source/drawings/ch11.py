"""Original drawings for Chapter 11: python drawings\\ch11.py"""
from svgkit import *

OK, BLUE, AMBER, AMBT = "#EAF3EE", "#2C6E9B", "#8A5A00", "#FFF6E0"
SKIN, SKIN_D, URINE, GLASS = "#E7B995", "#8D5A3B", "#F2D25C", "#F4F9FD"
def line(x1, y1, x2, y2, c=NAVY, sw=3, dash=""): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
def path(d, fill="none", stroke=NAVY, sw=3, extra=""): return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"{extra}/>'
def circle(x, y, r, fill, stroke=NAVY, sw=3): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def ell(x, y, rx, ry, fill, stroke=NAVY, sw=3): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def title(s): return text(480, 38, s, 24, bold=True)
def num(x, y, n, c=NAVY): return circle(x, y, 18, c, c) + text(x, y + 7, str(n), 20, "#FFFFFF", bold=True)
def tick(x, y, c=GREEN): return path(f"M{x-9},{y} L{x-2},{y+8} L{x+11},{y-9}", "none", c, 5)
def cross(x, y, c=RED): return line(x - 9, y - 9, x + 9, y + 9, c, 5) + line(x + 9, y - 9, x - 9, y + 9, c, 5)

# 1. label at the bedside
p = [title("One client, one specimen, one label, at the bedside")]
S = [("Check", ["Order, requisition,", "right container,", "expiry date"]), ("Identify", ["Two identifiers:", "ask the client, and", "compare with the band"]), ("Collect", ["Put the specimen", "in the container.", "Close the lid."]),
     ("Label now", ["In front of the client,", "before you step away.", "Date, time, your ID."]), ("Match", ["Label, requisition and", "band all say the", "same person"]), ("Bag and send", ["Specimen inside, paper", "in the outside pocket.", "Right temperature."])]
for i, (h, t) in enumerate(S):
    x, y = 20 + (i % 3) * 315, 64 + (i // 3) * 186
    k = GREEN if i in (3, 4) else NAVY
    p += [rect(x, y, 290, 154, OK if k == GREEN else PALE, k), num(x + 32, y + 33, i + 1, k), text(x + 60, y + 40, h, 20, k, "start", True), text(x + 145, y + 80, t, 18)]
    if i % 3 < 2: p.append(arrow(x + 292, y + 77, x + 313, y + 77))
p += [path("M795,220 L795,234 L165,234 L165,246", "none", NAVY, 3, ' marker-end="url(#a1E3A5F)"')]
p += [rect(20, 428, 920, 78, TINT, RED), text(480, 458, "Never carry empty containers that already have a label, or full containers that do not.", 18, RED, bold=True), text(480, 486, "If the label is missing or wrong, do not guess. Collect a new specimen.", 18, RED)]
save("cns11/cns11_label.svg", 960, 524, "Labelling a specimen at the bedside",
     "Six steps in order. 1, check the order, requisition, container and expiry date. 2, identify the client with two identifiers. 3, collect the specimen and close the lid. 4, label it now, in front of the client, with date, time and your ID. 5, match the label, requisition and band. 6, bag and send, with the paper in the outside pocket and at the right temperature. A warning says never to carry empty containers that already have a label or full containers that do not. If the label is missing or wrong, collect a new specimen.", p)

# 2. order of draw
p = [title("Order of draw for blood tubes")]
T = [("Blood culture", "bottles", "#F0E3B2", "Always first", "Broth"), ("Light blue", "", "#8EC6EA", "Citrate", "Fill to the line"), ("Red or gold", "", "#C62828", "Plain, or clot", "activator"),
     ("Green", "", "#2E7D32", "Heparin", ""), ("Lavender", "or pink", "#B39DDB", "EDTA", "Has potassium"), ("Grey", "", "#9E9E9E", "Fluoride", "For glucose")]
for i, (n1, n2, c, a, b) in enumerate(T):
    x = 22 + i * 154; cx = x + 73
    p += [rect(x, 60, 146, 344, "#FFFFFF", NAVY), num(cx, 88, i + 1)]
    if i == 0:
        for dx in (-34, 34):
            p += [rect(cx + dx - 25, 154, 50, 104, c, NAVY, 8), rect(cx + dx - 12, 126, 24, 30, c, NAVY, 3), rect(cx + dx - 16, 114, 32, 16, "#555555", NAVY, 3)]
    else:
        p += [path(f"M{cx-17},140 L{cx-17},242 A17,17 0 0 0 {cx+17},242 L{cx+17},140 Z", GLASS, NAVY, 3), path(f"M{cx-15},180 L{cx-15},242 A15,15 0 0 0 {cx+15},242 L{cx+15},180 Z", "#9C2A2A", "#9C2A2A", 1), rect(cx - 23, 114, 46, 34, c, NAVY, 5)]
        if i == 2: p += [path(f"M{cx},116 L{cx+21},116 L{cx+21},146 L{cx},146 Z", "#E0B030", "#E0B030", 1), rect(cx - 23, 114, 46, 34, "none", NAVY, 5)]
    p += [text(cx, 292, [n1, n2] if n2 else n1, 18, bold=True), text(cx, 344, [a, b] if b else a, 16)]
    if i < 5: p.append(arrow(x + 146, 88, x + 156, 88, NAVY, 2))
p += [boxed(22, 420, 452, 62, ["Cap colours differ between makers.", "Read the label on the tube."], 18, AMBT, AMBER, AMBER, True), boxed(486, 420, 452, 62, ["Turn each tube over gently, right away.", "Do not shake."], 18, OK, GREEN, GREEN, True)]
save("cns11/cns11_tubes.svg", 960, 500, "Order of draw for blood tubes",
     "Six containers in the order they are filled. 1, blood culture bottles, always first. 2, light blue cap, citrate, fill to the line. 3, red or gold cap, plain or clot activator. 4, green cap, heparin. 5, lavender or pink cap, EDTA, which adds potassium. 6, grey cap, fluoride, for glucose. Notes: cap colours differ between makers, so read the label on the tube. Turn each tube over gently right away and do not shake.", p)

# 3. finger puncture site
p = [title("Where to puncture the finger")]
def fing(x, y, w, h, a, c=SKIN): return f'<g transform="rotate({a} {x} {y})">' + path(f"M{x-w/2},{y} L{x-w/2},{y-h+w/2} A{w/2},{w/2} 0 0 1 {x+w/2},{y-h+w/2} L{x+w/2},{y} Z", c, SKIN_D, 3) + "</g>"
hx, hy = 250, 360
p += [rect(20, 60, 450, 424, "#FFFFFF", NAVY)]
p += [fing(hx - 74, hy - 72, 44, 138, -10), fing(hx - 26, hy - 88, 46, 162, -3), fing(hx + 24, hy - 86, 44, 150, 4), fing(hx + 70, hy - 66, 38, 114, 12), fing(hx - 92, hy + 30, 50, 130, -52)]
p += [path(f"M{hx-98},{hy-84} C{hx-60},{hy-106} {hx+60},{hy-106} {hx+92},{hy-72} L{hx+84},{hy+40} C{hx+74},{hy+84} {hx-58},{hy+88} {hx-84},{hy+52} Z", SKIN, SKIN, 1)]
p += [tick(hx - 34, hy - 218), tick(hx + 34, hy - 204), text(hx - 36, hy - 264, "Middle", 18, GREEN, bold=True), text(hx + 62, hy - 246, "Ring", 18, GREEN, bold=True)]
p += [cross(hx + 90, hy - 148), text(hx + 148, hy - 178, ["Little", "finger"], 17, RED, bold=True), cross(hx - 170, hy - 30), text(hx - 176, hy + 62, "Thumb", 17, RED, bold=True)]
p += [text(hx - 148, hy - 194, ["Index:", "only if", "needed"], 16, AMBER, bold=True)]
p += [text(245, 470, "Palm side. Change fingers each time.", 17, bold=True)]
p += [rect(490, 60, 450, 424, "#FFFFFF", NAVY)]
fx = 715
p += [path(f"M{fx-72},400 L{fx-72},190 A72,82 0 0 1 {fx+72},190 L{fx+72},400 Z", SKIN, SKIN_D, 3)]
for r in (12, 26, 40): p.append(path(f"M{fx-r},226 A{r},{r*1.25} 0 0 1 {fx+r},226 M{fx-r},226 C{fx-r},256 {fx-r+4},268 {fx-r+2},282 M{fx+r},226 C{fx+r},256 {fx+r-4},268 {fx+r-2},282", "none", SKIN_D, 1.5))
p += [ell(fx - 58, 226, 11, 34, "#8CC9A6", GREEN, 3), ell(fx + 58, 226, 11, 34, "#8CC9A6", GREEN, 3)]
p += [text(fx - 88, 176, ["Yes: the side", "of the pad"], 18, GREEN, "end", True), arrow(fx - 112, 206, fx - 74, 222, GREEN)]
p += [text(fx + 88, 290, ["No: the centre", "of the pad"], 17, RED, "start", True), arrow(fx + 92, 272, fx + 8, 240, RED)]
p += [text(fx, 92, "No: the tip", 17, RED, bold=True), arrow(fx, 98, fx, 122, RED)]
p += [text(715, 432, "The sides have fewer nerve endings.", 17, bold=True), text(715, 460, "Never use a swollen, bruised or cold finger.", 17)]
save("cns11/cns11_finger.svg", 960, 502, "Sites for a finger puncture",
     "Left: the palm side of a hand. The middle and ring fingers are marked yes. The thumb and little finger are marked no. The index finger is used only if needed. Change fingers each time. Right: a close view of a fingertip. Green zones on each side of the pad are marked yes. The centre of the pad and the tip are marked no. The sides have fewer nerve endings. Never use a swollen, bruised or cold finger.", p)

# 4. dipstick
p = [title("Dip, drain, hold flat, and read on time")]
PADS = ["#7FB7B0", "#EBD98A", "#E9C46A", "#D98E6C", "#C9D7A1", "#B9A5C9"]
def strip(x, y, w=14, pads=True, a=0):
    g = [rect(x - w / 2, y, w, 130, "#FFFFFF", GREY, 2, 2)] + [rect(x - w / 2 + 1, y + 50 + j * 13, w - 2, 10, c, c, 0, 0) for j, c in enumerate(PADS)]
    return f'<g transform="rotate({a} {x} {y+60})">' + "".join(g) + "</g>"
def cup(x, y, w=96, h=84, fill=40): return path(f"M{x-w/2+4},{y+h-fill} L{x+w/2-4},{y+h-fill} L{x+w/2-8},{y+h} L{x-w/2+8},{y+h} Z", URINE, URINE, 1) + path(f"M{x-w/2},{y} L{x-w/2+8},{y+h} L{x+w/2-8},{y+h} L{x+w/2},{y}", "none", NAVY, 3)
W4 = [("Dip and pull out", "at once"), ("Drag the edge", "along the rim"), ("Blot the edge.", "Hold it flat."), ("Read each pad at", "its own time")]
for i, (a, b) in enumerate(W4):
    x = 20 + i * 235; cx = x + 108
    p += [rect(x, 60, 216, 262, "#FFFFFF", NAVY), num(x + 28, 88, i + 1), text(cx, 278, [a, b], 18, bold=True)]
p += [strip(128, 96), cup(128, 150, 110, 98, 66), strip(400, 88, 14, True, 24), cup(356, 152, 110, 98, 56)]
p += [f'<g transform="rotate(90 598 160)">' + strip(598, 100) + "</g>", line(528, 188, 668, 188, GREY, 4), text(598, 216, "Paper towel", 16, GREY)]
p += [circle(786, 168, 44, "#FFFFFF", NAVY, 4), line(786, 168, 786, 138, NAVY, 4), line(786, 168, 808, 180, NAVY, 4), strip(880, 106)]
p += [text(480, 356, "Example from one product only. Your own product's label gives the times.", 18, AMBER, bold=True)]
X = lambda s: 90 + s * 6.4
p += [line(X(0), 404, X(120), 404, NAVY, 5)]
for s, t in ((0, "0 s"), (30, "30 s"), (60, "60 s"), (120, "120 s")): p += [line(X(s), 394, X(s), 414, NAVY, 4), text(X(s), 438, t, 17, bold=True)]
p += [text(X(30), 382, "Glucose", 17, GREEN, bold=True), rect(X(60), 398, X(120) - X(60), 12, "#8CC9A6", GREEN, 3), text(X(90), 382, "White blood cells", 17, GREEN, bold=True), text(X(0), 382, "Dip", 17, bold=True)]
save("cns11/cns11_dipstick.svg", 960, 456, "Using a urine test strip",
     "Four panels. 1, dip the strip and pull it out at once. 2, drag the edge along the rim of the cup. 3, blot the edge on a paper towel and hold the strip flat. 4, read each pad at its own time. Below is a time line from one product only: the glucose pad is read at 30 seconds, and the white blood cell pad between 60 and 120 seconds. Your own product's label gives the times.", p)

# 5. midstream
p = [title("Midstream: skip the start, catch the middle")]
def toilet(x, y): return ell(x, y, 78, 20, "#FFFFFF", GREY, 4) + ell(x, y, 58, 12, "#DCEBF5", GREY, 2) + path(f"M{x-76},{y+6} C{x-70},{y+70} {x-40},{y+92} {x-34},{y+104} L{x+34},{y+104} C{x+40},{y+92} {x+70},{y+70} {x+76},{y+6}", "#FFFFFF", GREY, 4)
M = [("START", "First part goes in the toilet", RED, "It washes germs out of", "the urethra."), ("MIDDLE", "Move the cup into the stream", GREEN, "Fill about half. Take the", "cup away while urine flows."), ("END", "Rest goes in the toilet", RED, "Then put the lid on", "without touching inside.")]
for i, (h, t, k, a, b) in enumerate(M):
    x = 20 + i * 315; cx = x + 145
    p += [rect(x, 60, 290, 372, OK if k == GREEN else "#FFFFFF", k), num(x + 32, 90, i + 1, k), text(x + 60, 97, h, 20, k, "start", True), text(cx, 134, t, 18, bold=True)]
    p += [toilet(cx, 268)]
    if i == 1: p += [path(f"M{cx-56},152 C{cx-20},156 {cx},172 {cx+4},200", "none", "#D9A800", 7), cup(cx + 4, 186, 78, 62, 30)]
    else: p += [path(f"M{cx-56},152 C{cx-14},160 {cx},200 {cx},262", "none", "#D9A800", 7)]
    p += [text(cx, 398, [a, b], 17)]
    if i < 2: p.append(arrow(x + 292, 240, x + 313, 240))
p += [text(480, 466, "Do not stop and start the flow. The cup moves, not the stream.", 19, bold=True)]
save("cns11/cns11_midstream.svg", 960, 484, "Collecting a midstream urine specimen",
     "Three panels. 1, start: the first part of the urine goes in the toilet, because it washes germs out of the urethra. 2, middle: move the cup into the stream, fill it about half, and take it away while urine is still flowing. 3, end: the rest goes in the toilet, and then the lid goes on without touching the inside. The cup moves, not the stream.", p)

# 6. catheter port
p = [title("Take the specimen from the port, never from the bag")]
p += [rect(20, 60, 600, 430, "#FFFFFF", NAVY)]
p += [path("M40,104 L170,104", "none", "#C98B5A", 16), path("M170,104 L226,104", "none", "#C98B5A", 24), path("M196,100 L220,72", "none", "#C98B5A", 12), text(110, 88, "To the client", 17), text(232, 78, "Balloon", 16, NAVY, "start")]
p += [path("M226,104 L350,104 C420,104 430,150 430,210 L430,330", "none", "#9AB7CC", 16), path("M226,104 L350,104 C420,104 430,150 430,210 L430,232", "none", URINE, 9)]
p += [rect(292, 88, 48, 32, "#CFE5D8", GREEN, 5, 3), rect(306, 120, 20, 22, "#FFFFFF", GREEN, 3, 3)]
p += [rect(304, 148, 24, 84, GLASS, NAVY, 4, 3), rect(307, 152, 18, 46, URINE, URINE, 0, 0), rect(310, 232, 12, 34, "#FFFFFF", NAVY, 2, 3), rect(300, 264, 32, 8, "#FFFFFF", NAVY, 2, 3), rect(309, 141, 14, 9, GLASS, NAVY, 1, 2)]
p += [text(286, 168, ["Needle-free", "sampling port"], 18, GREEN, "end", True), text(290, 226, ["Sterile", "syringe"], 17, NAVY, "end", True)]
p += [rect(408, 234, 44, 20, "#FFFFFF", RED, 4, 4), text(464, 240, ["Clamp below", "the port, briefly"], 18, RED, "start", True)]
p += [rect(372, 330, 118, 142, GLASS, NAVY, 10, 3), rect(376, 400, 110, 68, URINE, URINE, 6, 1), line(384, 342, 478, 460, RED, 9), line(478, 342, 384, 460, RED, 9)]
p += [text(356, 384, ["Old urine.", "Germs grow in it."], 17, RED, "end", True)]
A = [("1", ["Clamp below the port", "until urine collects"]), ("2", ["Scrub the port with alcohol.", "Let it dry."]), ("3", ["Draw urine with a sterile", "syringe. Keep it all connected."]), ("4", ["Empty into a sterile cup.", "Scrub the port again."]), ("5", ["OPEN THE CLAMP"])]
y = 60
for n, t in A:
    h = 78 if len(t) == 2 else 74
    k = RED if n == "5" else NAVY
    p += [rect(640, y, 300, h, TINT if n == "5" else PALE, k), num(668, y + h / 2, n, k), text(694, y + h / 2 + (6 if len(t) == 1 else -5), t, 16 if len(t) == 2 else 20, k, "start", True)]
    y += h + 10
save("cns11/cns11_port.svg", 960, 508, "Taking urine from a catheter sampling port",
     "A catheter from the client joins the drainage tubing. Near the top of the tubing is a needle-free sampling port with a sterile syringe attached. A clamp is on the tubing below the port. The drainage bag is crossed out because its urine is old and germs grow in it. Five steps: 1, clamp the tubing below the port until urine collects. 2, scrub the port with alcohol and let it dry. 3, draw urine with a sterile syringe and keep everything connected. 4, empty into a sterile cup and scrub the port again. 5, open the clamp.", p)

# 7. 24-hour collection
p = [title("24 hours: throw away the first, keep the last")]
p += [line(110, 210, 850, 210, NAVY, 6)]
X = lambda h: 110 + h * 740 / 24
for h, k in [(0, RED), (3.5, GREEN), (7, GREEN), (10.5, GREEN), (14, GREEN), (19, GREEN), (24, GREEN)]:
    x = X(h); p += [path(f"M{x},170 C{x+18},194 {x+14},{210} {x},{210} C{x-14},{210} {x-18},194 {x},170 Z", URINE if k == GREEN else "#FFFFFF", k, 4)]
    p += [cross(x, 236) if k == RED else tick(x, 236)]
p += [text(X(0), 278, "0700", 20, bold=True), text(X(0), 300, "Day 1", 17), text(X(24), 278, "0700", 20, bold=True), text(X(24), 300, "Day 2", 17)]
p += [boxed(20, 64, 230, 84, ["Empty the bladder.", "Throw this one away.", "Write the start time."], 17, TINT, RED, RED, True), boxed(290, 64, 380, 84, ["Save every drop, day and night,", "in the container. Keep it cold."], 18, OK, GREEN, GREEN, True), boxed(710, 64, 230, 84, ["Empty the bladder.", "Save this one.", "Write the end time."], 17, OK, GREEN, GREEN, True)]
p += [rect(20, 322, 450, 108, TINT, RED), text(245, 352, "Missed one, or spilled one?", 19, RED, bold=True), text(245, 382, ["Tell the lab. Most often, start again", "with a new container."], 18), rect(490, 322, 450, 108, AMBT, AMBER), text(715, 352, "Liquid or powder in the jug?", 19, AMBER, bold=True), text(715, 382, ["Leave it there. It may burn. Never", "void straight into the jug."], 18)]
save("cns11/cns11_24h.svg", 960, 446, "Timeline of a 24-hour urine collection",
     "A time line from 0700 on day 1 to 0700 on day 2. At the start, empty the bladder, throw this urine away and write the start time. After that, save every drop, day and night, in the container and keep it cold. At the end, empty the bladder, save this urine and write the end time. If one is missed or spilled, tell the lab, and most often start again with a new container. If there is liquid or powder in the jug, leave it there because it may burn, and never void straight into the jug.", p)

# 8. nasopharyngeal swab: head from the side, facing left
p = [title("Straight back along the floor of the nose, not up")]
p += [rect(20, 60, 590, 470, "#FFFFFF", NAVY)]
face = "M300,84 C218,86 176,128 170,178 C168,196 166,204 158,222 L112,276 C104,288 112,296 132,298 L138,312 C128,320 124,330 138,338 C126,344 126,356 140,362 C142,384 140,404 160,414 C190,424 216,420 236,430 L250,512 L470,512 C462,444 520,380 536,300 C552,186 470,82 300,84 Z"
p += [path(face, "#F6DDC8", SKIN_D, 4)]
p += [path("M138,292 C150,258 176,232 214,226 C280,218 340,226 372,262 C392,286 396,330 394,380 L392,470 L356,470 L356,384 C356,346 352,326 340,312 L318,302 C262,296 200,300 138,296 Z", "#F2B8AE", "#8F3A31", 3)]
p += [path("M172,276 C210,266 270,264 312,272", "none", "#B4574C", 9), path("M184,252 C220,240 270,240 310,250", "none", "#B4574C", 9)]
p += [path("M142,318 C200,306 262,306 320,314 L342,352 C322,338 300,334 262,334 C220,334 180,338 150,344 Z", "#FFFFFF", "#8F3A31", 2), path("M150,352 C200,341 290,343 322,366 C340,388 338,414 322,428 C270,428 200,416 166,402 Z", "#D98880", "#8F3A31", 2)]
p += [line(44, 290, 366, 288, GREEN, 6), rect(366, 279, 16, 18, "#FFFFFF", GREEN, 5, 4)]
p += [path("M52,346 L128,294 L262,206", "none", RED, 4, ' stroke-dasharray="9 8"'), cross(268, 200)]
p += [path("M420,250 C452,240 470,268 458,296 C450,318 438,332 424,330 C418,312 428,300 420,284 Z", SKIN, SKIN_D, 3)]
p += [text(312, 192, "Never upward", 18, RED, "start", True), text(240, 388, "Tongue", 16, "#FFFFFF", bold=True), text(238, 326, "Hard palate", 15, NAVY)]
p += [line(384, 290, 484, 424, NAVY, 2), text(490, 436, ["Back wall", "of the", "nasopharynx"], 17, NAVY, "start", True)]
p += [text(44, 254, "Swab", 18, GREEN, "start", True)]
p += [rect(630, 60, 310, 250, AMBT, AMBER), text(785, 92, "How far? Sources disagree.", 18, AMBER, bold=True), text(650, 126, ["Public Health Ontario kit:", "until it stops, or half the", "distance from nostril to ear"], 17, anchor="start"), text(650, 206, ["Measured in adults: about", "9 to 10 cm, or two-thirds to", "all of nostril to ear"], 17, anchor="start"), text(650, 290, "Follow your kit and agency.", 17, AMBER, "start", True)]
p += [rect(630, 326, 310, 204, OK, GREEN), text(785, 358, "Every time", 19, GREEN, bold=True), text(650, 390, ["Head tilted back, supported", "Gentle stop = you are there", "Roll, wait a few seconds", "Turn it as you take it out"], 17, anchor="start", lead=1.5), text(650, 516, "Force? Never. Try the other side.", 17, RED, "start", True)]
save("cns11/cns11_np.svg", 960, 548, "Path of a nasopharyngeal swab",
     "Side view of a head. A swab goes in at the nostril and straight back along the floor of the nose, parallel to the hard palate, to the back wall of the nasopharynx. A dashed path pointing upward is marked never. How far: sources disagree. The Public Health Ontario kit says until it stops, or half the distance from nostril to ear. Measured in adults it is about 9 to 10 centimetres, or two-thirds to all of the distance from nostril to ear. Follow your kit and agency. Every time: head tilted back and supported, a gentle stop means you are there, roll, wait a few seconds, and turn the swab as you take it out. Never force it, and try the other side.", p)

# 9. throat swab
p = [title("Throat swab: both tonsils and the back wall")]
p += [rect(20, 60, 590, 420, "#FFFFFF", NAVY)]
p += [ell(315, 262, 236, 180, "#C9706A", "#8F3A31", 4), ell(315, 262, 206, 152, "#7A2A2A", "#5A1C1C", 3)]
p += [path("M136,190 C170,128 460,128 494,190 C470,170 430,176 404,214 C384,186 350,178 330,186 L326,232 C322,246 308,246 304,232 L300,186 C280,178 246,186 226,214 C200,176 160,170 136,190 Z", "#E79A92", "#5A1C1C", 2)]
p += [ell(315, 262, 78, 52, "#B5524B", "#5A1C1C", 2), path("M326,190 L326,232 C322,248 308,248 304,232 L304,190 Z", "#E79A92", "#5A1C1C", 2)]
p += [ell(214, 258, 25, 44, "#E7857C", "#5A1C1C", 3), ell(416, 258, 25, 44, "#E7857C", "#5A1C1C", 3)]
p += [path("M176,368 C190,306 440,306 454,368 C420,424 210,424 176,368 Z", "#D98880", "#5A1C1C", 3), rect(288, 330, 54, 146, "#EAD2A8", AMBER, 10, 3)]
p += [circle(214, 258, 17, GREEN, "#FFFFFF", 3), text(214, 265, "1", 19, "#FFFFFF", bold=True), circle(315, 284, 17, GREEN, "#FFFFFF", 3), text(315, 291, "2", 19, "#FFFFFF", bold=True), circle(416, 258, 17, GREEN, "#FFFFFF", 3), text(416, 265, "3", 19, "#FFFFFF", bold=True)]
p += [cross(212, 356, "#FFFFFF"), cross(126, 280, "#FFFFFF"), cross(504, 280, "#FFFFFF")]
p += [rect(630, 60, 310, 160, OK, GREEN), text(785, 92, "Touch all three", 19, GREEN, bold=True), text(652, 126, ["1 and 3: both tonsils, or the", "place where they were", "2: the back wall, below the uvula"], 17, anchor="start", lead=1.45)]
p += [rect(630, 236, 310, 112, TINT, RED), text(785, 268, "Do not touch (white X)", 19, RED, bold=True), text(785, 300, ["Tongue, cheeks, teeth, or", "the uvula"], 17)]
p += [rect(630, 364, 310, 116, TINT, RED), text(785, 394, "Drooling, noisy breathing,", 18, RED, bold=True), text(785, 418, "leaning forward?", 18, RED, bold=True), text(785, 446, ["Do not swab or look. Get help.", "The airway could close."], 17)]
save("cns11/cns11_throat.svg", 960, 498, "Sites for a throat swab",
     "An open mouth seen from the front, with a tongue depressor on the tongue. Three green numbers mark where to swab: 1 and 3 on the two tonsils, or the place where they were, and 2 on the back wall below the uvula. White crosses mark the tongue and cheeks, which must not be touched, nor the teeth or uvula. A warning says that if the client is drooling, has noisy breathing and leans forward, do not swab or look in the throat, and get help, because the airway could close.", p)

# 10. where to swab a wound
p = [title("Clean the wound first. Then swab the cleanest tissue.")]
p += [rect(20, 60, 920, 396, "#F6DDC8", SKIN_D), path("M250,250 C240,150 360,108 480,112 C620,104 730,150 724,250 C730,350 620,408 480,404 C350,410 244,352 250,250 Z", "#C8453B", "#7E211B", 5)]
p += [path("M262,236 C262,170 330,134 396,130 C420,160 400,196 370,214 C350,240 300,256 262,236 Z", "#2E2724", "#111111", 3), path("M556,122 C640,126 706,168 712,230 C680,250 640,236 620,208 C590,190 556,170 556,122 Z", "#E8CF6E", "#A58A2A", 3), path("M300,330 C340,310 400,330 420,372 C410,396 380,392 350,382 C320,372 300,352 300,330 Z", "#D9D59A", "#98935A", 3)]
for a, b in ((470, 170), (500, 200), (450, 220), (540, 260), (600, 290), (640, 320), (460, 300), (560, 350), (480, 350)): p.append(circle(a, b, 4, "#E88A80", "#E88A80", 1))
p += [rect(506, 252, 60, 60, "none", "#FFFFFF", 4, 5)]
p += [boxed(612, 392, 300, 56, ["YES: clean, red, living tissue", "Press and turn over 1 cm²"], 17, "#FFFFFF", GREEN, GREEN, True), line(566, 312, 640, 392, GREEN, 4)]
p += [boxed(34, 84, 176, 60, ["NO: black, dead", "tissue (eschar)"], 17, "#FFFFFF", RED, RED, True), line(210, 130, 290, 180, RED, 4)]
p += [boxed(758, 84, 170, 60, ["NO: yellow", "slough"], 17, "#FFFFFF", RED, RED, True), line(758, 130, 690, 180, RED, 4)]
p += [boxed(34, 380, 190, 60, ["NO: pus on", "the surface"], 17, "#FFFFFF", RED, RED, True), line(224, 396, 318, 356, RED, 4)]
p += [boxed(770, 230, 158, 60, ["NO: skin", "around it"], 17, "#FFFFFF", RED, RED, True), line(770, 260, 742, 260, RED, 4)]
save("cns11/cns11_woundmap.svg", 960, 474, "Where to swab a wound",
     "A wound seen from above. Most of the bed is clean, red, living tissue, and a one square centimetre area of it is marked yes: press and turn the swab here. Four areas are marked no: black dead tissue called eschar, yellow slough, pus on the surface, and the skin around the wound.", p)

# 11. Levine technique
p = [title("The Levine technique")]
p += [rect(20 + i * 315, 60, 290, 334, "#FFFFFF", NAVY) for i in range(3)]
def tissue(x, y): return path(f"M{x},{y} L{x+70},{y} C{x+86},{y+36} {x+170},{y+36} {x+186},{y} L{x+256},{y} L{x+256},{y+76} L{x},{y+76} Z", "#E7B995", SKIN_D, 3) + path(f"M{x+70},{y} C{x+86},{y+36} {x+170},{y+36} {x+186},{y} C{x+176},{y+58} {x+80},{y+58} {x+70},{y} Z", "#C8453B", "#7E211B", 3)
def swab(x, y, a=0): return f'<g transform="rotate({a} {x} {y})">' + rect(x - 3, y - 118, 6, 104, "#FFFFFF", GREY, 2, 2) + rect(x - 9, y - 30, 18, 32, "#FFFFFF", NAVY, 8, 3) + "</g>"
T3 = [("Wash and moisten", ["Rinse the wound with sterile", "saline. Moisten the swab tip", "with sterile saline."]), ("Press", ["Press into the clean bed, hard", "enough to bring up a little fluid.", "Warn the client: it may hurt."]), ("Turn", ["Turn the swab on the spot,", "over 1 cm². Do not sweep it in", "a zigzag across the wound."])]
for i, (h, t) in enumerate(T3):
    x = 20 + i * 315
    p += [num(x + 32, 90, i + 1), text(x + 60, 97, h, 20, NAVY, "start", True), tissue(x + 17, 228), text(x + 145, 332, t, 17)]
for d in (-28, 0, 28): p.append(path(f"M{165+d},176 C{171+d},188 {171+d},196 {165+d},196 C{159+d},196 {159+d},188 {165+d},176 Z", "#A9CDE8", BLUE, 2))
p += [path("M96,128 L150,128 L162,160 L150,164 L138,144 L96,144 Z", "#E4F0FA", BLUE, 3)]
p += [swab(480, 254), arrow(520, 150, 520, 206, RED, 5), circle(462, 250, 4, "#F6C9A0", "#8F3A31", 1), circle(498, 250, 4, "#F6C9A0", "#8F3A31", 1)]
p += [swab(795, 254), path("M758,170 C758,148 832,148 832,170", "none", GREEN, 5, ' marker-end="url(#a2F6B4F)"')]
p += [boxed(20, 408, 920, 50, "Straight into the transport medium. Label it with the exact site, such as \"left heel, outer edge\".", 18, OK, GREEN, GREEN, True, wrap=110)]
save("cns11/cns11_levine.svg", 960, 474, "Levine technique for a wound swab",
     "Three panels. 1, rinse the wound with sterile saline and moisten the swab tip with sterile saline. 2, press the swab into the clean wound bed, hard enough to bring up a little fluid, and warn the client that it may hurt. 3, turn the swab on the spot over one square centimetre, and do not sweep it in a zigzag across the wound. Then put it straight into the transport medium and label it with the exact site.", p)
