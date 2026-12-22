"""Original drawings that took the place of other people's pictures in December 2026 (Ch 2, 3, 5, 6, 10, 16, 19):
python drawings\\people.py

blob() draws a body from thick rounded strokes with one outline around all of them."""
import math
from svgkit import *
SKINS = {"light": ("#F0CBA8", "#9C6A48"), "mid": ("#C98F66", "#7A4A2C"), "dark": ("#8D5A3B", "#4F2E1B")}
TOP, TOP_D, SCRUB, SCRUB_D, PANTS, HAIR = "#7F9CC4", "#3F5C86", "#3F8F6B", "#1F5540", "#4A5F7C", "#33241B"
SHEET, STEEL, WOOD = "#F4F1EA", "#8A949E", "#9A6B3C"

def smooth(pts, closed=False):
    """A curve through every point (Catmull-Rom as Bezier)."""
    n = len(pts); P = lambda i: pts[i % n] if closed else pts[max(0, min(n - 1, i))]
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for i in range(n if closed else n - 1):
        a, b, c, e = P(i - 1), P(i), P(i + 1), P(i + 2)
        d += f" C{b[0]+(c[0]-a[0])/6:.1f},{b[1]+(c[1]-a[1])/6:.1f} {c[0]-(e[0]-b[0])/6:.1f},{c[1]-(e[1]-b[1])/6:.1f} {c[0]:.1f},{c[1]:.1f}"
    return d + (" Z" if closed else "")
