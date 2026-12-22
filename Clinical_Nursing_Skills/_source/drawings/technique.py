"""Drawings of hands-on technique, made with the parts kit in kit/ (December 2026):
python drawings\\technique.py            writes every SVG from the saved pictures in kit/parts
python drawings\\technique.py rub wick   only these
The 3D pictures themselves are made by kit/make_parts.py. Nobody is drawn from nothing: every person and hand is the same posable
model (MakeHuman base mesh, CC0)."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import *
PARTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kit", "parts")
FIGS = {}
def fig(f): FIGS[f.__name__] = f; return f
_n = [0]
def pic(name, x, y, w, h, dx=0, dy=0, s=1):
    """A kit picture, cut off at the edge of its box. dx, dy: where in the picture the box starts. s: size. Returns (svg, at): at(anchor) is a point on the page."""
    d = json.load(open(os.path.join(PARTS, name + ".json"), encoding="utf-8")); _n[0] += 1; i = f"k{_n[0]}"
    o = f'<clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{i})"><g transform="translate({x - dx * s:.1f} {y - dy * s:.1f}) scale({s})">{d["svg"]}</g></g>'
    return o, lambda a: (x + (d["at"][a][0] - dx) * s, y + (d["at"][a][1] - dy) * s)
def line(x1, y1, x2, y2, c=NAVY, sw=1.8, dash=""): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
def dot(x, y, c=NAVY, r=4): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="#FFFFFF" stroke-width="1.2"/>'
def path(d, fill="none", stroke=NAVY, sw=3, extra=""): return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"{extra}/>'
def bend(d, c=GREEN, sw=4): return path(d, "none", c, sw, f' marker-end="url(#a{c[1:]})"')
def title(s, x=480): return text(x, 36, s, 24, bold=True)
def view(s, x, y, anchor="start"): return text(x, y, s, 16, GREY, anchor)
def num(x, y, n, c=NAVY, r=14): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="#FFFFFF" stroke-width="2"/>' + text(x, y + 6, str(n), 18, "#FFFFFF", bold=True)
def label(x, y, s, p=None, anchor="start", c=NAVY, size=18, side=None):
    """Words with one thin line to a dot on the thing they name. side: left, right, top or bottom edge of the words that the line leaves from."""
    L = s if isinstance(s, list) else [s]; w = max(len(t) for t in L) * size * .54; hgt = (len(L) - 1) * size * 1.28; o = text(x, y, L, size, c, anchor, True)
    if p is None: return o
    x0 = x if anchor == "start" else x - w if anchor == "end" else x - w / 2; side = side or ("left" if anchor == "start" else "right" if anchor == "end" else "bottom")
    sx, sy = {"left": (x0 - 7, y - 6 + hgt / 2), "right": (x0 + w + 7, y - 6 + hgt / 2), "top": (x0 + w / 2, y - size * .95), "bottom": (x0 + w / 2, y + hgt + 8)}[side]
    return line(sx, sy, p[0], p[1], c) + dot(p[0], p[1], c) + o
def panel(x, y, w, h, c=NAVY, fill="#FFFFFF"): return rect(x, y, w, h, fill, c, 10, 2)
def mark(x, y, ok, r=13):
    c = GREEN if ok else RED; return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' + path(f"M{x-6},{y+1} l4,5 l8,-10" if ok else f"M{x-5},{y-5} l10,10 M{x+5},{y-5} l-10,10", "none", "#FFFFFF", 3)

OK, AMBER = "#EAF4EE", "#8A5310"
def box(x, y, w, h, head, lines, c=NAVY, fill=PALE, size=17): return rect(x, y, w, h, fill, c, 10, 2) + text(x + w / 2, y + 28, head, 18, c, bold=True) + text(x + w / 2, y + 54, lines, size, c if c == RED else NAVY)
def bullets(x, y, rows, dy=36, size=18): return "".join(text(x, y + i * dy, "\u2022 " + s, size, c, "start", True) for i, (s, c) in enumerate(rows))
def foot(s, y, c=NAVY, x=480, size=18): return text(x, y, s, size, c, bold=True)

@fig
def callpad():
    p = [title("A soft-touch call pad: put it where the client can move")]
    for x, n, h in ((20, "padhand", "Under the hand"), (490, "padcheek", "Beside the cheek")):
        s, at = pic(n, x + 5, 102, 440, 300); p += [panel(x, 56, 450, 350), s, text(x + 225, 88, h, 20, bold=True)]
        if n == "padhand": p.append(label(x + 436, 134, "Light pressure is enough", (at("pad")[0] + 30, at("pad")[1] - 26), "end", side="bottom"))
        else: p += [label(x + 18, 160, ["Turn the", "head to", "press"], None), bend(f"M{x + 160},138 q52,-32 104,6")]
    p += [foot("For a client who cannot press a button: a hand, an elbow or a cheek will do.", 436), foot("Watch the client use it before you leave.", 464)]
    save("cns01/cns01_soft_touch.svg", 960, 480, "Where to put a soft-touch call pad", "Two drawings of a round, soft call pad. Left: the client's hand rests on the pad on the bed, where light pressure is enough. Right: the pad lies on the pillow beside the client's cheek, and the client turns the head to press it. For a client who cannot press a button, a hand, an elbow or a cheek will do. Watch the client use it before you leave.", p)

@fig
def rubpalm():
    s, at = pic("palm", 200, 214, 560, 270); g = at("gel"); X = g[0]
    p = [title("One or two full pumps, into a dry palm"), s, rect(X - 62, 56, 124, 118, "#FFFFFF", NAVY, 12, 3), rect(X - 46, 68, 92, 46, "#D6EAF6", NAVY, 6, 2), text(X, 98, "Hand rub", 18, bold=True), rect(X - 30, 124, 60, 36, "#E3E9F0", NAVY, 8, 2), path(f"M{X - 8},174 h16 l-3,16 h-10 Z", "#8FA1B3", NAVY, 2), path(f"M{X},208 q-9,14 0,20 q9,-6 0,-20 Z", "#BFE3F2", "#3B7FA6", 2)]
    p += [label(600, 92, ["Dispenser where care is given,", "in reach of the bed"], (X + 62, 98)), label(372, 222, ["Enough to stay wet for at", "least 15 seconds of rubbing"], (g[0] - 20, g[1] - 6), "end", side="right"), label(30, 400, ["Start dry: water", "thins the rub"], (at("tips")[0] + 30, at("tips")[1] - 4), side="right"), label(560, 486, "Rings and bracelets off, sleeves above the wrist", (at("wrist")[0] + 30, at("wrist")[1] + 20), "middle", side="top")]
    save("cns02/cns02_dry_palm.svg", 960, 506, "Taking hand rub from a dispenser", "A cupped hand with the palm up under a wall dispenser of hand rub. A pool of rub lies in the dry palm. One or two full pumps are enough to keep the hands wet for at least 15 seconds of rubbing. Rings and bracelets are off, and the sleeve is above the wrist.", p)

@fig
def rub():
    p = [title("Cover the whole hand, and rub until dry")]; T = ["1. Palm to palm", "2. Fingertips in the palm", "3. Each thumb, base to tip", "4. Back of each hand", "5. Between the fingers"]
    for i in range(5):
        x, y = 20 + (i % 3) * 310, 56 + (i // 3) * 292; s, at = pic(f"rub{i + 1}", x + 2, y + 44, 296, 206); m = y + 262
        p += [panel(x, y, 300, 280), s, text(x + 150, y + 31, T[i], 19, bold=True), bend(f"M{x + 112},{m - 6} q40,22 80,-2") if i in (1, 2) else arrow(x + 150, m, x + 200, m, GREEN, 4) + arrow(x + 150, m, x + 100, m, GREEN, 4)]
    x, y = 640, 348; p += [panel(x, y, 300, 280, GREEN, OK), text(x + 150, y + 31, "6. Keep rubbing until dry", 19, GREEN, bold=True), f'<circle cx="{x + 150}" cy="{y + 124}" r="62" fill="#FFFFFF" stroke="{GREEN}" stroke-width="5"/>', text(x + 150, y + 128, "15", 42, GREEN, bold=True), text(x + 150, y + 154, "seconds", 18, GREEN, bold=True), text(x + 150, y + 220, ["or more. The real end point", "is dry hands."], 18)]
    p.append(foot("Do steps 2 to 5 for both hands.", 662)); save("cns02/cns02_rub_movements.svg", 960, 684, "Hand rub: the movements", "Six panels. 1, the palms are rubbed together. 2, the fingertips and nails of one hand are rubbed in the palm of the other. 3, one hand closes around the other thumb and turns, from base to tip. 4, one palm rubs the back of the other hand. 5, the fingers are laced together and rubbed back and forth. 6, keep rubbing until the hands are dry, which takes at least 15 seconds. Do steps 2 to 5 on both hands.", p)

def hip(cx, floor, deg, hot, k=3.3):
    """The hips cut across, seen from the foot of the bed, turned by deg. hot: the bone that takes the weight (sacrum, trochL, trochR or None)."""
    d = json.load(open(os.path.join(PARTS, "hipslice.json"), encoding="utf-8")); a = -math.radians(deg); R = lambda x, y: (x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)); o_ = [tuple(map(float, s.split(","))) for s in d["svg"].split()]; m_ = len(o_); W_ = [(j, math.exp(-j * j / 8)) for j in range(-6, 7)]; s_ = sum(w for _, w in W_); q = [R(*(sum(o_[(i + j) % m_][c] * w for j, w in W_) / s_ for c in (0, 1))) for i in range(m_)]; low = max(y for _, y in q); T = lambda x, y: (cx + R(x, y)[0] * k, floor + (R(x, y)[1] - low) * k)
    o = '<path d="M' + " L".join("%.1f,%.1f" % (cx + x * k, floor + (y - low) * k) for x, y in q) + ' Z" fill="#F3D9C6" stroke="#7A4A2C" stroke-width="3" stroke-linejoin="round"/>'
    for n, (x, y) in (("sacrum", (0, 8.0)), ("trochL", (14.6, 0)), ("trochR", (-14.6, 0))): X, Y = T(x, y); o += f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="7.5" fill="{RED if hot == n else "#FFFFFF"}" stroke="{RED if hot == n else "#7A4A2C"}" stroke-width="2.4"/>'
    return o
@fig
def tilt():
    p = [title("Tilt about 30 degrees: off the tailbone, and off the hip bone")]
    for x, n, h, deg, hot, t, c in ((20, "tilt0", "Flat on the back", 0, "sacrum", ["Weight on the tailbone", "(sacrum)"], RED), (332, "tilt30", "Tilted about 30 degrees", 30, None, ["Weight on the buttock,", "held by a pillow or wedge"], GREEN), (644, "tilt90", "Flat on the side", 90, "trochR", ["Weight on one hip bone", "(trochanter)"], RED)):
        s, at = pic(n, x + 2, 98, 292, 250); p += [panel(x, 56, 296, 530, c, "#FFFFFF"), mark(x + 26, 80, c == GREEN), text(x + 160, 87, h, 19, c, bold=True), s, line(x + 16, 358, x + 280, 358, "#B9C4D0", 1.5), hip(x + 148, 498, deg, hot)]
        if deg == 30: p.append(path(f"M{x + 262},498 V452 Q{x + 258},440 {x + 244},446 L{x + 176},498 Z", "#8FC0DE", "#2C6E91", 2.4))
        p += [rect(x + 20, 498, 256, 16, "#D5DCE9", NAVY, 4, 2), text(x + 148, 542, t, 18, c, bold=True)]
    p += [view("Top row: the client, seen from the foot of the bed. Bottom row: the hips cut across, from the same side.", 480, 612, "middle"), view("Circles are the tailbone and the two hip bones. Red: that bone takes the weight.", 480, 636, "middle")]
    D = "Three positions, each shown as a client in bed seen from the foot of the bed, with a cut across the hips below it. Flat on the back, the weight is on the tailbone, the sacrum. Tilted about 30 degrees, with a pillow or wedge behind the back, the weight is on the buttock, and the tailbone and both hip bones are free. Flat on the side at 90 degrees, the weight is on one hip bone, the trochanter."
    for f in ("cns03/cns03_tilt30.svg", "cns04/cns04_tilt30.svg"): save(f, 960, 652, "The 30-degree tilt", D, p)

@fig
def slider():
    p = [title("Putting the two slider sheets in: roll, tuck, roll back")]
    for i, (h, t) in enumerate((("Roll and tuck", ["Client rolls away from the", "sheets. Tuck both close", "to the back."]), ("Roll back", ["Client rolls over the tucked", "part. Unroll both sheets on", "the other side."]), ("Ready to slide", ["Both sheets lie flat, from", "the head to below the hips."]))):
        x = 20 + i * 312; s, at = pic(f"slide{i + 1}", x + 2, 120, 292, 252); p += [panel(x, 56, 296, 406), num(x + 28, 84, i + 1), text(x + 160, 91, h, 20, bold=True), s, text(x + 148, 398, t, 18)]
        if i < 2: p.append(bend(f"M{x + (100 if i == 0 else 196)},122 q{48 if i == 0 else -48},-20 {96 if i == 0 else -96},0"))
    p += [line(30, 490, 66, 490, "#1F6FA5", 8), text(76, 496, "Top sheet", 18, "#1F6FA5", "start", True), line(180, 490, 216, 490, "#B8741A", 8), text(226, 496, "Bottom sheet", 18, AMBER, "start", True), text(370, 496, "Slippery sides face each other.", 18, bold=True, anchor="start"), view("Seen from the foot of the bed", 940, 496, "end")]
    save("cns03/cns03_slide_place.svg", 960, 516, "Placing a pair of slider sheets under a client", "Three pictures of a client on a bed, seen from the foot of the bed. 1, the client rolls away, and both sheets are tucked close to the back. 2, the client rolls back over the tucked part, and both sheets are unrolled on the other side. 3, the client lies on the back on both flat sheets, which reach from the head to below the hips. The slippery sides face each other.", p)

@fig
def logroll():
    s, at = pic("logroll", 10, 70, 940, 520); p = [title("Logroll: who holds what"), s, view("Seen from above", 24, 76)]
    for i, n in enumerate(("one", "two", "three")): p.append(num(*at(n), i + 1, r=17))
    p += [bend(f"M{at('side')[0] + 60},{at('side')[1] + 66} q44,46 4,104", GREEN, 5), text(884, 140, "Rolls toward 2 and 3", 18, GREEN, "end", True)]
    for x, h, t in ((20, "1. Leader, at the head", ["Holds the head and neck in line.", "Gives every command."]), (332, "2. At the chest", ["Far shoulder and far hip"]), (644, "3. At the hips", ["Far waist and far knee. Arms", "cross with person 2."])): p.append(box(x, 566, 296, 92, h, t))
    p.append(foot("Add a fourth person for the legs, for lines, or to check the skin and change the sheet.", 688))
    save("cns03/cns03_logroll.svg", 960, 706, "Team positions for a logroll", "A bed seen from above. A client lies on the back with a collar on. Person 1, the leader, stands at the head and holds the head and neck in line. Person 2 reaches over to the far shoulder and far hip. Person 3 reaches over to the far waist and far knee, so that the arms of persons 2 and 3 cross. The client rolls toward persons 2 and 3. A fourth person helps with the legs, the lines or the skin check.", p)

@fig
def chair():
    s, at = pic("chairset", 10, 60, 640, 480); p = [title("Set up the wheelchair"), s, view("Seen from above", 936, 78, "end")]
    p += [label(672, 130, ["Client moves toward", "the stronger side"], None, c=GREEN), label(672, 260, ["Bed as low as lets the feet", "rest flat. Brakes on"], (628, 290)), label(672, 420, "Both feet flat, shoes on", (400, 478))]
    p += [label(20, 576, ["Chair about 45 degrees", "to the bed, both brakes on"], (108, 518), side="top"), text(290, 560, "Footrests out of the way", 18, anchor="start", bold=True), line(318, 540, 285, 434), dot(285, 434), bend(f"M{at('head')[0] - 44},{at('head')[1] + 40} q-50,30 -66,84", GREEN, 5), text(936, 576, ["Belt snug, path clear. Take off the", "near armrest if that helps."], 18, anchor="end")]
    save("cns03/cns03_chair.svg", 960, 618, "Placing a wheelchair for a transfer", "A bed and a wheelchair seen from above. The client sits on the side of the bed with both feet flat on the floor. The wheelchair stands at about 45 degrees to the bed, on the client's stronger side. The bed is low with its brakes on, both chair brakes are on, the footrests are out of the way, shoes are on, the belt is snug and the path is clear.", p)

@fig
def ceiling():
    s, at = pic("ceiling", 10, 56, 640, 480); p = [title("A ceiling lift: the track carries the weight"), s]
    p += [label(672, 84, ["Track in the ceiling: nothing", "to push across the floor"], at("track")), label(672, 158, "Motor, with an emergency stop", at("motor")), label(672, 222, "Hand control", at("hand")), label(672, 278, ["Every strap hooked", "onto the hanger bar"], at("strap")), label(672, 356, ["Sling from the care plan:", "the right size and type"], at("sling"))]
    p += [box(664, 420, 276, 108, "The same checks as a floor lift", ["Trained staff, sound sling,", "weight under the limit,", "receiving chair locked"])]
    save("cns03/cns03_ceiling_track.svg", 960, 552, "The parts of a ceiling lift", "A client sits in a sling. Straps join the sling to a hanger bar, and the bar hangs from a motor that runs along a track in the ceiling, so nothing is pushed across the floor. Labels: track; motor with an emergency stop; hand control; every strap hooked onto the bar; sling of the size and type in the care plan. The checks are the same as for a floor lift: trained staff, a sound sling, a weight under the limit and a locked receiving chair.", p)

@fig
def sitstand():
    s, at = pic("sitstand", 210, 52, 560, 470, 0, 40); p = [title("Sit-to-stand lift: check these points"), s]
    p += [label(20, 150, ["Hands hold the handles.", "Arms OUTSIDE the sling"], at("hands"), side="right"), label(20, 332, ["Leg support just", "below the kneecaps"], at("shin"), side="right"), label(20, 466, ["Base open. Brakes off", "while lifting, if the", "manual says so"], at("wheel"), side="right"), label(722, 250, ["Sling around the waist,", "buckle fastened"], at("belt")), label(at("feet")[0], 556, "Both feet flat on the platform", at("feet"), "middle", side="top")]
    save("cns03/cns03_sitstand.svg", 960, 576, "Check points on a sit-to-stand lift", "Side view of a client rising from the side of a bed with a sit-to-stand lift. The hands hold the handles with the arms outside the sling. The sling is around the waist with the buckle fastened. The leg support is just below the kneecaps. Both feet are flat on the platform. The base is open, and the brakes are off while lifting if the manual says so.", p)

@fig
def stairs():
    p = [title("Stairs: up with the good leg, down with the bad")]; W = {"strong": ("Strong leg", GREEN), "weak": ("Weak leg", AMBER), "cane": ("Cane", NAVY)}
    for x, n, h, L in ((20, "stairup", "Going up", ("strong", "weak", "cane")), (490, "stairdown", "Going down", ("cane", "weak", "strong"))):
        s, at = pic(n, x + 5, 100, 440, 440); p += [panel(x, 56, 450, 590), s, text(x + 225, 88, h, 21, bold=True)]
        for i, a in enumerate(L): X, Y = at(a); p.append(num(X - (16 if a == "cane" else 0), Y, i + 1, W[a][1], 13))
        for i, a in enumerate(L): X = x + 24 + i * 148; p += [num(X + 8, 572, i + 1, W[a][1], 13), text(X + 28, 578, W[a][0], 18, W[a][1], "start", True)]
        p.append(text(x + 225, 622, "One hand holds the rail the whole way.", 18))
    save("cns03/cns03_stairs.svg", 960, 662, "The order of steps on stairs", "Two side views of a client on stairs with a cane and a hand on the rail. Going up: 1, the strong leg goes up, 2, the weak leg follows, 3, the cane follows. Going down: 1, the cane goes down, 2, the weak leg goes down, 3, the strong leg follows. One hand holds the rail the whole way.", p)

@fig
def rom():
    s, at = pic("rom", 100, 52, 760, 440); k = at("kneetop"); p = [title("Support the limb at the joints, and move slowly"), s]
    p += [label(300, 190, ["One hand under", "the knee"], at("knee"), "end", side="right"), label(776, 250, ["One hand under the", "heel and ankle"], at("heel")), bend(f"M{k[0] - 6},{k[1] - 30} q-58,-24 -100,26", GREEN, 5), text(k[0] - 130, k[1] - 46, "bend", 18, GREEN, bold=True)]
    p += [rect(60, 506, 840, 66, TINT, RED), text(480, 534, ["Stop at resistance or pain. Never force a joint.", "Watch the client's face the whole time."], 18, RED, bold=True)]
    save("cns03/cns03_rom.svg", 960, 588, "Supporting the leg during passive range of motion", "Side view of a client lying on the back in bed while a nurse on the far side bends one hip and knee. One of the nurse's hands supports under the knee, and the other holds under the heel and ankle. Stop at resistance or pain, never force a joint, and watch the client's face.", p)

@fig
def mouth():
    s, at = pic("mouth", 14, 60, 600, 400); p = [title("Unconscious client: on the side, so that fluid runs out"), s]
    p += [label(30, 500, "Towel and basin under the cheek and chin", (at("basin")[0] - 6, at("basin")[1] + 14), side="top"), label(18, 356, ["Suction tip", "in the", "lower cheek"], at("tip"), side="right")]
    p += [bullets(634, 150, [("Suction on and tested", NAVY), ("Side-lying, face tilted down", NAVY), ("Head of bed raised, if allowed", NAVY), ("Small amounts of water only", NAVY), ("Brush, then suction", NAVY)], 38), rect(624, 348, 316, 128, TINT, RED), text(782, 376, ["Stop for coughing, gurgling", "or a drop in oxygen saturation.", "Suction, then call for help.", "Never put fingers in the mouth."], 18, RED, bold=True)]
    save("cns04/cns04_mouth_unconscious.svg", 960, 520, "Mouth care for an unconscious client", "A client lies on the side with the eyes closed and the face tilted down on a pillow. A gloved hand holds a suction tip in the lower cheek. A towel and a basin are under the cheek and chin. List: suction on and tested; side-lying, face tilted down; head of the bed raised if allowed; small amounts of water only; brush, then suction. Stop for coughing, gurgling or a drop in oxygen saturation: suction, then call for help. Never put fingers in the mouth.", p)

@fig
def mitre():
    p = [title("Mitred corner in four moves")]
    for i, (h, t) in enumerate((("Tuck the foot", ["Tuck the sheet", "under the foot of", "the mattress. Let", "the side hang."]), ("Lift the side", ["Lift the side edge", "30 to 45 cm from", "the foot. Lay it on", "the bed."]), ("Tuck what hangs", ["Tuck in the part", "that still hangs", "below the", "mattress."]), ("Bring it down", ["Bring the fold", "down at an angle", "and tuck it in.", "Smooth it."]))):
        x, y = 20 + (i % 2) * 470, 56 + (i // 2) * 280; X, Y = x + 4, y + 40; s, at = pic(f"corner{i + 1}", X, Y + 8, 290, 216, 0, 8); p += [panel(x, y, 450, 270), num(x + 28, y + 28, i + 1), text(x + 54, y + 35, h, 20, bold=True, anchor="start"), s, text(x + 300, y + 118, t, 17, anchor="start")]
        p += [None, arrow(X + 168, Y + 140, X + 140, Y + 58, GREEN, 5), arrow(X + 176, Y + 192, X + 146, Y + 166, GREEN, 5), bend(f"M{X + 150},{Y + 60} q38,20 30,66", GREEN, 5)][i:i + 1] if i else []
    p.append(view("Seen from the foot of the bed, at one corner", 480, 634, "middle"))
    save("cns04/cns04_mitred_corner.svg", 960, 650, "Making a mitred corner", "Four drawings of the same corner of a bed. 1: the sheet is tucked under the foot of the mattress and the side hangs down. 2: the side edge is lifted 30 to 45 cm from the foot and laid on the bed as a triangle. 3: the part that still hangs is tucked under the mattress. 4: the fold is brought down at an angle and tucked in.", p)

@fig
def occupied():
    s, at = pic("occupied", 250, 62, 420, 346); p = [title("Occupied bed: the soiled side stays inside the roll"), s, view("Seen from the foot of the bed", 24, 72)]
    p += [label(20, 280, ["Clean linen, rolled", "up beside it"], at("clean"), side="right", c=GREEN), label(20, 150, ["Used linen, soiled side", "in, against the back"], at("used"), side="right"), label(700, 120, ["Client on the side,", "facing the raised rail"], at("client")), label(700, 220, "Rail up", at("rail"))]
    for x, n, t in ((20, 1, ["Roll the used linen away", "from you, against the back."]), (332, 2, ["Lay the clean linen, rolled", "up, beside it."]), (644, 3, ["Client rolls over both rolls.", "Rail up. Go to the other side."])): p += [rect(x, 416, 296, 82), num(x + 26, 444, n), text(x + 50, 450, t, 17, anchor="start")]
    p.append(foot("Take out the used linen, change your gloves, then pull the clean linen through.", 528))
    save("cns04/cns04_occupied_roll.svg", 960, 546, "Changing the linen under a client", "A bed seen from the foot end. The client lies on the side, facing a raised rail. The used linen is rolled with the soiled side in, against the client's back. The clean linen lies rolled up beside it. The client then rolls over both rolls. With the rail up, the nurse goes to the other side, takes out the used linen, changes gloves and pulls the clean linen through.", p)

@fig
def heels():
    p = [title("Float the heels: nothing touches the heel")]
    for x, n, h, t, c in ((20, "heel_ok", "Pillow lengthwise under the whole calf", ["The calf carries the weight.", "Knee slightly bent, 5 to 10 degrees."], GREEN), (490, "heel_bad", "Pillow only behind the ankle", ["Presses on the Achilles tendon,", "and the knee is left straight."], RED)):
        s, at = pic(n, x + 2, 96, 446, 248); p += [panel(x, 56, 450, 366, c), mark(x + 28, 82, c == GREEN), text(x + 236, 89, h, 19, c, bold=True), s, text(x + 225, 372, t, 18, c, bold=True)]
        p.append(label(at("gap")[0], 310, "Space", at("gap"), "middle", GREEN, side="top") if c == GREEN else label(x + 250, 130, "Pressure", at("ankle"), "middle", RED))
    save("cns04/cns04_float_heels.svg", 960, 436, "Floating the heels", "Two side views of a lower leg on a mattress. Left, correct: a pillow lies lengthwise under the whole calf, the knee is slightly bent, 5 to 10 degrees, and the heel hangs free with a space under it. Right, wrong: a small pillow is only behind the ankle, so that it presses on the Achilles tendon, and the knee is straight.", p)

@fig
def pulses():
    s, at = pic("bodyfront", 250, 52, 460, 650); p = [title("Where you can feel a pulse"), s]
    for y, a, h, t in ((96, "temporal", "Temporal", "in front of the ear"), (150, "carotid", "Carotid", "beside the windpipe, one side only"), (232, "apical", "Apical", "over the heart, with a stethoscope"), (440, "femoral", "Femoral", "in the groin crease"), (600, "tibial", "Posterior tibial", "behind the inner ankle bone"), (660, "pedis", "Dorsalis pedis", "top of the foot")):
        X, Y = at(a); p += [line(676, y - 6, X, Y), dot(X, Y, NAVY, 6), text(684, y, h, 19, anchor="start", bold=True), text(684, y + 21, t, 17, GREY, "start")]
    for y, a, h, t, e in ((250, "brachial", "Brachial", "inner side of the elbow", 262), (350, "radial", "Radial", "thumb side of the wrist", 242), (500, "popliteal", "Popliteal", "behind the knee", 262)):
        X, Y = at(a); p += [line(e + 8, y - 6, X, Y), dot(X, Y, NAVY, 6) if a != "popliteal" else f'<circle cx="{X}" cy="{Y}" r="8" fill="#FFFFFF" stroke="{NAVY}" stroke-width="2.4" stroke-dasharray="4 3"/>', text(e, y, h, 19, anchor="end", bold=True), text(e, y + 21, t, 17, GREY, "end")]
    p.append(text(24, 676, ["Dashed circle: the pulse is", "at the back of the body."], 17, GREY, "start"))
    save("cns05/cns05_pulse_points.svg", 960, 716, "Pulse sites on the body", "Front view of a person, palms forward, with nine pulse sites marked. Temporal, in front of the ear. Carotid, beside the windpipe, one side only. Apical, over the heart on the client's left side, heard with a stethoscope. Brachial, inner side of the elbow. Radial, thumb side of the wrist. Femoral, in the groin crease. Popliteal, behind the knee. Posterior tibial, behind the inner ankle bone. Dorsalis pedis, top of the foot.", p)

@fig
def headtoe():
    s, at = pic("bodyfront", 250, 52, 460, 650); p = [title("One order, every time"), s]; R = [(1, "First look", ["breathing, colour,", "distress, safety"], None), (3, "Head and neck", ["eyes, mouth,", "neck veins"], "face"), (5, "Abdomen", ["look, listen, feel;", "last stool; urine"], "belly"), (7, "Legs and feet", ["colour, warmth,", "pulses, swelling"], "leg"), (9, "Lines, tubes, devices", ["site, flow, date,", "security"], None), (2, "Brain and mood", ["alertness, orientation,", "speech, pain"], "brain"), (4, "Chest", ["breathing, lungs,", "heart"], "chest"), (6, "Arms and hands", ["strength, pulses,", "capillary refill"], "arm"), (8, "Back and skin", ["lungs at the back,", "sacrum, heels"], None), (10, "Room", ["bed low, call bell,", "path clear"], None)]
    for i, (n, h, t, a) in enumerate(R):
        x, y = (20, 66 + i * 128) if i < 5 else (682, 66 + (i - 5) * 128)
        if a: X, Y = at(a); p += [line(278 if i < 5 else 682, y + 48, X, Y), dot(X, Y)]
        p += [rect(x, y, 258, 96), num(x + 26, y + 30, n), text(x + 50, y + 36, h, 19, anchor="start", bold=True), text(x + 50, y + 60, t, 17, GREY, "start")]
    save("cns06/cns06_head_to_toe.svg", 960, 716, "Order of a head-to-toe assessment", "Front view of a person with ten numbered boxes: 1 first look, 2 brain and mood, 3 head and neck, 4 chest, 5 abdomen, 6 arms and hands, 7 legs and feet, 8 back and skin, 9 lines, tubes and devices, 10 the room.", p)

@fig
def droop():
    p = [title("Ask for a smile, and compare the two sides")]
    for x, n, h in ((20, "droop_rest", "At rest"), (490, "droop_smile", "When asked to smile")):
        s, at = pic(n, x + 50, 98, 330, 350); p += [panel(x, 56, 450, 394), s, text(x + 225, 88, h, 20, bold=True)]
        if n == "droop_rest": p.append(label(x + 438, 300, ["Corner of", "the mouth", "hangs"], (at("low")[0] + 4, at("low")[1] - 2), "end", side="left"))
        else: p += [label(x + 438, 300, ["This side", "does not", "move"], at("low"), "end", side="left"), label(x + 12, 300, ["This side", "lifts"], at("high"), side="right", c=GREEN)]
    p += [rect(20, 462, 920, 48, RED, RED), text(480, 493, "New droop on one side: call for help at once, and note when the client was last well.", 19, "#FFFFFF", bold=True)]
    save("cns06/cns06_face_droop.svg", 960, 526, "New drooping on one side of the face", "Two drawings of the same face. At rest, the corner of the mouth hangs lower on the client's left side. When asked to smile, the client's right side of the mouth lifts and the left side does not move. New droop on one side: call for help at once, and note when the client was last well.", p)

def tube_(x, y, cap, level=.62, w=34, h=128): return rect(x - w / 2, y + 26, w, h, "#FFFFFF", NAVY, w / 2, 2.6) + path(f"M{x - w / 2 + 4},{y + 26 + h * (1 - level)} h{w - 8} v{h * level - w / 2 - 2} a{w / 2 - 4},{w / 2 - 4} 0 0 1 -{w - 8},0 Z", "#9E2B2B", "none", 0) + rect(x - w / 2 - 4, y, w + 8, 36, cap, NAVY, 5, 2.6)
@fig
def order():
    p = [title("Order of draw for blood tubes")]; C = [("Blood culture", "bottles", "Broth", "Always first"), ("Light blue", "", "Citrate", "Clotting tests"), ("Red or gold", "", "Plain or activator", "Serum tests"), ("Green", "", "Heparin", "Plasma tests"), ("Lavender", "or pink", "EDTA", "Blood count"), ("Grey", "", "Fluoride", "Glucose")]; K = [None, "#7CC0E6", "#C0392B", "#2E8B57", "#A78BD0", "#9AA3AD"]
    for i, (a, b, c, d) in enumerate(C):
        x = 16 + i * 156; m = x + 74; p += [panel(x, 56, 148, 366), num(m, 82, i + 1)]
        if i: p += [tube_(m, 108, K[i])] + ([rect(m, 108, 21, 36, "#E0B23C", NAVY, 5, 2.6)] if i == 2 else [])
        else: p += [path(f"M{X - 24},270 v-92 q0,-12 14,-18 v-20 h20 v20 q14,6 14,18 v92 Z", "#EFE0B0", NAVY, 2.6) + rect(X - 13, 116, 26, 24, "#555F6B", NAVY, 4, 2.6) for X in (m - 33, m + 33)]
        p += [text(m, 304, [a] + ([b] if b else []), 18, bold=True), text(m, 362, c, 17), text(m, 388, d, 17, GREY)]
    p += [rect(16, 436, 928, 72, "#FFF7E0", AMBER), text(480, 465, "Butterfly set, and the blue tube is first? Fill a discard tube before it and throw it away.", 18, AMBER, bold=True), text(480, 492, "Air in the tubing would leave the blue tube short of blood. Fill it to the line.", 17, AMBER)]
    p += [foot("Turn each tube over gently, right away. Do not shake.", 540, GREEN), foot("Cap colours differ between makers. Read the label, and follow your laboratory's chart.", 568)]
    D = "Six containers in the order they are filled. 1, blood culture bottles, always first. 2, light blue cap, citrate, for clotting tests; fill it to the line. 3, red or gold cap, plain or clot activator, for serum tests. 4, green cap, heparin, for plasma tests. 5, lavender or pink cap, EDTA, for a blood count. 6, grey cap, fluoride, for glucose. With a butterfly set, if the blue tube is first, fill a discard tube before it. Turn each tube over gently right away and do not shake. Cap colours differ between makers, so read the label and follow your laboratory's chart."
    for f in ("cns11/cns11_tubes.svg", "cns14/cns14_order_draw.svg"): save(f, 960, 586, "Order of draw for blood tubes", D, p)

@fig
def ear():
    s, at = pic("ear", 20, 60, 440, 400); p = [title("An ear sensor goes on the fleshy lobe"), panel(19, 59, 442, 402), s]
    p += [label(500, 130, "Not on the stiff upper part of the ear", (at("upper")[0] - 14, at("upper")[1] + 44)), label(500, 250, ["Clip on the lobe: the light on one", "side, the detector on the other"], at("clip")), label(500, 340, ["Warm the lobe first, and take", "off earrings"], None)]
    p += [rect(492, 396, 448, 64, TINT, RED), text(716, 422, ["A finger sensor does not fit an ear. Use", "only a sensor that is made for the site."], 18, RED, bold=True)]
    save("cns05/cns05_ear_sensor.svg", 960, 476, "Where an ear sensor goes", "Side of a head with a pulse oximeter clip on the fleshy earlobe, and not on the stiff upper part of the ear. The clip has the light on one side of the lobe and the detector on the other. Warm the lobe first and take off earrings. A finger sensor does not fit an ear: use only a sensor that is made for the site.", p)

@fig
def finger():
    p = [title("Where to puncture the finger"), panel(20, 56, 450, 440), panel(490, 56, 450, 440)]; s, at = pic("palmup", 25, 130, 440, 350); p += [s, text(245, 88, "Which finger (palm side)", 19, bold=True)]
    for a, ok in (("t1", 0), ("t3", 1), ("t4", 1), ("t5", 0)): p.append(mark(*at(a), ok, 15))
    X, Y = at("t2"); p += [f'<circle cx="{X}" cy="{Y}" r="15" fill="{AMBER}"/>', text(X, Y + 6, "?", 18, "#FFFFFF", bold=True), text(at("t3")[0] + 22, at("t3")[1] - 40, "Middle and ring", 18, GREEN, bold=True), text(at("t5")[0] + 28, at("t5")[1] + 4, ["Not the", "little finger"], 18, RED, "start", True), text(32, at("t1")[1] + 48, ["Not the", "thumb"], 18, RED, "start", True), text(32, at("t2")[1] - 8, ["Index: only", "if needed"], 18, AMBER, "start", True)]
    s, at = pic("fingertip", 495, 150, 440, 330); t = at("tip"); p += [s, text(715, 88, "Where on the pad", 19, bold=True)]
    for sx in (-1, 1): p.append(f'<ellipse cx="{t[0] + sx * 46}" cy="{t[1] + 110}" rx="15" ry="42" fill="{GREEN}" fill-opacity=".55" stroke="{GREEN}" stroke-width="3"/>')
    p += [label(506, 190, ["Yes: the side", "of the pad"], (t[0] - 48, t[1] + 100), side="right", c=GREEN), label(t[0], 128, "Not the tip", (t[0], t[1] + 10), "middle", RED), label(926, 330, ["Not the", "centre"], (t[0], t[1] + 116), "end", RED, side="left"), foot("The sides have fewer nerve endings. Never use a swollen, bruised or cold finger.", 526)]
    save("cns11/cns11_finger.svg", 960, 544, "Sites for a finger puncture", "Left: a hand, palm up. The middle and ring fingers are marked yes. The thumb and little finger are marked no. The index finger is only if needed. Right: one fingertip. The two sides of the pad are marked yes. The tip and the centre of the pad are marked no. The sides have fewer nerve endings. Never use a swollen, bruised or cold finger.", p)

def pelvis_(): s, at = pic("pelvis", 24, 92, 540, 330); return [panel(20, 56, 548, 372), s, text(294, 84, "Client on the back, cut down the middle (side view)", 18, bold=True)], at
@fig
def wick():
    q, at = pelvis_(); p = [title("External device for a client with a vulva: where it goes")] + q
    a, b, c, d = (at(k) for k in ("d1", "d2", "d3", "d4")); D = f"M{a[0]:.0f},{a[1]:.0f} C{a[0] + 26:.0f},{a[1] + 18:.0f} {b[0] + 14:.0f},{b[1] - 20:.0f} {b[0] + 8:.0f},{b[1]:.0f} S{c[0] + 22:.0f},{c[1] - 24:.0f} {d[0] + 2:.0f},{d[1] - 6:.0f}"; T = f"M{a[0]:.0f},{a[1]:.0f} C{a[0] - 8:.0f},{a[1] - 34:.0f} {a[0] + 60:.0f},{a[1] - 50:.0f} {a[0] + 150:.0f},{a[1] - 46:.0f}"
    p += [path(T, "none", NAVY, 12), path(T, "none", "#CFE3F2", 8), path(D, "none", NAVY, 25), path(D, "none", "#F7F7F2", 20), text(508, 170, "to suction", 18), label(60, 122, "Pubic bone", at("pubic"), side="right"), text(at("bladder")[0] - 4, at("bladder")[1] + 6, "bladder", 16, "#5E4A10", bold=True), num(a[0] + 32, a[1] + 6, 1), num(b[0] + 38, b[1] + 8, 2), num(d[0] + 40, d[1] - 4, 3)]
    for i, t in enumerate((["Top end level with", "the pubic bone"], ["Soft side to the body,", "between the labia"], ["Lower end tucked", "between the buttocks"])): p += [rect(588, 56 + i * 70, 352, 62), num(614, 87 + i * 70, i + 1), text(640, 82 + i * 70, t, 17, NAVY, "start", True)]
    p += [rect(588, 270, 352, 158, TINT, RED), text(764, 298, "Never", 19, RED, bold=True), text(764, 326, ["put it into the vagina or anus,", "push or drag it on the skin,", "use it with a bedpan, or", "use it for urinary retention"], 18, RED), foot("Keep the suction on until the device is fully out. Follow the maker's directions for changes.", 460)]
    save("cns09/cns09_wick.svg", 960, 480, "Placing a female external urine device", "Side view of a client lying on the back, with the pelvis cut down the middle. The soft device curves along the outside of the body: 1, its top end is level with the pubic bone; 2, its soft side is against the body, between the labia; 3, its lower end is tucked between the buttocks. It stays outside the body, and a tube runs from the top to suction. Never put it into the vagina or anus, push or drag it on the skin, use it with a bedpan, or use it for urinary retention. Keep the suction on until it is fully out.", p)

@fig
def vaginal():
    q, at = pelvis_(); o, t = at("open"), at("top"); p = [title("Vaginal medication: follow the back wall")] + q
    p += [text(at("bladder")[0] - 4, at("bladder")[1] + 6, "bladder", 16, "#5E4A10", bold=True), text(at("uterus")[0] - 2, at("uterus")[1] + 2, "uterus", 16, "#5C1F1B", bold=True), text(at("rectum")[0] - 2, at("rectum")[1] + 6, "rectum", 16, "#5E3A25", bold=True)]
    p += [f'<ellipse cx="{t[0] + 14:.0f}" cy="{t[1] - 1:.0f}" rx="11" ry="5.5" fill="#FFFFFF" stroke="{NAVY}" stroke-width="2.2"/>', label(230, 416, "Medication at the back of the vagina", (t[0] + 14, t[1] + 3), "middle", side="top"), arrow(o[0] + 76, o[1] - 26, o[0] + 8, o[1] - 2, GREEN, 5), text(o[0] + 84, o[1] - 46, ["Aim toward", "the lower", "back"], 18, GREEN, "start", True)]
    p += [rect(588, 56, 352, 372, "#FFFFFF"), bullets(606, 96, [("Offer: can the client do it?", GREEN), ("Empty the bladder first", NAVY), ("On the back, knees bent", NAVY), ("Gloves and water-based gel", NAVY), ("Along the back wall", NAVY), ("As far as is comfortable", NAVY), ("Resistance or pain: stop", RED), ("Stay lying down after", NAVY)], 43)]
    save("cns12/cns12_vaginal.svg", 960, 446, "Direction for a vaginal medication", "Side view of a client lying on the back with the knees bent, with the pelvis cut down the middle. The bladder is in front, the uterus above it, the vagina in the middle and the rectum behind. A green arrow shows the medication going in along the back wall of the vagina, toward the lower back. List: offer, can the client do it; empty the bladder first; on the back, knees bent; gloves and water-based gel; along the back wall; as far as is comfortable; resistance or pain, stop; stay lying down after.", p)

@fig
def patches():
    p = [title("Changing a patch: old one off first")]
    for i, (h, t) in enumerate((("Remove, fold", ["Sticky sides together,", "then into the secure", "container"]), ("New, dry site", ["Clean with water only for", "opioid patches. Clip hair,", "do not shave"]), ("Press flat", ["Palm of the hand,", "30 seconds for fentanyl,", "edges sealed"]), ("Record", ["Date, time and site on", "the MAR; label the patch", "as policy says"]))):
        x = 20 + i * 234; p += [panel(x, 56, 218, 360), num(x + 24, 82, i + 1, r=13), text(x + 44, 89, h, 19, bold=True, anchor="start"), text(x + 109, 344, t, 17)]
    x = 20; p += [path(f"M{x + 34},206 h110 l30,-60 h-110 Z", "#F0DDB8", NAVY, 3), path(f"M{x + 64},146 h110 l-30,60 q-18,-40 -52,-40 h-38 Z", "#E5C78E", NAVY, 2), bend(f"M{x + 186},140 q22,36 -10,66"), text(x + 109, 258, ["Never cut it.", "Find every old patch."], 18, RED, bold=True)]
    s, at = pic("patchback", 260, 110, 206, 190); o, n = at("old"), at("new"); p += [s, path(f"M{o[0] - 15},{o[1] - 15} l30,30 M{o[0] + 15},{o[1] - 15} l-30,30", "none", RED, 4), text(o[0], o[1] + 36, "old", 18, "#FFFFFF", bold=True), text(n[0], n[1] + 36, "new", 18, "#FFFFFF", bold=True)]
    p += [pic("patchpress", 494, 110, 206, 190)[0], rect(746, 120, 170, 160, "#FFFFFF", NAVY, 6, 3), text(831, 146, "Patch record", 18, bold=True), text(758, 176, ["On: 0900, Feb 4", "Site: R upper back", "Off: ________", "Witness: ____"], 17, anchor="start"), foot("No heat on the patch, ever. After an opioid patch, rinse your hands with water only.", 446, RED, size=19)]
    save("cns12/cns12_patch.svg", 960, 466, "Changing a transdermal patch", "Four panels. 1: remove the old patch and fold it with the sticky sides together, then put it into the secure container; never cut it, and find every old patch. 2: a back, with the old site crossed out on the client's left and a new, flat, dry site on the right; clean with water only for opioid patches; clip hair, do not shave. 3: a gloved palm presses the patch flat, 30 seconds for fentanyl, edges sealed. 4: record the date, time and site on the MAR, and label the patch as policy says. No heat on the patch. After an opioid patch, rinse your hands with water only.", p)

@fig
def patcharm():
    s, at = pic("armpatch", 20, 56, 450, 470); p = [title("A patch on the upper arm: flat, sealed and in plain view"), panel(19, 55, 452, 472), s]
    p += [label(506, 150, ["Flat, dry, healthy skin with little hair.", "Not where the last patch was"], at("skin")), label(506, 260, "Every edge sealed", at("edge")), label(506, 330, "Nothing written on the patch", (at("patch")[0], at("patch")[1] + 10))]
    p += [rect(492, 390, 448, 136, OK, GREEN), text(512, 420, "Then", 19, GREEN, "start", True), text(512, 448, ["Press it flat with your palm (fentanyl: at least", "30 seconds). Chart the time, strength and site.", "Check on every shift that it is still there."], 18, anchor="start")]
    save("cns12/cns12_patch_arm.svg", 960, 544, "A medication patch on the upper arm", "A client's shoulder, upper arm and elbow. A plain patch lies flat on the outer side of the upper arm, below a short sleeve, on dry, healthy skin with little hair, away from the site of the last patch. Every edge is sealed and nothing is written on it. Press it flat with the palm, for at least 30 seconds for fentanyl. Chart the time, strength and site, and check on every shift that it is still there.", p)

@fig
def eyedrops():
    SK, SL, H = "#C98F65", "#7A4A2C", "#3A2A20"; p = [title("Into the lower pouch, then close and press"), panel(20, 56, 440, 360), panel(480, 56, 460, 360), text(240, 88, "1. One drop into the pouch", 19, bold=True), text(710, 88, "2. Close, and press the inner corner", 19, bold=True)]
    q = ['<circle cx="270" cy="244" r="84" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="3"/>', path("M214,181 Q176,206 176,244 Q176,282 214,307 Q200,276 200,244 Q200,212 214,181 z", "#BFD6E8", NAVY, 3), path("M212,210 Q202,244 212,278", "none", "#5B3A1E", 8), path("M256,148 Q208,150 190,184 Q186,196 198,194 Q214,172 256,161 z", SK, SL, 3), path("M262,348 Q188,346 136,302 Q128,292 140,289 Q156,294 178,311 Q214,334 262,338 z", SK, SL, 3), path("M138,293 q-14,4 -22,14", "none", H, 3), path("M154,216 q-10,16 0,22 q10,-6 0,-22 z", "#8CC7E2", "#2F5F86", 1.6)]
    q += ['<g transform="translate(154 150)">' + path("M-9,60 L9,60 L14,38 H-14 z", "#ffffff", NAVY, 3) + rect(-26, -34, 52, 72, "#DDE8F2", NAVY, 8, 3) + text(0, 8, "EYE", 18, bold=True) + "</g>", arrow(116, 322, 110, 354, GREEN, 4), text(50, 388, "Gently pull the lower lid down", 18, GREEN, "start", True), label(440, 130, ["Tip close,", "never touching"], (172, 206), "end", RED, side="left")]
    s, at = pic("eyepress", 485, 100, 450, 268, 0, 0, 1.022); t = at("tip"); p += ['<g transform="translate(-10 4)">' + "".join(q) + "</g>", view("Side view", 440, 404, "end"), s, label(500, 396, "The tear duct drains to the nose and throat", (t[0] + 2, t[1] + 8), side="top")]
    save("cns12/cns12_eye.svg", 960, 432, "Where an eye drop goes", "Left, side view of the eye: the lower lid is pulled gently down to make a pouch, and one drop falls from a bottle into the pouch. The tip is close but never touches. Right: a face with the eye closed. The tip of one gloved finger presses on the inner corner of the eye, beside the nose, over the tear duct that drains to the nose and throat.", p)

@fig
def nebmask():
    s, at = pic("nebmask", 20, 60, 440, 420); p = [title("Nebulizer with a mask: upright, snug and misting"), panel(19, 59, 442, 422), s]; m, c = at("mist"), at("cup")
    p += [path("M456,448 H500", "none", NAVY, 11), path("M456,448 H500", "none", "#DCEAF6", 7), rect(500, 414, 96, 60, "#E3E9F0", NAVY, 8, 3), text(548, 451, "Air", 19, bold=True)] + [f'<circle cx="{m[0] + dx}" cy="{m[1] + dy}" r="{r}" fill="#8CC7E2"/>' for dx, dy, r in ((6, 6, 4), (18, -4, 3.4), (22, 12, 3))]
    p += [label(506, 110, ["Mask snug on the nose and cheeks:", "it keeps the mist out of the eyes"], at("mask")), label(506, 190, "Strap behind the head", (at("strap")[0] - 70, at("strap")[1] + 16)), label(506, 250, "Cup upright, or the mist stops", (c[0] + 8, c[1] + 8)), label(616, 440, ["Clean air or oxygen,", "as ordered"], None)]
    p += [box(492, 284, 448, 112, "Use a mask when", ["the client cannot hold a mouthpiece or keep", "the lips closed around it. Sit the client upright.", "Slow, normal breaths."])]
    save("cns12/cns12_neb_with_mask.svg", 960, 496, "Giving a nebulizer with a mask", "Side view of a client who sits upright and wears a clear nebulizer mask. The mask fits snugly on the nose and cheeks, with a strap behind the head. The medication cup hangs upright below the mask, and tubing runs to a source of clean air or oxygen. Use a mask when the client cannot hold a mouthpiece or keep the lips closed around it. Breathe slowly and normally.", p)

@fig
def bleeding():
    p = [title("A clean dressing does not rule out bleeding")]
    for x, n, h, t, c in ((20, "bleed1", "What you see from the door", "Looks fine", NAVY), (490, "bleed2", "What you find when you check", "Slide a gloved hand underneath", GREEN)):
        s, at = pic(n, x + 5, 130, 440, 250); p += [panel(x, 56, 450, 370, c), s, text(x + 225, 88, h, 20, c, bold=True), text(x + 225, 410, t, 18, c, bold=True), label(x + 310, 120, "Dry dressing", at("dressing"), side="left")]
        if n == "bleed2": p.append(label(x + 16, 366, "Blood pools", at("pool"), side="right", c=RED))
    p += [rect(20, 440, 920, 124, TINT, RED), text(480, 468, "Also think of bleeding you cannot see", 19, RED, bold=True), text(480, 496, ["Fast pulse, fast breathing, pale or grey, cold, restless, less urine, a hard or growing belly,", "a drain that fills fast. Blood pressure can stay normal until late."], 17), text(480, 550, "Call now. Do not wait for the next set of vital signs.", 18, RED, bold=True)]
    save("cns17/cns17_bleeding.svg", 960, 580, "Look for blood under the client", "Two drawings of a client lying on the back, with a dressing on the abdomen. Left, from the door: the dressing is dry and looks fine. Right, on checking: blood runs down the side and pools on the sheet, and a gloved hand slides under the back to find it. Below, signs of bleeding that cannot be seen: fast pulse, fast breathing, pale or grey, cold, restless, less urine, a hard or growing belly, a drain that fills fast. Blood pressure can stay normal until late. Call now.", p)

@fig
def stocking():
    p = [title("Putting on a stocking without rolling it")]
    for i, (h, t) in enumerate((("Hand in, hold the heel", ["Put your hand in as far as", "the heel. Pinch the heel."]), ("Turn it inside out to the heel", ["The foot part stays inside.", "The leg part is turned back."]), ("Slip the foot in", ["Ease it over the toes and heel.", "The heel goes in the pocket."]), ("Draw up the leg", ["Pull a little at a time.", "Smooth out every wrinkle."]))):
        x, y = 20 + (i % 2) * 470, 56 + (i // 2) * 296; s, at = pic(f"stock{i + 1}", x + 5, y + 50, 424 if i == 2 else 440, 170, 26 if i == 3 else 0); p += [panel(x, y, 450, 284), num(x + 28, y + 28, i + 1), text(x + 54, y + 35, h, 20, bold=True, anchor="start"), s, text(x + 225, y + 242, t, 18)]
        p.append([label(x + 440, y + 206, "Heel", at("heel"), "end", side="left"), bend(f"M{x + 290},{y + 72} q-40,-12 -84,0"), label(x + 440, y + 214, "Heel in the pocket", at("heel"), "end", side="left"), arrow(x + 260, y + 214, x + 140, y + 214, GREEN, 5)][i] if i != 1 else bend(f"M{x + 290},{y + 72} q-40,-12 -84,0"))
    p += [rect(20, 652, 920, 76, TINT, RED), mark(52, 690, False, 16), text(84, 684, ["Never roll or fold the top down. The extra layers act like a tight band around the leg,", "and can cut off the blood supply. Too long? Get the right size."], 18, RED, "start", True)]
    save("cns17/cns17_apply.svg", 960, 744, "Four steps to put on an anti-embolism stocking", "Four drawings. 1, a hand goes inside the stocking as far as the heel and pinches the heel. 2, the leg part is turned back, inside out, as far as the heel, and the foot part stays inside. 3, the foot slips in, and the heel sits in the heel pocket. 4, two hands draw the stocking up the leg a little at a time and smooth out every wrinkle. A warning says never to roll or fold the top down, because the extra layers act like a tight band.", p)

@fig
def sleeves():
    p = [title("How tight should the sleeve be?")]
    for i, (n, h, t, ok) in enumerate((("sleeve_tight", "Too tight", ["No finger fits.", "Pressure, numbness,", "skin damage."], 0), ("sleeve_right", "Right", ["Two fingers slide in", "between the sleeve", "and the leg."], 1), ("sleeve_loose", "Too loose", ["The whole hand fits.", "It slips down and does", "not squeeze well."], 0))):
        x = 20 + i * 312; c = GREEN if ok else RED; s, at = pic(n, x + 3, 98, 290, 290); p += [panel(x, 56, 296, 420, c), mark(x + 28, 82, ok), text(x + 148, 90, h, 20, c, bold=True), s, text(x + 148, 412, t, 18)]
        if ok:
            for j in (2, 3): (a, b), (e, f) = at(f"k{j}"), at(f"t{j}"); p += [line(a, b, e, f, "#8B5E3C", 15, "").replace("/>", ' opacity=".9"/>'), line(a, b, e, f, "#F3D9BF", 11.5)]
    p.append(foot("Check at the top and the bottom of each sleeve. Use the size that the maker's chart gives for this leg.", 506)); save("cns17/cns17_fit.svg", 960, 524, "The two-finger check for a compression sleeve", "Three lower legs, each with a compression sleeve around the calf. Left, too tight: the sleeve squeezes the calf and no finger fits. Middle, right: two fingers slide in between the sleeve and the leg. Right, too loose: there is a wide gap all around, and the sleeve slips down. Check at the top and the bottom of each sleeve, and use the size that the maker's chart gives.", p)

@fig
def getup():
    p = [title("From lying to sitting without using the belly muscles")]
    for i, (h, t) in enumerate((("Bend the knees", ["Head of the bed up a little.", "Feet flat. Pillow on the", "incision."]), ("Roll in one piece", ["Shoulders, hips and knees", "turn together to the side."]), ("Push up, legs down", ["Push with the arms as the", "legs go over the edge. They", "balance each other."]))):
        x = 20 + i * 312; s, at = pic(f"getup{i + 1}", x + 2, 110, 292, 210); p += [panel(x, 56, 296, 360), num(x + 28, 84, i + 1), text(x + 54, 91, h, 20, bold=True, anchor="start"), s, text(x + 148, 350, t, 18)]
        if i == 1: p.append(bend(f"M{x + 96},150 q50,-26 100,0"))
        if i == 2: p += [arrow(x + 70, 196, x + 58, 144, GREEN, 5), arrow(x + 262, 222, x + 262, 290, GREEN, 5)]
    p += [rect(20, 430, 920, 70, OK, GREEN), text(480, 458, "Sitting straight up from flat pulls hard on an abdominal incision. Rolling does not.", 19, GREEN, bold=True), text(480, 486, "Breathe out while you push. Do not hold your breath.", 18)]
    save("cns17/cns17_roll.svg", 960, 516, "Getting out of bed by rolling to the side", "Three drawings of a client in bed, seen from the side. 1, the client lies on the back with the knees bent, feet flat and a pillow held on the incision. 2, the shoulders, hips and knees roll together to the side. 3, the client pushes up with both arms while the legs go over the edge of the bed. Sitting straight up from flat pulls hard on an abdominal incision. Breathe out while pushing.", p)

@fig
def hipleg():
    s, at = pic("hipleg", 120, 92, 380, 400); p = [title("The leg after a hip fracture"), panel(20, 56, 560, 450), s, view("Client on the back, seen from above", 300, 84, "middle")]; r, l = at("hr"), at("hl")
    p += [text(30, 230, ["Usual leg:", "kneecap", "and toes", "point up"], 18, GREEN, "start", True), text(566, 330, ["Turned", "out"], 18, RED, "end", True), bend(f"M{l[0] + 70},{l[1] - 78} q44,28 34,72", RED, 5)]
    p += [line(r[0] - 60, r[1] + 34, 560, r[1] + 34, GREY, 2, "7 6"), line(l[0] - 30, l[1] + 34, 560, l[1] + 34, GREY, 2, "7 6"), text(574, r[1] + 60, "Shorter", 18, RED, "end", True)]
    p += [rect(600, 56, 340, 450, TINT, RED), text(770, 90, "Suspect a hip fracture if:", 20, RED, bold=True)]; y = 128
    for L in (["Pain in the groin, hip or thigh.", "Knee pain can come from the hip."], ["The leg is shorter, or the foot", "and knee are turned out"], ["It hurts to roll or move the leg"], ["The client cannot lift the leg", "or put weight on it"]): p += [dot(618, y - 6, RED, 6), text(634, y, L, 18, anchor="start")]; y += 26 + 24 * len(L)
    p += [rect(616, 400, 308, 92, "#FFFFFF", RED), text(770, 428, ["Some broken hips look normal.", "Pain is enough: keep the leg", "still, and call."], 18, RED, bold=True)]
    save("cns18/cns18_hipleg.svg", 960, 522, "Signs of a hip fracture", "The legs of a client lying on the back, seen from above. The client's right leg is as usual, with the kneecap and toes pointing up. The injured left leg is shorter, and its knee and foot are turned out. Suspect a hip fracture with pain in the groin, hip or thigh, a shorter or turned leg, pain on rolling or moving the leg, or when the client cannot lift the leg or put weight on it. Some broken hips look normal, so pain is enough: keep the leg still, and call.", p)

@fig
def cprhands():
    p = [title("Where to push, and how far"), panel(20, 56, 424, 450, fill=PALE), text(232, 90, "Lower half of the breastbone", 20, bold=True)]; q = [path("M214,112 C214,138 206,150 176,158 C128,170 104,184 96,232 L92,300 M274,112 C274,138 282,150 312,158 C360,170 384,184 392,232 L396,300 M138,250 C134,320 142,390 148,440 H340 C346,390 354,320 350,250", "none", "#9C6B45", 4), rect(230, 172, 28, 140, "#FFFFFF", NAVY, 10, 3), path("M236,312 L244,336 L252,312 Z", "#FFFFFF", NAVY, 3)]
    for i in range(6): y = 184 + i * 22; q += [path(f"M230,{y} C200,{y-8} 168,{y+4} {156-i*2},{y+34}", "none", GREY, 3), path(f"M258,{y} C288,{y-8} 320,{y+4} {332+i*2},{y+34}", "none", GREY, 3)]
    q += [f'<ellipse cx="244" cy="276" rx="34" ry="26" fill="{GREEN}"/>', text(244, 283, "heel", 18, "#FFFFFF", bold=True), text(244, 372, ["Keep off the soft tip", "and off the ribs."], 18)]
    p += ['<g transform="translate(-12 4)">' + "".join(q) + "</g>", text(232, 470, ["Other hand on top,", "fingers laced and lifted"], 18, bold=True)]
    s, at = pic("cprbed", 462, 104, 476, 336, 30, 4, .9); h = at("hands"); p += [panel(460, 56, 480, 450), s, text(700, 90, "In a bed (side view)", 20, bold=True)]
    p += [path(f"M{h[0] - 7:.0f},{h[1] - 104:.0f} h14 v36 h11 l-18,24 l-18,-24 h11 Z", "#FFFFFF", NAVY, 2), text(474, 150, ["Straight", "arms,", "shoulders", "over the", "hands"], 18, anchor="start", bold=True), text(930, 150, ["Push 5 to 6 cm.", "Let the chest", "come all the", "way back up."], 18, GREEN, "end", True), text(700, 466, "Board under the back, if you use one (orange).", 18, AMBER, bold=True), text(700, 492, "Press the mattress CPR release.", 18, bold=True)]
    save("cns19/cns19_hands.svg", 960, 522, "Hand position and compression depth", "Left: a chest from the front with the breastbone and ribs. A green oval marks the heel of the hand on the lower half of the breastbone, above the soft tip. The other hand goes on top, fingers laced and lifted. Right: a client lies on the back in bed on a board. A nurse stands at the side with straight arms and the shoulders over the hands, and pushes the chest down 5 to 6 centimetres. Let the chest come all the way back up. Press the mattress CPR release.", p)

@fig
def padcontact():
    p = [title("Press the whole pad flat, edges too")]
    for x, n, h, t, ok in ((20, "padflat", "Good contact", "Gel touches the skin everywhere", 1), (490, "padgap", "Air gap", "The AED may not read the heart", 0)):
        c = GREEN if ok else RED; s, at = pic(n, x + 2, 110, 446, 250); p += [panel(x, 56, 450, 360, c), mark(x + 28, 84, ok), text(x + 225, 91, h, 20, c, bold=True), s, text(x + 225, 394, t, 19, c, bold=True), label(x + 20, 190, ["A flat hand on", "the whole pad"], None) if ok else label(x + 225, 138, "Lifted edge, with hair under it", at("gap"), "middle", RED)]
    p += [view("Side view of the chest", 940, 446, "end"), foot("Dry the skin first. Then press down every edge.", 446, x=400)]
    save("cns19/cns19_pad_contact.svg", 960, 464, "AED pad contact, seen from the side", "Two side views of an AED pad on the chest. Good contact: a flat gloved hand presses the pad, and its gel touches the skin everywhere, to every edge. Air gap: one edge is lifted, with hair under it, and the AED may not read the heart. Dry the skin first, and then press down every edge.", p)

@fig
def backblow():
    s, at = pic("backblow", 170, 50, 560, 560); p = [title("Back blows: lean well forward, then strike between the shoulder blades"), s]; h = at("hit"); m = at("mouth")
    p += [arrow(h[0] - 84, h[1] - 88, h[0] - 34, h[1] - 34, GREEN, 8), text(h[0] - 100, h[1] - 100, "5 hard blows", 22, GREEN, bold=True), label(680, 200, ["Heel of the hand, between", "the shoulder blades"], (h[0] + 12, h[1] + 4)), label(680, 340, ["Other arm across the chest,", "to hold the person up"], at("chest")), text(24, 250, ["Lean well", "forward"], 18, bold=True, anchor="start"), arrow(m[0] - 4, m[1] + 22, m[0] - 26, m[1] + 92, GREEN, 5), text(24, m[1] + 70, ["The object", "falls out"], 18, GREEN, "start", True)]
    save("cns19/cns19_back_blows.svg", 960, 616, "Back blows for a choking adult", "Side view of two adults. The person who is choking leans well forward at the waist, with the head low. The rescuer stands at the side and a little behind, with one arm across the person's chest to hold them up. The heel of the rescuer's other hand strikes between the shoulder blades. Give 5 hard blows. The object falls out and not back down.", p)

@fig
def thrusts():
    f, e = "#E8C3A0", "#8A5A36"; p = [title("Abdominal thrusts: fist just above the navel, in and up")]
    for x, n, h in ((20, "thrust_adult", "Adult: stand behind"), (332, "thrust_child", "Child: kneel behind")):
        s, at = pic(n, x + 2, 100, 292, 420); a = at("fist"); p += [panel(x, 56, 296, 474), s, text(x + 148, 88, h, 20, bold=True), arrow(a[0] - 52, a[1] + 44, a[0] - 24, a[1] + 14, GREEN, 5), text(x + 12, a[1] + 72, ["In", "and up"], 18, GREEN, "start", True)]
    X = 792; p += [panel(644, 56, 296, 474), text(X, 88, "Where the fist goes", 20, bold=True), path(f"M{X-28},104 Q{X-26},146 {X-70},158 Q{X-118},168 {X-120},226 L{X-122},262 L{X-92},262 L{X-86},226 Q{X-74},330 {X-82},428 L{X+82},428 Q{X+74},330 {X+86},226 L{X+92},262 L{X+122},262 L{X+120},226 Q{X+118},168 {X+70},158 Q{X+26},146 {X+28},104", f, e, 3)]
    p += [path(f"M{X-12},166 L{X+12},166 L{X+9},262 L{X},282 L{X-9},262 Z", "#F6F0E2", "#A79775", 2.5), path(f"M{X},284 Q{X-40},296 {X-70},352 M{X},284 Q{X+40},296 {X+70},352", "none", "#A79775", 3), f'<ellipse cx="{X}" cy="384" rx="5" ry="7" fill="{e}"/><circle cx="{X}" cy="344" r="23" fill="{GREEN}" stroke="#FFFFFF" stroke-width="3"/>', text(X, 350, "fist", 18, "#FFFFFF", bold=True), text(X + 46, 212, ["Breast-", "bone"], 18, bold=True), text(X + 14, 396, "Navel", 18, bold=True, anchor="start")]
    p += [text(X, 458, ["Just above the navel, well", "below the breastbone."], 18, bold=True), text(X, 510, "Never on the ribs.", 18, RED, bold=True), foot("Make a fist, grip it with your other hand, and pull in and up. Give 5, each one separate.", 560)]
    save("cns19/cns19_abdominal_thrusts.svg", 960, 578, "Abdominal thrusts for an adult and a child", "Three panels. Adult: the rescuer stands behind the person with both arms around the waist, one fist gripped by the other hand, and pulls in and up. Child: the rescuer kneels behind, so that the arms are at the right height. Where the fist goes: just above the navel and well below the breastbone, never on the ribs. Give 5 thrusts, each one separate.", p)

@fig
def naloxone():
    p = [title("Naloxone nasal spray: peel, place, press")]
    for i, (h, t) in enumerate((("Peel and hold", ["Thumb under the plunger,", "two fingers on the sides of the", "nozzle. Do not test or prime it."]), ("Place", ["On the back, head tilted, neck", "supported. Slide the tip in until", "your fingers touch the nose."]), ("Press", ["Push the plunger all the way.", "Note the time. Not breathing well", "in 2 to 3 min? New one, other side."]))):
        x = 20 + i * 312; s, at = pic(f"nal{i + 1}", x + 3, 98, 290, 300); p += [panel(x, 56, 296, 440), s, num(x + 28, 84, i + 1), text(x + 54, 91, h, 20, bold=True, anchor="start"), text(x + 148, 424, t, 17.5)]
        if i == 0: p += [label(x + 284, 176, "Nozzle", at("noz"), "end", side="left"), label(x + 14, 330, "Plunger", at("plunger"), side="top")]
        if i == 2: a = at("push"); p.append(arrow(a[0] + 22, a[1] - 24, a[0] - 2, a[1] + 2, GREEN, 6))
    p.append(foot("One device holds one dose: one spray, one nostril.", 526)); save("cns19/cns19_nasal.svg", 960, 544, "Giving naloxone nasal spray", "Three panels. 1, peel and hold: a gloved hand holds the spray with the thumb under the plunger and two fingers on the sides of the nozzle. Do not test or prime it. 2, place: with the person on the back, the head tilted and the neck supported, slide the tip into a nostril until the fingers touch the nose. 3, press: push the plunger all the way and note the time. If the person is still not breathing well in 2 to 3 minutes, use a new device in the other nostril.", p)

@fig
def fundus():
    s, at = pic("fundus", 20, 126, 560, 314, 0, 16); p = [title("Two hands: one holds, one feels"), panel(19, 56, 562, 440), s]; f, b = at("fun"), at("pub")
    p += [path(f"M{b[0] - 8:.0f},{b[1] + 44:.0f} C{b[0] - 40:.0f},{b[1] + 92:.0f} {f[0] + 30:.0f},{f[1] + 110:.0f} {f[0] - 4:.0f},{f[1] + 72:.0f} C{f[0] - 18:.0f},{f[1] + 30:.0f} {f[0] + 20:.0f},{f[1] + 18:.0f} {f[0] + 60:.0f},{f[1] + 22:.0f} S{b[0] - 10:.0f},{b[1] + 18:.0f} {b[0] - 8:.0f},{b[1] + 44:.0f} Z", "#E79C95", "#A4504A", 2.4, ' fill-opacity=".8" stroke-dasharray="7 5"'), text((f[0] + b[0]) / 2 - 12, f[1] + 70, "uterus", 18, "#5C1F1B", bold=True), f'<ellipse cx="{b[0] + 24:.0f}" cy="{b[1] + 34:.0f}" rx="18" ry="11" fill="#F6F0E2" stroke="#8B7A52" stroke-width="2.4" transform="rotate(35 {b[0] + 24:.0f} {b[1] + 34:.0f})"/>']
    p += [num(46, 82, 2), text(68, 88, ["Second: the other", "hand feels the top"], 18, anchor="start", bold=True), num(350, 82, 1), text(372, 88, ["First: hold here, just", "above the pubic bone"], 18, anchor="start", bold=True), num(at("up")[0] - 4, at("up")[1] - 2, 2), num(at("low")[0] + 18, at("low")[1] - 14, 1), view("Head end", 34, 478), view("Knees bent", 566, 478, "end"), label(440, 410, "Pubic bone", (b[0] + 26, b[1] + 38), "middle", side="top")]
    p += [box(600, 56, 340, 88, "Firm", ["Like a grapefruit. Leave it alone."], GREEN, OK), box(600, 156, 340, 166, "Soft (boggy)", ["Rub in circles until firm,", "call for help, and", "empty the bladder."], RED, TINT, 18), box(600, 334, 340, 162, "Why hold?", ["The lower hand stops the", "uterus from being pushed", "down or turned inside out."], size=18)]
    save("cns20/cns20_twohand.svg", 960, 512, "Feeling the fundus with two hands", "Side view of a client lying on the back with the knees bent. First, one gloved hand holds the lower part of the uterus, just above the pubic bone. Second, the other hand feels the top. The uterus and the pubic bone are drawn as if seen through the skin. Firm like a grapefruit: leave it alone. Soft, or boggy: rub in circles until firm, call for help, and empty the bladder. The lower hand stops the uterus from being pushed down or turned inside out.", p)

if __name__ == "__main__":
    for n in (sys.argv[1:] or FIGS): FIGS[n]()
