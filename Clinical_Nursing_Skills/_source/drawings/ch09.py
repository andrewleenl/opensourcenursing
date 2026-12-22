"""Original drawings for Chapter 9: python drawings\\ch09.py"""
from svgkit import *

SKIN, SKINL, BED, OK, URINE, ORGAN, ORGANL, CATH, BONE, DARK = "#D9A985", "#8A5A3C", "#D5DEE8", "#EAF3EE", "#F3D36B", "#F4C9C4", "#9C4A44", "#E8B23A", "#EFE6D2", "#2B2B2B"

def path(d, fill="none", stroke=NAVY, sw=3, extra=""): return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def ell(cx, cy, rx, ry, fill=SKIN, stroke=SKINL, sw=3, extra=""): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'
def line(x1, y1, x2, y2, c=NAVY, sw=3, dash=""): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
def num(x, y, n, c=NAVY): return f'<circle cx="{x}" cy="{y}" r="16" fill="{c}"/>' + text(x, y + 6, str(n), 18, "#ffffff", bold=True)
def tick(x, y, c=GREEN): return f'<circle cx="{x}" cy="{y}" r="17" fill="{c}"/>' + path(f"M{x-8},{y} l6,7 l11,-14", "none", "#ffffff", 4)
def cross(x, y, c=RED): return f'<circle cx="{x}" cy="{y}" r="17" fill="{c}"/>' + path(f"M{x-7},{y-7} l14,14 M{x+7},{y-7} l-14,14", "none", "#ffffff", 4)

# 1. bedpan: which end goes under the client
p = [text(480, 34, "Which end of the pan goes under the buttocks?", 24, bold=True)]
for x0, name in ((30, "Regular bedpan"), (500, "Fracture (slipper) pan")):
    p += [rect(x0, 56, 430, 250, "#ffffff", NAVY), text(x0 + 215, 86, name, 20, bold=True), rect(x0 + 15, 218, 400, 22, BED, GREY, 4)]
    p += [text(x0 + 60, 264, "Head of bed", 16, GREY), text(x0 + 372, 264, "Foot of bed", 16, GREY)]
p += [path("M130,216 q-6,-58 34,-58 h150 q26,0 24,30 l-4,28 z", "#EEF1F4", NAVY, 4), path("M150,160 q80,34 180,20", "none", NAVY, 3),
      arrow(150, 118, 150, 152, GREEN, 4), text(150, 112, "wide, rounded shelf", 16, GREEN, bold=True), text(345, 148, "narrow, open end", 16, GREY),
      text(245, 292, "Rounded shelf under the buttocks", 17, GREEN, bold=True)]
p += [path("M575,216 l6,-10 q120,-14 190,-60 q40,-6 44,24 l2,46 z", "#EEF1F4", NAVY, 4), path("M815,168 h38 q8,0 8,8 q0,8 -8,8 h-36", "#EEF1F4", NAVY, 4),
      arrow(590, 152, 590, 196, GREEN, 4), text(600, 142, "thin, flat end", 16, GREEN, bold=True), text(835, 140, "deep end, handle", 16, GREY),
      text(715, 292, "Flat end under the buttocks, handle to the feet", 17, GREEN, bold=True)]
p += [text(480, 344, "Use a fracture pan when the client cannot lift the hips, or after back or hip surgery.", 18, bold=True),
      text(480, 374, "Never push a pan under the client. Roll the client onto it, or have them lift.", 18, RED, bold=True)]
save("cns09/cns09_bedpan_place.svg", 960, 400, "Placing a regular bedpan and a fracture pan", "Side views of two pans on a mattress. The regular bedpan has its wide, rounded shelf toward the head of the bed, under the buttocks. The fracture pan has its thin, flat end toward the head of the bed, under the buttocks, and its handle toward the feet. Use a fracture pan when the client cannot lift the hips. Never push a pan under the client.", p)

