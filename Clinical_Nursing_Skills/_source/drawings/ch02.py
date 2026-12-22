"""Original drawings for Chapter 2: python drawings\\ch02.py"""
from svgkit import *

OK = "#EAF3EE"
W = 960

def hand(x, y, s=1.0, mirror=False, fill="#ffffff", line=NAVY, extra=""):
    """An open hand, fingers up, 150 wide and 235 high before scaling. Thumb on the left, or on the right if mirrored."""
    shapes = ['<rect x="34" y="104" width="108" height="112" rx="30"/>',
              '<rect x="34" y="30" width="24" height="110" rx="12"/>', '<rect x="62" y="10" width="24" height="130" rx="12"/>',
              '<rect x="90" y="18" width="24" height="122" rx="12"/>', '<rect x="118" y="48" width="22" height="100" rx="11"/>',
              '<rect x="20" y="92" width="26" height="92" rx="13" transform="rotate(-38 40 180)"/>', '<rect x="58" y="190" width="62" height="45"/>']
    t = f'translate({x + (150 * s if mirror else 0)},{y}) scale({-s if mirror else s},{s})'
    return (f'<g transform="{t}"><g fill="{line}" stroke="{line}" stroke-width="6">' + "".join(shapes) + f'</g><g fill="{fill}">' + "".join(shapes) + f'</g>{extra}</g>')

def drops(x, y): return "".join(f'<path d="M{a},{b} q9,14 0,20 q-9,-6 0,-20" fill="{NAVY}"/>' for a, b in ((x, y), (x + 22, y - 14), (x + 44, y)))

