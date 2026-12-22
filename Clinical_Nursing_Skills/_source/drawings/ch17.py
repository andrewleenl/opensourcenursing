"""Original drawings for Chapter 17: python drawings\\ch17.py"""
from svgkit import *

SKIN, SKINL, BED, OK, BLOOD, WHITE, GOWN, GOWNL, AMB, AMBL, AMBT, PILLOW, SHEET = "#C98F68", "#7A4A2E", "#D5DEE8", "#EAF3EE", "#A3262A", "#FFFFFF", "#BFD4E6", "#3F6A92", "#FFF6E0", "#8A5A00", "#6B4500", "#FBEFC9", "#F3F6F9"

def path(d, fill="none", stroke=NAVY, sw=3, extra=""): return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def ell(cx, cy, rx, ry, fill=SKIN, stroke=SKINL, sw=3, extra=""): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'
def line(x1, y1, x2, y2, c=NAVY, sw=3, dash=""): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
def num(x, y, n, c=NAVY): return f'<circle cx="{x}" cy="{y}" r="16" fill="{c}"/>' + text(x, y + 6, str(n), 18, "#ffffff", bold=True)
def tick(x, y, c=GREEN): return f'<circle cx="{x}" cy="{y}" r="17" fill="{c}"/>' + path(f"M{x-8},{y} l6,7 l11,-14", "none", "#ffffff", 4)
def cross(x, y, c=RED): return f'<circle cx="{x}" cy="{y}" r="17" fill="{c}"/>' + path(f"M{x-7},{y-7} l14,14 M{x+7},{y-7} l-14,14", "none", "#ffffff", 4)
def limb(pts, w=30, fill=SKIN, edge=SKINL):
    """a bent limb: pts = [(x, y), ...]"""
    d = "M" + " L".join(f"{x},{y}" for x, y in pts)
    return path(d, "none", edge, w + 6) + path(d, "none", fill, w)

# 1. fasting
p = [text(480, 34, "When to stop eating and drinking before anesthesia", 24, bold=True),
     text(480, 62, "Shortest times for a planned procedure. The order for this client decides.", 17)]
X = lambda h: 905 - h * 78          # hours before anesthesia
for h in range(0, 9):
    p += [line(X(h), 92, X(h), 372, "#C9D3DE", 2), text(X(h), 84, f"{h} h", 16, RED if h == 0 else GREY, bold=h == 0)]
for i, (h, a, b) in enumerate(((6, "Solid food, milk, infant formula", "Stop 6 h before"), (4, "Breast milk", "Stop 4 h before"), (2, "Clear fluids: adults", "Stop 2 h before"), (1, "Clear fluids: infants and children", "Stop 1 h before"))):
    y = 104 + i * 68
    p += [f'<rect x="40" y="{y}" width="{X(h)-40}" height="46" rx="6" fill="{GREEN}"/>', f'<rect x="{X(h)}" y="{y}" width="{905-X(h)}" height="46" rx="6" fill="{TINT}" stroke="{RED}" stroke-width="2"/>',
          text(54, y + 30, a, 17 if i != 0 else 15.5, "#ffffff", "start", True)]
    p += [text((X(h) + 905) / 2, y + 30, b, 16, RED, bold=True)] if h >= 2 else [line(X(h) + 39, y + 46, X(h) - 20, y + 66, RED, 2), text(X(h) - 28, y + 74, b, 16, RED, "end", True)]
p += [line(905, 92, 905, 372, RED, 4), text(40, 404, "Green: allowed.   Pale red: nothing.", 17, anchor="start", bold=True), text(920, 409, "0 h = anesthesia", 17, RED, "end", True),
      rect(40, 420, 430, 108, OK, GREEN), text(255, 446, "Clear fluids", 18, GREEN, bold=True), text(255, 470, ["Water, juice without pulp,", "black tea or coffee, clear", "carbohydrate drinks"], 16.5),
      rect(490, 420, 430, 108, AMB, AMBL), text(705, 446, "May need a different plan", 18, AMBT, bold=True), text(705, 470, ["Slow stomach emptying, trouble swallowing,", "bowel blockage, GLP-1 drugs:", "tell the anesthesia team"], 16.5, AMBT)]
save("cns17/cns17_fasting.svg", 960, 546, "Fasting times before planned anesthesia", "A time chart that counts down the hours to anesthesia. Solid food, milk and infant formula stop 6 hours before. Breast milk stops 4 hours before. Clear fluids stop 2 hours before for adults and 1 hour before for infants and children. Clear fluids are water, juice without pulp, black tea or coffee, and clear carbohydrate drinks. People with slow stomach emptying, trouble swallowing, bowel blockage or GLP-1 drugs may need a different plan, so tell the anesthesia team.", p)

# 2. what comes off and when
def glasses(x, y, c=NAVY): return ell(x - 24, y, 18, 14, "#EAF2FA", c, 4) + ell(x + 24, y, 18, 14, "#EAF2FA", c, 4) + path(f"M{x-6},{y-3} q6,-7 12,0", "none", c, 4)
def aid(x, y, c=NAVY): return path(f"M{x-8},{y+14} C{x-26},{y-4} {x-12},{y-24} {x+4},{y-16} C{x+14},{y-10} {x+4},{y+2} {x+8},{y+14}", "none", c, 6) + ell(x + 10, y + 17, 7, 6, "#E7C9A9", c, 3)
def teeth(x, y, c=NAVY): return path(f"M{x-30},{y-6} q30,-18 60,0 q2,18 -8,20 q-22,-10 -44,0 q-10,-2 -8,-20 z", "#E8A3A3", c, 3) + "".join(rect(x - 22 + k * 11, y - 2, 10, 13, "#ffffff", c, 3, 1.5) for k in range(4))
def ring(x, y, c=NAVY): return ell(x, y + 5, 15, 15, "none", "#B8860B", 6) + path(f"M{x-8},{y-14} l8,-8 l8,8 l-8,8 z", "#CFE4F2", c, 2)
p = [text(480, 34, "What comes off, and when", 24, bold=True)]
for x, c, f, tc, hd, sub in ((24, NAVY, PALE, NAVY, "Before leaving the unit", "Off, labelled and charted"), (334, GREEN, OK, GREEN, "At the last moment", "Keep on while the client needs to"), (644, RED, TINT, RED, "Never take off", "Tell the operating room about")):
    p += [rect(x, 54, 292, 392, f, c), text(x + 146, 84, hd, 20, tc, bold=True)]
