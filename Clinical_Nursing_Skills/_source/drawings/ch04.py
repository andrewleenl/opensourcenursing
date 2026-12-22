"""Original drawings for Chapter 4: python drawings\\ch04.py"""
from svgkit import *

SKIN, SKINL, PILLOW, BED, SOIL, BLUE, OK = "#8D5A3B", "#5E3A25", "#FFFFFF", "#D5DEE8", "#B98A5A", "#5B8DB8", "#EAF3EE"

def path(d, fill="none", stroke=NAVY, sw=3, extra=""): return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def ell(cx, cy, rx, ry, fill=SKIN, stroke=SKINL, sw=3, extra=""): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'
def line(x1, y1, x2, y2, c=NAVY, sw=3, dash=""): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
def num(x, y, n, c=NAVY): return f'<circle cx="{x}" cy="{y}" r="16" fill="{c}"/>' + text(x, y + 6, str(n), 18, "#ffffff", bold=True)

# 1. order of the bed bath
p = [text(480, 36, "Bed bath: wash from clean to less clean", 24, bold=True)]
# simple figure seen from the front
p += [ell(190, 112, 34, 42), path("M150,165 q40,-14 80,0 l30,18 l22,150 l-26,4 l-18,-104 l4,120 h-104 l4,-120 l-18,104 l-26,-4 l22,-150 z", SKIN, SKINL),
      path("M138,353 h104 l-8,180 h-36 l-8,-130 l-8,130 h-36 z", SKIN, SKINL), path("M136,300 h108 v66 h-108 z", "#FFFFFF", NAVY, 2)]
pts = [(190, 112, 1), (262, 250, 2), (190, 205, 3), (190, 258, 4), (165, 460, 5), (190, 332, 7)]
p += [num(x, y, n) for x, y, n in pts]
rows = [("1", "Eyes (water only), face, ears and neck"), ("2", "Arms, underarms and hands"), ("3", "Chest, and under the breasts"), ("4", "Abdomen, and any skin folds"),
        ("5", "Legs and feet, and between the toes"), ("6", "Back, with the client on their side"), ("7", "Genital area, then buttocks and anal area LAST")]
y = 78
for n, s in rows:
    last = n == "7"
    p += [rect(340, y, 580, 46, TINT if last else PALE, RED if last else NAVY), num(366, y + 23, n, RED if last else NAVY), text(396, y + 29, s, 18, RED if last else NAVY, "start", True)]
    y += 56
p += [rect(340, y + 6, 580, 68, OK, GREEN), text(630, y + 34, "Fresh water, cloth and towel before step 7,", 18, GREEN, bold=True), text(630, y + 58, "and any time the water is cool, soapy or soiled", 18, GREEN, bold=True)]
save("cns04/cns04_bath_order.svg", 960, 560, "Order of washing in a bed bath", "A simple drawing of a person with numbered areas. The order is: eyes, face, ears and neck; arms, underarms and hands; chest; abdomen; legs and feet; back; and last, the genital area, buttocks and anal area. Change the water, cloth and towel before the last step, and whenever the water is cool, soapy or soiled.", p)

# 2. eye wiping
def eye(cx, cy, inner_left, label, cloth):
    s = -1 if inner_left else 1     # side of the inner corner
    q = [path(f"M{cx-120},{cy} Q{cx},{cy-85} {cx+120},{cy} Q{cx},{cy+75} {cx-120},{cy} z", "#FFFFFF", SKINL, 4), ell(cx, cy - 2, 36, 36, "#4A3020", "#2B1B10"), ell(cx, cy - 2, 15, 15, "#111111", "#111111")]
    x1, x2 = cx + s * 125, cx - s * 135
    q += [arrow(x1, cy + 70, x2, cy + 70, GREEN, 5), text(x1, cy + 104, "inner corner", 17, bold=True), text(x2, cy + 104, "outer corner", 17, bold=True), text(cx, cy + 134, cloth, 17, GREEN, bold=True), text(cx, cy - 78, label, 19, bold=True)]
    return q
