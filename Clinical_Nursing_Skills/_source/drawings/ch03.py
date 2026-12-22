"""Original drawings for Chapter 3: python drawings\\ch03.py"""
import math
from svgkit import *

SKIN, SKIN2, GOWN, GOWN2, SCRUB, SCRUB2, WOOD, STEEL, BED, SHEET = "#E3B48C", "#C99668", "#7F9CC4", "#5F7DA8", "#2F6B4F", "#23523C", "#9A6B3C", "#8A949E", "#D5DCE4", "#F4F1EA"
G = GREEN

def line(pts, w=3, c=NAVY, dash=None, cap="round", fill="none"):
    d = "M" + " L".join(f"{round(x,1)},{round(y,1)}" for x, y in pts)
    return f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"

def circ(x, y, r, fill, stroke="none", sw=0): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def ell(x, y, rx, ry, fill, stroke="none", sw=0, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def poly(pts, fill, stroke="none", sw=0): return '<path d="M' + " L".join(f"{round(x,1)},{round(y,1)}" for x, y in pts) + f' Z" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'
def curve(d, c=NAVY, sw=3, end=True): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}"' + (f' marker-end="url(#a{c[1:]})"' if end else "") + "/>"

def person(head, neck, hip, legs, arms=(), top=SCRUB, pants=SCRUB2, hair="#4A3426", k=1.0, face=1, shoes="#333333", far=None):
    """Side-view figure. legs: [(knee, ankle), ...] far leg first; arms: [(elbow, hand), ...] far arm first."""
    o, sh = [], (neck[0], neck[1] + 10 * k)
    def leg(l, c):
        (kx, ky), (ax, ay) = l
        return line([hip, (kx, ky), (ax, ay)], 21 * k, c) + line([(ax - 2 * face, ay + 6 * k), (ax + 18 * k * face, ay + 8 * k)], 12 * k, shoes)
    def arm(a, c):
        (ex, ey), (hx, hy) = a
        mid = (sh[0] + (ex - sh[0]) * .75, sh[1] + (ey - sh[1]) * .75)
        return line([sh, (ex, ey), (hx, hy)], 12 * k, SKIN2 if c == top + "x" else SKIN) + line([sh, mid], 15 * k, top)
    if len(arms) > 1: o.append(arm(arms[0], top))
    if len(legs) > 1: o.append(leg(legs[0], far or pants))
    o.append(leg(legs[-1], pants))
    o.append(line([(neck[0], neck[1] + 12 * k), hip], 34 * k, top))
    o.append(line([neck, (neck[0] + (head[0] - neck[0]) * .6, neck[1] + (head[1] - neck[1]) * .6)], 12 * k, SKIN))
    hx, hy = head; r = 19 * k
    o.append(circ(hx, hy, r, SKIN))
    o.append(f'<path d="M{hx-r*face:.1f},{hy+r*.35:.1f} A{r:.1f},{r:.1f} 0 0 {1 if face > 0 else 0} {hx+r*.62*face:.1f},{hy-r*.78:.1f} Q{hx-r*.1*face:.1f},{hy-r*.35:.1f} {hx-r*face:.1f},{hy+r*.35:.1f} Z" fill="{hair}"/>')
    if arms: o.append(arm(arms[-1], top))
    return "".join(o)

def floor(x1, x2, y): return f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="#9AA3AD" stroke-width="3"/>'
def panel(x, y, w, h, s, c=NAVY, fill="#FFFFFF"): return rect(x, y, w, h, fill, c, 12, 2) + text(x + w / 2, y + 28, s, 18, c, bold=True)

# 1. keep the load close -------------------------------------------------------------------------------------------
p = [text(480, 34, "Keep the load close", 24, bold=True), panel(20, 52, 450, 420, "Close: feet apart, knees bent, back in line", G), panel(490, 52, 450, 420, "Far: the same load strains the back more", RED)]
p += [floor(50, 440, 430), person((190, 150), (190, 178), (178, 290), [((196, 352), (148, 412)), ((214, 352), (222, 412))], [((200, 252), (250, 252)), ((202, 254), (252, 258))])]
p += [rect(252, 218, 70, 56, "#E8D9B8", WOOD, 4), text(287, 252, "Load", 17, "#4A3010", bold=True)]
p += [line([(178, 306), (178, 330)], 2, G), line([(287, 278), (287, 330)], 2, G), arrow(200, 330, 284, 330, G), arrow(265, 330, 181, 330, G), text(300, 336, "short distance", 17, G, "start", True)]
p += [floor(520, 910, 430), person((702, 190), (682, 212), (598, 268), [((604, 344), (588, 412)), ((610, 344), (606, 412))], [((748, 258), (790, 290)), ((750, 262), (794, 296))])]
p += [rect(792, 262, 70, 56, "#E8D9B8", WOOD, 4), text(827, 296, "Load", 17, "#4A3010", bold=True)]
p += [line([(598, 284), (598, 372)], 2, RED), line([(827, 322), (827, 372)], 2, RED), arrow(640, 368, 824, 368, RED), arrow(740, 368, 602, 368, RED), text(712, 394, "long distance", 17, RED, bold=True)]
p += [text(245, 458, "Raise the bed so that you do not have to bend.", 17, GREY), text(715, 458, "Bent back, reaching out, legs straight", 17, GREY)]
save("cns03/cns03_load.svg", 960, 490, "Keep the load close", "Two side views of a nurse holding the same load. On the left the load is close to the body, the feet are apart, the knees are bent and the back is in line. On the right the nurse bends forward at the waist with straight legs and holds the load far from the body, which strains the back more.", p)

# 2. 30 degree tilt, seen from the foot of the bed ------------------------------------------------------------------
def pelvis(cx, cy, deg, col=GOWN):
    """Cross-section at the hips. deg 0 = flat on the back; turned to the viewer's right."""
    def at(x, y):
        a = math.radians(-deg); return cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)
    s = at(0, 50); t1 = at(-104, 4); t2 = at(104, 4); h1 = at(-60, 2); h2 = at(60, 2)
    return (ell(cx, cy, 122, 62, SKIN, SKIN2, 3, -deg) + line([h1, at(-26, 20), at(0, 30), at(26, 20), h2], 13, "#FFFFFF") + line([h1, at(-95, 8)], 13, "#FFFFFF") + line([h2, at(95, 8)], 13, "#FFFFFF")
            + line([at(0, 24), at(0, 44)], 20, "#FFFFFF")), s, t1, t2
