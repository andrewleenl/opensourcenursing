"""Original drawings for Chapter 6: python drawings\\ch06.py
Anterior views are seen facing the client, so the client's right side is on the viewer's left.
Posterior views are seen from behind, so the client's left side is on the viewer's left."""
from svgkit import *

SKIN, SKIN2, BONE, BONE2, LUNG, LUNGL, LUNGM = "#E8C3A0", "#B98960", "#F7F1E3", "#A99B7E", "#CFE0F0", "#DDEBDD", "#F3E3C4"
G = GREEN

def path(d, fill="none", stroke=NAVY, sw=2, extra=""): return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def circ(x, y, r, fill="#fff", stroke=NAVY, sw=2): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def ell(x, y, rx, ry, fill, stroke="none", sw=0, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def ln(x1, y1, x2, y2, c=NAVY, sw=2, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
def dot(x, y, s, fill=NAVY, r=15, size=17): return circ(x, y, r, fill, "#fff", 2.5) + text(x, y + 6, s, size, "#fff", bold=True)
def pl(pts): return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
def smooth(pts, close=False):
    """Catmull-Rom curve through the points."""
    P = ([pts[-1]] + pts + [pts[0], pts[1]]) if close else ([pts[0]] + pts + [pts[-1]])
    d = f"M{P[1][0]:.1f},{P[1][1]:.1f}"
    for i in range(1, len(P) - 2):
        a, b, c, e = P[i - 1], P[i], P[i + 1], P[i + 2]
        d += f" C{b[0] + (c[0] - a[0]) / 6:.1f},{b[1] + (c[1] - a[1]) / 6:.1f} {c[0] - (e[0] - b[0]) / 6:.1f},{c[1] - (e[1] - b[1]) / 6:.1f} {c[0]:.1f},{c[1]:.1f}"
    return d + (" Z" if close else "")

# ---- front of the chest. Units: midline x = 0, notch above the sternum y = 0. Proportions measured from Gray (1918), plates 1216 and 1218.
RIBS = {1: [(26, 20), (46, 14), (72, -6)], 2: [(21, 45), (48, 46), (76, 46), (112, 24)], 3: [(21, 70), (52, 76), (86, 76), (128, 52)], 4: [(21, 95), (56, 106), (92, 107), (138, 82)], 5: [(21, 118), (58, 135), (98, 137), (146, 112)], 6: [(18, 136), (56, 162), (102, 167), (151, 142)], 7: [(13, 148), (52, 190), (106, 198), (153, 172)], 8: [(70, 203), (112, 225), (151, 201)], 9: [(88, 224), (118, 250), (147, 229)], 10: [(102, 244), (124, 271), (141, 256)]}

def front(cx, cy, k, lungs=True, numbers=True, shade=1):
    X = lambda s, p: (cx + s * p[0] * k, cy + p[1] * k)
    o = [path(smooth([(cx - 215 * k, cy + 300 * k), (cx - 205 * k, cy + 120 * k), (cx - 212 * k, cy + 40 * k), (cx - 190 * k, cy - 8 * k), (cx - 120 * k, cy - 34 * k), (cx - 62 * k, cy - 52 * k), (cx - 52 * k, cy - 92 * k)])
              + f" L{cx + 52 * k:.1f},{cy - 92 * k:.1f}" + smooth([(cx + 52 * k, cy - 92 * k), (cx + 62 * k, cy - 52 * k), (cx + 120 * k, cy - 34 * k), (cx + 190 * k, cy - 8 * k), (cx + 212 * k, cy + 40 * k), (cx + 205 * k, cy + 120 * k), (cx + 215 * k, cy + 300 * k)]).replace("M", " L", 1) + " Z", SKIN, "none", 0, f'opacity="{.55 * shade}"')]
    if lungs:
        R = [(-40, -26), (-20, -8), (-10, 45), (-12, 95), (-18, 148), (-45, 158), (-85, 163), (-122, 184), (-156, 208), (-158, 140), (-140, 70), (-105, 15), (-70, -16)]
        L = [(40, -26), (20, -8), (10, 45), (14, 92), (40, 104), (52, 120), (52, 146), (46, 158), (85, 163), (122, 184), (156, 208), (158, 140), (140, 70), (105, 15), (70, -16)]
        o.append(f'<defs><clipPath id="rl"><path d="{smooth([X(1, p) for p in R], True)}"/></clipPath><clipPath id="ll"><path d="{smooth([X(1, p) for p in L], True)}"/></clipPath></defs>')
        o.append(f'<g clip-path="url(#rl)">' + path(pl([X(1, p) for p in [(0, -40), (-170, -40), (-170, 116), (0, 94)]]) + " Z", LUNG, "none")
                 + path(pl([X(1, p) for p in [(0, 94), (-149, 113), (-86, 170), (0, 170)]]) + " Z", LUNGM, "none") + path(pl([X(1, p) for p in [(-149, 113), (-86, 170), (-86, 215), (-175, 215), (-175, 113)]]) + " Z", LUNGL, "none")
                 + path(pl([X(1, p) for p in [(0, 94), (-149, 113)]]), sw=2.5, stroke="#5B7FA6") + path(pl([X(1, p) for p in [(-165, 99), (-86, 170)]]), sw=2.5, stroke="#5B7FA6") + "</g>")
        o.append(f'<g clip-path="url(#ll)">' + path(pl([X(1, p) for p in [(0, -40), (175, -40), (175, 90), (86, 170), (0, 170)]]) + " Z", LUNG, "none") + path(pl([X(1, p) for p in [(165, 99), (86, 170), (86, 215), (175, 215)]]) + " Z", LUNGL, "none")
                 + path(pl([X(1, p) for p in [(165, 99), (86, 170)]]), sw=2.5, stroke="#5B7FA6") + "</g>")
        o += [path(smooth([X(1, p) for p in q], True), "none", "#5B7FA6", 2) for q in (R, L)]
    for s in (-1, 1):
        for r, p in RIBS.items():
            q = smooth([X(s, a) for a in p]); o.append(path(q, sw=9.5 * k, stroke=BONE2)); o.append(path(q, sw=7.5 * k, stroke=BONE))
        c = smooth([X(s, a) for a in [(16, 2), (50, 2), (100, -16), (152, -22)]]); o.append(path(c, sw=11 * k, stroke=BONE2)); o.append(path(c, sw=9 * k, stroke=BONE))
    st = [X(1, p) for p in [(-24, 2), (0, 8), (24, 2), (27, 22), (19, 44), (18, 95), (21, 135), (11, 152), (6, 182), (0, 188), (-6, 182), (-11, 152), (-21, 135), (-18, 95), (-19, 44), (-27, 22)]]
    o.append(path(pl(st) + " Z", BONE, BONE2, 2)); a, b = X(1, (-19, 44)), X(1, (19, 44)); o.append(ln(*a, *b, BONE2, 2))
    return ['<defs><clipPath id="cl"><rect x="0" y="50" width="960" height="478"/></clipPath></defs><g clip-path="url(#cl)">'] + o + ['</g>'], X

# 1. heart listening areas ------------------------------------------------------------------------------------------
o, X = front(480, 150, 1.75, lungs=False)
p = [text(480, 34, "Heart listening areas, seen facing the client", 24, bold=True)] + o
mx = X(1, (85, 0))[0]
p += [ln(mx, 112, mx, 494, GREY, 2, "7 6"), boxed(mx - 92, 494, 184, 28, ["left midclavicular line"], 16, "#FFFFFF", GREY, GREY)]
for r, (x, y) in {2: (40, 46), 3: (40, 74), 4: (40, 103), 5: (44, 131), 6: (42, 155)}.items():
    a = X(-1, (x, y)); p.append(text(a[0], a[1] + 5, str(r), 16, "#5A4A2A", bold=True))
pts = {"A": (-34, 60), "P": (34, 60), "E": (33, 87), "T": (33, 112), "M": (83, 153)}
lab = [("A", 150, 236, "start", ["Aortic area", "2nd space,", "right of the sternum"], 20), ("P", 940, 176, "end", ["Pulmonic area", "2nd space,", "left of the sternum"], 0), ("E", 940, 262, "end", ["Erb's point", "3rd space, left"], 0), ("T", 940, 328, "end", ["Tricuspid area", "4th space, left"], 0), ("M", 940, 396, "end", ["Mitral area (apex)", "5th space, left", "midclavicular line"], 0)]
for L, x, y, an, t, _ in lab:
    a = X(1, pts[L]); tx = 20 if an == "start" else 940
    p.append(ln(a[0], a[1], (182 if an == "start" else 778), y + 6, RED, 2)); w = 170
    p.append(rect(16 if an == "start" else 776, y - 20, 168, 26 + 21 * (len(t) - 1) + 8, "#FFFFFF", RED, 8, 1.5))
    p.append(text(24 if an == "start" else 784, y, t[:1], 17, RED, "start", True)); p.append(text(24 if an == "start" else 784, y + 21, t[1:], 16, NAVY, "start"))
for L, q in pts.items(): a = X(1, q); p.append(dot(a[0], a[1], L, RED, 16))
p += [text(24, 420, ["Client's", "RIGHT"], 18, NAVY, "start", True), text(936, 500, ["Client's", "LEFT"], 18, NAVY, "end", True), text(480, 560, "Small numbers show the ribs. Each space has the number of the rib above it.", 17, GREY)]
save("cns06/cns06_heart_areas.svg", 960, 580, "Heart listening areas", "Front of the chest with the sternum, clavicles and ribs, seen facing the client. Aortic area: second space, right edge of the sternum. Pulmonic area: second space, left edge of the sternum. Erb's point: third space, left edge. Tricuspid area: fourth space, left edge. Mitral area or apex: fifth space, left midclavicular line.", p)

# 2. lungs, front ---------------------------------------------------------------------------------------------------
o, X = front(480, 170, 1.62)
p = [text(480, 34, "Front of the chest, seen facing the client", 24, bold=True)] + o
order = [((-62, -27), 1), ((62, -27), 2), ((-78, 62), 3), ((78, 62), 4), ((-72, 122), 5), ((80, 122), 6), ((-140, 160), 7), ((140, 160), 8)]
for (a, b), c in (((-62, -27), (62, -27)), ((62, -27), (-78, 62)), ((-78, 62), (78, 62)), ((78, 62), (-72, 122)), ((-72, 122), (80, 122)), ((80, 122), (-140, 160)), ((-140, 160), (140, 160))) and [(q, 0) for q in (((-62, -27), (62, -27)), ((62, -27), (-78, 62)), ((-78, 62), (78, 62)), ((78, 62), (-72, 122)), ((-72, 122), (80, 122)), ((80, 122), (-140, 160)), ((-140, 160), (140, 160)))]:
    A, B = X(1, a), X(1, b); p.append(ln(*A, *B, NAVY, 2, "5 6"))
for q, n in order: a = X(1, q); p.append(dot(a[0], a[1], str(n), NAVY, 16))
p += [boxed(14, 132, 150, 62, ["Right upper lobe:", "1 and 3"], 16, LUNG), boxed(14, 322, 150, 62, ["Right middle lobe:", "5"], 16, LUNGM), boxed(14, 432, 150, 62, ["Right lower lobe:", "7"], 16, LUNGL),
      boxed(796, 132, 150, 62, ["Left upper lobe:", "2, 4 and 6"], 16, LUNG), boxed(796, 432, 150, 62, ["Left lower lobe:", "8"], 16, LUNGL),
      text(89, 88, "Client's RIGHT", 18, bold=True), text(871, 88, "Client's LEFT", 18, bold=True), text(480, 560, "Follow the numbers: compare the two sides at each level.", 17, GREY)]
save("cns06/cns06_lungs_front.svg", 960, 580, "Listening points on the front of the chest", "Front of the chest seen facing the client, with ribs and lungs. Eight numbered points go from side to side: 1 and 2 above the clavicles, 3 and 4 in the second space, 5 and 6 in the fourth space, 7 and 8 low on the sides of the chest. On the right, 1 and 3 are over the upper lobe, 5 over the middle lobe and 7 over the lower lobe. On the left, 2, 4 and 6 are over the upper lobe and 8 over the lower lobe. There is no middle lobe on the left.", p)

# 3. lungs, back ----------------------------------------------------------------------------------------------------
cx, cy, k = 480, 100, 1.5     # y = 0 at the spine of T1
T = lambda n: 2 + (n - 1) * 24.5
Y = lambda s, q: (cx + s * q[0] * k, cy + q[1] * k)
p = [text(480, 34, "Back of the chest, seen from behind", 24, bold=True)]
p.append('<defs><clipPath id="cb"><rect x="0" y="48" width="960" height="484"/></clipPath></defs><g clip-path="url(#cb)">')
body = [(60, -42), (72, -18), (130, 4), (196, 30), (212, 90), (200, 170), (196, 300)]
p.append(path(pl([Y(-1, q) for q in reversed(body)] + [Y(1, q) for q in body]) + " Z", SKIN, "none", 0, 'opacity=".55"'))
P = [(36, -22), (16, 0), (14, 80), (16, 160), (20, 226), (70, 232), (120, 226), (158, 206), (160, 130), (138, 60), (96, 12), (60, -14)]
for s, n in ((-1, "bl"), (1, "br")):
    p.append(f'<defs><clipPath id="{n}"><path d="{smooth([Y(s, q) for q in P], True)}"/></clipPath></defs><g clip-path="url(#{n})">' + path(pl([Y(s, q) for q in [(0, -40), (0, T(3)), (170, T(3) + 92), (170, -40)]]) + " Z", LUNG, "none") + path(pl([Y(s, q) for q in [(0, T(3)), (170, T(3) + 92), (170, 260), (0, 260)]]) + " Z", LUNGL, "none")
             + path(pl([Y(s, q) for q in [(0, T(3)), (170, T(3) + 92)]]), sw=2.5, stroke="#5B7FA6") + "</g>" + path(smooth([Y(s, q) for q in P], True), stroke="#5B7FA6"))
for s in (-1, 1):
    for r in range(1, 13):
        y = T(r) - 8; e = {1: 62, 2: 108, 3: 132, 4: 146, 5: 154, 6: 158, 7: 160, 8: 160, 9: 156, 10: 150, 11: 122, 12: 88}[r]
        q = smooth([Y(s, a) for a in [(8, y), (30, y - 4), (e * .7, y + 12 + r), (e, y + 34 + r * 1.2)]]); p.append(path(q, sw=8.5 * k, stroke=BONE2)); p.append(path(q, sw=6.5 * k, stroke=BONE))
    sc = [(52, T(2) - 6), (66, T(2) - 20), (112, T(2) - 8), (134, T(3) - 10), (120, T(4)), (84, T(7) + 4), (72, T(7) - 2), (50, T(3))]
    p.append(path(pl([Y(s, q) for q in sc]) + " Z", BONE, BONE2, 2.5)); p.append(path(pl([Y(s, (52, T(3) - 2)), Y(s, (132, T(2) - 4))]), sw=7, stroke=BONE2)); p.append(path(pl([Y(s, (52, T(3) - 2)), Y(s, (132, T(2) - 4))]), sw=4, stroke=BONE))
pts = [((36, T(1) - 10), "1"), ((32, T(4) + 15), "3"), ((32, T(6) + 15), "5"), ((58, T(8) + 13), "7"), ((122, T(9) + 4), "9")]
p.append("</g>")
seq = [(s, q) for q, _ in pts for s in (-1, 1)]
for (s1, a), (s2, b) in zip(seq, seq[1:]): p.append(ln(*Y(s1, a), *Y(s2, b), NAVY, 2, "5 6"))
for r in range(0, 13): p.append(rect(cx - 10 * k, cy + (T(r) - 10) * k if r else cy - 33 * k, 20 * k, 18 * k, BONE, BONE2, 5, 1.5))
for n, r in (("C7", 0), ("T3", 3), ("T7", 7), ("T10", 10)): p.append(text(cx, cy + (T(r) - 1) * k + 5 if r else cy - 24 * k + 6, n, 15, "#3A2E14", bold=True))
for i, (s, q) in enumerate(seq): a = Y(s, q); p.append(dot(a[0], a[1], str(i + 1), NAVY, 15, 16))
p += [boxed(14, 110, 160, 62, ["Left upper lobe:", "1"], 16, LUNG), boxed(14, 330, 160, 62, ["Left lower lobe:", "3, 5, 7 and 9"], 16, LUNGL), boxed(786, 110, 160, 62, ["Right upper lobe:", "2"], 16, LUNG), boxed(786, 330, 160, 62, ["Right lower lobe:", "4, 6, 8 and 10"], 16, LUNGL),
      text(94, 74, "Client's LEFT", 18, bold=True), text(866, 74, "Client's RIGHT", 18, bold=True), text(94, 218, ["Keep off the", "shoulder blades"], 16, RED), ln(152, 228, Y(-1, (110, T(3)))[0], Y(-1, (110, T(3)))[1], RED), text(480, 560, "Start at the top, or at the bases if the client is short of breath or tires easily.", 17, GREY)]
save("cns06/cns06_lungs_back.svg", 960, 580, "Listening points on the back of the chest", "Back of the chest seen from behind, with the spine, ribs, shoulder blades and lungs. Ten numbered points go from side to side: 1 and 2 above the shoulder blades, 3 to 6 between the spine and the shoulder blades, 7 and 8 below the shoulder blades, 9 and 10 lower and toward the sides. Most of the back is over the lower lobes. The right middle lobe cannot be heard from the back.", p)

# 4. lungs, sides ---------------------------------------------------------------------------------------------------
p = [text(480, 34, "Sides of the chest, with the arm raised", 24, bold=True)]
def side(ox, right):
    s = 1 if right else -1           # client's right side is seen facing the viewer's right
    Z = lambda q: (ox + s * q[0], q[1])
    S = [(-20, 106), (30, 128), (72, 190), (104, 280), (92, 338), (40, 372), (-40, 402), (-104, 420), (-116, 330), (-108, 220), (-76, 138)]
    o = [path(pl([Z(q) for q in [(-100, 78), (-128, 150), (-146, 260), (-138, 420), (-120, 470), (118, 470), (116, 400), (138, 290), (118, 190), (66, 100), (34, 80)]]) + " Z", SKIN, "none", 0, 'opacity=".55"')]
    cid = "sr" if right else "sl"; a, b = (-98, 176), (84, 346); m = (-12, 262)
    o.append(f'<defs><clipPath id="{cid}"><path d="{smooth([Z(q) for q in S], True)}"/></clipPath></defs><g clip-path="url(#{cid})">' + path(pl([Z(q) for q in [(-200, 80), (200, 80), (200, 455), a and (-130, 146)]]) + " Z", LUNG, "none")
             + path(pl([Z(q) for q in [(-130, 146), (200, 455), (-200, 455), (-200, 146)]]) + " Z", LUNGL, "none") + (path(pl([Z(q) for q in [m, (200, 252), (200, 455)]]) + " Z", LUNGM, "none") if right else "")
             + path(pl([Z((-130, 146)), Z((200, 455))]), stroke="#5B7FA6", sw=2.5) + (path(pl([Z(m), Z((200, 252))]), stroke="#5B7FA6", sw=2.5) if right else "") + "</g>" + path(smooth([Z(q) for q in S], True), stroke="#5B7FA6"))
    return o, Z
o, Z = side(250, True); p += o
for q, n in (((6, 190), "1"), ((62, 292), "2"), ((-40, 330), "3")): p.append(dot(*Z(q), n, NAVY, 16))
p += [text(250, 70, "Client's RIGHT side: 3 lobes", 19, bold=True), text(410, 284, "Front", 16, GREY), text(70, 284, "Back", 16, GREY)]
o, Z = side(710, False); p += o
for q, n in (((14, 200), "1"), ((-34, 320), "2")): p.append(dot(*Z(q), n, NAVY, 16))
p += [text(710, 70, "Client's LEFT side: 2 lobes", 19, bold=True), text(548, 284, "Front", 16, GREY), text(890, 284, "Back", 16, GREY)]
p += [boxed(100, 490, 94, 50, ["Upper: 1"], 16, LUNG), boxed(203, 490, 94, 50, ["Middle: 2"], 16, LUNGM), boxed(306, 490, 94, 50, ["Lower: 3"], 16, LUNGL), boxed(610, 490, 94, 50, ["Upper: 1"], 16, LUNG), boxed(716, 490, 94, 50, ["Lower: 2"], 16, LUNGL)]
save("cns06/cns06_lungs_side.svg", 960, 560, "Listening points on the sides of the chest", "Two side views of the lungs with the arm raised. On the client's right side there are three points: 1 over the upper lobe, 2 over the middle lobe toward the front, and 3 over the lower lobe. On the client's left side there are two points: 1 over the upper lobe and 2 over the lower lobe.", p)

# 5. stethoscope ----------------------------------------------------------------------------------------------------
p = [text(480, 34, "Which side of the stethoscope?", 24, bold=True)]
for x, t, c in ((20, "Diaphragm: the wide, flat side", NAVY), (490, "Bell: the small cup", G)): p += [rect(x, 54, 450, 400, "#FFFFFF", c, 12), text(x + 225, 86, t, 20, c, bold=True)]
p += [path("M245,120 C245,150 245,160 245,186", stroke="#333", sw=14), path("M185,232 L185,222 C185,196 225,190 245,186 C265,190 305,196 305,222 L305,232 Z", "#B9C2CB", "#5E6A76", 2.5), rect(177, 232, 136, 10, "#5E6A76", "#5E6A76", 3), path("M60,262 C130,246 170,246 245,246 C320,246 360,246 430,262 L430,290 L60,290 Z", SKIN, SKIN2, 2), arrow(130, 170, 130, 232, NAVY, 5), text(112, 156, "Press firmly", 18, NAVY, bold=True)]
p += [text(245, 322, "For higher-pitched sounds", 18, bold=True), text(245, 350, ["Lungs, bowel sounds, and the normal", "heart sounds (S1 and S2)"], 17), text(245, 410, ["Full contact with the skin,", "no gaps at the edge"], 17, GREY)]
p += [path("M715,120 C715,150 715,160 715,196", stroke="#333", sw=14), path("M683,246 C683,214 700,200 715,196 C730,200 747,214 747,246 Z", "#B9C2CB", "#5E6A76", 2.5), path("M530,258 C600,247 650,247 715,247 C780,247 830,247 900,258 L900,290 L530,290 Z", SKIN, SKIN2, 2), arrow(600, 190, 600, 232, G, 3), text(600, 168, "Rest it lightly", 18, G, bold=True)]
p += [text(715, 322, "For low-pitched sounds", 18, G, bold=True), text(715, 350, ["Extra heart sounds (S3 and S4),", "some murmurs, and bruits"], 17), text(715, 410, ["Pressing hard stretches the skin flat,", "so it acts like a diaphragm"], 17, GREY)]
p.append(text(480, 490, "Some stethoscopes have one side only: light pressure works as a bell, and firm pressure as a diaphragm.", 17, GREY))
save("cns06/cns06_stethoscope.svg", 960, 510, "Diaphragm and bell", "Two panels. On the left, the wide flat diaphragm is pressed firmly on the skin for higher-pitched sounds: lungs, bowel sounds and the normal heart sounds. On the right, the small bell rests lightly on the skin for low-pitched sounds: extra heart sounds, some murmurs and bruits.", p)

# 6. head to toe ----------------------------------------------------------------------------------------------------
p = [text(480, 34, "One order, every time", 24, bold=True)]
C = 480
p += [ell(C, 100, 32, 40, SKIN, SKIN2, 2), rect(C - 13, 134, 26, 26, SKIN, "none", 0, 0), path(f"M{C-70},176 C{C-60},156 {C+60},156 {C+70},176 L{C+58},330 L{C-58},330 Z", "#9DB4D0", "#5F7DA8", 2),
      path(f"M{C-66},182 L{C-104},290 L{C-120},360", stroke=SKIN2, sw=26), path(f"M{C-66},182 L{C-104},290 L{C-120},360", stroke=SKIN, sw=22), path(f"M{C+66},182 L{C+104},290 L{C+120},360", stroke=SKIN2, sw=26), path(f"M{C+66},182 L{C+104},290 L{C+120},360", stroke=SKIN, sw=22),
      path(f"M{C-30},350 L{C-34},440 L{C-36},530", stroke=SKIN2, sw=38), path(f"M{C-30},350 L{C-34},440 L{C-36},530", stroke=SKIN, sw=34), path(f"M{C+30},350 L{C+34},440 L{C+36},530", stroke=SKIN2, sw=38), path(f"M{C+30},350 L{C+34},440 L{C+36},530", stroke=SKIN, sw=34),
      path(f"M{C-60},318 L{C+60},318 L{C+54},372 L{C+8},372 L{C},350 L{C-8},372 L{C-54},372 Z", "#9DB4D0", "#5F7DA8", 2), ell(C - 42, 552, 24, 12, SKIN, SKIN2, 2), ell(C + 42, 552, 24, 12, SKIN, SKIN2, 2)]
L = [(1, 78, "First look", "breathing, colour, distress, safety", None), (3, 178, "Head and neck", "eyes, mouth, neck veins", (C - 30, 106)), (5, 278, "Abdomen", "look, listen, feel; last stool; urine", (C - 30, 290)), (7, 378, "Legs and feet", "colour, warmth, pulses, swelling", (C - 46, 440)), (9, 478, "Lines, tubes, devices", "site, flow, date, security", None)]
R = [(2, 78, "Brain and mood", "alertness, orientation, speech, pain", (C + 22, 80)), (4, 178, "Chest", "breathing, lungs, heart", (C + 34, 210)), (6, 278, "Arms and hands", "strength, pulses, capillary refill", (C + 106, 300)), (8, 378, "Back and skin", "lungs at the back, sacrum, heels", None), (10, 478, "Room", "bed low, call bell, path clear", None)]
for S, x in ((L, 20), (R, 630)):
    for n, y, t, d, to in S:
        if to: p.append(ln(x + 310 if x < 400 else x, y + 34, *to, GREY, 1.8))
        p += [rect(x, y, 310, 70, PALE, NAVY, 10, 1.5), dot(x + 28, y + 35, str(n), NAVY, 17), text(x + 54, y + 30, t, 18, NAVY, "start", True), text(x + 54, y + 54, d, 15.5, GREY, "start")]
save("cns06/cns06_head_to_toe.svg", 960, 580, "Order of a head-to-toe assessment", "Simple body outline with ten numbered boxes: 1 first look, 2 brain and mood, 3 head and neck, 4 chest, 5 abdomen, 6 arms and hands, 7 legs and feet, 8 back and skin, 9 lines, tubes and devices, 10 room.", p)

# 7. GCS ------------------------------------------------------------------------------------------------------------
p = [text(480, 34, "Glasgow Coma Scale: record all three parts", 24, bold=True)]
cols = [("Eyes (E)", 20, 280, [("4", "Open on their own"), ("3", "Open to sound"), ("2", "Open to pressure"), ("1", "Do not open")]),
        ("Verbal (V)", 320, 280, [("5", "Orientated"), ("4", "Confused"), ("3", "Words only"), ("2", "Sounds only"), ("1", "No sound")]),
        ("Motor (M), best arm", 620, 320, [("6", "Obeys commands"), ("5", "Localizes"), ("4", "Normal flexion"), ("3", "Abnormal flexion"), ("2", "Extension"), ("1", "No movement")])]
for t, x, w, rows in cols:
    p += [rect(x, 56, w, 46, NAVY, NAVY), text(x + w / 2, 86, t, 20, "#fff", bold=True)]
    for i, (n, s) in enumerate(rows):
        y = 110 + i * 52
        p += [rect(x, y, w, 46, PALE if n != "1" else TINT, NAVY if n != "1" else RED, 8, 1.5), text(x + 28, y + 31, n, 22, NAVY if n != "1" else RED, bold=True), text(x + 56, y + 30, s, 18, NAVY, "start")]
p += [rect(20, 428, 580, 96, "#FFFFFF", RED, 10), text(40, 456, "Cannot be tested?", 18, RED, "start", True), text(40, 480, ["Write NT and the reason (swollen eyes, breathing tube, paralysis).", "Never write 1, and do not add up a total."], 17, NAVY, "start"),
      rect(620, 428, 320, 96, "#FFFFFF", G, 10), text(780, 456, "Example", 18, G, bold=True), text(780, 490, "E3 V4 M6 = 13 out of 15", 22, NAVY, bold=True), text(780, 514, "lowest total 3, highest 15", 16, GREY)]
save("cns06/cns06_gcs.svg", 960, 540, "Glasgow Coma Scale", "Three columns. Eyes: 4 open on their own, 3 open to sound, 2 open to pressure, 1 do not open. Verbal: 5 orientated, 4 confused, 3 words only, 2 sounds only, 1 no sound. Motor, best arm: 6 obeys commands, 5 localizes, 4 normal flexion, 3 abnormal flexion, 2 extension, 1 no movement. If a part cannot be tested, write NT and the reason, never 1, and do not add up a total. Example: E3 V4 M6 equals 13 out of 15.", p)

# 8. motor responses ------------------------------------------------------------------------------------------------
p = [text(480, 34, "Motor responses to pressure, seen from above", 24, bold=True)]
def lying(x, y, arms, legs=None, c=SKIN):
    """Body seen from above, head at the top. arms: list of point lists."""
    o = [path(pl(q), stroke=SKIN2, sw=19) + path(pl(q), stroke=c, sw=16) for q in (legs or [[(x - 14, y + 128), (x - 18, y + 230)], [(x + 14, y + 128), (x + 18, y + 230)]])]
    o += [path(f"M{x-40},{y+40} C{x-30},{y+28} {x+30},{y+28} {x+40},{y+40} L{x+30},{y+138} L{x-30},{y+138} Z", "#9DB4D0", "#5F7DA8", 2), ell(x, y, 22, 27, c, SKIN2, 2)]
    for q in arms: o += [path(pl(q), stroke=SKIN2, sw=17), path(pl(q), stroke=c, sw=14), circ(q[-1][0], q[-1][1], 10, c, SKIN2, 2)]
    return o
W = 230
for i, (n, t, d) in enumerate([("5", "Localizes", ["Hand comes up above the", "clavicle, to the place", "where you press"]), ("4", "Normal flexion", ["Arm bends quickly, and", "the elbow moves away", "from the body"]), ("3", "Abnormal flexion", ["Arm bends slowly across", "the chest; thumb tucked", "in; leg straightens"]), ("2", "Extension", ["Elbow straightens, and", "the arm turns inward", "beside the body"])]):
    x = 18 + i * 234; c = x + W / 2
    p += [rect(x, 54, W - 8, 430, "#FFFFFF", NAVY if n in "54" else RED, 12), dot(x + 30, 82, n, NAVY if n in "54" else RED, 17), text(x + 54, 88, t, 18, NAVY if n in "54" else RED, "start", True), text(c - 4, 420, d, 16, NAVY)]
    s = [(c - 42, 174), (c - 66, 222), (c - 72, 268)]
    a = {"5": [[(c + 34, 174), (c + 70, 218), (c + 30, 152)]], "4": [[(c + 34, 174), (c + 76, 212), (c + 70, 158)]], "3": [[(c + 34, 174), (c + 48, 224), (c + 4, 196)], [(c - 34, 174), (c - 48, 224), (c - 4, 208)]], "2": [[(c + 34, 174), (c + 50, 224), (c + 54, 282)], [(c - 34, 174), (c - 50, 224), (c - 54, 282)]]}[n]
    p += lying(c, 134, ([s] if n in "54" else []) + a, [[(c - 12, 262), (c - 13, 378)], [(c + 12, 262), (c + 13, 378)]] if n in "32" else None)
    if n == "5": p += [circ(c + 24, 136, 9, "none", RED, 3), text(c + 44, 128, "press", 15, RED, "start", True)]
p.append(text(480, 512, "Scores 3 and 2 are signs of serious brain injury. Report either one at once.", 18, RED, bold=True))
save("cns06/cns06_motor.svg", 960, 530, "Motor responses to pressure", "Four outlines of a person lying down, seen from above. Score 5, localizes: the hand comes up above the clavicle to the place pressed. Score 4, normal flexion: the arm bends quickly and the elbow moves away from the body. Score 3, abnormal flexion: the arms bend slowly across the chest, with the thumb tucked in and straight legs. Score 2, extension: the elbows straighten and the arms turn inward beside the body.", p)

# 9. pupils ---------------------------------------------------------------------------------------------------------
p = [text(480, 34, "Pupil size and reaction", 24, bold=True)]
def eye(x, y, mm, s=1.0, k=7.2):
    return [path(f"M{x-74*s},{y} C{x-40*s},{y-46*s} {x+40*s},{y-46*s} {x+74*s},{y} C{x+40*s},{y+42*s} {x-40*s},{y+42*s} {x-74*s},{y} Z", "#FFFFFF", "#6B4A2E", 2.5), circ(x, y, 34 * s, "#8A5A33", "#4E2F17", 2), circ(x, y, mm * k / 2 * s, "#111111", "none", 0), circ(x + 8 * s, y - 9 * s, 3 * s, "#fff", "none", 0)]
for i, mm in enumerate(range(2, 9)):
    x = 80 + i * 133; p += [circ(x, 110, mm * 5, "#111111", "none", 0), text(x, 176, f"{mm} mm", 18, bold=True)]
p += [text(480, 206, "Bigger than life size. Use the gauge on your penlight or chart to measure.", 16, GREY)]
for y, t, a, b, c in ((270, "Equal", 4, 4, G), (390, "Unequal", 3, 7, RED)): pass
for x, t, a, b, c, d in ((20, "Equal and round", 4, 4, G, "Both shrink quickly to light: brisk"), (490, "Unequal", 3, 7.5, RED, "New? Report at once, even if awake")):
    p += [rect(x, 226, 450, 190, "#FFFFFF", c, 12), text(x + 225, 256, t, 19, c, bold=True)] + eye(x + 130, 320, a, 1.15) + eye(x + 320, 320, b, 1.15) + [text(x + 225, 400, d, 17)]
save("cns06/cns06_pupils.svg", 960, 436, "Pupil size and reaction", "A row of black circles shows pupil sizes from 2 to 8 millimetres, drawn larger than life. Below, two pairs of brown eyes: equal, round pupils that shrink quickly to light; and unequal pupils, which must be reported at once if this is new.", p)

# 10. compartment syndrome ------------------------------------------------------------------------------------------
p = [text(480, 34, "Compartment syndrome: do not wait for the late signs", 24, bold=True)]
def leg(x, y, sw):
    o = [circ(x, y, 100, "#E9E6DF", "#8C877B", 3), text(x, y - 112, "cast", 16, GREY), circ(x, y, 84, "#F0C9A4", SKIN2, 2), circ(x, y, 78, "#F6E5C8", "none", 0)]
    r = 1.0 if sw else .86
    for (a, b, rx, ry, rot) in ((-30, -36, 34, 26, 35), (36, -30, 28, 24, -40), (-30, 34, 36, 30, -20), (34, 36, 32, 28, 25)): o.append(ell(x + a, y + b, rx * r * (1.12 if sw else 1), ry * r * (1.12 if sw else 1), "#D98378" if sw else "#E9AFA6", "#8C3B33", 2.5 if sw else 2, rot))
    o += [circ(x - 2, y - 2, 13, BONE, BONE2, 2.5), circ(x + 40, y + 4, 6, BONE, BONE2, 2)]
    o += [circ(x + 4, y + 22, 4 if sw else 7, "#C22D24", "#fff", 1), circ(x - 8, y + 18, 3 if sw else 6, "#2F5FA8", "#fff", 1), circ(x + 12, y + 14, 3.5, "#E3B505", "#6B5500", 1)]
    return o
p += leg(140, 190, False) + leg(370, 190, True) + [text(140, 318, "Normal", 18, G, bold=True), text(140, 342, "Blood flows freely", 16), text(370, 318, "Swollen", 18, RED, bold=True), text(370, 342, ["Pressure squeezes the small", "vessels and the nerve"], 16)]
p += [rect(510, 56, 430, 176, TINT, RED, 12, 3), text(725, 86, "EARLY: act now", 20, RED, bold=True), text(530, 116, ["Pain much worse than the injury explains", "Pain when YOU move the fingers or toes", "Pain medication that no longer works", "Tingling or numbness; a tight, hard limb"], 17, NAVY, "start", lead=1.62),
      rect(510, 246, 430, 130, "#F1F1F1", GREY, 12), text(725, 274, "LATE: damage may be permanent", 19, GREY, bold=True), text(530, 302, ["Pale or cold limb", "Cannot move the fingers or toes", "No pulse"], 17, NAVY, "start", lead=1.5)]
p.append(text(480, 412, "A pulse and a normal capillary refill do NOT rule out compartment syndrome.", 18, RED, bold=True))
save("cns06/cns06_compartment.svg", 960, 430, "Early and late signs of compartment syndrome", "Two cross-sections of a leg in a cast. In the normal leg the vessels are open. In the swollen leg the muscles squeeze the small vessels and the nerve. Early signs, act now: pain much worse than the injury explains, pain when you move the fingers or toes, pain medication that no longer works, tingling or numbness, and a tight, hard limb. Late signs: pale or cold limb, cannot move the fingers or toes, no pulse. A pulse and a normal capillary refill do not rule it out.", p)

# 11. foot pulses ---------------------------------------------------------------------------------------------------
p = [text(480, 34, "Two pulses in the foot", 24, bold=True)]
foot = [(300, 60), (296, 150), (280, 240), (262, 300), (268, 350), (310, 372), (380, 366), (440, 356), (520, 370), (620, 378), (690, 372), (706, 352), (690, 334), (640, 322), (560, 290), (490, 246), (450, 200), (436, 140), (440, 60)]
p.append(path(smooth(foot) + " Z", SKIN, SKIN2, 3))
p += [path("M690,352 C700,344 704,346 705,352", stroke=SKIN2, sw=2), ell(384, 262, 30, 34, "#F3D9BD", SKIN2, 2.5), path("M306,90 C308,180 304,230 296,300", stroke=SKIN2, sw=2, extra='opacity=".6"')]
p += [path("M352,66 C350,160 336,230 340,290 C346,322 390,336 430,338", stroke=RED, sw=5), path("M404,66 C408,150 424,210 470,262 C510,296 560,318 606,336", stroke=RED, sw=5, extra='stroke-dasharray="10 7"')]
p += [circ(338, 272, 13, "#fff", RED, 4), circ(512, 293, 13, "#fff", RED, 4)]
p += [ln(325, 272, 232, 222, NAVY), boxed(20, 160, 214, 102, ["Posterior tibial:", "in the groove behind the", "inner ankle bone"], 17), ln(522, 282, 640, 190, NAVY), boxed(640, 110, 300, 102, ["Dorsalis pedis:", "top of the foot, just to the outer side", "of the big toe's tendon"], 17), text(384, 268, "ankle", 15, "#5A3A1C"), text(600, 420, "Inner side of the foot. The dashed artery runs over the top of the foot.", 17, GREY)]
save("cns06/cns06_foot_pulses.svg", 960, 440, "Where to feel the foot pulses", "Inner side of a foot and ankle. The posterior tibial pulse is in the groove behind the inner ankle bone. The dorsalis pedis pulse is on the top of the foot, just to the outer side of the tendon of the big toe.", p)

# 12. CAM logic -----------------------------------------------------------------------------------------------------
p = [text(480, 34, "How the Confusion Assessment Method puts four features together", 22, bold=True)]
p += [boxed(20, 64, 270, 120, ["1. Sudden or changing", "Started over hours or days,", "or comes and goes"], 17), text(318, 132, "and", 20, RED, bold=True), boxed(346, 64, 250, 120, ["2. Poor attention", "Loses track, cannot", "do a focus task"], 17), text(624, 132, "and", 20, RED, bold=True),
      boxed(652, 52, 288, 66, ["3. Muddled thinking", "rambling, not logical"], 17, TINT, RED), text(796, 140, "or", 19, RED, bold=True), boxed(652, 152, 288, 66, ["4. Changed alertness", "drowsy, or very restless"], 17, TINT, RED)]
p += [arrow(480, 226, 480, 262), rect(150, 268, 660, 62, "#FFFFFF", RED, 12, 3), text(480, 306, "1 and 2, with 3 or 4 = screen is positive: tell the provider today", 19, RED, bold=True), text(480, 364, "A positive screen is not a diagnosis. A quiet, sleepy client can have delirium too.", 17, GREY)]
save("cns06/cns06_cam.svg", 960, 384, "How the Confusion Assessment Method works", "Feature 1, sudden or changing, and feature 2, poor attention, must both be present, with either feature 3, muddled thinking, or feature 4, changed alertness. Then the screen is positive and the provider is told today. A positive screen is not a diagnosis.", p)

# 13. swallowing ----------------------------------------------------------------------------------------------------
p = [text(480, 34, "Before anything goes in the mouth after a stroke", 24, bold=True)]
p += [boxed(300, 56, 360, 54, "Nothing by mouth: no food, fluid or pills", 18, TINT, RED, RED, True, 60), arrow(480, 112, 480, 138), boxed(300, 142, 360, 66, ["Awake, sitting upright, and able", "to follow the screen?"], 18), arrow(298, 175, 222, 175), text(262, 164, "No", 18, RED, bold=True), boxed(20, 142, 200, 66, ["Wait. Stay nothing", "by mouth. Retry."], 17, TINT, RED),
      arrow(480, 210, 480, 240), text(504, 232, "Yes", 18, G, "start", True), boxed(270, 244, 420, 66, ["Trained staff use the agency's", "validated screening tool"], 18), arrow(380, 312, 250, 356), arrow(580, 312, 710, 356, RED), text(292, 328, "Pass", 18, G, "end", True), text(668, 328, "Any sign of trouble", 18, RED, "start", True)]
p += [boxed(20, 360, 430, 92, ["Tell the provider. Diet as ordered.", "Watch the first meal, and screen again", "if the client changes."], 17, "#EAF3EC", G), boxed(510, 360, 430, 92, ["Stop. Stay nothing by mouth.", "Tell the provider. Refer to speech-language", "pathology. Ask about other routes for pills."], 17, TINT, RED)]
save("cns06/cns06_swallow.svg", 960, 470, "Swallowing screen after a stroke", "Flow chart. Start with nothing by mouth. If the client is not awake, upright and able to follow the screen, wait and stay nothing by mouth. If yes, trained staff use the agency's validated tool. Pass: tell the provider, give the diet as ordered, watch the first meal, and screen again if the client changes. Any sign of trouble: stop, stay nothing by mouth, tell the provider, refer to speech-language pathology, and ask about other routes for pills.", p)
