"""Endless Practice (Chapter 15, online only): the drugs, labels and numbers the page picks from.

engine.js picks one line and one number from each list, works the answer out and writes the solution. problems() below
lists every question the page can ask, with the answer worked out here in Python, and stops the build if one of them is
not a dose this book would let a student give. check_drill.py then compares each one with what the page itself says.
"""
from lib import *

TOPICS = [("conv", "Conversions", 2), ("pct", "Percent and ratio strengths", 3), ("tab", "Tablets, capsules and puffs", 4), ("days", "How long will it last?", 4), ("liq", "Oral liquids", 5), ("given", "What dose was given?", 5), ("inj", "Injections", 6), ("pre", "Prefilled syringes", 6), ("waste", "What is left to waste", 6), ("vial", "Powder vials", 7),
          ("wt", "Doses by weight", 8), ("feed", "Feeds by weight", 8), ("range", "Safe ranges for a child", 9), ("rate", "Pump rates", 10), ("time", "Infusion time", 10), ("push", "IV pushes", 10), ("step", "When the rate changes", 10), ("drip", "Drip rates", 11), ("late", "When a drip runs behind", 11),
          ("meal", "Insulin for a meal", 12), ("inf", "Heparin and other infusions", 13), ("back", "What dose is running?", 13), ("pca", "PCA pumps", 13), ("bal", "Intake and output", 14), ("limit", "Fluid restriction", 14)]