def mattress(x, y, w): return rect(x, y, w, 44, SHEET, "#B9B09C", 8)
p = [text(480, 34, "Turned a little, or all the way? Seen from the foot of the bed", 24, bold=True), panel(20, 52, 450, 400, "30-degree tilt", G), panel(490, 52, 450, 400, "90 degrees: avoid", RED)]
b, s, t1, t2 = pelvis(240, 232, -30)
p += [mattress(50, 318, 390), poly([(236, 318), (66, 318), (74, 300), (84, 190), (112, 182), (150, 232), (210, 288)], "#CFE0F3", "#5F7DA8", 2), b]
p += [text(100, 290, "Pillow", 17, NAVY, "start", True)]
p += [circ(s[0], s[1], 9, G), circ(t2[0], t2[1], 9, G), line([(s[0] - 2, s[1] + 10), (186, 372)], 2, G), text(60, 392, "Tailbone (sacrum) is off the bed", 17, G, "start", True), line([(t2[0] + 6, t2[1] + 8), (372, 400)], 2, G), text(445, 420, "Hip bone (trochanter) is not under the weight", 17, G, "end", True)]
b, s, t1, t2 = pelvis(0, 0, -90)
p += [mattress(520, 318, 390), f'<g transform="translate(715 214) scale(.85)">{b}</g>', circ(715 + t2[0] * .85, 214 + t2[1] * .85, 11, RED), line([(724, 308), (790, 372)], 2, RED), text(715, 392, "The full weight of the hips presses on", 17, RED, bold=True), text(715, 416, "one small bone (the trochanter)", 17, RED, bold=True)]
save("cns03/cns03_tilt30.svg", 960, 470, "The 30-degree tilt compared with lying fully on the side", "Two cross-sections of a client's hips on a mattress, seen from the foot of the bed. In the 30-degree tilt a pillow behind the back holds the client part way over, so that the sacrum is off the bed and the trochanter is not under the weight. At 90 degrees the full weight of the hips presses on one trochanter.", p)

# 3. raised head of bed ----------------------------------------------------------------------------------------------
def bedside(x, y, deg, knee, name, note, c=NAVY):
    """Side view of a bed, hinge at x."""
    a = math.radians(deg); L = 150
    hx, hy = x - L * math.cos(a), y - L * math.sin(a)
    kx, ky = x + 70, y - knee; fx, fy = x + 165, y
    o = [line([(x - 160, y + 46), (x + 170, y + 46)], 9, STEEL), line([(x - 130, y + 46), (x - 130, y + 84)], 7, STEEL), line([(x + 140, y + 46), (x + 140, y + 84)], 7, STEEL), circ(x - 130, y + 90, 9, "#444"), circ(x + 140, y + 90, 9, "#444"),
         line([(hx, hy), (x, y), (kx, ky), (fx, fy)], 26, BED), line([(x, y + 20), (x + 2, y + 44)], 5, STEEL)]
    nx, ny = math.sin(a), -math.cos(a)      # outward from the mattress
    off = 28
    def on(d, o2=off): return x - d * math.cos(a) + -nx * -o2 if False else x - d * math.cos(a) + (nx * o2 if deg else 0), y - d * math.sin(a) + ny * o2
    hd, nk, hp = on(134, 36), on(104), (x + 6 * (deg > 0) + 4, y - 30)
    o += [line([hp, (kx, ky - 24), (fx - 14, fy - 24)], 20, GOWN2), line([nk, hp], 32, GOWN), line([nk, hd], 11, SKIN), circ(hd[0], hd[1], 18, SKIN), line([(nk[0] + (hp[0] - nk[0]) * .2, nk[1] + (hp[1] - nk[1]) * .2), (nk[0] + (hp[0] - nk[0]) * .75 + 10, nk[1] + (hp[1] - nk[1]) * .75 - 6), (x + 50, y - knee - 36)], 11, SKIN),
          line([(fx - 14, fy - 26), (fx - 12, fy - 46)], 11, SKIN)]
    if deg > 5:
        o += [line([(x - 130, y), (x, y)], 2, RED, "6 5"), curve(f"M{x-62:.0f},{y} A62,62 0 0 1 {x-62*math.cos(a):.1f},{y-62*math.sin(a):.1f}", RED, 3)]
    o += [text(x, y + 124, name, 19, c, bold=True), text(x, y + 148, note, 16, GREY)]
    return "".join(o)
