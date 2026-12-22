"""Original drawings for Chapter 20: python drawings\\ch20.py"""
from svgkit import *

SKIN, SKINL, OK, WHITE, AMB, AMBL, AMBT = "#B97F5A", "#6B3F25", "#EAF3EE", "#FFFFFF", "#FFF6E0", "#8A5A00", "#6B4500"
BLANKET, HAIR, BLOOD = "#BFD4E6", "#3A2A20", "#A3262A"

def path(d, fill="none", stroke=NAVY, sw=3, extra=""): return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def ell(cx, cy, rx, ry, fill=SKIN, stroke=SKINL, sw=3, extra=""): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'
def line(x1, y1, x2, y2, c=NAVY, sw=3, dash=""): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
def num(x, y, n, c=NAVY): return f'<circle cx="{x}" cy="{y}" r="16" fill="{c}"/>' + text(x, y + 6, str(n), 18, "#ffffff", bold=True)
def tick(x, y, c=GREEN): return f'<circle cx="{x}" cy="{y}" r="15" fill="{c}"/>' + path(f"M{x-7},{y} l5,6 l10,-12", "none", "#ffffff", 4)
def cross(x, y, c=RED): return f'<circle cx="{x}" cy="{y}" r="15" fill="{c}"/>' + path(f"M{x-6},{y-6} l12,12 M{x+6},{y-6} l-12,12", "none", "#ffffff", 4)
def limb(pts, w=30, fill=SKIN, edge=SKINL):
    d = "M" + " L".join(f"{x},{y}" for x, y in pts)
    return path(d, "none", edge, w + 6) + path(d, "none", fill, w)
def ptr(x1, y1, x2, y2, c=GREY): return line(x1, y1, x2, y2, c, 2) + f'<circle cx="{x2}" cy="{y2}" r="4" fill="{c}"/>'
def T(x, y, s, size=17, fill=NAVY, bold=False): return text(x, y, s, size, fill, "start", bold)

# 1. newborn: expected and call
p = [text(480, 34, "A healthy full-term newborn at rest", 24, bold=True)]
for x, w, c, f, hd in ((24, 190, NAVY, PALE, "Check"), (224, 270, GREEN, OK, "Expected"), (504, 432, RED, TINT, "Call now if it stays, or the baby looks ill")):
    p += [f'<rect x="{x}" y="52" width="{w}" height="40" rx="8" fill="{c}"/>', text(x + w / 2, 79, hd, 19, "#ffffff", bold=True)]
for i, (a, b, c) in enumerate((("Breathing", ["30 to 60 a minute, uneven,", "pauses of a few seconds"], ["Over 60. Grunting, flaring nostrils,", "skin pulling in, or a long pause"]),
                               ("Heart rate", ["100 to 160 a minute,", "higher when crying"], ["Over 180 at rest. Under 100 and it does", "not rise when you touch the baby"]),
                               ("Temperature", ["36.5 to 37.5 °C", "in the armpit"], ["Under 36.5 or over 37.5 °C after", "you have warmed or cooled the baby"]),
                               ("Colour", ["Pink lips, tongue and gums.", "Hands and feet may be blue"], ["Blue or grey lips, tongue or gums.", "Pale or blotchy skin. SpO₂ under 92%"]),
                               ("Tone", ["Limbs bent, moves all four,", "wakes to feed"], ["Floppy, very stiff, jerking,", "or too sleepy to feed"]))):
    y = 102 + i * 70
    p += [rect(24, y, 190, 62, PALE, NAVY, 8), text(119, y + 37, a, 19, bold=True), rect(224, y, 270, 62, OK, GREEN, 8), text(359, y + 27, b, 17),
          rect(504, y, 432, 62, TINT, RED, 8), text(720, y + 27, c, 17, RED, bold=True)]
save("cns20/cns20_nbranges.svg", 960, 462, "Expected findings and danger signs in a newborn", "A table with five rows. Breathing: expected 30 to 60 a minute, uneven, with pauses of a few seconds; call for over 60, grunting, flaring nostrils, skin pulling in, or a long pause. Heart rate: expected 100 to 160, higher when crying; call for over 180 at rest, or under 100 that does not rise with touch. Temperature: expected 36.5 to 37.5 degrees in the armpit; call if it stays outside this. Colour: expected pink lips, tongue and gums; call for blue, grey, pale or blotchy, or oxygen saturation under 92 percent. Tone: expected bent limbs and waking to feed; call for floppy, stiff, jerking or too sleepy to feed.", p)

# 2. safe skin-to-skin
p = [text(480, 34, "Safe position for skin-to-skin contact", 24, bold=True)]
p += [rect(318, 56, 324, 150, "#F3F6F9", NAVY, 24, 3)]                                        # pillow
p += [path("M318,470 C318,330 344,262 420,246 L540,246 C616,262 642,330 642,470 Z", SKIN, SKINL, 3), rect(446, 196, 68, 66, SKIN, SKIN, 10, 1),
      path("M414,132 C410,60 550,60 546,132 C552,170 540,186 528,190 L432,190 C420,186 408,170 414,132 Z", HAIR, HAIR, 2), ell(480, 144, 52, 64)]
p += [path("M372,470 C366,372 392,348 430,344 L540,344 C580,350 598,380 596,470 Z", BLANKET, "#3F6A92", 3),           # blanket over baby
      ell(484, 306, 52, 46, "#D9A47F", SKINL), path("M434,290 C446,252 524,252 536,294 C516,274 456,274 434,290 Z", "#E9EEF4", "#3F6A92", 2.5)]
p += [path("M446,306 q7,6 14,0", "none", SKINL, 3), path("M433,312 q-8,10 3,13", "#D9A47F", SKINL, 3), path("M444,334 q9,4 16,-3", "none", SKINL, 3)]
p += [limb([(338, 420), (372, 452), (452, 440)], 34), limb([(622, 420), (588, 452), (512, 440)], 34)]
L = [(T(24, 96, ["Parent half sitting,", "awake and able to watch"], 17), None),
     (T(24, 190, ["Baby's face in view,", "turned to one side"], 17, NAVY, True), (222, 200, 442, 318)),
     (T(24, 296, ["Nose and mouth clear", "at all times"], 17, NAVY, True), (222, 302, 430, 326)),
     (T(24, 402, ["Back round, arms and", "legs bent like a frog"], 17), (222, 408, 380, 400)),
     (T(690, 262, ["Neck straight, chin", "up a little, not on chest"], 17, NAVY, True), (684, 272, 530, 330)),
     (T(690, 368, ["Dry baby, chest to chest.", "Warm blanket up to the", "shoulders, not the head"], 17), (684, 380, 590, 372)),
     (T(690, 96, ["A calm helper near.", "No phone, no sleep"], 17), None)]
