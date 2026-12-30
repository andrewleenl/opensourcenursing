"""Chapter 2: Units and Conversions."""
from lib import *

N = 2
MASS = ["mcg", "mg", "g", "kg"]
VOL = ["mL", "L"]


def ladder(v, a, b):
    """Convert along a ×1000 ladder one step at a time. Returns (answer, [(cur, op, next, unit)])."""
    L = MASS if a in MASS else VOL
    assert a in L and b in L and a != b
    i, j, cur, steps = L.index(a), L.index(b), float(v), []
    down = i > j
    while i != j:
        nxt = cur * 1000 if down else cur / 1000
        i += -1 if down else 1
        steps.append((cur, "×" if down else "÷", nxt, L[i]))
        cur = nxt
    return round(cur, 9), steps


def conv_rat(v, a, b):
    ans, steps = ladder(v, a, b)
    down = steps[0][1] == "×"
    rat = f"<p><b>Find:</b> {fmt(v)} {a} to {b}. That is a {'big unit to a small unit, so multiply' if down else 'small unit to a big unit, so divide'}.</p>"
    if len(steps) > 1:
        rat += f"<p>It is {len(steps)} steps on the ladder, so do it {len(steps)} times.</p>"
    for cur, op, nxt, u in steps:
        rat += f"<p><b>Plug:</b> {fmt(cur)} {op} 1000 = {fmt(nxt)} {u}</p>"
    rat += f"<p><b>Check:</b> {'Smaller unit, bigger number.' if down else 'Bigger unit, smaller number.'}</p><p><b>{fmt(v)} {a} = {fmt(ans)} {b}.</b></p>"
    return ans, rat


def conv_ex(num, title, why, v, a, b, expect, extra_check=""):
    ans, steps = ladder(v, a, b)
    assert abs(ans - expect) < 1e-9, (v, a, b, ans)
    down = steps[0][1] == "×"
    find = f"<p>You have {fmt(v)} {a}. You need {b}.</p><p>{a} to {b} is a {'big unit to a small unit. Multiply.' if down else 'small unit to a big unit. Divide.'}</p>"
    if len(steps) > 1:
        find += f"<p>It is {len(steps)} steps on the ladder. Do one step at a time.</p>"
    plug = "".join(keys([fmt(c), op, "1000"], f"{fmt(n)} {u}") for c, op, n, u in steps)
    chk = f"<p>{'Smaller unit, bigger number.' if down else 'Bigger unit, smaller number.'} {fmt(ans)} is {'bigger' if down else 'smaller'} than {fmt(v)}.</p>{extra_check}"
    return ex(f"ex{num}", num, title, why, [("Find", find), ("Plug", plug), ("Check", chk), ("Answer", give(f"{fmt(v)} {a} = {fmt(ans)} {b}"))])