p = [text(480, 34, "How high is the head of the bed?", 24, bold=True),
     bedside(250, 190, 0.001, 0, "Supine", "flat"), bedside(715, 190, 30, 14, "Semi-Fowler’s", "about 30°"),
     bedside(250, 540, 45, 18, "Fowler’s", "about 45°"), bedside(715, 540, 75, 18, "High Fowler’s", "upright, up to 90°")]
save("cns03/cns03_fowler.svg", 960, 706, "Head-of-bed angles", "Four side views of a client in bed: supine with the bed flat, semi-Fowler's with the head of the bed at about 30 degrees, Fowler's at about 45 degrees, and high Fowler's upright, at up to 90 degrees. In the raised positions the knees are slightly bent.", p)

# 4. slider sheets ---------------------------------------------------------------------------------------------------
p = [text(480, 34, "Two slippery layers do the work", 24, bold=True)]
p += [rect(60, 330, 840, 56, SHEET, "#B9B09C", 10), text(470, 364, "Mattress and bottom sheet", 17, "#5A523F", bold=True)]
p += [line([(130, 318), (800, 318)], 9, "#D98A2B"), line([(170, 300), (760, 300)], 9, "#2C7FB8")]
p += [rect(70, 246, 26, 84, "#F3F3F3", "#8A949E", 8), rect(44, 190, 14, 200, WOOD, WOOD, 4), text(105, 226, "Pillow at the headboard", 17, NAVY, "start", True), line([(140, 234), (92, 262)], 2)]
p += [line([(215, 272), (470, 272)], 42, GOWN), line([(470, 272), (700, 272)], 24, GOWN2), circ(176, 266, 24, SKIN), line([(700, 272), (712, 250)], 12, SKIN), line([(250, 258), (330, 246), (290, 240)], 13, SKIN)]
p += [arrow(520, 200, 330, 200, G, 5), text(540, 206, "Slide. Do not lift.", 20, G, "start", True)]
p += [line([(700, 300), (760, 430)], 2, "#2C7FB8"), text(915, 450, "Top sheet: you hold this one. It moves with the client.", 17, "#1F5F8B", "end", True)]
p += [line([(300, 318), (260, 476)], 2, "#A86414"), text(60, 496, "Bottom sheet: it stays still. The slippery sides face each other.", 17, "#8A4F0B", "start", True)]
p = [p[0], '<g transform="translate(0 -100)">'] + p[1:] + ["</g>"]
save("cns03/cns03_slider.svg", 960, 420, "How a pair of slider sheets works", "Side view of a client on a bed. Between the client and the bottom sheet are two slider sheets with their slippery sides facing each other. The bottom sheet stays still. The staff hold the top sheet, which moves with the client toward the head of the bed. A pillow stands against the headboard.", p)

# 5. logroll, from above ------------------------------------------------------------------------------------------------
def top(x, y, s, n, c=SCRUB): return ell(x, y, 34, 22, c) + circ(x, y, 15, SKIN) + circ(x, y - 1, 14, "#4A3426") + ""
p = [text(480, 34, "Logroll: who holds what (seen from above)", 24, bold=True), rect(190, 120, 660, 200, SHEET, "#B9B09C", 14), rect(204, 160, 80, 120, "#FFFFFF", "#B9B09C", 10)]
p += [line([(330, 220), (540, 220)], 84, GOWN), line([(540, 200), (780, 202)], 34, GOWN2), line([(540, 240), (780, 238)], 34, GOWN2), circ(262, 220, 32, SKIN), rect(290, 200, 22, 40, "#F7E7B5", "#B08A1E", 5), line([(350, 190), (440, 208), (400, 222)], 18, SKIN), line([(350, 250), (440, 234), (400, 218)], 18, SKIN)]
# helper 1 at head
p += [ell(120, 220, 24, 44, SCRUB), circ(120, 220, 20, "#4A3426"), line([(130, 186), (190, 178), (300, 180)], 12, SKIN), line([(130, 254), (190, 262), (300, 260)], 12, SKIN)]
def helper(x, hands, n):
    o = [line([(x + (-20 if hx < x else 20), 372), (hx, hy)], 12, SKIN) for hx, hy in hands]
    return "".join(o) + ell(x, 386, 46, 24, SCRUB) + circ(x, 386, 20, "#4A3426") + text(x, 392, str(n), 17, "#FFFFFF", bold=True)