p += [ring(62, 132), text(96, 130, ["Rings, watches, chains,", "all body piercings"], 16.5, anchor="start"), text(44, 188, ["Own clothes, underwear", "as policy says: clean gown"], 16.5, anchor="start"), text(44, 246, ["Make-up, lotion, hairpins"], 16.5, anchor="start"), text(44, 282, ["Contact lenses"], 16.5, anchor="start"),
      text(44, 318, ["Nail polish and artificial nails,", "as policy says. At least one", "finger must be bare for the", "oximeter."], 16.5, anchor="start"), text(44, 420, "Ring stuck? Report it early.", 15.5, RED, "start", True)]
p += [text(480, 112, ["Keep these on while the client", "needs to see, hear and speak"], 16.5), glasses(388, 178), text(440, 184, "Glasses", 18, anchor="start", bold=True), aid(388, 242), text(440, 248, "Hearing aids", 18, anchor="start", bold=True), teeth(388, 306), text(440, 312, "Dentures", 18, anchor="start", bold=True),
      text(480, 356, ["Send the case with the client.", "Give them back as soon as", "the client wakes."], 16.5, GREEN, bold=True)]
p += [rect(690, 112, 200, 40, WHITE, NAVY, 20), rect(706, 120, 110, 24, SHEET, GREY, 4, 1.5), text(761, 138, "name, number", 15, GREY), text(790, 180, ["Identification band", "Allergy band"], 17, RED, bold=True), line(664, 224, 916, 224, RED, 2), text(790, 252, "Tell the operating room about:", 16.5, RED, bold=True),
      text(664, 282, ["Loose teeth, caps, bridges", "Pacemaker or defibrillator", "Joint or other metal implants", "Insulin pump, glucose sensor", "Medication patches"], 16.5, NAVY, "start")]
save("cns17/cns17_last.svg", 960, 466, "What to remove before surgery, and when", "Three columns. Before leaving the unit, take off rings, watches, chains, piercings, own clothes, make-up, hairpins, contact lenses, and nail polish as policy says, with at least one bare finger for the oximeter. Report a ring that will not come off. At the last moment, take off glasses, hearing aids and dentures, send the case with the client, and give them back as soon as the client wakes. Never take off the identification band or allergy band. Tell the operating room about loose teeth, pacemakers, implants, insulin pumps, glucose sensors and medication patches.", p)

# 3. safe surgery checklist
p = [text(480, 34, "Three stops in the operating room", 24, bold=True)]
for i, (hd, when, items) in enumerate((("Briefing", "before anesthesia starts", ["Who are you? Two identifiers", "Which operation, which side?", "Consent signed and correct?", "Allergies? Latex?", "When did you last eat and drink?", "Test results and images here?", "Hard airway, blood loss risk?"]),
                                      ("Time out", "before the incision", ["Everyone stops", "Team says names and roles", "Client, operation, side: agreed", "Antibiotic given in time?", "Clot prevention in place?", "Expected problems?"]),
                                      ("Debriefing", "before the client leaves", ["What was done", "Sponges, needles and", "instruments counted", "Specimens labelled", "Equipment problems", "Plan for recovery: pain,", "bleeding, drains, orders"]))):
    x = 24 + i * 310
    p += [rect(x, 54, 292, 316, "#ffffff", NAVY), f'<rect x="{x+1}" y="55" width="290" height="66" rx="9" fill="{NAVY}"/>', text(x + 146, 82, f"{i+1}. {hd}", 21, "#ffffff", bold=True), text(x + 146, 108, when, 16.5, "#ffffff"), text(x + 20, 152, items, 17, NAVY, "start", lead=1.72)]
    if i < 2: p += [path(f"M{x+294},212 l12,10 l-12,10", "none", RED, 5)]
p += [rect(24, 388, 912, 62, OK, GREEN), text(480, 413, "Your preoperative checklist feeds the first stop.", 18, GREEN, bold=True), text(480, 438, "If one item is missing or does not match, the client waits until it is settled.", 17)]
save("cns17/cns17_checklist.svg", 960, 468, "The three phases of the surgical safety checklist", "Three panels. One, briefing, before anesthesia starts: identity, operation and side, consent, allergies and latex, last food and drink, test results, airway and blood loss risk. Two, time out, before the incision: everyone stops, names and roles, client, operation and side agreed, antibiotic, clot prevention, expected problems. Three, debriefing, before the client leaves: what was done, counts, specimens labelled, equipment problems, and the plan for recovery. The preoperative checklist feeds the first stop. If an item is missing or does not match, the client waits.", p)

# 4. first look on arrival
p = [text(480, 34, "The first look, in order", 24, bold=True), rect(40, 64, 330, 560, BED, NAVY, 22, 3), rect(118, 78, 174, 92, WHITE, "#8DA2B8", 16, 2)]
p += [limb([(150, 226), (116, 320), (112, 408)], 26), limb([(260, 226), (294, 320), (298, 408)], 26), limb([(182, 400), (172, 500), (170, 590)], 34), limb([(228, 400), (238, 500), (240, 590)], 34)]
p += [path("M146,204 q59,-26 118,0 l8,90 l-4,130 h-126 l-4,-130 z", GOWN, GOWNL, 3), ell(205, 136, 34, 42), ell(193, 132, 3.5, 4, NAVY, NAVY, 1), ell(217, 132, 3.5, 4, NAVY, NAVY, 1), path("M195,156 q10,6 20,0", "none", SKINL, 3), rect(176, 312, 58, 70, WHITE, GREY, 5, 2)]
p += [path("M112,396 C60,380 52,300 54,220", "none", "#6C8BA8", 4), path("M236,362 q70,20 70,140", "none", "#8A5A3C", 4), rect(292, 500, 30, 44, "#F3D3D3", BLOOD, 8, 2)]
pts = {1: (205, 152), 2: (164, 236), 3: (112, 372), 4: (205, 106), 5: (205, 346), 6: (306, 480), 7: (170, 540)}
R = [(1, "Airway", "Talking? Snoring or noisy? Suction and oxygen ready?"), (2, "Breathing", "Count for a full minute. Oxygen saturation. Effort."), (3, "Circulation", "Pulse, blood pressure, colour, warmth."),
     (4, "Awake?", "Sedation, orientation. Check before any opioid."), (5, "Dressing, and under the client", "Mark the edge of any drainage. Feel the sheet."), (6, "Lines, drains, catheter", "Trace each one. Is it open? Is it draining?"), (7, "Legs and feet", "Can they move and feel? Warm?")]