# 2. bladder scan: probe position and screen
p = [text(480, 34, "Bladder scan: where to put the probe, and what to look for", 24, bold=True), rect(30, 56, 520, 350, "#ffffff", NAVY), text(290, 86, "Side view, client lying on their back", 18, bold=True)]
p += [path("M40,220 C120,206 200,200 280,204 C350,208 396,222 440,250 C470,268 500,276 540,280 L540,392 L40,392 z", SKIN, SKINL, 3),
      ell(366, 322, 80, 44, URINE, ORGANL, 5), text(366, 328, "bladder", 17, bold=True), ell(470, 294, 18, 26, BONE, GREY, 3), text(492, 346, "pubic bone", 16, bold=True),
      text(88, 374, "to the head", 16, GREY), text(500, 240, "to the feet", 16, GREY)]
p += [f'<g transform="rotate(-28 356 196)">' + rect(336, 118, 40, 76, "#5B7FA6", NAVY, 8) + path("M336,190 q20,22 40,0 z", "#A9C2DC", NAVY, 2) + "</g>",
      path("M368,214 L304,296 M374,214 L428,296", "none", NAVY, 2, 'stroke-dasharray="7 6"'), path("M366,212 q10,14 24,8", "none", "#7FB3C8", 8), line(384, 236, 452, 236, RED, 3), line(384, 228, 384, 244, RED, 3), line(452, 228, 452, 244, RED, 3),
      text(424, 190, "about 3 cm", 17, RED, "start", True), text(150, 130, ["Gel, then probe in the", "midline, angled down", "toward the bladder"], 17)]
for x0, dx, gt, lab, sub, c in ((576, 0, "412 mL", "Centred", "Dark bladder in the middle", GREEN), (576, 46, ">412 mL", "Cut off: aim again", "True volume is larger", RED)):
    y0 = 56 if c == GREEN else 236
    p += [rect(x0, y0, 354, 170, OK if c == GREEN else TINT, c), f'<clipPath id="c{y0}"><path d="M{x0+86},{y0+14} L{x0+166},{y0+150} L{x0+6},{y0+150} z"/></clipPath>', path(f"M{x0+86},{y0+14} L{x0+166},{y0+150} L{x0+6},{y0+150} z", "#8B929A", DARK, 2),
          f'<g clip-path="url(#c{y0})">' + ell(x0 + 86 + dx, y0 + 98, 34, 26, "#111111", "#E8E8E8", 2) + "</g>", line(x0 + 86, y0 + 30, x0 + 86, y0 + 148, "#7FE08A", 2),
          (tick if c == GREEN else cross)(x0 + 196, y0 + 34, c), text(x0 + 222, y0 + 41, lab, 17, c, "start", True) if c == GREEN else text(x0 + 222, y0 + 41, "Cut off", 17, c, "start", True),
          text(x0 + 180, y0 + 84, gt, 24, anchor="start", bold=True), text(x0 + 180, y0 + 118, ["Dark bladder in", "the middle"] if c == GREEN else ["True volume is larger.", "Aim again and rescan."], 16, anchor="start")]
p += [text(480, 440, "Hold the probe still while it scans. Take 2 or 3 readings. Aim for the largest dark area.", 18, bold=True)]
save("cns09/cns09_scan_probe.svg", 960, 464, "Bladder scan technique", "Left: side view of the lower abdomen. The probe sits in the midline about 3 centimetres above the pubic bone, with gel, angled down toward the bladder. Right: two screens. In the first the dark bladder is centred and the reading of 412 millilitres can be accepted. In the second the bladder is cut off and the reading shows a greater than sign, so the true volume is larger and the scan is repeated.", p)

