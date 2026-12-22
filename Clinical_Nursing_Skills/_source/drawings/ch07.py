"""Original drawings for Chapter 7: python drawings\\ch07.py"""
from svgkit import *

OK, BLUE, HOT, AMBER, AMBT = "#EAF3EE", "#2C6E9B", "#F3C9B5", "#8A5A00", "#FFF6E0"
def line(x1, y1, x2, y2, c=NAVY, sw=3, dash=""): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
def path(d, fill="none", stroke=NAVY, sw=3): return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>'
def title(s): return text(480, 38, s, 24, bold=True)

# 1. numeric rating line
p = [title("Ask for a number at rest, and again with movement")]
X = lambda n: 100 + n * 76
p += [line(X(0), 190, X(10), 190, NAVY, 5)]
for n in range(11):
    p += [line(X(n), 176, X(n), 204, NAVY, 4), text(X(n), 236, str(n), 22, bold=True)]
p += [text(X(0), 268, ["No pain", "at all"], 17), text(X(10), 268, ["Worst pain you", "can imagine"], 17)]
def flag(n, label, c, top):
    return [line(X(n), top + 36, X(n), 168, c, 3), boxed(X(n) - 110, top, 220, 36, label, 17, "#FFFFFF", c, c, True), f'<circle cx="{X(n)}" cy="190" r="11" fill="{c}"/>']
p += flag(2, "At rest: 2", NAVY, 84) + flag(7, "Coughing: 7", RED, 84)
p += [rect(X(0), 306, X(4) - X(0), 14, GREEN, GREEN, 4), text(X(2), 350, "This client can cough and walk when pain is 4 or less", 17, GREEN, bold=True, wrap=34),
      text(700, 350, ["At rest, the pain looks controlled.", "With coughing, it is above the client's goal."], 17, RED, bold=True)]
save("cns07/cns07_numeric_line.svg", 960, 396, "Numeric rating scale used twice",
     "A line numbered 0 to 10. Zero is no pain at all and 10 is the worst pain you can imagine. A client rates pain 2 at rest and 7 with coughing. A green bar from 0 to 4 shows the goal this client set to be able to cough and walk. The pain with coughing is above the goal.", p)

# 2. which scale
p = [title("Which pain scale? Start with the client's own report")]
p += [boxed(290, 62, 380, 56, "Can the client tell you about their pain?", 18, NAVY, NAVY, "#FFFFFF", True, wrap=60),
      arrow(350, 118, 240, 160, GREEN, 4), text(250, 138, "Yes", 18, GREEN, bold=True), arrow(610, 118, 720, 160, RED, 4), text(716, 138, "No", 18, RED, bold=True)]
p += [rect(30, 166, 420, 232, OK, GREEN), text(240, 198, "SELF-REPORT", 20, GREEN, bold=True),
      text(52, 234, "Numbers, 0 to 10", 18, anchor="start", bold=True), text(52, 258, "Most adults and older children", 17, anchor="start"),
      text(52, 296, "Words: none, mild, moderate, severe", 18, anchor="start", bold=True), text(52, 320, "When numbers are hard", 17, anchor="start"),
      text(52, 358, "Faces scale", 18, anchor="start", bold=True), text(52, 382, "From about 4 or 5 years of age", 17, anchor="start")]
p += [rect(510, 166, 420, 232, TINT, RED), text(720, 198, "OBSERVE BEHAVIOUR", 20, RED, bold=True),
      text(532, 234, "FLACC", 18, anchor="start", bold=True), text(532, 258, "Children 2 months to 7 years", 17, anchor="start"),
      text(532, 296, "PAINAD", 18, anchor="start", bold=True), text(532, 320, "Adults with advanced dementia", 17, anchor="start"),
      text(532, 358, "The tool your unit uses", 18, anchor="start", bold=True), text(532, 382, "For example, for a critically ill client", 17, anchor="start")]