p += [helper(400, [(350, 182), (520, 180)], 2), helper(600, [(480, 182), (680, 182)], 3), text(120, 226, "1", 17, "#FFFFFF", bold=True)]
p += [curve("M800,176 C846,186 846,262 806,276", G, 5), text(846, 104, "Rolls toward 2 and 3", 17, G, "end", True)]
p += [boxed(20, 440, 296, 116, ["1. Leader, at the head", "Holds the head and neck in", "line. Gives every command."], 17), boxed(332, 440, 296, 116, ["2. At the chest", "Far shoulder and far hip"], 17), boxed(644, 440, 296, 116, ["3. At the hips", "Far waist and far knee.", "Arms cross with helper 2."], 17)]
p += [text(480, 590, "Add a fourth person for the legs, for lines, or to check the skin and change the sheet.", 18, NAVY, bold=True)]
save("cns03/cns03_logroll.svg", 960, 610, "Team positions for a logroll", "A bed seen from above with a client lying on the back and wearing a collar. Person 1, the leader, stands at the head and holds the head and neck in line. Person 2 reaches to the far shoulder and far hip. Person 3 reaches to the far waist and far knee, with arms crossing those of person 2. The client rolls toward persons 2 and 3. A fourth person helps with the legs, the lines or the skin check.", p)

# 6. readiness steps -----------------------------------------------------------------------------------------------------
rows = [("1. SIT", "Sits on the side of the bed without support for up to 1 minute, and reaches across to shake your hand", "Total lift"),
        ("2. STRETCH", "Straightens one knee and moves the foot up and down 3 times, on each side that will bear weight", "Total lift"),
        ("3. STAND", "Stands up and stays balanced for up to 1 minute", "Sit-to-stand lift, or another standing aid"),
        ("4. STEP", "Marches on the spot, then steps forward and back with each foot", "Standing aid, or hands-on help with a belt")]
p = [text(480, 34, "Is the client ready to stand and walk?", 24, bold=True), text(320, 66, "Ask the client to do this", 17, GREY, bold=True), text(800, 66, "If not, stop here and use", 17, RED, bold=True)]
y = 80
for i, (h, q, n) in enumerate(rows):
    p += [rect(30, y, 580, 84), text(50, y + 30, h, 19, anchor="start", bold=True), text(50, y + 55, q, 16, GREY, "start", wrap=68), arrow(612, y + 42, 664, y + 42, RED), boxed(668, y, 262, 84, n, 17, TINT, RED, RED, True, 27)]
    p += [arrow(320, y + 85, 320, y + 110, G), text(336, y + 105, "Yes", 16, G, "start", True)]; y += 112
p += [boxed(30, y, 580, 50, "Walks, with the aid the care plan names", 19, "#EAF3EE", G, G, True)]
p += [boxed(668, y, 262, 50, "In doubt? Use the safer choice.", 17, "#FFFFFF", NAVY, NAVY, True)]
save("cns03/cns03_ready.svg", 960, y + 68, "Checking readiness to stand and walk in four steps", "A flow chart with four tasks in order: sit, stretch, stand and step. Each yes leads down to the next task, and four yes answers lead to walking with the aid that the care plan names. A no at sit or stretch leads to a total lift, a no at stand leads to a sit-to-stand lift or another standing aid, and a no at step leads to a standing aid or hands-on help with a belt. In doubt, use the safer choice.", p)

# 7. wheelchair placement from above ---------------------------------------------------------------------------------------
p = [text(480, 34, "Set up the wheelchair (seen from above)", 24, bold=True), rect(40, 70, 620, 190, SHEET, "#B9B09C", 14), rect(56, 110, 90, 110, "#FFFFFF", "#B9B09C", 10), text(400, 110, "Bed: lowest height that lets the feet rest flat. Brakes on.", 17, "#5A523F", bold=True)]
p += [ell(350, 236, 44, 28, GOWN), circ(350, 234, 19, "#8C8C8C"), line([(332, 258), (332, 306)], 20, GOWN2), line([(368, 258), (368, 306)], 20, GOWN2), ell(332, 316, 10, 15, "#333"), ell(368, 316, 10, 15, "#333")]
p += [text(268, 300, "Weaker", 17, RED, bold=True), text(268, 322, "side", 17, RED, bold=True)]
wc = (rect(-52, -46, 104, 100, "#5F7DA8", NAVY, 8) + rect(-64, -56, 12, 108, "#333333", "#333333", 4) + rect(52, -56, 12, 108, "#333333", "#333333", 4) + rect(-58, -62, 116, 16, NAVY, NAVY, 4)
      + line([(-34, 56), (-48, 74)], 8, STEEL) + line([(34, 56), (48, 74)], 8, STEEL))