p = [text(480, 36, "Wipe each eye once, from the inner corner to the outer corner", 24, bold=True)] + eye(240, 170, False, "Right eye", "Cloth section 1") + eye(720, 170, True, "Left eye", "Cloth section 2")
p += [path("M470,120 q-16,70 -22,100 q10,22 32,22 q22,0 32,-22 q-6,-30 -22,-100", "none", SKINL, 3), text(480, 300, "nose", 17, GREY),
      text(480, 348, "Water only, no soap. Use a clean section of cloth for every stroke.", 19, bold=True)]
save("cns04/cns04_eye_wipe.svg", 960, 370, "Cleaning the eyes", "Two eyes with the nose between them. An arrow under each eye goes from the inner corner, beside the nose, to the outer corner. A different section of cloth is used for each eye. Use water only, no soap.", p)

# 3. perineal care: direction and cloth sections (no anatomy drawn)
p = [text(480, 36, "Perineal care: one stroke, one clean section of cloth", 24, bold=True),
     boxed(40, 70, 260, 84, ["FRONT", "urethra (cleanest)"], 19, OK, GREEN, GREEN, True), boxed(350, 70, 260, 84, ["MIDDLE", "skin and skin folds"], 19, PALE, NAVY, NAVY, True), boxed(660, 70, 260, 84, ["BACK", "anal area (last)"], 19, TINT, RED, RED, True),
     arrow(70, 188, 890, 188, GREEN, 6), text(480, 222, "Always wipe in this direction. Never wipe back toward the urethra.", 19, GREEN, bold=True)]
p += [rect(60, 262, 210, 210, "#F7F2E6", NAVY, 6), line(165, 262, 165, 472, NAVY, 2, "8 6"), line(60, 367, 270, 367, NAVY, 2, "8 6")]
p += [num(112, 314, 1), num(218, 314, 2), num(112, 420, 3), num(218, 420, 4), text(165, 500, "One cloth folded: 4 clean sections", 17, bold=True)]
p += [text(320, 290, "Each stroke uses a section that has not touched the skin.", 18, anchor="start"), text(320, 326, "When every section is used, take a new cloth.", 18, anchor="start"),
      text(320, 362, "Never put a used cloth back in the clean water.", 18, RED, "start", True), text(320, 410, "Foreskin: if it moves back easily, draw it back, wash,", 18, anchor="start", bold=True), text(320, 436, "rinse and dry, then ALWAYS slide it forward again.", 18, anchor="start", bold=True),
      text(320, 472, "Never force it. Do not retract a young child's foreskin.", 18, RED, "start", True)]
save("cns04/cns04_peri_direction.svg", 960, 520, "Direction of perineal care", "A diagram without anatomy. Three boxes show front, the urethra; middle, the skin and skin folds; and back, the anal area. A long arrow goes from front to back. A washcloth folded into four sections is numbered 1 to 4, one section for each stroke. The foreskin is always slid forward again after washing, and is never forced.", p)

