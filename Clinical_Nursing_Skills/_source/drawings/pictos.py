"""Second versions of drawings Andrew asked to have fixed rather than turned into charts (batch 1 of his review, December 20,
2026: Figures 3.4, 3.7, 3.9, 3.10, 3.12 and 3.13). The layout and the labels of each first version stay; the people become
simple, consistent figures (a round head, rounded shapes for the body and limbs), so that nothing is twisted or detached.
Run: python pictos.py   Files are named cnsNN_<name>_v2.svg.
"""
import math, sys
from svgkit import NAVY, RED, GREEN, GREY, PALE, TINT, text, rect, save

W = 960
GOWN, GOWN_D, SKIN, SKIN_D, HAIR = "#8FB0D8", "#5E82AE", "#E2B48F", "#B98563", "#5A4636"
STAFF, STAFF_D, MATT, MATT_D, FRAME = "#5BA37E", "#2F6B4F", "#E6EAF0", "#A9B4C2", "#7B8794"
TOP, BOTTOM = "#2B78B8", "#D08A2E"

def title(s, y=38): return text(W / 2, y, s, 24, bold=True)
def cap(x1, y1, x2, y2, w, c, edge=None):
    """A rounded limb or body part from (x1, y1) to (x2, y2), w wide."""
    s = f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{edge or c}" stroke-width="{w + 3}" stroke-linecap="round"/>' if edge else ""
    return s + f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def dot(x, y, r, c, edge=None, sw=2): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"' + (f' stroke="{edge}" stroke-width="{sw}"' if edge else "") + "/>"
def poly(pts, c, w, cap_="round"): return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="{cap_}" stroke-linejoin="round"/>'
def head(x, y, r=17, face_left=True):
    hx = x + (r * 0.35 if face_left else -r * 0.35)
    return dot(x, y, r, SKIN, SKIN_D) + f'<path d="M{x - r:.1f},{y:.1f} A{r},{r} 0 0 1 {x + r:.1f},{y:.1f} Q{hx:.1f},{y - r * 0.2:.1f} {x - r:.1f},{y:.1f} Z" fill="{HAIR}"/>'
def pin(x, y, r=8): return dot(x, y, r, RED, "#FFFFFF", 2.5)
def label(x, y, s, anchor="middle", c="#1b2733", size=16, bold=False): return text(x, y, s, size, c, anchor, bold)
def leader(x1, y1, x2, y2, c=RED): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="1.8"/>'

# ---------- 3.4 head-of-bed angles ----------
def bed_side(hx, y, a, knee):
    """A bed seen from the side. hx, y: the hinge at the hips. a: head angle in degrees. knee: knee break in degrees.
    Returns the parts and the points along the mattress surface: head end, hips, knees, feet."""
    r, k = math.radians(a), math.radians(knee)
    B = (hx - 150 * math.cos(r), y - 150 * math.sin(r)); K = (hx + 105 * math.cos(k), y - 105 * math.sin(k)); F = (K[0] + 125 * math.cos(k), K[1] + 125 * math.sin(k))
    p = [f'<line x1="{hx-170}" y1="{y+44}" x2="{hx+250}" y2="{y+44}" stroke="{FRAME}" stroke-width="7" stroke-linecap="round"/>']
    for lx in (hx - 150, hx + 230): p += [f'<line x1="{lx}" y1="{y+44}" x2="{lx}" y2="{y+78}" stroke="{FRAME}" stroke-width="6"/>', dot(lx, y + 84, 8, "#55606d")]
    p.append(f'<line x1="{hx}" y1="{y+12}" x2="{hx}" y2="{y+44}" stroke="{FRAME}" stroke-width="5"/>')
    p.append(poly([B, (hx, y), K, F], MATT_D, 26)); p.append(poly([B, (hx, y), K, F], MATT, 21))
    return p, B, (hx, y), K, F

