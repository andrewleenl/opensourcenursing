"""Text charts for Chapter 20 figures marked "Fix" or "Replace with a photo" (group g20, December 20, 2026).
Each keeps only the teaching points of the old drawing and the text around it. Run: python charts_g20.py
"""
import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from charts import *

INK = "#1b2733"

def tag(x, y, w, s, c=GREEN, f=OK, h=44, size=18):
    """A small result box with bold text."""
    return [rect(x, y, w, h, f, c), text(x + w / 2, y + h / 2 + 6.5, s, size, c, bold=True)]

def c20_dosecheck():
    p = [title("Four checks before any dose for a child"),
         text(W / 2, 70, "Example: Hibo, 16 kg. Order: acetaminophen 240 mg by mouth every 6 hours if needed", 17, GREY)]
    rows = [("Is the dose safe?", ["15 mg/kg × 16 kg"], "= 240 mg"),
            ("Is the day safe?", ["4 doses × 240 mg = 960 mg", "Limit: 75 mg/kg × 16 kg = 1200 mg"], "Under the limit"),
            ("How many mL?", ["Bottle: 160 mg in 5 mL", "240 ÷ 160 × 5 mL"], "= 7.5 mL"),
            ("Does it make sense?", ["240 mg is one and a half times 160 mg,", "so one and a half times 5 mL is 7.5 mL"], "Yes")]
    y = 92
    for i, (h, ls, r) in enumerate(rows):
        p += [rect(30, y, 900, 84, PALE, NAVY), badge(64, y + 42, i + 1), text(98, y + 48, h, 20, NAVY, "start", True)]
        ty = y + 48 - (len(ls) - 1) * 12
        for ln in ls: p.append(text(332, ty, ln, 17, INK, "start")); ty += 24
        p += tag(724, y + 20, 186, r)
        y += 96
    p += [rect(30, y + 4, 900, 82, TINT, RED), text(W / 2, y + 38, "Any answer looks wrong? Stop, and call the pharmacist or prescriber.", 18, RED, bold=True),
          text(W / 2, y + 66, "Weigh the child in kilograms. Do not convert from pounds at the bedside.", 17, RED)]
    save("cns20/cns20_dosecheck_chart.svg", W, y + 106, "Checking a child's dose in four steps",
         "Four checks before any dose for a child. Example: Hibo, 16 kilograms. Order: acetaminophen 240 milligrams by mouth every 6 hours if needed. "
         "1, is the dose safe: 15 milligrams per kilogram times 16 kilograms equals 240 milligrams. "
         "2, is the day safe: 4 doses times 240 milligrams is 960 milligrams; the limit is 75 milligrams per kilogram times 16 kilograms, which is 1200 milligrams, so it is under the limit. "
         "3, how many millilitres: the bottle has 160 milligrams in 5 millilitres; 240 divided by 160, times 5 millilitres, equals 7.5 millilitres. "
         "4, does it make sense: 240 milligrams is one and a half times 160 milligrams, so one and a half times 5 millilitres is 7.5 millilitres. Yes. "
         "Any answer looks wrong? Stop, and call the pharmacist or prescriber. Weigh the child in kilograms. Do not convert from pounds at the bedside.", p)

def c20_trueoutput():
    p = [title("How much of it is urine?")]
    boxes = [("Out", ["Everything emptied", "from the bag"], "2850 mL", NAVY, PALE),
             ("In", ["Saline that ran in,", "the same hours"], "2400 mL", NAVY, PALE),
             ("Urine", ["in 4 hours", ""], "450 mL", GREEN, OK)]
    for i, (h, ls, n, c, f) in enumerate(boxes):
        x = 30 + i * 330
        p += [rect(x, 70, 240, 190, f, c), text(x + 120, 108, h, 21, c, bold=True),
              text(x + 120, 140, ls, 17, INK), text(x + 120, 236, n, 30, c, bold=True)]
        if i < 2: p.append(text(x + 285, 180, "−" if i == 0 else "=", 44, NAVY, bold=True))
    p += [rect(30, 284, 900, 84, TINT, RED), text(W / 2, 318, "Zero or less than zero means that fluid is staying in the bladder.", 18, RED, bold=True),
          text(W / 2, 348, "Stop the irrigation, and look for a blocked catheter.", 18, RED)]
    save("cns20/cns20_trueoutput_chart.svg", W, 390, "Working out the true urine output",
         "How much of it is urine? Out, everything emptied from the bag, 2850 millilitres, minus in, the saline that ran in during the same hours, "
         "2400 millilitres, equals urine, 450 millilitres in 4 hours. Zero or less than zero means that fluid is staying in the bladder. "
         "Stop the irrigation, and look for a blocked catheter.", p)