p += [rect(30, 418, 900, 92, PALE, NAVY), text(480, 450, "If the client cannot report: look for a cause, ask family what is usual, treat, and watch.", 17, bold=True),
      text(480, 486, "Never use pulse, blood pressure or breathing rate alone to decide whether pain is real.", 18, RED, bold=True)]
save("cns07/cns07_which_scale.svg", 960, 530, "Choosing a pain scale",
     "A decision chart. The first question is whether the client can tell you about their pain. If yes, use self-report: numbers from 0 to 10, words such as mild or severe, or a faces scale from about 4 or 5 years of age. If no, observe behaviour: FLACC for children 2 months to 7 years, PAINAD for adults with advanced dementia, or the tool the unit uses. If the client cannot report, look for a cause, ask the family what is usual, treat and watch. Never use vital signs alone to decide whether pain is real.", p)

# 3. heat
p = [title("Heat: cover it, time it, look under it")]
p += [rect(60, 76, 360, 54, HOT, RED), text(240, 110, "Warm pack, on top of the client", 18, RED, bold=True), rect(60, 136, 360, 54, "#FFFFFF", NAVY), text(240, 169, "Dry cover or towel, every time", 18, bold=True),
      rect(60, 196, 360, 70, "#E7B995", "#8D5A3B"), text(240, 238, "Intact skin, checked first", 18, "#3B2415", bold=True), text(240, 296, "Never lie on the pack. Never pin it in place.", 17, RED, bold=True)]
p += [rect(470, 76, 440, 190, PALE, NAVY), text(690, 108, "Why skin burns", 19, bold=True), text(492, 144, "Just above 43 °C: feels painful", 18, anchor="start"), text(492, 178, "44 °C in the deep layer of the skin: burn", 18, RED, "start", True),
      text(492, 212, "The gap is only about 1 °C, so a client who", 17, anchor="start"), text(492, 238, "cannot feel or report heat has no warning.", 17, anchor="start")]
T = lambda m: 90 + m * 19.5
p += [line(T(0), 374, T(40), 374, NAVY, 5), rect(T(0), 364, T(20) - T(0), 20, HOT, RED, 4)]
for m, a in ((0, ["0 min", "Pack on"]), (5, ["by 5 min", "First look"]), (20, ["20 min", "Pack off, look again"]), (40, ["40 min", "Still red? Report it"])):
    p += [line(T(m), 354, T(m), 394, RED if m == 40 else NAVY, 4), text(T(m), 420, a, 17, RED if m == 40 else NAVY, bold=True)]
p += [text(T(12.5), 346, "keep checking the skin", 17)]
save("cns07/cns07_heat.svg", 960, 462, "Applying heat safely",
     "Three layers: a warm pack on top, a dry cover or towel in the middle, and intact skin that was checked first. The client never lies on the pack. Skin feels pain just above 43 degrees Celsius and burns when its deep layer reaches 44 degrees. A time line shows the pack going on at 0 minutes, the first look at the skin by 5 minutes, the pack coming off at 20 minutes with another look, and a report if the skin is still red at 40 minutes, which is 20 minutes after removal.", p)

# 4. cold cycle
p = [title("Cold: short time on, longer time off")]
U = lambda m: 60 + m * 6.0
def bar(y, seq, lab):
    q = [text(60, y - 14, lab, 18, anchor="start", bold=True)]; t = 0
    for m, on in seq:
        q += [rect(U(t), y, m * 6.0, 46, "#BFD9EA" if on else "#FFFFFF", BLUE if on else GREY, 4)]
        if on: q += [text(U(t + m / 2), y + 30, f"{m} min", 17, NAVY, bold=True)]
        else: q += [text(U(t + m / 2), y + 30, f"off {m} min" + (", so the skin can warm up" if m > 60 else ""), 17, GREY)]
        t += m
    return q