def lying(B, H, K, F, lift=24):
    """A client resting on a mattress line B-H-K-F (head end, hips, knees, feet), lifted by `lift` from the surface."""
    def off(P, Q, d):  # the normal on the upper side of the segment P->Q
        dx, dy = Q[0] - P[0], Q[1] - P[1]; L = math.hypot(dx, dy); nx, ny = dy / L, -dx / L
        if ny > 0: nx, ny = -nx, -ny
        return nx * d, ny * d
    o1 = off(B, H, lift); o2 = off(H, K, lift); o3 = off(K, F, lift - 4)
    Hb = (H[0] + (o1[0] + o2[0]) / 2, H[1] + (o1[1] + o2[1]) / 2); Kb = (K[0] + (o2[0] + o3[0]) / 2, K[1] + (o2[1] + o3[1]) / 2)
    Sh = (B[0] + o1[0] + (H[0] - B[0]) * 0.22, B[1] + o1[1] + (H[1] - B[1]) * 0.22)
    Fb = (F[0] + o3[0] - (F[0] - K[0]) * 0.08, F[1] + o3[1] - (F[1] - K[1]) * 0.08)
    dx, dy = Sh[0] - Hb[0], Sh[1] - Hb[1]; L = math.hypot(dx, dy); Hd = (Sh[0] + dx / L * 30, Sh[1] + dy / L * 30)
    Hand = (Hb[0] + (Kb[0] - Hb[0]) * 0.32 + o2[0] * 0.2, Hb[1] + (Kb[1] - Hb[1]) * 0.32 - 6)
    Elb = (Sh[0] + (Hb[0] - Sh[0]) * 0.62 + o1[0] * 0.15, Sh[1] + (Hb[1] - Sh[1]) * 0.62 + o1[1] * 0.15)
    return [cap(*Kb, *Fb, 22, GOWN_D, "#3E5F86"), cap(Fb[0], Fb[1], Fb[0] + 2, Fb[1] - 18, 13, SKIN, SKIN_D), cap(*Hb, *Kb, 28, GOWN_D, "#3E5F86"),
            cap(*Hb, *Sh, 40, GOWN, GOWN_D), cap(*Sh, *Elb, 15, GOWN, GOWN_D), cap(*Elb, *Hand, 13, SKIN, SKIN_D), head(*Hd, 18)]

