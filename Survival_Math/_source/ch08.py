"""Chapter 8: Weight-Based Doses."""
from lib import *

N = 8
WFORM = ('<div class="sm-formula" role="group" aria-label="The formula"><span class="lbl">The weight formula</span>'
         '<span class="f">Weight in kg × Dose per kg = Dose</span>'
         '<span class="short">kg × dose per kg = dose</span></div>')
DAYFORM = ('<div class="sm-formula" role="group" aria-label="The formula for a daily dose"><span class="lbl">When the order is for the whole day</span>'
           '<span class="f">Weight in kg × Dose per kg ÷ Doses in a day = Each dose</span>'
           '<span class="short">kg × dose per kg ÷ doses in a day = each dose</span></div>')


def wcard(order, weight):
    return f'<div class="sm-pair">{card("The order says", order)}{card("The patient weighs", weight)}</div>'


def build(shell):
    bank = Bank()

    def wq(stem, kg, per, unit, expect, check, lb=None, n=None, drug_unit_note=""):
        """A typed question: weight × dose per kg (÷ doses per day)."""
        total = kg * per
        ans = total / n if n else total
        assert abs(ans - expect) < 1e-9, (stem, ans, expect)
        rat = ""
        if lb is not None:
            raw = lb / 2.2
            assert abs(lb_to_kg(lb) - kg) < 1e-9, (lb, kg)
            rat += f"<p><b>Fix:</b> {fmt(lb)} lb ÷ 2.2 = {shown4(raw)} kg" + ("" if abs(raw - kg) < 1e-9 else f". Record {fmt(kg)} kg") + ".</p>"
        rat += f"<p><b>Find:</b> weight = {fmt(kg)} kg, dose per kg = {fmt(per)} {unit}" + (f", doses in a day = {n}" if n else "") + ".</p>"
        if n:
            rat += f"<p><b>Plug:</b> {fmt(kg)} × {fmt(per)} ÷ {n} = {fmt(ans)}</p><p>The whole day is {fmt(total)} {unit}. Each dose is {fmt(ans)} {unit}.</p>"
        else:
            rat += f"<p><b>Plug:</b> {fmt(kg)} × {fmt(per)} = {fmt(ans)}</p>"
        rat += f"<p><b>Check:</b> {check}</p><p><b>{'Each dose is' if n else 'The dose is'} {fmt(ans)} {unit}.</b></p>"
        bank.num(stem, ans, unit, rat)

    wq("A child weighs <strong>25 kg</strong>. Order: <strong>acetaminophen 15 mg/kg PO every 6 hours as needed for pain or fever</strong>. What is one dose in mg?", 25, 15, "mg", 375,
       "The weight is in kg. The order is for each dose, so there is nothing to divide.")
    wq("An adult weighs <strong>60 kg</strong>. Order: <strong>enoxaparin 1.5 mg/kg subcut daily</strong>. What is the dose in mg?", 60, 1.5, "mg", 90,
       "The weight is in kg. One dose a day, so the daily dose is the dose.")
    wq("An adult weighs <strong>176 lb</strong>. Order: <strong>enoxaparin 1 mg/kg subcut every 12 hours</strong>. What is one dose in mg?", 80, 1, "mg", 80,
       "The weight had to be changed to kg first. Using 176 as kg would give more than double the dose.", lb=176)
    assert lb_to_kg(37) == 16.8 and abs(16.8 * 15 - 252) < 1e-9 and 37 * 15 == 555
    wq("A child weighs <strong>37 lb</strong>. Order: <strong>acetaminophen 15 mg/kg PO every 6 hours as needed for pain or fever</strong>. What is one dose in mg?", 16.8, 15, "mg", 252,
       "The weight was rounded to one decimal place and written down before it was used. Using 37 as kg would give 555 mg, more than double.", lb=37)
    wq("An infant weighs <strong>7.5 kg</strong>. Order: <strong>ibuprofen 10 mg/kg PO every 8 hours as needed for pain or fever</strong>. What is one dose in mg?", 7.5, 10, "mg", 75,
       "The weight is in kg. A small patient gets a small dose.")
    wq("A child weighs <strong>30 kg</strong>. Order: <strong>amoxicillin 45 mg/kg/day PO in 2 divided doses</strong>. What is one dose in mg?", 30, 45, "mg", 675,
       "The order says per day, so you divide by the number of doses.", n=2)
    wq("A child weighs <strong>17 kg</strong>. Order: <strong>cephalexin 40 mg/kg/day PO divided every 6 hours</strong>. What is one dose in mg?", 17, 40, "mg", 170,
       "The order says per day. Every 6 hours is 4 doses in a day (24 ÷ 6 = 4).", n=4)
    wq("An adult weighs <strong>65 kg</strong>. Order: <strong>heparin 80 units/kg IV now</strong>. What is the dose in units?", 65, 80, "units", 5200,
       "The formula works the same way with units. Heparin is a high-alert medication.")
    # two formulas, one after the other
    d1 = 10 * 15
    r1 = dhq(d1, "mg", 160, "mg", 5)
    assert fmt(d1) == "150" and fmt(r1["ans"]) == "4.7"
    bank.num("A child weighs <strong>10 kg</strong>. Order: <strong>acetaminophen 15 mg/kg PO every 6 hours as needed for pain or fever</strong>. Label: <strong>acetaminophen oral liquid 160 mg/5 mL</strong>. How many mL will you give?", r1["ans"], "mL",
             f"<p><b>Work out D:</b> 10 × 15 = 150 mg. This is D.</p><p><b>Find:</b> D = 150 mg, H = 160 mg, Q = 5 mL.</p><p><b>Plug:</b> 150 ÷ 160 × 5 = {r1['shown']}</p><p><b>Round:</b> {round_line(r1)}</p><p><b>Check:</b> D (150 mg) is a little smaller than H, so the answer must be a little less than 5 mL. It is.</p><p><b>Give 4.7 mL.</b></p>")
    assert lb_to_kg(44) == 20
    d2 = 20 * 10
    r2 = dhq(d2, "mg", 100, "mg", 5)
    assert fmt(r2["ans"]) == "10"
    bank.num("A child weighs <strong>44 lb</strong>. Order: <strong>ibuprofen 10 mg/kg PO every 8 hours as needed for pain or fever</strong>. Label: <strong>ibuprofen oral suspension 100 mg/5 mL</strong>. How many mL will you give?", r2["ans"], "mL",
             "<p><b>Fix:</b> 44 lb ÷ 2.2 = 20 kg.</p><p><b>Work out D:</b> 20 × 10 = 200 mg. This is D.</p><p><b>Find:</b> D = 200 mg, H = 100 mg, Q = 5 mL.</p><p><b>Plug:</b> 200 ÷ 100 × 5 = 10</p><p><b>Check:</b> D (200 mg) is bigger than H, so the answer must be more than 5 mL. It is.</p><p><b>Give 10 mL.</b></p>")
    wq("A newborn weighs <strong>3.2 kg</strong>. Order: <strong>ampicillin 50 mg/kg IV every 8 hours</strong>. What is one dose in mg?", 3.2, 50, "mg", 160,
       "The weight is in kg. Type the decimal point carefully: 3.2, not 32.")
    assert fmt(10 * 44) == "440" and fmt(10 * 20) == "200"
    bank.mc("A child weighs <strong>44 lb</strong>. Order: <strong>ibuprofen 10 mg/kg PO every 8 hours as needed for pain or fever</strong>. A classmate’s answer is 440 mg. What went wrong?",
            ["They divided the weight by the dose per kg.",
             "They rounded the weight before they used it.",
             "They used the weight in pounds as if it were kg.",
             "They forgot to divide by the doses in a day."], "c",
            "<strong>C is correct.</strong> 10 × 44 = 440. The weight must be in kg first: 44 lb ÷ 2.2 = 20 kg, then 20 × 10 = 200 mg. Using pounds gives more than double the dose. <strong>A is incorrect:</strong> that would give 4.4. <strong>B is incorrect:</strong> 44 lb is exactly 20 kg. <strong>D is incorrect:</strong> the order is for each dose, not for the day.")
    assert fmt(22 * 45) == "990" and fmt(22 * 45 / 2) == "495"
    bank.mc("A child weighs <strong>22 kg</strong>. Order: <strong>amoxicillin 45 mg/kg/day PO in 2 divided doses</strong>. A classmate plans to give 990 mg for each dose. What went wrong?",
            ["They used the weight in pounds as if it were kg.",
             "They did not divide the daily dose by the number of doses.",
             "They multiplied by the number of doses when they should not.",
             "They changed the dose from mg into mcg by mistake."], "b",
            "<strong>B is correct.</strong> 22 × 45 = 990 mg is the dose for the whole day. Divide by 2 doses: 990 ÷ 2 = 495 mg each dose. Giving 990 mg twice gives double the daily dose. <strong>A is incorrect:</strong> the weight is already in kg. <strong>C is incorrect:</strong> that would give 1980. <strong>D is incorrect:</strong> the units did not change.")

    outcomes = f"""<h2>What You Will Be Able To Do</h2>
<p>When you finish this chapter and its practice questions, you will be able to:</p>
<ol class="steps">
<li><strong>Find</strong> the weight in kg and the dose per kg.</li>
<li><strong>Plug</strong> them into the weight formula.</li>
<li>Tell a dose for <strong>each dose</strong> from a dose for the <strong>whole day</strong>.</li>
<li>Use the weight formula first and the one formula second, when the answer is needed in mL.</li>
</ol>
<p>You need pounds to kilograms from {ch_link(2)}.</p>"""

    s81 = f"""<h2>8.1 The Weight Formula</h2>
<p>Some doses depend on how much the patient weighs. A bigger patient gets a bigger dose. This is how most doses for children are ordered, and some doses for adults.</p>
<p>The order gives a dose for each kilogram of body weight.</p>
<div class="sm-one">{card("The order says", "acetaminophen 15 mg/kg PO every 6 hours as needed for pain or fever")}</div>
<p class="sm-say">Read mg/kg as “mg for each kilogram”.</p>
<p>Here the slash means “for each”, not “in” as on a label.</p>
{WFORM}
<p>Table 8.1 shows where to find the two numbers.</p>
{table("Table 8.1 The two numbers in the weight formula", ["Number", "What it means", "Where you find it"], [
    ["Weight in kg", "How much the patient weighs, in kilograms.", "The chart. Use a measured weight, not a guess."],
    ["Dose per kg", "How much drug for each kilogram.", "The order. It ends in /kg."],
], row_head=True)}
{box("clinical-safety", "Kilograms only", f"<p>The formula only works with kg. Pounds used as kilograms gives more than double the dose.</p><p>If the weight is in pounds, change it first: lb ÷ 2.2 = kg. Round it to one decimal place, write it down, then use that weight in the formula. See {ch_link(2)}.</p><p>If the weight is charted in kg, do not round it. Use a baby’s weight exactly as charted: 2.85 kg, not 2.9 kg.</p>")}"""

    ex1 = ex("ex1", 1, "A dose for a child", "The weight is already in kg.", [
        ("Find", "<p>Weight = 20 kg</p><p>Dose per kg = 15 mg</p>"),
        ("Plug", keys(["20", "×", "15"], "300")),
        ("Check", "<p>The weight is in kg.</p><p>The order is for each dose, so there is nothing to divide.</p><p>A child’s dose should not be bigger than the usual adult dose (see 8.5). An adult dose of acetaminophen is often 325 to 1000 mg, so 300 mg is not bigger.</p>"),
        ("Answer", give("The dose is 300 mg.")),
    ], cards=wcard("acetaminophen 15 mg/kg PO every 6 hours as needed for pain or fever", "20 kg"))
    assert fmt(20 * 15) == "300"
    s82 = f"""<h2>8.2 Find, Plug, Check</h2>
<ol class="steps">
<li><strong>Find.</strong> Find the weight in kg on the chart. Find the dose per kg on the order.</li>
<li><strong>Plug.</strong> Type kg × dose per kg = on your calculator.</li>
<li><strong>Check.</strong> Ask the five survival questions in <a href="#s8-5">8.5</a>.</li>
</ol>
<p class="sm-next">Figure 8.1 shows Example 1: one lot of 15 mg for each kilogram.</p>
{beside(ex1, fig("fig_ch08_weight", "Figure 8.1", "Example 1: the dose is 15 mg for each kilogram. Twenty kilograms, twenty lots of 15 mg.",
     "A child stands on a scale that reads 20.0 kg. The order is 15 mg/kg. Twenty blocks, one for each kilogram, each hold 15 mg. kg × dose per kg: 20 × 15 = 300 mg. A note says: Weight in pounds? Fix it first: 154 lb ÷ 2.2 = 70 kg. Kilograms only."))}"""

    assert lb_to_kg(154) == 70 and fmt(70 * 1) == "70" and fmt(75 * 80) == "6000"
    ex2 = ex("ex2", 2, "The weight is in pounds", "Change pounds to kilograms before anything else.", [
        ("Fix", "<p>The weight is in lb. The formula needs kg.</p>" + keys(["154", "÷", "2.2"], "70") + "<p>Weight = 70 kg</p>"),
        ("Find", "<p>Weight = 70 kg</p><p>Dose per kg = 1 mg</p>"),
        ("Plug", keys(["70", "×", "1"], "70")),
        ("Check", "<p>The weight is in kg now. 70 is a little less than half of 154.</p><p>If you had used 154, the dose would be more than double.</p>"),
        ("Answer", give("The dose is 70 mg.")),
    ], cards=wcard("enoxaparin 1 mg/kg subcut every 12 hours", "154 lb"))
    ex3 = ex("ex3", 3, "A dose in units", "The formula works the same way with units.", [
        ("Find", "<p>Weight = 75 kg</p><p>Dose per kg = 80 units</p>"),
        ("Plug", keys(["75", "×", "80"], "6000")),
        ("Check", "<p>The weight is in kg.</p><p>Heparin is a high-alert medication. Follow your agency’s double-check policy.</p>"),
        ("Answer", give("The dose is 6000 units.")),
    ], cards=wcard("heparin 80 units/kg IV now", "75 kg"))
    d = 12 * 15
    r = dhq(d, "mg", 160, "mg", 5)
    assert fmt(d) == "180" and fmt(r["ans"]) == "5.6" and r["shown"] == "5.625"
    ex4 = ex("ex4", 4, "Two formulas, one after the other", "The weight formula gives you D. The one formula turns D into mL.", [
        ("Work out D", "<p>Weight = 12 kg</p><p>Dose per kg = 15 mg</p>" + keys(["12", "×", "15"], "180") + "<p>The dose is 180 mg. This is D. Do not round it.</p>"),
        ("Find", "<p>D = 180 mg</p><p>H = 160 mg</p><p>Q = 5 mL</p>"),
        ("Plug", keys(["180", "÷", "160", "×", "5"], "5.625")),
        ("Round", f"<p>{round_line(r).replace('4 or less, so do not change the last digit you keep', '4 or less: keep 5.6')}</p><p>5.625 rounds to 5.6 mL.</p>"),
        ("Check", "<p>The units match: mg and mg.</p><p>D (180 mg) is a little bigger than H, so the answer must be a little more than 5 mL. It is.</p>"),
        ("Give", give("Give 5.6 mL.")),
    ], cards=f'<div class="sm-pair">{card("The order says", "acetaminophen 15 mg/kg PO every 6 hours as needed for pain or fever")}{card("The label says", "acetaminophen oral liquid 160 mg/5 mL")}</div><p>The child weighs 12 kg.</p>')
    s83 = f"""<h2>8.3 Worked Examples</h2>
<p>Press the keys as you read.</p>
{ex2}{ex3}{ex4}
{box("math-tip", "Round once, at the end", "<p>When the weight formula is the first of two steps, write its answer down in full. Do not round it. Use that number as D. Round only the final answer.</p>")}"""

    assert fmt(20 * 45) == "900" and fmt(20 * 45 / 2) == "450" and fmt(15 * 40 / 4) == "150"
    ex5 = ex("ex5", 5, "A dose for the whole day", "The order says /kg/day. That is the total for 24 hours.", [
        ("Find", "<p>Weight = 20 kg</p><p>Dose per kg = 45 mg, for the whole day</p><p>Doses in a day = 2</p>"),
        ("Plug", keys(["20", "×", "45", "÷", "2"], "450")),
        ("Check", "<p>20 × 45 = 900 mg is the whole day. Two doses of 450 mg add up to 900 mg.</p>"),
        ("Answer", give("Each dose is 450 mg.")),
    ], cards=wcard("amoxicillin 45 mg/kg/day PO in 2 divided doses", "20 kg"))
    ex6 = ex("ex6", 6, "Every 6 hours", "Work out the number of doses in a day first.", [
        ("Find", "<p>Weight = 15 kg</p><p>Dose per kg = 40 mg, for the whole day</p><p>Every 6 hours is 4 doses in a day.</p>"),
        ("Plug", keys(["15", "×", "40", "÷", "4"], "150")),
        ("Check", "<p>15 × 40 = 600 mg is the whole day. Four doses of 150 mg add up to 600 mg.</p>"),
        ("Answer", give("Each dose is 150 mg.")),
    ], cards=wcard("cephalexin 40 mg/kg/day PO divided every 6 hours", "15 kg"))
    s84 = f"""<h2>8.4 Per Dose or Per Day?</h2>
<p>Read the order to the end. It matters a lot (Table 8.2).</p>
{table("Table 8.2 Two kinds of weight-based order", ["The order says", "It means", "What you do"], [
    ["15 mg/kg every 6 hours", "15 mg for each kg, <strong>every time</strong> you give it.", "kg × dose per kg"],
    ["45 mg/kg/day in 2 divided doses", "45 mg for each kg, <strong>for the whole day</strong>, split into 2 doses.", "kg × dose per kg ÷ 2"],
], row_head=True)}
{DAYFORM}
<p>Divide 24 by the hours between doses (Table 8.3).</p>
{table("Table 8.3 How many doses in a day", ["The order says", "Doses in a day", "Why"], [
    ["once a day (daily)", "1", "24 ÷ 24 = 1"], ["every 12 hours (twice a day)", "2", "24 ÷ 12 = 2"], ["every 8 hours", "3", "24 ÷ 8 = 3"], ["every 6 hours", "4", "24 ÷ 6 = 4"], ["every 4 hours", "6", "24 ÷ 4 = 6"],
], row_head=True)}
{ex5}{ex6}
{box("clinical-safety", "The most dangerous mix-up in this chapter", "<p>If you give a whole day’s dose every time, the patient gets two to six times too much.</p><p>Look for the word <strong>day</strong> in the order. If you are not sure whether an order is per dose or per day, ask the prescriber.</p>")}"""

    s85 = f"""<h2>8.5 Survival Checks</h2>
<p>Ask these five questions every time.</p>
{checks([
    ("Is the weight in kg?", ["If it is in pounds, divide by 2.2 first. The kg number is always a little less than half the lb number.", "If it is charted in kg, use it exactly as charted. Do not round a baby’s weight."]),
    ("Is the weight real and recent?", ["Use a measured weight from the chart. Never guess a weight. For children, weights change quickly, so use the newest one."]),
    ("Is it per dose or per day?", ["If the order says /kg/day, divide by the number of doses in a day."]),
    ("Does the size make sense?", ["A heavier patient gets a bigger dose. A child’s dose should not be bigger than the usual adult dose. If you do not know the usual adult dose, look it up in your agency’s drug guide. If the child’s dose is bigger, that is a red flag: Stop. Recheck. Ask."]),
    ("Did you round once, at the end?", ["A dose in mg or units is not rounded in this book. Write it in full: 84.1 × 15 = 1261.5 mg. If it goes into D ÷ H × Q, use the full number. Round only the final mL. One exception: a weight changed from pounds is rounded to one decimal place first."]),
])}
{box("clinical-safety", "When an answer fails a check", "<ol><li>Stop. Do not give the medication.</li><li>Check the weight, then start again from the order.</li><li>Still fails? Ask pharmacy, the prescriber or your instructor.</li></ol>")}"""

    units = "".join(f"<option>{u}</option>" for u in ["mg", "mcg", "g", "units"])
    s86 = f"""<h2>8.6 Dose It</h2>
<p>Type the weight and the dose per kg. The tool changes pounds to kilograms, shows the keys to press and works out the dose.</p>
<p class="note">This is a practice tool for learning. Do not use it for patient care.</p>
<form class="plug" id="doseit" novalidate aria-label="Dose It practice tool">
<div class="row"><label for="wW">Weight<small>From the chart</small></label>
<input id="wW" type="text" inputmode="decimal" autocomplete="off"><select id="wWu" aria-label="Unit of weight"><option>kg</option><option>lb</option></select></div>
<div class="row"><label for="wD">Dose per kg<small>From the order</small></label>
<input id="wD" type="text" inputmode="decimal" autocomplete="off"><select id="wDu" aria-label="Unit of the dose">{units}</select></div>
<div class="row one"><label for="wPer">The order is for</label>
<select id="wPer"><option value="dose">each dose (for example, 15 mg/kg every 6 hours)</option><option value="day">the whole day (for example, 45 mg/kg/day)</option></select></div>
<div class="row one" id="wNrow"><label for="wN">Doses in a day<small>Every 8 hours is 3. Every 6 hours is 4.</small></label>
<input id="wN" type="text" inputmode="numeric" autocomplete="off"></div>
<div class="qactions"><button class="btn" type="submit">Dose it</button><button class="btn alt" type="button" id="wClear">Clear</button></div>
<div class="out" aria-live="polite"></div>
</form>
<h3>Numbers to try</h3>
<ul>
<li>20 kg. 15 mg per kg. Each dose.</li>
<li>154 lb. 1 mg per kg. Each dose. Watch the weight change.</li>
<li>20 kg. 45 mg per kg. The whole day, in 2 doses.</li>
<li>185 lb. 15 mg per kg. Each dose. What weight does the tool use?</li>
</ul>"""

    summary = f"""<h2>Survival Card</h2>
<p>The whole chapter on one screen. Take a screenshot.</p>
<div class="sm-card2">
<h3>The formulas</h3>
{WFORM}
{DAYFORM}
<ul><li>Every 12 hours: 2 doses. Every 8 hours: 3. Every 6 hours: 4. Every 4 hours: 6.</li></ul>
<h3>If you need mL</h3>
<p>Weight formula first. Its answer is D. Then D ÷ H × Q.</p>
<h3>The five survival checks</h3>
<ol><li>Is the weight in kg? lb ÷ 2.2 = kg.</li><li>Is the weight real and recent?</li><li>Is it per dose or per day?</li><li>Does the size make sense?</li><li>Did you round once, at the end?</li></ol>
<h3>Red flags</h3>
<ul><li>A child’s dose bigger than the usual adult dose.</li></ul>
<p class="sm-say">A red flag means: Stop. Recheck. Ask.</p>
</div>
{next_row(N)}"""

    practice = """<p>Use your calculator. Change pounds to kg first, and round to one decimal place. Use a weight charted in kg exactly as it is. Every question shows the full solution.</p>
<p>Questions 9 and 10 need two formulas. Questions 12 and 13 are about catching a wrong answer.</p>"""


    terms = [
        {"t": "weight-based dose", "d": "A dose that is worked out from the patient’s body weight."},
        {"t": "dose per kg", "d": "The amount of drug ordered for each kilogram of body weight, such as 15 mg/kg."},
        {"t": "mg/kg", "d": "Milligrams for each kilogram of body weight."},
        {"t": "mg/kg/day", "d": "Milligrams for each kilogram of body weight for the whole day. It must be divided into the number of doses."},
        {"t": "divided doses", "d": "A daily dose split into equal parts, given at evenly spaced times."},
        {"t": "kilogram (kg)", "d": "The unit used for body weight. 1 kg is 1000 g, or about 2.2 lb."},
        {"t": "measured weight", "d": "A weight taken on a scale and recorded in the chart. Doses are never based on a guessed weight."},
        {"t": "units/kg", "d": "Units of a drug, such as heparin, for each kilogram of body weight."},
        {"t": "high-alert medication", "d": "A medication that can cause serious harm if it is given in error, such as insulin, heparin or an opioid. Follow your agency’s double-check policy."},
        {"t": "pound (lb)", "d": "A unit of body weight that many patients use. Divide pounds by 2.2 to get kilograms. Round the kg to one decimal place."},
        {"t": "per dose", "d": "For each time the drug is given. A per-dose amount is given each time, or compared with one dose."},
        {"t": "per day", "d": "For the whole 24 hours. A per-day amount is split into the day’s doses, or compared with the daily total."},
    ]
    pages = [
        ("s8-1", "8.1 The Weight Formula", "text", s81),
        ("s8-2", "8.2 Find, Plug, Check", "text", s82),
        ("s8-3", "8.3 Worked Examples", "text", s83),
        ("s8-4", "8.4 Per Dose or Per Day?", "text", s84),
        ("s8-5", "8.5 Survival Checks", "text", s85),
        ("dose-it", "8.6 Dose It", "text", s86),
        ("summary", "Survival Card", "text", summary),
        ("practice", "Practice Questions", "questions", practice),
    ]
    doc = shell.chapter(N, "Chapter 8 of Survival Math: A Canadian Open Text. Weight-based doses: weight in kg × dose per kg, pounds to kilograms, and orders written for each dose or for the whole day.",
                        ["Some doses depend on the patient’s weight. These are weight-based doses. This chapter adds one new formula: weight in kg × dose per kg.",
                         "You will also learn the difference between an order for each dose and an order for the whole day."],
                        pages, bank, terms, outcomes=outcomes, tool={"id": "dose-it", "label": "Dose It"}, search_hint="e.g. per day, pounds")
    return FILES[N], doc, bank