for t, l in L: p += [t] + ([ptr(*l)] if l else [])
p += [rect(24, 486, 912, 62, TINT, RED), text(480, 511, "Check colour, breathing and tone often in the first 2 hours.", 18, RED, bold=True), text(480, 536, "If the parent is sleepy or unwell, move the baby to the partner or to the cot.", 17)]
save("cns20/cns20_skin2skin.svg", 960, 566, "Safe position for skin-to-skin contact", "A parent, half sitting against a pillow, holds a newborn chest to chest. The baby's head is turned to one side with the face in view. Labels: nose and mouth clear, neck straight with the chin a little up, back round with arms and legs bent, blanket up to the shoulders but not over the head, parent awake, a helper near. A box says to check colour, breathing and tone often in the first 2 hours, and to move the baby if the parent is sleepy.", p)

# 3. heart screen
p = [text(480, 34, "Pulse oximetry screening for heart disease", 24, bold=True), text(480, 62, "24 to 36 hours after birth, baby warm, awake and calm", 18)]
p += [limb([(196, 236), (112, 196), (96, 152)], 34, "#D9A47F"), limb([(256, 236), (338, 200), (356, 156)], 34, "#D9A47F"), limb([(204, 342), (168, 416), (196, 474)], 40, "#D9A47F"), limb([(250, 342), (286, 416), (258, 474)], 40, "#D9A47F"),
      path("M182,222 C190,208 262,208 272,222 C290,260 288,330 262,352 L192,352 C166,330 164,260 182,222 Z", "#D9A47F", SKINL, 3), path("M186,318 L268,318 L262,368 C240,384 214,384 192,368 Z", "#ffffff", NAVY, 3),
      ell(227, 154, 56, 60, "#D9A47F"), path("M207,152 q7,6 14,0 M235,152 q7,6 14,0 M215,182 q12,8 24,0", "none", SKINL, 3)]
p += [rect(78, 140, 36, 22, RED, RED, 5), rect(174, 440, 40, 22, NAVY, NAVY, 5), text(58, 112, ["Right", "hand"], 18, RED, bold=True), T(330, 112, ["Left hand:", "do not use"], 17, GREY), T(60, 452, ["Either", "foot"], 18, NAVY, True), ptr(116, 452, 172, 451, NAVY)]
for i, (c, f, hd, b) in enumerate(((GREEN, OK, "Pass", ["95% or more in the hand and the foot,", "and a difference of 3% or less"]),
                                   (AMBL, AMB, "Repeat in 1 hour", ["90% to 94%, or a difference of more", "than 3%. Third time: it is a fail"]),
                                   (RED, TINT, "Fail: call now", ["Under 90% in the hand or the foot"]))):
    y = 92 + i * 108
    p += [rect(470, y, 466, 94, f, c), text(703, y + 30, hd, 20, AMBT if c == AMBL else c, bold=True), text(703, y + 58, b, 18)]
p += [rect(470, 422, 466, 78, PALE, NAVY), text(703, 452, ["A pass does not rule out every heart problem.", "A baby who looks ill needs help, not a screen."], 17, bold=True)]
save("cns20/cns20_prepost.svg", 960, 516, "Pulse oximetry screening for critical heart disease", "A drawing of a newborn with one sensor on the right hand and one on a foot. The left hand is not used. Pass: 95 percent or more in the hand and the foot, with a difference of 3 percent or less. Repeat in 1 hour: 90 to 94 percent or a difference of more than 3 percent; a third borderline result is a fail. Fail: under 90 percent in the hand or the foot, call now.", p)

# 4. length and height
p = [text(240, 34, "Under 2 years: length, lying down", 22, bold=True), text(740, 34, "Over 2 years: height, standing", 22, bold=True), line(500, 20, 500, 470, "#C9D3DE", 2)]
p += [rect(40, 250, 420, 22, "#E7D3B1", AMBL, 4), rect(40, 120, 20, 152, "#E7D3B1", AMBL, 4), rect(402, 150, 18, 122, "#E7D3B1", AMBL, 4)] + [line(70 + k * 20, 256, 70 + k * 20, 264 if k % 5 else 270, AMBL, 2) for k in range(17)]
p += [limb([(250, 226), (320, 228), (386, 230)], 26, "#D9A47F"), path("M392,244 L392,200 q8,-4 8,6 L400,244 Z", "#D9A47F", SKINL, 3), path("M150,202 C190,190 246,196 262,208 L262,246 L150,246 Z", BLANKET, "#3F6A92", 3), ell(106, 210, 44, 38, "#D9A47F"), path("M100,174 q4,-9 12,0 M96,196 q0,-6 8,-6", "none", SKINL, 3),
      limb([(180, 206), (222, 218)], 18, "#D9A47F")]
p += [text(50, 108, "Fixed", 16, anchor="start"), text(411, 138, "Moves", 16), num(84, 310, 1), T(108, 316, "Crown touches the headboard, eyes straight up", 16.5), num(84, 346, 2), T(108, 352, "Both legs straight, knees down", 16.5), num(84, 382, 3), T(108, 388, "Toes up, feet flat on the footboard", 16.5), num(84, 418, 4), T(108, 424, "Two people. Read to 0.1 cm", 16.5)]
p += [rect(570, 70, 24, 320, "#E7D3B1", AMBL, 4), rect(540, 390, 190, 18, "#E7D3B1", AMBL, 4), rect(570, 108, 124, 14, "#E7D3B1", AMBL, 4)] + [line(576, 130 + k * 18, 584 if k % 5 else 590, 130 + k * 18, AMBL, 2) for k in range(14)]
p += [rect(626, 186, 28, 30, SKIN, SKIN, 4, 1), limb([(628, 300), (628, 378)], 24), limb([(656, 300), (656, 378)], 24), path("M606,214 C616,204 668,204 678,214 L674,312 L610,312 Z", BLANKET, "#3F6A92", 3), limb([(682, 222), (686, 290)], 18), ell(640, 158, 33, 36), path("M608,150 C608,114 672,112 673,148 C652,134 630,136 608,150 Z", HAIR, HAIR, 2),
      path("M668,156 q9,8 1,12", "none", SKINL, 3), path("M610,388 l30,0 M645,388 l28,0", "none", SKINL, 9)]
p += [T(716, 112, ["Headpiece level,", "touches the crown"], 16.5), ptr(712, 115, 690, 115), T(716, 172, ["Looks straight", "ahead"], 16.5), ptr(712, 172, 676, 160), T(716, 262, ["Back against the wall,", "no hair clips"], 16.5), T(716, 344, ["Bare feet, heels", "together and down"], 16.5), ptr(712, 352, 676, 382), text(740, 440, "Read to 0.1 cm, with your eyes level", 16.5)]
p += [rect(40, 456, 880, 1, WHITE, WHITE, 0)]
save("cns20/cns20_length.svg", 960, 476, "Measuring length and height", "Left: a baby lies on a length board. The crown touches a fixed headboard, the eyes look straight up, both legs are straight, and a moving footboard presses flat on the feet. Two people measure, and read to 0.1 centimetre. Right: a child stands against a wall measure with bare feet, heels together, looking straight ahead, with a level headpiece on the crown.", p)