# 3. bladder scan decision
p = [text(480, 34, "What to do with the bladder scan volume (adult inpatient, unless ordered otherwise)", 21, bold=True),
     boxed(210, 54, 540, 62, ["Any retention symptoms?", "pain, fullness, urge but cannot void, leaking, small voids"], 17, PALE, NAVY, NAVY, True),
     arrow(340, 116, 240, 150), arrow(620, 116, 720, 150), text(246, 138, "Yes", 18, bold=True), text(714, 138, "No", 18, bold=True)]
def col(x, head, rows):
    q = [boxed(x, 154, 420, 42, [head], 18, "#ffffff", NAVY, NAVY, True)]
    y = 206
    for a, b, fill, c, h in rows:
        q += [rect(x, y, 420, h, fill, c), text(x + 16, y + h / 2 + 7, a, 18, c, "start", True), text(x + 172, y + h / 2 + 7 - (len(b) - 1) * 11, b, 16, NAVY, "start")]
        y += h + 10
    return q
p += col(30, "Scan now", [("300 mL or more", ["Intermittent catheterization,", "as ordered"], TINT, RED, 66), ("Under 300 mL", ["Look for another cause", "of the symptoms. Scan again."], OK, GREEN, 66)])
p += col(510, "Scan from 3 hours after the last void", [("500 mL or more", ["Intermittent catheterization,", "as ordered"], TINT, RED, 66), ("300 to 499 mL", ["Help the client to void.", "Scan again soon."], PALE, NAVY, 66), ("Under 300 mL", ["Keep watching. Is the client", "drinking enough?"], OK, GREEN, 66)])
p += [rect(30, 372, 420, 62, "#FFF6E0", "#8A5A00"), text(240, 397, "Urine output under 35 mL/h:", 17, "#6B4500", bold=True), text(240, 421, "call the prescriber. This is not retention.", 17, "#6B4500", bold=True),
      text(480, 468, "Follow the order or directive when it gives different volumes. Your agency's numbers may differ.", 17, bold=True)]
save("cns09/cns09_scan_decide.svg", 960, 488, "Using a bladder scan volume", "A decision chart. If the client has symptoms of retention, scan now. At 300 millilitres or more, do intermittent catheterization as ordered. Under 300, look for another cause and scan again. If there are no symptoms, scan from 3 hours after the last void. At 500 or more, do intermittent catheterization as ordered. From 300 to 499, help the client to void and scan again soon. Under 300, keep watching. If urine output is under 35 millilitres an hour, call the prescriber. Orders and agency numbers may differ.", p)

# 4. female landmarks: cleaning order and catheter left in the vagina
p = [text(480, 34, "Female landmarks: cleaning order, and finding the urethra", 24, bold=True)]
def vulva(cx, top):
    return [ell(cx, top + 130, 104, 138, SKIN, SKINL, 3), ell(cx, top + 130, 62, 108, ORGAN, ORGANL, 3), ell(cx, top + 130, 40, 92, "#F9DEDB", ORGANL, 2), ell(cx, top + 48, 7, 9, ORGAN, ORGANL, 3), ell(cx, top + 100, 6, 7, "#6E2A26", ORGANL, 2), ell(cx, top + 168, 18, 30, "#7A332E", ORGANL, 3)]
p += [rect(20, 54, 450, 384, "#ffffff", NAVY), text(245, 82, "1. Clean: three swabs, one stroke each", 19, bold=True)] + vulva(220, 100)
p += [arrow(172, 150, 172, 290, NAVY, 6), arrow(268, 150, 268, 290, NAVY, 6), arrow(220, 160, 220, 238, GREEN, 6), num(172, 134, 1), num(268, 134, 2), num(220, 134, 3, GREEN),
      text(350, 150, "top (front)", 16, GREY, "start"), text(350, 340, "toward the anus", 16, GREY, "start"), text(350, 216, ["Last swab:", "straight over", "the urethral", "opening"], 16, GREEN, "start", True), text(245, 404, "Front to back. Never use a swab twice.", 17, RED, bold=True)]