def build(shell):
    bank = Bank()
    CQ = [
        ("The order is for 0.8 g. The label is in mg. Change <strong>0.8 g</strong> to mg.", 0.8, "g", "mg", 800),
        ("The order is for 250 mg. The label is in g. Change <strong>250 mg</strong> to g.", 250, "mg", "g", 0.25),
        ("The order is for 0.025 mg. The label is in mcg. Change <strong>0.025 mg</strong> to mcg.", 0.025, "mg", "mcg", 25),
        ("The order is for 75 mcg. The label is in mg. Change <strong>75 mcg</strong> to mg.", 75, "mcg", "mg", 0.075),
        ("A patient drank 1.8 L in a day. Change <strong>1.8 L</strong> to mL.", 1.8, "L", "mL", 1800),
        ("A patient drank 750 mL. Change <strong>750 mL</strong> to L.", 750, "mL", "L", 0.75),
        ("Change <strong>0.002 g</strong> to mcg. Go one step at a time.", 0.002, "g", "mcg", 2000),
    ]
    for stem, v, a, b, e in CQ:
        ans, rat = conv_rat(v, a, b)
        assert abs(ans - e) < 1e-9, (v, a, b, ans, e)
        bank.num(stem, ans, b, rat)
    assert fmt(110 / 2.2) == "50"
    bank.num("A patient weighs <strong>110 lb</strong>. What is the weight in kg?", 50, "kg",
             "<p><b>Find:</b> 110 lb to kg. Pounds to kilograms: divide by 2.2.</p><p><b>Plug:</b> 110 ÷ 2.2 = 50</p><p><b>Check:</b> The kg number is smaller than the lb number, and a little less than half.</p><p><b>110 lb = 50 kg.</b></p>")
    raw = 171 / 2.2
    assert f"{raw:.4f}" == "77.7273" and rnd(raw, 1) == 77.7
    bank.num("A patient weighs <strong>171 lb</strong>. What is the weight in kg? Round to one decimal place.", 77.7, "kg",
             "<p><b>Find:</b> 171 lb to kg. Pounds to kilograms: divide by 2.2.</p><p><b>Plug:</b> 171 ÷ 2.2 = 77.7272…</p><p><b>Round:</b> keep one decimal place. The next digit is 2. That is 4 or less, so do not change the last digit you keep.</p><p><b>Check:</b> The kg number is smaller than the lb number, and a little less than half.</p><p><b>171 lb = 77.7 kg.</b></p>")
    assert fmt(1.25 * 60) == "75"
    bank.num("An infusion runs for <strong>1.25 hours</strong>. How many minutes is that?", 75, "min",
             "<p><b>Find:</b> 1.25 h to min. Hours to minutes: multiply by 60.</p><p><b>Plug:</b> 1.25 × 60 = 75</p><p><b>Check:</b> Minutes are smaller than hours, so the number gets bigger.</p><p><b>1.25 h = 75 min.</b></p>")
    assert fmt(5 / 1000) == "0.005" and fmt(5 * 1000) == "5000"
    bank.mc("A classmate changes <strong>5 mg</strong> to mcg and gets 0.005. What went wrong?",
            ["They multiplied by 100 when each step on the ladder is 1000.",
             "They multiplied by 1000 two times instead of one time.",
             "They divided by 1000 when they should have multiplied.",
             "They divided by 100 when each step on the ladder is 1000."], "c",
            "<strong>C is correct.</strong> mg to mcg is a big unit to a small unit, so multiply: 5 × 1000 = 5000 mcg. Dividing gives 0.005. The check catches it: a smaller unit must give a bigger number. <strong>A is incorrect:</strong> that would give 500. <strong>B is incorrect:</strong> that would give 5 000 000, a number that went the right way but too far. <strong>D is incorrect:</strong> that would give 0.05.")
    ans, rat = conv_rat(0.4, "mg", "mcg")
    assert abs(ans - 400) < 1e-9
    bank.num("The order is for 0.4 mg. The label is in mcg. Change <strong>0.4 mg</strong> to mcg.", ans, "mcg", rat)
    ans, rat = conv_rat(3.46, "kg", "g")
    assert abs(ans - 3460) < 1e-9
    bank.num("A newborn weighs <strong>3.46 kg</strong>. The chart asks for grams. Change <strong>3.46 kg</strong> to g.", ans, "g", rat)
    assert fmt(90 / 60) == "1.5"
    bank.num("An IV antibiotic runs over <strong>90 minutes</strong>. How many hours is that?", 1.5, "hours",
             "<p><b>Find:</b> 90 minutes to hours. Minutes to hours: divide by 60.</p><p><b>Plug:</b> 90 ÷ 60 = 1.5</p><p><b>Check:</b> hours are bigger than minutes, so the number gets smaller. 1.5 hours is 1 hour and 30 minutes. Do not write it as 1.3 hours.</p><p><b>90 minutes = 1.5 hours.</b></p>")
    bank.mc("A classmate wants to change <strong>heparin 5000 units</strong> into mg before using a vial labelled in units/mL. What do you tell them?",
            ["Keep units. They do not change into mg.",
             "Divide by 1000. mg are bigger than units.",
             "Multiply by 1000. Units are very small.",
             "Ask pharmacy for a vial with a label in mg."], "a",
            "<strong>A is correct.</strong> Heparin and insulin are measured in units. Units cannot be changed into mg. The order and the label are both in units, so no change is needed. <strong>B and C are incorrect:</strong> × 1000 and ÷ 1000 work only between kg, g, mg and mcg, or L and mL. <strong>D is incorrect:</strong> the order and the label already match, in units. There is nothing to ask pharmacy about.")

    outcomes = """<h2>What You Will Be Able To Do</h2>
<p>When you finish this chapter and its practice questions, you will be able to:</p>
<ol class="steps">
<li>Name the units used for doses, volumes and body weight.</li>
<li>Change one unit into another with × 1000 or ÷ 1000.</li>
<li>Change pounds into kilograms.</li>
<li>Change hours into minutes, and minutes into hours.</li>
<li>Check a conversion before you use it.</li>
</ol>
<p>You will use this chapter every time an order and a label are in different units.</p>"""

    s21 = f"""<h2>2.1 The Units You Will Use</h2>
<p>You only need eight units for almost all medication math (Table 2.1).</p>
{table("Table 2.1 The units used in this book", ["Unit", "Short form", "What it measures", "Where you see it"], [
    ["kilogram", "kg", "Weight", "Body weight"],
    ["gram", "g", "Weight", "Larger drug doses"],
    ["milligram", "mg", "Weight", "Most drug doses"],
    ["microgram", "mcg", "Weight", "Very small drug doses"],
    ["litre", "L", "Volume", "IV fluids, intake and output"],
    ["millilitre", "mL", "Volume", "Liquid medications, syringes, IV rates"],
    ["unit", "units", "How strongly a drug acts", "Insulin, heparin and a few other drugs, such as penicillin G"],
    ["millimole", "mmol", "Amount of a substance", "Electrolytes such as potassium"],
], row_head=True)}
{box("clinical-safety", "Units and mmol stand alone", "<p>Insulin and heparin are measured in units. These units cannot be changed into mg. Do not change mmol into mg either. That needs a chemistry formula. Use units and mmol exactly as they are written on the order and the label. If the order and the label use different ones, ask pharmacy.</p>")}
{box("canadian-context", "Kilograms first, pounds second", "<p>In Canada, doses, volumes and weights use the metric system. You will still see pounds, because many patients know their weight in pounds.</p>")}"""

    s22 = f"""<h2>2.2 The One Rule</h2>
<div class="sm-wrap">
{fig("fig_ch02_stairs", "Figure 2.1", "The weight ladder, drawn as steps. Each step down is × 1000. Each step up is ÷ 1000.",
     "Drawing of four stairs going down from left to right, labelled kg (kilograms), g (grams), mg (milligrams) and mcg (micrograms). A red arrow at each step down is marked times 1000. A key says: down a step, times 1000; up a step, divide by 1000.")}
<p>The weight units sit on a ladder (Figure 2.1). So do the volume units. Each step on the ladder is 1000.</p>
<div class="sm-ladder"><span class="units">kg → g → mg → mcg</span><span class="how">Biggest unit on the left. Smallest unit on the right.</span></div>
<div class="sm-ladder"><span class="units">L → mL</span><span class="how">Bigger unit on the left. Smaller unit on the right.</span></div>
<div class="sm-formula" role="group" aria-label="The rule"><span class="lbl">The one rule</span>
<span class="f">Big unit to small unit: × 1000</span><span class="f">Small unit to big unit: ÷ 1000</span></div>
</div>
<p class="sm-say">Smaller unit, bigger number. Bigger unit, smaller number.</p>
{conv_ex(1, "Grams to milligrams", "The order is in g. The label is in mg.", 0.5, "g", "mg", 500)}
{conv_ex(2, "Micrograms to milligrams", "The order is in mcg. The label is in mg.", 125, "mcg", "mg", 0.125, "<p>Write 0.125, never .125.</p>")}
{conv_ex(3, "Litres to millilitres", "An IV order is in L. The pump works in mL.", 1.5, "L", "mL", 1500)}
{conv_ex(4, "Two steps", "g to mcg is two steps on the ladder.", 0.001, "g", "mcg", 1000)}
{conv_ex(5, "Kilograms to grams", "A newborn weighs 3.5 kg. The chart asks for grams.", 3.5, "kg", "g", 3500)}"""

    assert fmt(154 / 2.2) == "70"
    s23 = f"""<h2>2.3 Pounds and Kilograms</h2>
<p>Many doses depend on body weight in kg. Some scales and charts show pounds.</p>
<div class="sm-formula" role="group" aria-label="The rule for pounds and kilograms"><span class="lbl">Pounds and kilograms</span>
<span class="f">lb ÷ 2.2 = kg</span></div>
<p>Round your answer to one decimal place.</p>
<p>That rule is only for a weight you changed from pounds. If the chart already gives kg, use the weight <strong>exactly as charted</strong>. This matters most for babies. A 2.85 kg newborn is 2.85 kg, not 2.9 kg. Weigh a baby in kg or g, not in pounds.</p>
{ex("ex6", 6, "Pounds to kilograms", "A scale shows the weight in pounds: 154 lb.", [
    ("Find", "<p>You have 154 lb. You need kg.</p>"),
    ("Plug", keys(["154", "÷", "2.2"], "70")),
    ("Check", "<p>The kg number is smaller than the lb number, and a little less than half. 70 is a little less than half of 154.</p>"),
    ("Answer", give("154 lb = 70 kg")),
])}
{ex("ex7", 7, "A long answer", "The patient weighs 185 lb.", [
    ("Find", "<p>You have 185 lb. You need kg.</p>"),
    ("Plug", keys(["185", "÷", "2.2"], "84.0909…")),
    ("Round", "<p>Keep one decimal place. Cut after it: 84.0 | 909…</p><p>The next digit is 9. That is 5 or more, so round up.</p>"),
    ("Check", "<p>84.1 is a little less than half of 185.</p>"),
    ("Answer", give("185 lb = 84.1 kg")),
])}
{box("clinical-safety", "Weigh in kilograms when you can", "<p>Someone may write the weight in pounds but label it kg. Then a weight-based dose (Chapter 8) will be more than double.</p><p>If the scale reads in kg, record kg. Then there is nothing to convert and nothing to mix up.</p>")}"""

    assert fmt(1.5 * 60) == "90" and fmt(30 / 60) == "0.5" and fmt(45 / 60) == "0.75"
    s24 = f"""<h2>2.4 Hours and Minutes</h2>
<p>IV calculations use hours and minutes. One hour is 60 minutes (Table 2.2).</p>
{table("Table 2.2 Changing hours and minutes", ["To change", "Do this", "Example"], [
    ["hours to minutes", "× 60", "1.5 h = 90 min"],
    ["minutes to hours", "÷ 60", "30 min = 0.5 h<br>45 min = 0.75 h"],
], row_head=True)}
<div class="sm-wrap">
{fig("fig_ch02_clock", "Figure 2.2", "1.5 hours is not 1.3 hours.",
     "Two pairs of clock faces. On the left, 1.5 h: one full clock and half a clock, which is 60 plus 30, or 90 minutes. On the right, 1.3 h: one full clock and three tenths of a clock, which is 60 plus 18, or 78 minutes. So 1 hour 30 minutes is 1.5 h.")}
<p>Minutes are the smaller unit, so hours to minutes makes the number bigger:</p>
{keys(["2.5", "×", "60"], "150")}
<p>2.5 hours is 150 minutes.</p>
<p>The digits after the point are part of an hour, not minutes. 1 hour and 30 minutes is 1.5 h, not 1.3 h (Figure 2.2).</p>
<p>Not sure? Change it back: 1.3 × 60 = 78. That is 12 minutes short of 90.</p>
</div>"""

    s25 = f"""<h2>2.5 Survival Checks</h2>
<p>A conversion mistake is usually a big one: one thousand times too much, or one thousand times too little. Ask these five questions every time.</p>
{checks([
    ("Which way are you going?", ["To a smaller unit, the number gets bigger. To a bigger unit, the number gets smaller. If your number went the wrong way, you pressed the wrong key."]),
    ("Did you go one step at a time?", ["Each step on the ladder is 1000. g to mcg is two steps. Do them one after the other."]),
    ("Is it mg or mcg?", ["Read the unit twice. Mixing up mg and mcg is a one-thousand-times error."]),
    ("Can these units be changed at all?", ["Do not change insulin or heparin units, or mmol, into mg.", f"mg cannot be changed into mL without a label. That is the job of the formula in {ch_link(4)}."]),
    ("Is it written safely?", [f"Write 0.25, never .25. Write 5, never 5.0. Write mcg, never µg ({ISMP_CITE})."]),
])}
{box("clinical-safety", "When a conversion looks wrong", "<ol><li>Stop.</li><li>Say the check out loud: “Smaller unit, bigger number.”</li><li>Clear the calculator and do it again.</li><li>Still unsure? Ask before you use the number.</li></ol>")}"""

    opts = "".join(f"<option>{u}</option>" for u in ["g", "mg", "mcg", "kg", "L", "mL", "lb", "h", "min"])
    opts_to = "".join(f"<option{' selected' if u == 'mg' else ''}>{u}</option>" for u in ["g", "mg", "mcg", "kg", "L", "mL", "lb", "h", "min"])
    tool = f"""<h2>2.6 Convert It</h2>
<p>Type a number. Pick the unit you have and the unit you need. The tool shows the keys to press, one step at a time.</p>
<p class="note">This is a practice tool for learning. Do not use it for patient care.</p>
<form class="plug" id="convert" novalidate aria-label="Convert It practice tool">
<div class="row"><label for="cN">The number you have<small>and its unit</small></label>
<input id="cN" type="text" inputmode="decimal" autocomplete="off"><select id="cFrom" aria-label="Unit you have">{opts}</select></div>
<div class="row one"><label for="cTo">The unit you need</label>
<select id="cTo">{opts_to}</select></div>
<div class="qactions"><button class="btn" type="submit">Convert it</button><button class="btn alt" type="button" id="cClear">Clear</button></div>
<div class="out" aria-live="polite"></div>
</form>
<h3>Numbers to try</h3>
<ul>
<li>0.5 g to mg.</li>
<li>0.001 g to mcg. Count the steps.</li>
<li>185 lb to kg.</li>
<li>45 min to h.</li>
<li>250 mg to mL. What does the tool tell you?</li>
</ul>"""

    summary = f"""<h2>Survival Card</h2>
<p>The whole chapter on one screen. Take a screenshot.</p>
<div class="sm-card2">
<h3>The ladders</h3>
<div class="sm-ladder"><span class="units">kg → g → mg → mcg</span></div>
<div class="sm-ladder"><span class="units">L → mL</span></div>
<h3>The one rule</h3>
<ul><li>Big unit to small unit: × 1000.</li><li>Small unit to big unit: ÷ 1000.</li><li>Each step on the ladder is 1000.</li></ul>
<h3>Other conversions</h3>
<ul><li>lb ÷ 2.2 = kg. Round to one decimal place.</li><li>Hours × 60 = minutes. Minutes ÷ 60 = hours.</li></ul>
<h3>The five survival checks</h3>
<ol><li>Which way are you going? Smaller unit, bigger number.</li><li>Did you go one step at a time?</li><li>Is it mg or mcg?</li><li>Can these units be changed at all? No for insulin or heparin units. No for mmol.</li><li>Is it written safely? Write 0.25, never .25. Write 5, never 5.0.</li></ol>
<h3>Red flags</h3>
<ul><li>An answer that looks 1000 times too big or too small.</li></ul>
<p class="sm-say">A red flag means: Stop. Recheck. Ask.</p>
</div>
{next_row(N)}"""

    practice = """<p>Use your calculator. Type the number, then select <strong>Check answer</strong>. Every question shows the full solution.</p>
<p>Questions 11 and 15 are about catching a wrong answer.</p>"""


    terms = [
        {"t": "metric system", "d": "The system of measurement used in Canadian health care. The units in this book (mcg, mg, g, kg; mL, L) go up and down in steps of 1000."},
        {"t": "kilogram (kg)", "d": "The unit used for body weight. 1 kg is 1000 g, or about 2.2 lb."},
        {"t": "gram (g)", "d": "A unit of weight. 1 g is 1000 mg."},
        {"t": "milligram (mg)", "d": "The unit used for most drug doses. 1 mg is 1000 mcg."},
        {"t": "microgram (mcg)", "d": "The unit used for very small drug doses. 1000 mcg is 1 mg. Always write mcg, never µg."},
        {"t": "litre (L)", "d": "A unit of volume. 1 L is 1000 mL."},
        {"t": "millilitre (mL)", "d": "The unit used for liquid medications, syringes and IV rates. 1000 mL is 1 L."},
        {"t": "unit", "d": "A measure of how strongly a drug acts, used for insulin and heparin. Always write the word units. It cannot be changed into mg."},
        {"t": "millimole (mmol)", "d": "A unit for the amount of a substance, such as potassium. Use it just as it is written. Never change it into mg."},
        {"t": "conversion", "d": "Changing a number from one unit to another without changing the amount."},
        {"t": "pound (lb)", "d": "A unit of body weight that many patients use. Divide pounds by 2.2 to get kilograms. Round the kg to one decimal place."},
    ]
    pages = [
        ("s2-1", "2.1 The Units You Will Use", "text", s21),
        ("s2-2", "2.2 The One Rule", "text", s22),
        ("s2-3", "2.3 Pounds and Kilograms", "text", s23),
        ("s2-4", "2.4 Hours and Minutes", "text", s24),
        ("s2-5", "2.5 Survival Checks", "text", s25),
        ("convert-it", "2.6 Convert It", "text", tool),
        ("summary", "Survival Card", "text", summary),
        ("practice", "Practice Questions", "questions", practice),
    ]
    doc = shell.chapter(N, "Chapter 2 of Survival Math: A Canadian Open Text. Metric units for doses, volumes and weight, the × 1000 and ÷ 1000 rule, pounds to kilograms, and checks that catch a conversion error.",
                        ["An order can be in one unit and a label in another. This chapter shows you how to make them match.",
                         "There is one rule: big unit to small unit, multiply by 1000. Small unit to big unit, divide by 1000."],
                        pages, bank, terms, outcomes=outcomes, tool={"id": "convert-it", "label": "Convert It"}, search_hint="e.g. mcg, pounds")
    return FILES[N], doc, bank