# order (with {D}), label, the doses, D's unit, H, H's unit, Q, and what is given
TAB = [
    ("metoprolol {D} PO twice a day", "metoprolol 50 mg scored tablets", [25, 50, 75, 100], "mg", 50, "mg", 1, "tablet"),
    ("furosemide {D} PO daily", "furosemide 40 mg scored tablets", [20, 40, 60, 80, 120], "mg", 40, "mg", 1, "tablet"),
    ("warfarin {D} PO daily at 1700", "warfarin 5 mg scored tablets", [2.5, 5, 7.5, 10], "mg", 5, "mg", 1, "tablet"),
    ("warfarin {D} PO daily at 1700", "warfarin 2 mg scored tablets", [1, 2, 3, 4, 5, 6], "mg", 2, "mg", 1, "tablet"),
    ("prednisone {D} PO daily", "prednisone 5 mg scored tablets", [2.5, 5, 7.5, 10, 12.5, 15], "mg", 5, "mg", 1, "tablet"),
    ("levothyroxine {D} PO daily", "levothyroxine 50 mcg scored tablets", [0.025, 0.05, 0.075, 0.1, 0.125, 0.15], "mg", 50, "mcg", 1, "tablet"),
    ("levothyroxine {D} PO daily", "levothyroxine 0.1 mg scored tablets", [50, 100, 150, 200], "mcg", 0.1, "mg", 1, "tablet"),
    ("captopril {D} PO three times a day", "captopril 25 mg scored tablets", [12.5, 25, 37.5, 50], "mg", 25, "mg", 1, "tablet"),
    ("metformin {D} PO twice a day", "metformin 500 mg tablets", [0.5, 1], "g", 500, "mg", 1, "tablet"),
    ("acetaminophen {D} PO every 6 hours as needed", "acetaminophen 325 mg tablets", [325, 650, 975], "mg", 325, "mg", 1, "tablet"),
    ("amoxicillin {D} PO three times a day", "amoxicillin 250 mg capsules", [250, 500, 750], "mg", 250, "mg", 1, "capsule"),
    ("amoxicillin {D} PO twice a day", "amoxicillin 500 mg capsules", [0.5, 1], "g", 500, "mg", 1, "capsule"),
    ("gabapentin {D} PO three times a day", "gabapentin 100 mg capsules", [100, 200, 300], "mg", 100, "mg", 1, "capsule"),
    ("gabapentin {D} PO three times a day", "gabapentin 300 mg capsules", [300, 600], "mg", 300, "mg", 1, "capsule"),
    ("salbutamol {D} inhaled every 6 hours as needed", "salbutamol 100 mcg in each puff", [100, 200], "mcg", 100, "mcg", 1, "puff"),
    ("ipratropium {D} inhaled every 6 hours", "ipratropium 20 mcg in each puff", [40, 60], "mcg", 20, "mcg", 1, "puff"),
    ("ciclesonide {D} inhaled twice a day", "ciclesonide 100 mcg in each puff", [0.1, 0.2], "mg", 100, "mcg", 1, "puff"),
]
LIQ = [
    ("amoxicillin {D} PO three times a day", "amoxicillin suspension 250 mg/5 mL", [300, 375, 425, 450, 500, 600, 750], "mg", 250, "mg", 5, "mL"),
    ("cephalexin {D} PO four times a day", "cephalexin suspension 125 mg/5 mL", [150, 200, 250, 275, 350, 375], "mg", 125, "mg", 5, "mL"),
    ("acetaminophen {D} PO every 6 hours as needed", "acetaminophen liquid 160 mg/5 mL", [240, 280, 325, 400, 480, 500, 650], "mg", 160, "mg", 5, "mL"),
    ("ibuprofen {D} PO every 8 hours as needed", "ibuprofen suspension 100 mg/5 mL", [120, 150, 180, 200, 250, 300, 400], "mg", 100, "mg", 5, "mL"),
    ("phenytoin {D} PO twice a day", "phenytoin suspension 125 mg/5 mL", [100, 150, 175, 200, 250, 300], "mg", 125, "mg", 5, "mL"),
    ("morphine {D} PO every 4 hours", "morphine oral solution 5 mg/mL", [2.5, 3, 4, 7.5, 10, 12.5, 15], "mg", 5, "mg", 1, "mL"),
    ("furosemide {D} PO daily", "furosemide oral solution 10 mg/mL", [15, 20, 25, 30, 40, 60], "mg", 10, "mg", 1, "mL"),
    ("lactulose {D} PO daily", "lactulose syrup 10 g/15 mL", [10, 12, 15, 20], "g", 10, "g", 15, "mL"),
    ("potassium chloride {D} PO daily", "potassium chloride liquid 20 mmol/15 mL", [10, 20, 24, 30, 40], "mmol", 20, "mmol", 15, "mL"),
    ("azithromycin {D} PO daily", "azithromycin suspension 200 mg/5 mL", [0.25, 0.3, 0.4, 0.5], "g", 200, "mg", 5, "mL"),
    ("digoxin {D} PO daily", "digoxin oral solution 0.05 mg/mL", [62.5, 125, 187.5], "mcg", 0.05, "mg", 1, "mL"),
]
INJ = [
    ("morphine {D} subcut every 4 hours as needed", "morphine 10 mg/mL", [2, 2.5, 3, 5, 6, 7.5, 8], "mg", 10, "mg", 1, "mL"),
    ("morphine {D} subcut every 4 hours as needed", "morphine 15 mg/mL", [3, 5, 7.5, 9, 10, 12], "mg", 15, "mg", 1, "mL"),
    ("hydromorphone {D} subcut every 4 hours as needed", "hydromorphone 2 mg/mL", [0.4, 0.5, 0.6, 1, 1.5, 1.8], "mg", 2, "mg", 1, "mL"),
    ("ketorolac {D} IM every 6 hours as needed", "ketorolac 30 mg/mL", [10, 15, 20, 30], "mg", 30, "mg", 1, "mL"),
    ("furosemide {D} IV now", "furosemide 10 mg/mL", [15, 20, 25, 30, 40], "mg", 10, "mg", 1, "mL"),
    ("heparin {D} subcut every 12 hours", "heparin 10\u00a0000 units/mL", [2500, 5000, 7500], "units", 10000, "units", 1, "mL"),
    ("enoxaparin {D} subcut every 12 hours", "enoxaparin 100 mg/mL", [30, 40, 60, 70, 80, 90], "mg", 100, "mg", 1, "mL"),
    ("haloperidol {D} IM now", "haloperidol 5 mg/mL", [1, 2, 2.5, 3, 5], "mg", 5, "mg", 1, "mL"),
    ("dexamethasone {D} IV daily", "dexamethasone 4 mg/mL", [2, 4, 6, 8, 10], "mg", 4, "mg", 1, "mL"),
    ("gentamicin {D} IV every 8 hours", "gentamicin 40 mg/mL", [60, 70, 80, 90, 100, 110, 120], "mg", 40, "mg", 1, "mL"),
    ("ondansetron {D} IV now", "ondansetron 2 mg/mL", [4, 8], "mg", 2, "mg", 1, "mL"),
    ("digoxin {D} IV now", "digoxin 0.25 mg/mL", [125, 150, 187.5, 250], "mcg", 0.25, "mg", 1, "mL"),
    ("vitamin B12 {D} IM monthly", "vitamin B12 1000 mcg/mL", [0.5, 1], "mg", 1000, "mcg", 1, "mL"),
]
KG = [9.4, 11.6, 12.8, 14.2, 16.5, 18.3, 20.7, 22.4, 24.9]
# order, label, mg for each kg, doses in a day (1: the order is for each dose), H, Q
WT = [
    ("acetaminophen 15 mg/kg PO now", "acetaminophen liquid 160 mg/5 mL", 15, 1, 160, 5),
    ("ibuprofen 10 mg/kg PO now", "ibuprofen suspension 100 mg/5 mL", 10, 1, 100, 5),
    ("amoxicillin 50 mg/kg/day PO in 2 divided doses", "amoxicillin suspension 250 mg/5 mL", 50, 2, 250, 5),
    ("cephalexin 50 mg/kg/day PO in 4 divided doses", "cephalexin suspension 125 mg/5 mL", 50, 4, 125, 5),
    ("ondansetron 0.15 mg/kg IV now", "ondansetron 2 mg/mL", 0.15, 1, 2, 1),
]
# the references of Chapter 9: drug, lowest and highest mg for each kg, and what the range is for
RANGE = [(d, lo, hi, per, end) for d, lo, hi, per in [("acetaminophen", 10, 15, "dose"), ("ibuprofen", 5, 10, "dose"), ("amoxicillin", 40, 90, "day"), ("cefazolin", 25, 100, "day")] for end in ("lowest", "highest")]
# grams of carbohydrate, carbohydrate ratio, blood glucose, target, correction factor: always a whole number of units
MEAL = [(60, 10, 10, 6, 2), (45, 15, 12, 6, 3), (80, 10, 8, 6, 2), (30, 10, 11, 6, 2.5), (75, 15, 14, 6, 2), (48, 12, 12, 6, 3), (72, 8, 7.5, 6, 1.5), (90, 15, 16, 7, 3),
        (40, 8, 12, 7, 2.5), (84, 12, 13, 7, 2), (50, 10, 15, 6, 3), (64, 8, 10.5, 6, 1.5), (70, 10, 17, 7, 2.5), (36, 12, 14, 6, 4), (105, 15, 11, 7, 2), (55, 5, 8, 6, 1)]