for n, (x, y) in pts.items(): p += [num(x, y, n, RED if n < 4 else NAVY)]
for i, (n, a, b) in enumerate(R):
    y = 74 + i * 68
    p += [rect(396, y, 540, 58, TINT if n < 4 else PALE, RED if n < 4 else NAVY), num(424, y + 29, n, RED if n < 4 else NAVY), text(452, y + 24, a, 18, RED if n < 4 else NAVY, "start", True), text(452, y + 46, b, 16.5, NAVY, "start")]
p += [rect(396, 554, 540, 70, AMB, AMBL), text(666, 582, "Then: pain, nausea, temperature, urine, and the orders.", 17, AMBT, bold=True), text(666, 607, "Stop and call for help if 1, 2, 3 or 4 is not right.", 17, RED, bold=True)]
save("cns17/cns17_first.svg", 960, 642, "First assessment after surgery, in order", "A client lying in bed seen from above, with seven numbered points. 1 airway: talking, snoring, suction and oxygen ready. 2 breathing: count for a full minute, oxygen saturation, effort. 3 circulation: pulse, blood pressure, colour, warmth. 4 awake: sedation and orientation, before any opioid. 5 dressing and under the client: mark drainage and feel the sheet. 6 lines, drains and catheter: trace each one. 7 legs and feet: movement, feeling, warmth. Then pain, nausea, temperature, urine and the orders. Stop and call for help if 1 to 4 are not right.", p)

# 5. bleeding hides under the client
p = [text(480, 34, "A clean dressing does not rule out bleeding", 24, bold=True)]
for x0, ttl, c in ((24, "What you see from the door", RED), (494, "What you find when you check", GREEN)): p += [rect(x0, 54, 442, 300, "#ffffff", c), text(x0 + 221, 84, ttl, 18, c, bold=True)]
def trunk(cx, blood):
    q = [rect(cx - 190, 262, 380, 44, SHEET, NAVY, 10, 3), ell(cx, 206, 132, 58), path(f"M{cx-34},150 q34,-12 68,0 l2,12 q-36,-12 -72,0 z", WHITE, GREY, 3)]
    if blood: q += [path(f"M{cx+32},158 C{cx+92},164 {cx+140},196 {cx+118},246", "none", BLOOD, 8), ell(cx + 64, 266, 100, 10, BLOOD, BLOOD, 1)]
    return q
p += trunk(245, False) + [text(245, 132, "dry dressing", 16.5), text(245, 336, "Looks fine", 18, RED, bold=True)]
p += trunk(715, True) + [limb([(918, 247), (872, 252)], 20), path("M878,252 C850,256 824,258 796,258", "none", "#2F5D8C", 26), path("M878,252 C850,256 824,258 796,258", "none", "#8FB6DC", 20), text(892, 218, "glove", 16, "#2F5D8C", bold=True), text(715, 132, "blood runs down the side", 16.5, BLOOD, bold=True), text(690, 336, "Slide a gloved hand underneath", 17, GREEN, bold=True)]
p += [rect(24, 372, 912, 122, TINT, RED), text(480, 400, "Also think of bleeding you cannot see", 18, RED, bold=True), text(480, 428, ["Fast pulse, fast breathing, pale or grey, cold, restless, less urine, a hard or growing belly, a drain that fills fast.", "Blood pressure can stay normal until late."], 16.5), text(480, 480, "Call now. Do not wait for the next set of vital signs.", 17, RED, bold=True)]
save("cns17/cns17_bleeding.svg", 960, 512, "Look for blood under the client", "Two cross-sections of a trunk lying on a bed. Left: from the door, the dressing on top is dry and looks fine. Right: blood has run down the side and pooled on the sheet under the client, where a gloved hand finds it. Below: signs of hidden bleeding are a fast pulse, fast breathing, pale or grey and cold skin, restlessness, less urine, a hard or growing belly, and a drain that fills fast. Blood pressure can stay normal until late. Call now.", p)

# 6. example monitoring schedule
p = [text(480, 34, "One example of a monitoring schedule", 24, bold=True), text(480, 62, "Your agency's policy and the surgeon's order come first.", 17, RED, bold=True)]
for x, w, c, a, b, k in ((40, 250, RED, "Recovery room", ["Oxygen level: all the time", "Breathing, pulse, pressure:", "every 5 to 15 min"], 18), (300, 270, AMBT, "Back on the unit", ["On arrival, then", "every hour for 4 hours"], 5), (580, 340, NAVY, "After that", ["Every 4 hours while recovering", "At least every 12 hours in any", "acute care hospital stay"], 3)):
    p += [line(x + 8, 130, x + w - 8, 130, c, 6), text(x + w / 2, 102, a, 19, c, bold=True), text(x + w / 2, 178, b, 16.5)]
    p += [line(x + 14 + j * (w - 28) / (k - 1), 118, x + 14 + j * (w - 28) / (k - 1), 142, c, 4) for j in range(k)]
p += [rect(40, 246, 880, 126, TINT, RED), text(480, 274, "Go back to more frequent checks, and call, when", 18, RED, bold=True), text(480, 302, ["a result is outside the limits or is getting worse · the client is hard to wake · bleeding increases", "an opioid, sedative or epidural dose was just given or changed · you are worried"], 16.5), text(480, 358, "No study has shown that one fixed schedule finds problems best.", 17, NAVY, bold=True)]
save("cns17/cns17_schedule.svg", 960, 390, "Example of a monitoring schedule after surgery", "A time line with check marks that get farther apart. Recovery room: oxygen level all the time, and breathing, pulse and blood pressure every 5 to 15 minutes. Back on the unit: on arrival, then every hour for 4 hours. After that: every 4 hours while recovering, and at least every 12 hours in any acute hospital stay. Go back to more frequent checks and call when a result is outside the limits or getting worse, the client is hard to wake, bleeding increases, or an opioid, sedative or epidural dose was just given. Agency policy comes first.", p)

# 7. measuring for stockings
def leg(x, y, s=1.0, fill=SKIN, foot=True):
    """standing leg, outer side at left; x = centre, y = top of the knee area, 300 high"""
    f = lambda a, b: f"{round(x + a * s, 1)},{round(y + b * s, 1)}"
    return path(f"M{f(-34,0)} C{f(-36,40)} {f(-48,70)} {f(-46,120)} C{f(-44,180)} {f(-24,220)} {f(-22,268)} C{f(-24,290)} {f(-30,296)} {f(-24,304)} L{f(64,304)} C{f(74,296)} {f(56,282)} {f(30,272)} C{f(22,262)} {f(24,230)} {f(30,190)} C{f(42,140)} {f(40,80)} {f(34,40)} L{f(34,0)} z", fill, SKINL, 3)