def c20_afterdeath():
    p = [title("After a death: who does what in Ontario")]
    rows = [("Pronounce", "Say that death has occurred", ["Expected death: a competent RN or RPN,", "if the employer's policy allows it"]),
            ("Certify", "Sign the medical certificate of death", ["A physician or NP. An RN only in set cases,", "and never in a hospital. Never an RPN"]),
            ("Care for the body", "Only when you know who is in charge", ["Is it a coroner's case? Ask before you", "move, wash or remove anything"])]
    y = 66
    for i, (h, s, ls) in enumerate(rows):
        p += [rect(30, y, 900, 92, PALE, NAVY), badge(64, y + 46, i + 1), text(98, y + 40, h, 20, NAVY, "start", True), text(98, y + 68, s, 17, INK, "start"),
              text(500, y + 40, ls, 17, INK, "start", lead=1.45)]
        y += 104
    y += 6
    p += [rect(30, y, 510, 214, TINT, RED), text(52, y + 38, "Stop: the coroner must be told", 20, RED, "start", True)]
    p += bullets(56, y + 76, ["Violence, accident, fall, overdose or suicide", "Sudden and unexpected", "Possible negligence or malpractice",
                             "During or after pregnancy, and linked to it", "Every death in a long-term care home"], 17, 28)
    p += [rect(556, y, 374, 214, AMBT, AMBER), text(578, y + 38, "Also call, within 1 hour", 20, AMBER, "start", True),
          text(578, y + 76, ["Trillium Gift of Life Network,", "1-877-363-8456, if the person", "was 79 or younger, in a", "designated hospital. You do not", "raise donation with the family."], 17, INK, "start", lead=1.6)]
    save("cns20/cns20_afterdeath_chart.svg", W, y + 236, "Roles after a death in Ontario",
         "After a death: who does what in Ontario. 1, pronounce, say that death has occurred: for an expected death, a competent RN or RPN, if the employer's policy allows it. "
         "2, certify, sign the medical certificate of death: a physician or NP; an RN only in set cases, and never in a hospital; never an RPN. "
         "3, care for the body, only when you know who is in charge: is it a coroner's case? Ask before you move, wash or remove anything. "
         "Stop, the coroner must be told: violence, accident, fall, overdose or suicide; sudden and unexpected; possible negligence or malpractice; "
         "during or after pregnancy, and linked to it; every death in a long-term care home. Also call, within 1 hour: Trillium Gift of Life Network, "
         "1-877-363-8456, if the person was 79 or younger, in a designated hospital. You do not raise donation with the family.", p)

def swatch(x, y, c, w=56, h=56):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{c}" stroke="#7a7a7a" stroke-width="1.5"/>'

def c20_fundus():
    p = [title("Where to expect the top of the uterus (fundus)")]
    rows = [("Day of birth", "At the navel, or within 1 finger above or below it"),
            ("Day 2 to 3", "1 to 2 fingers below the navel"),
            ("After that", "About 1 finger (1 cm) lower each day"),
            ("Day 7 to 10", "Behind the pubic bone: you can no longer feel it")]
    y = 70
    for i, (h, s) in enumerate(rows):
        p += [rect(30, y, 900, 58, PALE, NAVY), badge(64, y + 29, i + 1), text(98, y + 36, h, 19, NAVY, "start", True), text(262, y + 36, s, 18, INK, "start")]
        y += 68
    p += [rect(30, y + 4, 900, 84, TINT, RED), text(W / 2, y + 38, "High, or pushed to one side? Think of a full bladder.", 18, RED, bold=True),
          text(W / 2, y + 68, "Help the client to pass urine, then feel again.", 18, RED)]
    save("cns20/cns20_fundus_chart.svg", W, y + 108, "Where to expect the fundus after birth",
         "Where to expect the top of the uterus, the fundus. 1, day of birth: at the navel, or within 1 finger above or below it. "
         "2, day 2 to 3: 1 to 2 fingers below the navel. 3, after that: about 1 finger, or 1 centimetre, lower each day. "
         "4, day 7 to 10: behind the pubic bone, so you can no longer feel it. High, or pushed to one side? Think of a full bladder. "
         "Help the client to pass urine, then feel again.", p)