p += [f'<g transform="translate(500 366) rotate(45)">{wc}</g>', text(500, 372, "Chair", 18, "#FFFFFF", bold=True)]
p += [text(392, 418, "front", 17, NAVY, bold=True), text(350, 462, "Stronger side: chair goes here", 17, G, bold=True), arrow(420, 442, 440, 426, G)]
p += [text(640, 300, "Chair at about 45° to the bed", 18, NAVY, "start", True), line([(634, 296), (580, 330)], 2)]
p += [text(640, 350, "Check before the client moves:", 18, NAVY, "start", True)] + [text(640, 380 + i * 27, s, 17, GREY, "start") for i, s in enumerate(["both brakes on", "footrests swung out of the way", "near armrest removed, if it helps", "shoes on, belt snug, path clear"])]
save("cns03/cns03_chair.svg", 960, 490, "Placing a wheelchair for a transfer", "A bed and a wheelchair seen from above. The client sits on the side of the bed with both feet on the floor. The wheelchair is at about 45 degrees to the bed, on the client's stronger side. Both brakes are on, the footrests are out of the way, shoes are on, the belt is snug and the path is clear.", p)

# 8. slings ----------------------------------------------------------------------------------------------------------------
def sling(x, top_y, name, note, headrest):
    o = [person((x, 150), (x, 178), (x, 300), [((x + 84, 312), (x + 92, 396))], [], GOWN, GOWN2, "#8C8C8C")]
    c = "#C77E1B"
    o += [line([(x - 22, top_y), (x - 24, 250), (x - 20, 318), (x + 64, 330)], 12, c), line([(x + 60, 330), (x + 96, 290), (x + 70, 250)], 8, c)]
    o += [line([(x + 4, 192), (x + 34, 246), (x + 12, 262)], 12, SKIN), line([(x + 2, 190), (x + 20, 220)], 15, GOWN)]
    o += [line([(x - 60, top_y), (x - 60, 316)], 2, NAVY), line([(x - 68, top_y), (x - 52, top_y)], 2, NAVY), line([(x - 68, 316), (x - 52, 316)], 2, NAVY)]
    return "".join(o) + text(x + 20, 436, name, 19, NAVY, bold=True) + text(x + 20, 462, note, 17, GREY)
p = [text(480, 34, "Where the sling should sit", 24, bold=True), panel(20, 52, 300, 440, "", NAVY), panel(330, 52, 300, 440, "", NAVY), panel(640, 52, 300, 440, "Before every lift, check", RED),
     sling(150, 128, "Full-body (hammock) sling", ["Tailbone to the top of the head", ""], True), sling(460, 186, "Quick-fit sling", ["Tailbone to the top of the shoulders", ""], False)]
for i, (h, s) in enumerate([("Weight", "under the lift’s limit AND under the sling’s limit"), ("Match", "this sling is approved for this lift"), ("Size", "right for this client’s weight and body"), ("Label", "you can read it"), ("Damage", "no holes, fraying, loose stitching or discoloured areas")]):
    yy = 116 + i * 76; p += [circ(668, yy - 6, 8, RED), text(686, yy, h, 18, NAVY, "start", True), text(686, yy + 23, s, 16, GREY, "start", wrap=33)]
save("cns03/cns03_sling.svg", 960, 510, "Sling position and the checks before a lift", "Two side views of a seated client in a sling. A full-body hammock sling reaches from the tailbone to the top of the head. A quick-fit sling reaches from the tailbone to the top of the shoulders. A list gives the checks before every lift: the client's weight is under the limit of both the lift and the sling, the sling is approved for the lift, the size is right, the label can be read, and there is no damage.", p)

# 9. sit-to-stand lift ---------------------------------------------------------------------------------------------------------
p = [text(480, 34, "Sit-to-stand lift: check these points", 24, bold=True), floor(60, 900, 520)]
p += [rect(560, 330, 190, 26, SHEET, "#B9B09C", 6), rect(566, 356, 178, 20, STEEL, STEEL, 3), line([(590, 376), (590, 512)], 8, STEEL), line([(726, 376), (726, 512)], 8, STEEL)]
# lift
p += [line([(300, 486), (560, 486)], 14, NAVY), circ(310, 506, 13, "#333"), circ(552, 506, 13, "#333"), line([(330, 480), (330, 210)], 16, NAVY), line([(330, 220), (430, 196)], 14, NAVY), line([(430, 196), (456, 214)], 9, "#333"), line([(330, 400), (424, 400)], 10, NAVY), rect(424, 366, 20, 62, "#333333", "#333333", 8), rect(420, 462, 108, 14, "#333333", "#333333", 4), line([(330, 250), (286, 226)], 9, NAVY)]
# client rising
p += [line([(540, 246), (580, 250)], 1, "none"), person((522, 136), (530, 166), (566, 296), [((456, 366), (484, 446))], [], GOWN, GOWN2, "#8C8C8C", face=-1)]
p += [line([(556, 238), (520, 244), (444, 206)], 13, "#C77E1B"), line([(528, 232), (584, 248)], 26, "#E0A14D"), line([(532, 182), (492, 238), (452, 214)], 12, SKIN), line([(532, 182), (510, 212)], 15, GOWN)]
def call(x, y, s, tx, ty, anchor="start", w=26):
    return line([(tx, ty), (x, y)], 2, RED) + circ(x, y, 5, RED) + "".join([])