# what went in, what came out (mL). The last five are negative
BAL = [([("drinks", 650), ("IV fluid", 1000)], [("urine", 1200), ("emesis", 150)]), ([("drinks", 480), ("IV fluid", 900), ("IV antibiotic", 100)], [("urine", 1050)]),
       ([("tube feed", 1200), ("water flushes", 240)], [("urine", 975), ("loose stool", 200)]), ([("drinks", 1350), ("soup", 180)], [("urine", 1125)]),
       ([("IV fluid", 2000), ("IV antibiotic", 150)], [("urine", 1400), ("wound drain", 85)]), ([("drinks", 720), ("IV fluid", 625)], [("urine", 840), ("emesis", 225)]),
       ([("drinks", 1100), ("ice chips, melted", 120)], [("urine", 865)]), ([("tube feed", 960), ("water flushes", 180), ("IV antibiotic", 50)], [("urine", 745)]),
       ([("IV fluid", 1500), ("drinks", 360)], [("urine", 1130), ("chest tube drainage", 140)]), ([("drinks", 845), ("IV fluid", 500)], [("urine", 990)]),
       ([("drinks", 540), ("IV fluid", 1200), ("IV antibiotic", 200)], [("urine", 1310), ("emesis", 95)]), ([("drinks", 1625)], [("urine", 1080), ("loose stool", 310)]),
       ([("IV fluid", 1800), ("packed red blood cells", 320)], [("urine", 1475), ("wound drain", 60)]), ([("drinks", 275), ("tube feed", 1080)], [("urine", 915)]),
       ([("drinks", 1430), ("IV antibiotic", 100)], [("urine", 1210), ("emesis", 175)]), ([("IV fluid", 750), ("drinks", 695)], [("urine", 820), ("stoma output", 350)]),
       ([("drinks", 420), ("IV fluid", 600)], [("urine", 1350), ("emesis", 180)]), ([("IV fluid", 1000), ("IV antibiotic", 50)], [("urine", 2250)]), ([("drinks", 575)], [("urine", 700), ("loose stool", 380)]),
       ([("tube feed", 840), ("water flushes", 120)], [("urine", 910), ("loose stool", 375)]), ([("drinks", 310), ("IV fluid", 800)], [("urine", 1025), ("nasogastric drainage", 540)])]
# volume and time ("h" or "min")
RATE = [(1000, 6, "h"), (1000, 8, "h"), (1000, 10, "h"), (1000, 12, "h"), (1000, 15, "h"), (1500, 12, "h"), (2000, 24, "h"), (500, 3, "h"), (500, 4, "h"), (500, 6, "h"), (500, 8, "h"),
        (250, 2, "h"), (250, 3, "h"), (250, 4, "h"), (750, 5, "h"), (750, 8, "h"), (100, 30, "min"), (50, 20, "min"), (50, 15, "min"), (100, 45, "min"), (100, 40, "min"),
        (250, 90, "min"), (75, 30, "min"), (150, 45, "min"), (100, 20, "min"), (250, 45, "min"), (60, 25, "min")]
TIME = [(v, r) for v in (250, 500, 750, 1000) for r in (40, 50, 60, 75, 80, 100, 125, 150, 200, 250) if (v * 4 / r).is_integer() and 1 <= v / r <= 20]
DRIP = [(v, h, f) for v, h in ((1000, 8), (1000, 10), (1000, 12), (500, 4), (500, 6), (250, 2), (250, 3), (750, 6), (100, 1), (600, 5), (100, 2), (50, 1))
        for f in (10, 15, 20, 60) if 8 <= v * f / h / 60 <= 63]