p += [rect(490, 54, 450, 384, "#ffffff", NAVY), text(715, 82, "2. No urine? You may be in the vagina", 19, bold=True)] + vulva(640, 100)
p += [path("M640,266 C650,300 700,330 760,330", "none", CATH, 11), path("M640,266 C650,300 700,330 760,330", "none", "#8A5A00", 1.5), path("M640,200 C700,180 740,190 790,180", "none", "#5B9BD5", 11),
      text(800, 336, ["First catheter:", "leave it in as", "a marker"], 16, "#6B4500", "start", True), text(800, 168, ["New sterile", "catheter goes", "in just above"], 16, NAVY, "start", True), text(745, 130, "urethral opening", 16, NAVY, "start"), line(650, 199, 742, 134, NAVY, 2),
      text(715, 404, "Never reuse the catheter that was in the vagina.", 17, RED, bold=True)]
save("cns09/cns09_female_land.svg", 960, 456, "Cleaning and finding the female urethra", "Two simple front views. Left: clean from front to back with three swabs, first one side, then the other side, then straight down over the urethral opening. Right: if no urine comes, the catheter may be in the vagina. Leave it in place as a marker, and insert a new sterile catheter into the urethral opening just above it. Never reuse the catheter that was in the vagina.", p)

# 5. male: balloon in the urethra or in the bladder
p = [text(480, 34, "Why a catheter in a penis goes in to the Y before the balloon is filled", 23, bold=True)]
def male(x0, good):
    c = GREEN if good else RED
    q = [rect(x0, 54, 450, 388, OK if good else TINT, c), (tick if good else cross)(x0 + 34, 84, c), text(x0 + 62, 91, "Right: advanced to the Y" if good else "Wrong: urine seen, balloon filled here", 18, c, "start", True)]
    bx, by = x0 + 130, 190
    q += [ell(bx, by, 92, 66, URINE, ORGANL, 6), text(bx, by - 18, "bladder", 17, bold=True), path(f"M{bx-34},{by+66} h68 l-10,56 h-48 z", ORGAN, ORGANL, 3), text(bx - 48, by + 108, "prostate", 16, anchor="end")]
    # urethra channel: down through the prostate, then forward to the tip
    ur = f"M{bx},{by+60} V{by+150} Q{bx},{by+188} {bx+40},{by+188} H{x0+320}"
    q += [path(ur, "none", ORGANL, 24), path(ur, "none", "#F9DEDB", 18)]
    if good:
        q += [path(f"M{bx},{by+20} V{by+150} Q{bx},{by+188} {bx+40},{by+188} H{x0+346}", "none", CATH, 9), ell(bx, by + 42, 22, 17, "#CFE5F5", NAVY, 3), path(f"M{x0+344},{by+188} l28,-18 M{x0+344},{by+188} l34,6", "none", CATH, 10),
              text(x0 + 300, by + 8, ["Balloon is", "inside the bladder"], 17, c, bold=True), line(x0 + 228, by + 12, bx + 26, by + 38, NAVY, 2), text(x0 + 366, by + 130, ["Y (bifurcation)", "is at the tip"], 16, bold=True)]
    else:
        q += [path(f"M{bx},{by+50} V{by+150} Q{bx},{by+188} {bx+40},{by+188} H{x0+420}", "none", CATH, 9), ell(bx, by + 94, 21, 20, "#CFE5F5", RED, 4), text(x0 + 316, by + 54, ["Balloon is in the", "prostate or urethra:", "pain, tearing, bleeding"], 17, c, bold=True),
              line(x0 + 222, by + 66, bx + 24, by + 90, NAVY, 2), text(x0 + 382, by + 168, "still outside", 16, bold=True)]
    q += [text(x0 + 225, 424, "Then fill, and pull back gently until it stops." if good else "First urine does not mean the balloon is in.", 17, c, bold=True)]
    return q