p += bar(92, [(20, True), (120, False)], "Preferred: 20 minutes on, 2 hours off") + bar(194, [(20, True), (40, False), (20, True), (40, False), (20, True)], "Shortest rest: at least twice as long as the treatment")
p += [rect(40, 272, 420, 176, OK, GREEN), text(250, 304, "Adjust the time", 19, GREEN, bold=True), text(62, 338, "Hand or finger: about 5 minutes", 18, anchor="start"), text(62, 372, "Thick muscle: up to 20 minutes", 18, anchor="start"), text(62, 406, "Always a dry cloth between pack and skin", 18, anchor="start", bold=True), text(62, 434, "No tight elastic wrap over the pack", 17, anchor="start")]
p += [rect(500, 272, 420, 176, TINT, RED), text(710, 304, "Take it off now", 19, RED, bold=True), text(522, 338, "Skin very pale, blue-black or blistered", 18, anchor="start"), text(522, 372, "Raised, itchy welts", 18, anchor="start"), text(522, 406, "Shivering or goose bumps", 18, anchor="start"), text(522, 434, "New burning pain or lasting numbness", 18, anchor="start")]
save("cns07/cns07_cold.svg", 960, 468, "Timing and safety of cold",
     "Two time bars. The preferred pattern is 20 minutes on and 2 hours off. The shortest rest is at least twice as long as the treatment, for example 20 minutes on and 40 minutes off. A hand or finger needs only about 5 minutes; thick muscle up to 20. Always use a dry cloth and never a tight elastic wrap. Take the pack off if the skin is very pale, blue-black or blistered, or if there are welts, shivering, goose bumps, new burning pain or lasting numbness.", p)

# 5. sedation ladder
p = [title("The sedation ladder: act before breathing fails")]
rows = [("Awake", "Alert, or sleeping normally and easy to wake", "Safe to continue. Keep monitoring.", OK, GREEN),
        ("A little sleepy", "Wakes easily and stays awake to talk", "Usually safe. Recheck soon.", OK, GREEN),
        ("Too sleepy", "Keeps drifting off while you talk", "STOP: no more opioid. Stay, rouse, count breaths, call.", AMBT, AMBER),
        ("Hard to wake", "Little or no response to voice and touch", "EMERGENCY: stop the opioid, open the airway, call the team.", TINT, RED)]
p += [text(150, 78, "What you find", 18, GREY, bold=True), text(655, 78, "What you do", 18, GREY, bold=True)]
for i, (a, b, c, f, k) in enumerate(rows):
    y = 94 + i * 92
    p += [rect(40, y, 370, 78, f, k), text(60, y + 32, a, 20, k, "start", True), text(60, y + 60, b, 17, NAVY, "start"), arrow(414, y + 39, 444, y + 39, GREY if k == AMBER else k, 4), rect(450, y, 470, 78, "#FFFFFF", k), text(685, y + (34 if len(c) > 48 else 46), c, 18, k if k != AMBER else "#6B4600", bold=True, wrap=44)]
p += [text(480, 486, "Sleepiness usually comes before slow breathing. A normal rate does not prove safety.", 18, bold=True), text(480, 514, "Use the sedation scale and the limits in your agency's policy.", 17, GREY)]
save("cns07/cns07_sedation.svg", 960, 532, "Sedation ladder",
     "Four steps with an action for each. Awake, or sleeping normally and easy to wake: safe to continue and keep monitoring. A little sleepy, wakes easily and stays awake to talk: usually safe, recheck soon. Too sleepy, keeps drifting off while you talk: give no more opioid, stay, rouse, count breaths and call. Hard to wake, little or no response: an emergency, stop the opioid, open the airway and call the team. Sleepiness usually comes before slow breathing, so a normal rate does not prove safety.", p)

