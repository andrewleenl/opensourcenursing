"""Original drawings for Chapter 15: python drawings\\ch15.py"""
from svgkit import *
import math

OK, BLUE, AMBER, AMBT = "#EAF3EE", "#2C6E9B", "#8A5A00", "#FFF6E0"
SKIN, SKIN_D, FAT, GLASS, STEEL = "#E7B995", "#8D5A3B", "#F6E3A8", "#F4F9FD", "#B8C2CC"
DRAPE, BEEF, SLOUGH, ESCHAR, EPI = "#BFD9EA", "#B7373A", "#DCCB7A", "#3A2E2A", "#F3B8B0"
def line(x1, y1, x2, y2, c=NAVY, sw=3, dash=""): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
def path(d, fill="none", stroke=NAVY, sw=3, extra=""): return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"{extra}/>'
def circle(x, y, r, fill, stroke=NAVY, sw=3): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def ell(x, y, rx, ry, fill, stroke=NAVY, sw=3, dash=""): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
def title(s): return text(480, 38, s, 24, bold=True)
def num(x, y, n, c=NAVY): return circle(x, y, 18, c, c) + text(x, y + 7, str(n), 20, "#FFFFFF", bold=True)
def tick(x, y, c=GREEN): return path(f"M{x-9},{y} L{x-2},{y+8} L{x+11},{y-9}", "none", c, 5)
def cross(x, y, c=RED): return line(x - 9, y - 9, x + 9, y + 9, c, 5) + line(x + 9, y - 9, x - 9, y + 9, c, 5)
def both(x1, y1, x2, y2, c=NAVY, sw=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" marker-start="url(#a{c[1:]})" marker-end="url(#a{c[1:]})"/>'

# 1. sterile field rules
p = [title("The sterile field: what counts as sterile")]
p += [rect(20, 60, 452, 400, "#FFFFFF", NAVY), text(246, 90, "Seen from above", 19, bold=True)]
p += [rect(60, 112, 372, 264, "#FFFFFF", RED, 2, 3), rect(94, 146, 304, 196, DRAPE, NAVY, 2, 2)]
p += [text(246, 135, "Outer 2.5 cm: not sterile", 17, RED, bold=True), text(246, 236, ["Inside the border: sterile.", "Keep every item in here."], 18, bold=True)]
p += [rect(128, 268, 66, 46, "#FFFFFF", NAVY, 4, 2), text(161, 297, "gauze", 15), ell(250, 291, 34, 22, "#FFFFFF", NAVY, 2), text(250, 296, "bowl", 15), line(306, 310, 366, 276, STEEL, 6), line(306, 300, 366, 282, STEEL, 6), text(350, 326, "forceps", 15)]
p += [text(246, 408, "The border is the only part", 17), text(246, 432, "that bare hands may touch.", 17)]
p += [rect(488, 60, 452, 400, "#FFFFFF", NAVY), text(714, 90, "Keep it sterile", 19, bold=True)]
R = [("Set up just before you need it.", "Best supported by evidence", GREEN), ("Keep it dry. Wet or torn means not sterile.", "Expert consensus", NAVY), ("Waist height or higher, and always in sight.", "Expert consensus", NAVY),
     ("Do not reach, cough or talk over it.", "Expert consensus", NAVY), ("Not sure? Then it is not sterile.", "Expert consensus", NAVY)]
for i, (a, b, c) in enumerate(R):
    y = 122 + i * 66
    p += [num(520, y + 8, i + 1, c), text(548, y + 6, a, 17, NAVY, "start", True), text(548, y + 29, b, 16, c, "start")]
save("cns15/cns15_field.svg", 960, 480, "What counts as sterile on a sterile field",
     "Left: a drape seen from above. A 2.5 cm border around the edge is marked not sterile. Gauze, a bowl and forceps sit inside the border. The border is the only part that bare hands may touch. Right: five rules. 1, set up just before you need it, which is the rule best supported by evidence. 2, keep it dry; wet or torn means not sterile. 3, keep it at waist height or higher and always in sight. 4, do not reach, cough or talk over it. 5, if you are not sure, it is not sterile. Rules 2 to 5 are expert consensus.", p)

# 2. opening a wrapped kit
p = [title("Opening a wrapped sterile kit")]
L = [("Away from you", "Reach around the side,", "not over the top."), ("First side flap", "Use the hand on", "the same side."), ("Other side flap", "Use your other hand.", ""), ("Toward you, last", "Step back so that nothing", "touches your clothes.")]
for i, (h, a, b) in enumerate(L):
    x = 16 + i * 234; cx, cy = x + 113, 212
    p += [rect(x, 58, 226, 360, "#FFFFFF", NAVY), num(x + 26, 86, i + 1), text(x + 52, 93, h, 18, NAVY, "start", True)]
    p += [path(f"M{cx},{cy-44} L{cx+44},{cy} L{cx},{cy+44} L{cx-44},{cy} Z", "#FFFFFF", NAVY, 2)]
    def fl(d, dx, dy, opened):
        if d in "NS":
            s = -1 if d == "N" else 1
            return path(f"M{cx-44},{cy} L{cx+44},{cy} L{cx},{cy+s*(88 if opened else -22)} Z", DRAPE if opened else "#8FB7D1", NAVY, 2)
        s = -1 if d == "W" else 1
        return path(f"M{cx},{cy-44} L{cx},{cy+44} L{cx+s*(88 if opened else -22)},{cy} Z", DRAPE if opened else "#8FB7D1", NAVY, 2)
    box_ = rect(cx - 44, cy - 44, 88, 88, "#8FB7D1", NAVY, 3, 2)
    nf = path(f"M{cx-44},{cy-44} L{cx+44},{cy-44} L{cx},{cy-92} Z", DRAPE, NAVY, 2)
    wf = path(f"M{cx-44},{cy-44} L{cx-44},{cy+44} L{cx-92},{cy} Z", DRAPE, NAVY, 2)
    ef = path(f"M{cx+44},{cy-44} L{cx+44},{cy+44} L{cx+92},{cy} Z", DRAPE, NAVY, 2)
    sf = path(f"M{cx-44},{cy+44} L{cx+44},{cy+44} L{cx},{cy+92} Z", DRAPE, NAVY, 2)
    p[-1] = box_ if i < 3 else rect(cx - 44, cy - 44, 88, 88, "#FFFFFF", NAVY, 3, 2)
    p += [[nf, arrow(cx, cy + 22, cx, cy - 66, RED)], [nf, wf, arrow(cx + 22, cy, cx - 66, cy, RED)], [nf, wf, ef, arrow(cx - 22, cy, cx + 66, cy, RED)], [nf, wf, ef, sf, arrow(cx, cy - 22, cx, cy + 66, RED)]][i]
    p += [text(cx, 336, "You stand here", 15, GREY), path(f"M{cx-8},346 L{cx},354 L{cx+8},346", "none", GREY, 3), text(cx, 378, [a, b] if b else a, 16)]
p += [rect(16, 430, 928, 44, TINT, RED), text(480, 458, "Touch only the outside corner of each flap. Do not let an open flap spring back.", 18, RED, bold=True)]
save("cns15/cns15_openkit.svg", 960, 490, "Opening a wrapped sterile kit in four steps",
     "Four panels show a square kit seen from above, with the nurse standing at the bottom. 1, open the top flap away from you, reaching around the side and not over the top. 2, open the first side flap with the hand on the same side. 3, open the other side flap with your other hand. 4, open the last flap toward you and step back so that nothing touches your clothes. Touch only the outside corner of each flap and do not let an open flap spring back.", p)

# 3. measuring length, width, depth
p = [title("Length, width and depth")]
def wound(x, y, s=1.0, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + path("M-10,-86 C34,-92 62,-42 54,4 C50,50 26,88 -8,84 C-46,78 -58,32 -52,-8 C-48,-50 -40,-80 -10,-86 Z", BEEF, SKIN_D, 3) + "</g>"
p += [rect(20, 60, 300, 386, "#FFFFFF", NAVY), text(170, 90, "Method A: longest", 18, bold=True), rect(50, 106, 240, 230, SKIN, SKIN, 6), wound(170, 220, 1.05, 38)]
p += [both(111, 290, 228, 148, NAVY), both(128, 184, 214, 256, NAVY), text(84, 310, "L", 22, bold=True), text(112, 176, "W", 22, bold=True)]
p += [text(170, 364, ["Longest line = length.", "Widest line at a right", "angle to it = width."], 17)]
p += [rect(330, 60, 300, 386, "#FFFFFF", NAVY), text(480, 90, "Method B: head to toe", 18, bold=True), rect(360, 106, 240, 230, SKIN, SKIN, 6), wound(480, 222, 1.05, 38)]
p += [both(480, 141, 480, 303, NAVY), both(405, 222, 555, 222, NAVY), text(500, 160, "L", 22, bold=True), text(570, 229, "W", 22, bold=True), text(480, 126, "Head", 16, SKIN_D, bold=True), text(480, 328, "Toe", 16, SKIN_D, bold=True)]
p += [text(480, 364, ["Head to toe = length.", "Side to side = width.", ""], 17)]
p += [rect(640, 60, 300, 386, "#FFFFFF", NAVY), text(790, 90, "Depth", 18, bold=True)]
p += [path("M660,196 L720,196 C730,250 752,300 792,302 C832,300 846,250 858,196 L920,196 L920,336 L660,336 Z", FAT, SKIN_D, 2), path("M660,196 L720,196 L726,222 L660,222 Z", SKIN, SKIN_D, 2), path("M920,196 L858,196 L852,222 L920,222 Z", SKIN, SKIN_D, 2), path("M720,196 C730,250 752,300 792,302 C832,300 846,250 858,196", "none", BEEF, 7)]
p += [line(792, 122, 792, 286, "#C9A66B", 6), ell(792, 284, 7, 12, "#FFFFFF", NAVY, 2), line(700, 196, 884, 196, NAVY, 2, "6 6"), both(822, 198, 822, 296, NAVY, 2), text(806, 150, "Moist swab", 16, NAVY, "start"), path("M780,190 L804,190 L804,202 L780,202 Z", "#FFFFFF", NAVY, 2), text(672, 178, "Mark it level", 15, NAVY, "start"), ]
p += [text(790, 364, ["Straight down, to the", "deepest point. Mark the", "swab level with the skin."], 17)]
p += [rect(20, 458, 920, 46, AMBT, AMBER), text(480, 487, "Pick the method your agency uses, and use the same one every time.", 18, AMBER, bold=True)]
save("cns15/cns15_measure.svg", 960, 520, "Measuring the length, width and depth of a wound",
     "Three panels. Method A: the longest line across the wound is the length, and the widest line at a right angle to it is the width. Method B: length is measured head to toe and width side to side, even when the wound lies at an angle. Depth: a moistened swab goes straight down to the deepest point and is marked level with the skin. A note says to pick the method your agency uses and use the same one every time.", p)

# 4. clock face
p = [title("Use a clock face to say where")]
cx, cy = 260, 262
p += [rect(20, 60, 480, 420, SKIN, NAVY), text(cx, 88, "Head", 18, SKIN_D, bold=True), text(cx, 466, "Feet", 18, SKIN_D, bold=True)]
p += [circle(cx, cy, 152, "none", NAVY, 2)]
def pt(h, r): a = math.radians(h * 30 - 90); return round(cx + r * math.cos(a), 1), round(cy + r * math.sin(a), 1)
for h in range(1, 13):
    x, y = pt(h, 132); p.append(text(x, y + 7, str(h), 19, NAVY, bold=True))
a1, a2, b1, b2 = pt(2, 104), pt(5, 104), pt(2, 68), pt(5, 68)
p += [path(f"M{b1[0]},{b1[1]} L{a1[0]},{a1[1]} A104,104 0 0 1 {a2[0]},{a2[1]} L{b2[0]},{b2[1]} Z", "#F3C9C4", RED, 3, ' stroke-dasharray="8 6"')]
t1, t2 = pt(9, 60), pt(9, 112)
p += [path(f"M{t1[0]},{cy-11} L{t2[0]},{cy-9} L{t2[0]},{cy+9} L{t1[0]},{cy+11} Z", "#F3C9C4", RED, 3, ' stroke-dasharray="8 6"'), circle(cx, cy, 68, BEEF, SKIN_D, 3), text(cx, cy + 6, "Wound", 18, "#FFFFFF", bold=True)]
p += [rect(516, 60, 424, 132, "#FFFFFF", RED), text(536, 92, "Undermining", 20, RED, "start", True), text(536, 120, ["A shelf of space under the edge.", "\"2 cm deep, from 2 to 5 o'clock\""], 18, NAVY, "start")]
p += [rect(516, 204, 424, 132, "#FFFFFF", RED), text(536, 236, "Tunnel (sinus)", 20, RED, "start", True), text(536, 264, ["A narrow path in one direction.", "\"3 cm long, at 9 o'clock\""], 18, NAVY, "start")]
p += [rect(516, 348, 424, 132, PALE, NAVY), text(536, 380, "12 o'clock is toward the head.", 19, NAVY, "start", True), text(536, 408, ["On a foot, write down where you put 12.", "Probe gently. Stop when you meet", "resistance, or if you can't feel the end."], 17, NAVY, "start")]
save("cns15/cns15_clock.svg", 960, 500, "Describing undermining and tunnels with a clock face",
     "A round wound sits in the middle of a clock face, with 12 toward the client's head and 6 toward the feet. A dashed area under the edge from 2 to 5 o'clock is labelled undermining: a shelf of space under the edge, charted as 2 cm deep, from 2 to 5 o'clock. A dashed narrow path at 9 o'clock is labelled tunnel or sinus, charted as 3 cm long, at 9 o'clock. Notes: on a foot, write down where you put 12. Probe gently, and stop when you meet resistance or if you cannot feel the end.", p)

# 5. tissue types
p = [title("What is in the wound bed?")]
T = [("Epithelial", EPI, NAVY, ["Pale pink, or paler than", "the client's own skin.", "Creeps in from the edge."], "New skin. Protect it."), ("Granulation", BEEF, "#FFFFFF", ["Pink to beefy red, moist,", "firm and bumpy."], "Healing. Keep it moist."),
     ("Slough", SLOUGH, NAVY, ["Yellow, tan or grey.", "Soft, stringy or stuck."], "Dead tissue. Often needs to go."), ("Eschar", ESCHAR, "#FFFFFF", ["Black or brown. Hard and", "dry, or soft and boggy."], "Dead tissue. Do not remove. Ask.")]
for i, (n, c, tc, d, act) in enumerate(T):
    x = 16 + i * 234
    p += [rect(x, 58, 226, 350, "#FFFFFF", NAVY), rect(x + 14, 72, 198, 128, c, NAVY, 8, 2)]
    if i == 0: p += [path(f"M{x+60},106 C{x+90},88 {x+150},92 {x+164},126 C{x+170},160 {x+130},182 {x+92},176 C{x+58},168 {x+46},130 {x+60},106 Z", BEEF, SKIN_D, 2)]
    if i == 1: p += [circle(x + 30 + (k % 9) * 21, 92 + (k // 9) * 22, 8, "#CC5457", "#8E2426", 1) for k in range(45)]
    if i == 2: p += [path(f"M{x+24},{90+k*24} C{x+70},{76+k*24} {x+120},{112+k*24} {x+200},{88+k*24}", "none", "#B39F45", 5) for k in range(4)]
    if i == 3: p += [path(f"M{x+36},90 L{x+84},134 L{x+60},184 M{x+84},134 L{x+150},122 L{x+196},90 M{x+150},122 L{x+172},186", "none", "#7A675F", 3)]
    p += [text(x + 113, 230, n, 20, bold=True), text(x + 113, 260, d, 16), text(x + 113, 344, textwrap.wrap(act, 22), 17, GREEN if i < 2 else RED, bold=True)]
p += [rect(16, 420, 928, 44, PALE, NAVY), text(480, 448, "Chart each one as a percentage: \"70% granulation, 30% slough\". The total is 100%.", 18, bold=True)]
save("cns15/cns15_tissue.svg", 960, 480, "Four tissue types in a wound bed",
     "Four drawn swatches. Epithelial tissue: pale pink or paler than the client's own skin, creeping in from the edge; new skin, protect it. Granulation: pink to beefy red, moist, firm and bumpy; healing, keep it moist. Slough: yellow, tan or grey, soft, stringy or stuck; dead tissue that often needs to go. Eschar: black or brown, hard and dry or soft and boggy; dead tissue, do not remove it, ask. Chart each one as a percentage, for example 70 percent granulation and 30 percent slough. The total is 100 percent.", p)

# 6. local and spreading infection
p = [title("Local or spreading infection?")]
for k, (x, h, col) in enumerate([(16, "Local: within 2 cm of the edge", AMBER), (486, "Spreading: more than 2 cm", RED)]):
    p += [rect(x, 58, 458, 400, "#FFFFFF", col, 10, 3), text(x + 229, 90, h, 20, col, bold=True), rect(x + 16, 106, 200, 218, SKIN, SKIN_D, 6, 2)]
    c = x + 116
    p += [ell(c, 214, *((56, 66) if not k else (90, 98)), "#D98A7E", "#A8443A", 2, "7 5"), ell(c, 214, 32, 42, BEEF, SKIN_D, 2)]
    if k: p += [path(f"M{c+58},{140} C{c+70},128 {c+78},122 {c+94},112", "none", RED, 5), path(f"M{c+50},{134} C{c+58},124 {c+64},118 {c+72},109", "none", RED, 4)]
    p += [both(c + 34, 214, c + (54 if not k else 88), 214, NAVY, 2)]
    S = [["More drainage, new smell", "New or more pain", "Red, warm, swollen edge", "Pus, or a bigger wound", "Bleeds easily", "Healing has stopped"], ["Redness or colour growing", "Firm, swollen skin", "Red streaks, sore glands", "Crackling under the skin", "Fever, or feels unwell", "The wound breaks open"]][k]
    for j, s in enumerate(S): p += [circle(x + 234, 126 + j * 34, 5, col, col), text(x + 248, 132 + j * 34, s, 16, NAVY, "start")]
    p += [boxed(x + 16, 340, 426, 102, [["Report the same shift.", "Clean well, keep watching the edge,", "and ask about an antimicrobial dressing."], ["Report now. The client needs to be", "seen today, and may need antibiotics.", "Check vital signs. Think of sepsis."]][k], 18, AMBT if not k else TINT, col, col, True)]
p += [rect(16, 470, 928, 46, PALE, NAVY), text(480, 499, "On brown or black skin, look for any colour change, and feel for heat, swelling and firmness.", 18, bold=True)]
save("cns15/cns15_infection.svg", 960, 532, "Local and spreading wound infection",
     "Two panels. Local infection: the change in colour stays within 2 cm of the wound edge. Signs are more drainage, new smell, new or more pain, a red, warm, swollen edge, pus or a bigger wound, easy bleeding, and healing that has stopped. Report the same shift, clean well, keep watching the edge, and ask about an antimicrobial dressing. Spreading infection: more than 2 cm from the edge, with growing redness or colour, firm swollen skin, red streaks, sore glands, crackling under the skin, fever or feeling unwell, and a wound that breaks open. Report now; the client needs to be seen today and may need antibiotics; check vital signs and think of sepsis. On brown or black skin, look for any colour change, and feel for heat, swelling and firmness.", p)

# 7. irrigation set-up
p = [title("Irrigating a wound")]
p += [rect(20, 60, 560, 412, "#FFFFFF", NAVY)]
p += [path("M60,376 C130,366 190,352 232,340 C250,364 290,372 330,350 C350,334 354,318 372,314 C430,306 480,310 540,322 L540,400 L60,400 Z", SKIN, SKIN_D, 3), path("M232,340 C250,364 290,372 330,350 C350,334 354,318 372,314", "none", BEEF, 8)]
p += ['<g transform="rotate(-38 320 290)">' + rect(374, 268, 128, 40, GLASS, NAVY, 5) + rect(420, 272, 78, 32, "#CFE6F5", "#CFE6F5", 3) + rect(502, 280, 60, 16, "#DDE3EA", NAVY, 2) + rect(560, 262, 10, 52, "#DDE3EA", NAVY, 2) + path("M374,280 L342,286 L342,290 L374,296 Z", "#DDE3EA", NAVY, 2) + "</g>"]
p += [path("M334,278 C324,300 314,322 304,346", "none", BLUE, 4, ' stroke-dasharray="3 8"'), path("M292,352 C268,356 250,346 234,332 C180,346 120,358 66,366", "none", BLUE, 4, ' stroke-dasharray="3 8"')]
p += [path("M30,412 L186,412 C182,446 164,456 108,456 C52,456 34,446 30,412 Z", "#DDE3EA", NAVY, 3), path("M42,424 L174,424 C170,442 158,448 108,448 C58,448 46,442 42,424 Z", "#E7C9C4", "#E7C9C4", 1), text(204, 440, "Basin: catch and measure the fluid", 17, NAVY, "start"), path("M54,370 C46,384 46,396 48,418", "none", BLUE, 4, ' stroke-dasharray="3 8"')]
p += [both(354, 282, 326, 344, RED, 2), text(366, 300, "10 to 15 cm", 18, RED, "start", True)]
p += [text(40, 100, ["Aim from the clean side.", "Let it run away from", "healthy skin."], 18, NAVY, "start")]
C = [("30 to 35 mL syringe", "with a blunt 18 or 19 gauge tip"), ("About 100 to 150 mL", "or until the fluid runs clear"), ("Room or body temperature", "Cold fluid hurts"), ("Gloves, gown, face shield", "Expect splashes"), ("All the fluid must come out", "No known end to it? Do not irrigate")]
for i, (a, b) in enumerate(C):
    y = 60 + i * 84; col = RED if i == 4 else NAVY
    p += [rect(596, y, 344, 76, TINT if i == 4 else PALE, col), text(614, y + 32, a, 19, col, "start", True), text(614, y + 58, b, 17, NAVY, "start")]
save("cns15/cns15_irrigate.svg", 960, 490, "Set-up for wound irrigation",
     "A syringe points down at an open wound from 10 to 15 cm away. Fluid runs through the wound and off the other side into a basin. Aim from the clean side and let the fluid run away from healthy skin. Five notes: use a 30 to 35 mL syringe with a blunt 18 or 19 gauge tip. Use about 100 to 150 mL, or until the fluid runs clear. Use fluid at room or body temperature. Wear gloves, gown and face shield. All the fluid must come out; if the wound has no known end, do not irrigate it.", p)

# 8. packing
p = [title("Packing a deep wound")]
H = [("Right", GREEN, ["Loose and touching every wall.", "One piece, with a tail you can see."]), ("Too tight", RED, ["Presses on the walls, hurts,", "and slows healing."]), ("Gap and no tail", RED, ["Fluid pools in the space.", "The piece can be lost inside."])]
for i, (h, c, t) in enumerate(H):
    x = 16 + i * 313; m = x + 151
    p += [rect(x, 58, 302, 356, "#FFFFFF", c, 10, 3), (tick if i == 0 else cross)(x + 34, 88), text(x + 60, 95, h, 20, c, "start", True)]
    p += [path(f"M{x+14},170 L{m-62},170 C{m-84},214 {m-84},262 {m-58},300 C{m-24},320 {m+34},318 {m+60},298 C{m+84},262 {m+82},212 {m+62},170 L{x+288},170 L{x+288},336 L{x+14},336 Z", FAT, SKIN_D, 2)]
    p += [path(f"M{x+14},170 L{m-62},170 L{m-72},192 L{x+14},192 Z", SKIN, SKIN_D, 2), path(f"M{x+288},170 L{m+62},170 L{m+72},192 L{x+288},192 Z", SKIN, SKIN_D, 2)]
    if i == 0:
        p += [path(f"M{m-96},160 C{m-70},152 {m-60},168 {m-58},190 C{m-66},214 {m+58},188 {m+60},212 C{m+60},236 {m-66},214 {m-64},240 C{m-60},264 {m+62},238 {m+58},262 C{m+52},288 {m-60},266 {m-50},288 C{m-40},304 {m+20},292 {m+42},294", "none", "#FFFFFF", 22), path(f"M{m-96},160 C{m-70},152 {m-60},168 {m-58},190 C{m-66},214 {m+58},188 {m+60},212 C{m+60},236 {m-66},214 {m-64},240 C{m-60},264 {m+62},238 {m+58},262 C{m+52},288 {m-60},266 {m-50},288 C{m-40},304 {m+20},292 {m+42},294", "none", NAVY, 2), rect(m - 136, 148, 48, 22, "#D9E6F2", NAVY, 3, 2), text(x + 16, 140, "Tail taped", 16, NAVY, "start", True)]
    elif i == 1:
        p += [path(f"M{m-72},158 C{m-88},214 {m-90},268 {m-60},304 C{m-24},324 {m+34},322 {m+62},302 C{m+90},264 {m+88},212 {m+72},158 C{m+30},140 {m-30},140 {m-72},158 Z", "#FFFFFF", NAVY, 3)] + [path(f"M{m-66+k*3},{172+k*22} C{m-20},{184+k*22} {m+20},{160+k*22} {m+68-k*3},{174+k*22}", "none", NAVY, 2) for k in range(6)]
        p += [arrow(m - 70, 240, m - 108, 240, RED), arrow(m + 70, 240, m + 108, 240, RED)]
    else:
        p += [path(f"M{m-40},182 C{m-44},206 {m-20},226 {m+6},224 C{m+36},222 {m+46},200 {m+42},184 C{m+10},172 {m-20},172 {m-40},182 Z", "#FFFFFF", NAVY, 3), path(f"M{m-34},196 C{m},208 {m+10},186 {m+40},198", "none", NAVY, 2), path(f"M{m-72},268 C{m-60},300 {m-20},312 {m+20},308 C{m+54},300 {m+70},284 {m+74},262 C{m+30},274 {m-30},276 {m-72},268 Z", "#C9B04E", "#8A5A00", 2), text(m, 296, "Fluid", 16, NAVY, bold=True)]
    p += [text(m, 366, t, 17, NAVY)]
p += [rect(16, 426, 928, 46, PALE, NAVY), text(480, 455, "Count it in, count it out, and chart both numbers. A piece is missing? Tell the prescriber now.", 18, bold=True)]
save("cns15/cns15_packing.svg", 960, 488, "Packing a deep wound: right, too tight, and with a gap",
     "Three cross-sections of a deep wound. Right: one loose strip touches every wall, and its tail is taped on the skin where you can see it. Too tight: the packing bulges and presses on the walls, which hurts and slows healing. Gap and no tail: fluid pools in the empty space below a small piece, and the piece can be lost inside. A note says to count it in, count it out, and write both numbers down. Missing packing is an emergency call.", p)

# 9. moisture scale
p = [title("Match the dressing to the moisture")]
M = [("Dry", "#F7F1DC", ["Hydrogel", "adds water"]), ("A little", "#E3EEF6", ["Hydrocolloid or", "clear film", "keeps moisture in"]), ("Moderate", "#C6DDED", ["Foam", "soaks up and", "cushions"]), ("A lot", "#A6CBE3", ["Alginate or", "gelling fibre", "plus a cover"])]
p += [text(60, 84, "Drainage", 18, NAVY, "start", True), arrow(160, 78, 930, 78)]
for i, (a, c, t) in enumerate(M):
    x = 20 + i * 232
    p += [rect(x, 100, 224, 210, c, NAVY), text(x + 112, 134, a, 21, bold=True)]
    for k in range(i): p.append(path(f"M{x+112-(i-1)*17+k*34},152 c-16,22 -11,34 0,34 c11,0 16,-12 0,-34 Z", BLUE, NAVY, 2))
    p += [text(x + 112, 224, t[0], 19, NAVY, bold=True), text(x + 112, 250, t[1:], 17 if i != 1 else 17)]
p += [rect(20, 324, 452, 148, TINT, RED), text(246, 354, "Too wet", 19, RED, bold=True), text(246, 382, ["White, soggy skin around the wound, or leaks.", "Use a dressing that holds more, or change", "it sooner."], 17)]
p += [rect(488, 324, 452, 148, AMBT, AMBER), text(714, 354, "Too dry", 19, AMBER, bold=True), text(714, 382, ["The dressing sticks, and it hurts to remove.", "Soak it off. Use a dressing that holds", "moisture, or leave it on longer."], 17)]
p += [rect(20, 484, 920, 46, TINT, RED), text(480, 513, "Dry, hard, stable black eschar on a heel or a foot with poor blood flow: keep it dry.", 18, RED, bold=True)]
save("cns15/cns15_moisture.svg", 960, 546, "Matching a dressing to the amount of drainage",
     "A scale from dry to a lot of drainage. Dry: hydrogel adds water. A little: hydrocolloid or clear film keeps moisture in. Moderate: foam soaks up and cushions. A lot: alginate or gelling fibre plus a cover dressing. Too wet: white, soggy skin around the wound or leaks; use a dressing that holds more, or change it sooner. Too dry: the dressing sticks and hurts to remove; soak it off, use a dressing that holds moisture, or leave it on longer. Dry, hard, stable black eschar on a heel or a foot with poor blood flow: keep it dry.", p)

# 10. three drains
p = [title("Three common surgical drains")]
for i, (h, sub, t) in enumerate([("Jackson-Pratt (JP)", "Closed, with suction", ["A squeezed bulb pulls", "fluid out. For smaller", "amounts."]), ("Hemovac", "Closed, with suction", ["A flattened spring pulls", "fluid out. Holds up to", "500 mL."]), ("Penrose", "Open, no suction", ["A soft flat tube. Fluid", "runs out onto a dressing.", "You weigh or describe it."])]):
    x = 16 + i * 313; m = x + 151
    p += [rect(x, 58, 302, 400, "#FFFFFF", NAVY), text(m, 90, h, 21, bold=True), text(m, 116, sub, 17, GREEN if i < 2 else RED, bold=True)]
    p += [path(f"M{x+16},132 L{x+286},132 L{x+286},176 L{x+16},176 Z", SKIN, SKIN_D, 2)]
    if i == 0:
        p += [path(f"M{m-40},156 C{m-40},210 {m+6},190 {m+6},232", "none", "#FFFFFF", 9), path(f"M{m-40},156 C{m-40},210 {m+6},190 {m+6},232", "none", NAVY, 2), circle(m - 40, 156, 7, RED, NAVY, 2), rect(m - 4, 226, 20, 18, "#DDE3EA", NAVY, 3, 2), path(f"M{m-4},244 C{m-44},262 {m-24},290 {m-46},318 C{m-44},350 {m+56},350 {m+58},318 C{m+36},290 {m+56},262 {m+16},244 Z", GLASS, NAVY, 3), path(f"M{m-41},322 C{m-36},346 {m+48},346 {m+53},322 Z", "#C0504D", "#C0504D", 1), path(f"M{m+16},236 L{m+50},226", "none", NAVY, 4), text(m + 60, 224, "Plug", 16, NAVY, "start")]
    elif i == 1:
        p += [path(f"M{m-40},156 C{m-40},220 {m+30},200 {m+30},262", "none", "#FFFFFF", 9), path(f"M{m-40},156 C{m-40},220 {m+30},200 {m+30},262", "none", NAVY, 2), circle(m - 40, 156, 7, RED, NAVY, 2), ell(m, 276, 84, 20, "#DDE3EA", NAVY, 3), path(f"M{m-84},276 L{m-84},318 A84,20 0 0 0 {m+84},318 L{m+84},276", GLASS, NAVY, 3), path(f"M{m-78},312 A78,17 0 0 0 {m+78},312 L{m+78},320 A78,17 0 0 1 {m-78},320 Z", "#C0504D", "#C0504D", 1)]
        p += [path(f"M{m-60+k*40},294 l10,30 l10,-28", "none", STEEL, 4) for k in range(3)] + [circle(m - 50, 270, 9, NAVY, NAVY), text(m - 76, 246, "Plug", 16)]
    else:
        p += [path(f"M{m-14},150 L{m+14},150 L{m+26},236 L{m-2},238 Z", "#F5DFA6", "#8A5A00", 3), circle(m, 154, 5, RED, NAVY, 2), line(m - 26, 196, m + 46, 190, STEEL, 5), circle(m - 28, 196, 6, "#FFFFFF", STEEL, 4), text(m + 56, 196, "Safety pin", 16, NAVY, "start"), rect(m - 76, 244, 152, 92, "#F7F7F2", NAVY, 4, 2), ell(m + 8, 282, 42, 24, "#E6B8A6", "#C98F7C", 2), text(m, 326, "Gauze", 16)]
    p += [text(m, 386, t, 17)]
save("cns15/cns15_drains.svg", 960, 476, "Three common surgical drains",
     "Three drawings. Jackson-Pratt: a closed drain with suction. A squeezed bulb pulls fluid out, for smaller amounts. Hemovac: a closed drain with suction. A flattened spring pulls fluid out, and it holds up to 500 mL. Penrose: an open drain with no suction. A soft flat tube with a safety pin through it lets fluid run out onto gauze, which you weigh or describe.", p)

# 11. restart suction
p = [title("Empty it, then restart the suction")]
S = [("Open and pour", ["Point the plug away", "from your face. Do not", "touch the cup with it."]), ("Wipe", ["Wipe the spout and", "the plug with an", "alcohol swab."]), ("Flatten", ["Squeeze out all the air.", "Hold it flat."]), ("Plug while flat", ["Let go. It must stay", "flat. If it fills with air,", "look for a leak."])]
for i, (h, t) in enumerate(S):
    x = 16 + i * 234; m = x + 113
    p += [rect(x, 58, 226, 340, "#FFFFFF", NAVY), num(x + 26, 86, i + 1), text(x + 52, 93, h, 19, NAVY, "start", True)]
    full = path(f"M{m-8},148 C{m-64},164 {m-56},256 {m},260 C{m+56},256 {m+64},164 {m+8},148 Z", GLASS, NAVY, 3)
    flat = path(f"M{m-8},148 C{m-34},166 {m-22},180 {m-26},206 C{m-30},238 {m-20},258 {m},260 C{m+20},258 {m+30},238 {m+26},206 C{m+22},180 {m+34},166 {m+8},148 Z", GLASS, NAVY, 3)
    sp = rect(m - 9, 130, 18, 20, "#DDE3EA", NAVY, 3, 2)
    if i == 0: p += [f'<g transform="rotate(140 {m-20} 190)">' + path(f"M{m-28},148 C{m-84},164 {m-76},256 {m-20},260 C{m+36},256 {m+44},164 {m-12},148 Z", GLASS, NAVY, 3) + path(f"M{m-60},176 C{m-40},196 {m},196 {m+20},178 C{m+10},160 {m},152 {m-12},148 L{m-28},148 C{m-44},154 {m-54},164 {m-60},176 Z", "#C0504D", "#C0504D", 1) + rect(m - 29, 130, 18, 20, "#DDE3EA", NAVY, 3, 2) + "</g>", path(f"M{m+18},244 L{m+20},264", "none", "#C0504D", 6), path(f"M{m-12},254 L{m-6},300 L{m+50},300 L{m+56},254", "none", NAVY, 3), path(f"M{m-9},278 L{m-6},298 L{m+50},298 L{m+53},278 Z", "#C0504D", "#C0504D", 1)]
    if i == 1: p += [full, sp, rect(m - 26, 106, 52, 26, "#FFFFFF", BLUE, 3, 3), text(m, 125, "alcohol", 15, BLUE), path(f"M{m+9},142 L{m+50},152", "none", NAVY, 4), circle(m + 54, 153, 7, NAVY, NAVY)]
    if i == 2: p += [flat, sp, arrow(m - 84, 206, m - 34, 206, RED, 5), arrow(m + 84, 206, m + 34, 206, RED, 5), text(m, 284, "Air out", 17, RED, bold=True)]
    if i == 3: p += [flat, sp, rect(m - 12, 116, 24, 16, NAVY, NAVY, 3, 2), tick(m + 66, 204), text(m, 284, "Suction on", 17, GREEN, bold=True)]
    p += [text(m, 332, t, 16)]
p += [rect(16, 410, 928, 46, TINT, RED), text(480, 439, "A round, full-of-air bulb has no suction. It is the most common reason that a drain stops.", 18, RED, bold=True)]
p[-1] = text(480, 439, "A round bulb, full of air, has no suction. Check it every time you pass the bed.", 18, RED, bold=True)
save("cns15/cns15_reactivate.svg", 960, 472, "Emptying a drain and restarting the suction",
     "Four panels with a bulb drain. 1, open and pour: point the plug away from your face, and do not touch the cup with it. 2, wipe the spout and the plug with an alcohol swab. 3, flatten: squeeze out all the air and hold it flat. 4, put the plug in while it is flat, then let go. It must stay flat. If it fills with air, look for a leak. A note says that a round bulb, full of air, has no suction. Check it every time you pass the bed.", p)

# 12. suture removal
p = [title("Where to cut a suture")]
for i, (h, c) in enumerate([("Right: cut under the knot, at the skin", GREEN), ("Wrong: cut on top, or pull the knot through", RED)]):
    x = 16 + i * 470; m = x + 229
    p += [rect(x, 58, 458, 330, "#FFFFFF", c, 10, 3), (tick if i == 0 else cross)(x + 32, 88), text(x + 56, 94, h, 18, c, "start", True)]
    p += [path(f"M{x+16},222 L{x+442},222 L{x+442},318 L{x+16},318 Z", SKIN, SKIN_D, 2), line(m, 222, m, 296, SKIN_D, 3, "5 5")]
    if i == 0:
        p += [path(f"M{m-62},224 C{m-66},284 {m+66},284 {m+62},224", "none", NAVY, 5), path(f"M{m-62},222 C{m-64},196 {m-44},170 {m-24},162", "none", RED, 5), path(f"M{m+62},222 C{m+64},196 {m+20},176 {m-20},162", "none", RED, 5), circle(m - 24, 160, 8, RED, RED), path(f"M{m-30},154 L{m-44},128 M{m-24},152 L{m-18},126", "none", RED, 4)]
        p += [line(m - 130, 206, m - 48, 214, STEEL, 8), line(m - 130, 224, m - 48, 212, STEEL, 6), text(m - 136, 184, ["Scissors"], 17, NAVY), path(f"M{m-20},152 L{m+36},116 M{m-14},162 L{m+44},128", "none", GREY, 5), text(m + 52, 124, "Forceps lift", 17, NAVY, "start"), text(m + 52, 146, "the knot", 17, NAVY, "start"), arrow(m - 70, 222, m - 70, 222)]
        p.pop(); p += [text(m, 346, ["The part that was outside the skin", "(red) never goes under it."], 18)]
    else:
        p += [path(f"M{m-62},224 C{m-66},284 {m+66},284 {m+62},224", "none", RED, 5), path(f"M{m-62},222 C{m-62},198 {m-44},178 {m-30},172", "none", RED, 5), path(f"M{m+62},222 C{m+64},200 {m+44},180 {m+26},174", "none", RED, 5), circle(m - 32, 170, 8, RED, RED), line(m - 8, 150, m + 14, 186, STEEL, 7), line(m + 14, 150, m - 8, 186, STEEL, 7), arrow(m + 96, 214, m + 96, 152, RED), text(m + 110, 186, "Pull", 17, RED, "start", True), cross(m, 252)]
        p += [text(m, 346, ["Germs on the outside thread are", "dragged through the wound."], 18)]
p += [rect(16, 400, 928, 46, PALE, NAVY), text(480, 429, "Take out every second one first. Edges open? Stop, support with strips, cover, and report.", 18, bold=True)]
save("cns15/cns15_suture.svg", 960, 462, "Where to cut a suture",
     "Two cross-sections of skin with one stitch. Right: forceps lift the knot and scissors cut one thread just under the knot, close to the skin, so that the part that was outside the skin never goes under it. Wrong: the thread is cut on top, or the knot is pulled through, so that germs on the outside thread are dragged through the wound. Take out every second stitch first. If the edges open, stop, support with strips, cover and report.", p)

# 13. staple removal
p = [title("Taking out a staple")]
S = [("Slide under", ["Both lower tips go under", "the middle of the staple."]), ("Squeeze fully", ["The middle bends down.", "Do not lift while you squeeze."]), ("Wait, then lift", ["Both ends are out of the", "skin. Now lift straight up."])]
for i, (h, t) in enumerate(S):
    x = 16 + i * 313; m = x + 151
    p += [rect(x, 58, 302, 300, "#FFFFFF", NAVY), num(x + 28, 88, i + 1), text(x + 56, 95, h, 20, NAVY, "start", True)]
    p += [path(f"M{x+16},216 L{x+286},216 L{x+286},284 L{x+16},284 Z", SKIN, SKIN_D, 2), line(m, 216, m, 278, SKIN_D, 3, "5 5")]
    if i == 0: p += [path(f"M{m-34},244 L{m-52},244 L{m-52},202 L{m+52},202 L{m+52},244 L{m+34},244", "none", GREY, 7), rect(m - 26, 207, 52, 8, NAVY, NAVY, 2, 1), rect(m - 9, 150, 18, 34, NAVY, NAVY, 2, 1), text(m + 26, 168, "Upper jaw", 16, NAVY, "start"), text(m - 20, 190, "Lower tips", 16, NAVY, "end"), line(m - 30, 194, m - 20, 206, NAVY, 2)]
    if i == 1: p += [path(f"M{m-58},230 L{m-60},204 L{m-20},192 L{m},212 L{m+20},192 L{m+60},204 L{m+58},230", "none", GREY, 7), rect(m - 9, 150, 18, 46, NAVY, NAVY, 2, 1), arrow(m - 40, 146, m - 40, 178, RED), arrow(m + 40, 146, m + 40, 178, RED)]
    if i == 2: p += [path(f"M{m-60},188 L{m-60},160 L{m-20},148 L{m},168 L{m+20},148 L{m+60},160 L{m+60},188", "none", GREY, 7), circle(m - 62, 216, 4, RED, RED), circle(m + 62, 216, 4, RED, RED), arrow(m, 206, m, 178, GREEN, 4), tick(m + 92, 160)]
    p += [text(m, 316, t, 17)]
save("cns15/cns15_staple.svg", 960, 376, "Taking out a skin staple in three steps",
     "Three panels. 1, slide both lower tips of the remover under the middle of the staple. 2, squeeze fully; the middle of the staple bends down and the ends come out to the sides. Do not lift while you squeeze. 3, wait until both ends are out of the skin, and then lift straight up.", p)

# 14. evisceration
p = [title("The wound has opened: first minutes")]
p += [rect(20, 58, 920, 74, TINT, RED), text(480, 88, "\"Something gave way.\" A sudden gush of pink fluid. Edges apart, or bowel showing.", 19, RED, bold=True), text(480, 116, "Stay with the client. Do not push anything back in.", 18, RED)]
E = [("Call for help", ["Surgeon and rapid", "response, now. Send", "someone else."]), ("Head low, knees bent", ["Head up a little. This", "takes the pull off", "the abdomen."]), ("Cover", ["Sterile dressing, moist", "with sterile saline.", "Keep it moist."]), ("Nothing by mouth", ["Surgery is likely. Keep", "the IV running, or ask", "for one."]), ("Watch", ["Vital signs, colour,", "bleeding, pain. Stay", "and speak calmly."])]
for i, (h, t) in enumerate(E):
    x = 20 + i * 185
    p += [rect(x, 146, 177, 226, "#FFFFFF", NAVY), num(x + 88, 176, i + 1, RED if i in (0, 2) else NAVY), text(x + 88, 222, textwrap.wrap(h, 13), 19, bold=True), text(x + 88, 290, t, 15.5)]
p += [path("M60,470 L470,470 L470,452 L356,452 C330,440 316,410 296,404 C276,410 262,442 236,452 L150,448 L92,414 L80,424 L136,470", PALE, NAVY, 3), circle(84, 400, 18, SKIN, SKIN_D), path("M104,418 C140,430 170,436 236,436 C258,420 276,392 296,390 C318,392 340,430 360,438 L444,440", "none", SKIN_D, 12), rect(176, 420, 44, 12, "#FFFFFF", BLUE, 3, 3), text(520, 420, "Low Fowler's position, knees bent,", 18, NAVY, "start", True), text(520, 446, "moist sterile cover over the wound", 18, NAVY, "start", True)]
save("cns15/cns15_evisceration.svg", 960, 490, "First minutes when a surgical wound opens",
     "Warning signs: the client says that something gave way, a sudden gush of pink fluid, edges apart or bowel showing. Stay with the client. Do not push anything back in. Five actions. 1, call for help: surgeon and rapid response now, while someone else makes the call. 2, head low, raised only a little, with the knees bent. 3, cover with a sterile dressing moistened with sterile saline and keep it moist. 4, nothing by mouth, because surgery is likely; keep the intravenous line running or ask for one. 5, watch vital signs, colour, bleeding and pain. A drawing shows a client lying with the head slightly raised, knees bent and a cover over the wound.", p)

# 15. NPWT check
p = [title("Check the whole system, from wound to pump")]
p += [path("M30,236 L130,236 C146,296 176,306 206,304 C236,302 254,290 270,236 L360,236 L360,320 L30,320 Z", FAT, SKIN_D, 2), path("M30,236 L130,236 L136,256 L30,256 Z", SKIN, SKIN_D, 2), path("M360,236 L270,236 L264,256 L360,256 Z", SKIN, SKIN_D, 2)]
p += [path("M130,236 C146,294 176,304 206,302 C236,300 254,288 270,236 C240,224 160,224 130,236 Z", "#555B61", NAVY, 2), path("M70,235 C110,232 130,224 200,222 C270,224 290,232 330,235", "none", BLUE, 5), ell(200, 214, 26, 10, GLASS, NAVY, 3)]
p += [path("M200,206 C200,120 330,120 420,150 C500,176 560,190 640,190", "none", "#FFFFFF", 13), path("M200,206 C200,120 330,120 420,150 C500,176 560,190 640,190", "none", NAVY, 3), rect(436, 140, 34, 34, "#FFFFFF", NAVY, 4, 3), text(453, 128, "Clamp", 16)]
p += [rect(640, 104, 260, 206, "#E3E9EF", NAVY, 14, 3), rect(660, 124, 116, 60, "#FFFFFF", NAVY, 6, 2), text(718, 150, "-125", 22, GREEN, bold=True), text(718, 174, "mmHg", 16), rect(796, 124, 86, 166, GLASS, NAVY, 8, 3), path("M799,230 L879,230 L879,280 Q879,287 872,287 L806,287 Q799,287 799,280 Z", "#C98A7A", "#C98A7A", 1), text(839, 212, "Canister", 16), circle(718, 238, 22, "#FFFFFF", GREEN, 4), line(718, 224, 718, 238, GREEN, 4)]
for (x, y, n) in ((200, 270, 1), (336, 206, 2), (400, 118, 3), (718, 284, 4), (839, 258, 5)): p.append(num(x, y, n))
K = [("1 Foam", "Shrunk, firm and wrinkled"), ("2 Film", "Sealed on all sides. No hiss"), ("3 Tubing", "Clamp open. No kinks, not under the client"), ("4 Pump", "On, at the pressure that was ordered"), ("5 Canister", "Colour and amount. Not full")]
for i, (a, b) in enumerate(K):
    x, y = 20 + (i % 2) * 466, 336 + (i // 2) * 50
    p += [rect(x, y, 454, 42, PALE, NAVY), text(x + 14, y + 27, a, 17, NAVY, "start", True), text(x + 112, y + 27, b, 17, NAVY, "start")]
p += [rect(486, 436, 454, 42, TINT, RED), text(713, 463, "Bright red blood: pump off, press, call", 18, RED, bold=True)]
p += [text(200, 344 - 14, "", 15)]
save("cns15/cns15_npwt.svg", 960, 494, "Checking a negative pressure wound therapy system",
     "A wound filled with dark foam and sealed with film is joined by tubing with an open clamp to a pump that shows minus 125 mmHg as an example, with a canister. Five checks. 1, foam: shrunk, firm and wrinkled. 2, film: sealed on all sides, no hiss. 3, tubing: clamp open, no kinks, not under the client. 4, pump: on, at the pressure that was ordered. 5, canister: colour and amount, not full. Warning: bright red blood means pump off, press and call.", p)

# 16. cleaning an incision and a drain site
p = [title("Clean from the cleanest part outward")]
p += [rect(16, 58, 530, 340, "#FFFFFF", NAVY), text(281, 88, "Closed incision", 19, bold=True), rect(40, 104, 300, 280, SKIN, SKIN_D, 6, 2)]
p += [line(190, 128, 190, 362, BEEF, 5)] + [line(180, y, 200, y, NAVY, 3) for y in range(140, 360, 22)]
p += [arrow(170, 236, 170, 142, GREEN), arrow(170, 256, 170, 366, GREEN), arrow(222, 142, 222, 366, NAVY), arrow(138, 142, 138, 366, NAVY), arrow(268, 142, 268, 366, GREY), arrow(92, 142, 92, 366, GREY)]
p += [text(x, 130, n, 17, c, bold=True) for x, n, c in [(92, "3", GREY), (138, "2", NAVY), (170, "1", GREEN), (222, "2", NAVY), (268, "3", GREY)]]
p += [text(356, 136, "1. Along the incision", 17, GREEN, "start", True), text(356, 160, ["From the centre", "to each end."], 16, NAVY, "start")]
p += [text(356, 222, "2. Close beside it", 17, NAVY, "start", True), text(356, 246, "One end to the other.", 16, NAVY, "start")]
p += [text(356, 296, "3. Farther out", 17, GREY, "start", True), text(356, 320, ["Straight lines, moving", "away each time."], 16, NAVY, "start")]
p += [rect(562, 58, 382, 340, "#FFFFFF", NAVY), text(753, 88, "Drain site", 19, bold=True), rect(590, 104, 326, 206, SKIN, SKIN_D, 6, 2)]
p += [circle(753, 207, 84, "none", GREY, 3), circle(753, 207, 56, "none", NAVY, 3), circle(753, 207, 28, "none", GREEN, 4), circle(753, 207, 11, BEEF, SKIN_D, 2), arrow(764, 207, 858, 207, RED)]
p += [text(753, 340, "Start beside the drain,", 17), text(753, 364, "and circle outward.", 17)]
p += [rect(16, 412, 928, 44, PALE, NAVY), text(480, 440, "One gauze, one stroke, then throw it away. Never go back over a clean part.", 18, bold=True)]
save("cns15/cns15_clean.svg", 960, 470, "Cleaning a closed incision and a drain site",
     "Left: a closed incision. First clean along the incision, from the centre to each end. Then clean close beside it, from one end to the other. Then clean farther out, in straight lines, moving away each time. Right: a drain site. Start beside the drain and circle outward. Use one gauze for one stroke, then throw it away. Never go back over a clean part.", p)