# 4. brushing angle
p = [text(480, 36, "Brush where the tooth meets the gum", 24, bold=True)]
p += [path("M120,90 h260 v120 q-30,-26 -62,-26 q-34,0 -68,28 q-34,-28 -68,-28 q-34,0 -62,26 z", "#E39A97", "#9A4D4A"), path("M192,190 q58,-34 116,0 q16,66 -4,118 q-24,20 -54,2 q-30,18 -54,-2 q-20,-52 -4,-118 z", "#FFFFFF", "#8A8A8A")]
p += ['<g transform="rotate(45 312 196)">', f'<rect x="322" y="176" width="46" height="40" fill="{BLUE}" stroke="{NAVY}" stroke-width="2"/>', f'<rect x="368" y="168" width="22" height="56" rx="6" fill="#FFFFFF" stroke="{NAVY}" stroke-width="3"/>', "</g>"]
p += [line(312, 196, 312, 330, RED, 2, "7 6"), line(312, 196, 400, 284, RED, 2, "7 6"), text(330, 300, "45°", 18, RED, bold=True)]
p = [p[0]] + p[1:]
p += [text(250, 130, "gum", 18, "#5A1F1D", bold=True), text(250, 262, "tooth", 18, GREY, bold=True), text(440, 100, "Bristles point toward the gum line,", 18, RED, "start", True), text(440, 126, "at about 45 degrees", 18, RED, "start", True)]
for i, s in enumerate(["1. Outside: small, gentle strokes, 1 or 2 teeth at a time", "2. Inside: upper and lower teeth", "3. Chewing surfaces: back and forth", "4. Tongue: gently, from back to front", "5. Rinse or suction, then moisturize the lips"]):
    p.append(text(440, 180 + i * 34, s, 17, anchor="start"))
save("cns04/cns04_brush_angle.svg", 960, 370, "Toothbrush angle", "A toothbrush is held against the gum line of one tooth, with the bristles pointing toward the gum at about 45 degrees. The order is outside surfaces, inside surfaces, chewing surfaces, tongue, then rinse or suction and moisturize the lips.", p)

# 5. mouth care for an unconscious client: face on its side on a pillow
p = [text(480, 36, "Unconscious client: on the side, so that fluid runs out", 24, bold=True),
     rect(40, 330, 560, 60, BED, NAVY, 8), path("M70,330 q10,-46 60,-46 h300 q50,0 60,46 z", "#FFFFFF", NAVY, 3),
     path("M110,310 q-10,-70 40,-110 q90,-56 210,-30 q90,20 104,76 q6,60 -60,82 q-160,30 -294,-18 z", SKIN, SKINL, 3)]
# face lying on its left side: top of head at left, chin at right
p += [path("M110,310 q-10,-70 40,-110 q40,-26 84,-34 q-34,60 -30,158 q-60,0 -94,-14 z", "#2B1B10", "#2B1B10", 2),
      path("M262,206 q8,16 0,32", "none", "#2B1B10", 5), path("M262,262 q8,16 0,32", "none", "#2B1B10", 5), path("M318,236 q26,8 24,16 q2,10 -22,12", "none", SKINL, 4),
      path("M392,222 q22,30 4,66 q-18,-30 -4,-66 z", "#5A1F1D", SKINL, 3)]
# basin and towel, suction
p += [path("M352,316 h150 q4,36 -30,38 h-92 q-32,-2 -28,-38 z", "#C9D6E2", NAVY, 3), path("M420,296 q8,12 0,18 q-8,-6 0,-18 z", BLUE, BLUE, 1),
      path("M400,274 C440,230 480,180 560,150", "none", GREEN, 8), path("M560,150 q40,-12 60,20", "none", GREEN, 5),
      text(500, 132, "suction tip in the lower cheek", 17, GREEN, "start", True),
      text(60, 92, "prop the mouth open, never with your fingers", 17, anchor="start", bold=True), arrow(330, 102, 388, 222),
      text(330, 420, "towel and basin under the cheek and chin", 17, bold=True), arrow(400, 404, 420, 360)]
for i, s in enumerate(["Suction on and tested before you start", "Side-lying, face tilted down", "Head of bed raised, if allowed", "Small amounts of water only", "Brush, then suction the pooled fluid", "Stop if coughing, gurgling or a drop", "in oxygen saturation: suction, then", "call for help"]):
    p.append(text(640, 200 + i * 30, ("• " if i < 6 else "   ") + s, 17, RED if i > 4 else NAVY, "start", i > 4))