# 5. head tape
p = [text(480, 34, "Head circumference", 24, bold=True)]
def babyhead(x, y):
    return [path(f"M{x-96},{y+6} C{x-100},{y-88} {x+92},{y-110} {x+118},{y-6} C{x+126},{y+44} {x+96},{y+76} {x+62},{y+84} L{x+58},{y+116} L{x-22},{y+116} L{x-26},{y+92} C{x-58},{y+98} {x-76},{y+84} {x-76},{y+64} C{x-92},{y+60} {x-84},{y+46} {x-80},{y+40} C{x-100},{y+38} {x-98},{y+28} {x-90},{y+18} Z", "#D9A47F", SKINL, 3),
            ell(x + 28, y + 26, 15, 22, "#D9A47F", SKINL, 3), path(f"M{x-78},{y-4} q14,-8 24,0", "none", HAIR, 4), path(f"M{x-74},{y+10} q9,-6 17,0", "none", SKINL, 3)]
p += babyhead(230, 190) + [path("M134,174 C170,160 290,160 350,188", "none", "#F2C230", 16), path("M134,174 C170,160 290,160 350,188", "none", AMBL, 2, 'stroke-dasharray="2 9"')]
p += [T(390, 110, "Just above the eyebrows", 17, NAVY, True), ptr(386, 106, 150, 168), T(390, 172, "Biggest part at the back", 17, NAVY, True), ptr(386, 170, 344, 184), T(390, 234, "Above the ears", 17, NAVY, True), ptr(386, 230, 252, 170)]
p += [rect(640, 66, 296, 206, PALE, NAVY), T(660, 96, "Good technique", 19, NAVY, True), T(660, 126, ["Tape that does not stretch", "Remove hats, braids, clips", "Snug, hair pressed flat", "Level all the way round", "Read to 0.1 cm", "Do it again. Keep the largest"], 17)]
for i, (a, c) in enumerate((("Over the ears", RED), ("Slipped down at the back", RED))):
    x = 190 + i * 330
    p += [f'<g transform="translate({x-60},{336}) scale(0.62)">'] + babyhead(110, 100) + [path("M18,86 C60,72 80,92 138,122 C180,136 210,120 228,100" if i == 0 else "M18,86 C70,90 150,140 206,166", "none", "#F2C230", 16), "</g>", cross(x - 88, 350), T(x + 92, 400, ["Over", "the ears"] if i == 0 else ["Too low at", "the back"], 17, RED, True)]
p += [rect(724, 340, 212, 108, OK, GREEN), text(830, 372, ["Growing too fast or", "too slowly matters more", "than one number"], 17, GREEN, bold=True)]
save("cns20/cns20_headtape.svg", 960, 480, "Where the tape goes for head circumference", "A baby's head from the side. The tape runs just above the eyebrows, above the ears, and around the biggest part at the back. Good technique: a tape that does not stretch, no hats or clips, snug and level, read to 0.1 centimetre, and repeat, keeping the largest. Two wrong examples: the tape over the ears, and the tape too low at the back.", p)

# 6. growth pattern
p = [text(480, 34, "One dot is a number. Several dots show growth.", 24, bold=True)]
import math
def curve(k, x0, y0): return "M" + " L".join(f"{x0+t*36:.0f},{y0-(52+ (95+k*1.05)*(1-math.exp(-t/4.2))*1.0 + k*0.30):.0f}" for t in range(0, 11))
for i, (hd, c, pts, note) in enumerate((("Steady", GREEN, [(1, 40), (3, 40), (5, 41), (7, 40), (9, 40)], ["Follows its own line: good growth,", "even near the top or the bottom"]),
                                        ("Crossing lines", RED, [(1, 78), (3, 60), (5, 34), (7, 8), (9, -14)], ["Crosses lines: measure again,", "then tell the provider"]))):
    x0, y0 = 60 + i * 470, 330
    p += [text(x0 + 180, 72, hd, 20, c, bold=True), line(x0, 90, x0, y0, NAVY, 3), line(x0, y0, x0 + 380, y0, NAVY, 3), text(x0 + 180, y0 + 26, "Age", 17)]
    for k, n in ((100, "97th"), (70, "85th"), (40, "50th"), (10, "15th"), (-20, "3rd")):
        p += [path(curve(k, x0, y0), "none", "#7F93A8", 2.5 if k != 40 else 4), T(x0 + 366, y0 - (52 + (95 + k * 1.05) * (1 - math.exp(-10 / 4.2)) + k * 0.30) + 5, n, 15, GREY)]
    xy = [(x0 + t * 36, y0 - (52 + (95 + k * 1.05) * (1 - math.exp(-t / 4.2)) + k * 0.30)) for t, k in pts]
    p += [path("M" + " L".join(f"{a:.0f},{b:.0f}" for a, b in xy), "none", c, 4)] + [f'<circle cx="{a:.0f}" cy="{b:.0f}" r="8" fill="{c}" stroke="#ffffff" stroke-width="2"/>' for a, b in xy] + [text(x0 + 180, y0 + 58, note, 17, c, bold=True)]
p += [text(480, 436, "Made-up curves to show the idea. Plot real children on the WHO Growth Charts for Canada.", 16, GREY)]
save("cns20/cns20_growth.svg", 960, 452, "Reading a pattern on a growth chart", "Two sample growth charts with curves for the 3rd, 15th, 50th, 85th and 97th percentiles. On the left, the dots follow one line, which is steady growth. On the right, the dots start near the 85th percentile and fall across several lines to near the 3rd, which needs a repeat measurement and a report.", p)

# 7. fundus by day
p = [text(480, 34, "Where to feel the top of the uterus (fundus)", 24, bold=True)]
p += [path("M120,64 C96,150 92,230 70,330 C64,400 120,440 170,452 L330,452 C380,440 436,400 430,330 C408,230 404,150 380,64", SKIN, SKINL, 3), path("M188,452 q62,-34 124,0", "none", SKINL, 3)]
for y, t, c in ((214, "Day of birth", RED), (256, "Day 2 or 3", NAVY), (318, "Day 5 to 6", NAVY)):
    p += [path(f"M{250-84},{y+34} C{250-70},{y-10} {250+70},{y-10} {250+84},{y+34}", "none", c, 4, "" if c == RED else 'stroke-dasharray="9 7"')]
p += [ell(250, 206, 8, 10, "#8A5738", SKINL, 3), ptr(500, 108, 262, 202), T(508, 114, "Navel (umbilicus)", 17), line(336, 226, 496, 180, RED, 2), T(508, 176, ["Day of birth: at the navel, or within 1 finger", "above or below it"], 17, RED, True), line(338, 276, 496, 246, NAVY, 2), T(508, 246, ["Day 2 to 3: 1 to 2 fingers below the navel"], 17, NAVY, True),
      line(338, 338, 496, 290, NAVY, 2), T(508, 294, ["After that: about 1 finger (1 cm) lower each day"], 17, NAVY, True), path("M196,418 q54,-18 108,0", "none", SKINL, 4), line(306, 418, 496, 346, NAVY, 2), T(508, 340, ["Day 7 to 10: behind the pubic bone,", "you can no longer feel it"], 17, NAVY, True)]