p += male(20, False) + male(490, True)
save("cns09/cns09_male_balloon.svg", 960, 460, "Position of the balloon in a male catheter", "Two simple side views of the bladder, prostate and urethra. Wrong: the catheter was stopped as soon as urine appeared, so the balloon is filled in the prostate or urethra, causing pain, tearing and bleeding. Right: the catheter is advanced until its Y, the bifurcation, reaches the tip of the penis, so the balloon is filled inside the bladder. Then it is pulled back gently until it stops.", p)

# 6. the closed system: six checks
p = [text(480, 34, "Follow the system from the client to the bag: 6 checks", 24, bold=True)]
p += [rect(40, 150, 470, 34, "#ffffff", GREY, 8), rect(30, 184, 490, 26, BED, GREY, 4), line(70, 210, 70, 400, GREY, 6), line(480, 210, 480, 400, GREY, 6), line(20, 402, 540, 402, GREY, 4)]
p += [ell(100, 116, 30, 30), path("M130,128 C200,100 300,104 330,118 L470,124 q16,14 0,26 L130,150 z", SKIN, SKINL, 3), path("M150,112 C210,92 280,98 318,110 L322,150 L146,150 z", "#7C9CC0", NAVY, 2)]
p += [path("M330,120 C352,106 372,112 388,124 C410,140 404,176 404,206 C404,240 372,236 360,262", "none", CATH, 7), path("M314,262 h92 v76 q-46,34 -92,0 z", "#FDFBF2", NAVY, 3), path("M317,304 h86 v33 q-43,30 -86,0 z", URINE, "none", 0), line(340, 262, 340, 216, NAVY, 3), line(382, 262, 382, 216, NAVY, 3), rect(353, 352, 14, 18, "#8FB3D3", NAVY, 3)]
p += [num(332, 92, 1), num(392, 96, 2), num(432, 170, 3), num(430, 240, 4), num(290, 300, 5), num(394, 376, 6)]
rows = ["Site: clean, no redness, sores or leaking", "Secured, with slack. No pull on the urethra", "Tubing: no kinks, no loops, client not lying on it", "Closed: never disconnected. Port for samples", "Bag below the bladder, on the bed frame, not the rail", "Off the floor. Spout closed, not touching anything"]
y = 66
for i, s in enumerate(rows, 1):
    p += [rect(560, y, 384, 50, PALE, NAVY), num(584, y + 25, i), text(608, y + 31, s, 15.5, NAVY, "start", True) if len(s) < 42 else text(608, y + 21, s, 15.5, NAVY, "start", True, 40, 1.2)]
    y += 58
p += [text(480, 440, "Seventh check, every day: does this client still need a catheter?", 20, RED, bold=True)]
save("cns09/cns09_closed_system.svg", 960, 462, "Six checks of a closed urinary drainage system", "A client lies in bed with a catheter draining to a bag on the bed frame. Six numbered checks: 1 the site is clean, with no redness, sores or leaking; 2 the catheter is secured with slack; 3 the tubing has no kinks or loops; 4 the system stays closed; 5 the bag is below the bladder on the bed frame, not the rail; 6 the bag is off the floor with its spout closed. Every day, also ask whether the client still needs a catheter.", p)

# 7. autonomic dysreflexia
p = [text(480, 34, "Autonomic dysreflexia: spinal cord injury at T6 or above", 24, RED, bold=True),
     rect(30, 52, 900, 62, TINT, RED), text(480, 78, "Pounding headache, flushing or sweating above the injury, blurred vision, stuffy nose, slow pulse", 17, RED, bold=True), text(480, 102, "Systolic pressure more than 20 mmHg above the adult's usual. There may be no symptoms at all.", 17, RED, bold=True)]