save("cns04/cns04_mouth_unconscious.svg", 960, 440, "Mouth care for an unconscious client", "A drawn face lies on its side on a pillow, so that the mouth points to the side and down. A towel and basin are under the cheek and chin, and a suction tip sits in the lower cheek where fluid pools. A mouth prop is used, never fingers. Suction is tested before starting, and only small amounts of water are used.", p)

# 6. mitred corner
p = [text(480, 34, "Mitred corner in four moves", 24, bold=True)]
def mat(x): return path(f"M{x},110 l70,-34 h116 v70 l-70,40 h-116 z", "#FFFFFF", NAVY, 2) + path(f"M{x},110 h116 v76 h-116 z", BED, NAVY, 2) + path(f"M{x+116},110 l70,-34 v70 l-70,40 z", "#BFCBD8", NAVY, 2)
X = [30, 265, 500, 735]
p += [mat(x) for x in X]
S = "#F3C9A5"
p += [path("M30,110 l70,-34 h116 l-70,34 z", S, SOIL, 2), path("M30,110 h116 v30 h-116 z", S, SOIL, 2), path("M146,110 l70,-34 v100 l-70,44 z", S, SOIL, 2),
      path("M265,110 l70,-34 h116 l-70,34 z", S, SOIL, 2), path("M265,110 h116 v30 h-116 z", S, SOIL, 2), path("M381,110 l62,-30 l-30,-30 z", "#E2A873", SOIL, 2), arrow(430, 150, 420, 70, RED),
      path("M500,110 l70,-34 h116 l-70,34 z", S, SOIL, 2), path("M500,110 h116 v30 h-116 z", S, SOIL, 2), path("M616,110 l28,-40 l42,6 z", "#E2A873", SOIL, 2), path("M616,110 l20,-10 v86 l-20,10 z", S, SOIL, 2), arrow(664, 196, 630, 176, RED),
      path("M735,110 l70,-34 h116 l-70,34 z", S, SOIL, 2), path("M735,110 h116 v30 h-116 z", S, SOIL, 2), path("M851,110 l70,-34 v70 l-70,40 z", S, SOIL, 2), line(851, 110, 900, 158, NAVY, 3)]
T = [["1. Tuck the sheet under", "the foot of the mattress.", "Let the side hang."], ["2. Lift the side edge, about", "30 to 45 cm from the foot,", "and lay it on the bed."], ["3. Tuck in the part that", "still hangs below", "the mattress."], ["4. Bring the fold down", "at an angle and tuck it in.", "Smooth out wrinkles."]]
p += [text(x + 100, 262, t, 16) for x, t in zip(X, T)]
save("cns04/cns04_mitred_corner.svg", 960, 320, "Making a mitred corner", "Four small drawings of the corner of a mattress. 1: the sheet is tucked under the foot of the mattress and the side hangs. 2: the side edge is lifted and laid on the bed as a triangle. 3: the part still hanging is tucked in. 4: the fold is brought down at an angle and tucked in.", p)

# 7. occupied bed: rolls of linen, seen from the foot of the bed
p = [text(480, 36, "Occupied bed, seen from the foot: the soiled side stays inside the roll", 23, bold=True), rect(120, 300, 720, 70, BED, NAVY, 8), text(480, 342, "mattress", 18, GREY),
     path("M800,296 H560", "none", SOIL, 9), path("M140,296 H520", "none", GREEN, 9),
     ell(690, 215, 72, 72), ell(690, 215, 16, 16, "#FFFFFF", SKINL), text(690, 106, ["client on their side,", "facing the raised rail"], 17, bold=True),
     path("M590,290 a26,26 0 1 1 1,0 M590,278 a14,14 0 1 1 1,0", "#EFD9BF", SOIL, 5), path("M524,290 a22,22 0 1 1 1,0 M524,280 a11,11 0 1 1 1,0", OK, GREEN, 5),
     line(862, 160, 862, 372, NAVY, 8), text(900, 150, "rail up", 17, bold=True),
     text(300, 180, ["1. Roll the used linen away from you,", "soiled side in, against the client's back."], 18, SOIL and "#7A4E1F", bold=True), arrow(430, 206, 568, 258),
     text(270, 252, ["2. Lay the clean linen, rolled up, beside it."], 18, GREEN, bold=True), arrow(440, 262, 500, 272, GREEN),
     text(480, 410, "3. The client rolls over both rolls toward you. Raise the rail, go to the other side, remove the used linen,", 17), text(480, 434, "change your gloves, and pull the clean linen through. Keep clean and used linen from touching.", 17)]
