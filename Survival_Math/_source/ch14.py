"""Chapter 14: Intake and Output."""
from lib import *

N = 14
F_BAL = sform("The balance formula", ["Total intake − Total output = Balance"], "intake − output = balance")
F_IV = sform("IV intake", ["Rate in mL/h × Hours = mL"], "mL/h × hours = mL")
F_DIA = sform("Urine in a diaper", ["Wet weight in g − Dry weight in g = Urine in mL"], "wet g − dry g = mL")
F_IRR = sform("Urine during bladder irrigation", ["Total drained − Irrigation that ran in = Urine"], "drained − irrigation = urine")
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
    bank.num("At breakfast a patient drinks <strong>juice 175 mL, coffee 150 mL and milk 200 mL</strong>. What is the total intake in mL?", 525, "mL",
             "<p><b>Plug:</b> 175 + 150 + 200 = 525</p><p><b>Check:</b> Everything is in mL. Each drink was counted once.</p><p><b>525 mL.</b></p>")
    assert fmt(350 / 2) == "175"
    bank.num("A patient drinks <strong>half</strong> of a <strong>350 mL</strong> bottle of water. How many mL do you record as intake?", 175, "mL",
             "<p><b>Plug:</b> 350 ÷ 2 = 175</p><p><b>Check:</b> Record what the patient really drank, not what was poured.</p><p><b>175 mL.</b></p>")
    assert fmt(10 * 30) == "300"
    bank.num("A patient drinks <strong>10 ounces</strong> of tea. How many mL is that?", 300, "mL",
             "<p><b>Find:</b> 1 ounce = 30 mL.</p><p><b>Plug:</b> 10 × 30 = 300</p><p><b>Check:</b> mL is a smaller unit than an ounce, so the number gets bigger.</p><p><b>300 mL.</b></p>")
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
             "<p><b>Find:</b> urine = 240 mL, time = 8 hours.</p><p><b>Plug:</b> 240 ÷ 8 = 30</p><p><b>Check:</b> For an adult, 30 mL/h is a common lowest acceptable amount. 30 is not below it, so it is not a red flag. Keep watching. Follow the order and your agency’s policy on what to report.</p><p><b>30 mL/h.</b></p>")
    assert 1500 - 2100 == -600
    bank.mc("Over 24 hours a patient’s <strong>intake is 1500 mL</strong> and <strong>output is 2100 mL</strong>. What is the balance, and what does it mean?",
            ["−600 mL. More came out than went in.",
             "0 mL. Intake and output cancel out.",
             "+600 mL. More went in than came out.",
             "3600 mL. That is the total of both."], "a",
            "<strong>A is correct.</strong> 1500 − 2100 = −600. Output is bigger than intake, so the balance is negative. A large negative balance is reported, as the order and your agency’s policy say. <strong>B is incorrect:</strong> the two numbers are not the same. <strong>C is incorrect:</strong> the sign is the wrong way round. <strong>D is incorrect:</strong> the balance is a subtraction, not an addition.")
    bank.mc("Which of these is <strong>not</strong> recorded as fluid intake?",
            ["A bowl of soup eaten at lunch.", "An IV antibiotic in a 100 mL bag.", "A sandwich eaten at lunch.", "Water used to flush a feeding tube."], "c",
            "<strong>C is correct.</strong> A sandwich is solid food, not fluid. <strong>A is incorrect:</strong> soup is liquid, so it counts. <strong>B is incorrect:</strong> every IV bag counts, even a small one. <strong>D is incorrect:</strong> flushes go into the patient, so they count.")
    assert 50 * 18 == 900 and 24 // 6 == 4 and 60 * 4 == 240 and 900 + 240 == 1140
    bank.num("A tube feed runs at <strong>50 mL/h for 18 hours</strong>, with a <strong>60 mL water flush every 6 hours</strong> for the whole day. What is the intake from the feed and flushes in 24 hours, in mL?", 1140, "mL",
             "<p><b>Find:</b> feed = 50 mL/h for 18 hours. Flushes: every 6 hours is 4 in a day (24 ÷ 6 = 4). Each flush is 60 mL.</p><p><b>Plug:</b> 50 × 18 = 900 mL of feed. 60 × 4 = 240 mL of flushes. 900 + 240 = 1140</p><p><b>Check:</b> use the hours the feed really ran (18), not 24. Flushes are easy to miss. Count every one.</p><p><b>1140 mL.</b></p>")

    s1 = f"""<h2>14.1 What Counts</h2>
<p>Intake is every fluid that goes into the patient. Output is every fluid that comes out. Both are measured in <strong>mL</strong>. Some foods count as intake too (Table 14.1).</p>
{table("Table 14.1 What to count", ["What to count", "Intake or output"], [
    ["Drinks: water, juice, milk, tea, coffee", "Intake"],
    ["Foods that are liquid at room temperature: soup, gelatin dessert, ice cream", "Intake"],
    ["Ice chips: count half the volume, unless your agency’s list says something else", "Intake"],
    ["IV fluids, blood products, IV medications and IV flushes", "Intake"],
    ["Tube feeds and the water used to flush the tube", "Intake"],
    ["Urine, and the urine in a diaper or a pad (14.4)", "Output"],
    ["Emesis (vomit)", "Output"],
    ["Liquid stool", "Output"],
    ["Drainage from tubes and drains", "Output"],
], row_head=True)}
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
<p>If the patient drank only part of it, record what they really drank. Half of a 250 mL glass is 250 ÷ 2 = 125 mL. Containers in Canada are usually marked in mL. If one is marked only in ounces, use 30 mL for each ounce, or your agency’s list.</p>
<h3>IV intake</h3>
<p>IV fluid is intake too. If the pump has run at a steady rate, multiply the rate by the hours.</p>
{F_IV}
<p>An IV runs at 100 mL/h for 8 hours:</p>
{keys(["100", "×", "8"], "800 mL")}
<p>Most pumps show the volume infused. If yours does, compare it to your answer. If the rate changed, use the pump’s number.</p>
<h3>Tube feeds and water flushes</h3>
<p>Most tube feeds run on a feeding pump in mL/h. Work it out the same way as IV intake: mL/h × hours. Every water flush is intake too. Count the flushes from the order: every 4 hours is 24 ÷ 4 = 6 in a day.</p>
<p>A feed runs at 65 mL/h for 20 hours, with a 30 mL water flush every 4 hours.</p>
{keys(["65", "×", "20"], "1300 mL of feed")}
{keys(["30", "×", "6"], "180 mL of flushes")}
{keys(["1300", "+", "180"], "1480 mL of intake")}
<p>Intake from the feed and flushes: 1480 mL in 24 hours.</p>"""

    I, O = [550, 400, 800, 100], [450, 500, 350, 150, 80]
    assert sum(I) == 1850 and sum(O) == 1530 and sum(I) - sum(O) == 320
    s3 = f"""<h2>14.3 The Balance</h2>
<p>The fluid balance compares what went in with what came out (Figure 14.1).</p>
{F_BAL}
<ul>
<li>A <strong>positive</strong> balance means more went in than came out.</li>
<li>A <strong>negative</strong> balance means more came out than went in. Your calculator shows a minus sign. Do not ignore it.</li>
</ul>
{beside(ex("ex2", 2, "One shift", "Add the intake, add the output, then subtract.", [
    ("Intake", "<p>Breakfast drinks 550 mL, other drinks 400 mL, IV fluid 800 mL, IV antibiotic 100 mL</p>" + add_keys(I)),
    ("Output", "<p>Urine 450 mL, 500 mL and 350 mL, emesis 150 mL, drain 80 mL</p>" + add_keys(O)),
    ("Plug", keys(["1850", "−", "1530"], "320 mL")),
    ("Check", "<p>Intake is bigger than output, so the balance is positive.</p>"),
    ("Answer", give("Balance: +320 mL.")),
]), fig("fig_ch14_balance", "Figure 14.1", "Example 2: everything that went in, everything that came out, and the difference.",
     "Two measuring cylinders drawn to the same scale. Intake, from the bottom: breakfast drinks 550 mL, other drinks 400 mL, IV fluid 800 mL, IV antibiotic 100 mL. Total 1850 mL. Output, from the bottom: urine 450 mL, urine 500 mL, urine 350 mL, emesis 150 mL, drain 80 mL. Total 1530 mL. The intake cylinder is fuller. Intake − output: 1850 − 1530 = +320 mL."))}
{box("math-tip", "Always intake first", "<p>Type intake, then −, then output. If you type output first, the sign (+ or −) flips, and the balance means the opposite.</p>")}
<p>For a <strong>fluid restriction</strong>, start with the daily limit, not the intake. Subtract the intake so far to find what is left. A limit of 1800 mL with 1250 mL taken: 1800 − 1250 = 550 mL.</p>"""

    assert fmt(160 / 8) == "20"
    wet, dry = [75, 82, 61], 30
    assert [w - dry for w in wet] == [45, 52, 31] and sum(wet) - 3 * dry == 128 and 128 / 8 == 16 and 16 / 10 == 1.6
    assert 1400 + 1250 + 950 == 3600 and 3600 - 3000 == 600 and 600 / 8 == 75
    s4 = f"""<h2>14.4 Urine Output</h2>
<p>Urine output is often reported as mL for each hour.</p>
{F_UO}
{ex("ex3", 3, "A low urine output", "The patient passed 160 mL of urine in 8 hours.", [
    ("Find", "<p>Urine = 160 mL</p><p>Time = 8 hours</p>"),
    ("Plug", keys(["160", "÷", "8"], "20 mL/h")),
    ("Check", "<p>Many agencies use 30 mL/h as the lowest acceptable adult urine output. It comes from a limit used worldwide for kidney injury: less than 0.5 mL for each kg each hour, for 6 hours (" + KDIGO + "). For a 60 kg adult: 60 × 0.5 = 30. A heavier adult needs more: for 100 kg, 100 × 0.5 = 50. No weight is given here, so use 30 mL/h. 20 mL/h is below it.</p>"),
    ("Answer", "<p>" + '<span class="sm-stop">Urine output: 20 mL/h. Report it.</span></p>'),
])}
{box("clinical-safety", "Know what to report", "<p>The order or your agency’s policy says what urine output to report. For children the limit depends on weight. When in doubt, report it.</p>")}
<h3>Urine in a diaper</h3>
<p>You cannot pour a diaper into a jug. Weigh it instead. One gram of urine is counted as 1 mL.</p>
{F_DIA}
<p>Weigh a dry diaper of the same kind first. Weigh the wet one soon after you take it off, on the same scale. This works for an adult’s brief or pad too. If there is stool in it, chart it the way your agency’s policy says.</p>
{beside(ex("ex4", 4, "Three wet diapers", "A baby weighs 10 kg. A dry diaper weighs 30 g. In 8 hours, the wet diapers weigh 75 g, 82 g and 61 g.", [
    ("Urine", "<p>Take the dry weight off each one:</p>" + keys(["75", "−", "30"], "45 mL") + keys(["82", "−", "30"], "52 mL") + keys(["61", "−", "30"], "31 mL") + "<p>Add them:</p>" + add_keys([45, 52, 31])),
    ("Each hour", keys(["128", "÷", "8"], "16 mL/h")),
    ("By weight", "<p>For a child, divide by the weight in kg too:</p>" + keys(["16", "÷", "10"], "1.6")),
    ("Check", "<p>Three diapers, so the dry weight came off three times.</p><p>One children’s hospital chart calls a senior clinician when urine output is below 1 mL for each kg each hour (" + RCH_CITE + "). 1.6 is above that. Use your agency’s number.</p>"),
    ("Answer", give("Urine: 128 mL. That is 1.6 mL for each kg each hour.")),
]), fig("fig_ch14_diaper", "Figure 14.2", "Example 4, the first diaper: the extra weight is the urine.",
     "Two kitchen-style scales, side by side. On the first is a wet diaper, and the screen shows 75 g. On the second is a dry diaper of the same kind, and the screen shows 30 g. Below: 75 − 30 = 45 g, and 45 g of urine is counted as 45 mL."))}
<h3>Urine during bladder irrigation</h3>
<p>After some surgery on the prostate or bladder, fluid runs into the bladder through a catheter to wash out blood. This is <strong>continuous bladder irrigation</strong>. It drains into the same bag as the urine. So take the irrigation away to find the urine.</p>
{F_IRR}
{ex("ex5", 5, "Take the irrigation away", "In 8 hours, 3000 mL of irrigation ran in. The drainage bag was emptied three times: 1400 mL, 1250 mL and 950 mL.", [
    ("Find", "<p>Total drained:</p>" + add_keys([1400, 1250, 950]) + "<p>Irrigation = 3000 mL</p>"),
    ("Plug", keys(["3600", "−", "3000"], "600 mL") + keys(["600", "÷", "8"], "75 mL/h")),
    ("Check", "<p>More came out than went in. It must, because the patient makes urine too.</p><p>Count the 600 mL as output. Do not count the 3000 mL as intake as well. You have already taken it away.</p>"),
    ("Answer", give("Urine: 600 mL, or 75 mL/h.")),
])}
{box("clinical-safety", "Less out than in?", "<p>The catheter may be blocked, often by a clot. The bladder keeps filling, and that hurts. Stop the irrigation and get help right away. Then follow your agency’s policy.</p><p>Do not wait for the end of the shift to find this. Compare what ran in with what drained every time you empty the bag.</p>")}"""

    s5 = f"""<h2>14.5 Survival Checks</h2>
<p>Ask these five questions every time you total intake and output.</p>
{checks([
    ("Is everything in mL?", ["Ounces × 30. Litres × 1000. Do not mix units in one total."]),
    ("Did you count everything, once?", ["IV bags, flushes and tube feeds are easy to miss. Check that nothing was written down twice."]),
    ("Is it the right time period?", ["A shift total and a 24-hour total are different numbers. Know which one you are being asked for."]),
    ("Is the sign right?", ["Intake − output. Positive means more in. Negative means more out."]),
    ("Does it need reporting?", ["Report a large positive balance, a large negative balance or a low urine output. Follow the order and your agency’s policy."]),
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
<li>Intake: 550, 400, 800 and 100. Output: 450, 500, 350, 150 and 80. Type each list with a space between the amounts.</li>
<li>Intake: 1200. Output: 1900. What does the sign tell you?</li>
</ul>"""

    summary = f"""<h2>Survival Card</h2>
<p>The whole chapter on one screen. Take a screenshot.</p>
<div class="sm-card2">
<h3>The balance</h3>
{F_BAL}
<ul><li>Positive: more went in. Negative: more came out.</li><li>Always intake first, then −, then output.</li></ul>
<h3>Other formulas</h3>
<ul><li>IV intake: mL/h × hours = mL.</li><li>Ounces × 30 = mL.</li><li>Fluid left: limit − intake so far.</li><li>Urine output: mL ÷ hours = mL/h.</li><li>Diaper: wet g − dry g = mL.</li><li>Bladder irrigation: total drained − irrigation = urine.</li></ul>
<h3>The five survival checks</h3>
<ol><li>Is everything in mL?</li><li>Did you count everything, once?</li><li>Is it the right time period?</li><li>Is the sign right?</li><li>Does it need reporting?</li></ol>
<h3>Red flags</h3>
<ul><li>For an adult, urine output below 30 mL/h, or below 0.5 mL for each kg each hour.</li><li>A large positive or negative fluid balance.</li><li>Bladder irrigation: less out than in.</li></ul>
<p class="sm-say">A red flag means: Stop. Recheck. Ask.</p>
</div>
{next_row(N)}"""

    practice = """<p>Use your calculator. Everything is in mL unless the question says otherwise. Every question shows the full solution.</p>
<p>Questions 11 and 12 are about meaning, not math.</p>"""

    terms = [
        {"t": "intake", "d": "Every fluid that goes into the patient: drinks, liquid foods, IV fluids, IV medications, flushes and tube feeds."},
        {"t": "output", "d": "Every fluid that comes out of the patient: urine, emesis, liquid stool and drainage."},
        {"t": "fluid balance", "d": "Total intake minus total output over a set time."},
        {"t": "positive balance", "d": "More fluid went in than came out."},
        {"t": "negative balance", "d": "More fluid came out than went in."},
        {"t": "emesis", "d": "Vomit. It is measured and recorded as output."},
        {"t": "fluid restriction", "d": "An ordered limit on how much fluid a patient may have in a day."},
        {"t": "urine output", "d": "The amount of urine passed. Often reported as mL for each hour."},
        {"t": "continuous bladder irrigation", "d": "Fluid that runs into the bladder through a catheter to wash out blood, and drains out again with the urine."},
        {"t": "volume infused", "d": "The amount of IV fluid a pump has delivered, shown on the pump screen."},
        {"t": "tube feed", "d": "Liquid food given through a tube into the stomach or bowel. It counts as intake."},
        {"t": "flush", "d": "Water, saline or another fluid pushed through a tube or IV line to keep it clear. It counts as intake."},
    ]
    pages = [
        ("s14-1", "14.1 What Counts", "text", s1),
        ("s14-2", "14.2 Adding Up Intake", "text", s2),
        ("s14-3", "14.3 The Balance", "text", s3),
        ("s14-4", "14.4 Urine Output", "text", s4),
        ("s14-5", "14.5 Survival Checks", "text", s5),
        ("balance-it", "14.6 Balance It", "text", tool),
        ("summary", "Survival Card", "text", summary),
        ("practice", "Practice Questions", "questions", practice),
    ]
    outcomes = """<h2>What You Will Be Able To Do</h2>
<p>When you finish this chapter and its practice questions, you will be able to:</p>
<ol class="steps">
<li>Add up intake and output in mL, including IV fluids, tube feeds and flushes.</li>
<li>Work out the balance and say what its sign means.</li>
<li>Work out urine output per hour, from a jug, a diaper or a bladder irrigation, and what is left of a fluid limit.</li>
<li>Decide what needs reporting.</li>
</ol>"""

    doc = shell.chapter(N, "Chapter 14 of Survival Math: A Canadian Open Text. Intake and output: what to count, adding intake and output in mL, fluid balance and urine output each hour.",
                        ["Intake and output is the math you will do most often. It is adding and subtracting.",
                         "What makes it hard is counting everything, once, in the same unit."],
                        pages, bank, terms, outcomes=outcomes, tool={"id": "balance-it", "label": "Balance It"}, search_hint="e.g. balance, urine")
    return FILES[N], doc, bank