labs = [((452, 214), (250, 120), ["Hands hold the handles.", "Arms are OUTSIDE the sling."], 40, 96), ((556, 246), (680, 190), ["Sling around the waist,", "buckle fastened"], 690, 180), ((434, 396), (216, 326), ["Leg support just", "below the kneecaps"], 40, 320), ((474, 468), (752, 436), ["Both feet flat on", "the platform"], 760, 430), ((310, 506), (220, 450), ["Base open. Brakes", "off while lifting, if", "the manual says so"], 40, 420)]
for (x, y), (lx, ly), s, tx, ty in labs: p += [line([(lx, ly), (x, y)], 2, RED), circ(x, y, 6, RED), text(tx, ty, s, 17, NAVY, "start", True)]
save("cns03/cns03_sitstand.svg", 960, 545, "Check points on a sit-to-stand lift", "Side view of a client rising from the side of a bed with a sit-to-stand lift. The hands hold the handles with the arms outside the sling. The sling is around the waist with the buckle fastened. The leg support is just below the kneecaps. Both feet are flat on the platform. The base is open, and the brakes are off while lifting if the manual says so.", p)

# 10. client starts to fall --------------------------------------------------------------------------------------------------------
p = [text(480, 34, "If a client starts to fall: guide, do not catch", 24, bold=True)]
for i, (t, n) in enumerate([("1. Step in close, behind", ["Feet apart, one foot back.", "Hold the belt. Call for help."]), ("2. Guide them down", ["Bend your hips and knees.", "Let the client slide down your leg."]), ("3. Protect the head", ["Stay with them. Check for injury", "BEFORE anyone moves them."])]):
    x = 20 + i * 313; p += [panel(x, 52, 296, 420, t, NAVY), floor(x + 20, x + 276, 396), text(x + 148, 424, n, 17, GREY)]
BELT = "#D98A2B"
# panel 1: nurse behind (left), client leaning back
p += [person((112, 128), (112, 156), (98, 262), [((70, 326), (52, 380)), ((128, 322), (134, 380))], [((150, 214), (178, 244))]), person((206, 142), (200, 170), (198, 276), [((214, 330), (206, 380)), ((232, 326), (240, 380))], [((224, 222), (246, 262))], GOWN, GOWN2, "#8C8C8C"), line([(182, 254), (216, 258)], 11, BELT), line([(112, 168), (148, 216), (184, 252)], 12, SKIN), line([(112, 168), (136, 200)], 15, SCRUB)]
# panel 2: nurse lunging, client sliding down the thigh
p += [person((424, 176), (420, 204), (392, 296), [((358, 350), (338, 384)), ((470, 318), (486, 380))], []), person((506, 222), (498, 250), (494, 342), [((548, 334), (574, 384)), ((552, 338), (584, 386))], [((526, 296), (552, 318))], GOWN, GOWN2, "#8C8C8C"), line([(478, 322), (512, 326)], 11, BELT), line([(420, 216), (452, 270), (480, 318)], 12, SKIN), line([(420, 216), (440, 248)], 15, SCRUB), arrow(606, 250, 606, 320, G, 5)]
# panel 3: client seated/lying, nurse kneeling, hand under head
p += [line([(730, 372), (846, 378)], 34, GOWN), line([(846, 380), (912, 384)], 20, GOWN2), circ(700, 360, 19, "#8C8C8C"), circ(703, 363, 15, SKIN), person((716, 228), (708, 256), (684, 330), [((724, 378), (668, 386))], [], face=1), line([(708, 268), (722, 320), (706, 344)], 12, SKIN), line([(708, 268), (718, 300)], 15, SCRUB), line([(708, 268), (752, 312), (776, 352)], 12, SKIN), line([(708, 268), (736, 296)], 15, SCRUB)]
p += [boxed(20, 486, 922, 62, ["If a bed or chair is right behind the client, use the belt to guide them to sit on it instead.", "Afterward, use a mechanical lift if they cannot get up by themselves."], 17, "#EAF3EE", G, G, True)]
save("cns03/cns03_fall.svg", 960, 564, "Guiding a falling client to the floor", "Three panels. 1, the nurse steps in close behind the client with feet apart, holds the belt and calls for help. 2, the nurse bends the hips and knees and lets the client slide down the nurse's leg. 3, the client is on the floor and the nurse kneels, protecting the head. The nurse stays and checks for injury before anyone moves the client. If a bed or chair is right behind the client, the nurse guides them to sit on it instead. A mechanical lift is used if the client cannot get up alone.", p)

# 11. crutch fit --------------------------------------------------------------------------------------------------------------------
def front(x, hipy=330):
    return (line([(x - 26, hipy), (x - 28, 430), (x - 28, 520)], 26, GOWN2) + line([(x + 26, hipy), (x + 28, 430), (x + 28, 520)], 26, GOWN2) + ell(x - 34, 532, 17, 10, "#333") + ell(x + 34, 532, 17, 10, "#333")
            + poly([(x - 56, 176), (x + 56, 176), (x + 44, 344), (x - 44, 344)], GOWN) + line([(x, 160), (x, 176)], 20, SKIN) + circ(x, 128, 30, SKIN) + f'<path d="M{x-31},126 A31,31 0 0 1 {x+31},126 Q{x},100 {x-31},126 Z" fill="#8C8C8C"/>')