def pathd(d, fill="none", stroke=NAVY, sw=3, extra=""): return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"{extra}/>'
def curve(pts, c=NAVY, sw=3, extra=""): return pathd(smooth(pts), "none", c, sw, extra)
def shape(pts, fill, stroke=NAVY, sw=3): return pathd(smooth(pts, True), fill, stroke, sw)
def line(x1, y1, x2, y2, c=NAVY, sw=2, dash=""): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
def circ(x, y, r, fill, stroke="none", sw=0, extra=""): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{extra}/>'
def ell(x, y, rx, ry, fill, stroke="none", sw=0, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def blob(parts, fill, edge, o=2.5):
    """parts: [(points, width)]; every stroke is outlined first, then filled, so joints have no lines."""
    return "".join(curve(p, edge, w + 2 * o) for p, w in parts) + "".join(curve(p, fill, w) for p, w in parts)
def group(tr, s): return f'<g transform="{tr}">' + (s if isinstance(s, str) else "".join(s)) + "</g>"
def clip(i, x, y, w, h, s):
    """Cuts a picture off at the edge of its panel."""
    return f'<clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{i})">' + (s if isinstance(s, str) else "".join(s)) + "</g>"
def title(s, x=480): return text(x, 36, s, 24, bold=True)
def spot(x, y, r=11): return circ(x, y, r + 3, "#FFFFFF") + circ(x, y, r, RED)
def label(x, y, s, px, py, anchor="start", c=NAVY, size=18):
    """A label with a thin line to a point."""
    n = len(s) if isinstance(s, list) else 1; w = max(len(t) for t in (s if isinstance(s, list) else [s])) * size * .5
    sx = x - 6 if anchor == "start" else x + 6 if anchor == "end" else x
    return line(sx, y - 6 + (n - 1) * 11, px, py, c, 2) + text(x, y, s, size, c, anchor, True)

# ---------------------------------------------------------------- 2.5 hand rub
def hand(skin, thumb=-1, fingers=(52, 63, 58, 44), thumbpts=None, nails=False, wrist=100):
    f, e = SKINS[skin]
    P = [([(x, 12), (x * 1.06, -l + 8)], 17) for x, l in zip((-28, -9.5, 9.5, 28), fingers)]
    P += [([(-13, 34), (-13, 62)], 42), ([(13, 34), (13, 62)], 42), ([(0, 60), (0, wrist)], 46)]
    P += [(thumbpts or [(thumb * 20, 66), (thumb * 42, 44), (thumb * 56, 8)], 19)]
    s = blob(P, f, e)
    s += "".join(line(x, 8, x * 1.03, -22, e, 2) for x in (-19, 0, 19))
    if nails: s += "".join(ell(x * 1.06, -l + 7, 4.6, 6, "#FFFFFF", e, 1.2) for x, l in zip((-28, -9.5, 9.5, 28), fingers))
    return s

def rubsteps():
    p = [title("Cover the whole hand, and rub until dry")]
    heads = ["1. Palm to palm", "2. Fingertips, in the other palm", "3. Each thumb, base to tip", "4. Back of each hand", "5. Between the fingers", "6. Keep rubbing until dry"]
    for i, h in enumerate(heads):
        x, y = 20 + (i % 3) * 310, 58 + (i // 3) * 300
        p += [rect(x, y, 300, 286, "#FFFFFF" if i < 5 else "#EAF3EE", NAVY if i < 5 else GREEN), text(x + 150, y + 28, h, 17, NAVY if i < 5 else GREEN, bold=True)]
    c = lambda i, x, y: (20 + (i % 3) * 310 + x, 58 + (i // 3) * 300 + y)
    f, e = SKINS["dark"]
    def inside(i, parts): return clip(f"p{i}", 22 + (i % 3) * 310, 96 + (i // 3) * 300, 296, 246, parts)
    # 1: two flat hands, one behind the other
    x, y = c(0, 140, 152)
    p += [inside(0, [group(f"translate({x+20} {y-8}) rotate(8) scale(1.1)", hand("dark", 1, wrist=150)), group(f"translate({x-14} {y}) rotate(-4) scale(1.1)", hand("dark", -1, nails=True, wrist=150))]), arrow(x + 118, y + 30, x + 118, y - 50, RED, 4), arrow(x + 118, y - 10, x + 118, y + 70, RED, 4)]
    # 2: open palm below, bent fingertips of the other hand in it
    x, y = c(1, 150, 212)
    top = blob([([(a, -96), (a * .96, -50), (a * .5, -8)], 17) for a in (-28, -9.5, 9.5, 28)] + [([(-13, -108), (-13, -130)], 42), ([(13, -108), (13, -130)], 42), ([(0, -130), (0, -200)], 46), ([(30, -116), (52, -92), (56, -62)], 18)], f, e) + "".join(line(a, -84, a * .9, -44, e, 2) for a in (-19, 0, 19))
    p += [inside(1, [group(f"translate({x+6} {y}) rotate(90) scale(1.16)", hand("dark", -1, wrist=190)), group(f"translate({x-38} {y-6})", top)]), pathd(f"M{x+62},{y-50} A40,22 0 1 1 {x+50},{y+34}", "none", RED, 4, f' marker-end="url(#a{RED[1:]})"')]
    # 3: thumb held in the other fist
    x, y = c(2, 150, 178)
    fist = blob([([(-190, 66), (-70, 34), (-24, 18)], 52)] + [([(-26, b), (25, b - 4)], 18) for b in (-16, 2, 20, 38)], f, e) + "".join(line(-18, b, 26, b - 3, e, 2) for b in (-7, 11, 29))
    p += [inside(2, [group(f"translate({x+36} {y+10}) rotate(14) scale(1.1)", hand("dark", -1, thumbpts=[(-20, 62), (-48, 34), (-58, -30)], wrist=150)), group(f"translate({x-50} {y+2}) rotate(-10)", fist)]), pathd(f"M{x-92},{y-58} A42,18 0 0 1 {x-6},{y-62}", "none", RED, 4, f' marker-end="url(#a{RED[1:]})"')]
    # 4: one palm over the back of the other
    x, y = c(3, 156, 160)
    p += [inside(3, [group(f"translate({x-6} {y}) rotate(6) scale(1.1)", hand("dark", 1, nails=True, wrist=170)), group(f"translate({x+16} {y+40}) rotate(-66) scale(1.06)", hand("dark", -1, nails=True, wrist=190))]), arrow(x - 118, y + 6, x - 118, y + 80, RED, 4), arrow(x - 118, y + 50, x - 118, y - 30, RED, 4)]
    # 5: fingers laced together
    x, y = c(4, 150, 148); laced = []
    for side in (1, -1):
        P = [([(side * 84, -44 + 33 * j + (16 if side < 0 else 0)), (-side * 40, -44 + 33 * j + (16 if side < 0 else 0))], 15) for j in range(4)]
        P += [([(side * 86, -32), (side * 86, 58)], 46), ([(side * 100, 14), (side * 190, 30)], 50), ([(side * 84, 60), (side * 56, 84)], 18)]
        laced.append(group(f"translate({x} {y-2})", blob(P, f, e)))
    p += [inside(4, laced), arrow(x - 30, y + 112, x + 56, y + 112, RED, 4), arrow(x + 20, y + 112, x - 58, y + 112, RED, 4)]
    # 6: time
    x, y = c(5, 150, 138)
    p += [circ(x, y, 62, "#FFFFFF", GREEN, 6), text(x, y + 4, "15", 46, GREEN, bold=True), text(x, y + 30, "seconds", 17, GREEN, bold=True), text(x, y + 90, ["or more. The real end point", "is dry hands."], 18, NAVY)]
    p += [text(480, 682, "Do steps 2 to 5 for both hands.", 18, NAVY, bold=True)]
    save("cns02/cns02_rub_movements.svg", 960, 700, "Hand rub: the movements", "Six panels. 1, the palms are rubbed together. 2, the fingertips and nails of one hand are rubbed in the palm of the other. 3, each thumb is rubbed in the other fist, from base to tip. 4, one palm rubs the back of the other hand. 5, the fingers are laced together and rubbed back and forth. 6, keep rubbing until the hands are dry, which takes at least 15 seconds. Do steps 2 to 5 on both hands.", p)

# ---------------------------------------------------------------- 3.9 pressure sites
def pressure():
    p = [title("Where the bones press: check these at every turn")]
    P = lambda x, y, w, h, s: rect(x, y, w, h, "#FFFFFF") + text(x + w / 2, y + 28, s, 19, bold=True)
    f, e = SKINS["mid"]
    # on the back
    p += [P(20, 56, 600, 278, "On the back")]
    p += [rect(44, 236, 552, 40, "#D5DCE4", STEEL, 8), rect(52, 212, 92, 26, SHEET, STEEL, 12)]
    p += [blob([([(400, 208), (470, 206), (548, 216)], 34), ([(552, 214), (560, 178)], 18)], f, e), blob([([(192, 198), (270, 202), (330, 206)], 62), ([(330, 208), (410, 208)], 48)], TOP, TOP_D), blob([([(160, 192), (178, 194)], 26)], f, e), circ(116, 186, 30, f, e, 2.5), pathd("M106,158 A30,30 0 0 0 104,214 Q94,186 106,158 Z", HAIR, HAIR, 1), blob([([(206, 190), (262, 214), (318, 200)], 19)], f, e)]
    for x, y, s, lx, ly in ((104, 214, "Back of head", 92, 312), (206, 230, "Shoulder", 200, 312), (262, 226, "Elbow", 284, 312), (346, 232, "Sacrum", 376, 312), (549, 233, "Heel", 540, 312)):
        p += [line(x, y, lx, ly - 18, RED, 2), spot(x, y), text(lx, ly, s, 18, NAVY, bold=True)]
    # on the side, seen from the front
    p += [P(20, 348, 600, 286, "On the side")]
    p += [rect(44, 540, 552, 40, "#D5DCE4", STEEL, 8), rect(50, 500, 112, 42, SHEET, STEEL, 12)]
    p += [blob([([(392, 478), (470, 474), (552, 486)], 32)], "#B57C55", e), blob([([(392, 512), (470, 516), (552, 520)], 34), ([(552, 518), (572, 500)], 18)], f, e), blob([([(206, 494), (280, 500), (352, 496)], 84), ([(352, 496), (404, 496)], 74)], TOP, TOP_D), blob([([(166, 488), (186, 490)], 28)], f, e), ell(128, 476, 36, 30, f, e, 2.5), pathd("M98,462 Q92,476 98,492 Q106,476 104,458 Z", HAIR, HAIR, 1)]
    p += [circ(134, 466, 3, HAIR), circ(134, 486, 3, HAIR), curve([(148, 470), (152, 476), (148, 483)], e, 2.5), blob([([(206, 470), (262, 500), (214, 520)], 18)], f, e)]
    for x, y, s, lx, ly in ((122, 504, "Ear", 96, 614), (206, 536, "Shoulder", 200, 614), (372, 534, "Hip", 372, 614), (470, 532, "Knee", 460, 614), (550, 537, "Ankle", 552, 614)):
        p += [line(x, y, lx, ly - 18, RED, 2), spot(x, y), text(lx, ly, s, 18, NAVY, bold=True)]
    # sitting
    p += [P(636, 56, 304, 578, "Sitting")]
    p += [rect(676, 210, 18, 290, "#B7C2CE", STEEL, 5), rect(676, 420, 176, 18, "#B7C2CE", STEEL, 5), rect(682, 438, 12, 152, STEEL, STEEL, 3), rect(832, 438, 12, 152, STEEL, STEEL, 3), line(650, 591, 926, 591, STEEL, 3)]
    p += [blob([([(840, 404), (850, 480), (846, 562)], 34), ([(846, 572), (884, 576)], 20)], f, e), blob([([(738, 392), (840, 396)], 46)], PANTS, "#26364C"), blob([([(738, 258), (732, 320), (732, 388)], 66)], TOP, TOP_D), blob([([(744, 216), (742, 230)], 26)], f, e), circ(752, 178, 32, f, e, 2.5), pathd("M732,154 A32,32 0 0 1 776,158 Q746,160 734,204 Q712,180 732,154 Z", HAIR, HAIR, 1), blob([([(742, 262), (748, 330), (808, 362)], 20)], f, e)]
    for x, y, s, lx, ly in ((704, 276, ["Shoulder", "blades"], 872, 252), (704, 396, "Sacrum", 872, 332)):
        p += [line(x, y, lx - 34 if s != "Heels" else lx - 18, ly - 6 + (6 if isinstance(s, list) else 0), RED, 2), spot(x, y)]
    p += [text(880, 252, ["Shoulder", "blades"], 18, NAVY, bold=True), text(880, 332, "Sacrum", 18, NAVY, bold=True), line(738, 418, 752, 474, RED, 2), spot(738, 418), text(764, 494, ["Sitting", "bones"], 18, NAVY, bold=True), line(828, 580, 796, 566, RED, 2), spot(828, 580), text(768, 572, "Heels", 18, NAVY, bold=True)]
    save("cns03/cns03_pressure_sites.svg", 960, 650, "Common sites of pressure injury in three positions", "Three drawings of a person, with red dots where bones press on the surface. On the back: back of the head, shoulder, elbow, sacrum and heel. On the side: ear, shoulder, hip, knee and ankle. Sitting in a chair: shoulder blades, sacrum, sitting bones and heels.", p)

# ---------------------------------------------------------------- 5.4 pulse sites
def pulses():
    f, e = SKINS["light"]; p = [title("Where you can feel a pulse")]
    X = 480
    body = [([(X, 150), (X, 172)], 34)]
    for s in (-1, 1):
        body += [([(X + s * 52, 200), (X + s * 84, 300), (X + s * 108, 396)], 30), ([(X + s * 108, 396), (X + s * 118, 426)], 24), ([(X + s * 118, 420), (X + s * 124, 446)], 22), ([(X + s * 120, 418), (X + s * 138, 438)], 10),
                 ([(X + s * 32, 420), (X + s * 36, 530), (X + s * 36, 560)], 50), ([(X + s * 36, 560), (X + s * 37, 620), (X + s * 35, 700)], 38), ([(X + s * 35, 700), (X + s * 44, 728)], 26)]
    body += [([(X - 40, 206), (X + 40, 206)], 46), ([(X, 220), (X, 400)], 104), ([(X - 22, 400), (X + 22, 400)], 72)]
    p.append(blob(body, f, e))
    p += [pathd(f"M{X-52},372 Q{X},384 {X+52},372 L{X+60},470 Q{X+34},478 {X+8},470 L{X},438 L{X-8},470 Q{X-34},478 {X-60},470 Z", TOP, TOP_D, 2.5)]
    p += [ell(X, 106, 36, 46, f, e, 2.5), pathd(f"M{X-37},104 Q{X-44},52 {X},54 Q{X+44},52 {X+37},104 Q{X+26},76 {X},78 Q{X-26},76 {X-37},104 Z", HAIR, HAIR, 1), circ(X - 13, 106, 3, HAIR), circ(X + 13, 106, 3, HAIR), curve([(X - 9, 130), (X, 133), (X + 9, 130)], e, 2.5), curve([(X - 3, 112), (X - 4, 120), (X + 2, 121)], e, 2)]
    p += [curve([(X - 44, 190), (X - 20, 194), (X - 8, 200)], e, 2), curve([(X + 44, 190), (X + 20, 194), (X + 8, 200)], e, 2)]
    S = [((X - 31, 94), "Temporal", "in front of the ear", "L", 92), ((X - 15, 160), "Carotid", "beside the windpipe, one side only", "L", 170), ((X - 78, 302), "Brachial", "inner side of the elbow", "L", 290), ((X - 119, 402), "Radial", "thumb side of the wrist", "L", 400), ((X - 35, 566), "Popliteal", "behind the knee", "L", 560),
         ((X + 28, 300), "Apical", "over the heart, with a stethoscope", "R", 250), ((X + 26, 410), "Femoral", "in the groin crease", "R", 400), ((X + 24, 690), "Posterior tibial", "behind the inner ankle bone", "R", 620), ((X + 42, 724), "Dorsalis pedis", "top of the foot", "R", 716)]
    for (x, y), a, b, side, ly in S:
        lx = 250 if side == "L" else 710; an = "end" if side == "L" else "start"
        p += [line(lx + (8 if side == "L" else -8), ly - 2, x, y, RED, 2)]
        p += [circ(x, y, 9, "#FFFFFF" if a == "Popliteal" else RED, RED if a == "Popliteal" else "#FFFFFF", 3, ' stroke-dasharray="4 3"' if a == "Popliteal" else ""), text(lx, ly, a, 20, NAVY, an, True), text(lx, ly + 22, b, 16, GREY, an)]
    p += [text(28, 716, ["Dashed circle: the pulse is", "at the back of the body."], 16, GREY, "start")]
    save("cns05/cns05_pulse_points.svg", 960, 764, "Pulse sites on the body", "Front view of a person with nine pulse sites marked. Temporal, in front of the ear. Carotid, beside the windpipe, one side only. Apical, over the heart on the client's left side, heard with a stethoscope. Brachial, inner side of the elbow. Radial, thumb side of the wrist. Femoral, in the groin crease. Popliteal, behind the knee. Posterior tibial, behind the inner ankle bone. Dorsalis pedis, top of the foot.", p)

# ---------------------------------------------------------------- 3.11 and 3.12 slider sheets
def client_above(x, y, skin, cross=True):
    """A client on the back, seen from above, head to the left. x is the crown of the head."""
    f, e = SKINS[skin]
    o = blob([([(x + 420, y - 22), (x + 560, y - 22)], 34), ([(x + 420, y + 22), (x + 560, y + 22)], 34), ([(x + 560, y - 22), (x + 588, y - 24)], 24), ([(x + 560, y + 22), (x + 588, y + 24)], 24)], f, e)
    o += blob([([(x + 110, y - 34), (x + 110, y + 34)], 56), ([(x + 130, y), (x + 400, y)], 96), ([(x + 380, y - 24), (x + 470, y - 24)], 44), ([(x + 380, y + 24), (x + 470, y + 24)], 44)], TOP, TOP_D)
    o += blob([([(x + 70, y), (x + 92, y)], 30)], f, e) + ell(x + 36, y, 40, 34, f, e, 2.5) + pathd(f"M{x+34},{y-34} A40,34 0 0 0 {x+34},{y+34} Q{x+10},{y} {x+34},{y-34} Z", HAIR, HAIR, 1)
    o += "".join(circ(x + 48, y + k * 12, 3, HAIR) for k in (-1, 1)) + curve([(x + 62, y - 8), (x + 65, y), (x + 62, y + 8)], e, 2.5)
    o += blob([([(x + 112, y - 52), (x + 176, y - 48), (x + 176, y + 14)], 20)], f, e) + blob([([(x + 112, y + 52), (x + 192, y + 46), (x + 196, y - 14)], 20)], f, e)
    return o
def staff_above(x, y, up, hands, skin):
    """A caregiver seen from above: up = -1 stands below the bed and faces up."""
    f, e = SKINS[skin]; o = ""
    o += blob([([(x - 44, y), (x + 44, y)], 46)], SCRUB, SCRUB_D)
    for s, (hx, hy) in zip((-1, 1), hands):
        o += blob([([(x + s * 46, y + up * 6), ((x + s * 46) * .45 + hx * .55 + s * 8, y + up * 46), (hx, hy)], 19)], f, e) + blob([([(x + s * 44, y), (x + s * 48, y + up * 26)], 27)], SCRUB, SCRUB_D)
    return o + circ(x, y + up * 4, 27, HAIR, HAIR, 1)

def slide_up():
    p = [title("Up the bed: hold the top slider sheet, and slide")]
    p += [rect(40, 150, 14, 250, WOOD, WOOD, 4), rect(60, 160, 860, 230, SHEET, STEEL, 14), rect(64, 190, 30, 170, "#FFFFFF", STEEL, 10)]
    p += [rect(232, 176, 420, 198, "#F3C892", "#A86414", 6), rect(212, 188, 420, 174, "#BFDCEE", "#2C6E9B", 6)]
    p += [client_above(180, 275, "light")]
    p += [staff_above(410, 468, -1, ((300, 366), (520, 366)), "dark"), staff_above(410, 82, 1, ((300, 184), (520, 184)), "mid")]
    p += [arrow(900, 275, 812, 275, GREEN, 7), text(860, 254, "Slide", 19, GREEN, bold=True), text(860, 310, "Do not lift", 17, GREEN, bold=True)]
    p += [label(690, 108, ["Top sheet: hold it near the", "shoulder and the hip"], 528, 182, c="#1F5F8B"), label(690, 440, ["Bottom sheet: it stays still"], 644, 368, c="#8A4F0B"), line(80, 136, 80, 188, NAVY, 2) + text(70, 108, ["Pillow against", "the headboard"], 18, NAVY, "start", True)]
    p += [text(480, 530, "One person on each side, feet apart and knees bent. Seen from above.", 18, NAVY)]
    save("cns03/cns03_slide_up.svg", 960, 550, "Moving a client up in bed with slider sheets", "A bed seen from above. A client lies on the back with arms crossed, on two slider sheets. One caregiver stands on each side, level with the client's chest, and holds the top sheet near the shoulder and the hip. The bottom sheet stays still. A pillow stands against the headboard. An arrow shows the client sliding toward the head of the bed. Slide, do not lift.", p)

def staff_side(x, g, face, hands, skin, k=1.0, bend=14):
    """A caregiver seen from the side, knees bent. g is the floor; hands are (x, y) points."""
    f, e = SKINS[skin]; h = lambda a, b: (x + face * a * k, g - b * k)
    o = blob([([h(-14, 168), h(-14 + bend * 1.6, 92), h(-26, 14)], 32 * k), ([h(-4, 168), h(16 + bend * 1.6, 92), h(22, 14)], 32 * k)], SCRUB_D, "#12382A")
    o += blob([([h(-30, 7), h(-12, 6)], 16 * k), ([h(18, 7), h(38, 6)], 16 * k)], "#333333", "#333333", 0)
    o += blob([([h(-9, 172), h(2, 236), h(16, 282)], 54 * k)], SCRUB, SCRUB_D) + blob([([h(21, 302), h(26, 318)], 20 * k)], f, e)
    cx, cy = h(34, 342); r = 27 * k
    o += circ(cx, cy, r, f, e, 2.5) + pathd(f"M{cx+face*r*.45:.1f},{cy-r*.9:.1f} A{r:.1f},{r:.1f} 0 0 {0 if face > 0 else 1} {cx-face*r*.62:.1f},{cy+r*.78:.1f} Q{cx-face*r*.3:.1f},{cy-r*.2:.1f} {cx+face*r*.45:.1f},{cy-r*.9:.1f} Z", HAIR, HAIR, 1)
    sh = h(18, 284)
    for hx, hy in hands:
        el = (sh[0] * .5 + hx * .5 - face * 4 * k, max(sh[1], hy) * .55 + min(sh[1], hy) * .45 + 18 * k)
        mid = ((sh[0] + el[0]) / 2, (sh[1] + el[1]) / 2)
        o += blob([([sh, el, (hx, hy)], 18 * k)], f, e) + blob([([sh, mid], 25 * k)], SCRUB, SCRUB_D)
    return o

def slide_place():
    p = [title("Putting the two slider sheets in: roll, tuck, roll back")]
    heads = ["1. Roll and tuck", "2. Roll back", "3. Ready to slide"]; f, e = SKINS["mid"]
    blue, gold = "#2C7FB8", "#D98A2B"
    for i, h in enumerate(heads):
        x = 20 + i * 310; m = x + 150
        p += [rect(x, 56, 300, 300, "#FFFFFF"), text(m, 86, h, 19, bold=True), rect(x + 24, 280, 252, 46, SHEET, "#B9B09C", 8)]
        roll = {0: -62, 1: 38, 2: 0}[i]; cx = {0: m + 40, 1: m - 12, 2: m}[i]; cy = {0: 208, 1: 218, 2: 232}[i]
        if i == 0: p += [curve([(m - 104, 276), (m - 24, 276)], gold, 6), curve([(m - 104, 267), (m - 24, 267)], blue, 6), circ(m - 18, 262, 15, "#FFFFFF", gold, 5), circ(m - 18, 262, 8, "#FFFFFF", blue, 4)]
        if i == 1: p += [curve([(m - 104, 276), (m + 40, 276)], gold, 6), curve([(m - 104, 267), (m + 40, 267)], blue, 6), curve([(m + 40, 276), (m + 106, 270)], gold, 6), curve([(m + 40, 267), (m + 106, 261)], blue, 6)]
        if i == 2: p += [curve([(m - 112, 276), (m + 112, 276)], gold, 6), curve([(m - 112, 267), (m + 112, 267)], blue, 6)]
        body = ell(0, 0, 78, 38, TOP, TOP_D, 2.5) + circ(0, -14, 27, f, e, 2.5) + pathd("M-25,-22 A27,27 0 0 1 25,-22 Q0,-32 -25,-22 Z", HAIR, HAIR, 1) + circ(-9, -12, 2.6, HAIR) + circ(9, -12, 2.6, HAIR) + curve([(-7, 1), (0, 3), (7, 1)], e, 2.2)
        p.append(group(f"translate({cx} {cy - (6 if i < 2 else 0)}) rotate({-roll})", body))
    p += [pathd("M130,150 A90,70 0 0 1 250,156", "none", GREEN, 5, f' marker-end="url(#a{GREEN[1:]})"'), pathd("M556,150 A90,70 0 0 0 436,156", "none", GREEN, 5, f' marker-end="url(#a{GREEN[1:]})"'), arrow(566, 226, 600, 240, GREEN, 5), text(592, 212, "Pull", 17, GREEN, bold=True), text(592, 196, "", 17)]
    p += [text(170, 384, ["Client rolls away from the sheets.", "Tuck both close to the back."], 17), text(480, 384, ["Client rolls over the tucked part.", "Unroll both sheets on the other side."], 17), text(790, 384, ["Both sheets lie flat, from the", "head to below the hips."], 17)]
    p += [line(250, 452, 290, 452, blue, 7), text(300, 458, "Top sheet", 17, "#1F5F8B", "start", True), line(420, 452, 460, 452, gold, 7), text(470, 458, "Bottom sheet", 17, "#8A4F0B", "start", True), text(600, 458, "Slippery sides face each other.", 17, NAVY, "start", True), text(480, 490, "Seen from the foot of the bed.", 16, GREY)]
    save("cns03/cns03_slide_place.svg", 960, 506, "Placing a pair of slider sheets under a client", "Three pictures of a client on a bed, seen from the foot of the bed. 1, the client rolls away, and both sheets are tucked close to the back. 2, the client rolls back over the tucked part, and both sheets are unrolled on the other side. 3, the client lies on the back on both flat sheets, which reach from the head to below the hips. The slippery sides face each other.", p)

# ---------------------------------------------------------------- 19.19 and 19.20 choking
def back_blows():
    p = [title("Back blows: lean well forward, then strike between the shoulder blades")]; f, e = SKINS["light"]; f2, e2 = SKINS["dark"]
    p += [line(120, 560, 700, 560, STEEL, 4)]
    # rescuer, far arm across the chest first
    R = lambda a, b: (a, b)
    p += [blob([([(560, 350), (566, 450), (560, 540)], 40), ([(592, 350), (610, 450), (622, 540)], 40)], SCRUB_D, "#12382A"), blob([([(548, 551), (528, 551)], 19), ([(612, 551), (590, 551)], 19)], "#333333", "#333333", 0)]
    # client
    p += [blob([([(452, 340), (430, 440), (448, 540)], 40), ([(470, 340), (474, 440), (488, 540)], 40)], PANTS, "#26364C"), blob([([(434, 551), (414, 551)], 19), ([(476, 551), (456, 551)], 19)], "#333333", "#333333", 0)]
    p += [blob([([(570, 190), (470, 300), (372, 322)], 24)], f2, e2)]
    p += [blob([([(462, 336), (420, 280), (340, 246)], 78)], TOP, TOP_D), blob([([(304, 236), (284, 236)], 28)], f, e)]
    p += [ell(250, 246, 37, 34, f, e, 2.5), pathd("M276,220 A37,34 0 0 0 216,234 Q240,236 250,262 Q278,258 284,236 Z", HAIR, HAIR, 1), circ(228, 258, 3, HAIR), ell(222, 273, 5, 6, "#7A2D22")]
    p += [blob([([(336, 268), (330, 340), (322, 404)], 22)], f, e), blob([([(338, 262), (333, 322)], 30)], TOP, TOP_D)]
    p += [blob([([(404, 324), (376, 320)], 24)], f2, e2)]
    p += [blob([([(574, 340), (586, 260), (580, 186)], 74)], SCRUB, SCRUB_D), blob([([(578, 146), (576, 130)], 28)], f2, e2), circ(566, 94, 37, f2, e2, 2.5), pathd("M544,64 A37,37 0 0 1 590,122 Q586,86 544,64 Z", HAIR, HAIR, 1), circ(544, 94, 3, HAIR), curve([(538, 112), (548, 114)], e2, 2.5)]
    p += [blob([([(580, 180), (500, 128), (424, 190)], 25), ([(424, 190), (400, 212)], 27), ([(404, 208), (388, 200)], 19)], f2, e2), blob([([(582, 182), (520, 140)], 33)], SCRUB, SCRUB_D)]
    p += [arrow(330, 130, 376, 190, RED, 7), circ(396, 238, 0, RED)]
    p += [text(316, 116, ["5 hard blows"], 20, RED, bold=True)]
    p += [label(690, 170, ["Heel of the hand,", "between the", "shoulder blades"], 416, 212, c=RED), label(690, 330, ["Other arm across the", "chest, to hold the", "person up"], 396, 330), text(150, 200, ["Lean well", "forward"], 18, NAVY, bold=True)]
    p += [arrow(222, 292, 206, 352, GREEN, 4), text(160, 396, ["The object", "falls out"], 18, GREEN, bold=True)]
    save("cns19/cns19_back_blows.svg", 960, 584, "Back blows for a choking adult", "Side view of two adults. The person who is choking leans well forward at the waist, with the head low. The rescuer stands at the side and a little behind, with one arm across the person's chest to hold them up. The heel of the rescuer's other hand strikes between the shoulder blades. Give 5 hard blows. The object falls out and not back down.", p)

def thrusts():
    p = [title("Abdominal thrusts: fist just above the navel, in and up")]; f, e = SKINS["light"]; f2, e2 = SKINS["dark"]
    for x, w, h in ((20, 300, "Adult: stand behind"), (330, 300, "Child: kneel behind"), (640, 300, "Where the fist goes")): p += [rect(x, 56, w, 470, "#FFFFFF"), text(x + w / 2, 86, h, 19, bold=True)]
    head, p = p, []
    p += [line(36, 506, 304, 506, STEEL, 3), line(346, 506, 614, 506, STEEL, 3)]
    def behind(ox, oy, k): return lambda a, b: (ox + a * k, oy - b * k)
    # adult: both face left
    p += [blob([([(206, 330), (222, 410), (214, 490)], 36), ([(232, 330), (254, 410), (262, 490)], 36)], SCRUB_D, "#12382A"), blob([([(206, 498), (186, 498)], 16), ([(254, 498), (236, 498)], 16)], "#333333", "#333333", 0)]
    p += [blob([([(220, 320), (230, 250), (220, 196)], 66)], SCRUB, SCRUB_D), blob([([(216, 162), (212, 150)], 24)], f2, e2), circ(204, 124, 31, f2, e2, 2.5), pathd("M188,98 A31,31 0 0 1 222,149 Q222,116 188,98 Z", HAIR, HAIR, 1), circ(186, 124, 2.8, HAIR)]
    p += [blob([([(136, 340), (128, 410), (134, 490)], 34), ([(150, 340), (156, 410), (164, 490)], 34)], PANTS, "#26364C"), blob([([(126, 498), (106, 498)], 16), ([(156, 498), (138, 498)], 16)], "#333333", "#333333", 0)]
    p += [blob([([(146, 330), (142, 270), (130, 214)], 62)], TOP, TOP_D), blob([([(120, 182), (116, 170)], 23)], f, e), circ(106, 146, 30, f, e, 2.5), pathd("M92,119 A30,30 0 0 1 126,168 Q122,138 92,119 Z", "#7A4A2C", "#7A4A2C", 1), circ(89, 146, 2.8, HAIR), ell(84, 160, 4, 5, "#7A2D22")]
    p += [blob([([(214, 206), (192, 284), (116, 296)], 22)], f2, e2), blob([([(216, 208), (202, 260)], 30)], SCRUB, SCRUB_D), blob([([(108, 290), (110, 304)], 22)], f2, e2), arrow(70, 306, 92, 276, RED, 5)]
    # child
    p += [blob([([(536, 396), (500, 490)], 36), ([(500, 492), (578, 496)], 26), ([(546, 396), (478, 408), (474, 490)], 36)], SCRUB_D, "#12382A"), blob([([(540, 392), (548, 320), (530, 262)], 66)], SCRUB, SCRUB_D), blob([([(520, 228), (516, 216)], 24)], f2, e2), circ(506, 190, 31, f2, e2, 2.5), pathd("M490,164 A31,31 0 0 1 524,215 Q524,182 490,164 Z", HAIR, HAIR, 1), circ(488, 190, 2.8, HAIR)]
    p += [blob([([(434, 430), (430, 490)], 26), ([(448, 430), (452, 490)], 26)], PANTS, "#26364C"), blob([([(424, 498), (410, 498)], 14), ([(446, 498), (432, 498)], 14)], "#333333", "#333333", 0), blob([([(444, 420), (442, 372), (434, 334)], 46)], "#C9A23C", "#7B5F16"), blob([([(428, 306), (426, 300)], 19)], f, e), circ(418, 274, 28, f, e, 2.5), pathd("M406,249 A28,28 0 0 1 438,294 Q434,266 406,249 Z", "#7A4A2C", "#7A4A2C", 1), circ(402, 274, 2.6, HAIR), ell(398, 287, 4, 5, "#7A2D22")]
    p += [blob([([(524, 272), (502, 364), (420, 386)], 22)], f2, e2), blob([([(526, 274), (512, 330)], 30)], SCRUB, SCRUB_D), blob([([(414, 380), (416, 394)], 20)], f2, e2), arrow(378, 396, 400, 366, RED, 5)]
    p = head + [group("translate(0 12)", p)]
    # landmarks
    X = 790
    p += [clip("tor", 644, 104, 292, 324, pathd(f"M{X-28},90 Q{X-26},146 {X-70},158 Q{X-118},168 {X-120},226 L{X-122},262 L{X-92},262 L{X-86},226 Q{X-74},330 {X-82},450 L{X+82},450 Q{X+74},330 {X+86},226 L{X+92},262 L{X+122},262 L{X+120},226 Q{X+118},168 {X+70},158 Q{X+26},146 {X+28},90 Z", f, e, 3))]
    p += [pathd(f"M{X-12},166 L{X+12},166 L{X+9},262 L{X},282 L{X-9},262 Z", "#F6F0E2", "#A79775", 2.5), pathd(f"M{X},284 Q{X-40},296 {X-70},352 M{X},284 Q{X+40},296 {X+70},352", "none", "#A79775", 3), ell(X, 384, 5, 7, e), circ(X, 344, 22, RED, "#FFFFFF", 3), text(X, 350, "fist", 16, "#FFFFFF", bold=True)]
    p += [text(X + 44, 216, ["Breast-", "bone"], 16, NAVY, "middle", True), text(X + 44, 390, "Navel", 16, NAVY, "middle", True), line(X + 20, 384, X + 8, 384, NAVY, 2)]
    p += [text(X, 456, ["Just above the navel, and", "well below the breastbone.", "Never on the ribs."], 17, RED, bold=True)]
    p += [text(480, 558, "Give 5, each one separate. Grip the fist with your other hand, and pull in and up.", 18, NAVY, bold=True)]
    save("cns19/cns19_abdominal_thrusts.svg", 960, 578, "Abdominal thrusts for an adult and a child", "Three panels. Adult: the rescuer stands behind the person with both arms around the waist and pulls in and up. Child: the rescuer kneels behind so that the arms are at the right height. Where the fist goes: just above the navel and well below the breastbone, never on the ribs. Give 5 thrusts, each one separate.", p)

# ---------------------------------------------------------------- 16.14 expected peak flow
def peak():
    p = [title("What changes the expected peak flow?")]
    p += [line(110, 80, 110, 400, NAVY, 3), arrow(110, 130, 110, 74, NAVY, 3), line(110, 400, 700, 400, NAVY, 3), arrow(650, 400, 712, 400, NAVY, 3)]
    p += [f'<g transform="rotate(-90 62 240)">' + text(62, 246, "Expected peak flow", 19, NAVY, bold=True) + "</g>", text(98, 96, "High", 16, GREY, "end"), text(98, 396, "Low", 16, GREY, "end")]
    p += [text(170, 428, "Child", 18, NAVY, bold=True), text(340, 428, "Young adult", 18, NAVY, bold=True), text(630, 428, "Older adult", 18, NAVY, bold=True), text(405, 458, "Age", 19, NAVY, bold=True)]
    tall = [(130, 350), (200, 262), (280, 162), (350, 122), (440, 132), (560, 180), (680, 244)]; short = [(130, 368), (200, 310), (280, 240), (350, 212), (440, 220), (560, 260), (680, 314)]
    p += [curve(tall, GREEN, 6), curve(short, "#A86414", 6, ' stroke-dasharray="14 9"'), text(560, 152, "Taller person", 19, GREEN, bold=True), text(500, 284, "Shorter person", 19, "#8A4F0B", "middle", True)]
    p += [rect(730, 80, 210, 320, PALE), text(835, 112, "It depends on", 19, bold=True)]
    for i, (h, t) in enumerate((("Height", "taller is higher"), ("Age", "rises, then falls"), ("Sex", "men higher, on average"))):
        p += [text(835, 152 + i * 62, h, 19, RED, bold=True), text(835, 175 + i * 62, t, 17)]
    p += [line(750, 322, 920, 322, STEEL, 2), text(835, 350, ["Two healthy people can", "have very different", "numbers."], 16.5)]
    p += [rect(110, 480, 830, 50, "#EAF3EE", GREEN), text(525, 512, "So compare each client with their own best, and not with one number for everyone.", 19, GREEN, bold=True)]
    save("cns16/cns16_expected.svg", 960, 548, "How expected peak flow changes with height and age", "Simple graph with no numbers. Expected peak flow rises through childhood, is highest in young adults and falls slowly with age. The curve for a taller person is above the curve for a shorter person at every age. Men have higher values than women, on average. Compare each client with their own best.", p)

# ---------------------------------------------------------------- 10.2 causes of constipation
def causes():
    p = [title("Why is this client constipated? Start with the medication list")]
    p += [rect(20, 58, 400, 384, TINT, RED, 12, 3), circ(54, 92, 19, RED), text(54, 99, "1", 20, "#FFFFFF", bold=True), text(84, 100, "Medications", 24, RED, "start", True)]
    for i, (h, t) in enumerate((("Opioids", "very common; the effect does not wear off"), ("Iron tablets", ""), ("Anticholinergic drugs", ""), ("Some antidepressants", ""))):
        y = 150 + i * 62
        p += [group(f"translate(62 {y-6}) rotate(-28)", rect(-20, -9, 40, 18, "#FFFFFF", RED, 9, 2.5) + f'<path d="M0,-9 H11 A9,9 0 0 1 11,9 H0 Z" fill="{RED}"/>'), text(98, y if t else y, h, 20, NAVY, "start", True)] + ([text(98, y + 22, t, 15.5, GREY, "start")] if t else [])
    p += [rect(38, 386, 364, 42, "#FFFFFF", RED, 8), text(220, 413, "Regular opioid? Bowel plan from day 1.", 18, RED, bold=True)]
    p += [text(690, 84, "Then look at the rest", 21, NAVY, bold=True)]
    B = [("Too little fluid", "glass"), ("Too little fibre", "veg"), ("Less movement", "bed"), ("No privacy or time", "door"), ("Pregnancy", "preg"), ("Poor position on the toilet", "gut")]
    for i, (h, k) in enumerate(B):
        x, y = 440 + (i % 2) * 254, 100 + (i // 2) * 116
        p += [rect(x, y, 246, 106, PALE)]
        cx, cy = x + 42, y + 53
        ic = {"glass": pathd(f"M{cx-18},{cy-28} L{cx-13},{cy+28} H{cx+13} L{cx+18},{cy-28} Z", "#FFFFFF") + pathd(f"M{cx-14},{cy+14} L{cx-13},{cy+28} H{cx+13} L{cx+14},{cy+14} Z", "#7FB7DA", NAVY, 2),
              "veg": circ(cx, cy - 12, 15, "#5E9E5A", "#2F6B4F", 2.5) + circ(cx - 14, cy - 2, 12, "#5E9E5A", "#2F6B4F", 2.5) + circ(cx + 14, cy - 2, 12, "#5E9E5A", "#2F6B4F", 2.5) + rect(cx - 6, cy + 4, 12, 24, "#A9CF9F", "#2F6B4F", 4, 2.5),
              "bed": rect(cx - 28, cy + 4, 56, 12, SHEET, NAVY, 3) + line(cx - 28, cy - 16, cx - 28, cy + 28, NAVY, 4) + line(cx + 28, cy + 4, cx + 28, cy + 28, NAVY, 4) + circ(cx - 16, cy - 6, 8, "#C98F66", "#7A4A2C", 2) + blob([([(cx - 2, cy - 4), (cx + 24, cy - 2)], 12)], TOP, TOP_D, 2),
              "door": rect(cx - 18, cy - 30, 36, 60, "#E8D9B8", WOOD, 3, 3) + circ(cx + 10, cy + 2, 3, WOOD),
              "preg": circ(cx - 4, cy - 24, 9, "#C98F66", "#7A4A2C", 2) + shape([(cx - 14, cy - 10), (cx + 2, cy - 10), (cx + 18, cy + 8), (cx + 4, cy + 26), (cx - 14, cy + 28)], TOP, TOP_D, 2.5),
              "gut": rect(cx - 26, cy - 30, 16, 34, "#FFFFFF", NAVY, 3, 2.5) + pathd(f"M{cx-26},{cy+4} H{cx+24} Q{cx+22},{cy+20} {cx+2},{cy+22} L{cx+4},{cy+32} H{cx-18} L{cx-18},{cy+4}", "#FFFFFF", NAVY, 2.5) + line(cx - 12, cy + 2, cx + 26, cy + 2, NAVY, 5)}[k]
        p += [ic, text(x + 82, y + 60 - (11 if len(h) > 17 else 0), textwrap.wrap(h, 17), 18, NAVY, "start", True)]
    p += [text(480, 474, "Most clients have more than one cause.", 19, NAVY, bold=True)]
    save("cns10/cns10_why.svg", 960, 494, "Causes of constipation, with medications first", "Medications come first: opioids, which are a very common cause, with an effect that does not wear off, iron tablets, anticholinergic drugs and some antidepressants. A client on a regular opioid needs a bowel plan from day 1. Then look for too little fluid, too little fibre, less movement, no privacy or time, pregnancy, and a poor position on the toilet. Most clients have more than one cause.", p)

# ---------------------------------------------------------------- 6.18 facial droop
def droop():
    f, e = SKINS["mid"]; p = [title("Ask for a smile, and compare the two sides")]; lip = "#8C3B32"
    def face(smile):                                    # drawn around 0, 0 at the bridge of the nose; the weak side is on the right
        o = [pathd("M-40,110 L-42,176 Q-96,188 -130,214 L130,214 Q96,188 42,176 L40,110 Z", f, e, 3), ell(-103, 6, 11, 24, f, e, 3), ell(103, 6, 11, 24, f, e, 3)]
        o += [pathd("M-99,-40 Q-104,66 -54,120 Q0,158 54,120 Q104,66 99,-40 Q94,-136 0,-138 Q-94,-136 -99,-40 Z", f, e, 3)]
        o += [pathd("M-101,-28 Q-116,-150 0,-156 Q116,-150 101,-28 Q92,-92 40,-100 Q0,-92 -44,-100 Q-92,-92 -101,-28 Z", "#8C8C8C", "#6A6A6A", 2)]
        o += [curve([(-68, -44), (-44, -52), (-22, -46)], "#5A4A42", 6), curve([(22, -42), (44, -46), (68, -36)], "#5A4A42", 6)]
        o += [pathd("M-68,-14 Q-45,-36 -22,-14 Q-45,2 -68,-14 Z", "#FFFFFF", e, 2.5), circ(-45, -15, 8.5, HAIR)]
        o += [pathd("M22,-10 Q45,-16 68,-8 Q45,8 22,-10 Z", "#FFFFFF", e, 2.5), ell(45, -5, 7, 5, HAIR), curve([(20, -12), (45, -17), (70, -9)], e, 5), curve([(26, 6), (45, 11), (64, 6)], e, 2)]
        o += [curve([(-6, -14), (-12, 28), (-2, 36), (10, 30)], e, 3)]
        if smile: o += [curve([(-26, 26), (-50, 44), (-58, 66)], e, 3), pathd("M-54,56 C-40,72 -14,78 6,78 C22,78 34,82 42,92 C22,98 -38,104 -54,56 Z", "#FFFFFF", lip, 4)]
        else: o += [curve([(-24, 30), (-38, 52)], e, 2.5), curve([(-40, 78), (-18, 75), (8, 77), (28, 83), (42, 94)], lip, 6)]
        return o
    p += [rect(20, 58, 452, 420, "#FFFFFF"), text(246, 88, "At rest", 20, bold=True), rect(488, 58, 452, 420, "#FFFFFF"), text(714, 88, "When asked to smile", 20, bold=True)]
    p += [clip("f1", 24, 100, 444, 374, group("translate(190 272)", face(0))), clip("f2", 492, 100, 444, 374, group("translate(700 272)", face(1)))]
    p += [line(340, 220, 262, 258, RED, 2), text(390, 206, ["Eyelid", "droops"], 18, RED, bold=True), line(336, 366, 240, 366, RED, 2), text(396, 350, ["Corner of", "the mouth", "hangs"], 18, RED, bold=True)]
    p += [line(838, 364, 750, 364, RED, 2), text(886, 346, ["This side", "does not", "move"], 18, RED, bold=True), text(546, 346, ["This side", "lifts"], 18, GREEN, bold=True), line(588, 346, 640, 332, GREEN, 2)]
    p += [rect(20, 492, 920, 48, RED, RED), text(480, 523, "New droop on one side: call for help at once, and note when the client was last well.", 19, "#FFFFFF", bold=True)]
    save("cns06/cns06_face_droop.svg", 960, 556, "New drooping on one side of the face", "Two drawings of the same face. At rest, the eyelid and the corner of the mouth hang lower on one side. When asked to smile, one side of the mouth lifts and the other side does not move. New droop on one side: call for help at once, and note when the client was last well.", p)

# ---------------------------------------------------------------- 19.16 pad contact
def padfit():
    f, e = SKINS["dark"]; p = [title("Press the whole pad flat, edges too")]
    for i, (h, c, bg) in enumerate((("Good contact", GREEN, "#EAF3EE"), ("Air gap", RED, TINT))):
        x = 20 + i * 470
        p += [rect(x, 58, 450, 330, "#FFFFFF", c, 12, 3), text(x + 225, 90, h, 21, c, bold=True)]
        skin = [(x + 4, 290), (x + 110, 270), (x + 225, 264), (x + 340, 270), (x + 446, 290)]
        p += [clip(f"s{i}", x + 3, 100, 444, 284, pathd(smooth(skin) + f" L{x+446},400 L{x+4},400 Z", f, e, 4))]
        if i == 0:
            p += [curve([(x + 110, 262), (x + 225, 256), (x + 340, 262)], "#7FB7DA", 9), curve([(x + 106, 253), (x + 225, 247), (x + 344, 253)], "#F5F5F5", 11), curve([(x + 106, 247), (x + 225, 241), (x + 344, 247)], NAVY, 2.5)]
            fh, eh = SKINS["light"]
            p += [blob([([(x + 225, 130), (x + 225, 190)], 50), ([(x + 190, 226), (x + 260, 226)], 24), ([(x + 200, 206), (x + 250, 206)], 44)], fh, eh)] + [line(x + k, 220, x + k, 236, eh, 2) for k in (206, 225, 244)]
            p += [arrow(x + 120, 196, x + 120, 236, GREEN, 5), arrow(x + 330, 196, x + 330, 236, GREEN, 5), text(x + 225, 336, "Gel touches the skin everywhere", 18, "#FFFFFF", bold=True)]
        else:
            p += [curve([(x + 110, 262), (x + 190, 257), (x + 250, 250), (x + 344, 214)], "#7FB7DA", 9), curve([(x + 106, 253), (x + 190, 248), (x + 250, 241), (x + 346, 205)], "#F5F5F5", 11), curve([(x + 106, 247), (x + 190, 242), (x + 250, 235), (x + 346, 199)], NAVY, 2.5)]
            p += [curve([(x + k, 267), (x + k + 5, 254), (x + k + 1, 246)], HAIR, 2.5) for k in (286, 300, 314, 328)]
            p += [text(x + 225, 140, "Lifted edge, or hair under the pad", 18, RED, bold=True), arrow(x + 396, 160, x + 344, 232, RED, 4), text(x + 225, 336, "The AED may not read the heart", 18, "#FFFFFF", bold=True)]
    p += [text(480, 424, "Dry the skin first. Then press down every edge.", 19, NAVY, bold=True)]
    save("cns19/cns19_pad_contact.svg", 960, 444, "AED pad contact, seen from the side", "Two side views of an AED pad on the chest. Good contact: a hand presses the pad flat, and its gel touches the skin everywhere, to every edge. Air gap: one edge is lifted, with hair under it, and the AED may not read the heart. Dry the skin first, and then press down every edge.", p)

if __name__ == "__main__":
    for d in (rubsteps, pressure, pulses, slide_up, slide_place, back_blows, thrusts, peak, causes, droop, padfit): d()