p += [rect(500, 386, 436, 92, TINT, RED), text(718, 412, "High, or pushed to one side?", 18, RED, bold=True), text(718, 438, ["Think of a full bladder. Help the client", "to pass urine, then feel again."], 17)]
save("cns20/cns20_fundus.svg", 960, 496, "Height of the fundus after birth", "An abdomen seen from the front. On the day of birth, the top of the uterus is at the navel, or within one finger above or below it. On day 2 to 3, it is 1 to 2 fingers below. After that it goes down about 1 finger, or 1 centimetre, each day. By day 7 to 10 it is behind the pubic bone and cannot be felt. If it is high or to one side, think of a full bladder.", p)

# 8. two hands, side view
p = [text(480, 34, "Two hands: one holds, one feels", 24, bold=True)]
p += [rect(40, 330, 620, 26, "#D5DEE8", NAVY, 8), path("M60,330 C70,262 130,250 200,246 C270,214 360,206 420,244 C450,262 470,272 500,276 C560,284 600,300 640,330 Z", SKIN, SKINL, 3),
      path("M286,312 C268,262 296,238 336,238 C390,240 440,262 462,296 C440,322 330,330 286,312 Z", "#D98C8C", "#8E3B3B", 3), text(366, 290, "Uterus", 17, "#4A1515", bold=True), path("M470,300 q22,-14 40,0 q-6,18 -22,18 q-16,0 -18,-18 z", "#F0D9A8", AMBL, 3)]
p += [limb([(210, 130), (256, 190), (282, 226)], 34), path("M268,206 q26,-6 38,14 q4,12 -8,12 l-30,-2 z", SKIN, SKINL, 3), limb([(600, 130), (520, 208), (472, 254)], 34), path("M492,232 q-34,0 -44,26 q0,12 14,12 l36,-10 z", SKIN, SKINL, 3)]
p += [num(172, 112, 2), T(40, 92, "", 17), text(196, 84, ["Side of one hand just above", "the pubic bone: hold first"], 17, RED, bold=True) if False else "", text(700, 92, "", 17)]
p = [q for q in p if q]
p += [text(232, 84, "Second: the other hand feels the top", 17, NAVY, bold=True), text(564, 84, "First: hold here", 17, RED, bold=True), num(640, 120, 1, RED)]
p += [text(96, 384, "Head", 16, GREY), text(600, 384, "Knees bent", 16, GREY), ptr(530, 420, 492, 316, AMBL), text(540, 440, "Pubic bone", 16, AMBT)]
for i, (hd, c, f, b) in enumerate((("Firm", GREEN, OK, ["Like a grapefruit.", "Leave it alone"]), ("Soft (boggy)", RED, TINT, ["Rub in circles until", "firm, call for help,", "empty the bladder"]), ("Why hold?", NAVY, PALE, ["Stops the uterus from", "being pushed down or", "turned inside out"]))):
    y = 60 + i * 130
    p += [rect(690, y, 246, 118, f, c), text(813, y + 30, hd, 19, c, bold=True), text(813, y + 56, b, 17)]
save("cns20/cns20_twohand.svg", 960, 460, "Feeling the fundus with two hands", "Side view of a client lying on the back. First, one hand holds the lower part of the uterus, just above the pubic bone. Second, the other hand feels the top of the uterus. Firm, like a grapefruit: leave it alone. Soft, or boggy: rub in circles until firm, call for help and empty the bladder. The lower hand stops the uterus from being pushed down or turned inside out.", p)

# 9. lochia
p = [text(480, 34, "How much lochia is on the pad in 1 hour?", 24, bold=True)]
for i, (n, h, s, c) in enumerate((("Scant", 24, "under 2.5 cm", NAVY), ("Light", 74, "under 10 cm", NAVY), ("Moderate", 112, "under 15 cm", NAVY), ("Heavy", 188, "pad full in 1 hour", RED))):
    x = 130 + i * 232
    p += [rect(x - 56, 58, 112, 212, "#ffffff", "#8FA3B8", 46, 3), ell(x, 164, 20 + i * 8.5, h / 2, "#B5484B", BLOOD, 1.5), text(x, 300, n, 20, c, bold=True), text(x, 326, s, 17, c, bold=c == RED)]
p += [rect(742, 338, 168, 34, RED, RED, 8), text(826, 361, "Emergency", 18, "#ffffff", bold=True)]
for i, (f, hd, b) in enumerate((("#A3262A", "Rubra", "red, days 1 to 3"), ("#C98378", "Serosa", "pink or brown, from day 3 to 5"), ("#F1E6C8", "Alba", "cream, from about day 10"))):
    x = 40 + (0, 262, 600)[i]
    p += [ell(x + 14, 416, 14, 14, f, GREY, 2), T(x + 38, 410, hd, 18, NAVY, True), T(x + 38, 432, b, 17)]
save("cns20/cns20_lochia.svg", 960, 450, "Amount and colour of lochia", "Four pads with growing stains. Scant, under 2.5 centimetres. Light, under 10 centimetres. Moderate, under 15 centimetres. Heavy, a pad that is full in 1 hour, marked emergency. Below, the colours: rubra is red, days 1 to 3; serosa is pink or brown, from day 3 to 5; alba is cream, from about day 10.", p)

# 10. diapers by day
p = [text(480, 34, "Is the baby getting enough milk? Count the diapers.", 24, bold=True)]
def drop(x, y): return path(f"M{x},{y-13} C{x+12},{y+2} {x+9},{y+13} {x},{y+13} C{x-9},{y+13} {x-12},{y+2} {x},{y-13} Z", "#CFE4F2", "#3F6A92", 2.5)
for i, (d, w, wn, s, f) in enumerate((("Day 1", 1, "1 or more", ["1 or more", "black, sticky"], "#2F3A2E"), ("Days 2 to 3", 2, "2 to 3", ["1 or more", "black to green-brown"], "#5E6B2E"), ("Days 3 to 5", 3, "3 to 5", ["3 to 4", "changing to yellow"], "#A58A2A"), ("Days 5 to 7", 5, "4 to 6", ["3 to 6", "yellow, soft, seedy"], "#E2B93B"))):
    x = 24 + i * 231
    p += [rect(x, 56, 219, 296, PALE, NAVY), f'<rect x="{x+1}" y="57" width="217" height="40" rx="9" fill="{NAVY}"/>', text(x + 110, 84, d, 20, "#ffffff", bold=True), text(x + 110, 126, "Wet", 18, bold=True)] + [drop(x + 110 + (k - (w - 1) / 2) * 34, 152) for k in range(w)] + [text(x + 110, 192, wn, 18),
          line(x + 24, 208, x + 195, 208, "#C9D3DE", 2), text(x + 110, 236, "Stool", 18, bold=True), ell(x + 110, 262, 38, 15, f, GREY, 2), text(x + 110, 302, s, 17)]
p += [rect(24, 366, 912, 64, TINT, RED), text(480, 392, "Call the provider: fewer than this, orange or brick-red stains after day 3,", 18, RED, bold=True), text(480, 416, "a baby too sleepy to feed, or a baby who is yellow.", 18, RED, bold=True)]
save("cns20/cns20_diapers.svg", 960, 446, "Wet diapers and stools in the first week", "Four columns. Day 1: 1 or more wet diapers, and 1 or more black, sticky stools. Days 2 to 3: 2 to 3 wet, 1 or more stools, black to green-brown. Days 3 to 5: 3 to 5 wet, 3 to 4 stools changing to yellow. Days 5 to 7: 4 to 6 wet, 3 to 6 yellow, soft, seedy stools. Call the provider for fewer than this, orange or brick-red stains after day 3, a baby too sleepy to feed, or a baby who is yellow.", p)

