"""Chapter 14: Intake and Output."""
from lib import *

N = 14
F_BAL = sform("The balance formula", ["Total intake − Total output = Balance"], "intake − output = balance")
F_IV = sform("IV intake", ["Rate in mL/h × Hours = mL"], "mL/h × hours = mL")
F_UO = sform("Urine output each hour", ["Urine in mL ÷ Hours = mL/h"], "mL ÷ hours = mL/h")


def add_keys(nums, unit="mL"):
    parts = []
    for i, n in enumerate(nums):
        if i:
            parts.append("+")
        parts.append(fmt(n))
    return keys(parts, f"{fmt(sum(nums))} {unit}")


def build(shell):
    bank = Bank()
    assert 120 + 180 + 250 == 550
    bank.num("At breakfast a patient drinks <strong>juice 120 mL, coffee 180 mL and milk 250 mL</strong>. What is the total intake in mL?", 550, "mL",
             "<p><b>Plug:</b> 120 + 180 + 250 = 550</p><p><b>Check:</b> Everything is in mL. Each drink was counted once.</p><p><b>550 mL.</b></p>")
    assert fmt(250 / 2) == "125"
    bank.num("A patient drinks <strong>half</strong> of a <strong>250 mL</strong> glass of water. How many mL do you record as intake?", 125, "mL",
             "<p><b>Plug:</b> 250 ÷ 2 = 125</p><p><b>Check:</b> Record what the patient really drank, not what was poured.</p><p><b>125 mL.</b></p>")
    assert fmt(8 * 30) == "240"
    bank.num("A patient drinks <strong>8 ounces</strong> of tea. How many mL is that?", 240, "mL",
             "<p><b>Find:</b> 1 ounce = 30 mL.</p><p><b>Plug:</b> 8 × 30 = 240</p><p><b>Check:</b> mL is a smaller unit than an ounce, so the number gets bigger.</p><p><b>240 mL.</b></p>")
    assert fmt(125 * 6) == "750"
    bank.num("An IV runs at <strong>125 mL/h for 6 hours</strong>. How many mL of IV intake is that?", 750, "mL",
             "<p><b>Find:</b> rate = 125 mL/h, time = 6 hours.</p><p><b>Plug:</b> 125 × 6 = 750</p><p><b>Check:</b> If the pump shows the volume infused, compare your answer to it.</p><p><b>750 mL.</b></p>")
    assert fmt(24 / 6 * 50) == "200"
    bank.num("An IV antibiotic in <strong>50 mL</strong> is given <strong>every 6 hours</strong>. How many mL of intake is that in 24 hours?", 200, "mL",
             "<p><b>Find:</b> every 6 hours is 4 doses in 24 hours (24 ÷ 6 = 4). Each dose is 50 mL.</p><p><b>Plug:</b> 4 × 50 = 200</p><p><b>Check:</b> Small IV bags count. They add up over a day.</p><p><b>200 mL.</b></p>")
    assert 600 + 750 + 100 == 1450
    bank.num("In one shift a patient has <strong>oral fluids 600 mL, IV fluid 750 mL and an IV antibiotic 100 mL</strong>. What is the total intake in mL?", 1450, "mL",
             "<p><b>Plug:</b> 600 + 750 + 100 = 1450</p><p><b>Check:</b> The small IV bag counts too. Everything that goes in is intake.</p><p><b>1450 mL.</b></p>")
    assert 350 + 400 + 300 + 200 == 1250
    bank.num("In one shift a patient has <strong>urine 350 mL, 400 mL and 300 mL, and emesis 200 mL</strong>. What is the total output in mL?", 1250, "mL",
             "<p><b>Plug:</b> 350 + 400 + 300 + 200 = 1250</p><p><b>Check:</b> Emesis is output. Each amount was counted once.</p><p><b>1250 mL.</b></p>")
    assert 2400 - 1900 == 500
    bank.num("Over 24 hours a patient’s <strong>intake is 2400 mL</strong> and <strong>output is 1900 mL</strong>. What is the balance in mL?", 500, "mL",
             "<p><b>Find:</b> intake = 2400 mL, output = 1900 mL.</p><p><b>Plug:</b> 2400 − 1900 = 500</p><p><b>Check:</b> Intake is bigger, so the balance is positive: +500 mL. More went in than came out.</p><p><b>+500 mL.</b></p>")
    assert 1500 - 1100 == 400
    bank.num("A patient is on a <strong>fluid restriction of 1500 mL</strong> a day. So far today the intake is <strong>1100 mL</strong>. How many mL are left for the rest of the day?", 400, "mL",
             "<p><b>Find:</b> limit = 1500 mL, intake so far = 1100 mL.</p><p><b>Plug:</b> 1500 − 1100 = 400</p><p><b>Check:</b> Remember that IV fluids and fluids taken with medications count toward the limit, if the order says so.</p><p><b>400 mL left.</b></p>")
    assert fmt(240 / 8) == "30"
    bank.num("A patient passes <strong>240 mL of urine in 8 hours</strong>. What is the urine output in mL/h?", 30, "mL/h",
             "<p><b>Find:</b> urine = 240 mL, time = 8 hours.</p><p><b>Plug:</b> 240 ÷ 8 = 30</p><p><b>Check:</b> For an adult, 30 mL/h is a common lowest acceptable amount. Follow the order and your agency’s policy on what to report.</p><p><b>30 mL/h.</b></p>")
    assert 1500 - 2100 == -600
    bank.mc("Over 24 hours a patient’s <strong>intake is 1500 mL</strong> and <strong>output is 2100 mL</strong>. What is the balance, and what does it mean?",
            ["+600 mL. More went in than came out.",
             "−600 mL. More came out than went in.",
             "3600 mL. That is the total of both.",
             "0 mL. Intake and output cancel out."], "b",
            "<strong>B is correct.</strong> 1500 − 2100 = −600. Output is bigger than intake, so the balance is negative. A large negative balance is reported, as the order and your agency’s policy say. <strong>A is incorrect:</strong> the sign is the wrong way round. <strong>C is incorrect:</strong> the balance is a subtraction, not an addition. <strong>D is incorrect:</strong> the two numbers are not the same.")
    bank.mc("Which of these is <strong>not</strong> recorded as fluid intake?",
            ["A bowl of soup eaten at lunch.", "An IV antibiotic in a 100 mL bag.", "A sandwich eaten at lunch.", "Water used to flush a feeding tube."], "c",
            "<strong>C is correct.</strong> A sandwich is solid food, not fluid. <strong>A is incorrect:</strong> soup is liquid, so it counts. <strong>B is incorrect:</strong> every IV bag counts, even a small one. <strong>D is incorrect:</strong> flushes go into the patient, so they count.")

    s1 = f"""<h2>14.1 What Counts</h2>
<p>Intake is every fluid that goes into the patient. Output is every fluid that comes out. Both are measured in <strong>mL</strong>.</p>
{table("Table 14.1 What to count", ["Intake", "Output"], [
    ["Drinks: water, juice, milk, tea, coffee", "Urine"],
    ["Foods that are liquid at room temperature: soup, gelatin dessert, ice cream", "Emesis (vomit)"],
    ["IV fluids and IV medications", "Liquid stool"],
    ["Tube feeds and the water used to flush the tube", "Drainage from tubes and drains"],
])}
{box("scope-in-practice", "Use your agency’s list", "<p>Every agency has its own list of what a cup, a bowl and a carton hold. Use the list where you work, and measure with a marked container whenever you can.</p>")}"""

    assert fmt(100 * 8) == "800"
    s2 = f"""<h2>14.2 Adding Up Intake</h2>
<p>Write down each amount in mL. Then add them. On your calculator, press + between the numbers and = at the end.</p>
{ex("ex1", 1, "A breakfast tray", "The patient drank all of the juice, the coffee and the milk.", [
    ("Find", "<p>Juice = 120 mL</p><p>Coffee = 180 mL</p><p>Milk = 250 mL</p>"),
    ("Plug", add_keys([120, 180, 250])),
    ("Check", "<p>Everything is in mL. Each drink was counted once.</p>"),
    ("Answer", give("Intake: 550 mL.")),
])}
<p>If the patient drank only part of it, record what they really drank. Half of a 250 mL glass is 250 ÷ 2 = 125 mL. If a container is marked in ounces, ounces × 30 = mL.</p>
<h3>IV intake</h3>
<p>IV fluid is intake too. If the pump has run at a steady rate, multiply the rate by the hours.</p>
{F_IV}
{keys(["100", "×", "8"], "800 mL")}
<p>Most pumps show the volume infused. If yours does, compare it to your answer. If the rate changed, use the pump’s number.</p>"""

    I, O = [550, 400, 800, 100], [450, 500, 350, 150, 80]
    assert sum(I) == 1850 and sum(O) == 1530 and sum(I) - sum(O) == 320
    s3 = f"""<h2>14.3 The Balance</h2>
<p>The balance compares what went in with what came out.</p>
{F_BAL}
<ul>
<li>A <strong>positive</strong> balance means more went in than came out.</li>
<li>A <strong>negative</strong> balance means more came out than went in. Your calculator shows a minus sign. Do not ignore it.</li>
</ul>
{ex("ex2", 2, "One shift", "Add the intake, add the output, then subtract.", [
    ("Intake", "<p>Breakfast drinks 550 mL, other drinks 400 mL, IV fluid 800 mL, IV antibiotic 100 mL</p>" + add_keys(I)),
    ("Output", "<p>Urine 450 mL, 500 mL and 350 mL, emesis 150 mL, drain 80 mL</p>" + add_keys(O)),
    ("Plug", keys(["1850", "−", "1530"], "320 mL")),
    ("Check", "<p>Intake is bigger than output, so the balance is positive.</p>"),
    ("Answer", give("Balance: +320 mL.")),
])}
{fig("fig_ch14_balance", "Figure 14.1", "Example 2: everything that went in, everything that came out, and the difference.",
     "Two measuring cylinders drawn to the same scale. Intake, from the bottom: breakfast 550 mL, drinks 400 mL, IV fluid 800 mL, IV antibiotic 100 mL. Total 1850 mL. Output, from the bottom: urine 450 mL, urine 500 mL, urine 350 mL, emesis 150 mL, drain 80 mL. Total 1530 mL. The intake cylinder is fuller. Intake − output: 1850 − 1530 = +320 mL.")}
{box("clinical-judgment", "Always intake first", "<p>Type intake, then −, then output. If you type them the other way round, the sign flips and the balance means the opposite.</p>")}
<p>For a <strong>fluid restriction</strong>, subtract the intake so far from the daily limit to find what is left: 1500 − 1100 = 400 mL.</p>"""

    assert fmt(160 / 8) == "20"
    s4 = f"""<h2>14.4 Urine Output Each Hour</h2>
<p>Urine output is often reported as mL for each hour.</p>
{F_UO}
{ex("ex3", 3, "A low urine output", "The patient passed 160 mL of urine in 8 hours.", [
    ("Find", "<p>Urine = 160 mL</p><p>Time = 8 hours</p>"),
    ("Plug", keys(["160", "÷", "8"], "20 mL/h")),
    ("Check", "<p>For an adult, 30 mL/h is a common lowest acceptable amount. 20 mL/h is below it.</p>"),
    ("Answer", "<p>" + '<span class="sm-stop">Urine output: 20 mL/h. Report it.</span></p>'),
])}
{box("clinical-safety", "Know what to report", "<p>The order or your agency’s policy says what urine output to report. For children the limit depends on weight. When in doubt, report it.</p>")}"""

    s5 = f"""<h2>14.5 Survival Checks</h2>
<p>Ask these five questions every time you total intake and output.</p>
{checks([
    ("Is everything in mL?", ["Ounces × 30. Litres × 1000. Do not mix units in one total."]),
    ("Did you count everything, once?", ["IV bags, flushes and tube feeds are easy to miss. Check that nothing was written down twice."]),
    ("Is it the right time period?", ["A shift total and a 24-hour total are different numbers. Know which one you are being asked for."]),
    ("Is the sign right?", ["Intake − output. Positive means more in. Negative means more out."]),
    ("Does it need reporting?", ["A large positive balance, a large negative balance or a low urine output must be reported, as the order and your agency’s policy say."]),
])}"""

    tool = """<h2>14.6 Balance It</h2>
<p>Type each intake amount, with a space between them. Do the same for output. The tool adds each list and works out the balance.</p>
<p class="note">This is a practice tool for learning. Do not use it for patient care.</p>
<form class="plug" id="balanceit" novalidate aria-label="Balance It practice tool">
<div class="row"><label for="bI">Intake amounts<small>In mL, with a space between each one</small></label>
<input id="bI" type="text" inputmode="text" autocomplete="off"><span class="u">mL</span></div>
<div class="row"><label for="bO">Output amounts<small>In mL, with a space between each one</small></label>
<input id="bO" type="text" inputmode="text" autocomplete="off"><span class="u">mL</span></div>
<div class="qactions"><button class="btn" type="submit">Balance it</button><button class="btn alt" type="button" id="bClear">Clear</button></div>
<div class="out" aria-live="polite"></div>
</form>
<h3>Numbers to try</h3>
<ul>
<li>Intake: 550 400 800 100. Output: 450 500 350 150 80.</li>
<li>Intake: 1200. Output: 1900. What does the sign tell you?</li>
</ul>"""

    summary = f"""<h2>Survival Card</h2>
<p>The whole chapter on one screen. Take a screenshot.</p>
<div class="sm-card2">
<h3>The balance</h3>
{F_BAL}
<ul><li>Positive: more went in. Negative: more came out.</li><li>Always intake first, then −, then output.</li></ul>
<h3>Other formulas</h3>
<ul><li>IV intake: mL/h × hours = mL.</li><li>Ounces × 30 = mL.</li><li>Fluid left: limit − intake so far.</li><li>Urine output: mL ÷ hours = mL/h.</li></ul>
<h3>The five survival checks</h3>
<ol><li>Is everything in mL?</li><li>Did you count everything, once?</li><li>Is it the right time period?</li><li>Is the sign right?</li><li>Does it need reporting?</li></ol>
</div>
{next_row(N)}"""

    practice = """<p>Use your calculator. Everything is in mL unless the question says otherwise. Every question shows the full solution.</p>
<p>Questions 11 and 12 are about meaning, not math.</p>"""

    terms = [
        {"t": "intake", "d": "Every fluid that goes into the patient: drinks, liquid foods, IV fluids, tube feeds and flushes."},
        {"t": "output", "d": "Every fluid that comes out of the patient: urine, emesis, liquid stool and drainage."},
        {"t": "fluid balance", "d": "Total intake minus total output over a set time."},
        {"t": "positive balance", "d": "More fluid went in than came out."},
        {"t": "negative balance", "d": "More fluid came out than went in."},
        {"t": "emesis", "d": "Vomit. It is measured and recorded as output."},
        {"t": "fluid restriction", "d": "An ordered limit on how much fluid a patient may have in a day."},
        {"t": "urine output", "d": "The amount of urine passed. Often reported as mL for each hour."},
        {"t": "volume infused", "d": "The amount of IV fluid a pump has delivered, shown on the pump screen."},
    ]
    pages = [
        ("s14-1", "14.1 What Counts", "text", s1),
        ("s14-2", "14.2 Adding Up Intake", "text", s2),
        ("s14-3", "14.3 The Balance", "text", s3),
        ("s14-4", "14.4 Urine Output Each Hour", "text", s4),
        ("s14-5", "14.5 Survival Checks", "text", s5),
        ("balance-it", "14.6 Balance It", "text", tool),
        ("summary", "Survival Card", "text", summary),
        ("practice", "Practice Questions", "questions", practice),
    ]
    doc = shell.chapter(N, "Chapter 14 of Survival Math: A Canadian Open Text. Intake and output: what to count, adding intake and output in mL, fluid balance and urine output each hour.",
                        ["Intake and output is the math you will do most often. It is adding and subtracting.",
                         "What makes it hard is counting everything, once, in the same unit."],
                        pages, bank, terms, tool={"id": "balance-it", "label": "Balance It"}, search_hint="e.g. balance, urine")
    return FILES[N], doc, bank