# order, bag, doses, D's unit, h or min, H, H's unit, Q
INF = [
    ("heparin {D} IV", "heparin 25\u00a0000 units in 500 mL", list(range(800, 1900, 50)), "units", "h", 25000, "units", 500),
    ("heparin {D} IV", "heparin 25\u00a0000 units in 250 mL", list(range(800, 1900, 100)), "units", "h", 25000, "units", 250),
    ("furosemide {D} IV", "furosemide 100 mg in 100 mL", [5, 8, 10, 15, 20], "mg", "h", 100, "mg", 100),
    ("morphine {D} IV", "morphine 100 mg in 250 mL", [2, 3, 4, 6], "mg", "h", 100, "mg", 250),
    ("diltiazem {D} IV", "diltiazem 125 mg in 125 mL", [5, 10, 15], "mg", "h", 125, "mg", 125),
    ("amiodarone {D} IV", "amiodarone 450 mg in 250 mL", [0.5, 1], "mg", "min", 450, "mg", 250),
    ("lidocaine {D} IV", "lidocaine 2000 mg in 500 mL", [1, 2, 3, 4], "mg", "min", 2000, "mg", 500),
    ("nitroglycerin {D} IV", "nitroglycerin 50 mg in 250 mL", [10, 15, 20, 30, 40, 50], "mcg", "min", 50, "mg", 250),
]
# a unit of blood: mL in the unit, hours in all. The first 15 minutes are at 50 mL/h
STEP = [(v, h) for v in (270, 285, 295, 300, 310, 325) for h in (2, 2.5, 3, 3.5)]
# bag, the pump rates, H, H's unit, Q, and the unit of the dose (each hour or each minute)
BACK = [
    ("heparin 25\u00a0000 units in 500 mL", [18, 20, 22, 24, 26, 28, 32], 25000, "units", 500, "units/h"),
    ("heparin 25\u00a0000 units in 250 mL", [9, 10, 11, 12, 14, 15, 16], 25000, "units", 250, "units/h"),
    ("morphine 100 mg in 250 mL", [5, 10, 15], 100, "mg", 250, "mg/h"),
    ("potassium chloride 20 mmol in 1000 mL", [75, 100, 125, 150], 20, "mmol", 1000, "mmol/h"),
    ("potassium chloride 40 mmol in 1000 mL", [50, 75, 100, 125], 40, "mmol", 1000, "mmol/h"),
    ("lidocaine 2000 mg in 500 mL", [15, 30, 45, 60], 2000, "mg", 500, "mg/min"),
    ("nitroglycerin 50 mg in 250 mL", [3, 6, 9, 12, 15], 50, "mg", 250, "mcg/min"),
]
# drug, one dose, its unit, lockout in minutes, hours on the pump, tries, doses given
PCA = [("morphine", 1, "mg", 6, 8, 27, 21), ("morphine", 1, "mg", 10, 12, 44, 29), ("morphine", 1.5, "mg", 10, 8, 23, 18), ("morphine", 0.5, "mg", 6, 12, 38, 32),
       ("hydromorphone", 0.2, "mg", 6, 8, 33, 24), ("hydromorphone", 0.2, "mg", 10, 12, 41, 26), ("hydromorphone", 0.1, "mg", 6, 8, 29, 22), ("hydromorphone", 0.3, "mg", 10, 8, 19, 14),
       ("fentanyl", 15, "mcg", 6, 8, 36, 27), ("fentanyl", 10, "mcg", 6, 12, 52, 43), ("fentanyl", 25, "mcg", 10, 8, 25, 17), ("fentanyl", 20, "mcg", 10, 12, 39, 28)]
# drug and label, H, H's unit, Q, the mL that were given
GIVEN = [("acetaminophen liquid 160 mg/5 mL", 160, "mg", 5, [4, 7.5, 8, 10, 12.5]), ("infant acetaminophen drops 80 mg/mL", 80, "mg", 1, [0.8, 1.25, 1.5, 2, 2.5]),
         ("ibuprofen suspension 100 mg/5 mL", 100, "mg", 5, [4, 6, 7.5, 9, 10]), ("amoxicillin suspension 250 mg/5 mL", 250, "mg", 5, [3, 4, 7.5, 8, 10]),
         ("cephalexin suspension 125 mg/5 mL", 125, "mg", 5, [4, 6, 8, 10, 12]), ("lactulose syrup 10 g/15 mL", 10, "g", 15, [7.5, 22.5, 30]),
         ("dimenhydrinate liquid 15 mg/5 mL", 15, "mg", 5, [2.5, 4, 7.5, 10])]
# enoxaparin: mg in the whole syringe, its mL, the doses that are less than the syringe
PRE = [(60, 0.6, [40, 50, 55]), (80, 0.8, [50, 65, 70, 75]), (100, 1, [70, 75, 85, 90, 95]), (120, 0.8, [90, 105]), (150, 1, [120, 135])]
# an ampoule: drug, strength in 1 mL, its unit, the mL in the ampoule, the doses that are less than the ampoule
WASTE = [("hydromorphone", 2, "mg", 1, [0.5, 0.8, 1, 1.2, 1.5]), ("morphine", 10, "mg", 1, [2, 2.5, 3, 4, 6, 7.5]), ("morphine", 15, "mg", 1, [3, 6, 9, 12]),
         ("fentanyl", 50, "mcg", 2, [25, 50, 75]), ("midazolam", 5, "mg", 1, [1, 2, 2.5, 4])]
