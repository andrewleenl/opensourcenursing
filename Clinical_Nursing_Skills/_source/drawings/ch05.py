"""Original drawings for Chapter 5: python drawings\\ch05.py"""
import math
from svgkit import *

SKIN, SKIN2, OK, AMBER = "#C98F6B", "#8A5A3C", "#EAF3EE", "#FFF6E0"
def line(x1, y1, x2, y2, c=NAVY, w=3, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"{d}/>'
def path(d, c=NAVY, w=3, fill="none", dash=""):
    s = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{s}/>'
def dot(x, y, r, fill, c=NAVY, w=2): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"/>'

# 1. choosing a temperature route
p = [text(480, 36, "Which route for this adult?", 24, bold=True),
     boxed(40, 60, 560, 96, ["1. Is the client awake, able to follow directions, and able to keep", "the lips closed around a probe?", "(No tube or face mask, and no mouth surgery or injury.)"], 17),
     arrow(602, 108, 660, 108, GREEN), text(630, 98, "Yes", 16, GREEN, bold=True),
     boxed(664, 60, 262, 96, ["ORAL", "Hot or cold drink, gum or", "smoking? Wait, or change route."], 16, OK, GREEN, GREEN, True),
     arrow(320, 158, 320, 190, RED), text(336, 181, "No", 16, RED, "start", True),
     boxed(40, 194, 560, 72, ["2. Is one ear clear: no infection, drainage, surgery", "or heavy wax?"], 17),
     arrow(602, 230, 660, 230, GREEN), text(630, 220, "Yes", 16, GREEN, bold=True), boxed(664, 194, 262, 72, ["TYMPANIC"], 18, OK, GREEN, GREEN, True),
     arrow(320, 268, 320, 300, RED), text(336, 291, "No", 16, RED, "start", True),
     boxed(40, 304, 560, 60, ["Use the armpit, on dry, bare skin, high in the axilla"], 17),
     arrow(602, 334, 660, 334, GREEN), boxed(664, 304, 262, 60, ["AXILLARY"], 18, OK, GREEN, GREEN, True),
     boxed(40, 394, 886, 92, ["Does the reading not fit how the client looks, or does treatment depend on an exact temperature?", "Repeat it with another route, then ask about a core method. A RECTAL temperature is the", "closest at the bedside. It is a controlled act: you need an order or the authority to initiate it."], 17, TINT, RED, RED, True)]
save("cns05/cns05_temp_route.svg", 960, 508, "Choosing a temperature route in an adult", "A decision chart. If the client is awake, follows directions and can keep the lips closed around a probe, use the oral route. If not, use the tympanic route when one ear is clear, or the axillary route when neither is. If the reading does not fit the client or treatment depends on an exact temperature, repeat with another route and ask about a core method. A rectal temperature is a controlled act.", p)

# 2. apical site
cx, top = 300, 60
p = [text(480, 36, "Finding the apical site", 24, bold=True),
     path("M120,100 Q300,70 480,100 Q520,112 528,190 L516,470 Q300,520 84,470 L72,190 Q80,112 120,100 Z", "#B98A6C", 2, "#F6E6DA"),
     path("M284,128 h32 l-4,40 l6,220 l-18,46 l-18,-46 l6,-220 z", NAVY, 2, "#ffffff"),
     path("M290,124 Q220,96 120,122", NAVY, 9), path("M310,124 Q380,96 480,122", NAVY, 9)]
for i in range(6):                         # ribs 2 to 7 drawn as pairs of arcs
    y = 172 + i * 44
    for s in (-1, 1):
        p.append(path(f"M{300+s*20},{y} Q{300+s*110},{y-26} {300+s*196},{y+34}", "#8FA5BE", 13))
    p.append(text(262, y + 3, str(i + 2), 15, "#111111", bold=True))
p += [line(395, 112, 395, 440, RED, 3, "9 8"),
      dot(395, 318, 12, RED, "#ffffff", 3), line(284, 172, 316, 172, GREEN, 5),
      arrow(604, 344, 412, 320, RED), text(612, 350, "Apical site", 20, RED, "start", True), text(612, 376, ["5th intercostal space, left", "midclavicular line"], 18, RED, "start"),
      arrow(604, 130, 402, 130), text(612, 126, "Left midclavicular line", 18, anchor="start", bold=True), text(612, 150, "down from the middle of the collarbone", 16, GREY, "start"),
      arrow(604, 208, 322, 172, GREEN), text(612, 206, "Sternal angle", 18, GREEN, "start", True), text(612, 230, ["the ridge where the 2nd rib joins.", "The space below that rib is the 2nd space.", "Count down to the 5th."], 16, GREY, "start"),
      text(100, 530, "Client’s right", 16, GREY), text(500, 530, "Client’s left", 16, GREY), text(700, 470, ["Numbers show the ribs (2 to 7).", "Each space has the number of the rib above it."], 16, GREY)]
save("cns05/cns05_apical_site.svg", 960, 550, "Finding the apical site", "The front of the chest with ribs 2 to 7 numbered. The sternal angle is where the second rib joins the breastbone. Counting down, the apical site is in the fifth intercostal space, below the fifth rib, at the left midclavicular line.", p)

# 3. pulse deficit
beats = [100, 185, 225, 330, 415, 520, 560, 660, 735, 840]; weak = {225, 560}
p = [text(480, 36, "The same 10 heartbeats, counted in two places", 24, bold=True),
     text(40, 80, "Heard at the apex: 10 beats", 18, anchor="start", bold=True), line(40, 150, 920, 150, GREY, 2),
     text(40, 220, "Felt at the wrist: 8 waves", 18, anchor="start", bold=True), line(40, 300, 920, 300, GREY, 2)]
for i, x in enumerate(beats):
    c = RED if x in weak else NAVY
    p += [line(x, 112, x, 150, c, 7), line(x + 13, 124, x + 13, 150, c, 5), text(x + 6, 172, str(i + 1), 16, c, bold=True)]
    if x in weak: p += [path(f"M{x+14},300 q8,-6 18,0", RED, 3), line(x + 22, 232, x + 22, 284, RED, 2, "5 6")]
    else: p.append(path(f"M{x+14},300 q8,-62 20,-40 q12,22 26,40", NAVY, 4))
p += [text(400, 336, "Beats 3 and 7 came too early. The heart had not refilled, so no wave reached the wrist.", 17, RED, bold=True),
      boxed(90, 362, 780, 76, ["Apical rate 104  −  radial rate 88  =  pulse deficit of 16 beats per minute", "Both counted for the same 60 seconds"], 20, bold=True)]
save("cns05/cns05_deficit.svg", 960, 460, "How a pulse deficit happens", "Ten heartbeats are heard at the apex at uneven intervals. Only eight waves are felt at the wrist, because beats 3 and 7 came too early to push out enough blood. An apical rate of 104 minus a radial rate of 88 is a pulse deficit of 16.", p)

# 4. breathing patterns
def waves(x0, x1, y, per, amp):
    n = int((x1 - x0) / per); d = f"M{x0},{y}"
    for i in range(n):
        a = amp(i) if callable(amp) else amp
        d += f" q{per/4},{-2*a} {per/2},0 q{per/4},{0.5*a} {per/2},0"
    return d + f" L{x1},{y}"
rows = [("Normal (eupnea)", "Even and quiet, 12 to 20 a minute", waves(400, 920, 118, 65, 22)),
        ("Fast (tachypnea)", "More than 20 a minute", waves(400, 920, 196, 32, 16)),
        ("Slow (bradypnea)", "Fewer than 12 a minute", waves(400, 920, 274, 130, 22)),
        ("Cheyne–Stokes", "Grows, fades, then stops, in cycles", None), ("No breathing (apnea)", "Call for help at once", None)]
p = [text(480, 36, "One rise and one fall make one breath", 24, bold=True)]
for i, (h, s, d) in enumerate(rows):
    y = 118 + i * 78
    if i % 2 == 0: p.append(f'<rect x="20" y="{y-44}" width="920" height="76" fill="{PALE}"/>')
    p += [text(40, y - 10, h, 19, RED if i == 4 else NAVY, "start", True), text(40, y + 14, s, 16, GREY, "start")]
    if d: p.append(path(d, NAVY, 3.5))
am = [5, 10, 16, 21, 16, 10, 5]
d = "M400,352"
for k in range(2):
    for a in am: d += f" q7,{-2*a} 14,0 q7,{0.5*a} 14,0"
    d += " h64"
p += [path(d, NAVY, 3.5), line(400, 430, 920, 430, RED, 4), line(400, 64, 463, 64, GREEN, 3), line(400, 58, 400, 70, GREEN, 3), line(463, 58, 463, 70, GREEN, 3), text(474, 69, "one breath", 16, GREEN, "start", True)]
save("cns05/cns05_breaths.svg", 960, 480, "Breathing patterns", "Waves show five patterns. Normal breathing is even, 12 to 20 a minute. Tachypnea is more than 20. Bradypnea is fewer than 12. Cheyne-Stokes breathing grows, fades and stops in cycles. Apnea is a flat line: call for help at once. One rise and one fall are marked as one breath.", p)

# 5. cuff size and placement
p = [text(270, 36, "Where the cuff goes", 22, bold=True), text(740, 36, "What a wrong size does", 22, bold=True), line(515, 20, 515, 455, "#B8C4D2", 2),
     path("M60,120 Q150,92 300,112 L360,120 Q430,124 500,140 L500,212 Q420,226 355,220 L300,232 Q150,252 60,232 Z", "#8A5A3C", 2, "#E7C3A8"),
     rect(112, 92, 172, 160, "#4A6C93", NAVY, 8), rect(130, 112, 136, 120, "#CFDCEA", NAVY, 4),
     path("M62,196 Q200,206 352,182 Q430,172 500,178", RED, 5), line(198, 106, 198, 238, "#ffffff", 3, "6 5"),
     line(340, 116, 350, 226, "#8A5A3C", 3), text(396, 262, "elbow crease", 16, GREY), arrow(384, 246, 354, 226, GREY, 2),
     line(285, 78, 343, 78, GREEN, 3), line(285, 70, 285, 86, GREEN, 3), line(343, 70, 343, 86, GREEN, 3), text(314, 64, "3 cm", 17, GREEN, bold=True),
     line(130, 78, 266, 78, NAVY, 3), line(130, 70, 130, 86, NAVY, 3), line(266, 70, 266, 86, NAVY, 3), text(196, 64, "bladder width", 16, bold=True),
     text(430, 162, "brachial artery", 16, RED, bold=True),
     text(50, 300, "Bladder width: about 40% of the arm circumference", 17, anchor="start", bold=True),
     text(50, 330, "Bladder length: 80 to 100% of the arm circumference", 17, anchor="start", bold=True),
     text(50, 360, "Centre of the bladder over the brachial artery", 17, anchor="start", bold=True),
     text(50, 390, "Lower edge 3 cm above the elbow crease", 17, anchor="start", bold=True),
     text(50, 426, "Measure the circumference halfway up the upper arm.", 16, GREY, "start")]
for x, w, h, t, r, c in [(600, 44, 96, "Too small", "reads too HIGH", RED), (740, 74, 128, "Right size", "reads true", GREEN), (880, 108, 152, "Too large", "reads too LOW", RED)]:
    p += [rect(x - 33, 100, 66, 210, "#E7C3A8", "#8A5A3C", 20), rect(x - w/2 if False else x - 41, 205 - h/2, 82, h, "#4A6C93", NAVY, 6), text(x, 344, t, 18, bold=True), text(x, 370, r, 17, c, bold=True)]
p += [text(740, 410, ["Choose the cuff by the arm,", "not by the client’s age or the cuff on the trolley."], 16, GREY)]
save("cns05/cns05_cuff_fit.svg", 980, 465, "Choosing and placing a blood pressure cuff", "The bladder width is about 40 percent of the arm circumference and its length 80 to 100 percent. The centre of the bladder is over the brachial artery and the lower edge is 3 centimetres above the elbow crease. A cuff that is too small reads too high, and one that is too large reads too low.", p)

# 6. position
p = [text(480, 36, "Position for a blood pressure", 24, bold=True), line(40, 500, 920, 500, GREY, 3),
     rect(330, 150, 16, 350, "#B8C4D2", GREY, 3), rect(330, 340, 190, 16, "#B8C4D2", GREY, 3), rect(504, 356, 14, 144, "#B8C4D2", GREY, 3),
     path("M352,190 Q352,176 372,176 L420,176 Q444,178 446,200 L450,338 L352,338 Z", NAVY, 2, "#5E7FA5"),
     dot(402, 122, 38, SKIN, SKIN2), rect(390, 154, 24, 26, SKIN, SKIN, 4),
     path("M352,300 L520,300 Q548,302 548,330 L548,470 L600,484 L600,500 L512,500 L508,344 L352,342 Z", NAVY, 2, "#33465C"),
     path("M400,196 Q424,188 440,204 L500,262 L632,254 Q650,256 650,266 Q650,276 632,276 L492,290 Q480,290 470,282 L402,228 Z", SKIN2, 2, SKIN),
     path("M424,206 L452,192 L492,232 L466,262 Z", NAVY, 2, "#4A6C93"),
     rect(480, 292, 250, 14, "#D9B98C", "#7A5A2E", 3), rect(690, 306, 14, 194, "#D9B98C", "#7A5A2E", 3),
     line(352, 226, 800, 226, RED, 3, "10 8"), dot(377, 226, 9, RED, "#ffffff", 2)]
L = [(195, 120, "Quiet room: no talking,", "by either of you", 350, 124, 372, 124), (150, 300, "Back supported", "", 226, 296, 326, 270), (170, 420, "Bladder empty;", "rested up to 5 minutes", 0, 0, 0, 0)]
p += [text(170, 112, ["Quiet room. No talking", "by either of you"], 18, bold=True), text(170, 190, ["No caffeine, tobacco", "or exercise in the", "last 30 minutes"], 17, GREY), text(170, 290, "Back supported", 18, bold=True), arrow(248, 284, 326, 284), text(170, 350, ["Rest first, up to", "5 minutes"], 18, bold=True), text(170, 430, "Legs uncrossed", 18, bold=True), arrow(244, 424, 500, 424),
      text(815, 216, "Heart level", 18, RED, "start", True) , text(815, 240, ["= middle of", "the cuff"], 17, RED, "start"), text(800, 130, ["Bare arm,", "right cuff size"], 18, bold=True), arrow(736, 140, 486, 206),
      text(810, 340, ["Arm resting on", "a support"], 18, bold=True), arrow(742, 334, 650, 284), text(800, 450, "Feet flat on the floor", 18, bold=True), arrow(700, 458, 608, 490)]
save("cns05/cns05_bp_position.svg", 960, 525, "Position for a blood pressure", "A seated client with the back supported, feet flat and legs uncrossed. The bare arm rests on a table, and the middle of the cuff is level with the heart. The room is quiet, no one talks, the client has rested up to 5 minutes, and has had no caffeine, tobacco or exercise in the last 30 minutes.", p)

# 7. two-step method with an auscultatory gap
def Y(v): return 420 - (v - 60) * 2.7
p = [text(480, 34, "The two-step method (example numbers)", 24, bold=True)]
for v in range(60, 181, 20): p += [line(80, Y(v), 930, Y(v), "#DDE4EC", 1), text(70, Y(v) + 6, str(v), 16, GREY, "end")]
p += [text(22, 250, "mmHg", 16, GREY, "start") if False else text(80, 66, "Cuff pressure, mmHg", 16, GREY, "start"), line(80, Y(60), 80, Y(184), GREY, 2),
      path(f"M95,{Y(60)} L205,{Y(176)} L235,{Y(60)}", GREY, 4), line(400, Y(60), 450, Y(176), NAVY, 5), line(450, Y(176), 905, Y(70), NAVY, 5),
      dot(176.5, Y(146), 8, RED, "#ffffff"), text(168, 172, ["Pulse gone", "at 146"], 16, RED, "end", True), text(214, 136, ["Add 30:", "peak is 176"], 16, anchor="start", bold=True),
      text(170, 455, "Step 1: feel", 19, bold=True), text(318, 300, ["Let the cuff", "down. Wait", "at least", "1 minute."], 16, GREY), text(660, 455, "Step 2: listen, letting down 2 mmHg per beat", 19, bold=True)]
def X(v): return 450 + (176 - v) * 455 / 106
for a, b, c in [(148, 130, GREEN), (110, 84, GREEN)]:
    p.append(path(f"M{X(a)},{Y(a)} L{X(b)},{Y(b)}", c, 13))
    for k in range(int((a - b) / 5) + 1): x = X(a - 5 * k); p.append(line(x, Y(a - 5 * k) + 14, x, Y(a - 5 * k) + 30, GREEN, 4))
p += [arrow(680, 112, X(148) + 6, Y(148) - 10, GREEN), text(688, 108, "148: first tapping = systolic", 18, GREEN, "start", True),
      text(X(120) + 30, Y(120) - 34, ["Silence from 130 to 110:", "the auscultatory gap"], 17, RED, "start", True), arrow(X(120) + 26, Y(120) - 18, X(120) + 6, Y(120) - 6, RED),
      text(826, 300, ["84: silence", "= diastolic"], 18, GREEN, "start", True), arrow(866, 330, X(84) + 6, Y(84) - 6, GREEN),
      line(400, Y(125), 590, Y(125), RED, 2, "7 6"), text(392, Y(125) + 34, ["Pump only to 125 and you", "start in the gap. The first", "sound is then 110."], 16, RED, "start") if False else text(470, 320, ["Pump only to 125 and you start", "in the gap: the first sound you", "hear is at 110, not 148."], 16, RED, "start", True)]
save("cns05/cns05_two_step.svg", 960, 475, "The two-step blood pressure method", "Cuff pressure over time. In step 1 the radial pulse disappears at 146, so the peak for step 2 is 176. In step 2 the first tapping sound is at 148, the systolic pressure. The sounds stop from 130 to 110, the auscultatory gap, then return and stop for good at 84, the diastolic pressure. A cuff pumped only to 125 would give a false systolic pressure of 110.", p)

# 8. orthostatic timeline
p = [text(480, 36, "Orthostatic vital signs: when to measure", 24, bold=True), line(60, 250, 900, 250, NAVY, 5)]
p += [rect(70, 176, 300, 22, "#B8C4D2", GREY, 4), path("M96,172 Q96,152 120,152 L300,156 Q344,158 350,172 Z", NAVY, 2, "#5E7FA5"), dot(92, 154, 16, SKIN, SKIN2), line(84, 198, 84, 226, GREY, 5), line(356, 198, 356, 226, GREY, 5)]
for x in (560, 800): p += [dot(x, 92, 16, SKIN, SKIN2), rect(x - 17, 108, 34, 66, "#5E7FA5", NAVY, 8), line(x - 8, 174, x - 8, 230, "#33465C", 11), line(x + 8, 174, x + 8, 230, "#33465C", 11)]
for x, c in ((70, GREY), (370, GREEN), (440, GREY), (560, GREEN), (800, GREEN)): p.append(dot(x, 250, 11, c, "#ffffff", 3))
p += [text(220, 120, "Lie flat for 5 minutes", 19, bold=True), boxed(285, 274, 130, 62, ["Measure", "BP + pulse"], 17, OK, GREEN, GREEN, True), text(462, 222, "Stand up", 18, bold=True), boxed(495, 274, 130, 62, ["1 minute", "BP + pulse"], 17, OK, GREEN, GREEN, True), boxed(735, 274, 130, 62, ["3 minutes", "BP + pulse"], 17, OK, GREEN, GREEN, True),
      boxed(40, 362, 430, 92, ["Orthostatic hypotension: within 3 minutes of", "standing, systolic falls 20 mmHg or more,", "or diastolic falls 10 mmHg or more"], 18, PALE, NAVY, NAVY, True),
      boxed(490, 362, 430, 92, ["Faint, grey, confused or unsteady?", "Sit or lay the client down now.", "The test is over, and it counts as a finding."], 18, TINT, RED, RED, True)]
save("cns05/cns05_ortho.svg", 960, 475, "Timing of orthostatic vital signs", "The client lies flat for 5 minutes, then blood pressure and pulse are measured. The client stands, and both are measured again at 1 minute and 3 minutes. A fall of 20 systolic or 10 diastolic within 3 minutes of standing is orthostatic hypotension. If the client feels faint, sit or lay them down at once.", p)

# 9. occult hypoxemia
p = [text(480, 36, "Occult hypoxemia: the same client, the same minute", 24, bold=True),
     rect(90, 70, 330, 180, "#222B36", NAVY, 22), text(255, 112, "Oximeter (SpO₂)", 18, "#ffffff"), text(255, 196, "94%", 72, "#9BE7B5", bold=True), text(255, 234, "pulse 96", 18, "#ffffff"),
     rect(540, 70, 330, 180, "#ffffff", RED, 22, 4), text(705, 112, "Arterial blood gas (SaO₂)", 18), text(705, 196, "88%", 72, RED, bold=True), text(705, 234, "the true value", 18, RED),
     text(480, 172, "≠", 56, RED, bold=True),
     boxed(40, 278, 206, 116, ["1. Look", "Breathing hard,", "confused, restless?", "Believe the client."], 17), boxed(265, 278, 206, 116, ["2. Check the signal", "Warm, still finger.", "Does the pulse", "match your count?"], 17),
     boxed(490, 278, 206, 116, ["3. Try again", "Another finger or", "site. Compare with", "earlier readings."], 17), boxed(715, 278, 206, 116, ["4. Still in doubt?", "Act as if oxygen is", "low. Ask about a", "blood gas."], 17, TINT, RED, RED)]
save("cns05/cns05_spo2_gap.svg", 960, 412, "Occult hypoxemia", "An oximeter reads 94 percent while the arterial blood gas shows 88 percent. Four actions: look at the client, check the signal, try another site and compare with earlier readings, and if still in doubt act as if oxygen is low and ask about a blood gas.", p)

# 10. height and waist
p = [text(480, 36, "Measuring height, and where the waist is", 24, bold=True), line(120, 520, 720, 520, GREY, 4), rect(236, 60, 22, 460, "#D9B98C", "#7A5A2E", 3)]
for k in range(22): p.append(line(236, 80 + k * 20, 244 if k % 2 else 250, 80 + k * 20, "#7A5A2E", 2))
p += [rect(236, 86, 120, 14, NAVY, NAVY, 2), dot(292, 134, 33, SKIN, SKIN2), path("M324,132 l9,8 l-9,6", SKIN2, 2, SKIN), dot(312, 128, 3, "#222222"), rect(286, 164, 24, 20, SKIN, SKIN, 3),
      path("M264,196 Q264,180 290,180 L318,180 Q338,184 338,210 L334,330 L264,330 Z", NAVY, 2, "#5E7FA5"), path("M264,330 L334,330 L326,498 L346,508 L346,520 L262,520 L268,420 Z", NAVY, 2, "#33465C"),
      path("M300,200 Q292,260 302,322", SKIN2, 15), line(258, 284, 420, 284, RED, 3, "8 6"),
      line(368, 250, 388, 250, GREEN, 3), line(368, 318, 388, 318, GREEN, 3), line(378, 250, 378, 318, GREEN, 3)]
for y, yy, t in [(96, 98, "Headpiece level, pressing the hair flat"), (148, 136, "Looking straight ahead, ears and eyes level"), (204, 204, "Head, upper back, buttocks and heels touch the rod")]:
    p += [arrow(440, y - 6, 366 if y == 96 else 342, yy - 6 if y == 96 else yy) if y < 200 else "", text(448, y, t, 18, anchor="start", bold=True)]
p += [text(448, 250, "Lowest rib", 17, GREEN, "start", True), arrow(442, 245, 394, 250, GREEN, 2), text(448, 291, "Waist: halfway between the two", 17, RED, "start", True), text(448, 328, "Top of the hip bone", 17, GREEN, "start", True), arrow(442, 323, 394, 319, GREEN, 2),
      text(448, 400, "Breathe in and hold while you read the height", 18, anchor="start", bold=True), text(448, 480, "Shoes off, feet together, heels on the floor", 18, anchor="start", bold=True), arrow(440, 476, 356, 506)]
save("cns05/cns05_height.svg", 1000, 545, "Measuring height and finding the waist", "A person stands against a height rod without shoes. The heels, buttocks, upper back and head touch the rod, the eyes look straight ahead, and the headpiece is level. The waist is halfway between the lowest rib and the top of the hip bone.", p)

# 11. escalation
rows = [("0", "Vital signs at least every 12 hours", "Routine monitoring", PALE, NAVY), ("1 to 4", "At least every 4 to 6 hours", "Tell the RN, who assesses and decides", PALE, NAVY),
        ("3 in one sign", "At least every hour", "Urgent review by the medical team", AMBER, "#7A4B00"), ("5 or 6", "At least every hour", "URGENT: review by a clinician skilled in acute illness", TINT, RED),
        ("7 or more", "Continuous monitoring", "EMERGENCY: critical care or rapid response team, now", RED, "#ffffff")]
p = [text(480, 36, "The higher the NEWS2 score, the faster the response", 24, bold=True), text(260, 72, "Score", 17, GREY, bold=True), text(475, 72, "How often to monitor", 17, GREY, bold=True), text(770, 72, "Who responds", 17, GREY, bold=True)]
for i, (a, b, c, f, t) in enumerate(rows):
    y = 88 + i * 70; s = t if t != "#ffffff" else RED
    p += [rect(190 - 0, y, 750, 60, f, s), text(260, y + 37, a, 19, t, bold=True), text(475, y + 37, b, 17, t), text(770, y + 37 if len(c) < 36 else y + 26, c if len(c) < 36 else textwrap.wrap(c, 34), 17, t, bold=True)]
p += [rect(24, 88, 148, 340, OK, GREEN), text(98, 130, ["Worried", "about the", "client?"], 20, GREEN, bold=True), text(98, 230, ["Go up the", "ladder at", "ANY score."], 18, GREEN, bold=True), text(98, 320, ["A low score", "never rules", "out a sick", "client."], 17, GREEN)]
save("cns05/cns05_ews_ladder.svg", 960, 450, "Responses to a NEWS2 score", "Score 0: monitor at least every 12 hours. Score 1 to 4: at least every 4 to 6 hours, and the RN assesses. A score of 3 in one sign: at least every hour, with an urgent review by the medical team. Score 5 or 6: at least every hour, with an urgent review by a clinician skilled in acute illness. Score 7 or more: continuous monitoring and an emergency response. If you are worried about the client, go up the ladder at any score.", p)