# 11. ranges by age
p = [text(480, 34, "Resting heart rate and breathing rate by age", 24, bold=True)]
AG = ("1 month", "1 year", "2 years", "5 years", "10 years", "18 years")
for hd, x0, lo, hi, vals, c, st in (("Heartbeats a minute", 130, 40, 200, ((110, 180), (100, 170), (90, 160), (70, 140), (60, 120), (60, 100)), RED, 40), ("Breaths a minute", 590, 0, 70, ((25, 60), (20, 50), (18, 40), (17, 30), (14, 25), (12, 20)), NAVY, 10)):
    W = 340; X = lambda v: x0 + (v - lo) / (hi - lo) * W
    p += [text(x0 + W / 2, 74, hd, 19, c, bold=True)] + [line(X(v), 92, X(v), 368, "#D5DEE8", 2) + text(X(v), 390, str(v), 16, GREY) for v in range(lo, hi + 1, st)]
    for i, (a, b) in enumerate(vals):
        y = 100 + i * 45
        p += [f'<rect x="{X(a):.0f}" y="{y}" width="{X(b)-X(a):.0f}" height="32" rx="8" fill="{c}"/>', text((X(a) + X(b)) / 2, y + 23, f"{a}–{b}", 18, "#ffffff", bold=True) if X(b) - X(a) > 60 else T(X(b) + 8, y + 23, f"{a}–{b}", 18, c, True)]
        if x0 == 130: p += [text(110, y + 23, AG[i], 17, anchor="end", bold=True)]
        else: p += [text(580, y + 23, AG[i], 17, anchor="end", bold=True)]
save("cns20/cns20_pedranges.svg", 960, 408, "Normal heart rate and breathing rate ranges by age", "Two bar charts. Heart rate: 1 month 110 to 180, 1 year 100 to 170, 2 years 90 to 160, 5 years 70 to 140, 10 years 60 to 120, 18 years 60 to 100. Breathing rate: 1 month 25 to 60, 1 year 20 to 50, 2 years 18 to 40, 5 years 17 to 30, 10 years 14 to 25, 18 years 12 to 20. Both fall with age.", p)

# 12. order of checks
p = [text(480, 34, "Start with what the child will not notice", 24, bold=True)]
for i, (hd, b) in enumerate((("Look", ["Colour, alertness,", "effort of breathing"]), ("Count breaths", ["For 60 seconds,", "before touching"]), ("Listen", ["Apical rate,", "60 seconds"]), ("Sensor", ["SpO₂ on toe", "or finger"]), ("Blood pressure", ["Right cuff,", "calm arm"]), ("Temperature", ["Last: rectal only", "with an order"]))):
    x = 16 + i * 157
    c = (GREEN, GREEN, NAVY, NAVY, AMBL, RED)[i]; f = (OK, OK, PALE, PALE, AMB, TINT)[i]
    p += [rect(x, 96, 143, 128, f, c), num(x + 72, 92, i + 1, c), text(x + 72, 146, hd, 18, AMBT if c == AMBL else c, bold=True), text(x + 72, 174, b, 16)]
    if i < 5: p += [path(f"M{x+146},152 l8,8 l-8,8", "none", GREY, 4)]
p += [text(90, 254, "Quiet, no touch", 17, GREEN, "start", True), text(870, 254, "Most upsetting", 17, RED, "end", True), path("M240,249 L716,249", "none", GREY, 3), path("M706,241 l12,8 l-12,8", "none", GREY, 3), text(480, 290, "Child looks very ill? Do not wait for the full list. Call for help.", 18, RED, bold=True)]
save("cns20/cns20_order.svg", 960, 310, "Order for taking a young child's vital signs", "Six boxes in a row. 1, look at colour, alertness and effort of breathing. 2, count breaths for 60 seconds before you touch. 3, listen to the apical rate for 60 seconds. 4, oxygen sensor on a toe or finger. 5, blood pressure with the right cuff. 6, temperature last, rectal only with an order. If the child looks very ill, call for help.", p)

# 13. signs of hard breathing
p = [text(480, 34, "A child who is working hard to breathe", 24, bold=True)]
p += [path("M370,470 C360,380 366,300 384,268 C404,250 440,246 454,242 L506,242 C520,246 556,250 576,268 C594,300 600,380 590,470 Z", SKIN, SKINL, 3), rect(450, 206, 60, 48, SKIN, SKIN, 10, 1), limb([(384, 284), (336, 360), (322, 452)], 36), limb([(576, 284), (624, 360), (638, 452)], 36),
      ell(480, 148, 62, 70), path("M418,136 C416,62 544,62 542,136 C520,104 440,104 418,136 Z", HAIR, HAIR, 2), path("M446,144 q9,-7 18,0 M496,144 q9,-7 18,0", "none", SKINL, 4), ell(455, 152, 4, 5, SKINL, SKINL, 1), ell(505, 152, 4, 5, SKINL, SKINL, 1),
      path("M466,170 q-8,10 2,12 M494,170 q8,10 -2,12 M470,182 q10,5 20,0", "none", SKINL, 3), ell(480, 200, 11, 7, "#7A3B3B", SKINL, 2)]
p += [path("M464,250 q16,16 32,0", "none", RED, 5), path("M396,316 q18,9 36,6 M392,344 q20,10 42,6 M394,372 q20,10 40,6 M564,316 q-18,9 -36,6 M568,344 q-20,10 -42,6 M566,372 q-20,10 -40,6", "none", RED, 5), path("M424,412 q56,-44 112,0", "none", RED, 5)]
for t, l in ((T(24, 108, ["Head bobs with", "each breath"], 18, NAVY, True), (184, 112, 424, 104)), (T(24, 196, ["Nostrils flare"], 18, NAVY, True), (150, 190, 462, 176)), (T(24, 300, ["Skin pulls in", "between the ribs"], 18, NAVY, True), (176, 304, 392, 330)), (T(24, 420, ["Belly and chest move", "in opposite ways"], 18, NAVY, True), (214, 424, 440, 420)),
             (T(700, 196, ["Grunt at the end", "of each breath"], 18, NAVY, True), (694, 200, 494, 202)), (T(700, 280, ["Skin pulls in above", "the breastbone"], 18, NAVY, True), (694, 282, 500, 256)), (T(700, 372, ["Skin pulls in", "under the ribs"], 18, NAVY, True), (694, 376, 530, 400))): p += [t, ptr(*l)]
p += [rect(690, 66, 246, 84, TINT, RED), text(813, 94, "Late and dangerous", 18, RED, bold=True), text(813, 118, ["quiet chest, slow breaths,", "sleepy, blue or grey"], 17)]
save("cns20/cns20_distress.svg", 960, 486, "Signs of hard breathing in a child", "A child's head and chest with labels. Head bobs with each breath, nostrils flare, a grunt at the end of each breath, skin pulls in above the breastbone, between the ribs and under the ribs, and belly and chest move in opposite ways. Late and dangerous signs: a quiet chest, slow breaths, sleepy, blue or grey.", p)