def c20_lochia():
    p = [title("How much lochia is on the pad in 1 hour?")]
    amts = [("Scant", "Stain under 2.5 cm", 2.5), ("Light", "Stain under 10 cm", 10), ("Moderate", "Stain under 15 cm", 15), ("Heavy", "A pad full in 1 hour", 16.2)]
    y = 70
    for i, (h, s, cm) in enumerate(amts):
        red = h == "Heavy"; c = RED if red else NAVY
        p += [rect(30, y, 900, 58, TINT if red else PALE, c), text(54, y + 36, h, 19, c, "start", True), text(194, y + 36, s, 18, RED if red else INK, "start", red),
              f'<rect x="560" y="{y + 21}" width="{round(cm * 13)}" height="16" rx="8" fill="#A8323A"/>']
        if red: p += tag(790, y + 9, 124, "Emergency", RED, "#ffffff", 40, 17)
        y += 68
    y += 4
    cols = [("Rubra", ["Red, days 1 to 3"], "#A8323A"), ("Serosa", ["Pink or brown,", "from day 3 to 5"], "#C98A7A"), ("Alba", ["Cream, from", "about day 10"], "#F1E6C8")]
    p += [rect(30, y, 900, 132, PALE, NAVY), text(54, y + 36, "Colour changes over the days", 19, NAVY, "start", True)]
    for i, (h, s, c) in enumerate(cols):
        x = 54 + i * 296
        p += [swatch(x, y + 56, c, 50, 50), text(x + 64, y + 76, h, 18, NAVY, "start", True), text(x + 64, y + 100, s, 17, INK, "start", lead=1.3)]
    save("cns20/cns20_lochia_chart.svg", W, y + 152, "Amount and colour of lochia",
         "How much lochia is on the pad in 1 hour? Scant: a stain under 2.5 centimetres. Light: a stain under 10 centimetres. "
         "Moderate: a stain under 15 centimetres. Heavy: a pad full in 1 hour, an emergency. "
         "Colour changes over the days: rubra is red, days 1 to 3. Serosa is pink or brown, from day 3 to 5. Alba is cream, from about day 10.", p)

def c20_diapers():
    p = [title("Is the baby getting enough milk? Count the diapers in 24 hours")]
    cols = [("Day 1", "1 or more", "1 or more", "Black, sticky", "#2B2B26"),
            ("Days 2 to 3", "2 to 3", "1 or more", "Black to green-brown", "#5E6B2E"),
            ("Days 3 to 5", "3 to 5", "3 to 4", "Changing to yellow", "#A98B2A"),
            ("Days 5 to 7", "4 to 6", "3 to 6", "Yellow, soft, seedy", "#E2B93B")]
    for i, (h, wet, st, col, c) in enumerate(cols):
        x = 30 + i * 228
        p += [rect(x, 70, 210, 320, PALE, NAVY), f'<rect x="{x}" y="70" width="210" height="48" rx="10" fill="{NAVY}"/>',
              text(x + 105, 101, h, 20, "#FFFFFF", bold=True),
              text(x + 105, 152, "Wet", 18, NAVY, bold=True), text(x + 105, 180, wet, 18, INK),
              f'<line x1="{x + 24}" y1="202" x2="{x + 186}" y2="202" stroke="#b9c6d6" stroke-width="2"/>',
              text(x + 105, 234, "Stools", 18, NAVY, bold=True), text(x + 105, 262, st, 18, INK),
              f'<ellipse cx="{x + 105}" cy="296" rx="40" ry="14" fill="{c}" stroke="#555" stroke-width="1"/>',
              text(x + 105, 348, col if len(col) < 18 else col.rsplit(" ", 1)[0], 17, INK)]
        if len(col) >= 18: p.append(text(x + 105, 371, col.rsplit(" ", 1)[1], 17, INK))
    p += [rect(30, 410, 900, 84, TINT, RED), text(W / 2, 444, "Call the provider: fewer than this, orange or brick-red stains after day 3,", 18, RED, bold=True),
          text(W / 2, 472, "a baby too sleepy to feed, or a baby who is yellow.", 18, RED, bold=True)]
    save("cns20/cns20_diapers_chart.svg", W, 514, "Diapers in the first week",
         "Is the baby getting enough milk? Count the diapers in 24 hours. Day 1: 1 or more wet diapers, and 1 or more stools, black and sticky. "
         "Days 2 to 3: 2 to 3 wet, 1 or more stools, black to green-brown. Days 3 to 5: 3 to 5 wet, 3 to 4 stools, changing to yellow. "
         "Days 5 to 7: 4 to 6 wet, 3 to 6 stools, yellow, soft and seedy. Call the provider: fewer than this, orange or brick-red stains after day 3, "
         "a baby too sleepy to feed, or a baby who is yellow.", p)