st = [("1", "Sit the client up. Lower the legs.", "Call for help. Stay with them."), ("2", "Loosen everything tight.", "Clothing, stockings, straps, leg bag, binder"), ("3", "Check BP and pulse every 1 to 2 minutes.", "Keep going until the client is stable."),
      ("4", "Find the cause: check the bladder FIRST.", "Kink? Full bag? Blocked? No catheter: full bladder?"), ("5", "Then the bowel, then the skin.", "Constipation, pressure injury, ingrown nail, tight shoe"), ("6", "150 mmHg or more, or no cause found:", "Fast-acting medication as ordered. Emergency care.")]
for i, (n, a, b) in enumerate(st):
    x, y = (30 if i < 3 else 490), 130 + (i % 3) * 84
    c = RED if n in "16" else NAVY
    p += [rect(x, y, 440, 72, PALE, c), num(x + 28, y + 36, n, c), text(x + 56, y + 31, a, 17.5, c, "start", True), text(x + 56, y + 56, b, 16, NAVY, "start")]
p += [text(480, 404, "Do not press on the bladder. It can push the blood pressure higher.", 18, RED, bold=True)]
save("cns09/cns09_dysreflexia.svg", 960, 424, "First actions for autonomic dysreflexia", "Signs: pounding headache, flushing or sweating above the injury, blurred vision, stuffy nose, slow pulse, and a systolic pressure more than 20 above the usual in an adult, sometimes with no symptoms. Six actions: 1 sit the client up and lower the legs; 2 loosen everything tight; 3 check blood pressure and pulse every 1 to 2 minutes; 4 check the bladder first; 5 then the bowel and skin; 6 if the systolic pressure is 150 or more or no cause is found, give fast-acting medication as ordered and get emergency care. Do not press on the bladder.", p)

# 8. balloon deflation
p = [text(480, 34, "Emptying the balloon before removal", 24, bold=True)]
def syr(x, y, fill, plunger, c):      # syringe pointing left
    return [rect(x - 22, y - 5, 24, 10, "#DDE6EE", NAVY, 2, 2), rect(x, y - 17, 130, 34, "#ffffff", NAVY, 4), rect(x + 2, y - 15, fill, 30, "#CFE5F5", "none", 2, 0), rect(x + fill, y - 15, 9, 30, "#555555", NAVY, 1, 1), rect(x + fill + 9, y - 4, 150 - fill + plunger, 8, "#9AA7B4", NAVY, 1, 1), rect(x + 159 + plunger, y - 17, 8, 34, "#9AA7B4", NAVY, 2, 1)]
for x0, good in ((20, True), (490, False)):
    c = GREEN if good else RED
    p += [rect(x0, 54, 450, 246, OK if good else TINT, c), (tick if good else cross)(x0 + 34, 84, c), text(x0 + 62, 91, "Let it empty by itself" if good else "Do not pull hard on the plunger", 19, c, "start", True)]
    p += [path(f"M{x0+30},190 C{x0+70},190 {x0+90},176 {x0+130},176 H{x0+190}", "none", CATH, 11), path(f"M{x0+110},180 C{x0+140},200 {x0+150},214 {x0+190},214", "none", CATH, 9), rect(x0 + 186, 205, 22, 18, "#D9713C", NAVY, 3, 2), text(x0 + 110, 240, "balloon port", 16), text(x0 + 128, 160, "drainage", 16, GREY)]
    p += syr(x0 + 230, 214, 70 if good else 24, 0 if good else 40, c)
    p += [arrow(x0 + 250, 182, x0 + 310, 182, GREEN, 4), text(x0 + 318, 187, "water flows in", 16, GREEN, "start")] if good else [arrow(x0 + 330, 182, x0 + 420, 182, RED, 5), text(x0 + 300, 168, "strong suction", 16, RED, "start")]
    p += [text(x0 + 225, 282, "Empty the syringe, attach it again, and check." if good else "The balloon can crease and scrape the urethra.", 17, c, bold=True)]