save("cns04/cns04_occupied_roll.svg", 960, 455, "Changing the linen under a client", "The bed is seen from the foot end. The client lies on their side facing a raised rail. The used linen is rolled with the soiled side in, against the client's back. The clean linen lies rolled beside it. The client then rolls over both rolls, the nurse removes the used linen from the other side, changes gloves, and pulls the clean linen through.", p)

# 8. 30 degree tilt
def body(cx, cy, ang, hot):
    q = [f'<g transform="rotate({ang} {cx} {cy})">', ell(cx, cy, 96, 56), f'<circle cx="{cx}" cy="{cy+38}" r="11" fill="{RED if hot=="s" else "#FFFFFF"}" stroke="{SKINL}" stroke-width="2"/>']
    for sx in (-78, 78): q.append(f'<circle cx="{cx+sx}" cy="{cy+6}" r="11" fill="{RED if hot=="h" and sx<0 else "#FFFFFF"}" stroke="{SKINL}" stroke-width="2"/>')
    return q + ["</g>"]
p = [text(480, 36, "Tilt about 30 degrees: off the tailbone, and off the hip bone", 24, bold=True)]
for x, t, c in ((165, "Flat on the back", RED), (480, "Tilted about 30 degrees", GREEN), (795, "Flat on the side, 90 degrees", RED)):
    p += [rect(x - 140, 60, 280, 352, OK if c == GREEN else "#FFFFFF", c), text(x, 90, t, 19, c, bold=True), rect(x - 125, 306, 250, 26, BED, NAVY, 5)]
p += body(165, 250, 0, "s") + [path("M480,306 L590,306 L590,232 z", "#FFFFFF", NAVY, 3)] + body(470, 237, -30, "") + body(795, 210, -90, "h")
p += [text(165, 360, ["Weight on the sacrum", "(tailbone)"], 18, RED, bold=True), text(480, 360, ["Weight on the buttock,", "held by a wedge or pillow"], 18, GREEN, bold=True), text(795, 360, ["Weight on the hip bone", "(greater trochanter)"], 18, RED, bold=True),
      text(480, 438, "The body is seen from the foot of the bed. Circles show the sacrum and the hip bones. Red means a bone is taking the weight.", 16, GREY)]
save("cns04/cns04_tilt30.svg", 960, 456, "The 30-degree tilt", "Three cross-sections of a body on a mattress, seen from the foot of the bed. Flat on the back, the weight is on the sacrum. Tilted about 30 degrees with a wedge, the weight is on the buttock muscle. Flat on the side at 90 degrees, the weight is on the hip bone.", p)

# 9. floating the heels
p = [text(480, 36, "Float the heels: nothing touches the heel", 24, bold=True)]
def leg(x, ok):
    q = [rect(x, 250, 430, 30, BED, NAVY, 5)]
    if ok: q.append(path(f"M{x+76},250 q-10,-62 30,-66 h184 q38,6 28,66 z", "#FFFFFF", NAVY, 3))
    else: q.append(path(f"M{x+258},250 q-4,-34 22,-36 h46 q24,4 20,36 z", "#FFFFFF", NAVY, 3))
    # leg: knee at left, foot at right
    q.append(path(f"M{x},164 q40,-34 90,-20 q120,0 240,18 q16,-60 36,-64 q26,2 22,34 q-6,60 -2,74 q-6,20 -34,14 q-14,-6 -20,-24 q-120,0 -232,-12 q-60,6 -100,22 z" if ok else
                  f"M{x},176 q40,-30 90,-14 q120,4 240,22 q16,-60 36,-64 q26,2 22,34 q-6,60 -2,76 q-6,22 -34,16 q-16,-6 -24,-28 q-120,4 -236,14 q-60,10 -92,14 z", SKIN, SKINL, 3))
    return q