def c20_cbicolour():
    p = [title("Let the colour set the rate, inside the limits of the order")]
    rows = [("Clear or straw", "Slow down as the order allows", "#F6EFC8", NAVY, PALE, False),
            ("Light pink", "The goal: keep the rate", "#F2C4BE", GREEN, OK, False),
            ("Darker red", "Speed up, and check again soon", "#D9605A", NAVY, PALE, False),
            ("Red with clots", "Speed up, report, and watch for a block", "#8E1C20", NAVY, PALE, False),
            ("Bright red, thick", "Speed up, take vital signs, call now", "#C4161C", RED, TINT, True)]
    y = 70
    for h, s, sw, c, f, b in rows:
        p += [rect(30, y, 900, 62, f, c), swatch(46, y + 9, sw, 70, 44), text(136, y + 39, h, 19, c, "start", True), text(360, y + 39, s, 18, RED if b else INK, "start", b)]
        y += 72
    p += [rect(30, y + 4, 900, 84, TINT, RED), text(W / 2, y + 38, "Nothing coming out? Do not speed up. Close the irrigation first.", 18, RED, bold=True),
          text(W / 2, y + 68, "More saline into a blocked bladder causes pain, and can tear it.", 18, RED)]
    save("cns20/cns20_cbicolour_chart.svg", W, y + 108, "Drainage colour and the irrigation rate",
         "Let the colour set the rate, inside the limits of the order. Clear or straw: slow down as the order allows. Light pink: the goal, keep the rate. "
         "Darker red: speed up, and check again soon. Red with clots: speed up, report, and watch for a block. Bright red and thick: speed up, take vital signs, call now. "
         "Nothing coming out? Do not speed up. Close the irrigation first. More saline into a blocked bladder causes pain, and can tear it.", p)

def c20_strength():
    p = [title("Same 7.5 mL, very different dose")]
    for i, (h, s, mg, note, c, f) in enumerate([("Children's liquid", "160 mg in 5 mL", "240 mg", "Right for a 16 kg child", GREEN, OK),
                                                ("Infant drops", "80 mg in 1 mL", "600 mg", "Two and a half times too much", RED, TINT)]):
        x = 30 + i * 456
        p += [rect(x, 70, 444, 230, f, c), text(x + 222, 108, h, 21, c, bold=True), text(x + 222, 138, s, 19, INK, bold=True),
              text(x + 222, 182, "7.5 mL gives", 18, INK), text(x + 222, 236, mg, 40, c, bold=True), text(x + 222, 276, note, 18, c, bold=i == 1)]
    p += bar(318, "Read the strength on the bottle every time. Teach families the dose in mg and in mL.", NAVY, PALE)
    save("cns20/cns20_strength_chart.svg", W, 388, "Two strengths of acetaminophen",
         "Same 7.5 millilitres, very different dose. Children's liquid, 160 milligrams in 5 millilitres: 7.5 millilitres gives 240 milligrams, right for a 16 kilogram child. "
         "Infant drops, 80 milligrams in 1 millilitre: 7.5 millilitres gives 600 milligrams, two and a half times too much. "
         "Read the strength on the bottle every time. Teach families the dose in mg and in mL.", p)

def c20_prepost():
    p = [title("Pulse oximetry screening for heart disease"),
         text(W / 2, 70, "24 to 36 hours after birth, baby warm, awake and calm", 17, GREY)]
    p += [rect(30, 90, 900, 76, PALE, NAVY), text(54, 124, "Where the sensors go", 19, NAVY, "start", True),
          text(54, 152, "One on the right hand, one on either foot. Do not use the left hand.", 18, INK, "start")]
    rows = [("Pass", "95% or more in the hand and the foot, and a difference of 3% or less", GREEN, OK, False),
            ("Repeat in 1 hour", "90% to 94%, or a difference of more than 3%. Third time: it is a fail", AMBER, AMBT, False),
            ("Fail: call now", "Under 90% in the hand or the foot", RED, TINT, True)]
    y = 182
    for h, s, c, f, b in rows:
        p += [rect(30, y, 900, 62, f, c), text(54, y + 39, h, 19, c, "start", True), text(240, y + 39, s, 17, RED if b else INK, "start", b)]
        y += 72
    p += [rect(30, y + 4, 900, 84, PALE, NAVY), text(W / 2, y + 38, "A pass does not rule out every heart problem.", 18, NAVY, bold=True),
          text(W / 2, y + 68, "A baby who looks ill needs help, not a screen.", 18, NAVY, bold=True)]
    save("cns20/cns20_prepost_chart.svg", W, y + 108, "Pulse oximetry screening for heart disease",
         "Pulse oximetry screening for heart disease, 24 to 36 hours after birth, with the baby warm, awake and calm. Where the sensors go: one on the right hand, "
         "one on either foot. Do not use the left hand. Pass: 95% or more in the hand and the foot, and a difference of 3% or less. "
         "Repeat in 1 hour: 90% to 94%, or a difference of more than 3%; the third time, it is a fail. Fail, call now: under 90% in the hand or the foot. "
         "A pass does not rule out every heart problem. A baby who looks ill needs help, not a screen.", p)

ALL = [c20_prepost, c20_dosecheck, c20_trueoutput, c20_afterdeath, c20_fundus, c20_lochia, c20_diapers, c20_cbicolour, c20_strength]
if __name__ == "__main__":
    for f in ALL: f()