p = [text(480, 34, "Fit the aid to the client, who stands tall in their usual shoes", 24, bold=True), floor(30, 930, 544)]
x = 290
for s in (-1, 1):
    tx = x + s * 108
    p += [line([(x + s * 78, 224), (tx, 538)], 8, WOOD), line([(x + s * 100, 224), (tx + s * 3, 538)], 8, WOOD), line([(x + s * 72, 218), (x + s * 106, 218)], 14, "#6B6B6B"), line([(x + s * 86, 334), (x + s * 112, 334)], 10, "#333333"), rect(tx - 8 + (s > 0) * 1, 526, 17, 18, "#333333", "#333333", 4)]
p += [front(x)]
for s in (-1, 1): p += [line([(x + s * 54, 190), (x + s * 84, 264), (x + s * 98, 328)], 17, SKIN), line([(x + s * 54, 190), (x + s * 70, 230)], 22, GOWN)]
p += [line([(x - 84, 204), (x - 130, 190)], 2, RED), text(24, 122, ["Gap of 2 to 3", "finger widths", "(about 5 cm)", "below the armpit"], 17, RED, "start", True)]
p += [line([(x + 100, 334), (x + 160, 360)], 2, RED), text(x + 166, 356, ["Handgrip at", "the wrist crease"], 17, RED, "start", True), line([(x + 86, 264), (x + 160, 232)], 2, RED), text(x + 166, 216, ["Elbow slightly", "bent (15 to 30°)"], 17, RED, "start", True)]
p += [line([(x - 114, 532), (x - 150, 470)], 2, RED), text(20, 404, ["Tips about 5 cm", "out from the shoes", "and 15 cm ahead"], 17, RED, "start", True)]
p += [line([(606, 70), (606, 580)], 2, "#C5CCD4"), text(300, 580, "Crutches: weight goes through the hands", 18, NAVY, bold=True)]
x = 740
p += [front(x), line([(x - 54, 190), (x - 78, 262), (x - 84, 332)], 17, SKIN), line([(x - 54, 190), (x - 68, 230)], 22, GOWN), line([(x + 54, 190), (x + 84, 258), (x + 96, 322)], 17, SKIN), line([(x + 54, 190), (x + 70, 226)], 22, GOWN),
      line([(x + 86, 328), (x + 118, 328)], 13, WOOD), line([(x + 102, 328), (x + 102, 532)], 9, WOOD), rect(x + 94, 528, 17, 16, "#333333", "#333333", 4)]
p += [circ(x - 28, 430, 13, RED), text(x - 48, 440, ["Painful", "or weak", "leg"], 17, RED, "end", True), line([(x + 120, 332), (x + 134, 356)], 2, RED), text(x + 118, 378, ["Handle at", "wrist", "crease"], 17, RED, "start", True), text(780, 580, "Cane: hand opposite the weak leg", 18, NAVY, bold=True)]
save("cns03/cns03_fit.svg", 960, 600, "Fitting crutches and a cane", "Front views of two clients standing tall. The first has underarm crutches: a gap of 2 to 3 finger widths, about 5 centimetres, below the armpit, the handgrip at the wrist crease, the elbow slightly bent at 15 to 30 degrees, and the tips about 5 centimetres out from the shoes and 15 centimetres ahead. Weight goes through the hands. The second holds a cane in the hand opposite the weak leg, with the handle at the wrist crease.", p)

# 12. stairs ------------------------------------------------------------------------------------------------------------------------
def shoe(x, y, c, s): return f'<path d="M{x-24},{y} v-20 q14,-6 20,4 q10,8 26,8 q6,0 6,8 z" fill="{c}"/>' + text(x - 2, y - 32, s, 17, c, bold=True)
p = [text(480, 34, "Stairs: up with the good leg, down with the bad", 24, bold=True), panel(20, 52, 450, 340, "Going up", G), panel(490, 52, 450, 340, "Going down", NAVY)]
p += [poly([(50, 360), (190, 360), (190, 290), (320, 290), (320, 220), (440, 220), (440, 376), (50, 376)], "#E6DFD2", "#B9B09C", 2)]
p += [line([(70, 250), (430, 110)], 7, WOOD), text(60, 176, "Hold the rail", 17, "#6B4A22", "start", True)]
p += [shoe(250, 290, G, "1 strong leg"), shoe(102, 360, RED, "2 weak leg"), line([(160, 356), (148, 270)], 7, "#333"), text(146, 260, "3 aid", 17, "#333", bold=True)]
p += [poly([(520, 220), (640, 220), (640, 290), (770, 290), (770, 360), (910, 360), (910, 376), (520, 376)], "#E6DFD2", "#B9B09C", 2), line([(530, 110), (890, 250)], 7, WOOD), text(900, 176, "Hold the rail", 17, "#6B4A22", "end", True)]
p += [line([(748, 286), (738, 200)], 7, "#333"), text(756, 250, "1 aid", 17, "#333", "start", True), shoe(690, 290, RED, "2 weak leg"), shoe(572, 220, G, "3 strong leg")]
save("cns03/cns03_stairs.svg", 960, 410, "The order of steps on stairs", "Two staircases. Going up: hold the rail, then 1, the strong leg goes up, 2, the weak leg follows, 3, the aid follows. Going down: hold the rail, then 1, the aid goes down, 2, the weak leg goes down, 3, the strong leg follows.", p)