# an IV push: what is in the syringe, the mL in the syringe, the minutes in the drug guide
PUSH = [("diluted morphine", 10, 5), ("diluted morphine", 4, 5), ("diluted hydromorphone", 6, 5), ("mixed pantoprazole", 10, 2), ("diluted famotidine", 8, 2),
        ("diluted dimenhydrinate", 10, 2), ("mixed cefazolin", 10, 5), ("furosemide", 4, 2), ("furosemide", 6, 3)]
# how many full days: the drug, one dose, its unit, doses in a day, how much there is, what it comes in
DAYS = [("metformin 500 mg", 2, "tablets", 2, 90, "bottle"), ("gabapentin 300 mg", 2, "capsules", 3, 100, "bottle"), ("prednisone 5 mg", 3, "tablets", 1, 50, "bottle"),
        ("metoprolol 50 mg", 1.5, "tablets", 2, 50, "bottle"), ("furosemide 40 mg", 1.5, "tablets", 1, 40, "bottle"), ("cephalexin 250 mg", 2, "capsules", 4, 60, "bottle"),
        ("salbutamol", 2, "puffs", 4, 100, "inhaler"), ("salbutamol", 2, "puffs", 3, 200, "inhaler"), ("lactulose syrup", 15, "mL", 2, 500, "bottle"),
        ("lactulose syrup", 30, "mL", 3, 500, "bottle"), ("amoxicillin liquid", 7.5, "mL", 3, 150, "bottle"), ("levetiracetam liquid", 7.5, "mL", 2, 300, "bottle"),
        ("valproic acid syrup", 10, "mL", 3, 450, "bottle")]
# a fluid restriction: the limit for a day in L, what the patient has had so far in mL
LIMIT = [(1.5, [("tea", 180), ("soup", 150), ("water", 120)]), (1.5, [("coffee", 200), ("juice", 125), ("milk", 250)]), (1.2, [("water", 90), ("tea", 180), ("IV fluid", 240)]),
         (1.8, [("milk", 250), ("soup", 170), ("IV fluid", 420)]), (1, [("tea", 150), ("ice cream", 60), ("water", 75)]), (2, [("coffee", 240), ("water", 350), ("IV fluid", 600)]),
         (1.5, [("juice", 110), ("tea", 230), ("IV fluid", 360)]), (1.2, [("milk", 125), ("gelatin", 100), ("water", 210)]), (1.8, [("tea", 360), ("soup", 180), ("water", 275)]),
         (2, [("juice", 250), ("milk", 220), ("soup", 160)])]
# a powder vial: order, label, doses from one vial, doses that need more than one, D's unit, final strength in 1 mL, its unit, the amount in one vial, the diluent in mL
_SW = "sterile water · final strength"
VIAL = [
    ("ceftriaxone {D} IV every 24 hours, for a child", f"ceftriaxone 1 g vial · add 9.6 mL {_SW} 100 mg/mL", [0.5, 0.65, 0.75], [], "g", 100, "mg", 1000, 9.6),
    ("ceftriaxone {D} IV every 24 hours", f"ceftriaxone 1 g vial · add 9.6 mL {_SW} 100 mg/mL", [1], [1.5, 2], "g", 100, "mg", 1000, 9.6),
    ("ampicillin {D} IV every 6 hours", f"ampicillin 1 g vial · add 3.5 mL {_SW} 250 mg/mL", [400, 600, 750, 800], [1500, 2000], "mg", 250, "mg", 1000, 3.5),
    ("ampicillin {D} IV every 6 hours", f"ampicillin 500 mg vial · add 1.8 mL {_SW} 250 mg/mL", [300, 350, 400, 450], [750, 1000], "mg", 250, "mg", 500, 1.8),
    ("cefazolin {D} IV every 8 hours", f"cefazolin 1 g vial · add 2.5 mL {_SW} 334 mg/mL", [500, 750, 900], [1500, 2000], "mg", 334, "mg", 1000, 2.5),
    ("vancomycin {D} IV every 6 hours, for a child", f"vancomycin 500 mg vial · add 10 mL {_SW} 50 mg/mL", [350, 400, 450], [], "mg", 50, "mg", 500, 10),
    ("vancomycin {D} IV every 12 hours", f"vancomycin 500 mg vial · add 10 mL {_SW} 50 mg/mL", [500], [600, 750, 900, 1000], "mg", 50, "mg", 500, 10),
    ("vancomycin {D} IV every 12 hours", f"vancomycin 1 g vial · add 20 mL {_SW} 50 mg/mL", [0.5, 0.75, 0.9], [1.25, 1.5, 1.75, 2], "g", 50, "mg", 1000, 20),
    ("penicillin G {D} IV every 6 hours", f"penicillin G 1\u00a0000\u00a0000 unit vial · add 1.6 mL {_SW} 500\u00a0000 units/mL", [600000, 750000, 900000], [1500000, 2000000], "units", 500000, "units", 1000000, 1.6),
    ("pantoprazole {D} IV now", "pantoprazole 40 mg vial · add 10 mL normal saline · final strength 4 mg/mL", [40], [80], "mg", 4, "mg", 40, 10),
]
# weight in kg, mL for each kg in a day, hours between feeds (24: a pump that runs all day)
FEED = [(kg, per, h) for kg in (1.6, 1.8, 2.1, 2.3, 2.5, 2.7, 2.9, 3.1, 3.4) for per in (120, 135, 140, 150, 160) for h in (2, 3, 4)
        if abs(kg * per * h / 24 % 1 - .5) > .02 and (kg * 10 + per / 5 + h) % 3 < 1]