p += [text(480, 334, "Compare what comes out with the volume that was charted. Never cut the catheter.", 18, bold=True)]
save("cns09/cns09_deflate.svg", 960, 356, "Emptying a catheter balloon", "Two panels. Right way: a syringe on the balloon port fills by itself as the water flows in, then it is emptied, attached again and checked. Wrong way: pulling hard on the plunger can crease the balloon, which scrapes the urethra. Compare what comes out with the volume that was charted. Never cut the catheter.", p)

# 9. trial of void
p = [text(480, 34, "After the catheter is out: an example of a voiding plan (adult medical unit)", 22, bold=True),
     boxed(270, 52, 420, 56, ["Catheter out. Note the time.", "Reassess in 4 hours, or sooner if there is pain"], 17, PALE, NAVY, NAVY, True),
     arrow(350, 108, 240, 140), arrow(610, 108, 720, 140), boxed(60, 144, 360, 44, ["Client voids: measure, then scan"], 18, "#ffffff", NAVY, NAVY, True), boxed(540, 144, 360, 44, ["Client cannot void: scan"], 18, "#ffffff", NAVY, NAVY, True)]
L = [(24, "Under 100 mL", ["After 2 voids", "in a row:", "stop scanning"], OK, GREEN), (174, "100 to 400 mL", ["Scan again", "after the", "next void"], PALE, NAVY), (324, "Over 400 mL", ["Treat constipation,", "get moving,", "catheterize once*"], TINT, RED)]
for x, h, b, f, c in L: p += [rect(x, 208, 142, 124, f, c), text(x + 71, 236, h, 17, c, bold=True), text(x + 71, 264, b, 16)]
for x, h, b, f, c in ((510, "400 mL or less", ["Why is output low?", "Offer fluids if allowed.", "Tell the prescriber."], PALE, NAVY), (730, "Over 400 mL", ["Treat constipation,", "get moving,", "catheterize once*"], TINT, RED)): p += [rect(x, 208, 206, 124, f, c), text(x + 103, 236, h, 17, c, bold=True), text(x + 103, 264, b, 16)]
p += [text(480, 366, "*Intermittent catheterization, under the order or directive. Do not put the indwelling catheter back.", 17, RED, bold=True), text(480, 394, "Adapted from the Sunnybrook directive. Use the volumes and times in your client's own order.", 16, GREY)]
save("cns09/cns09_void_trial.svg", 960, 412, "Voiding plan after catheter removal", "After removal, note the time and reassess in 4 hours, or sooner if there is pain. If the client voids, measure and scan: under 100 millilitres after 2 voids in a row, stop scanning; 100 to 400, scan after the next void; over 400, treat constipation, get the client moving, and do intermittent catheterization. If the client cannot void, scan: 400 or less, look for a cause of low output, offer fluids if allowed and tell the prescriber; over 400, act as above. Use the volumes in the client's own order.", p)

# 10. condom catheter: gap and tape
p = [text(480, 34, "External sheath catheter: three things to check", 24, bold=True)]
def sheath(x0, y0):
    return [path(f"M{x0},{y0-32} H{x0+140} q36,0 36,32 q0,32 -36,32 H{x0}", SKIN, SKINL, 3), path(f"M{x0+14},{y0-38} H{x0+190} q34,4 46,30 h22 v16 h-22 q-12,26 -46,30 H{x0+14} z", "#CFE5F5", NAVY, 3, 'fill-opacity="0.45"'), rect(x0 + 8, y0 - 41, 10, 82, "#9CC3E0", NAVY, 4, 2)]