p = [text(480, 34, "Measure both legs, on bare skin", 24, bold=True), rect(24, 54, 440, 420, "#ffffff", NAVY), text(244, 84, "Knee-length", 19, bold=True), leg(250, 110, 1.1)]
p += [path("M196,236 q54,22 106,0", "none", RED, 6), line(304, 236, 336, 214, RED, 2), text(342, 206, ["Calf: widest", "part, around"], 17, RED, "start", True), line(176, 130, 176, 442, GREEN, 4), line(160, 130, 192, 130, GREEN, 4), line(160, 444, 192, 444, GREEN, 4), text(150, 262, ["Length:", "heel to just", "below the", "knee"], 17, GREEN, "end", True), path("M214,132 q38,14 74,0", "none", GREY, 3, 'stroke-dasharray="6 6"'), text(342, 136, "just below knee", 16, GREY, "start")]
p += [rect(484, 54, 452, 420, OK, GREEN), text(710, 84, "Get the right size", 19, GREEN, bold=True), text(508, 118, ["1. Client lies down. Legs bare.", "2. Best time: morning, before swelling.", "3. Measure the left leg. Write it down.", "4. Measure the right leg. Write it down.", "5. Read the maker's size chart.", "6. Legs differ? Use a different size for each."], 17, NAVY, "start", lead=1.75),
      line(508, 296, 912, 296, GREEN, 2), text(508, 326, "Thigh-length stockings also need:", 17, GREEN, "start", True), text(508, 352, ["the thigh at its widest part, and the length", "from the heel to the fold of the buttock."], 17, NAVY, "start"), text(710, 420, ["Measure again if the leg swells,", "or if the stocking gets loose or tight."], 17, RED, bold=True)]
save("cns17/cns17_measure.svg", 960, 492, "How to measure for anti-embolism stockings", "Left: a lower leg with two measurements. A red tape goes around the widest part of the calf. A green line runs from the heel to just below the knee for length. Right: the client lies down with bare legs, best in the morning before swelling; measure the left leg and the right leg and write both down; read the maker's size chart; use a different size for each leg if they differ. Thigh-length stockings also need the widest part of the thigh and the length from the heel to the fold of the buttock. Measure again if the leg swells or the stocking gets loose or tight.", p)

# 8. putting the stocking on
WST = "#F7F9FB"
def foot(x, y):
    """bare foot and lower leg, side view, toes to the left, heel at (x, y)"""
    return path(f"M{x+190},{y-104} C{x+120},{y-98} {x+60},{y-92} {x+20},{y-76} C{x-6},{y-92} {x-24},{y-120} {x-34},{y-128} C{x-46},{y-136} {x-60},{y-128} {x-56},{y-112} C{x-50},{y-80} {x-40},{y-30} {x-20},{y-12} C{x-4},{y+2} {x+16},{y-4} {x+26},{y-18} C{x+70},{y-30} {x+130},{y-34} {x+190},{y-36} z", SKIN, SKINL, 3)