# 6. oxygen hides hypoventilation
p = [title("Why a good SpO₂ on oxygen can fool you")]
def panel(x, head, spo2, end, c, note):
    q = [rect(x, 64, 430, 300, "#FFFFFF", NAVY), text(x + 215, 96, head, 20, bold=True), line(x + 40, 118, x + 40, 322, GREY, 2), line(x + 40, 322, x + 400, 322, GREY, 2), text(x + 220, 348, "Time after breathing becomes too shallow", 17, GREY)]
    q += [path(f"M{x+40},300 C{x+160},292 {x+280},236 {x+392},214", "none", RED, 5), text(x + 236, 300, "CO₂ is rising", 18, RED, "start", True)]
    q += [path(spo2, "none", BLUE, 5), text(x + 60, 134, "SpO₂", 18, BLUE, "start", True), text(x + 396, end, note, 18, c, "end", True)]
    return q
p += panel(30, "Room air", "M70,150 C200,152 300,170 422,206", 134, BLUE, "falls: you are warned") + panel(500, "Extra oxygen", "M540,150 C680,150 780,151 892,153", 134, RED, "looks normal: no warning")
p += [rect(30, 382, 900, 70, PALE, NAVY), text(480, 410, "A pulse oximeter measures oxygen, not breathing. Count the breaths and check sedation.", 18, bold=True), text(480, 438, "Capnography measures exhaled CO₂, so it can warn you earlier.", 18)]
save("cns07/cns07_oxygen_hides.svg", 960, 470, "Supplemental oxygen can hide shallow breathing",
     "Two simple graphs after breathing becomes too shallow. On room air, carbon dioxide rises and the oxygen saturation falls, which warns the nurse. With extra oxygen, carbon dioxide rises in the same way but the oxygen saturation stays normal, so there is no warning. A pulse oximeter measures oxygen, not breathing. Count the breaths and check sedation. Capnography measures exhaled carbon dioxide and can warn earlier. The curves show the idea, not measured values.", p)

# 7. PCA loop
p = [title("The built-in brake: a sleepy client stops pressing")]
p += [boxed(60, 76, 210, 70, ["Client feels pain", "and presses"], 18, OK, GREEN, GREEN, True), boxed(375, 76, 210, 70, ["Pump gives one", "small dose"], 18, OK, GREEN, GREEN, True), boxed(690, 76, 210, 70, ["Lockout: extra", "presses give nothing"], 18, OK, GREEN, GREEN, True),
      arrow(274, 111, 368, 111, GREEN, 4), arrow(589, 111, 683, 111, GREEN, 4), arrow(795, 150, 795, 196, GREEN, 4), boxed(690, 202, 210, 70, ["Too much? Client", "gets sleepy"], 18, OK, GREEN, GREEN, True), arrow(686, 237, 592, 237, GREEN, 4),
      boxed(375, 202, 210, 70, ["Sleepy client", "does not press"], 18, OK, GREEN, GREEN, True), arrow(371, 237, 277, 237, GREEN, 4), boxed(60, 202, 210, 70, ["Drug level falls,", "client wakes up"], 18, OK, GREEN, GREEN, True), arrow(165, 198, 165, 152, GREEN, 4)]
p += [rect(60, 300, 840, 112, TINT, RED), text(480, 332, "Someone else presses while the client sleeps", 20, RED, bold=True), text(480, 364, "The safety step is gone. Doses keep coming, sedation deepens, and breathing can stop.", 18), text(480, 394, "Only the client presses. Not family, not friends, not staff.", 19, RED, bold=True)]
save("cns07/cns07_pca_loop.svg", 960, 430, "Why only the client presses the PCA button",
     "A loop of six steps. The client feels pain and presses. The pump gives one small dose. During the lockout, extra presses give nothing. If the dose is too much, the client gets sleepy. A sleepy client does not press. The level falls and the client wakes up. Below, a warning: if someone else presses while the client sleeps, this safety step is gone, doses keep coming, sedation deepens and breathing can stop. Only the client presses.", p)