p += [rect(20, 54, 300, 270, OK, GREEN), tick(52, 80), text(78, 87, "1. Leave a gap at the tip", 18, GREEN, "start", True)] + sheath(40, 178)
p += [line(217, 232, 276, 232, RED, 3), line(217, 224, 217, 240, RED, 3), line(276, 224, 276, 240, RED, 3), text(246, 262, "3 cm", 19, RED, bold=True), text(170, 306, "The gap keeps the tip from rubbing", 16)]
p += [rect(330, 54, 300, 270, OK, GREEN), tick(362, 80), text(388, 87, "2. Tape in a spiral", 18, GREEN, "start", True)] + sheath(350, 178)
p += [path("M380,220 L420,136 M420,220 L460,136 M460,220 L500,136", "none", "#C98A2B", 12), text(480, 262, "stretchy tape that came", 16), text(480, 284, "with the sheath", 16)]
p += [rect(640, 54, 300, 270, TINT, RED), cross(672, 80), text(698, 87, "3. Never a full ring", 18, RED, "start", True)] + sheath(660, 178)
p += [rect(706, 136, 14, 84, "#C98A2B", "#7A4E0B", 3, 2), text(790, 262, "A ring acts as a tourniquet:", 16, RED, bold=True), text(790, 284, "swelling, lost blood supply", 16, RED, bold=True)]
p += [text(480, 358, "Look at the colour, swelling and drainage 30 minutes after you put it on.", 19, bold=True)]
save("cns09/cns09_sheath.svg", 960, 380, "Applying an external sheath catheter", "Three panels. 1: leave a gap of 3 centimetres between the tip of the penis and the end of the sheath. 2: if tape is used, wrap it in a spiral. 3: never wrap tape in a full ring, which acts as a tourniquet and causes swelling and loss of blood supply. Look at the colour, swelling and drainage 30 minutes after you put it on.", p)

# 11. female external device
p = [text(480, 34, "External device for a client with a vulva: where it goes", 24, bold=True), rect(20, 54, 520, 340, "#ffffff", NAVY), text(280, 84, "Side view, client lying on their back", 18, bold=True)]
p += [path("M30,170 C130,150 220,150 300,164 C350,174 378,196 382,230 C386,276 340,300 290,312 C240,324 140,330 30,330 z", SKIN, SKINL, 3), ell(322, 204, 24, 17, BONE, GREY, 3), text(252, 210, "pubic bone", 16, bold=True), ell(206, 244, 44, 28, URINE, ORGANL, 4), text(206, 250, "bladder", 15.5, bold=True),
      path("M246,252 C290,262 330,256 372,246", "none", ORGANL, 5)]
p += [path("M352,184 C398,200 408,252 384,286 C370,304 340,316 306,322", "none", "#ffffff", 22), path("M352,184 C398,200 408,252 384,286 C370,304 340,316 306,322", "none", NAVY, 25, 'opacity="0.25"'), path("M352,184 C398,200 408,252 384,286 C370,304 340,316 306,322", "none", "#F7F7F2", 18),
      path("M350,182 C346,150 400,130 460,134", "none", "#8FB3D3", 10), text(470, 120, "to suction", 16, GREY), num(376, 160, 1), num(424, 244, 2), num(316, 350, 3)]
rows = [("1", "Top end level with the pubic bone"), ("2", "Soft side to the body, between the labia"), ("3", "Lower end tucked between the buttocks")]
y = 66
for n, s in rows:
    p += [rect(560, y, 384, 48, PALE, NAVY), num(584, y + 24, n), text(608, y + 30, s, 15.5, NAVY, "start", True)]; y += 58
p += [rect(560, 246, 384, 148, TINT, RED), text(752, 272, "Never", 18, RED, bold=True), text(752, 298, ["put it into the vagina or anus,", "push or drag it on the skin,", "use it with a bedpan, or", "use it for urinary retention"], 16.5, RED)]
p += [text(480, 426, "Keep the suction on until the device is fully out. Follow the maker's directions for changes.", 17, bold=True)]
save("cns09/cns09_wick.svg", 960, 446, "Placing a female external urine device", "A simple side view. The soft device lies against the body between the labia: 1 the top end is level with the pubic bone, 2 the soft side is against the body, 3 the lower end is tucked between the buttocks. Never put it into the vagina or anus, push or drag it on the skin, use it with a bedpan, or use it for urinary retention. Keep the suction on until it is fully out.", p)