FEED += [(kg, per, 24) for kg in (1.6, 1.8, 2, 2.4, 2.8, 3, 3.2) for per in (120, 135, 140, 150, 160) if abs(kg * per / 24 - round(kg * per / 24)) < 1e-9]
# label, % or :, its number, g or mg, and the mL to ask about
PCT = [("lidocaine 1%", "%", 1, "mg", [5, 20]), ("bupivacaine 0.5%", "%", 0.5, "mg", [5, 20]), ("bupivacaine 0.75%", "%", 0.75, "mg", [4, 20]),
       ("calcium gluconate 10%", "%", 10, "mg", [5, 20]), ("magnesium sulfate 20%", "%", 20, "mg", [5, 50]), ("dextrose 10% in water (D10W)", "%", 10, "g", [250, 500]),
       ("dextrose 5% in water (D5W)", "%", 5, "g", [150, 250, 500]), ("dextrose 50% in water (D50W)", "%", 50, "g", [20, 25, 40]), ("sodium chloride 0.9%", "%", 0.9, "g", [250, 500]), ("sodium chloride 3%", "%", 3, "g", [150, 250]),
       ("epinephrine 1:10\u00a0000", ":", 10000, "mg", [2, 3, 5]), ("lidocaine with epinephrine 1:200\u00a0000", ":", 200000, "mg", [8, 20])]