# 14. cuff
p = [text(480, 34, "Choose the cuff by the arm, not by the age", 24, bold=True)]
for i, (hd, w, l, c, b) in enumerate((("Too small", 44, 128, RED, ["Reading too high"]), ("Right size", 76, 164, GREEN, ["Width about 40% of the arm,", "length 80% to 100%"]), ("Too big", 124, 172, RED, ["Reading too low"]))):
    x = 170 + i * 310
    p += [rect(x - 46, 62, 92, 210, SKIN, SKINL, 30, 3), text(x, 336 - 4, hd, 20, c, bold=True), text(x, 360, b, 17)]
    p += [rect(x - 54, 166 - w / 2, 108, w, "#3F5F86", NAVY, 6), f'<rect x="{x-54}" y="{166-w/2}" width="{l*0.6:.0f}" height="{w}" rx="6" fill="#8FB0D6" stroke="{NAVY}" stroke-width="2"/>', (cross if c == RED else tick)(x - 92, 324)]
p += [text(480, 300, "Light blue: the part that fills with air", 16, GREY)]
p += [rect(24, 400, 912, 46, PALE, NAVY), text(480, 429, "Measure around the arm, halfway from shoulder to elbow. Pick the cuff whose printed range fits.", 17.5, bold=True)]
save("cns20/cns20_cuff.svg", 960, 462, "Cuff size for a child's arm", "Three arms with cuffs. Too small: the reading is too high. Right size: the part that fills with air is about 40 percent of the arm's circumference in width, and 80 to 100 percent in length. Too big: the reading is too low. Measure around the arm halfway from shoulder to elbow, and pick the cuff whose printed range fits.", p)

# 15. dose check flow
p = [text(480, 34, "Four numbers before any dose for a child", 24, bold=True), text(480, 62, "Example: Hibo, 16 kg. Order: acetaminophen 240 mg by mouth every 6 hours if needed", 17)]
for i, (hd, b, r) in enumerate((("Is the dose safe?", ["15 mg/kg × 16 kg"], "= 240 mg ✓"), ("Is the day safe?", ["4 doses × 240 mg = 960 mg", "Limit: 75 mg/kg × 16 kg = 1200 mg"], "Under the limit ✓"), ("How many mL?", ["Bottle: 160 mg in 5 mL", "240 ÷ 160 × 5 mL"], "= 7.5 mL"), ("Does it make sense?", ["One and a half times", "160 mg is 240 mg, so", "1.5 × 5 mL is 7.5 mL"], "Yes ✓"))):
    x = 24 + i * 231
    p += [rect(x, 100, 219, 216, PALE, NAVY), num(x + 110, 98, i + 1), text(x + 110, 146, hd, 19, bold=True), text(x + 110, 180, b if i != 1 else ["4 × 240 mg = 960 mg", "Limit for this child:", "75 × 16 = 1200 mg"], 17), f'<rect x="{x+14}" y="262" width="191" height="40" rx="8" fill="{GREEN}"/>', text(x + 110, 288, r.replace(" ✓", ""), 18, "#ffffff", bold=True)]
    if i < 3: p += [path(f"M{x+221},204 l8,8 l-8,8", "none", GREY, 4)]
p += [rect(24, 334, 912, 62, TINT, RED), text(480, 359, "Any answer looks wrong? Stop, and call the pharmacist or prescriber.", 18, RED, bold=True), text(480, 384, "Weigh the child in kilograms. Do not convert from pounds at the bedside.", 17)]
save("cns20/cns20_dosecheck.svg", 960, 412, "Checking a child's dose in four steps", "An example for a child who weighs 16 kilograms, with an order for acetaminophen 240 milligrams every 6 hours if needed. Step 1, is the dose safe: 15 milligrams per kilogram times 16 is 240 milligrams. Step 2, is the day safe: 4 doses is 960 milligrams, under the limit of 75 times 16, which is 1200 milligrams. Step 3, how many millilitres: from a bottle of 160 milligrams in 5 millilitres, 7.5 millilitres. Step 4, does it make sense. If any answer looks wrong, stop and call.", p)

# 16. same mL, different strength
p = [text(480, 34, "Same 7.5 mL, very different dose", 24, bold=True)]
def syringe(x, y, f, c): return [rect(x, y, 260, 46, "#ffffff", NAVY, 6, 3), f'<rect x="{x+2}" y="{y+2}" width="195" height="42" fill="{f}"/>', rect(x - 26, y + 14, 26, 18, "#ffffff", NAVY, 4, 3), rect(x + 197, y + 2, 12, 42, NAVY, NAVY, 2), line(x + 209, y + 23, x + 300, y + 23, NAVY, 6), line(x + 300, y + 4, x + 300, y + 42, NAVY, 6)] + [line(x + k * 26, y + 46, x + k * 26, y + (34 if k % 5 else 28), NAVY, 2) for k in range(1, 10)] + [text(x + 130, y + 66, "5", 15), text(x + 195, y + 66, "7.5 mL", 16, c, bold=True)]
for i, (hd, st, f, c, bg, res, nt) in enumerate((("Children's liquid", "160 mg in 5 mL", "#F6C6CF", GREEN, OK, "240 mg", "right for a 16 kg child"), ("Infant drops", "80 mg in 1 mL", "#E58B9C", RED, TINT, "600 mg", "two and a half times too much"))):
    x = 24 + i * 466
    p += [rect(x, 56, 446, 260, bg, c), text(x + 223, 88, hd, 20, c, bold=True), text(x + 223, 116, st, 19, bold=True)] + syringe(x + 80, 138, f, c) + [text(x + 223, 254, res, 30, c, bold=True), text(x + 223, 286, nt, 18)]
p += [text(480, 350, "Read the strength on the bottle every time. Teach families the dose in mg and in mL.", 18, bold=True)]
save("cns20/cns20_strength.svg", 960, 370, "Two strengths of acetaminophen liquid", "Two oral syringes, each filled to 7.5 millilitres. Children's liquid, 160 milligrams in 5 millilitres, gives 240 milligrams, right for a 16 kilogram child. Infant drops, 80 milligrams in 1 millilitre, give 600 milligrams, two and a half times too much.", p)

# 17. syringe in the cheek
p = [text(480, 34, "Giving liquid medicine with an oral syringe", 24, bold=True)]
p += [path("M150,470 C150,400 190,372 240,360 L340,360 C392,372 430,400 430,470 Z", BLANKET, "#3F6A92", 3), rect(250, 310, 76, 66, "#D9A47F", "#D9A47F", 10, 1),
      ell(288, 204, 116, 132, "#D9A47F"), path("M176,178 C176,44 400,44 400,178 C364,112 214,112 176,178 Z", HAIR, HAIR, 2), path("M226,194 q16,-12 32,0 M318,194 q16,-12 32,0", "none", SKINL, 4), ell(242, 206, 7, 9, SKINL, SKINL, 1), ell(334, 206, 7, 9, SKINL, SKINL, 1), path("M276,238 q12,10 24,0", "none", SKINL, 3),
      path("M244,268 C262,256 314,256 332,268 C318,300 258,300 244,268 Z", "#7A3B3B", SKINL, 3), path("M258,284 C276,270 300,270 318,284 C304,296 272,296 258,284 Z", "#D98C8C", "#8E3B3B", 2)]