p += leg(30, True) + leg(500, False)
p += [text(245, 80, "Pillow lengthwise under the whole calf", 18, GREEN, bold=True), text(715, 80, "Pillow only behind the ankle", 18, RED, bold=True),
      text(245, 318, ["Heel hangs free. The calf carries the weight.", "Knee slightly bent, 5 to 10 degrees."], 17, GREEN, bold=True), text(715, 318, ["Presses on the Achilles tendon,", "and the knee is left straight."], 17, RED, bold=True),
      arrow(462, 130, 402, 236, GREEN), text(458, 122, "space", 17, GREEN, bold=True), arrow(650, 130, 800, 226, RED), text(640, 122, "pressure", 17, RED, bold=True)]
save("cns04/cns04_float_heels.svg", 960, 360, "Floating the heels", "Two drawings of a lower leg on a mattress. On the left, a pillow lies lengthwise under the whole calf, the knee is slightly bent, and the heel hangs free. On the right, a small pillow is only behind the ankle, so that it presses on the Achilles tendon.", p)

# 10. Braden Scale bands
p = [text(480, 36, "Braden Scale: the lower the score, the higher the risk", 24, bold=True)]
bands = [(6, 9, "Very high", "#8C1D18", "#FFFFFF"), (10, 12, "High", RED, "#FFFFFF"), (13, 14, "Moderate", "#F2B8A0", "#3A1A12"), (15, 18, "At risk", "#FBE3C8", "#3A1A12"), (19, 23, "Usually low risk", "#DCEBE1", "#1E4A34")]
u = 880 / 18
for a, b, s, f, c in bands:
    x = 40 + (a - 6) * u; w = (b - a + 1) * u
    p += [f'<rect x="{x:.1f}" y="70" width="{w:.1f}" height="86" fill="{f}" stroke="#FFFFFF" stroke-width="3"/>', text(round(x + w / 2), 106, s, 18, c, bold=True), text(round(x + w / 2), 136, f"{a} to {b}", 18, c, bold=True)]
subs = [("Sensory perception", "1 to 4"), ("Moisture", "1 to 4"), ("Activity", "1 to 4"), ("Mobility", "1 to 4"), ("Nutrition", "1 to 4"), ("Friction and shear", "1 to 3")]
for i, (s, r) in enumerate(subs):
    x = 40 + i * 148
    p.append(boxed(x, 190, 140, 84, (["Sensory", "perception"] if i == 0 else ["Friction", "and shear"] if i == 5 else [s]) + [r], 17, PALE, NAVY, NAVY, True))
p += [text(480, 306, "Add the six parts. The total is from 6 to 23.", 18, bold=True), rect(40, 326, 880, 72, OK, GREEN),
      text(480, 354, "Then look at each part. A low part tells you what to do, whatever the total:", 18, GREEN, bold=True), text(480, 382, "low mobility means turn, high moisture means protect the skin, poor nutrition means refer.", 18, GREEN, bold=True)]
save("cns04/cns04_braden.svg", 960, 415, "Braden Scale scores", "A scale from 6 to 23. Very high risk is 6 to 9, high is 10 to 12, moderate is 13 to 14, at risk is 15 to 18, and 19 to 23 is usually low risk. Six parts are added: sensory perception, moisture, activity, mobility and nutrition, each scored 1 to 4, and friction and shear, scored 1 to 3. A low score in any part needs action whatever the total.", p)