# a bag by gravity: mL, hours in all, hours gone, mL left, drop factor. The new order is for the hours that are left
LATE = [(v, h, t, v - v // h * t + b, f) for v, h in ((500, 4), (500, 5), (600, 6), (750, 6), (800, 8), (1000, 8), (1000, 10)) for t in range(2, h - 1) for b in (50, 75, 100) for f in (10, 15, 20)
        if b * 2 <= v // h * t and b <= v / h * (h - t) * .25 and (v // 50 + t * 2 + b // 25 + f // 5) % 4 == 0]
CONV = [([0.05, 0.125, 0.25, 0.3, 0.75, 1.5, 2], "mg", "mcg"), ([50, 75, 125, 250, 400, 1500], "mcg", "mg"), ([0.25, 0.4, 0.5, 1.2, 1.5, 2.25], "g", "mg"),
        ([125, 250, 600, 750, 1250, 3000], "mg", "g"), ([0.3, 0.75, 1.5, 2, 2.4], "L", "mL"), ([250, 450, 600, 1250, 1800], "mL", "L"),
        ([18, 26, 35, 44, 52, 66, 98, 110, 126, 143, 154, 165, 187, 198, 209, 231], "lb", "kg")]

DATA = {"topics": [{"k": k, "t": t, "ch": FILES[c], "n": c} for k, t, c in TOPICS], "tab": TAB, "liq": LIQ, "inj": INJ, "kg": KG, "wt": WT, "rate": RATE, "time": TIME, "drip": DRIP, "inf": INF, "conv": CONV, "pct": PCT, "late": LATE, "range": RANGE, "meal": MEAL, "bal": BAL, "step": STEP, "back": BACK, "pca": PCA, "given": GIVEN, "pre": PRE, "vial": VIAL, "feed": FEED, "waste": WASTE, "push": PUSH, "days": DAYS, "limit": LIMIT}


def problems():
    """Every question the page can ask: (topic, line, number, answer, unit)."""
    out = []
    step = {("mg", "mcg"): 1000, ("mcg", "mg"): .001, ("g", "mg"): 1000, ("mg", "g"): .001, ("L", "mL"): 1000, ("mL", "L"): .001}
    for i, (vals, a, b) in enumerate(CONV):
        for j, v in enumerate(vals):
            out.append(("conv", i, j, lb_to_kg(v) if a == "lb" else round(v * step[a, b], 9), b))
    for i, (o, lab, ds, du, h, hu, q, form) in enumerate(TAB):
        for j, d in enumerate(ds):
            a = (d if du == hu else d * step[du, hu]) / h
            assert abs(a * 2 - round(a * 2)) < 1e-9 and .5 <= a <= 3, (o, d, a)
            assert abs(a - round(a)) < 1e-9 or "scored" in lab, (o, d, "a half needs a scored tablet")
            out.append(("tab", i, j, round(a, 9), form))
    for k, rows in (("liq", LIQ), ("inj", INJ)):
        for i, (o, lab, ds, du, h, hu, q, _) in enumerate(rows):
            for j, d in enumerate(ds):
                r = dhq(d, du, h, hu, q)
                top = 30 if k == "liq" else 1 if "subcut" in o else 3 if " IM " in o else 10
                assert .1 <= r["ans"] <= top, (o, d, r["ans"])
                out.append((k, i, j, r["ans"], "mL"))
    for i, (o, lab, per, n, h, q) in enumerate(WT):
        for j, kg in enumerate(KG):
            r = dhq(round(kg * per / n, 9), "mg", h, "mg", q)
            assert .5 <= r["ans"] <= 30 and kg * per / n <= 1000, (o, kg)
            out.append(("wt", i, j, r["ans"], "mL"))
    for i, (v, t, u) in enumerate(RATE):
        a, _ = pump_round(v / t * (60 if u == "min" else 1))
        assert 20 <= a <= 400
        out.append(("rate", i, 0, a, "mL/h"))
    for i, (d, lo, hi, per, end) in enumerate(RANGE):
        out += [("range", i, j, round(kg * (lo if end == "lowest" else hi), 9), "mg") for j, kg in enumerate(KG)]
    for i, (g, ratio, bg, target, factor) in enumerate(MEAL):
        food, cor = g / ratio, round((bg - target) / factor, 9)
        assert food == int(food) and cor == int(cor) and cor >= 1 and bg > target and food + cor <= 20 and abs(bg / factor - (bg - target)) > 1e-9, (g, ratio, bg)   # the last: two slips must not give one number
        out.append(("meal", i, 0, food + cor, "units"))
    for i, (a, b) in enumerate(BAL):
        v = sum(x for _, x in a) - sum(x for _, x in b)
        assert 50 <= abs(v) <= 1300, (i, v)
        out.append(("bal", i, 0, v, "mL"))
    out += [("time", i, 0, v / r, "hours") for i, (v, r) in enumerate(TIME)]
    out += [("drip", i, 0, rnd(v * f / (h * 60), 0), "drops/min") for i, (v, h, f) in enumerate(DRIP)]
    for i, (o, bag, ds, du, per, h, hu, q) in enumerate(INF):
        for j, d in enumerate(ds):
            a, _ = pump_round((d if du == hu else d * step[du, hu]) / h * q * (60 if per == "min" else 1))
            assert 2 <= a <= 100, (o, d, a)
            out.append(("inf", i, j, a, "mL/h"))
    for i, (v, h) in enumerate(STEP):
        a, _ = pump_round((v - 12.5) / (h * 60 - 15) * 60)
        assert h <= 3.5 and a <= 200
        out.append(("step", i, 0, a, "mL/h"))
    for i, (bag, rates, h, hu, q, u) in enumerate(BACK):
        du, per = u.split("/")
        for j, r in enumerate(rates):
            a = round(r / q * h / (60 if per == "min" else 1) * (1 if du == hu else step[hu, du]), 9)
            assert abs(a * 10 - round(a * 10)) < 1e-9 and a <= {"units/h": 1800, "mg/h": 10, "mmol/h": 10, "mg/min": 4, "mcg/min": 100}[u], (bag, r, a)
            out.append(("back", i, j, a, u))
    for i, (d, one, u, lock, hrs, tries, given) in enumerate(PCA):
        most = 60 // lock
        assert 60 % lock == 0 and given < tries and given <= hrs * most / 2, (d, one)
        out += [("pca", i, 0, round(most * one, 9), u), ("pca", i, 1, round(given * one, 9), u)]
    for i, (lab, h, u, q, mls) in enumerate(GIVEN):
        out += [("given", i, j, round(v / q * h, 9), u) for j, v in enumerate(mls)]
    for i, (h, q, ds) in enumerate(PRE):
        for j, d in enumerate(ds):
            keep = round(d / h * q, 9)
            assert d < h and abs(keep * 100 - round(keep * 100)) < 1e-9, (h, d)
            out += [("pre", i, 2 * j, keep, "mL"), ("pre", i, 2 * j + 1, round(q - keep, 9), "mL")]
    for i, (d, h, u, v, ds) in enumerate(WASTE):
        for j, x in enumerate(ds):
            left = round(v - x / h, 9)
            assert 0 < left < v and abs(left * 100 - round(left * 100)) < 1e-9, (d, h, x)
            out += [("waste", i, 2 * j, left, "mL"), ("waste", i, 2 * j + 1, round(v * h - x, 9), u)]
    for i, (d, ml, mins) in enumerate(PUSH):
        assert abs(ml / mins / 4 * 100 - round(ml / mins / 4 * 100)) < 1e-9 and mins >= 2, (d, ml, mins)
        out += [("push", i, 0, round(ml / mins, 9), "mL"), ("push", i, 1, round(ml / mins / 4, 9), "mL")]
    for i, (d, one, u, n, has, _) in enumerate(DAYS):
        full = int(has / (one * n) + 1e-9)
        assert 5 <= full <= 45, (d, full)
        out.append(("days", i, 0, full, "days"))
    for i, (lim, had) in enumerate(LIMIT):
        left = round(lim * 1000) - sum(v for _, v in had)
        assert 300 <= left <= 1500 and left != sum(v for _, v in had), (i, left)
        out.append(("limit", i, 0, left, "mL"))
    for i, (o, lab, one, big, du, h, hu, holds, dil) in enumerate(VIAL):
        amt = [d if du == hu else d * step[du, hu] for d in one + big]
        ml = [dhq(d, du, h, hu, 1)["ans"] for d in one + big]
        assert all(a <= holds for a in amt[:len(one)]) and all(a > holds for a in amt[len(one):]) and max(ml) <= 40 and dil < holds / h * 1.01, (o, lab)
        out += [("vial", i, j, a, "mL") for j, a in enumerate(ml[:len(one)])]
        for j in range(len(big)):
            n = -(-round(amt[len(one) + j]) // holds)          # rounded up
            assert 2 <= n <= 3
            out += [("vial", i, len(one) + 2 * j, n, "vial"), ("vial", i, len(one) + 2 * j + 1, ml[len(one) + j], "mL")]
    for i, (kg, per, h) in enumerate(FEED):
        a = rnd(kg * per / 24 * (1 if h == 24 else h), 0)
        assert 8 <= a <= 90
        out.append(("feed", i, 0, a, "mL/h" if h == 24 else "mL"))
    for i, (lab, kind, n, u, mls) in enumerate(PCT):
        one = round(n * 1000 / 100 if kind == "%" else 1000 / n, 9)
        out.append(("pct", i, 0, one, "mg"))
        out += [("pct", i, j + 1, round(one * v / (1000 if u == "g" else 1), 9), u) for j, v in enumerate(mls)]
    for i, (v, h, t, left, f) in enumerate(LATE):
        behind, new = left - (v - v / h * t), left / (h - t)
        assert v % h == 0 and behind > 0 and v / h < new <= 1.25 * v / h, (v, h, t, left)   # no order here is more than a quarter faster
        out += [("late", i, 0, behind, "mL"), ("late", i, 1, rnd(left * f / ((h - t) * 60), 0), "drops/min")]
    return out


COUNT = len(problems())

PAGE = f"""<h2>Endless Practice</h2>
<p>New questions, as many as you want. Pick one kind of math, or mix them. The page chooses the drug, the order and the label. You do the math. If your answer is a common mistake, the page tells you which one.</p>
<form class="plug" id="drill" novalidate aria-label="Endless Practice">
<div class="row one"><label for="dkT">What do you want to practise?</label>
<select id="dkT"><option value="mix">A mix of everything</option><option value="weak">What I get wrong most</option>{"".join(f'<option value="{k}">{t} (Chapter {c})</option>' for k, t, c in TOPICS)}</select></div>
<div class="row one"><label class="estbox"><input type="checkbox" id="dkE" checked> Ask me to estimate first<small>For tablets, liquids, injections and doses by weight. See <a class="xref" href="{FILES[5]}#s5-4">Chapter 5</a>.</small></label></div>
<div class="qactions"><button class="btn" type="submit">Give me a question</button></div>
</form>
<div id="drillQ"></div>
<div id="drillStats"></div>
<h3 id="worksheet">Print a worksheet</h3>
<p>Do you like paper? Make a worksheet with new numbers, and an answer key with the steps. Each sheet has a number. Type the same number, with the same two choices above it, to get the same sheet again. Print the answer key on the same day: a later update to this page can change what a number makes.</p>
<form class="plug" id="wsheet" novalidate aria-label="Print a worksheet">
<div class="row one"><label for="wsT">What kind of math?</label>
<select id="wsT"><option value="mix">A mix of everything</option>{"".join(f'<option value="{k}">{t} (Chapter {c})</option>' for k, t, c in TOPICS)}</select></div>
<div class="row one"><label for="wsN">How many questions?</label>
<select id="wsN"><option>10</option><option selected>20</option><option>30</option></select></div>
<div class="row one"><label for="wsS">Sheet number<small>Leave it empty for a new sheet</small></label>
<input id="wsS" type="text" inputmode="numeric" autocomplete="off" maxlength="4"></div>
<div class="qactions"><button class="btn" type="submit">Make a worksheet</button></div>
</form>
<div id="wsOut"></div>
<p class="note">Every drug, dose and label here is an example for practising the math. Your results stay in this browser, on this device.</p>"""