def fowler():
    p = [title("How high is the head of the bed?")]
    rows = [("Supine", "bed flat", 0, 0), ("Semi-Fowler's", "about 30°", 30, 10), ("Fowler's", "about 45°", 45, 10), ("High Fowler's", "upright, up to 90°", 90, 10)]
    for i, (h, s, a, kn) in enumerate(rows):
        ox, oy = 30 + i % 2 * 456, 60 + i // 2 * 300
        p.append(rect(ox, oy, 444, 286, "#FFFFFF", "#C9D3DF"))
        hx, y = ox + 180, oy + 186
        parts, B, H, K, F = bed_side(hx, y, a, kn); p += parts + lying(B, H, K, F)
        if a:
            r = math.radians(a); R = 64
            p += [f'<line x1="{hx}" y1="{y}" x2="{hx-112}" y2="{y}" stroke="{RED}" stroke-width="2" stroke-dasharray="6 5"/>',
                  f'<path d="M{hx-R},{y} A{R},{R} 0 0 1 {hx - R*math.cos(r):.1f},{y - R*math.sin(r):.1f}" fill="none" stroke="{RED}" stroke-width="3"/>',
                  label(hx - R - 8 - (6 if a == 90 else 0), y - 14 - (a // 6), f"{a}°", "end", RED, 17, True)]
        p += [label(ox + 428, oy + 34, h, "end", NAVY, 20, True), label(ox + 428, oy + 56, s, "end", GREY, 16)]
    p.append(label(W / 2, 668, "Bend the knees of the bed a little before you raise the head, so that the client does not slide down.", "middle", NAVY, 17, True))
    save("cns03/cns03_fowler_v2.svg", W, 686, "Head-of-bed angles",
         "Four side views of a client in bed. Supine: the bed is flat. Semi-Fowler's: the head of the bed is at about 30 degrees. Fowler's: about 45 degrees. High Fowler's: upright, up to 90 degrees. In the three raised positions the knee section of the bed is bent a little. Bend the knees of the bed a little before you raise the head, so that the client does not slide down.", p)

# ---------- 3.7 the 30-degree tilt: the hips cut across, seen from the foot of the bed ----------
def hips(cx, base, ang, wedge=False):
    """The hips cut across, resting on the mattress at y=base, turned by ang degrees. Returns the parts and the bone that takes the weight."""
    rx, ry, t = 92, 60, math.radians(ang)
    low = math.sqrt((rx * math.sin(t)) ** 2 + (ry * math.cos(t)) ** 2); cy = base - low
    def rot(x, y): return cx + x * math.cos(t) - y * math.sin(t), cy + x * math.sin(t) + y * math.cos(t)
    bones = {"sacrum": rot(0, ry - 14), "left": rot(-rx + 16, -2), "right": rot(rx - 16, -2)}
    p = []
    if wedge:
        wx = cx - rx * 0.95
        p.append(f'<path d="M{wx - 70:.1f},{base} L{wx + 34:.1f},{base} L{wx - 70:.1f},{base - 96} Z" fill="#9CC4E4" stroke="{NAVY}" stroke-width="2.5" stroke-linejoin="round"/>')
        p.append(label(wx - 52, base - 104, "wedge", "middle", NAVY, 15, True))
    p.append(f'<ellipse cx="{cx}" cy="{cy:.1f}" rx="{rx}" ry="{ry}" transform="rotate({ang} {cx} {cy:.1f})" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="3"/>')
    heavy = max(bones, key=lambda k: bones[k][1])
    for k, (x, y) in bones.items():
        on = abs(y - base) < 22
        p.append(dot(x, y, 11 if on else 9, RED if on else "#FFFFFF", RED if on else NAVY, 3))
    return p, {k: abs(v[1] - base) < 22 for k, v in bones.items()}

def tilt():
    p = [title("Tilt about 30 degrees: off the tailbone, and off the hip bone")]
    cols = [(False, "Flat on the back", 0, False, ["Weight on the tailbone", "(sacrum)"]),
            (True, "Tilted about 30 degrees", 30, True, ["Weight on the buttock,", "held by a pillow or wedge"]),
            (False, "Flat on the side", 90, False, ["Weight on one hip bone", "(trochanter)"])]
    for i, (good, h, ang, wedge, ls) in enumerate(cols):
        x = 30 + i * 306; c = GREEN if good else RED
        p += [rect(x, 62, 288, 336, "#EAF5EF" if good else "#FDF1F0", c), text(x + 144, 98, h, 20, c, bold=True)]
        base = 286
        p.append(rect(x + 18, base, 252, 18, MATT, MATT_D, 4, 2))
        parts, _ = hips(x + 144 + (22 if wedge else 0), base, ang, wedge); p += parts
        if i == 0: p += [label(x + 144, 232, "tailbone", "middle", GREY, 14), label(x + 50, 174, "hip bone", "middle", GREY, 14), label(x + 238, 174, "hip bone", "middle", GREY, 14)]
        p += [text(x + 144, 340 + j * 24, s, 18, c, bold=True) for j, s in enumerate(ls)]
    p += [label(W / 2, 428, "The hips cut across, seen from the foot of the bed. Circles: the tailbone and the two hip bones. Red: the bone that takes the weight.", "middle", GREY, 15.5)]
    save("cns03/cns03_tilt30_v2.svg", W, 446, "The 30-degree tilt",
         "Three cross-sections of the hips, seen from the foot of the bed, each resting on a mattress. Circles mark the tailbone and the two hip bones. Flat on the back: the tailbone touches the mattress and takes the weight. Tilted about 30 degrees, with a wedge behind the back: the fleshy buttock takes the weight, and the tailbone and both hip bones are free. Flat on the side: one hip bone, the trochanter, takes the weight.", p)

# ---------- 3.9 pressure sites ----------
def pressure():
    p = [title("Where the bones press: check these at every turn")]
    # on the back, side view, head to the left
    p += [rect(24, 60, 556, 262, "#FFFFFF", NAVY), text(302, 92, "On the back", 20, NAVY, bold=True)]
    y = 218; p += [rect(50, y + 16, 504, 26, MATT, MATT_D, 8, 2), rect(56, y - 4, 84, 22, "#FFFFFF", MATT_D, 10, 2)]
    p += [cap(126, y - 8, 330, y - 8, 46, GOWN, GOWN_D), cap(330, y - 6, 500, y - 4, 30, GOWN_D, "#3E5F86"), cap(502, y - 6, 512, y - 34, 14, SKIN, SKIN_D),
          cap(160, y + 2, 230, y + 4, 15, GOWN, GOWN_D), cap(230, y + 4, 300, y - 4, 13, SKIN, SKIN_D), head(100, y - 14, 22)]
    pts = [(86, y + 6, "Back of head", 96), (162, y + 12, "Shoulder", 200), (226, y + 12, "Elbow", 290), (318, y + 12, "Sacrum", 380), (500, y + 10, "Heel", 500)]
    for x, yy, s, lx in pts: p += [leader(x, yy, lx, 288), pin(x, yy), label(lx, 306, s, "middle", "#1b2733", 16, True)]
    # on the side, seen from the front, head to the left
    p += [rect(24, 334, 556, 262, "#FFFFFF", NAVY), text(302, 366, "On the side", 20, NAVY, bold=True)]
    y = 494; p += [rect(50, y + 16, 504, 26, MATT, MATT_D, 8, 2), rect(56, y - 10, 92, 28, "#FFFFFF", MATT_D, 12, 2)]
    p += [cap(150, y - 18, 330, y - 18, 56, GOWN, GOWN_D), cap(330, y - 2, 420, y - 6, 30, GOWN_D, "#3E5F86"), cap(420, y - 6, 500, y + 2, 26, GOWN_D, "#3E5F86"),
          cap(330, y - 26, 420, y - 20, 28, "#7397C2", "#3E5F86"), cap(420, y - 20, 496, y - 16, 24, "#7397C2", "#3E5F86"), head(108, y - 28, 24, True)]
    pts = [(102, y + 2, "Ear"), (168, y + 8, "Shoulder"), (330, y + 12, "Hip"), (420, y + 8, "Knee"), (498, y + 14, "Ankle")]
    for x, yy, s in pts: p += [leader(x, yy, x, 562), pin(x, yy), label(x, 582, s, "middle", "#1b2733", 16, True)]
    # sitting, side view, facing right
    p += [rect(592, 60, 344, 536, "#FFFFFF", NAVY), text(764, 92, "Sitting", 20, NAVY, bold=True)]
    fx, fy = 702, 470
    p += [rect(fx - 24, 160, 20, fy - 150, "#C3CCD8", FRAME, 4, 2), rect(fx - 24, fy, 150, 16, "#C3CCD8", FRAME, 4, 2), f'<line x1="{fx-14}" y1="{fy+16}" x2="{fx-14}" y2="560" stroke="{FRAME}" stroke-width="6"/>',
          f'<line x1="{fx+116}" y1="{fy+16}" x2="{fx+116}" y2="560" stroke="{FRAME}" stroke-width="6"/>', f'<line x1="600" y1="562" x2="930" y2="562" stroke="{GREY}" stroke-width="3"/>']
    p += [cap(fx + 40, fy - 22, fx + 160, fy - 22, 34, GOWN_D, "#3E5F86"), cap(fx + 162, fy - 20, fx + 168, 540, 26, GOWN_D, "#3E5F86"), cap(fx + 168, 548, fx + 196, 550, 14, SKIN, SKIN_D),
          cap(fx + 26, fy - 30, fx + 22, 270, 48, GOWN, GOWN_D), cap(fx + 34, 290, fx + 70, 380, 15, GOWN, GOWN_D), cap(fx + 70, 380, fx + 120, 430, 13, SKIN, SKIN_D), head(fx + 26, 230, 24, False)]
    pts = [(fx + 2, 300, ["Shoulder", "blades"], 598, 294, "start", (650, 300)), (fx + 4, 430, ["Sacrum"], 598, 436, "start", (658, 430)),
           (fx + 50, fy - 6, ["Sitting", "bones"], fx + 50, 522, "middle", (fx + 50, 504)), (fx + 176, 556, ["Heels"], fx + 140, 534, "end", (fx + 142, 530))]
    for x, yy, ss, tx, ty, an, (lx, ly) in pts: p += [leader(x, yy, lx, ly), pin(x, yy)] + [label(tx, ty + j * 18, s, an, "#1b2733", 16, True) for j, s in enumerate(ss)]
    save("cns03/cns03_pressure_sites_v2.svg", W, 612, "Common sites of pressure injuries",
         "Three simple figures with red dots where bones press on the surface. On the back, seen from the side: back of the head, shoulder, elbow, sacrum and heel. On the side: ear, shoulder, hip, knee and ankle. Sitting in a chair: shoulder blades, sacrum, sitting bones and heels.", p)

# ---------- 3.10 two slider sheets, seen from the side ----------
def slider():
    p = [title("Two slippery layers do the work")]
    p += [rect(60, 120, 18, 250, "#9C7A5B", "#6E5440", 4, 2), rect(88, 186, 40, 64, "#FFFFFF", MATT_D, 12, 2)]
    y = 236
    p += [rect(84, y + 44, 700, 64, MATT, MATT_D, 10, 2), text(434, y + 82, "Mattress and bed sheet", 17, GREY, bold=True)]
    p += [f'<line x1="150" y1="{y+38}" x2="640" y2="{y+38}" stroke="{BOTTOM}" stroke-width="8" stroke-linecap="round"/>',
          f'<line x1="150" y1="{y+28}" x2="640" y2="{y+28}" stroke="{TOP}" stroke-width="8" stroke-linecap="round"/>']
    p += [cap(176, y + 2, 400, y + 2, 44, GOWN, GOWN_D), cap(400, y + 4, 640, y + 8, 28, GOWN_D, "#3E5F86"), cap(642, y + 6, 650, y - 20, 13, SKIN, SKIN_D),
          cap(206, y - 10, 300, y - 12, 14, GOWN, GOWN_D), cap(300, y - 12, 380, y - 14, 12, SKIN, SKIN_D), head(152, y - 8, 22)]
    p += [f'<line x1="560" y1="120" x2="240" y2="120" stroke="{GREEN}" stroke-width="5" marker-end="url(#a{GREEN[1:]})"/>', text(580, 127, "Slide toward the head. Do not lift.", 18, GREEN, "start", True)]
    p += [text(96, 150, "Pillow against", 15, GREY, "start"), text(96, 168, "the headboard", 15, GREY, "start"), leader(108, 174, 108, 186, GREY)]
    p += [leader(646, y + 28, 700, y - 34, TOP), text(706, y - 46, "Top sheet: you hold this one.", 16, TOP, "start", True), text(706, y - 26, "It moves with the client.", 16, TOP, "start")]
    p += [leader(646, y + 38, 800, y + 64, BOTTOM), text(806, y + 60, "Bottom sheet:", 16, AMB, "start", True), text(806, y + 80, "it stays still.", 16, AMB, "start")]
    p += [rect(250, 380, 460, 46, "#E7F2EC", GREEN), text(480, 410, "The slippery sides of the two sheets face each other.", 17, GREEN, bold=True)]
    save("cns03/cns03_slider_v2.svg", W, 444, "A pair of slider sheets",
         "Side view of a client lying on a bed, with a pillow standing against the headboard. Between the client and the mattress are two slider sheets. The top sheet, which the staff hold, moves with the client. The bottom sheet stays still. The slippery sides face each other. An arrow points toward the head of the bed: slide, do not lift.", p)
AMB = "#8A5A00"

# ---------- 3.12 roll, tuck, roll back, seen from the foot of the bed ----------
def body_x(cx, base, ang):
    """The body cut across at the chest, seen from the foot of the bed, turned by ang degrees, resting on y=base."""
    rx, ry, t = 70, 40, math.radians(ang)
    low = math.sqrt((rx * math.sin(t)) ** 2 + (ry * math.cos(t)) ** 2); cy = base - low
    hx, hy = cx - 0 * math.sin(t), cy
    return [f'<ellipse cx="{cx}" cy="{cy:.1f}" rx="{rx}" ry="{ry}" transform="rotate({ang} {cx} {cy:.1f})" fill="{GOWN}" stroke="{GOWN_D}" stroke-width="3"/>',
            f'<line x1="{cx}" y1="{cy:.1f}" x2="{cx - (ry - 6) * math.sin(t) * -1:.1f}" y2="{cy - (ry - 6) * math.cos(t):.1f}" stroke="{GOWN_D}" stroke-width="2" stroke-dasharray="4 4"/>']
def roll(x, y, r=17):
    """Both sheets rolled up together, seen end-on."""
    return [dot(x, y, r, "#FFFFFF", TOP, 5), dot(x, y, r - 7, "#FFFFFF", BOTTOM, 4), dot(x, y, 3, TOP)]

def place():
    p = [title("Putting the two slider sheets in: roll, tuck, roll back")]
    for i, (h, ls) in enumerate([("Roll and tuck", ["The client rolls away. Tuck", "both sheets, rolled together,", "close to the back."]),
                                 ("Roll back", ["The client rolls back over the", "tucked part. Unroll both", "sheets on the other side."]),
                                 ("Ready to slide", ["Both sheets lie flat, from", "the head to below the hips.", ""])]):
        x = 24 + i * 308
        p += [rect(x, 60, 296, 330, "#FFFFFF", NAVY), dot(x + 32, 92, 16, NAVY), text(x + 32, 98.5, str(i + 1), 18, "#FFFFFF", bold=True), text(x + 160, 99, h, 20, NAVY, bold=True)]
        base = 250; mx = x + 24
        p += [rect(mx, base + 16, 248, 30, MATT, MATT_D, 6, 2)]
        if i == 0:
            p += [f'<line x1="{mx+8}" y1="{base+11}" x2="{mx+124}" y2="{base+11}" stroke="{BOTTOM}" stroke-width="5"/>', f'<line x1="{mx+8}" y1="{base+5}" x2="{mx+124}" y2="{base+5}" stroke="{TOP}" stroke-width="5"/>']
            p += roll(mx + 128, base - 6) + body_x(mx + 186, base, -90) + [label(mx + 128, base - 34, "roll", "middle", NAVY, 14, True)]
            p += [f'<path d="M{mx+140},{base-130} q40,-22 80,0" fill="none" stroke="{GREEN}" stroke-width="4" marker-end="url(#a{GREEN[1:]})"/>']
        elif i == 1:
            p += [f'<line x1="{mx+8}" y1="{base+11}" x2="{mx+240}" y2="{base+11}" stroke="{BOTTOM}" stroke-width="5"/>', f'<line x1="{mx+8}" y1="{base+5}" x2="{mx+240}" y2="{base+5}" stroke="{TOP}" stroke-width="5"/>']
            p += body_x(mx + 78, base, 90)
            p += [f'<path d="M{mx+110},{base-130} q-40,-22 -80,0" fill="none" stroke="{GREEN}" stroke-width="4" marker-end="url(#a{GREEN[1:]})"/>',
                  f'<path d="M{mx+150},{base-4} l60,0" stroke="{NAVY}" stroke-width="2.5" stroke-dasharray="5 4" marker-end="url(#a{NAVY[1:]})"/>', label(mx + 186, base - 14, "unroll", "middle", NAVY, 14, True)]
        else:
            p += [f'<line x1="{mx+8}" y1="{base+11}" x2="{mx+240}" y2="{base+11}" stroke="{BOTTOM}" stroke-width="5"/>', f'<line x1="{mx+8}" y1="{base+5}" x2="{mx+240}" y2="{base+5}" stroke="{TOP}" stroke-width="5"/>']
            p += body_x(mx + 124, base, 0)
        p += [text(x + 148, 326 + j * 22, s, 16, "#1b2733") for j, s in enumerate(ls)]
    p += [f'<line x1="40" y1="420" x2="80" y2="420" stroke="{TOP}" stroke-width="6" stroke-linecap="round"/>', text(90, 426, "Top sheet", 16, TOP, "start", True),
          f'<line x1="200" y1="420" x2="240" y2="420" stroke="{BOTTOM}" stroke-width="6" stroke-linecap="round"/>', text(250, 426, "Bottom sheet", 16, AMB, "start", True),
          text(400, 426, "Slippery sides face each other.", 16, NAVY, "start", True), text(W / 2, 456, "The body is shown cut across at the chest, seen from the foot of the bed.", 15, GREY)]
    save("cns03/cns03_slide_place_v2.svg", W, 474, "Placing a pair of slider sheets",
         "Three steps, each showing the client's body cut across at the chest, seen from the foot of the bed. 1, the client rolls onto one side, away from the sheets, and both sheets, rolled together, are tucked close to the back. 2, the client rolls back the other way, over the tucked roll, and both sheets are unrolled on the other side. 3, the client lies on the back on both flat sheets, which reach from the head to below the hips. The slippery sides face each other.", p)

# ---------- 3.13 logroll, seen from above ----------
def person_top(x, y, ang, n, c=STAFF, cd=STAFF_D):
    """A member of staff seen from above: shoulders and head, facing ang degrees (0 = facing right)."""
    t = math.radians(ang)
    return [f'<ellipse cx="{x}" cy="{y}" rx="22" ry="44" transform="rotate({ang} {x} {y})" fill="{c}" stroke="{cd}" stroke-width="3"/>', dot(x + 6 * math.cos(t), y + 6 * math.sin(t), 19, HAIR, "#3B2D22", 2),
            dot(x - 30 * math.cos(t) + 0, y - 30 * math.sin(t) - 0, 15, NAVY), text(x - 30 * math.cos(t), y - 30 * math.sin(t) + 6, str(n), 17, "#FFFFFF", bold=True)]
def reach(x1, y1, x2, y2):
    mx, my = x1 + (x2 - x1) * 0.55, y1 + (y2 - y1) * 0.55
    return cap(x1, y1, mx, my, 15, STAFF, STAFF_D) + cap(mx, my, x2, y2, 11, SKIN, SKIN_D) + dot(x2, y2, 9, SKIN, SKIN_D)

def logroll():
    p = [title("Logroll: who holds what"), text(36, 70, "Seen from above", 15, GREY, "start")]
    bx, by, bw, bh = 150, 90, 740, 220
    p += [rect(bx, by, bw, bh, MATT, MATT_D, 14, 3), rect(bx + 16, by + 70, 70, 80, "#FFFFFF", MATT_D, 12, 2)]
    cy = by + bh / 2   # the client: head at the left, lying on the back
    p += [cap(bx + 270, cy - 26, bx + 640, cy - 30, 30, GOWN_D, "#3E5F86"), cap(bx + 270, cy + 26, bx + 640, cy + 30, 30, GOWN_D, "#3E5F86"),
          cap(bx + 120, cy, bx + 290, cy, 108, GOWN, GOWN_D), cap(bx + 128, cy - 66, bx + 250, cy - 70, 22, GOWN, GOWN_D), cap(bx + 128, cy + 66, bx + 250, cy + 70, 22, GOWN, GOWN_D),
          dot(bx + 66, cy, 30, SKIN, SKIN_D), rect(bx + 88, cy - 26, 16, 52, "#FFFFFF", GREY, 4, 2)]
    far = cy - 46   # the far side is the top of the picture
    marks = [(bx + 66, cy - 30, 1), (bx + 66, cy + 30, 1), (bx + 150, far - 18, 2), (bx + 285, far - 4, 2), (bx + 250, far - 6, 3), (bx + 440, far + 8, 3)]
    p += person_top(bx - 52, cy, 0, 1)
    p += [reach(bx - 40, cy - 30, bx + 58, cy - 34), reach(bx - 40, cy + 30, bx + 58, cy + 34)]
    p += person_top(bx + 200, by + bh + 52, -90, 2) + person_top(bx + 360, by + bh + 52, -90, 3)
    p += [reach(bx + 184, by + bh + 30, bx + 150, far - 18), reach(bx + 216, by + bh + 30, bx + 285, far - 4),
          reach(bx + 344, by + bh + 30, bx + 250, far - 6), reach(bx + 376, by + bh + 30, bx + 440, far + 8)]
    p += [f'<path d="M{bx+690},{by+30} q36,70 0,150" fill="none" stroke="{GREEN}" stroke-width="5" marker-end="url(#a{GREEN[1:]})"/>', text(W - 30, by + bh + 34, "The client rolls toward 2 and 3", 16, GREEN, "end", True)]
    rows = [("1. Leader, at the head", ["Holds the head and neck in line.", "Gives every command."], RED, TINT), ("2. At the chest", ["Far shoulder and far hip."], NAVY, PALE),
            ("3. At the hips", ["Far waist and far knee.", "Arms cross with person 2."], NAVY, PALE)]
    for i, (h, ls, c, f) in enumerate(rows):
        x = 30 + i * 306; p += [rect(x, 420, 288, 96, f, c), text(x + 144, 448, h, 18, c, bold=True)] + [text(x + 144, 474 + j * 22, s, 16, "#1b2733") for j, s in enumerate(ls)]
    p.append(text(W / 2, 546, "Add a fourth person for the legs, for lines, or to check the skin and change the sheet.", 17, NAVY, bold=True))
    save("cns03/cns03_logroll_v2.svg", W, 564, "Team positions for a logroll",
         "A bed seen from above. A client lies on the back with a collar on. Person 1, the leader, stands at the head and holds the head and neck in line with both hands. Persons 2 and 3 stand on the near side and reach across: person 2 to the far shoulder and the far hip, person 3 to the far waist and the far knee, so that their arms cross. The client rolls toward persons 2 and 3. A fourth person can help with the legs, the lines or the skin check.", p)

if __name__ == "__main__":
    F = dict(fowler=fowler, tilt=tilt, pressure=pressure, slider=slider, place=place, logroll=logroll)
    for k in (sys.argv[1:] or F): F[k]()