p += ['<g transform="translate(318,274) rotate(14)">', rect(0, -9, 34, 18, "#ffffff", NAVY, 4, 3), rect(34, -19, 150, 38, "#ffffff", NAVY, 6, 3), '<rect x="36" y="-17" width="96" height="34" fill="#F6C6CF"/>', rect(132, -17, 10, 34, NAVY, NAVY, 2), line(142, 0, 214, 0, NAVY, 6), line(214, -18, 214, 18, NAVY, 6), "</g>"]
p += [ptr(296, 404, 330, 280, NAVY), text(290, 430, "Tip between gum and cheek", 17.5, NAVY, bold=True), tick(318, 250) if False else ""]
p = [q for q in p if q]
for i, (g, t) in enumerate(((1, "Child sits up, on a parent's lap"), (1, "Small squirts, 0.5 to 1 mL. Wait for a swallow"), (1, "Syringe marked in mL, made for the mouth"), (0, "Never lying flat, crying or asleep"), (0, "Never to the back of the throat"), (0, "Never in a full bottle or a full meal"), (0, "Never hold the nose or force the mouth"))):
    y = 84 + i * 40
    p += [(tick if g else cross)(566, y), T(592, y + 6, t, 17.5)]
p += [rect(548, 392, 388, 78, AMB, AMBL), text(742, 420, "Cap off the syringe first", 18, AMBT, bold=True), text(742, 446, "Small caps can choke a child", 17, AMBT)]
save("cns20/cns20_cheek.svg", 960, 488, "Giving liquid medicine with an oral syringe", "A child sits up with the mouth open, and the tip of an oral syringe points between the gum and the cheek. Do: child sits up on a parent's lap; small squirts of 0.5 to 1 millilitre, and wait for a swallow; use a syringe marked in millilitres and made for the mouth. Do not: give it lying flat, crying or asleep; aim at the back of the throat; mix it in a full bottle or a full meal; hold the nose or force the mouth. Take the cap off the syringe first, because small caps can choke a child.", p)

# 18. CBI set-up
p = [text(480, 34, "Continuous bladder irrigation", 24, bold=True)]
p += [line(150, 60, 150, 420, GREY, 6), line(100, 62, 200, 62, GREY, 6), line(104, 422, 196, 422, GREY, 8)]
for x, n in ((104, 1), (196, 2)): p += [line(x, 62, x, 78, GREY, 4), rect(x - 34, 78, 68, 116, "#E6F1FA", "#3F6A92", 10, 3), text(x, 128, ["0.9%", "saline"], 16), text(x, 178, f"Bag {n}", 16, bold=True), line(x, 194, x, 222, "#3F6A92", 5)]
p += [path("M104,222 L150,254 L196,222", "none", "#3F6A92", 5), rect(138, 254, 24, 38, "#E6F1FA", "#3F6A92", 5, 3), path("M150,292 L150,330 C150,372 260,392 356,372", "none", "#3F6A92", 6), rect(142, 306, 16, 20, RED, RED, 3)]
p += [path("M470,130 C430,150 420,232 470,268 C500,288 540,288 570,268 C620,232 610,150 570,130 C540,114 500,114 470,130 Z", "#F6E1C0", AMBL, 4), path("M452,208 C470,200 570,200 588,208 C590,240 572,264 560,270 C540,284 500,284 480,270 C468,264 450,240 452,208 Z", "#F3C7C2", "#C98378", 2), text(520, 160, "Bladder", 18, AMBT, bold=True)]
p += [path("M520,200 L520,330 L452,372 L400,372", "none", "#C8A04A", 26), path("M520,200 L520,330 L452,372 L400,372", "none", "#F4E3B5", 20), ell(520, 250, 26, 17, "#E6F1FA", "#3F6A92", 3), path("M520,330 L600,368", "none", "#C8A04A", 24), path("M520,330 L600,368", "none", "#F4E3B5", 18), path("M520,330 L530,400", "none", "#C8A04A", 20), path("M520,330 L530,400", "none", "#F4E3B5", 14)]
p += [rect(352, 360, 50, 24, "#3F6A92", "#3F6A92", 5), rect(594, 354, 34, 30, "#A85B52", "#A85B52", 5), rect(520, 396, 22, 18, "#4C8A66", "#4C8A66", 4), path("M626,372 C680,390 700,400 740,400 L740,426", "none", "#C98378", 8), rect(684, 426, 112, 116, "#ffffff", NAVY, 10, 3), '<rect x="687" y="486" width="106" height="53" fill="#F3C7C2"/>', rect(728, 542, 24, 14, NAVY, NAVY, 3)]
p += [T(236, 92, ["Sterile 0.9% saline only,", "room temperature, hung so it", "runs in by gravity"], 17, NAVY, True), T(180, 322, "Roller clamp sets the rate", 17, RED, True), text(300, 428, ["1. Irrigation port:", "saline in"], 17, "#3F6A92", bold=True), text(530, 440, ["2. Balloon port:", "never for irrigation"], 17, GREEN, bold=True), T(640, 336, ["3. Drainage port:", "urine and saline out"], 17, "#8E3B3B", True), T(812, 446, ["Lower than", "the bladder,", "off the floor.", "Never clamp", "while saline", "runs in"], 17, RED, True), ptr(680, 250, 548, 250), T(686, 246, ["Balloon holds the", "catheter in place"], 17)]
save("cns20/cns20_cbi.svg", 960, 572, "How continuous bladder irrigation is set up", "Two bags of sterile 0.9 percent saline hang on a pole and run by gravity through a Y tube with a roller clamp into port 1 of a three-way catheter. Port 2 is for the balloon and is never used for irrigation. Port 3 drains urine and saline into a bag below the bladder and off the floor. The drain is never clamped while saline runs in.", p)

# 19. colour and rate
p = [text(480, 34, "Let the colour set the rate", 24, bold=True)]
for i, (f, hd, b, c) in enumerate((("#FBF3D0", "Clear or straw", ["Slow down as", "the order allows"], GREEN), ("#F6CFC6", "Light pink", ["Goal. Keep", "the rate"], GREEN), ("#D9605C", "Darker red", ["Speed up,", "check again soon"], AMBL), ("#8E1F22", "Red with clots", ["Speed up, report.", "Watch for a block"], RED), ("#C4161C", "Bright red, thick", ["Speed up, vital", "signs, call now"], RED))):
    x = 20 + i * 186
    tc = AMBT if c == AMBL else c
    p += [rect(x, 60, 176, 226, "#ffffff", c), f'<rect x="{x+40}" y="76" width="96" height="92" rx="8" fill="{f}" stroke="{GREY}" stroke-width="2"/>', text(x + 88, 200, hd, 18, tc, bold=True), text(x + 88, 230, b, 17)]
    if i == 3: p += [ell(x + 70, 140, 10, 6, "#4A0D0F", "#4A0D0F", 1), ell(x + 104, 152, 12, 6, "#4A0D0F", "#4A0D0F", 1), ell(x + 92, 110, 8, 5, "#4A0D0F", "#4A0D0F", 1)]