# 13. passive range of motion --------------------------------------------------------------------------------------------------------
p = [text(480, 34, "Support the limb at the joints, and move slowly", 24, bold=True), rect(60, 330, 840, 46, SHEET, "#B9B09C", 10), rect(80, 296, 110, 36, "#FFFFFF", "#B9B09C", 10)]
p += [line([(205, 306), (460, 306)], 46, GOWN), circ(160, 286, 25, SKIN), line([(250, 300), (340, 292), (400, 298)], 14, SKIN), line([(460, 310), (640, 314), (800, 314)], 26, GOWN2), line([(800, 314), (806, 290)], 13, SKIN)]
p += [line([(460, 304), (560, 188)], 30, GOWN), line([(560, 188), (690, 206)], 24, SKIN), line([(690, 206), (702, 178)], 14, SKIN)]
p += [line([(600, 96), (566, 140), (552, 204)], 15, SCRUB), line([(566, 140), (550, 206)], 13, SKIN2), line([(760, 96), (738, 150), (690, 220)], 15, SCRUB), line([(738, 150), (692, 220)], 13, SKIN2), circ(550, 208, 11, SKIN2), circ(690, 222, 11, SKIN2)]
p += [line([(536, 212), (420, 180)], 2, RED), text(410, 160, ["One hand under", "the knee"], 17, RED, "end", True), line([(704, 226), (772, 232)], 2, RED), text(778, 226, ["One hand under", "the heel and ankle"], 17, RED, "start", True)]
p += [curve("M548,92 C510,66 450,66 412,104", G, 5), text(480, 62, "bend", 18, G, bold=True)]
p += [boxed(60, 394, 840, 64, ["Stop at resistance or pain. Never force a joint.", "Watch the client’s face the whole time."], 18, TINT, RED, RED, True)]
save("cns03/cns03_rom.svg", 960, 474, "Supporting the leg during passive range of motion", "Side view of a client lying on the back while a nurse bends one hip and knee. One of the nurse's hands supports under the knee and the other under the heel and ankle. Stop at resistance or pain, never force a joint, and watch the client's face.", p)

# 14. walking with a belt ----------------------------------------------------------------------------------------------------------------
p = [text(480, 34, "Walking with a transfer belt", 24, bold=True), floor(30, 930, 430)]
# wheelchair and second person
p += [person((92, 152), (96, 180), (84, 292), [((62, 356), (46, 412)), ((112, 354), (116, 412))], [((132, 238), (172, 256)), ((134, 240), (176, 258))], "#5B4B8A", "#443768")]
p += [line([(172, 256), (196, 262), (200, 350), (282, 350), (290, 410), (312, 412)], 8, STEEL), line([(204, 270), (206, 338)], 14, "#5F7DA8"), line([(206, 344), (280, 344)], 16, "#5F7DA8"), circ(226, 384, 44, "none", "#333", 7), circ(226, 384, 5, "#333"), circ(290, 418, 11, "none", "#333", 5)]
# client
p += [person((628, 150), (620, 178), (612, 292), [((598, 356), (576, 412)), ((640, 352), (644, 412))], [((660, 240), (712, 262)), ((662, 242), (716, 264))], GOWN, GOWN2, "#8C8C8C")]
p += [line([(594, 268), (636, 272)], 12, "#D98A2B")]
# walker
p += [line([(700, 264), (742, 264)], 12, "#333"), line([(712, 268), (700, 424)], 7, STEEL), line([(740, 268), (766, 410)], 7, STEEL), line([(708, 330), (752, 330)], 5, STEEL), circ(768, 418, 10, "#333")]
# nurse
p += [person((508, 134), (508, 162), (498, 284), [((474, 350), (452, 412)), ((532, 350), (540, 412))], [((548, 232), (598, 270))])]
p += [line([(598, 262), (540, 100)], 2, RED), text(430, 84, "Hand on the back of the belt, palm up", 17, RED, "start", True)]
p += [text(400, 462, ["Nurse: close beside the client,", "slightly behind"], 17, SCRUB, bold=True), text(170, 462, ["Second person: follows", "with the chair"], 17, "#443768", bold=True), text(700, 462, ["Client: looks ahead, stands tall,", "enclosed shoes"], 17, "#3F5C86", bold=True)]
save("cns03/cns03_walking.svg", 960, 500, "Walking with a transfer belt", "Side view of a client walking with a walker. A nurse walks beside and slightly behind, holding the back of the transfer belt with the palm up. A second staff member follows with a wheelchair.", p)