def gown(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M38,8 Q60,26 82,8 L118,28 L112,112 L92,108 L94,62 L96,150 L24,150 L26,62 L28,108 L8,112 L2,28 Z" fill="#CFE0F0" stroke="{NAVY}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M26,88 H94" stroke="{NAVY}" stroke-width="4"/></g>')

def mask(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M22,24 C-12,14 -12,74 22,62 M98,24 C132,14 132,74 98,62" fill="none" stroke="{NAVY}" stroke-width="4"/>'
            f'<rect x="20" y="10" width="80" height="64" rx="9" fill="#CFE0F0" stroke="{NAVY}" stroke-width="4"/><path d="M26,30 H94 M26,43 H94 M26,56 H94" stroke="{NAVY}" stroke-width="2"/></g>')

def eyes(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M8,32 L-6,20 M112,32 L126,20" stroke="{NAVY}" stroke-width="5"/>'
            f'<path d="M8,14 H112 V40 Q108,62 84,62 Q66,62 60,44 Q54,62 36,62 Q12,62 8,40 Z" fill="#E4F0FA" stroke="{NAVY}" stroke-width="5" stroke-linejoin="round"/></g>')

# 1. the 4 moments
p = [text(480, 38, "The 4 Moments for Hand Hygiene", 24, bold=True),
     f'<rect x="330" y="150" width="300" height="250" rx="16" fill="{PALE}" stroke="{NAVY}" stroke-width="3" stroke-dasharray="9 6"/>',
     text(480, 180, "Client’s environment", 18, bold=True), boxed(390, 210, 180, 80, ["Client"], 22, "#ffffff", bold=True),
     text(480, 325, ["bed, rails, table, call bell,", "pump, curtain, belongings"], 16, GREY)]
for x, y, n, h, l, c, f in ((24, 72, "1", "BEFORE", ["you touch the client or", "anything around them"], GREEN, OK), (24, 322, "2", "BEFORE", ["an aseptic procedure", "(and before you put on gloves)"], GREEN, OK),
                            (686, 322, "3", "AFTER", ["a body fluid exposure risk", "(and after you take off gloves)"], RED, TINT), (686, 72, "4", "AFTER", ["you touch the client or", "anything around them"], RED, TINT)):
    p += [rect(x, y, 250, 148, f, c, sw=3), f'<circle cx="{x+36}" cy="{y+40}" r="22" fill="{c}"/>', text(x + 36, y + 49, n, 26, "#ffffff", bold=True), text(x + 72, y + 49, h, 22, c, "start", True), text(x + 125, y + 92, l, 16)]
p += [arrow(276, 170, 326, 200, GREEN), arrow(276, 380, 326, 350, GREEN), arrow(634, 350, 682, 380, RED), arrow(634, 200, 682, 170, RED)]
save("cns02/cns02_moments.svg", W, 490, "The 4 Moments for Hand Hygiene", "The client and the client's environment in the centre. Moments 1 and 2, before touching the client or environment and before an aseptic procedure, are on the left. Moments 3 and 4, after a body fluid exposure risk and after touching the client or environment, are on the right.", p)

# 2. areas most often missed
tips = "".join(f'<circle cx="{x}" cy="{y}" r="13" fill="{RED}" fill-opacity="0.75"/>' for x, y in ((46, 42), (74, 22), (102, 30), (129, 59), (-5, 120)))
webs = "".join(f'<rect x="{x}" y="{y}" width="9" height="54" rx="4" fill="{RED}" fill-opacity="0.75"/>' for x, y in ((55.5, 62), (83.5, 58), (111.5, 68)))
base = f'<ellipse cx="33" cy="160" rx="17" ry="26" transform="rotate(-38 33 160)" fill="{RED}" fill-opacity="0.75"/>'
back = f'<ellipse cx="88" cy="172" rx="42" ry="34" fill="{RED}" fill-opacity="0.6"/>'
p = [text(480, 38, "Areas most often missed", 24, bold=True), hand(110, 75, 1.3, extra=tips + webs + base), hand(655, 75, 1.3, True, extra=tips + webs + back),
     text(220, 420, "Palm side", 18, bold=True), text(750, 420, "Back of the hand", 18, bold=True)]
for y, l in ((120, "Fingertips"), (190, "Between the fingers"), (265, "Base of the thumbs"), (340, "Backs of the hands")):
    p.append(boxed(375, y - 24, 210, 46, [l], 19, TINT, RED, RED, True))
p += [arrow(373, 119, 300, 119, RED), arrow(373, 189, 268, 196, RED), arrow(373, 264, 190, 284, RED), arrow(587, 339, 690, 318, RED)]
save("cns02/cns02_missed.svg", W, 445, "Areas most often missed in hand hygiene", "Two outline hands, palm side and back. Red marks show the fingertips, between the fingers, the base of the thumb and the back of the hand.", p)

# 3. hand rub or soap and water
p = [text(480, 38, "Hand rub, or soap and water?", 24, bold=True), boxed(280, 62, 400, 66, ["Can you see dirt, blood or body", "fluid on your hands?"], 19, bold=True),
     arrow(380, 130, 240, 176, GREEN), text(285, 148, "No", 18, GREEN, bold=True), arrow(580, 130, 720, 176, RED), text(676, 148, "Yes", 18, RED, bold=True),
     boxed(40, 180, 400, 92, ["Client has C. difficile,", "and a staff hand washing sink", "is right there?"], 18),
     boxed(520, 180, 400, 92, ["Is there running water?"], 18),
     arrow(150, 274, 150, 326, GREEN), text(172, 306, "No", 18, GREEN, "start", True),
     f'<path d="M340,274 V300 H600 V326" fill="none" stroke="{RED}" stroke-width="3" marker-end="url(#aB3261E)"/>', text(355, 292, "Yes", 18, RED, "start", True),
     arrow(660, 274, 660, 326, RED), text(676, 306, "Yes", 18, RED, "start", True), arrow(850, 274, 850, 326, GREY), text(866, 306, "No", 18, GREY, "start", True),
     boxed(40, 330, 320, 130, ["HAND RUB", "70% to 90% alcohol", "Rub until dry,", "at least 15 seconds"], 18, OK, GREEN, GREEN, True),
     boxed(400, 330, 320, 130, ["SOAP AND WATER", "Lather for at least", "15 seconds, then rinse", "and dry well"], 18, TINT, RED, RED, True),
     boxed(760, 330, 170, 130, ["Moist towelette", "first, then", "hand rub"], 18)]
save("cns02/cns02_which.svg", W, 485, "Choosing hand rub or soap and water", "A flow chart. If hands are not visibly soiled, use hand rub with 70 to 90 percent alcohol, unless the client has C. difficile and a staff hand washing sink is right there. If hands are visibly soiled, use soap and water. If there is no running water, use a moist towelette and then hand rub.", p)

# 4. point-of-care risk assessment
p = [text(480, 38, "Point-of-care risk assessment: what could I be exposed to?", 24, bold=True)]
for i, (q, a) in enumerate(((["Will my hands touch blood, body fluids, secretions, excretions,", "mucous membranes, broken skin or soiled items?"], "Gloves"), (["Could my eyes, nose or mouth be splashed or sprayed,", "or is a coughing client within 2 metres?"], "Mask and eye protection"),
                            (["Could my skin or clothing be splashed or soiled?"], "Gown"), (["Is there a known infection, or a symptom that could mean one", "(new cough, fever, diarrhea, rash, draining wound)?"], "Additional precautions (Section 2.7)"))):
    y = 62 + i * 98
    p += [rect(40, y, 560, 78), text(60, y + (34 if len(q) == 2 else 45), q, 17, anchor="start"), arrow(602, y + 39, 668, y + 39, GREEN), text(634, y + 28, "Yes", 17, GREEN, bold=True),
          boxed(672, y, 250, 78, [a] if len(a) < 24 else ["Mask and", "eye protection"] if "Mask" in a else ["Additional precautions", "(Section 2.7)"], 18, OK, GREEN, GREEN, True)]
    if i < 3: p.append(arrow(320, y + 80, 320, y + 95))
p.append(boxed(40, 466, 882, 52, "All four “no”: clean hands only. Ask again before every contact, and whenever something changes.", 18, bold=True, wrap=100))
save("cns02/cns02_pcra.svg", W, 540, "Point-of-care risk assessment", "Four questions asked before each contact. Hands exposed: gloves. Face exposed: mask and eye protection. Skin or clothing exposed: gown. Known infection or symptoms: additional precautions. If all four answers are no, clean hands only.", p)

# 5. putting on PPE
def card(x, w, h, n, title, lines, icon, c=NAVY, f="#ffffff", y=66):
    cx = x + w / 2
    top = f'<circle cx="{cx}" cy="{y}" r="21" fill="{c}"/>' + text(cx, y + 8, n, 22, "#ffffff", bold=True) if n else ""
    return [rect(x, y, w, h, f, c, sw=3), top, icon, text(cx, y + 218, title, 17, c, bold=True), text(cx, y + 218 + 22 * len(title if isinstance(title, list) else [1]) + 4, lines, 15, GREY)]
p = [text(480, 30, "Putting on: gloves go on last", 24, bold=True)]
for i, (t, l, ic) in enumerate((("Hand hygiene", ["Hands clean", "and fully dry"], lambda x: hand(x + 48, 126, .56) + drops(x + 66, 112)), ("Gown", ["Tie at the neck", "and the waist"], lambda x: gown(x + 26, 108)),
                                ("Mask or N95", ["Mould the nose piece.", "N95: seal check"], lambda x: mask(x + 26, 148)), ("Eye protection", ["Goggles or", "face shield"], lambda x: eyes(x + 26, 154)), ("Gloves", ["Pull over the", "gown cuffs"], lambda x: hand(x + 44, 104, .66, fill="#9CC3E6")))):
    x = 20 + i * 186
    p += card(x, 172, 280, str(i + 1), t, l, ic(x))
p.append(text(480, 384, "Contact precautions only: hand hygiene, gown, gloves.", 18, bold=True))
save("cns02/cns02_ppe_on.svg", W, 405, "The order for putting on PPE", "Five cards in order: 1 hand hygiene, 2 gown, 3 mask or N95 respirator, 4 eye protection, 5 gloves pulled over the gown cuffs.", p)

# 6. taking off PPE
p = [text(480, 30, "Taking off: most contaminated first, and clean your hands twice", 24, bold=True)]
for i, (n, t, l, ic, c, f) in enumerate((("1", "Gloves", ["Glove to glove,", "skin to skin"], lambda x: hand(x + 30, 104, .66, fill="#9CC3E6"), NAVY, "#ffffff"), ("2", "Gown", ["Undo ties. Roll", "it inside out"], lambda x: gown(x + 12, 108), NAVY, "#ffffff"),
                                      ("", "Clean hands", ["before you touch", "your face"], lambda x: hand(x + 35, 126, .56) + drops(x + 52, 112), GREEN, OK), ("3", "Eye protection", ["Arms or band only,", "not the front"], lambda x: eyes(x + 18, 154, .9), NAVY, "#ffffff"),
                                      ("4", "Mask or N95", ["Ties, loops or", "straps only"], lambda x: mask(x + 18, 148, .9), NAVY, "#ffffff"), ("", "Clean hands", ["again, right", "away"], lambda x: hand(x + 35, 126, .56) + drops(x + 52, 112), GREEN, OK))):
    x = 15 + i * 157
    p += card(x, 145, 280, n, t, l, ic(x), c, f)
p.append(text(480, 384, "Contact precautions only: gloves, gown, clean hands.", 18, bold=True))
save("cns02/cns02_ppe_off.svg", W, 405, "The order for taking off PPE", "Six cards in order: 1 gloves, 2 gown, clean hands, 3 eye protection, 4 mask or N95 respirator, clean hands again.", p)

# 7. seal check
def face(x, bulge):
    m = f'M{x+50},150 Q{x+110},{118-bulge} {x+170},150 Q{x+186+bulge},215 {x+110},{252+bulge/2} Q{x+34-bulge},215 {x+50},150 Z'
    return (f'<ellipse cx="{x+110}" cy="165" rx="92" ry="112" fill="#ffffff" stroke="{NAVY}" stroke-width="4"/><path d="M{x+58},118 h30 M{x+132},118 h30" stroke="{NAVY}" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M{x+52},160 L{x+21},138 M{x+168},160 L{x+199},138 M{x+52},205 L{x+28},212 M{x+168},205 L{x+192},212" stroke="{NAVY}" stroke-width="4"/><path d="{m}" fill="#CFE0F0" stroke="{NAVY}" stroke-width="4"/><path d="M{x+92},146 Q{x+110},136 {x+128},146" fill="none" stroke="{GREY}" stroke-width="6" stroke-linecap="round"/>')
p = [text(480, 34, "User seal check: every time you put on an N95", 24, bold=True), face(100, 12), face(640, -8)]
p += [arrow(210, 210, 210, 175, RED), arrow(195, 212, 170, 190, RED), arrow(225, 212, 250, 190, RED), arrow(750, 170, 750, 205, GREEN), arrow(705, 180, 730, 205, GREEN), arrow(795, 180, 770, 205, GREEN)]
p += [text(210, 314, "Breathe out", 20, RED, bold=True), text(210, 340, ["Pass: pressure builds slightly, and", "no air escapes at the edges"], 16, GREY), text(750, 314, "Breathe in", 20, GREEN, bold=True), text(750, 340, ["Pass: the facepiece pulls in slightly,", "and no air enters at the edges"], 16, GREY),
      boxed(365, 78, 230, 88, ["Leak at the nose:", "mould the nose", "piece again"], 17, TINT, RED, RED, True), boxed(365, 180, 230, 88, ["Leak at the edges:", "move the straps and", "reposition"], 17, TINT, RED, RED, True),
      boxed(150, 388, 660, 48, ["Still leaking? Do not go in. Change the respirator or get help."], 19, TINT, RED, RED, True)]
save("cns02/cns02_seal.svg", W, 456, "N95 respirator seal check", "Two drawn faces wearing an N95. When breathing out, pressure builds slightly and no air escapes at the edges. When breathing in, the facepiece pulls in slightly. For a leak at the nose, mould the nose piece again. For a leak at the edges, move the straps and reposition. If it still leaks, do not go in.", p)

# 8. three kinds of additional precautions
p = [text(480, 36, "Three routes, three kinds of additional precautions", 24, bold=True)]
for x, h, how, ppe, room, c in ((20, "CONTACT", ["Spreads by touch: the client,", "or surfaces and equipment"], ["Gloves", "Gown if skin or clothing", "will touch client or room"], ["Single room and toilet", "if possible.", "Door may be open"], NAVY),
                                (330, "DROPLET", ["Spreads in coughs and sneezes", "over a short distance"], ["Mask and eye protection", "within 2 metres", ""], ["Single room, or 2 metres", "and a drawn curtain.", "Door may be open"], GREEN),
                                (640, "AIRBORNE", ["Stays in the air and can be", "breathed in at a distance"], ["Fit-tested N95 with a", "seal check, before", "you go in"], ["Airborne infection", "isolation room.", "Door and windows closed"], RED)):
    p += [rect(x, 62, 300, 392, "#ffffff", c, sw=3), f'<rect x="{x}" y="62" width="300" height="50" rx="10" fill="{c}"/>', text(x + 150, 95, h, 22, "#ffffff", bold=True), text(x + 150, 144, how, 17, GREY),
          text(x + 150, 206, "What you wear", 17, c, bold=True), text(x + 150, 232, [l for l in ppe if l], 17), f'<path d="M{x+20},304 H{x+280}" stroke="#C9D3DE" stroke-width="2"/>',
          text(x + 150, 334, "The room", 17, c, bold=True), text(x + 150, 360, room, 17)]
p.append(boxed(20, 470, 920, 50, "Always added to routine practices. Many infections need two or three kinds at once.", 18, bold=True, wrap=100))
save("cns02/cns02_precautions.svg", W, 540, "Contact, droplet and airborne precautions compared", "Three panels. Contact: spreads by touch; gloves, and a gown if skin or clothing will touch the client or room; door may be open. Droplet: spreads in coughs and sneezes over a short distance; mask and eye protection within 2 metres; door may be open. Airborne: stays in the air; fit-tested N95 with a seal check; airborne infection isolation room with door and windows closed.", p)

# 9. needlestick timeline
p = [text(480, 36, "After a needlestick or splash: the clock starts now", 24, bold=True), f'<path d="M40,96 H925" stroke="{NAVY}" stroke-width="6" marker-end="url(#a1E3A5F)"/>']
for x, w, t, l, c, f in ((20, 170, "Now", ["Encourage bleeding,", "then wash: soap", "and water. Flush", "eyes and mouth", "with water"], RED, TINT), (204, 170, "Within minutes", ["Make the client", "and sharp safe.", "Report. Go for", "assessment", "right away"], RED, TINT), (388, 170, "As soon as possible", ["HIV medicine,", "if needed: best", "within 1 to 2 hours,", "never started", "after 72 hours"], RED, TINT),
                         (572, 170, "Within 48 hours", ["Hepatitis B immune", "globulin, if needed", "(at the latest,", "7 days). Vaccine", "if not immune"], NAVY, PALE), (756, 184, "Weeks to months", ["Follow-up blood", "tests for HIV,", "hepatitis B and C.", "Support. Review", "of the cause"], GREEN, OK)):
    cx = x + w / 2
    p += [f'<circle cx="{cx}" cy="96" r="12" fill="{c}" stroke="#ffffff" stroke-width="3"/>', text(cx, 74, t, 17, c, bold=True), rect(x, 124, w, 158, f, c), text(cx, 156, l, 16.5)]
save("cns02/cns02_needlestick.svg", W, 304, "Timeline after a blood or body fluid exposure", "Now: first aid. Within minutes: make the client and sharp safe, report and go for assessment. As soon as possible: HIV medicine if needed, best within 1 to 2 hours and never started after 72 hours. Within 48 hours: hepatitis B immune globulin if needed, at the latest 7 days, and vaccine if not immune. Weeks to months: follow-up blood tests, support and review.", p)