p += [rect(20, 304, 920, 62, TINT, RED), text(480, 329, "Nothing coming out? Do not speed up. Close the irrigation first.", 19, RED, bold=True), text(480, 354, "More saline into a blocked bladder causes pain, and can tear it.", 17)]
save("cns20/cns20_cbicolour.svg", 960, 382, "Drainage colour and irrigation rate", "Five colours of drainage. Clear or straw: slow down as the order allows. Light pink: the goal, keep the rate. Darker red: speed up and check again soon. Red with clots: speed up, report, and watch for a block. Bright red and thick: speed up, take vital signs and call now. If nothing is coming out, do not speed up; close the irrigation first.", p)

# 20. true urine output
p = [text(480, 34, "How much of it is urine?", 24, bold=True)]
def jug(x, f, h): return [rect(x, 80, 120, 150, "#ffffff", NAVY, 10, 3), f'<rect x="{x+3}" y="{228-h}" width="114" height="{h-1}" rx="4" fill="{f}"/>'] + [line(x, 100 + k * 26, x + 16, 100 + k * 26, NAVY, 2) for k in range(5)]
p += jug(80, "#F3C7C2", 132) + [text(140, 262, "Out: everything", 18, bold=True), text(140, 286, "emptied from the bag", 17), text(140, 318, "2850 mL", 24, "#8E3B3B", bold=True), text(290, 166, "−", 48, bold=True)]
p += jug(380, "#CFE4F2", 108) + [text(440, 262, "In: saline that", 18, bold=True), text(440, 286, "ran in, same hours", 17), text(440, 318, "2400 mL", 24, "#3F6A92", bold=True), text(590, 166, "=", 48, bold=True)]
p += jug(680, "#F5DE8A", 26) + [text(740, 262, "Urine", 18, bold=True), text(740, 286, "in 4 hours", 17), text(740, 318, "450 mL", 24, AMBT, bold=True)]
p += [rect(24, 340, 912, 62, TINT, RED), text(480, 365, "Zero or less than zero means that fluid is staying in the bladder.", 18, RED, bold=True), text(480, 390, "Stop the irrigation, and look for a blocked catheter.", 17)]
save("cns20/cns20_trueoutput.svg", 960, 418, "Working out the true urine output", "Three jugs. Out, everything emptied from the bag, 2850 millilitres, minus in, the saline that ran in during the same hours, 2400 millilitres, equals urine, 450 millilitres in 4 hours. Zero or less than zero means that fluid is staying in the bladder: stop the irrigation and look for a blocked catheter.", p)

# 21. after a death
p = [text(480, 34, "After a death: who does what in Ontario", 24, bold=True)]
for i, (hd, sub, b, c, f) in enumerate((("1. Pronounce", "Say that death has occurred", ["Expected death: an RN or RPN", "who is competent, if the", "employer's policy allows it"], NAVY, PALE), ("2. Certify", "Sign the medical certificate of death", ["Physician or NP. An RN only in", "set cases, never in a hospital.", "Never an RPN"], NAVY, PALE), ("3. Care for the body", "Only when you know who is in charge", ["Is it a coroner's case?", "Ask before you move, wash", "or remove anything"], GREEN, OK))):
    x = 24 + i * 310
    p += [rect(x, 56, 292, 176, f, c), text(x + 146, 88, hd, 21, c, bold=True), text(x + 146, 114, sub, 16, GREY), text(x + 146, 148, b, 17.5)]
    if i < 2: p += [path(f"M{x+295},136 l10,8 l-10,8", "none", GREY, 5)]
p += [rect(24, 250, 602, 190, TINT, RED), text(325, 280, "Stop: the coroner must be told", 20, RED, bold=True), T(44, 310, ["Violence, accident, fall, overdose or suicide", "Sudden and unexpected", "Possible negligence or malpractice", "During or after pregnancy, and linked to it", "Every death in a long-term care home"], 17.5),
      rect(644, 250, 292, 190, AMB, AMBL), text(790, 280, "Also call, within 1 hour", 20, AMBT, bold=True), text(790, 310, ["Trillium Gift of Life", "Network, 1-877-363-8456,", "if the person was 79 or", "younger, in a designated", "hospital. You do not raise", "donation with the family"], 17.5, AMBT)]
save("cns20/cns20_afterdeath.svg", 960, 458, "Roles after a death in Ontario", "Three steps. 1, pronounce: for an expected death, a competent RN or RPN if the employer's policy allows it. 2, certify: a physician or nurse practitioner; an RN only in set cases and never in a hospital; never an RPN. 3, care for the body only when you know who is in charge. The coroner must be told of violence, accident, fall, overdose or suicide, sudden and unexpected death, possible negligence, death linked to pregnancy, and every death in a long-term care home. In a designated hospital, also call Trillium Gift of Life Network within 1 hour if the person was 79 or younger.", p)

# 22. two paths of care
p = [text(480, 34, "Two paths for care of the body", 24, bold=True)]
for x, c, f, hd, items in ((24, GREEN, OK, "Expected death, no coroner", ((1, "Family may help, and may take time"), (1, "Lay flat, one pillow under the head"), (1, "Close the eyes. Dentures in"), (1, "Remove tubes and lines, as policy says"), (1, "Wash, dress, clean pads"), (1, "Follow the family's faith and customs"), (1, "ID band on wrist or ankle"))),
                           (492, RED, TINT, "Coroner's case, or not sure", ((0, "Do not wash or change clothes"), (0, "Do not remove tubes, lines or drains"), (0, "Do not empty or throw out anything"), (0, "Do not tidy the room or the bed"), (1, "Stop the pumps, and leave them connected"), (1, "Cover with a clean sheet"), (1, "Wait for the coroner's instructions")))):
    p += [rect(x, 54, 444, 350, f, c), text(x + 222, 88, hd, 20, c, bold=True)]
    for k, (g, t) in enumerate(items): p += [(tick if g else cross)(x + 34, 118 + k * 41), T(x + 60, 124 + k * 41, t, 17.5)]
p += [text(480, 434, "On both paths: privacy, gentle hands, the person's name, and time for the family.", 18, bold=True)]
save("cns20/cns20_twopaths.svg", 960, 452, "Care of the body with and without a coroner", "Two lists. Expected death with no coroner: family may help, lay flat with one pillow under the head, close the eyes, dentures in, remove tubes and lines as policy says, wash, dress and use clean pads, follow the family's faith and customs, ID band on wrist or ankle. Coroner's case or not sure: do not wash or change clothes, do not remove tubes, lines or drains, do not empty or throw out anything, do not tidy the room; stop the pumps and leave them connected, cover with a clean sheet, and wait for the coroner's instructions.", p)