p = [text(480, 34, "Putting on a stocking without rolling it", 24, bold=True)]
T = [("Hand in, hold the heel", ["Put your hand in as far as", "the heel. Pinch the heel."]), ("Turn it inside out to the heel", ["The foot part stays inside.", "The leg part is turned back."]), ("Slip the foot in", ["Ease it over the toes and heel.", "The heel goes in the pocket."]), ("Draw up the leg", ["Pull a little at a time.", "Smooth out every wrinkle."])]
for i, (a, b) in enumerate(T):
    x, y = 24 + (i % 2) * 466, 54 + (i // 2) * 250
    p += [rect(x, y, 446, 236, "#ffffff", NAVY), num(x + 28, y + 30, i + 1), text(x + 54, y + 36, a, 18, anchor="start", bold=True), text(x + 223, y + 198, b, 16.5)]
# 1 stocking flat with hand
p += [path("M110,118 L330,108 Q352,110 350,132 L346,156 Q340,186 378,200 Q402,212 394,226 L372,232 Q320,222 300,190 Q290,164 270,162 L112,166 z", WST, GREY, 3), limb([(56, 142), (200, 142), (306, 146)], 24), path("M300,140 q30,0 34,26", "none", SKINL, 22), path("M300,140 q30,0 34,26", "none", SKIN, 16), text(418, 150, "heel", 16, RED, bold=True), line(398, 150, 350, 164, RED, 2)]
# 2 turned
p += [path("M640,120 Q600,122 604,142 Q604,166 640,168 L820,166 Q842,168 846,186 Q862,214 884,210 Q906,204 894,184 Q872,160 868,138 Q862,118 840,118 z", WST, GREY, 3), path("M640,120 Q668,126 668,144 Q668,162 640,168", "none", GREY, 3), path("M636,110 Q720,96 828,108", "none", GREEN, 3, 'marker-end="url(#a2F6B4F)"'), text(730, 148, "turned back", 16, GREEN, bold=True)]
# 3 foot in
G = lambda cx: f'<g transform="translate({cx} 474) scale(0.8) translate({-cx} -474)">'
p += [G(170), foot(170, 470), path("M108,338 C120,328 146,342 162,366 C176,390 196,396 206,398 L222,448 C206,470 170,482 148,460 C126,432 116,380 108,338 z", WST, GREY, 3), path("M146,456 q26,24 62,0 l-10,-22 q-22,14 -42,0 z", "#CFE8DD", GREEN, 2), "</g>", text(262, 478, "heel in the pocket", 16, GREEN, "start", True), line(256, 472, 200, 464, GREEN, 2)]
# 4 up
p += [G(636), foot(636, 470), path("M574,338 C586,328 612,342 628,366 C642,390 662,396 690,384 L812,368 L812,434 C760,438 720,444 690,452 C672,470 636,482 614,460 C592,432 582,380 574,338 z", WST, GREY, 3), path("M612,456 q26,24 62,0 l-10,-22 q-22,14 -42,0 z", "#CFE8DD", GREEN, 2), "</g>", arrow(700, 378, 790, 366, GREEN, 4), text(745, 360, "up", 16.5, GREEN, bold=True)]
p += [rect(24, 556, 912, 92, TINT, RED), cross(60, 602), text(92, 594, "Never roll or fold the top down. The extra layers act like a tight band around the leg,", 17, RED, "start", True), text(92, 620, "and can cut off the blood supply. Too long? Get the right size.", 17, RED, "start", True)]
save("cns17/cns17_apply.svg", 960, 666, "Four steps to put on an anti-embolism stocking", "Four panels. 1, put your hand into the stocking as far as the heel and pinch it. 2, turn the leg part inside out back to the heel, with the foot part still inside. 3, slip the foot in, over the toes and heel, so that the heel sits in the pocket. 4, draw the stocking up the leg a little at a time and smooth every wrinkle. Below: never roll or fold the top down, because the extra layers act like a tight band and can cut off the blood supply. If it is too long, get the right size.", p)

# 9. compression device, parts and safety
p = [text(480, 34, "A sequential compression device, set up", 24, bold=True), rect(60, 260, 620, 58, SHEET, NAVY, 12, 3), line(90, 318, 90, 366, NAVY, 8), line(650, 318, 650, 366, NAVY, 8), rect(672, 170, 18, 170, BED, NAVY, 6, 3)]
p += [limb([(100, 240), (330, 236), (640, 240)], 44), path("M626,262 q26,0 26,-30 l2,-40 q-18,-10 -28,6 l-8,30 z", SKIN, SKINL, 3)]
for x in (352, 434, 516): p += [rect(x, 206, 78, 66, "#DCE9F5", "#2F5D8C", 12, 3)]
p += [path("M470,206 C470,130 560,120 690,130 L722,160", "none", "#2F5D8C", 6), rect(700, 160, 150, 108, WHITE, NAVY, 12, 3), rect(716, 174, 118, 38, "#1E3A5F", NAVY, 5, 2), text(775, 199, "ON", 18, "#ffffff", bold=True), ell(736, 238, 10, 10, GREEN, GREEN, 1), ell(776, 238, 10, 10, "#E3B341", AMBL, 1), ell(816, 238, 10, 10, RED, RED, 1), path("M692,160 h14 M692,178 h14", "none", NAVY, 6)]
p += [text(555, 192, "1", 18, RED, bold=True), text(496, 192, "2", 18, RED, bold=True), text(391, 192, "3", 18, RED, bold=True), path("M560,300 L360,300", "none", RED, 4, 'marker-end="url(#aB3261E)"'), text(460, 346, "Squeezes in order: ankle, calf, below the knee", 16.5, RED, bold=True)]
p += [text(340, 88, ["Tubing: no kinks, not under", "the leg, not across the floor"], 16.5), line(446, 104, 520, 138, GREY, 2), text(840, 92, ["Pump on the footboard,", "plugged in, alarms on"], 16.5), line(800, 118, 784, 156, GREY, 2), text(140, 150, ["Sleeves on both legs,", "over bare skin or a", "smooth stocking"], 16.5), line(234, 172, 348, 212, GREY, 2)]
p += [rect(24, 388, 296, 128, OK, GREEN), text(172, 416, "On", 19, GREEN, bold=True), text(172, 442, ["In bed and in the chair,", "day and night. Aim for", "18 hours or more a day."], 16.5), rect(332, 388, 296, 128, AMB, AMBL), text(480, 416, "Off", 19, AMBT, bold=True), text(480, 442, ["To walk, to wash, and for", "the skin check. Then put", "them straight back on."], 16.5), rect(640, 388, 296, 128, TINT, RED), text(788, 416, "Stop and call", 19, RED, bold=True), text(788, 442, ["Pain, numbness, a cold or blue", "foot, a blister, or a new", "swollen, sore leg."], 16.5)]
save("cns17/cns17_scd.svg", 960, 534, "Parts of a sequential compression device", "A leg on a bed with a sleeve in three chambers on the lower leg. Tubing joins the sleeve to a pump on the footboard. The chambers squeeze in order: ankle, calf, then below the knee. The tubing has no kinks and is not under the leg or across the floor. Below: on in bed and in the chair, day and night, aiming for 18 hours or more a day; off to walk, to wash and for the skin check, then straight back on; stop and call for pain, numbness, a cold or blue foot, a blister, or a new swollen and sore leg.", p)

# 10. two-finger fit
def sleeve(x, y, gap):
    q = [limb([(x, y - 26), (x, y + 138)], 74)]
    g = gap
    q += [rect(x - 44 - g, y, 88 + 2 * g, 128, "#DCE9F5", "#2F5D8C", 12, 3), line(x - 44 - g, y + 43, x + 44 + g, y + 43, "#2F5D8C", 2), line(x - 44 - g, y + 86, x + 44 + g, y + 86, "#2F5D8C", 2)]
    return q
p = [text(480, 34, "How tight should the sleeve be?", 24, bold=True)]
for i, (ttl, c, f, sub) in enumerate((("Too tight", RED, TINT, ["No finger fits.", "Pressure, numbness,", "skin damage."]), ("Right", GREEN, OK, ["Two fingers slide in", "between the sleeve", "and the leg."]), ("Too loose", RED, TINT, ["The whole hand fits.", "It slips down and does", "not squeeze well."]))):
    x = 24 + i * 310
    p += [rect(x, 54, 292, 386, "#ffffff", c), text(x + 146, 88, ttl, 20, c, bold=True), (tick if c == GREEN else cross)(x + 34, 82), text(x + 146, 378, sub, 17)]
    cx = x + 146
    p += sleeve(cx, 176, (0, 8, 26)[i])
    if i == 1: p += [path(f"M{cx+110},120 L{cx+52},196 M{cx+124},134 L{cx+50},212", "none", SKINL, 20), path(f"M{cx+110},120 L{cx+52},196 M{cx+124},134 L{cx+50},212", "none", "#E4B58F", 14)]
    if i == 2: p += [path(f"M{cx-64},314 q-2,14 8,20 M{cx+64},314 q2,14 -8,20", "none", RED, 4)]
p += [text(480, 472, "Check at the top and the bottom of each sleeve. Use the size that the maker's chart gives for this leg.", 17, bold=True)]
save("cns17/cns17_fit.svg", 960, 492, "The two-finger check for a compression sleeve", "Three legs with a sleeve. Left, too tight: no finger fits, which causes pressure, numbness and skin damage. Middle, right: two fingers slide in between the sleeve and the leg. Right, too loose: the whole hand fits, the sleeve slips down and does not squeeze well. Check the top and the bottom of each sleeve, and use the size from the maker's chart.", p)

# 11. off to walk, back on after
p = [text(480, 34, "Every trip to the toilet or down the hall", 24, bold=True)]
for i, (a, b) in enumerate((("Client calls", ["Call bell in reach.", "The client does not", "take them off alone."]), ("Pump off", ["Stop the pump.", "Undo both sleeves.", "Hang up the tubing."]), ("Walk", ["Shoes or non-slip socks.", "Path clear.", "Someone beside them."]), ("Back on", ["Look at the skin.", "Sleeves on, pump on.", "Wait for one full cycle."]))):
    x = 24 + i * 232
    p += [rect(x, 56, 216, 190, PALE if i != 2 else OK, NAVY if i != 2 else GREEN), num(x + 108, 86, i + 1, NAVY if i != 2 else GREEN), text(x + 108, 132, a, 20, NAVY if i != 2 else GREEN, bold=True), text(x + 108, 164, b, 16.5)]
    if i < 3: p += [path(f"M{x+219},146 l10,8 l-10,8", "none", RED, 5)]
p += [rect(24, 264, 912, 96, AMB, AMBL), text(480, 292, "The step that gets missed is number 4.", 19, AMBT, bold=True), text(480, 320, ["In one hospital study, devices ran for only about 13 hours a day.", "A pump that hangs on the bed and is not on the legs prevents nothing."], 16.5, AMBT)]
save("cns17/cns17_walk.svg", 960, 378, "Taking sleeves off to walk and putting them back on", "Four steps. 1, the client calls and does not take the sleeves off alone. 2, stop the pump, undo both sleeves, hang up the tubing. 3, walk with shoes or non-slip socks, a clear path and someone beside them. 4, look at the skin, put the sleeves and pump back on, and wait for one full cycle. Step 4 is the step that gets missed.", p)

# 12. splinting
def seated(cx, pillow):
    q = [rect(cx - 96, 292, 192, 26, SHEET, NAVY, 8, 3), limb([(cx - 30, 280), (cx - 38, 320), (cx - 38, 392)], 34), limb([(cx + 30, 280), (cx + 38, 320), (cx + 38, 392)], 34),
         path(f"M{cx-58},172 q58,-28 116,0 l10,120 h-136 z", GOWN, GOWNL, 3), ell(cx, 112, 32, 38), ell(cx - 11, 108, 3.5, 4, NAVY, NAVY, 1), ell(cx + 11, 108, 3.5, 4, NAVY, NAVY, 1)]
    if pillow:
        q += [path(f"M{cx-66},212 q66,-14 132,0 q12,32 0,64 q-66,14 -132,0 q-12,-32 0,-64 z", PILLOW, AMBL, 3), limb([(cx - 60, 188), (cx - 84, 246), (cx - 20, 244)], 22), limb([(cx + 60, 188), (cx + 84, 246), (cx + 20, 244)], 22), arrow(cx - 120, 246, cx - 96, 246, RED, 4), arrow(cx + 120, 246, cx + 96, 246, RED, 4)]
    else:
        q += [line(cx, 210, cx, 268, BLOOD, 4)] + [line(cx - 8, y, cx + 8, y, GREY, 2) for y in range(216, 268, 10)] + [limb([(cx - 60, 188), (cx - 80, 250), (cx - 74, 290)], 22), limb([(cx + 60, 188), (cx + 80, 250), (cx + 74, 290)], 22)]
    return q
p = [text(480, 34, "Splinting: hold the incision before you move or cough", 24, bold=True), rect(24, 54, 292, 414, TINT, RED), rect(334, 54, 292, 414, OK, GREEN), rect(644, 54, 292, 414, "#ffffff", NAVY)]
p += seated(170, False) + seated(480, True)
p += [cross(52, 82), text(170, 436, ["A cough pulls on the", "two edges."], 16.5, RED, bold=True), tick(362, 82), text(480, 436, ["Firm pillow or folded blanket,", "pressed with both hands."], 16.5, GREEN, bold=True)]
p += [text(790, 88, "How to teach it", 19, bold=True), text(664, 122, ["1. Sit up. Feet flat.", "2. Pillow over the incision,", "    both hands on top.", "3. Breathe in slowly.", "4. Press in firmly.", "5. Cough once or twice,", "    or stand, or turn.", "6. Let go and rest."], 17, NAVY, "start", lead=1.5), line(664, 338, 916, 338, NAVY, 2), text(790, 366, ["Chest incision: hug the", "pillow to the chest."], 16.5), text(790, 416, ["Use it to laugh and sneeze too."], 16.5)]
save("cns17/cns17_splint.svg", 960, 486, "Splinting an abdominal incision with a pillow", "Left, marked with a cross: a seated client with a closed cut down the middle of the abdomen and no support, because a cough pulls on the two edges. Middle, marked with a check: the client presses a firm pillow over the incision with both hands. Right: how to teach it. Sit up with feet flat, pillow over the incision with both hands on top, breathe in slowly, press firmly, cough once or twice or stand or turn, let go and rest. For a chest incision, hug the pillow to the chest.", p)

# 13. log roll to sitting
p = [text(480, 34, "From lying to sitting without using the belly muscles", 24, bold=True)]
for i, (a, b) in enumerate((("Bend the knees", ["Head of the bed up a little.", "Feet flat. Pillow on the", "incision."]), ("Roll in one piece", ["Shoulders, hips and knees", "turn together to the side."]), ("Push up, legs down", ["Push with the arms as the", "legs go over the edge. They", "balance each other."]))):
    x = 24 + i * 310
    p += [rect(x, 54, 292, 376, "#ffffff", NAVY), num(x + 28, 84, i + 1), text(x + 54, 90, a, 18.5, anchor="start", bold=True), text(x + 146, 358, b, 16.5)]
    p += [rect(x + 16, 286, 260, 30, SHEET, NAVY, 8, 3)]
p += [rect(44, 252, 66, 30, WHITE, "#8DA2B8", 10, 2), limb([(112, 258), (196, 264)], 44, GOWN, GOWNL), ell(78, 240, 24, 22), limb([(200, 262), (238, 196), (262, 270)], 28), path("M130,220 h56 v22 h-56 z", PILLOW, AMBL, 3), limb([(120, 246), (136, 222), (158, 226)], 16)]
# 2 side lying seen from the foot/side: whole body faces the viewer
p += [rect(352, 246, 60, 34, WHITE, "#8DA2B8", 10, 2), limb([(414, 252), (500, 256)], 52, GOWN, GOWNL), ell(386, 228, 24, 24), ell(380, 226, 3, 4, NAVY, NAVY, 1), ell(394, 226, 3, 4, NAVY, NAVY, 1), limb([(502, 250), (552, 226), (584, 262)], 28), path("M430,232 q30,-8 58,0 v30 q-30,8 -58,0 z", PILLOW, AMBL, 3), limb([(424, 240), (436, 262), (462, 248)], 16), path("M372,176 C420,136 500,136 556,176", "none", GREEN, 5, 'marker-end="url(#a2F6B4F)"'), text(464, 138, "all at once", 16.5, GREEN, bold=True)]
# 3 sitting up from side
p += [limb([(800, 266), (772, 186)], 48, GOWN, GOWNL), ell(758, 136, 25, 27), limb([(776, 190), (716, 218), (704, 274)], 18), limb([(806, 262), (866, 262), (876, 314)], 28), arrow(712, 190, 730, 130, GREEN, 4), arrow(916, 262, 916, 318, GREEN, 4), path("M790,206 q34,4 38,30 l-12,24 q-28,0 -38,-22 z", PILLOW, AMBL, 3)]
p += [rect(24, 446, 912, 62, OK, GREEN), text(480, 471, "Sitting straight up from flat pulls hard on an abdominal incision. Rolling does not.", 17.5, GREEN, bold=True), text(480, 496, "Breathe out while you push. Do not hold your breath.", 17)]
save("cns17/cns17_roll.svg", 960, 526, "Getting out of bed by rolling to the side", "Three panels. 1, the client lies on the back with knees bent, feet flat and a pillow held on the incision. 2, the client rolls to the side in one piece: shoulders, hips and knees turn together. 3, the client pushes up with the arms while the legs go over the edge of the bed, so that they balance each other. Sitting straight up from flat pulls hard on an abdominal incision; rolling does not. Breathe out while pushing.", p)

# 14. ladder of mobilization
p = [text(480, 34, "One step at a time, with a check at each step", 24, bold=True)]
S = [("Lying", ["Pain, sedation,", "BP and pulse,", "leg strength"]), ("Edge of bed", ["1 to 2 minutes", "or more. Dizzy?", "Colour? BP?"]), ("Stand", ["Beside the bed,", "walker in reach.", "BP again."]), ("Chair", ["A short time,", "a few times", "a day."]), ("Walk", ["A few steps,", "then farther", "each time."])]
for i, (a, b) in enumerate(S):
    x, y = 24 + i * 184, 236 - i * 42
    p += [rect(x, y, 176, 356 - y, PALE if i else AMB, NAVY if i else AMBL), num(x + 26, y + 28, i + 1, NAVY if i else AMBL), text(x + 50, y + 34, a, 17.5, anchor="start", bold=True), text(x + 88, y + 66, b, 16.5)]
p += [rect(24, 374, 446, 148, TINT, RED), text(247, 402, "Do not start, or stop, if", 18, RED, bold=True), text(44, 430, ["hard to wake, or confused in a new way", "severe pain, nausea or vomiting", "very fast pulse, low BP, short of breath, low oxygen", "a leg is weak or numb after a nerve block"], 16.5, NAVY, "start"),
      rect(490, 374, 446, 148, OK, GREEN), text(713, 402, "Dizzy or grey on the edge of the bed?", 18, GREEN, bold=True), text(510, 430, ["Lie the client back down. Legs up.", "Check blood pressure, pulse and the incision.", "Think of bleeding, fluids, pain and drugs.", "Report it, and try again later."], 16.5, NAVY, "start")]
save("cns17/cns17_ladder.svg", 960, 540, "Steps of early mobilization with checks", "Five rising steps: 1 lying, check pain, sedation, blood pressure, pulse and leg strength; 2 sit on the edge for 1 to 2 minutes or more, check dizziness, colour and blood pressure; 3 stand beside the bed with the walker in reach; 4 chair for a short time, a few times a day; 5 walk a few steps, then farther each time. Do not start, or stop, if the client is hard to wake or newly confused, has severe pain, nausea or vomiting, a very fast pulse, low blood pressure, shortness of breath or low oxygen, or a weak or numb leg after a nerve block. If dizzy or grey, lie the client down, check, report, and try later.", p)

# 15. four incisions
p = [text(480, 34, "Is this incision healing?", 24, bold=True)]
L = [("Healing", GREEN, OK, ["Edges meet. Thin line.", "Slight swelling in the first days.", "Less sore each day."]), ("Infection?", RED, TINT, ["Colour spreads. Hot, hard, swollen.", "More pain. Pus or cloudy fluid.", "Report the same day."]),
     ("Dehiscence", RED, TINT, ["The edges have come apart.", "You may see pink fluid first.", "Call now."]), ("Evisceration", RED, TINT, ["Bowel or tissue comes through.", "Emergency: cover it, stay,", "call for help."])]
for i, (a, c, f, b) in enumerate(L):
    x, y = 24 + (i % 2) * 466, 54 + (i // 2) * 258
    cx, cy = x + 223, y + 102
    p += [rect(x, y, 446, 244, f, c), (tick if i == 0 else cross)(x + 34, y + 30), text(x + 62, y + 37, a, 20, c, "start", True), text(cx, y + 184, b, 16.5), f'<rect x="{x+60}" y="{y+56}" width="326" height="98" rx="12" fill="{SKIN}" stroke="{SKINL}" stroke-width="2"/>']
    st = lambda xs: "".join(line(k, cy - 15, k, cy + 15, "#4B5560", 3) for k in xs)
    if i == 0: p += [line(x + 96, cy, x + 350, cy, "#8C4A3A", 4), st(range(x + 106, x + 350, 24))]
    if i == 1: p += [ell(cx, cy, 138, 42, "#9C4A52", "#9C4A52", 1, 'opacity="0.55"'), line(x + 96, cy, x + 350, cy, "#7A2226", 7), st(range(x + 106, x + 350, 24)), path(f"M{cx+30},{cy+4} q14,14 8,26 q-12,8 -18,-4 q-2,-12 10,-22 z", "#E9DC9B", "#8A7A2A", 2)]
    if i == 2: p += [line(x + 96, cy, x + 350, cy, "#8C4A3A", 4), path(f"M{cx-76},{cy} q76,-40 152,0 q-76,40 -152,0 z", "#B5494B", "#7A2226", 3), path(f"M{cx-50},{cy} q50,-18 100,0", "none", "#E9B9A8", 5), st([x + 106, x + 130, x + 322, x + 346])]
    if i == 3: p += [line(x + 96, cy, x + 350, cy, "#8C4A3A", 4), path(f"M{cx-90},{cy} q90,-46 180,0 q-90,46 -180,0 z", "#8E2F33", "#7A2226", 3), path(f"M{cx-58},{cy+4} q-8,-26 20,-24 q14,-18 34,-4 q22,-16 38,2 q30,-4 22,22 q-10,20 -34,12 q-18,14 -36,2 q-34,10 -44,-10 z", "#E7A6A0", "#A3505A", 3), path(f"M{cx-38},{cy} q20,-12 34,4 q18,10 40,-8", "none", "#A3505A", 3), st([x + 106, x + 346])]
save("cns17/cns17_edges.svg", 960, 576, "Four incisions: healing, infection, dehiscence and evisceration", "Four drawings of a cut closed with staples. Healing: the edges meet in a thin line, with slight swelling in the first days and less pain each day. Possible infection: the colour spreads, the skin is hot, hard and swollen, with more pain and pus; report the same day. Dehiscence: the edges have come apart, and pink fluid may come first; call now. Evisceration: bowel or tissue comes through the cut; this is an emergency, so cover it, stay with the client and call for help.", p)

# 16. timeline of healing and trouble
p = [text(480, 34, "When to expect trouble at the incision", 24, bold=True)]
D = lambda d: 70 + d * 57
p += [line(D(0), 330, D(15), 330, NAVY, 4)]
for d in range(0, 16): p += [line(D(d), 322, D(d), 338, NAVY, 3), text(D(d), 360, str(d), 16, bold=True)]
p += [text(480, 386, "Days after surgery", 17, bold=True)]
for a, b, y, c, f, t, tl in ((0, 2, 60, NAVY, PALE, ["First dressing stays on,", "if dry and intact"], None), (0, 4, 124, GREEN, OK, ["Slight swelling and colour", "near the edges, then less"], None), (5, 9, 60, GREEN, OK, ["A firm ridge forms", "under the closed incision"], None), (4, 10, 188, RED, TINT, ["The edges come apart: half of cases were on", "days 4 to 10, middle day 7"], None), (4, 15, 252, RED, TINT, ["Infection: often after day 4, middle day about 9 or 10. Can start up to 30 days", "after surgery, or later with an implant. Many clients are home by then."], None)):
    p += [rect(D(a), y, D(b) - D(a), 54, f, c, 8), ]
    w = D(b) - D(a)
    sz = 15.5 if w < 240 else 16
    if a == 0 and b == 2: p += [text(D(0) + 57, y + 20, ["First dressing", "48 h"], 15, NAVY)]
    else: p += [text((D(a) + D(b)) / 2, y + 23, t, 15 if w < 240 else sz, c if c != GREEN else GREEN, bold=False)]
p += [text(480, 416, "These days come from studies of bowel and abdominal surgery. Every client and every operation differs.", 16)]
save("cns17/cns17_days.svg", 960, 434, "Time line of incision healing and problems", "A time line of days 0 to 15 after surgery. Days 0 to 2: the first dressing stays on for 48 hours. Days 0 to 4: slight swelling and colour close to the edges, which should shrink. Days 5 to 9: a firm ridge forms under the closed incision. Days 4 to 10, with a middle day of 7: half of the cases in which the edges came apart. From day 4 on, with a middle day of about 9 or 10: infection, which can start up to 30 days after surgery, or later with an implant. The days come from studies of bowel and abdominal surgery.", p)

# 17. evisceration first steps
p = [text(480, 34, "The incision has opened: the first minutes", 24, bold=True), rect(24, 54, 912, 250, "#ffffff", RED)]
p += [path("M70,262 L300,262 L560,262 L880,262", "none", NAVY, 22), path("M80,250 L230,196", "none", "#8DA2B8", 34), path("M84,246 L226,194", "none", WHITE, 26), limb([(230, 184), (440, 226)], 62, GOWN, GOWNL), ell(172, 152, 33, 35), ell(176, 144, 3.5, 4, NAVY, NAVY, 1), limb([(452, 222), (560, 138), (640, 238)], 38), limb([(636, 236), (676, 236)], 20), path("M560,246 q10,-60 34,-60 q26,2 34,60 z", PILLOW, AMBL, 3), path("M332,150 q52,-18 98,14 l-6,34 q-46,-26 -94,-18 z", "#DDEEF7", "#2F5D8C", 4), path("M346,162 q36,-8 70,14 M340,176 q40,-8 78,14", "none", "#2F5D8C", 2)]
p += [text(390, 100, ["Sterile dressing,", "wet with sterile saline"], 16.5, "#2F5D8C", bold=True), line(388, 124, 384, 148, "#2F5D8C", 2), text(590, 100, "Knees bent", 17, GREEN, bold=True), line(580, 106, 564, 124, GREEN, 2), text(110, 92, ["Head of the", "bed low"], 16.5, GREEN, bold=True), text(800, 130, ["Nothing by mouth.", "Do not push", "anything back in."], 17, RED, bold=True)]
for i, (a, b) in enumerate((("Stay and call", ["Call for help and the", "surgeon now. Do not", "leave the client."]), ("Position", ["Back, head low, knees", "bent. No coughing,", "no sitting up."]), ("Cover", ["Sterile gauze wet with", "sterile saline. Keep", "it wet."]), ("Watch", ["Vital signs, colour,", "pain, shock. Get ready", "for surgery."]))):
    x = 24 + i * 232
    p += [rect(x, 322, 216, 150, TINT, RED), num(x + 28, 350, i + 1, RED), text(x + 52, 356, a, 18.5, RED, "start", True), text(x + 108, 394, b, 16.5)]
save("cns17/cns17_evis.svg", 960, 490, "First steps when an abdominal incision opens", "A client lies on the back with the head of the bed low and the knees bent over a pillow. A sterile dressing wet with sterile saline covers the incision. Nothing by mouth, and do not push anything back in. Four steps: 1 stay with the client and call for help and the surgeon now; 2 position on the back, head low, knees bent, no coughing or sitting up; 3 cover with sterile gauze wet with sterile saline and keep it wet; 4 watch vital signs, colour, pain and signs of shock, and get ready for surgery.", p)
